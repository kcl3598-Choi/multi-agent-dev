---
name: startproject
description: 멀티에이전트 협업으로 새 프로젝트를 시작한다. 요구사항 청취 → Gemini 리서치 → Codex 설계 상담 → 초기 스캐폴드 생성까지 한 흐름.
---

# /startproject

## 단계

1. **요구사항 청취** — AskUserQuestion으로 목표/제약 확정
2. **외부 리서치** — Gemini CLI로 유사 프로젝트/라이브러리 조사 → `.claude/docs/research/`에 저장
3. **설계 상담** — Codex CLI에 아키텍처 옵션 묻기
4. **사용자 결정** — 옵션 제시 후 ExitPlanMode로 승인
5. **스캐폴드** — `/init` 스킬 호출

## 산출물

- `.claude/docs/DESIGN.md` 초안
- `.claude/docs/research/*.md`
- 기본 디렉토리 구조 + pyproject.toml
