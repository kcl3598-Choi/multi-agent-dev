"""Shared utilities for Claude Code hook scripts.

Hooks read a JSON payload from stdin (provided by Claude Code) and write a
JSON response to stdout. By convention here:
- print human-readable hint text on stderr (becomes a system message in the
  conversation), and
- emit a JSON object on stdout with at most `{"continue": true}`.

All hooks must be fast (<1s) and side-effect-free except for the local log.
"""

from __future__ import annotations

import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, cast

LOG_PATH = Path(__file__).resolve().parents[1] / "logs" / "cli-tools.jsonl"


def read_payload() -> dict[str, Any]:
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    try:
        return cast(dict[str, Any], json.loads(raw))
    except json.JSONDecodeError:
        return {}


def emit_hint(message: str) -> None:
    """Print a hint that surfaces to the Claude conversation as a reminder."""
    print(message, file=sys.stderr)


def ok() -> None:
    """Emit the standard 'continue' response on stdout and exit 0."""
    json.dump({"continue": True}, sys.stdout)
    sys.exit(0)


def log_event(event: dict[str, Any]) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    event = {"ts": datetime.now(UTC).isoformat(), **event}
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")
