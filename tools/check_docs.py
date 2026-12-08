#!/usr/bin/env python3
"""Check the documentation rules of this repository.

1. Every English document `<dir>/README.md` that has a translations folder
   must have all five translations in `<dir>/README/README.<lang>.md`.
2. Every relative Markdown link must point to a file that exists.

Standard library only:  python3 tools/check_docs.py
"""
import os
import re
import sys

LANGS = ["ko", "ja", "zh-CN", "fr", "es"]
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
SKIP_DIRS = {".git", "node_modules", ".venv", "venv"}


def markdown_files():
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.endswith(".md"):
                yield os.path.normpath(os.path.join(root, name))


def main():
    errors = []

    # 1. translation parity
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        if "README.md" in files and "README" in dirs:
            for lang in LANGS:
                tr = os.path.join(root, "README", f"README.{lang}.md")
                if not os.path.isfile(tr):
                    errors.append(f"missing translation: {os.path.normpath(tr)}")

    # 2. relative links
    for md in markdown_files():
        with open(md, encoding="utf-8") as fh:
            text = fh.read()
        text = re.sub(r"```.*?```", "", text, flags=re.S)  # ignore code blocks
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            full = os.path.normpath(os.path.join(os.path.dirname(md), path))
            if not os.path.exists(full):
                errors.append(f"{md}: broken link -> {target}")

    if errors:
        print("Docs check FAILED:")
        print("\n".join(f"  - {e}" for e in errors))
        return 1
    print("Docs check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
