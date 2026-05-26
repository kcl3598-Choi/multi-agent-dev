#!/usr/bin/env python
"""PostToolUse(Edit|Write|MultiEdit) — suggest a Codex review after code changes.

Throttled: only fires once per ~10 edits within a session to avoid noise.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

from _common import emit_hint, log_event, ok, read_payload

STATE_PATH = Path(__file__).resolve().parent / ".state.json"
THROTTLE = 10


def _load_state() -> dict[str, int]:
    if STATE_PATH.exists():
        try:
            return cast(dict[str, int], json.loads(STATE_PATH.read_text(encoding="utf-8")))
        except json.JSONDecodeError:
            return {}
    return {}


def _save_state(state: dict[str, int]) -> None:
    STATE_PATH.write_text(json.dumps(state), encoding="utf-8")


def main() -> None:
    payload = read_payload()
    tool_input = payload.get("tool_input", {})
    file_path = tool_input.get("file_path") or tool_input.get("path", "")

    state = _load_state()
    count = state.get("edits_since_review", 0) + 1
    state["edits_since_review"] = count

    if count >= THROTTLE:
        emit_hint(
            "[post-implementation-review] 누적 편집 "
            f"{count}건. Codex 리뷰 권장:\n"
            '  codex exec --skip-confirm "최근 변경분 리뷰 부탁: $(git diff)"'
        )
        log_event({"hook": "post-implementation-review", "edits": count, "last_file": file_path})
        state["edits_since_review"] = 0

    _save_state(state)
    ok()


if __name__ == "__main__":
    main()
