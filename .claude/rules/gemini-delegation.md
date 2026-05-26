# Gemini Delegation Rule

Gemini CLI는 **외부 정보·리서치**에 위임한다. 코드 컨텍스트를 메인 세션에 채워넣지 않는 게 목적.

## 위임 트리거

1. **라이브러리 비교/선택** — "A vs B", "best X for Y"
2. **API/문서 조사** — 공식 문서 요약, 변경사항 추적
3. **에러 메시지 검색** — 단순 lookup 이상의 분석 필요할 때
4. **벤치마크/서베이** — "survey of", "비교 분석" 키워드

## 호출 형식

```bash
gemini -p "<영어 프롬프트>"
```

- 응답은 `.claude/docs/research/<topic>.md`에 정리 (출처 URL 포함)
- 라이브러리 조사 결과는 `.claude/docs/libraries/<lib>.md`로 분리
- 입출력은 `.claude/logs/cli-tools.jsonl`에 기록

## 위임하지 말 것

- 코드 리뷰/리팩토링 (→ Codex)
- 1줄짜리 사실 확인 (WebSearch 직접 사용)
- 프로젝트 내부 정보 (Grep/Read 직접 사용)

## 관련

- 자동 트리거: `.claude/hooks/suggest-gemini-research.py`
- 깊은 가이드: `.claude/skills/gemini-system/SKILL.md`
