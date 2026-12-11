"""The local web screen: token required, keys never leave, runs and submissions work."""
import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from unittest import mock

from bench import models, providers, web
from engine import results
from tests.test_bench import GOOD, BenchDir, BenchLab, ScriptedModel


def offline(*a, **k):
    raise providers.ProviderError("offline")


class TestWeb(BenchDir):
    def setUp(self):
        super().setUp()
        self.lab = BenchLab()
        self.app = web.App(self.lab, token="t0k", http=offline)
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), web.handler_for(self.app))
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.srv.server_address[1]}"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        super().tearDown()

    def call(self, path, body=None, token="t0k"):
        headers = {"Content-Type": "application/json"}
        if token:
            headers["X-Token"] = token
        req = urllib.request.Request(self.base + path, data=json.dumps(body).encode() if body is not None else None,
                                     headers=headers, method="POST" if body is not None else "GET")
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"{}")

    def test_token_is_required(self):
        self.assertEqual(self.call("/api/state", token=None)[0], 403)
        self.assertEqual(self.call("/api/state", token="wrong")[0], 403)
        self.assertEqual(self.call("/api/state")[0], 200)
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(self.base + "/")
        self.assertEqual(ctx.exception.code, 403)
        with urllib.request.urlopen(self.base + "/?token=t0k") as r:
            self.assertIn(b"ui.js", r.read())

    def test_token_is_easy_to_type(self):
        t = web.new_token()
        self.assertEqual(len(t), 10)
        self.assertFalse(set(t) & set("0O1lI"))

    def test_files_outside_the_ui_folder_are_not_served(self):
        with self.assertRaises(urllib.error.HTTPError):
            urllib.request.urlopen(self.base + "/../web.py")

    def test_add_model_keeps_the_key_secret(self):
        code, out = self.call("/api/models/add", {"preset": "openai", "model": "gpt-x", "name": "X", "key": "secret-value-123"})
        self.assertEqual(code, 200)
        _, state = self.call("/api/state")
        self.assertNotIn("secret-value-123", json.dumps(state))
        x = next(m for m in state["models"] if m["name"] == "X")
        self.assertTrue(x["ready"])
        self.assertEqual(models.load_secrets()["OPENAI_API_KEY"], "secret-value-123")

    def test_run_in_the_background_then_submit(self):
        models.add(models.from_preset("ollama", "tiny", "Tiny"))
        with mock.patch.object(models.Model, "provider", lambda self, http=None: ScriptedModel(GOOD)):
            code, out = self.call("/api/run", {"models": ["Tiny"], "scenarios": ["e1"], "seeds": [6]})
            self.assertEqual((code, out["runs"]), (200, 1))
            self.app.job.thread.join(10)
        _, job = self.call("/api/job")
        self.assertFalse(job["running"])
        self.assertTrue(job["results"][0]["recovered"])
        _, res = self.call("/api/results")
        f = res["results"][0]["file"]
        code, sub = self.call("/api/submit", {"files": [f]})
        self.assertEqual(code, 200)
        self.assertEqual(len(json.loads(sub["text"])["results"]), 1)
        self.assertTrue(self.call("/api/results")[1]["results"][0]["sent"])

    def test_limits_and_errors(self):
        self.assertEqual(self.call("/api/run", {"models": []})[0], 400)
        self.assertEqual(self.call("/api/run", {"models": [str(i) for i in range(11)]})[0], 400)
        self.assertEqual(self.call("/api/run", {"models": ["Claude Opus 5.5"]})[0], 400)   # no key
        self.assertEqual(self.call("/api/submit", {"files": []})[0], 400)
        self.assertEqual(self.call("/api/nope")[0], 404)
        self.assertEqual(results.local(), [])
