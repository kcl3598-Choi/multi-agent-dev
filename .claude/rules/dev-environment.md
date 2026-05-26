# Dev Environment

Python 도구 체인: **uv + ruff + mypy + pytest**.

## 의존성

```powershell
uv sync               # lockfile 기준 설치
uv add <pkg>          # 런타임 의존성 추가
uv add --dev <pkg>    # 개발 의존성 추가
```

`requirements.txt` / `pip install` 직접 호출 금지.

## 린트 & 포맷

```powershell
uv run ruff check .             # 린트
uv run ruff check . --fix       # 자동 수정
uv run ruff format .            # 포맷
```

설정은 `pyproject.toml`의 `[tool.ruff]` 섹션.

## 타입 체크

```powershell
uv run mypy .claude/hooks/
```

`strict = true` 적용. 소스가 `.claude/hooks/`에 있어 해당 경로를 명시해야 함. 신규 코드에 `Any` 사용 자제.

## 테스트

```powershell
uv run pytest                   # 전체 (커버리지 포함)
uv run pytest tests/test_x.py   # 파일 단위
uv run pytest -k "name"         # 키워드
```

커버리지 80% 미만이면 CI 실패하도록 `pyproject.toml`에 설정됨.

## 실행 순서 (PR 전)

```powershell
uv run ruff check . --fix
uv run ruff format .
uv run mypy .claude/hooks/
uv run pytest
```

4개 모두 통과해야 커밋.
