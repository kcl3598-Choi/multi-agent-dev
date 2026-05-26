---
name: research-lib
description: 특정 라이브러리에 대한 조사를 Gemini에 위임하고 결과를 .claude/docs/libraries/<lib>.md로 정리한다.
---

# /research-lib

## 입력

- 라이브러리 이름 (필수)
- 관심사: API 사용법 / 성능 / 대안 비교 / 변경 로그 등 (옵션)

## 흐름

1. `.claude/docs/libraries/<lib>.md` 존재 확인 — 있으면 갱신 모드, 없으면 신규
2. Gemini CLI로 조사 (`/gemini-system` 스킬 가이드 적용)
3. 결과를 다음 템플릿으로 저장:

```markdown
# <lib>
- Investigated: YYYY-MM-DD
- Version: <조사 시점 latest>
- Source: <공식 문서/저장소 URL>

## 한 줄 요약

## 핵심 API

## 자주 쓰는 패턴

## 함정/주의사항

## 대안
```

4. CLAUDE.md 또는 DESIGN.md에 인덱스 추가 (`/update-design`)
