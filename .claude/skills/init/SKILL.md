---
name: init
description: 빈 디렉토리에 표준 프로젝트 구조를 깐다. pyproject.toml, src/, tests/, .gitignore, CLAUDE.md 초안.
---

# /init

## 생성하는 것

```
<root>/
├── CLAUDE.md           # 프로젝트 메타 + 핵심 규칙 인덱스
├── pyproject.toml      # uv/ruff/mypy/pytest 설정
├── .gitignore          # Python 표준 + .claude/logs/
├── .python-version     # 3.11
├── src/<pkg>/__init__.py
├── tests/__init__.py
└── README.md
```

## 흐름

1. AskUserQuestion으로 패키지명·Python 버전 확정
2. 파일 작성
3. `uv sync`로 가상환경 생성
4. `git init` (사용자 확인 후)

## 후속 권장

- `/startproject`에서 호출되면 자동 이어짐
- 독립 실행 시: 끝나면 사용자에게 `/plan`으로 첫 기능 설계 권장
