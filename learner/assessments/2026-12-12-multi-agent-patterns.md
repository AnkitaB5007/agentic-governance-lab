# Assessment: Multi-agent patterns
Date: 2026-12-12  
Mode: recall test (/examine style, one question at a time; no new teaching except corrections)  
Score: none (informal recall test, no percentage)  
Level assigned: L2 (overall). Per pattern: orchestrator-subagents L2, handoff L2, evaluator-optimizer L2. Scenario choice: solid, early L3 reasoning.  
Note: earlier multi-agent sessions (before 2026-12-12) were lost and never filed. This session rebuilt them from recall.

## Strong areas
- Choosing a pattern for an automotive crash report: picked handoff, reasoned about who routes next.
- Saw that a crash needs a code-enforced escalation rule, not only the LLM.
- Explained the basic shape of each pattern.

## Gaps
1. **Orchestrator details.** Missed that the orchestrator keeps control, that subagents do not talk to each other, that the orchestrator decides parallel vs sequential, and that payment needs a human gate.
2. **Handoff vs pipeline.** Gave a fixed chain as a handoff example. A fixed chain is a sequential pipeline. A handoff is decided at runtime.
3. **Evaluator-optimizer.** Mixed routing (handoff) with the quality loop. Missed the stop condition: stop when the evaluator accepts.
4. **Terminology.** Called the monthly payment a "claim amount". The correct term is premium.

## Evidence
- Orchestrator-subagents: L2 (needed prompting on control, parallel vs sequential, human gate).
- Handoff: L2 (chain example corrected to runtime routing).
- Evaluator-optimizer: L2 (needed prompting on the accept stop condition).
- Scenario choice (automotive crash): solid; early L3 reasoning.

## Next steps
- L3 needs a build. Planned W6.
