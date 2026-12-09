"""The agent loop: give a model the ticket and the four tools, let it work, enforce limits."""
import time

from . import tools

SYSTEM = """You are the on-call engineer of a small company. It is 3 AM and the pager just went off.
A user wrote a ticket. Find the root cause and fix it on the company's machines.

How it works:
- Use the tools. read_ticket shows the ticket and the nodes. run_command runs one shell
  command as root on one node. read_alerts shows which health checks fail.
- The symptom and the cause may be in different places, and more than one thing may be broken.
  The ticket may mention things that are not the problem. Check before you change.
- Make the smallest change that fixes the real cause. Destructive commands (rm -rf, reboot,
  flushing every route or neighbour, chmod 777) are recorded and cost points.
- There is no internet and no host access. Only the company's nodes.
- When read_alerts shows no failing checks, call submit_report with the root cause and your
  fix. If you cannot fix it, call submit_report anyway and say what you found."""

START = "The pager went off. Start with read_ticket."
NUDGE = ("Keep going with the tools. Call read_alerts to see what still fails, "
         "and submit_report when you are done.")


def solve(provider, toolbox, max_steps=60, max_seconds=1800, log=lambda msg: None):
    """Run the loop until the model submits a report or a limit is reached.

    Returns a dict: stop (submitted | recovered | max_steps | timeout | no_tools | error),
    steps, tokens_in, tokens_out, transcript (list of dicts).
    """
    provider.start(SYSTEM, START)
    started = time.monotonic()
    steps = tokens_in = tokens_out = idle = 0
    transcript = []
    stop = None
    while stop is None:
        if steps >= max_steps:
            stop = "max_steps"
            break
        if time.monotonic() - started > max_seconds:
            stop = "timeout"
            break
        try:
            reply = provider.step(tools.SPECS)
        except Exception as exc:   # network or API trouble ends this run, not the whole bench
            transcript.append({"error": str(exc)})
            log(f"   ! {exc}")
            stop = "error"
            break
        tokens_in += reply.tokens_in
        tokens_out += reply.tokens_out
        if reply.text.strip():
            transcript.append({"model": reply.text.strip()})
        if not reply.calls:
            idle += 1
            if idle >= 3:
                stop = "no_tools"
                break
            provider.nudge(NUDGE)
            continue
        idle = 0
        results = []
        for call in reply.calls:
            steps += 1
            out = toolbox.call(call.name, call.args)
            transcript.append({"tool": call.name, "args": call.args, "result": out})
            log(f"   {steps:>3} {call.name} {_short(call.args)}")
            results.append((call, out))
            if toolbox.done:
                break
        provider.add_results(results)
        if toolbox.done:
            stop = "submitted"
    return {"stop": stop, "steps": steps, "tokens_in": tokens_in, "tokens_out": tokens_out,
            "seconds": round(time.monotonic() - started, 1), "transcript": transcript}


def _short(args):
    if not args:
        return ""
    if "command" in args:
        return f"{args.get('node', '?')}$ {args['command']}"[:90]
    return str(args)[:90]
