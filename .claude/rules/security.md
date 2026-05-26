# Security Rule

## 비밀 정보

- API 키, 토큰, 비밀번호는 **절대 코드/커밋에 포함하지 않는다**.
- `.env` 파일에 보관, `.env.example`만 git에 포함.
- 환경변수 누락 시 시작 시점에 빠르게 실패 (silent fallback 금지).

```python
import os
def required(name: str) -> str:
    v = os.environ.get(name)
    if not v:
        raise RuntimeError(f"Missing env var: {name}")
    return v
```

## 입력 검증

시스템 경계에서 검증:
- 사용자 입력 (CLI 인자, HTTP body, 파일 업로드)
- 외부 API 응답
- 환경변수

내부 함수 호출은 타입 시스템을 신뢰한다.

## 명령 실행

- `shell=True` 사용 금지. 인자는 리스트로 전달.
- 사용자 입력을 shell 명령에 보간하지 않는다.
- subprocess 호출은 timeout 설정.

## 파일 경로

- 사용자 제공 경로는 `Path.resolve()` 후 허용된 root 안에 있는지 확인.
- `..` 정규화 후에도 한 번 더 검증.

## 로깅

- 비밀 정보가 로그에 남지 않도록 마스킹.
- `.claude/logs/cli-tools.jsonl`은 절대 git에 커밋하지 않는다 (`.gitignore` 적용).
