# StatusSprout

**A small, private uptime monitor for websites and public APIs. Runs on your computer. No account, no hosted dashboard, no telemetry.**

StatusSprout checks HTTP and HTTPS endpoints on a schedule, records response times, keeps a local history, and marks an incident after repeated failures. It is designed for people who want a straightforward monitor without handing their monitoring data to another service.

> StatusSprout is local-first software, not a hosted monitoring service. Checks run from the machine where you launch it. If that machine is asleep or offline, checks stop too.
>
> Version 0.1.0 is an early public preview. It has automated tests, but it has not had an independent security audit or a complete manual test on every supported operating system.

## What it does

- Monitor public websites and HTTP/HTTPS health endpoints.
- Set a check interval, request timeout, and optional expected response text.
- Track status, response time, recent check history, and 24-hour uptime.
- Open an incident after two consecutive failed checks; close it after a successful check.
- Pause, resume, run a manual check, and remove monitors.
- Inspect TLS certificate validity during HTTPS checks and show remaining days when the server provides certificate metadata.
- Download a consistent SQLite backup of monitor definitions, check history, incidents, and local settings.
- Get browser notifications while the dashboard is open, with permission.
- Optionally check GitHub for a newer release. Updates are never installed automatically.

There is no account system, analytics SDK, crash reporter, advertising, hosted monitoring API, or external font/image dependency. Release checks are enabled by default so users can see new versions in the dashboard, but they can be disabled in Settings.

## Quick start

Requirements: Python 3.11 or newer. StatusSprout uses only the Python standard library; there is nothing to `pip install`.

StatusSprout is a free, open-source uptime monitor for website and API health checks. It is intended for individual developers, small projects, and people who prefer local-first monitoring over a hosted dashboard.

### Windows

1. Download and extract the source ZIP from the Releases page, or clone the repository.
2. Open the extracted `statussprout` folder.
3. Double-click `start_windows.bat`, or open PowerShell in that folder and run:

   ```powershell
   py -3 run.py
   ```

4. Open <http://127.0.0.1:8765> if your browser does not open automatically.

### macOS and Linux

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/statussprout.git
cd statussprout
./start_unix.sh
```

Or run `python3 run.py` directly. Then open <http://127.0.0.1:8765> if your browser does not open automatically.

Keep the terminal window open while you want checks to run. Press `Ctrl+C` to stop StatusSprout.

## A few important design choices

### Your data stays on your machine

The SQLite database is stored in `~/.statussprout/statussprout.sqlite3` (on Windows, inside your user home directory). You can choose another location with `STATUSSPROUT_DATA_DIR`. Monitor names, URLs, and check history are not uploaded to the project maintainer.

Monitoring requests go directly from your computer to the public URL you entered. That means the target website sees the IP address of your internet connection, just as it would for a normal browser request.

### The server is local-only

StatusSprout binds to `127.0.0.1` by default and refuses non-loopback bind addresses. There is no login because the dashboard is intended for one person on a personal computer. Loopback is not per-user isolation: another local process running on the same computer may also be able to connect. Do not use it as a security boundary between operating-system users, put it behind a public reverse proxy, expose the port to your LAN, or change the bind address to `0.0.0.0`. A multi-user or remotely reachable deployment needs a separate authentication and authorization design.

### Private network targets are blocked

To reduce SSRF and local-network probing risk, StatusSprout rejects loopback, private, link-local, reserved, multicast, and other non-public IP addresses. It resolves each hostname for each redirect hop, rejects mixed public/private DNS answers, and connects to a validated IP while preserving the original hostname for TLS verification. Redirects are handled manually, capped, and cannot downgrade HTTPS to HTTP.

This is intentionally conservative: the initial release is for public HTTP/HTTPS endpoints, not home-lab services or private intranet URLs.

### Release checks are optional; installation is manual

By default, the release checker makes a small unauthenticated request from your computer to the public GitHub Releases API for this repository. You can turn it off in Settings. GitHub may see your IP address and normal request metadata. No monitor information or local database content is included. You can disable release checks in Settings.

StatusSprout only displays a link to the release page. It does not download, replace, or execute updates in the background. Read the release notes and install updates yourself.

## Configuration

Environment variables are optional:

| Variable | Default | Purpose |
|---|---|---|
| `STATUSSPROUT_HOST` | `127.0.0.1` | Only `127.0.0.1` and `localhost` are accepted. |
| `STATUSSPROUT_PORT` | `8765` | Local web interface port (1024–65535). |
| `STATUSSPROUT_DATA_DIR` | `~/.statussprout` | Directory for the SQLite database. |
| `STATUSSPROUT_GITHUB_REPOSITORY` | `YOUR_GITHUB_USERNAME/statussprout` | Public repository used by the release checker. |
| `STATUSSPROUT_DONATE_URL` | empty | Optional HTTPS support link shown in the sidebar. |

For example, PowerShell:

```powershell
$env:STATUSSPROUT_PORT = "8766"
py -3 run.py
```

For macOS/Linux:

```bash
STATUSSPROUT_PORT=8766 python3 run.py
```

The project maintainer should replace the GitHub username placeholders before publishing the first release. A donation link should point to a legitimate, clearly identified support page. The support card is intentionally small and optional; it does not lock features or repeatedly interrupt users.

## Limits in this release

- Up to 50 monitors per local database.
- Check interval: 1 minute to 1 hour.
- Request timeout: 1 to 15 seconds.
- Response-body inspection: at most 64 KiB; content is not stored.
- Redirect limit: 4 hops.
- Concurrent checks: 5.
- Detailed check history: 30 days; resolved incidents are retained for up to 180 days.
- Supported check type: HTTP/HTTPS GET to public endpoints.
- Browser notifications require the dashboard to remain open and browser permission to be granted.

These are practical limits for a personal tool, not a claim of enterprise-scale capacity. A local monitor also cannot independently prove availability from other regions or networks.

## Backups

Use **Export backup** in the sidebar, or open `/api/export`. The downloaded SQLite file contains the local database, including monitor definitions and recent check/incident history. Keep it somewhere private. To restore it, stop StatusSprout, back up the current database file, then replace `~/.statussprout/statussprout.sqlite3` with the downloaded file (or the file inside your configured `STATUSSPROUT_DATA_DIR`).

## Development

No third-party packages are needed.

```bash
python -m unittest discover -s tests -v
python -m compileall -q run.py statussprout tests
```

Project layout:

```text
statussprout/
├── .github/              GitHub templates and automation
├── tests/                Standard-library unit tests
├── statussprout/
│   ├── web/              Dashboard assets (no external dependencies)
│   ├── config.py         Local-only configuration
│   ├── db.py             SQLite storage and incident transitions
│   ├── probe.py          HTTP checks and URL/IP safety controls
│   ├── server.py         Local HTTP API and static file server
│   └── worker.py         Background check scheduler
├── run.py
├── README.md
├── SECURITY.md
├── CONTRIBUTING.md
└── LICENSE
```

## Support the project

StatusSprout is free software under the MIT License. If it saves you time and you can afford to support its maintenance, an optional donation is appreciated. Donations do not buy priority access, unlock features, or change the project's privacy commitments. Please do not donate money you need for essentials.

## License

MIT. See [LICENSE](LICENSE).
