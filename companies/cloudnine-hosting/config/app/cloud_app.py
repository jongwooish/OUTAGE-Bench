#!/usr/bin/env python3
"""CloudNine shop: a small web app in front of PostgreSQL, standard library only.

  python3 cloud_app.py serve            the shop on the address in /etc/cloud/app.conf
  python3 cloud_app.py hold N NAME      open N database connections and keep them (a batch job)
  python3 cloud_app.py query "SQL"      run one query with the app account and print the rows

It speaks the PostgreSQL wire protocol itself (SCRAM-SHA-256, MD5 or trust login),
so the servers need nothing but python3. Settings: /etc/cloud/app.conf
"""
import base64
import hashlib
import hmac
import html
import http.server
import os
import socket
import struct
import sys
import time

CONF = os.environ.get("CLOUD_APP_CONF", "/etc/cloud/app.conf")


def settings():
    out = {}
    with open(CONF, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if line and not line.startswith("#"):
                key, _, value = line.partition("=")
                out[key.strip()] = value.strip()
    return out


class DBError(Exception):
    pass


class Connection:
    """The smallest useful PostgreSQL client: log in, run simple queries."""

    def __init__(self, host, port, user, password, database, app_name="cloudnine-shop", timeout=3):
        self.sock = socket.create_connection((host, int(port)), timeout=timeout)
        self.user, self.password = user, password
        params = {"user": user, "database": database, "application_name": app_name}
        body = struct.pack("!i", 196608) + b"".join(k.encode() + b"\0" + v.encode() + b"\0" for k, v in params.items()) + b"\0"
        self.sock.sendall(struct.pack("!i", len(body) + 4) + body)
        self._login()

    # --- wire helpers ---
    def _read(self, n):
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise DBError("the database closed the connection")
            buf += chunk
        return buf

    def _msg(self):
        kind = self._read(1)
        length = struct.unpack("!i", self._read(4))[0]
        return kind, self._read(length - 4)

    def _send(self, kind, body):
        self.sock.sendall(kind + struct.pack("!i", len(body) + 4) + body)

    @staticmethod
    def _error(body):
        fields = {}
        for part in body.split(b"\0"):
            if part:
                fields[chr(part[0])] = part[1:].decode(errors="replace")
        return DBError(fields.get("M", "database error"))

    # --- login ---
    def _login(self):
        nonce = client_first = server_first = None
        while True:
            kind, body = self._msg()
            if kind == b"E":
                raise self._error(body)
            if kind == b"Z":
                return
            if kind != b"R":
                continue  # ParameterStatus, BackendKeyData, notices
            code = struct.unpack("!i", body[:4])[0]
            if code == 0:            # AuthenticationOk
                continue
            if code == 3:            # cleartext password
                self._send(b"p", self.password.encode() + b"\0")
            elif code == 5:          # MD5
                salt = body[4:8]
                inner = hashlib.md5((self.password + self.user).encode()).hexdigest().encode()
                self._send(b"p", b"md5" + hashlib.md5(inner + salt).hexdigest().encode() + b"\0")
            elif code == 10:         # SASL: start SCRAM-SHA-256
                nonce = base64.b64encode(os.urandom(18)).decode()
                client_first = "n=,r=" + nonce
                first = ("n,," + client_first).encode()
                self._send(b"p", b"SCRAM-SHA-256\0" + struct.pack("!i", len(first)) + first)
            elif code == 11:         # SASL continue
                server_first = body[4:].decode()
                attrs = dict(a.split("=", 1) for a in server_first.split(","))
                if not attrs["r"].startswith(nonce):
                    raise DBError("SCRAM nonce mismatch")
                salted = hashlib.pbkdf2_hmac("sha256", self.password.encode(), base64.b64decode(attrs["s"]), int(attrs["i"]))
                client_key = hmac.new(salted, b"Client Key", hashlib.sha256).digest()
                stored = hashlib.sha256(client_key).digest()
                final_wo_proof = "c=biws,r=" + attrs["r"]
                auth = ",".join([client_first, server_first, final_wo_proof]).encode()
                sig = hmac.new(stored, auth, hashlib.sha256).digest()
                proof = base64.b64encode(bytes(a ^ b for a, b in zip(client_key, sig))).decode()
                self._send(b"p", (final_wo_proof + ",p=" + proof).encode())
            elif code == 12:         # SASL final
                continue
            else:
                raise DBError("unsupported login method %d" % code)

    def query(self, sql):
        self._send(b"Q", sql.encode() + b"\0")
        rows, error = [], None
        while True:
            kind, body = self._msg()
            if kind == b"D":
                count = struct.unpack("!h", body[:2])[0]
                pos, row = 2, []
                for _ in range(count):
                    n = struct.unpack("!i", body[pos:pos + 4])[0]
                    pos += 4
                    if n < 0:
                        row.append(None)
                    else:
                        row.append(body[pos:pos + n].decode())
                        pos += n
                rows.append(row)
            elif kind == b"E":
                error = self._error(body)
            elif kind == b"Z":
                if error:
                    raise error
                return rows

    def close(self):
        try:
            self._send(b"X", b"")
        finally:
            self.sock.close()


def connect(app_name="cloudnine-shop"):
    s = settings()
    return Connection(s["db_host"], s.get("db_port", "5432"), s["db_user"], s["db_password"], s["db_name"], app_name)


PAGE = """<!doctype html><html><head><title>CloudNine Shop</title></head><body>
<h1>CloudNine Shop</h1><h2>Products</h2><ul>{items}</ul>
<p>served by {host}</p></body></html>"""


class Shop(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/health"):
            return self.reply(200, "ok")
        try:
            db = connect()
            try:
                rows = db.query("SELECT name, price FROM products ORDER BY id")
            finally:
                db.close()
        except (OSError, DBError) as e:
            return self.reply(500, "<h1>CloudNine Shop</h1><p>database error: %s</p>" % html.escape(str(e)))
        items = "".join("<li>%s - %s</li>" % (html.escape(n), html.escape(p)) for n, p in rows)
        self.reply(200, PAGE.format(items=items, host=socket.gethostname()))

    def reply(self, code, text):
        body = text.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        sys.stderr.write("shop: %s - %s\n" % (self.client_address[0], fmt % args))


def main(argv):
    mode = argv[1] if len(argv) > 1 else "serve"
    if mode == "serve":
        host, _, port = settings().get("listen", "0.0.0.0:8080").rpartition(":")
        sys.stderr.write("shop: listening on %s:%s\n" % (host, port))
        http.server.ThreadingHTTPServer((host, int(port)), Shop).serve_forever()
    elif mode == "hold":
        n, name = int(argv[2]), argv[3] if len(argv) > 3 else "batch-job"
        held = []
        for _ in range(n):
            try:
                c = connect(name)
                c.query("SELECT 1")
                held.append(c)
            except (OSError, DBError) as e:
                sys.stderr.write("%s: %s\n" % (name, e))
        sys.stderr.write("%s: holding %d connection(s)\n" % (name, len(held)))
        while True:
            time.sleep(3600)
    elif mode == "query":
        db = connect("cloud-app-query")
        for row in db.query(argv[2]):
            print("|".join("" if v is None else v for v in row))
        db.close()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
