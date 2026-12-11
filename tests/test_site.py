"""The leaderboard builder: badges by folder, only public fields, risky lines marked."""
import importlib.util
import json
import tempfile
from pathlib import Path

from engine import paths
from tests.test_bench import BenchDir
from tests.test_results import TestResults

spec = importlib.util.spec_from_file_location("build_site", paths.REPO / "tools" / "build_site.py")
bs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bs)


class TestSite(BenchDir):
    finished = TestResults.finished

    def test_build(self):
        r = self.finished(cmds=("nginx", "rm -rf /tmp/x"))
        r["secret_note"] = "not for the site"
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "results"
            for folder in ("official", "community/octo", "human/octo"):
                (root / folder).mkdir(parents=True)
                (root / folder / "a.json").write_text(json.dumps(r))
            out, n = bs.build(Path(d) / "site", root)
            self.assertEqual(n, 3)
            data = json.loads((out / "data.json").read_text())
            badges = {x["id"]: x["badge"] for x in data["results"]}
            self.assertEqual(badges, {"official/a": "official", "community/octo/a": "community", "human/octo/a": "human"})
            one = data["results"][0]
            self.assertNotIn("secret_note", one)
            self.assertEqual(one["risky_commands"], ["web$ rm -rf /tmp/x"])
            for page in ("index.html", "replay.html", "app.js", "i18n.json"):
                self.assertTrue((out / page).exists(), page)

    def test_designer_games_are_a_reference_record(self):
        r = self.finished()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "results"
            (root / "human" / "jongwooish").mkdir(parents=True)
            (root / "human" / "jongwooish" / "a.json").write_text(json.dumps({**r, "submitted_by": "jongwooish"}))
            out, _ = bs.build(Path(d) / "site", root)
            self.assertEqual(json.loads((out / "data.json").read_text())["results"][0]["badge"], "reference")

    def test_site_strings_exist_in_every_language(self):
        i18n = json.loads((paths.REPO / "site" / "i18n.json").read_text())
        self.assertEqual(set(i18n), {"en", "ko", "ja", "zh-CN", "fr", "es"})
        keys = set(i18n["en"])
        for lang, strings in i18n.items():
            self.assertEqual(set(strings), keys, lang)

    def test_pages_never_use_innerhtml(self):
        for js in ("app.js", "replay.js", "common.js"):
            self.assertNotIn("innerHTML", (paths.REPO / "site" / js).read_text(), js)
