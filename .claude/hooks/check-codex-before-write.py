#!/usr/bin/env python
"""PreToolUse(Edit|Write|MultiEdit) — suggest Codex consultation before edits.

The hook does not block: it only adds a reminder when the target file is
non-trivial (e.g., >200 lines, or under src/). Trivial edits to docs/config
are left alone to avoid noise.
"""

from __future__ import annotations

from pathlib import Path

from _common import emit_hint, log_event, ok, read_payload

TRIVIAL_SUFFIXES = {".md", ".txt", ".json", ".toml", ".yaml", ".yml"}
LINE_THRESHOLD = 200


def main() -> None:
    payload = read_payload()
    tool_input = payload.get("tool_input", {})
    file_path = tool_input.get("file_path") or tool_input.get("path")

    if not file_path:
        ok()
        return

    p = Path(file_path)
    if p.suffix.lower() in TRIVIAL_SUFFIXES:
        ok()
        return

    try:
        if p.exists():
            with p.open("r", encoding="utf-8", errors="ignore") as f:
                line_count = sum(1 for _ in f)
        else:
            line_count = 0
    except OSError:
        line_count = 0

    if line_count >= LINE_THRESHOLD or "src" in p.parts:
        emit_hint(
            "[check-codex-before-write] "
            f"`{p.name}` ({line_count} lines) 편집 전 Codex에 설계 상담 권장:\n"
            f'  codex exec --skip-confirm "이 변경의 영향 범위를 짚어줘: {p}"'
        )
        log_event({"hook": "check-codex-before-write", "file": str(p), "lines": line_count})

    ok()


if __name__ == "__main__":
    main()
