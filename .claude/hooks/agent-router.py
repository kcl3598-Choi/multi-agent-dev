#!/usr/bin/env python
"""UserPromptSubmit hook — route user intent to the right agent/CLI.

Reads the user's latest prompt and emits a hint suggesting which sub-agent
or CLI tool to invoke. Does NOT call the CLI directly; the orchestrator
remains in control.

Triggers:
- Words like "리서치/검색/조사/find/research/compare" → suggest Gemini CLI
- Words like "리뷰/refactor/리팩토링/심사" → suggest Codex CLI
- Multi-step build requests → suggest general-purpose sub-agent
"""

from __future__ import annotations

import re

from _common import emit_hint, log_event, ok, read_payload

RESEARCH_PAT = re.compile(r"(리서치|조사|검색|비교|research|compare|find\s+best|문서\s*찾)", re.I)
REVIEW_PAT = re.compile(r"(리뷰|review|리팩토링|refactor|심사|코드\s*검토)", re.I)
BUILD_PAT = re.compile(r"(만들어줘|구현해줘|build|implement|scaffold|프로젝트\s*시작)", re.I)


def main() -> None:
    payload = read_payload()
    prompt = payload.get("prompt", "") or payload.get("user_message", "")

    if not prompt:
        ok()
        return

    suggestions = []
    if RESEARCH_PAT.search(prompt):
        suggestions.append('→ 외부 정보 필요. **Gemini CLI** 위임 고려: `gemini -p "..."`')
    if REVIEW_PAT.search(prompt):
        suggestions.append(
            '→ 코드 리뷰/리팩토링. **Codex CLI** 위임 고려: `codex exec --skip-confirm "..."`'
        )
    if BUILD_PAT.search(prompt):
        suggestions.append("→ 복합 구현. `general-purpose` 서브에이전트 또는 `/plan` 스킬 고려")

    if suggestions:
        emit_hint("[agent-router]\n" + "\n".join(suggestions))
        log_event({"hook": "agent-router", "matched": len(suggestions)})

    ok()


if __name__ == "__main__":
    main()
