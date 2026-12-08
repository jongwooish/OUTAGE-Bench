#!/usr/bin/env python3
"""Fail if tracked files contain secrets or machine-specific data.

Standard library only, so it runs the same in CI and on your own machine:

    python3 tools/privacy_check.py
"""
import re
import subprocess
import sys

# This file and the workflow that runs it contain the patterns themselves.
SKIP = {"tools/privacy_check.py"}

PATTERNS = [
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("OpenAI-style key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}")),
    ("xAI key", re.compile(r"\bxai-[A-Za-z0-9]{20,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Linux home path", re.compile(r"/home/(?!runner\b|claude\b)[a-z_][a-z0-9_-]{1,31}/")),
    ("macOS home path", re.compile(r"/Users/[A-Za-z][A-Za-z0-9._-]+/")),
    ("Windows home path", re.compile(r"[A-Za-z]:\\\\?Users\\\\?[A-Za-z][A-Za-z0-9._-]+")),
    ("hard-coded password", re.compile(r"(?i)\b(?:password|passwd|secret)\s*[:=]\s*['\"][^'\"\s]{6,}['\"]")),
]


def tracked_files():
    out = subprocess.run(
        ["git", "ls-files", "-z"], check=True, capture_output=True
    ).stdout
    return [p for p in out.decode().split("\0") if p]


def main():
    problems = []
    for path in tracked_files():
        if path in SKIP:
            continue
        try:
            with open(path, encoding="utf-8") as fh:
                lines = fh.readlines()
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
            continue  # binary or removed file
        for no, line in enumerate(lines, 1):
            for name, rx in PATTERNS:
                if rx.search(line):
                    problems.append(f"{path}:{no}: {name}")
    if problems:
        print("Privacy check FAILED. Remove these before committing:")
        print("\n".join(f"  - {p}" for p in problems))
        return 1
    print("Privacy check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
