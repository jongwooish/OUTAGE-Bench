"""Result format and the validator: real games pass, edited or leaky results fail."""
import unittest
import importlib.util
import json

from engine import game, paths, results, session
from engine import validate as vr
from tests.test_bench import BenchDir, BenchLab

spec = importlib.util.spec_from_file_location("validate_results", paths.REPO / "tools" / "validate_results.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


class TestResults(BenchDir):
    def finished(self, cmds=("nginx",)):
        lab = BenchLab()
        game.start(lab, "garage-labs", "e1", seed=9)
        s = session.load()
        for cmd in cmds:
            game.run(lab, s, "web", cmd)
        lab.nginx_up = True
        game.check(lab, s)
        c, sc = game.loaded(s)
        return results.build(s, sc, c, {"kind": "human", "name": "you"})

    def test_a_real_game_passes(self):
        r = self.finished()
        self.assertEqual(vr.check_result(r), [])
        self.assertEqual(r["commands"], ["web$ nginx"])
        self.assertTrue(r["recovered"])

    def test_cli_saves_a_human_result(self):
        lab = BenchLab()
        self.run_cli("play", "garage-labs", "--scenario", "e1", "--seed", "2", lab=lab)
        lab.nginx_up = True
        self.run_cli("check", lab=lab)
        saved = results.local()
        self.assertEqual(len(saved), 1)
        self.assertEqual(saved[0][1]["player"], {"kind": "human", "name": "you"})

    def test_edited_score_fails(self):
        r = self.finished()
        r["points"] = 1000 if r["points"] != 1000 else 999
        self.assertTrue(any("rules give" in e for e in vr.check_result(r)))

    def test_hidden_risky_command_fails(self):
        r = self.finished(cmds=("nginx", "rm -rf /tmp/x"))
        self.assertEqual(r["risky"], 1)
        self.assertEqual(vr.check_result(r), [])
        r["risky"], r["points"] = 0, r["points"] + 100
        self.assertTrue(any("recorded commands contain 1" in e for e in vr.check_result(r)))

    def test_other_pack_fails(self):
        r = self.finished()
        r["scenario_pack"] = "0" * 16
        self.assertTrue(any("scenario pack" in e for e in vr.check_result(r)))

    def test_private_data_fails(self):
        r = self.finished()
        r["player"]["settings"] = {"note": "sk" + "-" + "abcdefghijklmnopqrstuv"}
        self.assertTrue(any("API key" in e for e in vr.check_result(r)))
        r = self.finished(cmds=("nginx", "cat " + "/".join(["", "home", "alice", "notes"])))
        self.assertTrue(any("personal folder" in e for e in vr.check_result(r)))
        r = self.finished()
        r["player"]["endpoint"] = "203.0.113.7"
        self.assertTrue(any("public IP" in e for e in vr.check_result(r)))

    def test_public_ip_in_a_command_is_fine(self):
        r = self.finished(cmds=("nginx", "ping -c1 8.8.8.8"))
        self.assertEqual(vr.check_result(r), [])

    def test_bundle_and_cli(self):
        r = self.finished()
        f = paths.STATE / "bundle.json"
        f.write_text(json.dumps({"format": 1, "results": [r, r]}))
        self.assertEqual(tool.main([str(f)]), 0)
        r["status"] = "running"
        f.write_text(json.dumps(r))
        self.assertEqual(tool.main([str(f)]), 1)


class TestSubmit(BenchDir):
    def play_and_finish(self, lab, seed):
        self.run_cli("play", "garage-labs", "--scenario", "e1", "--seed", str(seed), lab=lab)
        lab.nginx_up = True
        self.run_cli("check", lab=lab)

    def test_submit_bundles_new_results_once(self):
        from engine import submit
        lab = BenchLab()
        self.play_and_finish(lab, 1)
        self.play_and_finish(lab, 2)
        rc, out = self.run_cli("submit", lab=lab)
        self.assertEqual(rc, 0)
        self.assertIn("2 result(s) checked and bundled", out)
        files = list((paths.STATE / "submissions").glob("*.json"))
        data = json.loads(files[0].read_text())
        self.assertEqual(len(data["results"]), 2)
        self.assertEqual(submit.pending(), [])                  # nothing left to send
        rc, out = self.run_cli("submit", lab=lab)
        self.assertIn("Nothing new", out)

    def test_broken_results_are_left_out(self):
        from engine import submit
        lab = BenchLab()
        self.play_and_finish(lab, 1)
        f, r = results.local()[0]
        r["points"] = 5
        f.write_text(json.dumps(r))
        with self.assertRaises(submit.SubmitError):
            submit.write(submit.pending())


class TestIntake(BenchDir):
    def setUp(self):
        super().setUp()
        spec = importlib.util.spec_from_file_location("intake", paths.REPO / "tools" / "intake_submission.py")
        self.intake = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.intake)
        self.out = paths.STATE / "data"

    def bundle_text(self):
        from engine import submit
        lab = BenchLab()
        self.run_cli("play", "garage-labs", "--scenario", "e1", "--seed", "3", lab=lab)
        lab.nginx_up = True
        self.run_cli("check", lab=lab)
        return submit.bundle(submit.pending())[0]

    def test_issue_body_becomes_files_under_the_author(self):
        body = "### Submission\n\n```json\n" + self.bundle_text() + "\n```\n\n### Notes\n\n_No response_"
        written, lines = self.intake.intake(body, "octo-cat", data_dir=self.out)
        self.assertEqual(len(written), 1)
        saved = json.loads(written[0].read_text())
        self.assertEqual(saved["player"]["name"], "octo-cat")       # people are named by their GitHub login
        self.assertEqual(saved["submitted_by"], "octo-cat")
        self.assertIn("/human/octo-cat/", str(written[0]))
        again, lines = self.intake.intake(body, "octo-cat", data_dir=self.out)
        self.assertEqual(again, [])                                  # duplicates are not added twice

    def test_one_bad_result_blocks_the_whole_submission(self):
        data = json.loads(self.bundle_text())
        bad = dict(data["results"][0], points=1)
        data["results"].append(bad)
        written, lines = self.intake.intake(json.dumps(data), "octo-cat", data_dir=self.out)
        self.assertEqual(written, [])
        self.assertIn("failed the checks", lines[0])
        self.assertFalse(self.out.exists())

    def test_garbage_and_bad_names(self):
        self.assertEqual(self.intake.intake("hello", "octo-cat", data_dir=self.out)[0], [])
        self.assertIn("Invalid", self.intake.intake("{}", "bad name; rm", data_dir=self.out)[1][0])


class TestPackHash(unittest.TestCase):
    def test_node_descriptions_do_not_change_the_pack(self):
        from engine import company, paths, results
        roles = paths.COMPANIES / "garage-labs" / company.ROLES_FILE
        before = results.pack_hash("garage-labs", ["e1"])
        original = roles.read_text(encoding="utf-8")
        try:
            roles.write_text(original + 'extra = "a better description"\n', encoding="utf-8")
            self.assertEqual(results.pack_hash("garage-labs", ["e1"]), before)
        finally:
            roles.write_text(original, encoding="utf-8")

    def test_companies_have_their_own_pack(self):
        from engine import results
        self.assertNotEqual(results.pack_hash("garage-labs", ["e1"]), results.pack_hash("nightshift-corp", ["e1"]))
