#!/usr/bin/env python
"""PostToolUse(Bash) — if a test command failed, suggest Codex root-cause analysis.

Detects `pytest` / `uv run pytest` invocations with non-zero exit and surfaces
a hint pointing at Codex.
"""

from __future__ import annotations

import re

from _common import emit_hint, log_event, ok, read_payload

TEST_CMD_PAT = re.compile(r"\bpytest\b", re.I)


def main() -> None:
    payload = read_payload()
    tool_input = payload.get("tool_input", {})
    tool_response = payload.get("tool_response", {})

    command = tool_input.get("command", "")
    exit_code = tool_response.get("exit_code", 0)
    stderr_tail = (tool_response.get("stderr", "") or "")[-400:]

    if TEST_CMD_PAT.search(command) and exit_code != 0:
        emit_hint(
            "[post-test-analysis] 테스트 실패 감지. Codex에 원인 분석 위임 권장:\n"
            f'  codex exec --skip-confirm "이 테스트 실패의 원인을 분석해줘:\\n{stderr_tail}"'
        )
        log_event(
            {
                "hook": "post-test-analysis",
                "command": command,
                "exit_code": exit_code,
            }
        )

    ok()


if __name__ == "__main__":
    main()
