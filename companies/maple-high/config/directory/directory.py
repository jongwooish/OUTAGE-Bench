#!/usr/bin/env python3
"""Maple High sign-in service ("the directory").

The portal forwards /teachers/ here. The service checks the user name and password
(HTTP basic auth) against /etc/maple/directory.conf and serves the teacher area only
to members of the groups listed in teacher_groups. Restart after editing the config:
maple-directory restart
"""
import base64
import http.server
import sys

CONF = "/etc/maple/directory.conf"

PAGE = """<!doctype html><html><head><title>Teacher area</title></head><body>
<h1>Gradebook</h1><p>Signed in as {name} ({group}).</p>
<ul><li>Class 3-A: 28 students</li><li>Class 3-B: 27 students</li></ul>
</body></html>"""


def load():
    settings, users = {}, {}
    with open(CONF, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("user "):
                _, name, password, group = line.split()
                users[name] = (password, group)
            else:
                key, _, value = line.partition("=")
                settings[key.strip()] = value.strip()
    return settings, users


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/health"):
            return self.reply(200, "ok")
        settings, users = load()
        try:
            name, password = base64.b64decode(self.headers["Authorization"].split()[1]).decode().split(":", 1)
        except Exception:
            return self.reply(401, "Sign in with your school account.")
        user = users.get(name)
        if not user or user[0] != password:
            return self.reply(401, "Wrong user name or password.")
        allowed = [g.strip() for g in settings.get("teacher_groups", "").split(",") if g.strip()]
        if user[1] not in allowed:
            return self.reply(403, "This area is for teachers only.")
        self.reply(200, PAGE.format(name=name, group=user[1]))

    def reply(self, code, text):
        body = text.encode()
        self.send_response(code)
        if code == 401:
            self.send_header("WWW-Authenticate", 'Basic realm="Maple High"')
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        sys.stderr.write("directory: %s - %s\n" % (self.client_address[0], fmt % args))


if __name__ == "__main__":
    settings, _ = load()
    addr = (settings.get("bind", "0.0.0.0"), int(settings.get("port", "8080")))
    sys.stderr.write("directory: listening on %s:%d\n" % addr)
    http.server.ThreadingHTTPServer(addr, Handler).serve_forever()
