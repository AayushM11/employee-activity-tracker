
from __future__ import annotations
import argparse
import logging
import os
import sys

# ── Fix import path ───────────────────────────────────────────────────────────
# This makes 'agent' importable no matter where you run main.py from.
_HERE = os.path.dirname(os.path.abspath(__file__))        # .../desktop_activity_tracker/agent
_ROOT = os.path.dirname(_HERE)                             # .../desktop_activity_tracker
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
# ─────────────────────────────────────────────────────────────────────────────

from agent.config import config as cfg

# ── Logging setup ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=getattr(logging, cfg.LOG_LEVEL, logging.INFO),
    format="%(asctime)s [%(levelname)-8s] %(name)s — %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
log = logging.getLogger("main")


def run_gui():
    from agent.services import AgentService
    from agent.gui import TrackerApp

    svc = AgentService()
    svc.start()

    app = TrackerApp(svc)
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    log.info("GUI ready.")
    app.mainloop()


def run_headless():
    import time
    from agent.services import AgentService

    log.info("Headless mode started.")
    svc = AgentService()
    svc.start()
    svc.start_tracking()
    try:
        while True:
            time.sleep(30)
            snap = svc.health_snapshot()
            log.info(f"Health: {snap}")
    except KeyboardInterrupt:
        log.info("Shutting down...")
    finally:
        svc.stop()


def main():
    parser = argparse.ArgumentParser(description="Desktop Activity Tracker")
    parser.add_argument("--headless", action="store_true",
                        help="Run without GUI (service mode)")
    args = parser.parse_args()

    if args.headless:
        run_headless()
    else:
        run_gui()


if __name__ == "__main__":
    main()