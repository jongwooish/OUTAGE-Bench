"""`outage web`: the same things as the terminal, in a browser.

    ./outage web                      # http://127.0.0.1:8765/?token=...
    ./outage web --host 0.0.0.0       # reach it from the PC that runs the VM (LAN only!)

Every request needs the token printed at start (a header for the API, ?token= for the page),
so nobody else on the network can start runs or read your results. API keys go in, never out:
the API only says whether a key is set.
"""
import json
import secrets
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from engine import __version__, game, results, scenario, session, submit
from . import models, providers, runner as bench_runner

UI = Path(__file__).resolve().parent / "web_ui"
# Easy to read off a VM console and type by hand: no 0/O, 1/l/I.
TOKEN_CHARS = "abcdefghjkmnpqrstuvwxyz23456789"


def new_token(n=10):
    return "".join(secrets.choice(TOKEN_CHARS) for _ in range(n))


def local_ip():
    """The address other machines use to reach this one (no packet is sent)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))
            return s.getsockname()[0]
    except OSError:
        return "<this-VM-IP>"
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
         ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8"}


class Job:
    """One bench run at a time, in a background thread."""

    def __init__(self):
        self.lock = threading.Lock()
        self.thread = None
        self.lines = []
        self.results = []
        self.started = None
        self.error = None

    @property
    def running(self):
        return bool(self.thread and self.thread.is_alive())

    def log(self, msg):
        with self.lock:
            self.lines.extend(str(msg).splitlines() or [""])
            del self.lines[:-400]

    def start(self, lab, chosen, company, ids, seeds, max_steps, max_minutes):
        if self.running:
            raise ValueError("a run is already going")
        self.lines, self.results, self.error, self.started = [], [], None, time.time()

        def work():
            try:
                self.results = bench_runner.run_all(lab, chosen, company, ids, seeds, log=self.log,
                                                    max_steps=max_steps, max_minutes=max_minutes)
                self.log("\n== done ==")
            except Exception as exc:          # shown in the page, the server keeps going
                self.error = str(exc)
                self.log(f"! {exc}")

        self.thread = threading.Thread(target=work, daemon=True)
        self.thread.start()

    def state(self):
        with self.lock:
            return {"running": self.running, "lines": list(self.lines), "error": self.error,
                    "results": [summary(r) for r in self.results], "started": self.started}


def summary(r, name=None):
    p = r["player"]
    return {"file": name, "who": p["name"] if p["kind"] == "human" else f"{p['name']} ({p.get('id', '')})",
            "kind": p["kind"], "company": r["company"], "scenario": r["scenario"], "seed": r["seed"],
            "recovered": r["recovered"], "points": r["points"], "rank": r["rank"], "seconds": r["seconds"],
            "risky": r["risky"], "tested_at": r["tested_at"], "commands": r.get("commands", [])}


class App:
    def __init__(self, lab, token=None, http=providers.http_json):
        self.lab, self.token, self.http = lab, token or new_token(), http
        self.job = Job()

    # --- API ------------------------------------------------------------------------
    def state(self):
        every = models.everything(self.http)
        s = session.load()
        return {
            "version": __version__,
            "models": [{"name": m.name, "model": m.model, "source": m.source, "ready": m.ready(),
                        "key_env": m.key_env,
                        "where": f"{m.model} @ {(m.base_url.split('//')[-1].split('/')[0]) or m.style}"} for m in every],
            "presets": [{"id": k, "label": v["label"], "needs_key": bool(v["key_env"]), "key_env": v["key_env"],
                         "custom_url": k == "custom"} for k, v in models.PRESETS.items()],
            "scenarios": [{"company": c, "id": sc.id, "difficulty": sc.difficulty}
                          for c in bench_runner.companies() for sc in scenario.for_company(c)],
            "game": None if not s else {"company": s.company, "scenario": s.scenario, "status": s.status,
                                        "seconds": int(s.elapsed()), "points": s.points, "rank": s.rank},
            "max_pick": bench_runner.MAX_PICK,
        }

    def list_models(self, d):
        p = models.PRESETS.get(d.get("preset"))
        if not p:
            raise ValueError("unknown provider")
        key = d.get("key") or ""
        probe = models.Model("probe", p["style"], "x", d.get("base_url") or p["base_url"], p["key_env"])
        prov = providers.make(p["style"], "x", key or probe.key(), probe.base_url, http=self.http)
        return {"models": prov.list_models()}

    def add_model(self, d):
        preset, model_id = d.get("preset"), (d.get("model") or "").strip()
        if preset not in models.PRESETS or not model_id:
            raise ValueError("choose a provider and a model")
        m = models.from_preset(preset, model_id, (d.get("name") or "").strip() or None,
                               base_url=(d.get("base_url") or "").strip() or None)
        if d.get("key") and m.key_env:
            models.save_secret(m.key_env, d["key"].strip())
        models.add(m)
        return {"saved": m.describe()}

    def remove_model(self, d):
        return {"removed": models.remove(d.get("name", ""))}

    def run(self, d):
        names = d.get("models") or []
        if not names or len(names) > bench_runner.MAX_PICK:
            raise ValueError(f"pick 1 to {bench_runner.MAX_PICK} models")
        chosen = []
        for n in names:
            m = models.find(n, self.http)
            if not m or not m.ready():
                raise ValueError(f"{n} is not ready (missing key?)")
            chosen.append(m)
        company = d.get("company") or "garage-labs"
        ids = bench_runner.scenarios_for(company, d.get("scenarios") or None)
        seeds = [int(x) for x in d.get("seeds") or []] or [game.new_seed()]
        self.job.start(self.lab, chosen, company, ids, seeds, int(d.get("max_steps") or 60),
                       int(d.get("max_minutes") or 30))
        return {"runs": len(chosen) * len(ids) * len(seeds)}

    def local_results(self):
        sent = submit.already_sent()
        return {"results": [{**summary(r, f.name), "sent": f.name in sent} for f, r in results.local()[:200]]}

    def make_submission(self, d):
        wanted = set(d.get("files") or [])
        items = [(f, r) for f, r in results.local() if f.name in wanted]
        if not items:
            raise ValueError("choose at least one result")
        path, text, problems = submit.write(items)
        return {"text": text, "form": submit.FORM_URL, "left_out": [{"file": n, "errors": e} for n, e in problems]}

    ROUTES = {("GET", "/api/state"): "state", ("GET", "/api/job"): None, ("GET", "/api/results"): "local_results",
              ("POST", "/api/models/list"): "list_models", ("POST", "/api/models/add"): "add_model",
              ("POST", "/api/models/remove"): "remove_model", ("POST", "/api/run"): "run",
              ("POST", "/api/submit"): "make_submission"}

    def api(self, method, path, body):
        if (method, path) == ("GET", "/api/job"):
            return self.job.state()
        name = self.ROUTES.get((method, path))
        if not name:
            return None
        fn = getattr(self, name)
        return fn(body) if method == "POST" else fn()


def handler_for(app):
    class Handler(BaseHTTPRequestHandler):
        server_version = "OUTAGE-Bench"

        def log_message(self, *args):       # keep the terminal quiet
            pass

        def send(self, code, data, ctype="application/json; charset=utf-8"):
            raw = data if isinstance(data, bytes) else json.dumps(data, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self'; script-src 'self'")
            self.end_headers()
            self.wfile.write(raw)

        def authorized(self, query):
            given = self.headers.get("X-Token") or (query.get("token") or [""])[0]
            return secrets.compare_digest(given, app.token)

        def route(self, method):
            url = urlparse(self.path)
            query = parse_qs(url.query)
            if url.path.startswith("/api/"):
                if not self.authorized(query) or (method == "POST" and not self.headers.get("X-Token")):
                    return self.send(403, {"error": "missing or wrong token"})
                body = {}
                if method == "POST":
                    n = int(self.headers.get("Content-Length") or 0)
                    try:
                        body = json.loads(self.rfile.read(min(n, 1_000_000)) or b"{}")
                    except ValueError:
                        return self.send(400, {"error": "bad JSON"})
                try:
                    out = app.api(method, url.path, body)
                except (ValueError, providers.ProviderError, submit.SubmitError, FileNotFoundError) as exc:
                    return self.send(400, {"error": str(exc)})
                return self.send(404, {"error": "not found"}) if out is None else self.send(200, out)
            if method != "GET":
                return self.send(405, {"error": "method not allowed"})
            name = "index.html" if url.path in ("/", "/index.html") else url.path.lstrip("/")
            f = (UI / name).resolve()
            if f.parent != UI or not f.is_file():
                return self.send(404, b"not found", "text/plain")
            if name == "index.html" and not self.authorized(query):
                return self.send(403, b"Open the address printed by ./outage web (it ends with ?token=...).", "text/plain")
            return self.send(200, f.read_bytes(), TYPES.get(f.suffix, "application/octet-stream"))

        def do_GET(self):
            self.route("GET")

        def do_POST(self):
            self.route("POST")

    return Handler


def serve(lab, host="127.0.0.1", port=8765, token=None, say=print):
    app = App(lab, token)
    httpd = ThreadingHTTPServer((host, port), handler_for(app))
    shown = "localhost" if host in ("127.0.0.1", "localhost") else (host if host != "0.0.0.0" else local_ip())
    say(f"OUTAGE-Bench web is running. Open:\n\n  http://{shown}:{port}/?token={app.token}\n")
    if host not in ("127.0.0.1", "localhost"):
        say("  Reachable from other machines on your network - keep the token private. Ctrl+C to stop.")
    else:
        say("  Ctrl+C to stop.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
