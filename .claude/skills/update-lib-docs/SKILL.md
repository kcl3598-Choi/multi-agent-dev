---
name: update-lib-docs
description: .claude/docs/libraries/ 아래의 라이브러리 문서를 최신 버전 기준으로 갱신한다.
---

# /update-lib-docs

## 동작

1. `.claude/docs/libraries/*.md` 모두 나열
2. 각 파일의 "Investigated" 날짜 확인
3. 30일 이상 된 항목 또는 사용자 지정 라이브러리에 대해:
   - `/research-lib`을 갱신 모드로 호출 (Gemini)
   - 새로 발견된 breaking change가 있으면 별표(*) 표시
4. 갱신 요약을 한 메시지로 출력

## 정책

- 한 번에 1-3개 라이브러리만 갱신 (Gemini 호출 비용 고려)
- Breaking change 발견 시 `.claude/docs/DESIGN.md`에도 영향도 메모
