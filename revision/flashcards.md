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
| 0011 | C | EU AI Act scope | Which Annex III point covers insurance, and which lines does it cover? | Point 5(c): risk assessment and pricing for natural persons, in life and health insurance only. Motor, liability, home and disability are not in 5(c). | 1 | 2026-12-03 |
| 0012 | C | EU AI Act scope | When can an Annex III system escape high-risk under Art. 6(3), and what blocks the escape? | Escape: no significant risk of harm and no material influence on the decision. Provider documents this first; authorities can challenge it. Blocked: profiling of natural persons is always high-risk. | 1 | 2026-12-03 |
| 0013 | C | EU AI Act scope | Is an AI that only routes health claims to adjusters in Annex III 5(c)? | Generally no. Claims management is outside 5(c). Re-check if the AI also scores claimant risk or influences the payout. | 1 | 2026-12-03 |
| 0014 | C | EU AI Act scope | An AI predicts medical costs for a risk group to set health premiums. In scope? | Yes, Annex III 5(c) (Commission example): risk assessment plus pricing in health insurance. A group model still counts if premiums affect individuals. | 1 | 2026-12-03 |
| 0015 | C | EU AI Act scope | What order do you use to answer an Annex III classification question in an interview? | Verdict first, then cite the rule, match the facts to the rule, then close the escape routes: Art. 6(3), profiling, and the 2 Dec 2027 date. | 1 | 2026-12-03 |
| 0016 | B | Secrets & identity | On Azure, which three parts let an app read a secret with no credential in its config? | Key Vault holds the secret. A Managed Identity is the app's identity. An RBAC role (e.g. Key Vault Secrets User) on the vault lets that identity read it. | 1 | 2026-12-03 |
