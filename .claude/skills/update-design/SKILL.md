---
name: update-design
description: DESIGN.md를 최근 변경/결정에 맞춰 갱신한다. 섹션 단위로 diff 적용.
---

# /update-design

## 동작

1. 현재 `.claude/docs/DESIGN.md` 읽기
2. 사용자/오케스트레이터가 제공한 변경 요약 + 최근 commit 메시지 수집
3. 영향받는 섹션 식별 (Architecture / Modules / Data Flow / Decisions)
4. 해당 섹션만 갱신 — 전체 재작성 금지
5. 변경 로그를 DESIGN.md 하단 "Changelog"에 추가:
   ```
   - 2026-05-14: <한 줄 요약>
   ```

## 호출 패턴

- `/design-tracker`가 불일치를 발견했을 때
- 큰 리팩토링 후
- 새 모듈 추가 후
