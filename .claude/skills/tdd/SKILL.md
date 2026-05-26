---
name: tdd
description: Red-Green-Refactor 흐름을 강제한다. 테스트 먼저 → 최소 구현 → 리팩토링.
---

# /tdd

## 흐름

1. **Red**: 실패하는 테스트 한 개 작성, `uv run pytest`로 빨간불 확인
2. **Green**: 통과시키는 최소 구현 — "예쁘게"는 다음 단계
3. **Refactor**: 중복 제거, 명명 개선, 구조 정리 — 테스트는 그대로

각 단계마다 커밋 권장 (`test:`, `feat:`, `refactor:`).

## 안티패턴

- 테스트 없이 구현부터 → 금지
- 한 번에 여러 테스트 → 한 번에 하나만 빨강에서 초록으로
- "구현 후 테스트 추가" → TDD 아님

## 참고

- AAA 패턴: `.claude/rules/testing.md`
- 커버리지 목표: 80% (pyproject.toml에서 강제)
