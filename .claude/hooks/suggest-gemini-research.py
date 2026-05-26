#!/usr/bin/env python
"""PreToolUse(WebFetch|WebSearch) — nudge toward Gemini for research.

WebSearch/WebFetch from Claude is fine for quick lookups, but for anything
that resembles a literature survey or library comparison we'd rather route
through Gemini CLI so the conversation context stays focused.
"""

from __future__ import annotations

import re

from _common import emit_hint, log_event, ok, read_payload

HEAVY_PAT = re.compile(
    r"(compare|vs|best\s+\w+\s+for|benchmark|survey|review\s+of|어떤\s+게\s+나아)",
    re.I,
)


def main() -> None:
    payload = read_payload()
    tool_input = payload.get("tool_input", {})
    query = tool_input.get("query") or tool_input.get("prompt") or tool_input.get("url", "")

    if HEAVY_PAT.search(query):
        emit_hint(
            "[suggest-gemini-research] 깊은 조사 패턴 감지. Gemini CLI에 위임 권장:\n"
            f'  gemini -p "{query}"\n'
            "결과는 `.claude/docs/research/<topic>.md`에 저장하세요."
        )
        log_event({"hook": "suggest-gemini-research", "query_preview": query[:120]})

    ok()


if __name__ == "__main__":
    main()
