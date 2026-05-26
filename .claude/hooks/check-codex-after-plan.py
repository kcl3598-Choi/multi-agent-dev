#!/usr/bin/env python
"""PostToolUse(ExitPlanMode) — suggest Codex review of the approved plan.

Right after a plan is approved, prompt the orchestrator to pass the plan
through Codex for an independent design check before any code is written.
"""

from __future__ import annotations

from _common import emit_hint, log_event, ok, read_payload


def main() -> None:
    payload = read_payload()
    plan_path = payload.get("plan_file_path") or payload.get("tool_input", {}).get("plan_file_path")

    msg = "[check-codex-after-plan] 승인된 계획을 Codex에 독립 검토 요청 권장:\n" + (
        f'  codex exec --skip-confirm "이 계획의 빈틈을 짚어줘: $(cat {plan_path})"'
        if plan_path
        else '  codex exec --skip-confirm "이 계획의 빈틈을 짚어줘: <plan 내용>"'
    )
    emit_hint(msg)
    log_event({"hook": "check-codex-after-plan", "plan": plan_path})
    ok()


if __name__ == "__main__":
    main()
