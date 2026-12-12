---
topic: Multi-agent patterns (orchestrator-subagents, handoff, evaluator-optimizer) + choosing one
track: A-agents
level: L2
updated: 2026-12-12
source: TODO (no external source; session recall test, 2026-12-12)
---

# Multi-agent patterns

## One line
Three ways to split work across agents: an orchestrator hands out subtasks and merges results; a handoff passes full control to the next agent; an evaluator-optimizer loops a draft between a writer and a checker until the checker accepts.

## Parts (3–5)
- **Orchestrator-subagents** — the orchestrator keeps control. It receives the task, splits it, assigns subtasks, collects results, merges them, and replies to the user. Subagents report only to the orchestrator; they do not talk to each other. The orchestrator decides parallel vs sequential.
- **Handoff** — control moves fully to the next agent, with the context it needs. The previous agent loses control. The current agent picks the next agent at runtime. The user talks to the active agent directly.
- **Evaluator-optimizer** — the optimizer produces one output. The evaluator checks it against explicit criteria (a rubric). The optimizer revises. Stop when the evaluator ACCEPTS. A cap on iterations, tokens or cost is the safety net.
- **Pattern vs sequence** — a fixed chain of agents is a sequential pipeline, not a handoff. A handoff is decided at runtime.
- **Independent evaluator** — use a different prompt, ideally a different model, so the checker is not the same as the writer.

## Workflow
1. Pick the pattern from the task shape (see Example: choosing).
2. Orchestrator: split the task, decide parallel or sequential, dispatch, collect, merge, reply.
3. Handoff: current agent decides the next owner, passes only the needed context, logs from / to / when / why.
4. Evaluator-optimizer: draft → evaluate against rubric → accept, or revise. Check the iteration cap each round. On cap, mark the output unreviewed and send it to a human.
5. Governance gate: any high-impact step (for example, a payment) needs a human approval step or a code-enforced limit.

## Example (insurance / in-car voice)
**Orchestrator-subagents (claim):** Orchestrator gets a claim. Validity agent and premium check run in parallel. Billing agent runs next. Payment agent runs only after eligibility passes. Payment needs a human approval gate or a code-enforced limit.

**Handoff (support → claims → adjuster):** Support agent hears "I had an accident". It hands off to the claims agent. If injury is reported, the claims agent hands off to a human adjuster. Pass only the claim fields needed. Billing does not need health details. Log every handoff: from, to, when, why.

**Evaluator-optimizer (decision letter):** Optimizer drafts a claim-decision letter. Evaluator checks: the policy clause is cited, no unsupported facts, tone is correct. Optimizer revises until the evaluator accepts or the cap is reached.

**Choosing (automotive, "I had a crash"):**
- Handoff fits: the agent picks the next owner right away.
- Orchestrator needs a decomposable task (it must split into subtasks).
- Evaluator-optimizer needs a draft to check.
- Crash is safety-critical. Add a deterministic code rule for escalation (keywords or crash signal → emergency call or human). The LLM must not be the only guarantee.
- Patterns can nest. A claims agent may later orchestrate subagents.

## How it links to other notes
- [[agent-loop]] — each agent in these patterns runs its own tool loop.
- Guardrails and human-in-the-loop — approval gates on payment and escalation (note not yet written).
- Agent memory and state — handoffs need context passed explicitly (note not yet written).

## Traps I fell into
- **Wrong term.** Called the monthly payment a "claim amount". The monthly payment is a **premium**.
- **Orchestrator answer incomplete.** Missed: the orchestrator keeps control; subagents do not talk to each other; parallel vs sequential is the orchestrator's call; human gate on payment.
- **Handoff example was a chain.** Gave a fixed chain (check → filter → recommend → bill). That is a sequential pipeline, not a runtime handoff.
- **Mixed two patterns.** Evaluator-optimizer example mixed routing (handoff) with the quality loop.
- **Missed the stop condition.** Evaluator-optimizer must stop when the evaluator accepts, with an iteration cap as the backstop.

## 60-second interview answer
"There are three patterns. In orchestrator-subagents, one orchestrator keeps control, splits the task, and merges results. Subagents report only to it. I decide parallel or sequential, and I gate high-impact steps like payment with a human or a code limit. In a handoff, control moves fully to the next agent with only the context it needs. The agent picks the next owner at runtime, and I log every handoff. A fixed chain is a pipeline, not a handoff. In evaluator-optimizer, a writer drafts, an independent evaluator checks against a rubric, and the writer revises until the evaluator accepts. A cap stops the loop, and capped output goes to a human. For a crash report in a car, I would use a handoff, because the agent must route right away. Crash escalation must also be a code rule, not only the LLM."
