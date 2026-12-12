# Session log

<!-- The clerk appends one entry per session. Newest at the bottom. -->
<!--
## YYYY-MM-DD — <topics>
- Duration:
- Track(s):
- Artefacts:
- Mistakes:
- Next step:
-->

## 2026-11-28 — Agent loop
- Duration: 45 min
- Track(s): A (Agents & orchestration)
- Artefacts: notes/A-agents/agent-loop.md, references/claude/agent-loop.md (reference card)
- Mistakes: (1) Confused agent loop = model self-improving/learning. Loop is fixed scaffolding; model's tool choices are flexible judgment, weights never change. (2) Reached for prompt instructions as termination guarantees (soft, not code-enforced). (3) Structural id mismatch: orphaned tool_result when tool_use is dropped. (4) Incomplete audit logging: forgot data fields (inputs, results, timestamp, model/version). (5) Mislabeled loop cost driver (message re-send, not loop itself).
- Next step: L3 hands-on — minimal Python agent loop with max-iteration cap + JSONL audit log per turn.

## 2026-11-28 — Baseline diagnostic (Tracks A–D)
- Duration: 25 min
- Track(s): A, B, C, D
- Artefacts: learner/assessments/2026-11-28-baseline.md
- Mistakes: (1) Agent = memory/persistence (wrong: agent = action loop). (2) Could not name multi-agent patterns. (3) Did not know Azure Key Vault + Managed Identity. (4) Wrong Art. 5 example (medical records ≠ prohibition). (5) Did not know FNOL acronym. (6) Named "bias" instead of proxy discrimination.
- Next step: `/explain multi-agent patterns` (biggest gap); then L3 hands-on agent-loop build still pending.

## 2026-12-12 — Multi-agent patterns (orchestrator-subagents, handoff, evaluator-optimizer, choosing)
- Duration: ~25 min
- Track(s): A (Agents & orchestration)
- Artefacts: notes/A-agents/multi-agent-patterns.md, learner/assessments/2026-12-12-multi-agent-patterns.md, 5 flashcards (0011–0015) in revision/flashcards.md and revision/anki.csv, skills-matrix row updated, notes/INDEX.md updated
- Mistakes: (1) Called the monthly payment a "claim amount" (correct term: premium). (2) Orchestrator answer missed: orchestrator keeps control, subagents do not talk to each other, parallel vs sequential, human gate on payment. (3) Handoff example was a fixed chain (sequential pipeline, not runtime handoff). (4) Evaluator-optimizer example mixed routing with the quality loop; missed the "evaluator accepts" stop condition.
- Note: earlier multi-agent sessions (before today) were lost and never filed. This entry rebuilds them from a recall test. Result: L2 overall (informal, no percentage).
- Next step: Console API account + spend limit, then pair-mode hello_agent.py build (W1 plan, now ~1 week behind). NIST AI RMF moves to W2.
