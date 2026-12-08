"""Run commands on the host, inside containers, or inside a container's network namespace.

All lab access goes through a Runner so tests can replace it with a fake.
"""
import os
import shlex
import shutil
import subprocess
from dataclasses import dataclass


@dataclass
class Result:
    rc: int
    out: str
    err: str = ""

    @property
    def ok(self):
        return self.rc == 0


class CommandMissing(RuntimeError):
    pass


class Runner:
    def __init__(self):
        self.sudo = [] if os.geteuid() == 0 else ["sudo"]

    # --- host -------------------------------------------------------------
    def host(self, argv, timeout=600, root=True, live=False):
        argv = (self.sudo if root else []) + list(argv)
        if live:  # stream output to the terminal (deploy logs etc.)
            rc = subprocess.call(argv, stdin=subprocess.DEVNULL)
            return Result(rc, "")
        try:
            # stdin is closed so a child never swallows commands the user pasted ahead.
            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout,
                               stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return Result(124, "", "timeout")
        return Result(p.returncode, p.stdout, p.stderr)

    def require(self, *tools):
        missing = [t for t in tools if shutil.which(t) is None]
        if missing:
            raise CommandMissing(
                "missing: " + ", ".join(missing)
                + " -> run: bash lab/01-host-setup/setup-host.sh"
            )

    # --- containers ---------------------------------------------------------
    def running(self, container):
        r = self.host(["docker", "inspect", "-f", "{{.State.Running}}", container], timeout=20)
        return r.ok and r.out.strip() == "true"

    def pid(self, container):
        r = self.host(["docker", "inspect", "-f", "{{.State.Pid}}", container], timeout=20)
        if not r.ok or not r.out.strip().isdigit() or r.out.strip() == "0":
            raise RuntimeError(f"container not running: {container}")
        return r.out.strip()

    def exec(self, container, cmd, timeout=60):
        """Run a shell command inside the container."""
        return self.host(["docker", "exec", container, "sh", "-c", cmd], timeout=timeout)

    def ns(self, container, cmd, timeout=60):
        """Run a shell command on the host inside the container's network namespace."""
        return self.host(["nsenter", "-t", self.pid(container), "-n", "sh", "-c", cmd], timeout=timeout)

    def interactive(self, container, shell="sh", env=None):
        """Open an interactive shell and wait until the player leaves it."""
        flags = [f"--env={k}={v}" for k, v in (env or {}).items()]
        argv = self.sudo + ["docker", "exec", "-it"] + flags + [container, shell]
        return subprocess.call(argv)


def quote(s):
    return shlex.quote(s)
