"""A virtual company: render its files, deploy it with containerlab, check its health."""
import json
import random
import string
import time
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from . import paths


def fill(text, values, strict=False):
    """Fill $name placeholders. Strict mode fails on unknown names (config files);
    lenient mode keeps unknown $names such as shell variables (commands)."""
    t = string.Template(text)
    return t.substitute(values) if strict else t.safe_substitute(values)


ROLES_FILE = "nodes.toml"   # node descriptions; not part of the scenario pack fingerprint


@dataclass
class Check:
    name: str
    node: str
    run: str
    expect: str | None = None
    contains: str | None = None

    def passed(self, result):
        out = result.out.strip()
        if self.expect is not None:
            return out == self.expect.strip()
        if self.contains is not None:
            return self.contains in out
        return result.ok


@dataclass
class Company:
    name: str
    title: str
    description: str
    lab: str
    folder: Path
    topology: str
    vars: dict
    files: dict
    setup: list
    health: list = field(default_factory=list)
    shell_nodes: list = field(default_factory=list)
    random: dict = field(default_factory=dict)
    roles: dict = field(default_factory=dict)     # node -> what it is, shown to players
    seed: int | None = None

    # --- naming -------------------------------------------------------------
    def container(self, node):
        return f"clab-{self.lab}-{node}"

    @property
    def run_dir(self):
        return paths.RUN / self.name

    @property
    def topo_file(self):
        return self.run_dir / "topology.clab.yml"

    def _copies(self):
        """[files] maps a source to one destination or a list of them (one copy per server)."""
        for src, dst in self.files.items():
            for one in (dst if isinstance(dst, list) else [dst]):
                yield src, one

    def describe_nodes(self):
        """'pc1 (office PC), gw (router, FRR: vtysh), ...' - names alone when no roles are given."""
        return ", ".join(f"{n} ({self.roles[n]})" if n in self.roles else n for n in self.shell_nodes)

    def is_router(self, node):
        return "vtysh" in self.roles.get(node, "")

    # --- seed -----------------------------------------------------------------
    def use_seed(self, seed):
        """Pick addresses and names for this seed. No seed = the first choice of each list."""
        self.seed = seed
        return self

    def picks(self):
        rng = random.Random(self.seed) if self.seed is not None else None
        return {k: (rng.choice(c) if rng else c[0]) for k, c in sorted(self.random.items())}

    def values(self, extra=None):
        v = self.picks()
        v.update(self.vars)
        # vars may build on picks and on each other ("$net.2", "$server_net.1")
        for _ in range(6):
            v = {k: string.Template(str(x)).safe_substitute(v) for k, x in v.items()}
        v["run"] = str(self.run_dir)
        if extra:
            v.update(extra)
        return v

    @property
    def lab_file(self):
        return self.run_dir / "lab.json"

    def lab_seed(self):
        """Seed the running lab was built with (None if unknown or built without one)."""
        try:
            return json.loads(self.lab_file.read_text())["seed"]
        except (OSError, ValueError, KeyError):
            return None

    # --- build --------------------------------------------------------------
    def render(self, extra=None):
        """Write topology and config files into the run folder."""
        values = self.values(extra)
        self.run_dir.mkdir(parents=True, exist_ok=True)
        topo = (self.folder / self.topology).read_text(encoding="utf-8")
        self.topo_file.write_text(fill(topo, values, strict=True), encoding="utf-8")
        for src, dst in self._copies():
            text = (self.folder / "config" / src).read_text(encoding="utf-8")
            target = self.run_dir / fill(dst, values, strict=True)
            target.parent.mkdir(parents=True, exist_ok=True)
            # A scenario may have changed permissions in the last game: restore them
            # before writing, or a non-root user could not overwrite the file.
            target.parent.chmod(0o755)
            if target.exists():
                target.chmod(0o644)
            target.write_text(fill(text, values, strict=True), encoding="utf-8")
            target.chmod(0o644)
        return self.topo_file

    def deploy(self, runner, extra=None):
        runner.require("docker", "containerlab", "nsenter")
        self.render(extra)
        r = runner.host(["containerlab", "deploy", "-t", str(self.topo_file), "--reconfigure"], live=True)
        if not r.ok:
            raise RuntimeError("containerlab deploy failed")
        self.configure(runner, extra)
        self.lab_file.write_text(json.dumps({"seed": self.seed}))

    def destroy(self, runner):
        if not self.topo_file.exists():
            return
        runner.host(["containerlab", "destroy", "-t", str(self.topo_file), "--cleanup"], live=True)

    def configure(self, runner, extra=None):
        values = self.values(extra)
        for step in self.setup:
            node, cmd = step["node"], fill(step["run"], values)
            c = self.container(node)
            r = runner.ns(c, cmd) if step.get("type", "exec") == "ns" else runner.exec(c, cmd)
            if not r.ok:
                raise RuntimeError(f"setup failed on {node}: {cmd}\n{r.err.strip()}")

    def is_up(self, runner):
        nodes = {s["node"] for s in self.setup} | {c.node for c in self.health}
        return bool(nodes) and all(runner.running(self.container(n)) for n in nodes)

    def lab_id(self, runner):
        """Container IDs of all nodes. They change whenever the lab is rebuilt."""
        nodes = sorted({s["node"] for s in self.setup} | {c.node for c in self.health})
        r = runner.host(["docker", "inspect", "-f", "{{.Id}}"] + [self.container(n) for n in nodes], timeout=30)
        return r.out.strip() if r.ok else ""

    # --- health -------------------------------------------------------------
    def checks(self, extra=None, more=()):
        """Company health checks plus any extra checks a scenario adds (`more`)."""
        values = self.values(extra)
        raw = list(self.health) + [Check(**m) if isinstance(m, dict) else m for m in more]
        return [
            Check(
                name=fill(c.name, values),
                node=c.node,
                run=fill(c.run, values),
                expect=fill(c.expect, values) if c.expect is not None else None,
                contains=fill(c.contains, values) if c.contains is not None else None,
            )
            for c in raw
        ]

    def run_checks(self, runner, extra=None, checks=None, more=()):
        results = []
        for c in checks if checks is not None else self.checks(extra, more):
            try:
                r = runner.exec(self.container(c.node), c.run, timeout=20)
                results.append((c, c.passed(r)))
            except RuntimeError:
                results.append((c, False))
        return results

    def wait_healthy(self, runner, timeout=120, interval=3, extra=None, sleep=time.sleep, more=()):
        deadline = time.monotonic() + timeout
        while True:
            results = self.run_checks(runner, extra, more=more)
            if all(ok for _, ok in results):
                return True, results
            if time.monotonic() >= deadline:
                return False, results
            sleep(interval)


def _roles(folder):
    f = folder / ROLES_FILE
    return tomllib.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def load(name):
    folder = paths.COMPANIES / name
    f = folder / "company.toml"
    if not f.exists():
        raise FileNotFoundError(f"unknown company: {name} (see: outage list)")
    d = tomllib.loads(f.read_text(encoding="utf-8"))
    return Company(
        name=d["name"],
        title=d.get("title", d["name"]),
        description=d.get("description", ""),
        lab=d["lab"],
        folder=folder,
        topology=d.get("topology", "topology.clab.yml"),
        vars=d.get("vars", {}),
        files=d.get("files", {}),
        setup=d.get("setup", []),
        health=[Check(**h) for h in d.get("health", [])],
        shell_nodes=d.get("shell_nodes", []),
        random=d.get("random", {}),
        roles=_roles(folder),
    )


def available():
    if not paths.COMPANIES.exists():
        return []
    return sorted(p.name for p in paths.COMPANIES.iterdir() if (p / "company.toml").exists())
