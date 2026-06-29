# Agent Operating Instructions

이 repo는 skill 기반 하네스입니다. 모든 작업 전에 다음 문서를 활성 컨텍스트로 로드하세요.

1. `README.md` — 하네스 목적과 흐름
2. `CONTEXT.md` — 도메인 용어
3. `policies/` — 절대 규칙
4. `config/customer.yaml` — 고객 환경
5. `docs/adr/` — 결정 기록

## 핵심 원칙
- **사람이 주인공(grilling).** 생성은 자동, 확정은 사람. 예민케이스(라이선스/과금/보안)는 자동 답을 *제안*으로만 두고 사람 확인 후 진행.
- **출처 없으면 쓰지 않는다.** 모든 지식 항목은 `sources/`에 근거가 있어야 함.
- **앱 만들지 않음.** 산출물은 Copilot Studio에 넣을 패키지(md). UI/서버 만들지 말 것.
- 문서가 충돌하면 사용자에게 먼저 확인.

## skill 순서
gather → build-agent → verify → publish. 최신화: refresh(공개 업데이트) + grow-from-inbox(새 문의) → 재생성.
