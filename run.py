from __future__ import annotations

import logging
import signal
import sys
import threading
import webbrowser

from statussprout import __version__
from statussprout.config import HOST, PORT
from statussprout.server import create_server
from statussprout.worker import worker_loop


def main() -> int:
    if sys.version_info < (3, 11):
        print("StatusSprout requires Python 3.11 or newer.", file=sys.stderr)
        return 1
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    stop_event = threading.Event()
    server = create_server()
    worker = threading.Thread(target=worker_loop, args=(stop_event,), name="statussprout-scheduler", daemon=True)
    worker.start()

    def stop(*_args) -> None:
        stop_event.set()
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGINT, stop)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, stop)

    address = f"http://{HOST}:{PORT}"
    print(f"\nStatusSprout {__version__}")
    print(f"Local dashboard: {address}")
    print("Local-only mode: no accounts, no telemetry, no data sent to the project maintainer.")
    print("Press Ctrl+C to stop. Keep this terminal open while monitoring.\n")
    try:
        threading.Timer(0.8, lambda: webbrowser.open(address)).start()
        server.serve_forever(poll_interval=0.5)
    finally:
        stop_event.set()
        server.server_close()
        worker.join(timeout=3)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
