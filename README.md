# multi-agent-dev

Claude 오케스트레이터 + Codex(코드 작업) + Gemini(리서치) 멀티에이전트 개발 템플릿

## 구조

```
multi-agent-dev/
├── .claude/
│   ├── agents/          # 서브에이전트 정의
│   ├── hooks/           # 이벤트 훅 (자동 위임 로직)
│   ├── rules/           # Claude 행동 규칙
│   └── skills/          # 재사용 가능한 스킬
├── .codex/              # Codex 에이전트 설정
├── .gemini/             # Gemini 에이전트 설정
└── tests/               # 훅 및 공통 로직 테스트
```

## 에이전트 역할

| 에이전트 | 담당 |
|----------|------|
| Claude | 오케스트레이터 — 계획, 코드 리뷰, 최종 판단 |
| Codex | 코드 작성 및 수정 위임 |
| Gemini | 리서치, 문서 검색, 기술 조사 위임 |

## 훅 동작

- **agent-router**: 작업 유형에 따라 Codex/Gemini 자동 라우팅
- **check-codex-before-write**: 코드 작성 전 Codex 위임 여부 판단
- **post-implementation-review**: 구현 후 자동 코드 리뷰
- **post-test-analysis**: 테스트 실패 시 분석 트리거
- **suggest-gemini-research**: 리서치 필요 시 Gemini 제안

## 설치

```bash
uv sync
# 또는
pip install -e .
```

Gemini CLI 설치:

```powershell
.\scripts\install-gemini.ps1
```

## 테스트

```bash
pytest tests/ -v
```

## 새 프로젝트에 적용

이 레포를 템플릿으로 사용해 멀티에이전트 환경을 구성하세요.  
`.claude/rules/` 와 `.claude/hooks/` 를 프로젝트 요구사항에 맞게 수정합니다.
