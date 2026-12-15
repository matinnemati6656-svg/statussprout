# Contributing

Thanks for taking an interest in StatusSprout. Small, focused contributions are easiest to review.

## Before opening a change

1. Search existing issues and pull requests so work is not duplicated.
2. For a substantial change, open an issue first and describe the problem it solves.
3. Keep the project local-first: no account requirement, telemetry, analytics, or hosted dependency in the core application.
4. Avoid adding third-party runtime packages unless the standard library is not a reasonable fit. Explain the security and maintenance trade-off when one is necessary.

## Local checks

StatusSprout targets Python 3.11+ and has no runtime package installation step.

```bash
python -m unittest discover -s tests -v
python -m compileall -q run.py statussprout tests
```

Please add tests for behavior changes. Security-sensitive changes should include negative tests (for example, an invalid URL or unsafe redirect must be rejected), not just a successful-path test.

## Pull requests

- Keep each pull request focused.
- Explain the user-facing behavior and any compatibility impact.
- Update the README when configuration, limitations, or security boundaries change.
- Do not include real URLs that contain private hostnames, access tokens, passwords, or personal information in tests or screenshots.

By contributing, you agree that your contribution is provided under the project's MIT License.
