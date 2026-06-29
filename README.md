# Copilot Agent Forge

> **config만 바꾸면, CSA도 고객도 검증된 Copilot Studio Agent 패키지를 직접 뽑는 하네스.**

Copilot 도입 직후 고객 IT팀에는 같은 질문이 쏟아집니다. 그 부담을 줄이려면 FAQ/지원 Agent가 필요하지만,
매번 지식을 모으고 정리하고 검증해 Studio에 넣는 일은 며칠짜리 반복 노동입니다.

**Agent Forge는 앱이 아니라 하네스입니다.** 공개 Copilot 지식과 고객 환경(`config/customer.yaml`)을
입력하면, GitHub Copilot CLI가 skills·policy·hooks를 따라 **new Copilot Studio용 Agent 패키지**
(instructions · knowledge · skills · eval · setup)를 생성·검증하고, 결과를 Teams로 공유합니다.

## 누구를 위한 것

- **CSA**: 새 고객마다 Agent를 처음부터 만드는 노가다 제거 (며칠 → 분)
- **고객 IT팀**: repo만 받아 직접 만들고 운영 (자립)
- **다른 CSA/파트너**: clone + config 교체로 즉시 재사용

## 흐름

```mermaid
flowchart LR
  A[config/customer.yaml<br/>고객 환경] --> F((Forge<br/>skills+policy))
  S[sources/public<br/>공개 Copilot 지식] --> F
  F --> O[out/ Agent 패키지<br/>instructions·knowledge·skills·eval]
  O --> V{verify<br/>출처·환각·예민케이스}
  V -->|사람 확인| ST[Copilot Studio 복붙]
  V --> T[Teams 공유]
  I[새 문의 inbox.md] --> F
```

## 빠른 사용

```bash
# 1) 고객 환경 채우기
cp config/customer.example.yaml config/customer.yaml
# 2) Copilot CLI로 하네스 실행
copilot -p "skills/build-agent.md 절차로 customer.yaml과 sources/public 기반 Agent 패키지를 out/에 생성"
# 3) 검증
copilot -p "skills/verify.md 절차로 out/ 패키지를 검증하고 사람 확인 필요 항목 표시"
# 4) Studio에 setup.md대로 복붙 → 5) Teams 공유 (hooks/publish_to_teams.py)
```

## 산출물(out/)
| 파일 | Studio 위치 |
|------|------|
| `instructions.md` | Agent Instructions |
| `knowledge/*.md` | Knowledge 소스 |
| `skills.md` | Skills 설정 |
| `starter-prompts.md` | 추천 프롬프트 |
| `eval.md` | 품질 테스트 |
| `setup.md` | Studio 등록 단계 |

## 기본=공개 소스, 내부=꽂기
`sources/public`만 제출·재사용. `sources/internal`은 .gitignore(본사 FAQ 등 로컬만).
