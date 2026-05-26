---
name: design-tracker
description: 코드 변경에 따라 DESIGN.md를 자동으로 추적·갱신한다. 구현이 설계와 어긋날 때 경고.
---

# /design-tracker

## 동작

1. `.claude/docs/DESIGN.md`의 핵심 섹션 (Architecture, Modules, Data Flow) 파싱
2. 최근 변경된 파일과 비교
3. 불일치 발견 시:
   - 설계가 옳다면 → 구현 수정 제안
   - 구현이 옳다면 → `/update-design` 스킬로 DESIGN.md 갱신

## 트리거

- 명시 호출: `/design-tracker`
- 자동: 큰 리팩토링 직후 (`post-implementation-review` 누적 카운트 초과 시 추천)

## 출력

- 불일치 항목 표 (파일, 설계 위치, 실제 코드 위치)
- 권장 액션
