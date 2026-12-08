# Security Policy

## Reporting a vulnerability

Please **do not open a public issue** for security problems.

Use GitHub's private reporting instead: **Security → Report a vulnerability** on this repository.

Include what you found, how to reproduce it and what an attacker could do with it. You will get an answer as soon as possible.

## Scope

- The lab and benchmark run commands inside isolated containers. A way for a player (person or AI) to reach the host, the internet or another session is a security issue.
- Leaked secrets in the repository (keys, tokens, passwords) are security issues.

## Never commit secrets

API keys belong in your own machine or in GitHub Secrets, never in files. The `privacy-check` workflow blocks common key formats and machine-specific paths.
