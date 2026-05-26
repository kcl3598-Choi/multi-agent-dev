# DESIGN

> 이 문서는 `/update-design` 또는 `/design-tracker`가 자동으로 갱신합니다. 큰 변경 후에는 Changelog만 한 줄 추가해주세요.

## Architecture

```
Claude Code (orchestrator)
  ├─ hooks: 자동 위임 트리거 (UserPromptSubmit / PreToolUse / PostToolUse)
  ├─ rules: 의사결정 기준 (.claude/rules/*.md)
  ├─ skills: 재사용 가능한 작업 흐름 (.claude/skills/<name>/SKILL.md)
  └─ docs: 공유 지식 베이스 (.claude/docs/)

External CLIs:
  Codex CLI  ← 코드 리뷰/리팩토링/구현 검증
  Gemini CLI ← 외부 리서치/라이브러리 조사
```

## Modules

| 위치 | 책임 |
|---|---|
| `.claude/hooks/` | 자동 트리거 (Python) |
| `.claude/rules/` | 행동 규칙 (markdown) |
| `.claude/skills/` | 명시적 워크플로 (markdown + 선택 스크립트) |
| `.claude/docs/` | DESIGN.md, research/, libraries/, checkpoints/ |
| `.claude/logs/` | cli-tools.jsonl (CLI 입출력 로그) |
| `.codex/`, `.gemini/` | 외부 CLI 자체 컨텍스트 |

## Data Flow

1. 사용자 입력 → `agent-router.py`가 분석 → 힌트 출력
2. Claude가 도구를 호출하면 PreToolUse/PostToolUse 훅이 추가 가이드
3. CLI 위임 결과는 `.claude/docs/`에 정리·인용
4. `cli-tools.jsonl`이 모든 외부 호출을 추적

## Decisions

- **언어**: Python (hooks 스크립트). 외부 의존성 없음.
- **패키지 매니저**: uv (`pyproject.toml`)
- **린트/포맷**: ruff
- **타입**: mypy strict
- **테스트**: pytest, 커버리지 80%
- **위임 보수성**: 훅은 차단하지 않고 hint만 출력 — 사용자가 항상 결정권을 가진다.

## Changelog

- 2026-05-14: 초기 스켈레톤 구축
