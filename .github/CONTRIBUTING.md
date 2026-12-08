# Contributing to OUTAGE-Bench

Thanks for your interest! OUTAGE-Bench is preparing v0.1, so the structure may still change.

## Ways to help

- 🐞 Report bugs and unclear steps
- 🧩 Suggest outage scenarios (your own work only)
- 📊 Submit benchmark results
- 🌍 Improve translations

Start with the [issue guide](issue-guide/README.md).

## Rules

1. **Documentation is written in 6 languages:** English (default), Korean, Japanese, Simplified Chinese, French and Spanish.
   - English: `<section>/README.md`
   - Others: `<section>/README/README.<ko|ja|zh-CN|fr|es>.md`
   - When you change one language, keep the same sections and numbers in all six. `tools/check_docs.py` checks that every translation exists.
2. **No secrets, no personal data.** Run `python3 tools/privacy_check.py` before you commit.
3. **Shell scripts pass shellcheck** (`shellcheck -S warning`).
4. **Scenarios are original.** Do not copy competition tasks, exams or course material.
5. **Results are never edited by hand.** Leaderboard numbers come from result files only.

## Local checks

```bash
python3 tools/privacy_check.py
python3 tools/check_docs.py
shellcheck -S warning $(git ls-files '*.sh')
```
