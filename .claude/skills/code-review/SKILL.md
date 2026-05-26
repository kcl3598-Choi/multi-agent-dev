---
name: code-review
description: 현재 변경분(staged or HEAD~)을 Codex CLI에 위임해 코드 리뷰를 받고, 결과를 요약·정리해서 돌려준다.
---

# /code-review

## 동작

1. 검토 범위 결정:
   - 인자 없음 → `git diff` (unstaged)
   - `--staged` → `git diff --cached`
   - `<ref>` → `git diff <ref>...HEAD`
2. Codex CLI 호출:
   ```bash
   codex exec --skip-confirm "Review this diff for bugs, security issues, and simplification: <diff>"
   ```
3. 응답을 다음 범주로 분류·요약:
   - **Must fix** (버그/보안)
   - **Should fix** (단순화/명명/중복)
   - **Nit** (스타일)
4. 사용자에게 표 형태로 전달 + 적용 여부 질문

## 정책

- Codex 응답을 그대로 옮기지 않는다 — 검증 후 정제
- 환각 의심 시 파일/라인을 직접 Read로 확인
- 로그: `.claude/logs/cli-tools.jsonl`
