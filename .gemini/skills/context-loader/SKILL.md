---
name: context-loader
description: .claude/ 디렉토리에서 rules와 DESIGN.md를 읽어 Gemini 세션 컨텍스트로 주입한다.
---

# context-loader (Gemini)

## 동작

`.gemini/settings.json`의 `contextPaths`가 시작 시 자동으로 다음을 로드합니다:
- `../.claude/rules/` (전체)
- `../.claude/docs/DESIGN.md`

추가로 특정 라이브러리 조사 시:

```bash
gemini -p "/context-loader 후 <리서치 주제>"
```

## 우선순위

1. 사용자 메시지
2. `.claude/rules/gemini-delegation.md` — 응답 형식 규정
3. `.claude/docs/DESIGN.md` — 프로젝트 맥락
4. 일반 모범사례
