---
name: context-loader
description: .claude/ 디렉토리에서 rules와 DESIGN.md를 읽어 Codex 세션 컨텍스트로 주입한다.
---

# context-loader (Codex)

## 동작

1. `../../.claude/rules/*.md` 모두 읽어 한 블록으로 합침
2. `../../.claude/docs/DESIGN.md` 읽기
3. 첫 응답 전에 컨텍스트로 흡수

## 호출

```bash
codex exec --skip-confirm "/context-loader 후 <실제 작업>"
```

## 우선순위

같은 주제에서 충돌이 있으면:
1. 사용자 메시지 (최우선)
2. `.claude/rules/`
3. `.claude/docs/DESIGN.md`
4. 일반 모범사례 (최후순위)
