# Skill: build-agent
gather 결과 + customer.yaml로 Copilot Studio Agent 패키지를 out/ 에 생성.
산출물:
- agent.bot.yaml  (BotDefinition: import용 agent 골격. customer.yaml로 치환)
- knowledge/*.md  (자체 FAQ 지식, 출처 포함; SharePoint 업로드 → grounding)
- skills.md       (가드레일 skill 설명)
- starter-prompts.md
- eval.md         (질문→기대답 테스트셋)
- setup.md        (Studio import + connection + knowledge 업로드 단계)
규칙: 챗봇/앱 코드 금지. 패키지만. 예민케이스는 policy 따라 [HUMAN REVIEW] 표시.
