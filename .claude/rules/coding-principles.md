# Coding Principles

## 단순성

- 작동하는 가장 단순한 해결책을 먼저 시도.
- 3번 반복되기 전까지는 추상화하지 않는다 (rule of three).
- 한 줄 한 줄이 "지금 필요한가?"를 통과해야 한다.

## 단일 책임

- 함수 하나는 한 가지만 한다. 이름이 "and"를 포함하면 분리 신호.
- 모듈 경계는 데이터가 아니라 변경 이유로 그린다.

## 조기 반환 (early return)

```python
# 좋음
def process(x):
    if not x:
        return None
    if x.broken:
        return None
    return real_work(x)

# 피함
def process(x):
    if x:
        if not x.broken:
            return real_work(x)
    return None
```

## 가독성

- 의미 있는 이름 > 짧은 이름. `i, j, k`는 인덱스로만.
- 부정 이름 피함. `is_not_empty` 대신 `has_items`.
- 매직 넘버는 상수로.

## 에러 처리

- 시스템 경계(입력/외부 API)에서만 검증.
- 내부 코드는 신뢰. 일어날 수 없는 케이스의 except는 쓰지 않는다.
- 실패는 빠르게 (fail fast). 침묵의 except 금지.

## 댓글

- 기본은 무주석. 코드가 "무엇을" 하는지는 코드가 말한다.
- "왜"가 비자명한 경우에만 한 줄 주석.
