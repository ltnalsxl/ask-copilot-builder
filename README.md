# Copilot Agent Forge

> **공식 Copilot 문서를 재료로, 고객용 Copilot 지원 Agent(Copilot Studio)를 만들 패키지를 자동으로 뽑고·검증하고·최신 유지하는 하네스.**

Copilot 도입 직후 IT팀엔 같은 문의가 쏟아집니다. FAQ/지원 Agent가 필요하지만, 매번 공식 문서를 모아
지식으로 정리하고 검증해 Studio에 넣는 일은 반복 노동이고, Copilot은 너무 자주 바뀌어 금방 낡습니다.

**Agent Forge는 앱이 아니라 하네스입니다.** `config/customer.yaml`만 바꾸면 CSA도 고객도 동일한 절차로
**Copilot Studio Agent 패키지**(instructions·knowledge·skills·eval·setup)를 뽑고, 검증하고, 자동 최신화합니다.

## 컨셉 한 장
```mermaid
flowchart LR
  D[공식 Copilot 문서<br/>sources/public] --> G[gather 정리]
  C[config/customer.yaml] --> B
  G --> B[build-agent<br/>패키지 생성]
  B --> V{verify<br/>출처·환각·예민케이스}
  V -->|사람 확인| SP[SharePoint 업로드<br/>= 배포본]
  SP --> ST[Copilot Studio 연결 → 챗봇]
  U[공식 업데이트] --> R[refresh<br/>주1회 자동·PR 제안] --> B
  V --> T[Teams 공지]
```
밀가루(문서) → 반죽(지식 md) → 키트(패키지) → 빵(챗봇). **우리는 키트 공장.**

## 누구를 위한 것
- **CSA**: 새 고객마다 처음부터 만들던 노가다 제거 (며칠 → 분)
- **고객 IT팀**: clone + config로 직접 만들고 운영 (자립)
- **타 CSA/파트너**: config만 교체해 재사용

## 산출물 = Studio Agent 패키지(out/)
| 파일 | Studio 위치 |
|------|------|
| instructions.md | Agent Instructions |
| knowledge/*.md | Knowledge (작업본; 배포는 SharePoint URL 연결) |
| skills.md | Skills |
| starter-prompts.md | 추천 프롬프트 |
| eval.md | 품질 테스트 |
| setup.md | 등록 단계 (new Studio, topic 없음) |

## 유지(핵심)
- **공식 업데이트**: GitHub Actions(주1회) → refresh → 낡은 항목 PR 제안 → 사람 머지 → Teams 공지
- **지식 형식**: md로 생성·검증·버전관리(작업본), SharePoint로 배포(Studio가 URL 참조 → 복붙 반복 X)
- 예민케이스(라이선스/과금/보안)는 자동 확정 금지 → [HUMAN REVIEW]

## 사용
```bash
cp config/customer.example.yaml config/customer.yaml
copilot -p "skills/build-agent.md 절차로 out/ 패키지 생성"
copilot -p "skills/verify.md 절차로 검증, 사람 확인 항목 표시"
# setup.md대로 Studio 연결 → 챗봇
```
공개 소스만 기본. 내부 FAQ는 sources/internal(.gitignore). 로우코드 전용(프로코드 export는 옵션).
