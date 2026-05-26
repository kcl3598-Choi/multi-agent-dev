---
name: gemini-system
description: Gemini CLI 연계 시스템 가이드. 리서치 위임 패턴, 결과 저장 위치, 컨텍스트 분리 전략.
---

# /gemini-system

## 호출 패턴

```bash
gemini -p "<영어 프롬프트>"
gemini -p "<프롬프트>" --model gemini-3-pro-preview
```

## 컨텍스트 분리 전략

Gemini는 **휘발성 외부 검색**으로만 사용. 코드 컨텍스트는 주입하지 않는다.

- 코드를 보내야 하면 → Codex로
- 외부 정보·문서 요약만 → Gemini

## 결과 저장

- 일반 리서치: `.claude/docs/research/<topic-kebab>.md`
- 라이브러리 조사: `.claude/docs/libraries/<lib>.md`

저장 시 항상 헤더에 출처 URL과 조사 일자.

```markdown
# Topic
- Source: https://...
- Investigated: 2026-05-14
- Investigator: gemini-3-pro-preview
```

## 로깅

`.claude/logs/cli-tools.jsonl`에 append.

## 좋은 프롬프트

- 결과 형식 명시: "표로", "5줄 이하 bullet"
- 시간 범위 명시: "지난 1년 내 변경사항만"
- 출처 요구: "각 주장에 URL 첨부"
