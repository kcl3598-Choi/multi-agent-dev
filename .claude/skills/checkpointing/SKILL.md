---
name: checkpointing
description: 세션을 끊고 이어붙일 수 있도록 진행 상태를 파일로 박제한다. 다음 세션이 컨텍스트 없이 재개 가능하도록.
---

# /checkpointing

## 언제

- 한 작업이 다음 세션으로 넘어갈 때
- 의사결정/탐색 결과를 잃지 않으려고 할 때

## 무엇을 저장하나

`.claude/docs/checkpoints/<YYYY-MM-DD-HHmm>-<slug>.md`:
- **Goal**: 무엇을 하려고 했나
- **Done**: 어디까지 했나 (파일+라인 인용)
- **Open**: 남은 작업, 미해결 질문
- **Decisions**: 어떤 옵션을 왜 골랐나
- **Pointers**: 관련 파일/플랜/리서치 경로

## 스킬 추출

같은 패턴이 3번 반복되면 → `.claude/skills/<slug>/SKILL.md`로 추출 권장.
