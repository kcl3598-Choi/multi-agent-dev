---
name: plan
description: 비자명한 작업의 구현 계획을 작성한다. 탐색→설계→리뷰→최종 계획 4단계.
---

# /plan

## 단계

1. **Explore**: 관련 파일/패턴 탐색 (Glob/Grep, 필요 시 Explore 서브에이전트)
2. **Design**: 옵션 2-3개를 머릿속에서 비교, 추천안 선택
3. **Review**: Codex CLI로 독립 검토 (`check-codex-after-plan` 훅이 자동 권장)
4. **Final**: `.claude/plans/<slug>.md`에 다음 구조로 작성:
   - Context (왜 이 변경인가)
   - Steps (무엇을, 어떤 파일을)
   - Verification (어떻게 검증)
   - Files to modify

## 계획 작성 원칙

- 추천안만 적는다 (대안 비교는 본문에 넣지 않음)
- 재사용 가능한 기존 함수/유틸 경로 명시
- 스캔 가능한 길이로 유지 (보통 80줄 이하)
