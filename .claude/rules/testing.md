# Testing Rule

## TDD (Red-Green-Refactor)

새 기능은 가능한 한 테스트 먼저:
1. **Red**: 실패하는 테스트 작성
2. **Green**: 통과시키는 최소 구현
3. **Refactor**: 중복 제거, 가독성 개선 — 테스트는 그대로

`/tdd` 스킬이 이 흐름을 가이드한다.

## AAA 패턴

```python
def test_parses_iso_date():
    # Arrange
    raw = "2026-05-14"

    # Act
    result = parse_date(raw)

    # Assert
    assert result.year == 2026
```

Arrange/Act/Assert 사이 빈 줄로 시각적 구분.

## 커버리지

- 라인 커버리지 **80% 이상** 유지 (`pyproject.toml`에서 강제).
- 100%는 목표 아님. 가치 없는 테스트는 쓰지 말 것.
- 다음은 커버 우선순위 높음:
  - 시스템 경계 (입력 검증)
  - 비즈니스 규칙 분기
  - 에러 경로

## 테스트 이름

- `test_<무엇이>_<조건일때>_<어떻게>` 형태.
- 예: `test_parse_date_when_invalid_returns_none`.

## 외부 의존성

- 파일 시스템, 네트워크, 시간은 **격리**:
  - `tmp_path`, `httpx_mock`, `freezegun`
- DB가 있으면 가능한 한 실제 DB로 통합 테스트 (mock은 false confidence를 만든다).
