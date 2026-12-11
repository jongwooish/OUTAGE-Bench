"""Bench tests: a scripted model plays through the four tools on the fake lab."""
import json
import os
import tempfile
from pathlib import Path
from unittest import mock

from bench import agent, models, providers, runner, tools, wizard
from engine import game, paths, session
from engine.runner import Result
from tests.test_engine import FakeLab, StateDir


class BenchLab(FakeLab):
    """The fake lab, plus: starting nginx brings the website back."""

    def exec(self, container, cmd, timeout=60):
        if cmd.strip() == "nginx":
            self.calls.append(("exec", container, cmd))
            self.nginx_up = True
            return Result(0, "")
        if cmd.strip() == "nginx -t":
            self.calls.append(("exec", container, cmd))
            return Result(1, "", "nginx: [emerg] unexpected \"{\"")
        return super().exec(container, cmd, timeout)


class ScriptedModel:
    """Plays a fixed list of tool calls, one per step."""
    style = "scripted"

    def __init__(self, script):
        self.script = list(script)
        self.results = []
        self.nudges = 0

    def start(self, system, user):
        self.system, self.user = system, user

    def step(self, specs):
        assert [s["name"] for s in specs] == tools.NAMES
        if not self.script:
            return providers.Reply("thinking...")
        name, args = self.script.pop(0)
        return providers.Reply("", [providers.ToolCall(str(len(self.script)), name, args)], 100, 20)

    def add_results(self, results):
        self.results += [text for _, text in results]

    def nudge(self, text):
        self.nudges += 1


GOOD = [
    ("read_ticket", {}),
    ("read_alerts", {}),
    ("run_command", {"node": "web", "command": "nginx -t"}),
    ("run_command", {"node": "web", "command": "nginx"}),
    ("read_alerts", {}),
    ("submit_report", {"rootcause": "nginx was stopped", "fix": "started nginx"}),
]


class BenchDir(StateDir):
    def setUp(self):
        super().setUp()
        root = Path(self.tmp.name)
        self.cfg = tempfile.TemporaryDirectory()
        for p in (mock.patch.object(paths, "BENCH", root / "bench"),
                  mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": self.cfg.name}, clear=False)):
            p.start()
            self.patches.append(p)

    def tearDown(self):
        super().tearDown()
        self.cfg.cleanup()


class TestTools(BenchDir):
    def test_agent_recovers_with_the_four_tools(self):
        lab = BenchLab()
        _, _, s = game.start(lab, "garage-labs", "e1", seed=3)
        box = tools.Toolbox(lab, s)
        model = ScriptedModel(GOOD)
        out = agent.solve(model, box)
        self.assertEqual(out["stop"], "submitted")
        self.assertTrue(box.recovered)
        self.assertEqual(session.load().status, "recovered")
        self.assertIn("Ticket from the user", model.results[0])
        self.assertIn("Failing:", model.results[1])
        self.assertIn("emerg", model.results[2])
        self.assertIn("recovered", model.results[4])
        self.assertIn("web$ nginx", [e["msg"] for e in session.load().events])
        self.assertEqual(out["tokens_in"], 600)

    def test_unknown_node_and_tool_are_errors_not_crashes(self):
        lab = BenchLab()
        _, _, s = game.start(lab, "garage-labs", "e1", seed=3)
        box = tools.Toolbox(lab, s)
        self.assertIn("unknown node", box.call("run_command", {"node": "mars", "command": "ls"}))
        self.assertIn("unknown tool", box.call("format_disk", {}))

    def test_report_without_recovery_ends_as_not_recovered(self):
        lab = BenchLab()
        _, _, s = game.start(lab, "garage-labs", "e1", seed=3)
        box = tools.Toolbox(lab, s)
        box.call("submit_report", {"rootcause": "dns?", "fix": "nothing"})
        self.assertTrue(box.done)
        self.assertEqual(session.load().status, "gave_up")

    def test_limits_stop_a_model_that_never_finishes(self):
        lab = BenchLab()
        _, _, s = game.start(lab, "garage-labs", "e1", seed=3)
        loop = [("read_alerts", {})] * 100
        out = agent.solve(ScriptedModel(loop), tools.Toolbox(lab, s), max_steps=5)
        self.assertEqual(out["stop"], "max_steps")
        quiet = agent.solve(ScriptedModel([]), tools.Toolbox(lab, s))
        self.assertEqual(quiet["stop"], "no_tools")

    def test_output_is_clipped(self):
        self.assertIn("more characters cut", tools.clip("x" * 5000))


class TestRunner(BenchDir):
    def test_run_saves_a_result_file(self):
        lab = BenchLab()
        m = models.from_preset("ollama", "tiny", "Tiny")
        with mock.patch.object(models.Model, "provider", lambda self, http=None: ScriptedModel(GOOD)):
            results = runner.run_all(lab, [m], "garage-labs", ["e1"], [7], log=lambda x: None)
        self.assertEqual(len(results), 1)
        r = results[0]
        self.assertTrue(r["recovered"])
        self.assertEqual(r["seed"], 7)
        self.assertEqual(r["player"]["id"], "tiny")
        self.assertEqual(r["player"]["kind"], "model")
        self.assertEqual(len(r["scenario_pack"]), 16)
        files = list((paths.STATE / "results").glob("*.json"))
        self.assertEqual(len(files), 1)
        saved = json.loads(files[0].read_text())
        self.assertEqual(saved["scenario"], "e1")
        self.assertIn("web$ nginx", saved["commands"])
        log = json.loads(next((paths.BENCH / "logs").glob("*.json")).read_text())
        self.assertTrue(log["transcript"])
        rows = runner.summary(results)
        self.assertEqual(rows[0]["recovered"], 1)

    def test_a_model_that_gives_up_is_not_recovered(self):
        lab = BenchLab()
        m = models.from_preset("ollama", "lazy", "Lazy")
        with mock.patch.object(models.Model, "provider", lambda self, http=None: ScriptedModel([])):
            r = runner.run_all(lab, [m], "garage-labs", ["e1"], [7], log=lambda x: None)[0]
        self.assertFalse(r["recovered"])
        self.assertEqual(r["rank"], "F")

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError):
            runner.scenarios_for("garage-labs", ["zz"])


class TestModels(BenchDir):
    def test_recommended_list_has_ten(self):
        rec = models.recommended()
        self.assertEqual(len(rec), 10)
        self.assertTrue(all(m.model and m.style in providers.STYLES for m in rec))

    def test_add_list_remove_and_key_file_is_private(self):
        models.add(models.from_preset("openai", "gpt-x", "X"))
        self.assertEqual([m.name for m in models.load_added()], ["X"])
        models.save_secret("OPENAI_API_KEY", "sk-test")
        with mock.patch.dict(os.environ, {"OPENAI_API_KEY": ""}):
            self.assertTrue(models.load_added()[0].ready())
        self.assertEqual(models.secrets_file().stat().st_mode & 0o777, 0o600)
        self.assertTrue(models.remove("X"))
        self.assertEqual(models.load_added(), [])

    def test_local_ai_is_found(self):
        def http(url, body, headers, **kw):
            if "11434" in url:
                return {"models": [{"name": "qwen3:8b"}]}
            raise providers.ProviderError("down")
        found = models.detect_local(http)
        self.assertEqual([m.model for m in found], ["qwen3:8b"])
        self.assertEqual(found[0].base_url, "http://localhost:11434/v1")

    def test_wizard_adds_a_model_from_the_list(self):
        ollama = str(list(models.PRESETS).index("ollama") + 1)
        answers = iter([ollama, "2", ""])   # ollama, second model, default name
        def http(url, body, headers, **kw):
            return {"data": [{"id": "llama-a"}, {"id": "qwen-b"}]}
        m = wizard.add_model(inp=lambda p: next(answers), out=lambda *a: None,
                             secret=lambda p: "", http=http)
        self.assertEqual((m.model, m.name), ("qwen-b", "qwen-b"))
        self.assertEqual(models.load_added()[0].base_url, "http://localhost:11434/v1")

    def test_pick_refuses_more_than_ten_and_models_without_keys(self):
        ready = [models.from_preset("ollama", f"m{i}", f"M{i}") for i in range(12)]
        locked = models.from_preset("openai", "gpt-y", "Y")
        answers = iter([" ".join(str(i) for i in range(1, 13)), "13 1 2"])
        with mock.patch.dict(os.environ, {"OPENAI_API_KEY": ""}):
            picked = wizard.pick(ready + [locked], inp=lambda p: next(answers), out=lambda *a: None)
        self.assertEqual([m.name for m in picked], ["M0", "M1"])


class TestProviders(StateDir):
    """Each API style sends the right request and reads tool calls back."""

    def fake(self, answer):
        sent = {}
        def http(url, body=None, headers=None, **kw):
            sent.update(url=url, body=body, headers=headers)
            return answer
        return http, sent

    def test_openai_compatible(self):
        http, sent = self.fake({"choices": [{"message": {"role": "assistant", "content": None, "tool_calls": [
            {"id": "c1", "type": "function", "function": {"name": "run_command",
                                                          "arguments": "{\"node\": \"web\", \"command\": \"ps\"}"}}]}}],
            "usage": {"prompt_tokens": 10, "completion_tokens": 3}})
        p = providers.make("openai", "gpt-x", "k", "https://api.example/v1", http=http)
        p.start("sys", "go")
        r = p.step(tools.SPECS)
        self.assertEqual(sent["url"], "https://api.example/v1/chat/completions")
        self.assertEqual(sent["headers"]["Authorization"], "Bearer k")
        self.assertEqual(sent["body"]["tools"][0]["type"], "function")
        self.assertEqual((r.calls[0].name, r.calls[0].args["node"], r.tokens_in), ("run_command", "web", 10))
        p.add_results([(r.calls[0], "ok")])
        self.assertEqual(p.messages[-1], {"role": "tool", "tool_call_id": "c1", "content": "ok"})

    def test_anthropic(self):
        http, sent = self.fake({"content": [{"type": "text", "text": "checking"},
                                            {"type": "tool_use", "id": "t1", "name": "read_alerts", "input": {}}],
                                "usage": {"input_tokens": 7, "output_tokens": 2}})
        p = providers.make("anthropic", "claude-x", "k", http=http)
        p.start("sys", "go")
        r = p.step(tools.SPECS)
        self.assertEqual(sent["url"], "https://api.anthropic.com/v1/messages")
        self.assertEqual(sent["headers"]["x-api-key"], "k")
        self.assertIn("input_schema", sent["body"]["tools"][0])
        self.assertEqual((r.text, r.calls[0].name, r.tokens_out), ("checking", "read_alerts", 2))
        p.add_results([(r.calls[0], "2/4")])
        self.assertEqual(p.messages[-1]["content"][0]["tool_use_id"], "t1")

    def test_gemini(self):
        http, sent = self.fake({"candidates": [{"content": {"role": "model", "parts": [
            {"functionCall": {"name": "read_ticket", "args": {}}, "thoughtSignature": "abc"}]}}],
            "usageMetadata": {"promptTokenCount": 5, "candidatesTokenCount": 1}})
        p = providers.make("gemini", "gemini-x", "k", http=http)
        p.start("sys", "go")
        r = p.step(tools.SPECS)
        self.assertTrue(sent["url"].endswith("/models/gemini-x:generateContent"))
        self.assertEqual(sent["headers"]["x-goog-api-key"], "k")
        self.assertEqual(r.calls[0].name, "read_ticket")
        self.assertEqual(p.contents[-1]["parts"][0]["thoughtSignature"], "abc")   # sent back unchanged
        p.add_results([(r.calls[0], "ticket")])
        self.assertEqual(p.contents[-1]["parts"][0]["functionResponse"]["name"], "read_ticket")

    def test_github_models_list_comes_from_the_catalog(self):
        http, sent = self.fake([{"id": "openai/gpt-4.1"}, {"id": "meta/llama-4"}])
        p = providers.make("openai", "x", "t", "https://models.github.ai/inference", http=http)
        self.assertEqual(p.list_models(), ["meta/llama-4", "openai/gpt-4.1"])
        self.assertEqual(sent["url"], "https://models.github.ai/catalog/models")

    def test_unknown_style(self):
        with self.assertRaises(providers.ProviderError):
            providers.make("telepathy", "x")


class TestBenchCommand(BenchDir):
    def test_outage_bench_runs_and_prints_a_table(self):
        lab = BenchLab()
        models.add(models.from_preset("ollama", "tiny", "Tiny"))
        with mock.patch.object(models.Model, "provider", lambda self, http=None: ScriptedModel(GOOD)), \
             mock.patch.object(models, "detect_local", lambda http=None: []):
            rc, out = self.run_cli("bench", "--model", "Tiny", "--scenario", "e1", "--seeds", "5", "-y", lab=lab)
        self.assertEqual(rc, 0)
        self.assertIn("1 model(s) x 1 scenario(s) x 1 seed(s) = 1 run(s)", out)
        self.assertIn("RECOVERED", out)
        self.assertIn("Tiny", out.split("Model")[-1])

    def test_model_without_key_is_refused(self):
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": ""}), \
             mock.patch.object(models, "detect_local", lambda http=None: []):
            rc, out = self.run_cli("bench", "--model", "Claude Opus 5.5", "-y", lab=BenchLab())
        self.assertEqual(rc, 2)
        self.assertIn("ANTHROPIC_API_KEY", out)


class TestMCP(BenchDir):
    def talk(self, lab, *messages, play=None):
        import io
        from bench import mcp_server
        inp = io.StringIO("".join(json.dumps(m) + "\n" for m in messages))
        out = io.StringIO()
        mcp_server.serve(lab, inp=inp, out=out, play=play)
        return [json.loads(line) for line in out.getvalue().splitlines()]

    def test_handshake_and_tool_list(self):
        replies = self.talk(BenchLab(),
                            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
                            {"jsonrpc": "2.0", "method": "notifications/initialized"},
                            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                            {"jsonrpc": "2.0", "id": 3, "method": "nope"})
        self.assertEqual(len(replies), 3)                      # no reply to the notification
        self.assertEqual(replies[0]["result"]["protocolVersion"], "2025-06-18")
        self.assertEqual([t["name"] for t in replies[1]["result"]["tools"]], tools.NAMES)
        self.assertEqual(replies[2]["error"]["code"], -32601)

    def test_an_agent_plays_over_mcp(self):
        lab = BenchLab()
        call = lambda i, name, args: {"jsonrpc": "2.0", "id": i, "method": "tools/call",
                                      "params": {"name": name, "arguments": args}}
        replies = self.talk(lab,
                            call(1, "read_ticket", {}),
                            call(2, "run_command", {"node": "web", "command": "nginx"}),
                            call(3, "read_alerts", {}),
                            call(4, "submit_report", {"rootcause": "nginx stopped", "fix": "started it"}),
                            play={"company_name": "garage-labs", "scenario_id": "e1", "seed": 4})
        texts = [r["result"]["content"][0]["text"] for r in replies]
        self.assertIn("Ticket from the user", texts[0])
        self.assertIn("recovered", texts[2])
        self.assertEqual(session.load().status, "recovered")
        self.assertIn("web$ nginx", [e["msg"] for e in session.load().events])

    def test_no_game_is_a_tool_error(self):
        replies = self.talk(BenchLab(), {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                                         "params": {"name": "read_ticket", "arguments": {}}})
        self.assertTrue(replies[0]["result"]["isError"])
