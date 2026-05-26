# multi-agent-dev

Claude Code를 **오케스트레이터**로 두고, **Codex CLI**(코드 리뷰·구현 위임)와 **Gemini CLI**(리서치·웹조사 위임)를 서브에이전트로 호출하는 멀티에이전트 개발 환경.

## 동작 모델

```
사용자 입력
   ↓
Claude Code (오케스트레이터, 결정·조립·요약)
   ├─→ Codex CLI       (편집 전 상담 / 구현 후 리뷰 / 테스트 실패 분석)
   ├─→ Gemini CLI      (웹 리서치 / 라이브러리 문서 조사)
   └─→ 자체 처리        (간단한 작업, 조율, 최종 응답)
```

위임은 **hooks**(`.claude/hooks/*.py`)가 자동으로 트리거를 제안하고, **rules**(`.claude/rules/*.md`)가 의사결정 기준을 제공합니다.

## 디렉토리 개요

- `.claude/` — Claude Code 설정 (settings, hooks, rules, skills, docs, logs)
- `.codex/` — Codex CLI 설정 (`AGENTS.md` + context-loader 스킬로 `.claude/` 컨텍스트 공유)
- `.gemini/` — Gemini CLI 설정 (`GEMINI.md` + settings.json + context-loader 스킬)
- `scripts/` — 환경 부트스트랩 스크립트 (`install-gemini.ps1` 등)

## 시작하기

```powershell
# 1. Python 환경 (uv 사용)
uv sync

# 2. Gemini CLI 설치 (Codex는 이미 설치돼 있다고 가정)
.\scripts\install-gemini.ps1

# 3. Claude Code 진입
clawd   # 또는 npx clawd
```

## 핵심 규칙 (전체는 `.claude/rules/` 참조)

- **언어**: 영어로 사고하고 한국어로 응답
- **위임**: 편집 전 Codex 상담 권장, 외부 정보 필요 시 Gemini 위임
- **코드**: 단순성, 단일 책임, 조기 반환, 표면 최소
- **테스트**: TDD + AAA 패턴, 커버리지 80% 이상
- **보안**: 비밀 정보는 환경변수, 모든 외부 입력 검증

## 로그

CLI 위임 호출/응답은 `.claude/logs/cli-tools.jsonl`에 라인-JSON으로 적재됩니다.
