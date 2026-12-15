# Publishing checklist

This file is for the repository maintainer. Complete it before announcing a public release.

## 1. Create the repository

Suggested repository name: `statussprout`.

Suggested GitHub description:

> Private, local-first uptime monitoring for websites and public APIs. No accounts, telemetry, or hosted dashboard.

Suggested topics:

`uptime-monitoring` · `website-monitoring` · `api-monitoring` · `self-hosted` · `local-first` · `privacy` · `python` · `sqlite`

Replace `YOUR_GITHUB_USERNAME` in `README.md` with the real repository owner. In `statussprout/config.py`, replace the default repository value with `owner/statussprout` so release checks work for normal installs:

```python
GITHUB_REPOSITORY = os.environ.get(
    "STATUSSPROUT_GITHUB_REPOSITORY", "owner/statussprout"
).strip()
```

Keep the environment variable override for people who maintain a fork.

## 2. Configure the optional support link

Only after there is a real support page and the account is eligible to receive funds, set the default `STATUSSPROUT_DONATE_URL` to that HTTPS page. Keep the environment override. The card appears only when a valid HTTPS URL is configured.

Do not add fake fundraising totals, made-up testimonials, countdowns, repeated popups, or claims that a donation is required. All core features remain available without payment.

## 3. Review before the first release

- Run `python -m unittest discover -s tests -v` on the release commit.
- Run `python -m compileall -q run.py statussprout tests`.
- Review `SECURITY.md` and verify the loopback-only bind and public-address restrictions have not been weakened.
- Run the GitHub Actions test matrix on Windows, macOS, and Linux.
- Check the README commands from a clean checkout with Python 3.11+.
- Inspect the ZIP contents; do not include local databases, backups, `.env` files, or personal URLs.
- Create a release tag such as `v0.1.0`. The release workflow builds a source ZIP and SHA-256 file.
- Enable private vulnerability reporting in repository settings when available.
- Protect the default branch and require CI to pass before merging.

## 4. Keep project communication honest

Describe the project as a local-first personal monitor, not a replacement for multi-region enterprise monitoring. Do not claim a security audit, production certification, or cross-platform test result unless that work has actually been completed. Mention limitations plainly in release notes.
