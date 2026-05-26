# Codex Delegation Rule

Codex CLI는 **코드에 가까운 작업**에 위임한다. 메인 컨텍스트를 보호하면서 독립적인 시각을 얻는 게 목적.

## 위임 트리거

1. **편집 전 설계 상담** — 200줄 이상 파일을 건드리거나 `src/` 아래 핵심 모듈을 수정할 때
2. **승인된 plan의 독립 검토** — `ExitPlanMode` 직후
3. **누적 변경 리뷰** — 10건 편집마다 한 번
4. **테스트 실패 원인 분석** — pytest 실패 시
5. **리팩토링 제안** — 사용자가 "리뷰/리팩토링/심사" 키워드를 쓸 때

## 호출 형식

```bash
codex exec --skip-confirm "<영어 프롬프트>"
```

- 입출력은 `.claude/logs/cli-tools.jsonl`에 기록
- 응답은 1차 출처로 보지 말 것 — 검증하고 인용
- Codex 응답이 길면 핵심만 요약해 사용자에게 전달

## 위임하지 말 것

- 1~2줄 단순 수정
- 문서/설정 파일 편집
- 사용자가 명시적으로 "직접 해줘"라고 요청한 경우

## 관련

- 자동 트리거: `.claude/hooks/check-codex-before-write.py`, `check-codex-after-plan.py`, `post-implementation-review.py`, `post-test-analysis.py`
- 깊은 가이드: `.claude/skills/codex-system/SKILL.md`
