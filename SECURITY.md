# Security policy

## Supported version

The latest tagged release is the supported version. Please update from the official repository and read the release notes before upgrading.

## Reporting a vulnerability

Please do not publish an exploitable security report in a public issue. Use GitHub's **Report a vulnerability** flow for this repository when private vulnerability reporting is enabled. Include the affected version, steps to reproduce, expected impact, and any safe proof-of-concept details. Do not include real credentials or private customer data.

If private reporting is unavailable, open an issue asking for a private contact route without publishing exploit details.

## Security boundaries

- The web server binds to loopback only. It is not designed to be exposed to another machine or the public internet.
- The first release has no user accounts because it is intended for one person on a personal computer. Loopback is not per-user isolation: any local process that can connect to the machine's loopback interface may be able to access or change the dashboard. Do not use it to separate untrusted operating-system users.
- Public HTTP/HTTPS targets only. Non-public and reserved IP ranges are blocked; redirects are validated independently and connections are pinned to a resolved address.
- The app makes no telemetry or analytics calls. Release checks query GitHub's public release API by default so the dashboard can announce new versions; users can disable them.
- The application does not store response bodies. It only inspects a bounded prefix when an expected-text check is configured.

These controls reduce risk but do not make software risk-free. Keep your operating system and Python installation updated, use a trusted copy of the source, and do not expose the local server to untrusted networks.
