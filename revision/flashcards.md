# Flashcards (spaced repetition)

Boxes: 1 → +1 day · 2 → +3 · 3 → +7 · 4 → +16 · 5 → +35.
The clerk adds cards. `/review` updates `box` and `due`.

| id | track | topic | question | answer | box | due |
|---|---|---|---|---|---|---|
| 0001 | C | EU AI Act scope | Is an AI system that prices **motor** insurance high-risk under Annex III? | No. Annex III 5(c) covers risk assessment and pricing for natural persons in **life and health** insurance only. Motor pricing is outside it (check Art. 50 and other duties still apply). | 1 | 2026-12-01 |
| 0002 | C | EU AI Act timeline | After the Digital Omnibus, when do Annex III high-risk duties apply? | 2 Dec 2027 (Annex I product-embedded: 2 Aug 2028). Art. 50 transparency: from 2 Aug 2026. | 1 | 2026-12-01 |
| 0003 | C | NIST AI RMF | Name the four functions of NIST AI RMF 1.0 and which one is cross-cutting. | Govern, Map, Measure, Manage. Govern is cross-cutting — it informs the other three. | 1 | 2026-12-01 |
| 0004 | A | Claude Code | Why are the Examiner and Explainer skills, not subagents? | Subagents run in isolated context and return one summary. A tutor or examiner needs live turn-by-turn dialogue in the main chat. | 1 | 2026-12-01 |
| 0005 | A | Agent loop | What makes your next API call fail structurally? | Any tool_use id without a matching tool_result in the next user message — or a tool_result whose tool_use was dropped (orphaned id). The rule works both ways. | 2 | 2026-12-02 |
| 0006 | A | Agent loop | Name three hard, code-enforced safeguards that guarantee an agent loop stops. | Max-iteration cap, wall-clock timeout, token/cost budget. A prompt instruction is soft — the model can ignore it. | 2 | 2026-12-02 |
| 0007 | A | Agent loop | For EU AI Act Art. 12 logging of an agent loop, what do you record each turn? | stop_reason, tool name + inputs, tool result, tool_use id, timestamp, model/version — the data and the decision. | 2 | 2026-12-02 |
| 0008 | A | Agent definition | What makes a system an AI agent (vs one LLM call)? | It runs a loop — calls tools, observes results, and decides the next step toward a goal. (Memory/persistence is a feature, not the definition.) | 2 | 2026-12-02 |
| 0009 | B | Secrets & identity | On Azure, how does an app fetch a secret (e.g. API key) without holding a credential? | Store it in Azure Key Vault; the app authenticates via a Managed Identity to fetch it — no secret in app config. | 1 | 2026-11-30 |
| 0010 | C | Insurance AI risk | When is insurance pricing AI high-risk under the EU AI Act? | Risk assessment & pricing for life/health insurance = high-risk (Annex III point 5(c)). Motor/general insurance is not listed, so not automatically high-risk. | 1 | 2026-11-30 |
| 0011 | A | Multi-agent patterns | In orchestrator-subagents, who keeps control and do subagents talk to each other? | The orchestrator keeps control: it splits, dispatches, collects, merges and replies. Subagents report only to the orchestrator and do not talk to each other. | 1 | 2026-12-13 |
| 0012 | A | Multi-agent patterns | How is a handoff different from a fixed agent chain? | A handoff moves full control to the next agent, chosen at runtime, with only needed context. A fixed chain is a sequential pipeline, not a handoff. | 1 | 2026-12-13 |
| 0013 | A | Multi-agent patterns | When does an evaluator-optimizer loop stop? | When the evaluator accepts the output against its rubric. An iteration, token or cost cap is the backstop. On cap, mark unreviewed and send to a human. | 1 | 2026-12-13 |
| 0014 | A | Multi-agent patterns | Why should the evaluator in evaluator-optimizer be independent of the optimizer? | It should use a different prompt, ideally a different model, so it checks the draft rather than repeating the writer's view. | 1 | 2026-12-13 |
| 0015 | A | Multi-agent patterns | Automotive "I had a crash": which pattern fits the first routing step, and what must be added? | Handoff: the agent picks the next owner right away. Add a deterministic code rule for escalation to emergency call or human. The LLM must not be the only guarantee. | 1 | 2026-12-13 |
