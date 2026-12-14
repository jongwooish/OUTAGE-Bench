"""Engine tests with a fake lab (no Docker needed). Run: python3 -m unittest -v"""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from engine import cli, company, paths, scenario, score, session
from engine.runner import Result


class FakeLab:
    """Pretends to be a running Garage Labs. `nginx_up` flips when the scenario breaks it."""

    def __init__(self):
        self.nginx_up = True
        self.calls = []
        self.generation = 1          # bumps when the lab is rebuilt
        self.history = []            # what the player "typed" in outage shell

    def host(self, argv, timeout=600, root=True, live=False):
        self.calls.append(("host", argv))
        if argv[:2] == ["docker", "inspect"]:
            return Result(0, f"id-{self.generation}\n")
        return Result(0, "")

    def require(self, *tools):
        pass

    def running(self, container):
        return True

    def ns(self, container, cmd, timeout=60):
        self.calls.append(("ns", container, cmd))
        return Result(0, "")

    def exec(self, container, cmd, timeout=60):
        self.calls.append(("exec", container, cmd))
        if cmd == "nginx -s stop":
            self.nginx_up = False
            return Result(0, "")
        if cmd.startswith("cat /tmp/.outage_history"):
            return Result(0, "".join(line + "\n" for line in self.history))
        if cmd.startswith("command -v bash"):
            return Result(1, "")
        if "dig +short" in cmd:
            return Result(0, self.dns_answer(cmd.split()[-1]))
        if "http_code" in cmd:
            return Result(0, "200" if self.nginx_up else "000")
        if "gallery.html" in cmd:
            return Result(0, "ok\n")
        if cmd.startswith("curl"):
            return Result(0, "<p>Everything is fine.</p>" if self.nginx_up else "")
        if "nc -z" in cmd:
            return Result(0, "open\n")
        return Result(0, "")

    @staticmethod
    def dns_answer(name):
        """Answer like the lab DNS would: read the A record from the rendered zone file."""
        host, _, domain = name.partition(".")
        zone = paths.RUN / "garage-labs" / "dns" / "zones" / f"db.{domain}"
        if zone.exists():
            for line in zone.read_text().splitlines():
                parts = line.split()
                if parts[:3] == [host, "IN", "A"]:
                    return parts[3] + "\n"
        return ""

    def interactive(self, container, shell="sh", env=None):
        self.calls.append(("interactive", container, shell, env))
        return 0


class StateDir(unittest.TestCase):
    """Redirect .outage/ into a temp folder for every test."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.patches = [
            mock.patch.object(paths, "STATE", root),
            mock.patch.object(paths, "RUN", root / "run"),
            mock.patch.object(paths, "REPORTS", root / "reports"),
            mock.patch.object(paths, "SESSION", root / "session.json"),
            mock.patch("time.sleep", lambda s: None),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.tmp.cleanup()

    def run_cli(self, *argv, lab=None):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cli.main(list(argv), runner=lab)
        return rc, buf.getvalue()


class TestCompany(StateDir):
    def test_load_and_render(self):
        c = company.load("garage-labs")
        topo = c.render()
        text = topo.read_text()
        self.assertIn("name: outage-garage-labs", text)
        self.assertNotIn("$run", text)
        self.assertEqual(text.count("mtu: 1500"), 5)
        zone = (c.run_dir / "dns" / "zones" / "db.garage.lan").read_text()
        self.assertIn("$TTL 300", zone)
        self.assertIn("web     IN A    10.0.2.10", zone)
        nginx = (c.run_dir / "web" / "conf.d" / "default.conf").read_text()
        self.assertIn("try_files $uri $uri/ =404;", nginx)

    def test_nightshift_renders(self):
        c = company.load("nightshift-corp")
        text = c.render().read_text()
        self.assertIn("name: outage-nightshift-corp", text)
        self.assertNotIn("$", text)
        self.assertEqual(text.count("mtu: 1500"), 7)
        hq = (c.run_dir / "hq-r" / "frr.conf").read_text()
        self.assertIn("ip route 0.0.0.0/0 100.64.0.2", hq)
        self.assertIn("network 10.20.20.0/24 area 0", hq)
        self.assertIn("default-information originate", hq)
        br = (c.run_dir / "br-r" / "frr.conf").read_text()
        self.assertIn("network 10.20.30.0/24 area 0", br)
        self.assertIn("ospfd=yes", (c.run_dir / "br-r" / "daemons").read_text())
        nginx = (c.run_dir / "intranet" / "conf.d" / "default.conf").read_text()
        self.assertIn("# access rules", nginx)
        self.assertIn("try_files $uri $uri/ =404;", nginx)

    def test_nightshift_seed_changes_plan(self):
        a = company.load("nightshift-corp").values()
        seen = {company.load("nightshift-corp").use_seed(s).values()["staff_vlan"] for s in range(30)}
        self.assertEqual(a["staff_vlan"], "10")
        self.assertGreater(len(seen), 1)
        sw = next(st for st in company.load("nightshift-corp").setup if st["node"] == "hq-sw")
        self.assertIn("vlan_filtering 1", sw["run"])

    def test_maple_high_renders(self):
        c = company.load("maple-high")
        text = c.render().read_text()
        self.assertIn("name: outage-maple-high", text)
        self.assertNotIn("$", text)
        self.assertEqual(text.count("mtu: 1500"), 10)
        run = c.run_dir
        self.assertIn("opt router  10.30.20.1", (run / "dhcp" / "udhcpd-students.conf").read_text())
        self.assertIn("interface   eth1.10", (run / "dhcp" / "udhcpd-staff.conf").read_text())
        zone = (run / "dns" / "zones" / "db.maple.school").read_text()
        self.assertIn("sso     IN A    10.30.30.11", zone)
        self.assertIn("portal  IN A    10.30.30.10", zone)
        self.assertIn("www     IN A    198.51.100.10", (run / "dns" / "zones" / "db.example.net").read_text())
        nginx = (run / "portal" / "conf.d" / "default.conf").read_text()
        self.assertIn("set $sso http://sso.maple.school:8080;", nginx)
        self.assertIn("# video settings", nginx)
        self.assertIn("bind = 0.0.0.0", (run / "directory" / "directory.conf").read_text())
        for script in ["dhcp/maple-dhcpd.sh", "clients/dhcp-script.sh", "clients/renew.sh",
                       "directory/maple-directory.sh"]:
            self.assertTrue((run / script).read_text().startswith("#!/bin/sh"), script)

    def test_maple_high_nodes_and_checks(self):
        c = company.load("maple-high")
        self.assertEqual(set(c.shell_nodes), {s["node"] for s in c.setup})
        for node in c.shell_nodes:
            self.assertIn(node, c.roles)
        self.assertTrue(c.is_router("core-r"))
        names = [ch.name for ch in c.checks()]
        self.assertEqual(len(names), 7)
        self.assertIn("students cannot open the teacher area (403)", names)

    def test_cloudnine_renders(self):
        c = company.load("cloudnine-hosting")
        text = c.render().read_text()
        self.assertIn("name: outage-cloudnine-hosting", text)
        self.assertNotIn("$", text)
        self.assertEqual(text.count("mtu: 1500"), 10)
        run = c.run_dir
        # one source, one copy per server, so each server's settings can be changed alone
        for server in ["web1", "web2", "batch"]:
            self.assertIn("db_host = 203.0.113.31", (run / server / "app.conf").read_text())
            self.assertTrue((run / server / "cloud_app.py").exists())
        self.assertFalse((run / "batch" / "cloud-app.sh").exists())
        self.assertIn("ip route 0.0.0.0/0 100.64.0.6", (run / "edge2" / "frr.conf").read_text())
        self.assertIn("default-information originate", (run / "edge1" / "frr.conf").read_text())
        self.assertIn("app       203.0.113.0/24", (run / "db" / "pg_hba.conf").read_text())
        self.assertIn("server 203.0.113.22:8080;", (run / "lb" / "conf.d" / "default.conf").read_text())

    def test_cloudnine_nodes_and_checks(self):
        c = company.load("cloudnine-hosting")
        self.assertEqual(set(c.shell_nodes), {s["node"] for s in c.setup})
        for node in c.shell_nodes:
            self.assertIn(node, c.roles)
        self.assertEqual(len(c.checks()), 7)

    def test_nodes_are_described(self):
        c = company.load("nightshift-corp")
        self.assertIn("hq-r (HQ router, FRR: use vtysh)", c.describe_nodes())
        self.assertTrue(c.is_router("br-r"))
        self.assertFalse(c.is_router("hq-sw"))
        for node in c.shell_nodes:
            self.assertIn(node, c.roles)
        self.assertEqual(set(c.shell_nodes), {s["node"] for s in c.setup})

    def test_render_restores_permissions(self):
        c = company.load("garage-labs")
        c.render()
        page = c.run_dir / "web" / "html" / "index.html"
        page.chmod(0o000)
        page.parent.chmod(0o700)
        c.render()
        self.assertEqual(page.stat().st_mode & 0o777, 0o644)
        self.assertEqual(page.parent.stat().st_mode & 0o777, 0o755)

    def test_render_never_touches_repository(self):
        c = company.load("garage-labs")
        c.render()
        self.assertTrue(str(c.run_dir).startswith(self.tmp.name))

    def test_checks_are_filled(self):
        c = company.load("garage-labs")
        names = [ch.name for ch in c.checks()]
        self.assertIn("web.garage.lan resolves to 10.0.2.10", names)
        self.assertTrue(all("$" not in ch.run.replace("'%{http_code}'", "") for ch in c.checks()))

    def test_setup_keeps_shell_variables(self):
        c = company.load("garage-labs")
        lab = FakeLab()
        c.configure(lab)
        sw = [cmd for kind, cont, cmd in [x for x in lab.calls if x[0] == "ns"] if cont.endswith("-sw")][0]
        self.assertIn("ip link set $i master br0", sw)

    def test_deploy_remembers_the_seed(self):
        c = company.load("garage-labs").use_seed(1234)
        c.deploy(FakeLab())
        self.assertEqual(company.load("garage-labs").lab_seed(), 1234)

    def test_every_node_is_cut_off_from_management(self):
        c = company.load("garage-labs")
        lab = FakeLab()
        c.configure(lab)
        down = {cont.rsplit("-", 1)[1] for kind, cont, cmd in [x for x in lab.calls if x[0] == "ns"]
                if cmd == "ip link set eth0 down"}
        self.assertEqual(down, {"pc1", "gw", "sw", "web", "dns", "db"})

    def test_seed_changes_the_address_plan(self):
        c = company.load("garage-labs")
        plain = c.use_seed(None).values()
        self.assertEqual(plain["web_ip"], "10.0.2.10")
        seen = {company.load("garage-labs").use_seed(n).values()["web_ip"] for n in range(30)}
        self.assertGreater(len(seen), 3)
        a = company.load("garage-labs").use_seed(5).values()
        b = company.load("garage-labs").use_seed(5).values()
        self.assertEqual(a, b)

    def test_seeded_render_uses_seeded_names(self):
        c = company.load("garage-labs").use_seed(99)
        v = c.values()
        c.render()
        zone = (c.run_dir / "dns" / "zones" / f"db.{v['domain']}").read_text()
        self.assertIn(v["web_ip"], zone)
        self.assertNotIn("$", zone.replace("$TTL", ""))

    def test_check_expectations(self):
        chk = company.Check(name="x", node="pc1", run="true", expect="200")
        self.assertTrue(chk.passed(Result(0, "200\n")))
        self.assertFalse(chk.passed(Result(0, "000")))
        chk = company.Check(name="x", node="pc1", run="true")
        self.assertTrue(chk.passed(Result(0, "")))
        self.assertFalse(chk.passed(Result(1, "")))


class TestScenario(StateDir):
    def test_all_scenarios_load(self):
        for name in company.available():
            for sc in scenario.for_company(name):
                self.assertTrue(sc.ticket and sc.hints and sc.rootcause, sc.key)

    def test_garage_labs_has_two_easy_two_normal_one_hard(self):
        levels = [sc.difficulty for sc in scenario.for_company("garage-labs")]
        self.assertEqual(sorted(levels), ["easy", "easy", "hard", "normal", "normal"])

    def test_every_level_has_a_scenario(self):
        levels = {sc.difficulty for sc in scenario.for_company("garage-labs")}
        self.assertEqual(levels, set(scenario.LEVELS))

    def test_harder_levels_have_more_free_time(self):
        by = {sc.difficulty: sc.grace for sc in scenario.for_company("garage-labs")}
        self.assertLess(by["easy"], by["normal"])
        self.assertLess(by["normal"], by["hard"])

    def test_inject_fills_vars_but_keeps_shell_syntax(self):
        c = company.load("garage-labs")
        n1 = scenario.pick("garage-labs", "n1")
        dns = company.fill(n1.inject[0]["run"], c.values())
        self.assertIn("10.0.2.100", dns)
        self.assertIn("/etc/bind/zones/db.garage.lan", dns)
        self.assertIn("${p#/proc/}", dns)

    def test_texts_use_the_game_addresses(self):
        c = company.load("garage-labs").use_seed(99)
        v = c.values()
        n1 = scenario.pick("garage-labs", "n1").filled(v)
        self.assertIn(f"{v['web_ip']}/32", n1.fix)
        self.assertNotIn("10.0.2.10", n1.fix)
        for sc in scenario.for_company("garage-labs"):
            f = sc.filled(v)
            for text in [f.rootcause, f.fix, *f.hints]:
                self.assertNotIn("$", text, sc.key)

    def test_tickets_do_not_name_the_cause(self):
        words = ["nginx", "mtu", "blackhole", "route", "zone", "semicolon", "permission", "chmod", "arp", "mac ", "hosts", "neighbor"]
        for sc in scenario.for_company("garage-labs"):
            for w in words:
                self.assertNotIn(w, sc.ticket.lower(), f"{sc.key}: {w}")

    def test_pick_by_level_is_seeded(self):
        a = scenario.pick("garage-labs", level="easy", seed=42)
        b = scenario.pick("garage-labs", level="easy", seed=42)
        self.assertEqual(a.id, b.id)


class TestScenarioChecker(unittest.TestCase):
    def setUp(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("check_scenarios", paths.REPO / "tools" / "check_scenarios.py")
        self.cs = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.cs)

    def test_shipped_scenarios_and_example_pass(self):
        files = sorted(paths.SCENARIOS.glob("*/*.toml")) + [paths.REPO / "examples" / "custom-scenario" / "x1.toml"]
        for f in files:
            errors, _ = self.cs.check_file(f)
            self.assertEqual(errors, [], f.name)

    def test_common_mistakes_are_caught(self):
        bad = """id = "e9"
company = "garage-labs"
difficulty = "easy"
ticket = "nginx is down"
rootcause = "x"
fix = "set $wbe_ip"
prevention = "y"

[[inject]]
node = "web"
run = "true"
hints = ["swallowed by the inject table"]
"""
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "e9.toml"
            f.write_text(bad)
            errors, _ = self.cs.check_file(f)
            self.assertTrue(any("top-level keys must come before" in e for e in errors), errors)
            f.write_text(bad.replace('hints = ["swallowed by the inject table"]\n', "").replace(
                'prevention = "y"\n', 'prevention = "y"\nhints = ["a", "b", "c"]\n'))
            errors, _ = self.cs.check_file(f)
            self.assertTrue(any("names a cause" in e for e in errors), errors)
            self.assertTrue(any("$wbe_ip" in e for e in errors), errors)


class TestScore(unittest.TestCase):
    def test_score(self):
        self.assertEqual(score.score(30, 0), (1000, "S"))
        self.assertEqual(score.score(60 + 200, 0)[0], 900)
        self.assertEqual(score.score(30, 1), (850, "A"))
        self.assertEqual(score.score(30, 0, recovered=False), (0, "F"))
        self.assertEqual(score.fmt_time(151), "2m 31s")

    def test_risky(self):
        self.assertEqual(score.score(30, 0, risky=2)[0], 800)

    def test_grace(self):
        self.assertEqual(score.score(300, 0, grace=300)[0], 1000)
        self.assertEqual(score.score(400, 0, grace=300)[0], 950)


class TestGame(StateDir):
    def test_full_game(self):
        lab = FakeLab()
        rc, out = self.run_cli("play", "garage-labs", "--scenario", "e1", "--seed", "7", lab=lab)
        self.assertEqual(rc, 0, out)
        self.assertIn("Our website is down", out)
        self.assertFalse(lab.nginx_up)

        rc, out = self.run_cli("check", lab=lab)
        self.assertEqual(rc, 1)
        self.assertIn("3/5 checks passing", out)

        rc, out = self.run_cli("hint", lab=lab)
        self.assertIn("Hint 1/3", out)

        lab.nginx_up = True  # the player starts nginx
        rc, out = self.run_cli("check", lab=lab)
        self.assertEqual(rc, 0, out)
        self.assertIn("RECOVERED!", out)

        s = session.load()
        self.assertEqual(s.status, "recovered")
        self.assertEqual(s.hints_used, 1)
        report_text = Path(s.report).read_text()
        self.assertIn("## Root cause", report_text)
        self.assertIn("nginx", report_text)

    def test_giveup(self):
        lab = FakeLab()
        self.run_cli("play", "garage-labs", "--scenario", "e1", lab=lab)
        rc, out = self.run_cli("giveup", lab=lab)
        self.assertEqual(rc, 0)
        self.assertIn("Root cause:", out)
        self.assertEqual(session.load().rank, "F")

    def test_answer_is_not_printed_when_playing(self):
        lab = FakeLab()
        _, out = self.run_cli("play", "garage-labs", "--scenario", "e1", lab=lab)
        self.assertNotIn("nginx", out)

    def test_rebuilt_lab_is_not_a_recovery(self):
        lab = FakeLab()
        self.run_cli("play", "garage-labs", "--scenario", "e1", lab=lab)
        lab.generation += 1      # someone ran lab reset
        lab.nginx_up = True      # ...so everything looks healthy again
        rc, out = self.run_cli("check", lab=lab)
        self.assertEqual(rc, 1)
        self.assertIn("does not count", out)
        self.assertEqual(session.load().status, "void")

    def test_shell_history_is_recorded_and_risky_costs_points(self):
        lab = FakeLab()
        self.run_cli("play", "garage-labs", "--scenario", "e1", lab=lab)
        lab.history = ["ps", "rm -rf /tmp/cache", "exit"]
        _, out = self.run_cli("shell", "web", lab=lab)
        self.assertIn("2 commands recorded", out)
        lab.history += ["nginx -t"]
        self.run_cli("shell", "web", lab=lab)      # only the new line is added
        s = session.load()
        self.assertEqual([e["msg"] for e in s.events if e["type"] == "cmd"],
                         ["web$ ps", "web$ rm -rf /tmp/cache", "web$ nginx -t"])
        self.assertEqual(s.risky, ["web$ rm -rf /tmp/cache"])
        lab.nginx_up = True
        _, out = self.run_cli("check", lab=lab)
        self.assertIn("Risky: 1", out)
        self.assertEqual(session.load().points, 900)
        self.assertIn("| Risky actions | 1 |", Path(session.load().report).read_text())

    def test_run_command_is_recorded(self):
        lab = FakeLab()
        self.run_cli("play", "garage-labs", "--scenario", "e1", lab=lab)
        self.run_cli("run", "web", "nginx", "-t", lab=lab)
        self.assertIn(("exec", "clab-outage-garage-labs-web", "nginx -t"), lab.calls)
        self.assertIn("web$ nginx -t", [e["msg"] for e in session.load().events])

    def test_unknown_company(self):
        rc, out = self.run_cli("play", "nowhere", lab=FakeLab())
        self.assertEqual(rc, 1)
        self.assertIn("unknown company", out)


if __name__ == "__main__":
    unittest.main()
