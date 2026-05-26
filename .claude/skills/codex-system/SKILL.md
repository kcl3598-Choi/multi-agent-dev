---
name: codex-system
description: Codex CLI 연계 시스템에 대한 자세한 가이드. 호출 방법, 컨텍스트 공유, 로깅, 트러블슈팅.
---

# /codex-system

## 호출 패턴

```bash
codex exec --skip-confirm "<영어 프롬프트>"
codex exec --skip-confirm --cd <path> "<프롬프트>"   # 다른 디렉토리 컨텍스트
```

## 컨텍스트 공유

- `.codex/AGENTS.md`: Codex가 세션 시작 시 읽는 메인 컨텍스트
- `.codex/skills/context-loader/`: `.claude/rules/*.md`를 Codex 세션에 주입

## 로깅

호출 전후를 `.claude/logs/cli-tools.jsonl`에 라인-JSON으로 append:
```json
{"ts": "...", "tool": "codex", "prompt": "...", "response_preview": "..."}
```

## 좋은 프롬프트

- 변경 범위를 명시: "이 함수만 보면 됨"
- 산출물 형식 명시: "수정된 코드만 코드블록으로"
- 의사결정 기준 첨부: "단순성 우선, 외부 의존성 추가 금지"

## 트러블슈팅

- 응답이 너무 김 → `--max-output-tokens` 또는 더 좁은 프롬프트
- 환각 → 파일 경로/라인 번호 인용 요구
