---
topic: LLM tool use & the agent loop
track: A-agents
level: L2
updated: 2026-12-19
source: https://code.claude.com/docs/en/agent-sdk/agent-loop + https://docs.claude.com/en/api/handling-stop-reasons (2026-11-28)
---

# LLM tool use & the agent loop

## One line
An agent loop = model requests a tool → your code runs it → result fed back → repeat, until stop_reason is "end_turn".

## Parts (3–5)
- **stop_reason** — the signal that tells your loop whether to continue or stop. "tool_use" = more tools to run; "end_turn" = done; others: max_tokens, refusal, pause_turn.
- **tool_use block** — a request from the model carrying id (unique per call), name, and input (matching the tool's schema).
- **tool_result** — your response, carrying the SAME id as the tool_use it answers. Must exist for every tool_use, and vice versa (structural rule).
- **Statelessness** — the model has no memory between API calls. All context (history, state) lives in YOUR message list. Lose the list → lose the context.
- **Parallel tool calls** — each tool_use gets a unique id; each gets its own tool_result in the next user message.
- **Termination** — code-enforced caps (max-iteration, wall-clock timeout, token/cost budget) guarantee stopping. Prompt instructions are soft; the model can ignore them.
- **Audit logging** — each loop turn records: stop_reason, tool name + inputs, tool result, tool_use id, timestamp, model/version. Data + decision, not just reasoning.

## Workflow
1. Send the user message + full message history to the API (with tools defined).
2. Parse the response: check stop_reason.
3. If "tool_use": extract each tool_use block (id, name, input). Run your tool code. Collect the results.
4. Append assistant message (with all tool_use blocks) to history.
5. Append a user message with tool_result for each tool_use (matching ids). Log this turn.
6. If stop_reason was "end_turn": extract the text response and return. Otherwise, loop to step 1.
7. Hard safeguards: before step 1, check iteration count, elapsed time, token budget. If any exceeded, break and report.

## Tool use in code (flow)
Diagram and code: [flow diagram](hello-agent-flow.svg)
- **Two programs.** The model runs on Anthropic's server. Your Python script runs on your machine. The model cannot run functions or see your computer. It only asks.
- **tool_use block.** The API puts it in response.content with id, name, and input. You do not write it. Your code reads it.
- **Run the tool.** Your code runs the matching function: `TOOL_FUNCS[block.name](**block.input)`. Double `**` passes keyword arguments. Single `*` passes only the dict keys.
- **tool_result.** Your code builds it: type "tool_result", tool_use_id = block.id, content = json.dumps(result). Content must be a string. The tool_use_id links the answer to its request.
- **One user message per turn.** All tool_results from one assistant turn go in ONE user message, as a list, appended after the for-loop. Exact API rule: TODO: clarify.
- **Loop order.** 0 setup messages and start. 1 timeout guard. 2 call model. 3 append assistant reply. 4 check stop_reason ("end_turn" returns text). 5 run tools. 6 send results back. 7 after the loop, raise GuardTripped("iteration cap reached").
- **Guards are code.** Caps are enforced by code, not by prompt rules, because a prompt can be ignored.
- **messages grows.** The model has no memory, so you re-send the list every call. Send 1 = 1 item. Send 2 = 3 items (user, assistant tool_use, user tool_result). Send 3 = 5 items.

**Worked example (healthcare intake, fictional patient).** Maria Keller asks to book a check-up on 2026-12-21 at 10:30. The model asks for check_calendar first, then create_appointment_request. Each request gets one tool_result, and the loop continues.

## Example (insurance / in-car voice)
**Scenario:** Driver in car says "I hit a pole, start a claim." ClaimPilot (P1) intake agent.

| Turn | Actor | Action | stop_reason |
|---|---|---|---|
| 1 | assistant | tool_use id=A: get_policy(plate="ABC123") | "tool_use" |
| 2 | user | tool_result id=A: "policy active, coverage $50k" | — |
| 3 | assistant | tool_use id=B: create_fnol(policy_id=..., damage="pole strike") | "tool_use" |
| 4 | user | tool_result id=B: "claim #123 opened, next: estimate" | — |
| 5 | assistant | "Claim 123 opened. A mobile estimator will call you within 2 hours." | "end_turn" |

Three loop turns. Each row appends to the message list; none are replaced. Turn 5 has the final answer. If turn 2 tool had failed (is_error: true), the model could retry or explain the failure in turn 3.

## How it links to other notes
- [[context-and-prompt-engineering-structured-output]] — the system prompt and input schema shape tool requests.
- [[rag]] — tools often fetch documents; the loop runs retrieval.
- [[mcp-servers-tools-resources]] — MCP resources and tools are the bridge to your agent's external world.
- [[agent-memory-and-state]] — statelessness means your code must persist memory outside the message list.
- [[guardrails-and-human-in-the-loop]] — stop_reason "pause_turn" and tool filters gate requests.
- [[agent-security]] — tool_use ids and input validation prevent injection.

## Traps I fell into
- **Learned vs. rule-based confusion.** The loop scaffolding is fixed (stop_reason checks, id matching). The model's *decisions* (which tool to call, with what input) are flexible judgment. Weights never change between turns; the model is not learning from the loop.
- **Mistook termination guarantees.** A prompt instruction ("run at most 5 iterations") is soft advice. The model can ignore it. Only code-enforced caps (iteration counter, timeout, token budget) are hard guarantees.
- **Structural id mismatch.** I initially missed that an orphaned tool_result (whose tool_use was dropped from an earlier turn) will cause the API to reject the call. The rule works both ways: every tool_use needs a tool_result, and vice versa.
- **Incomplete audit logging.** I logged stop_reason and tool name. I forgot the *data*: tool inputs, tool result, timestamp, model/version. Governance audits (EU AI Act Art. 12) need the full decision record.
- **Confused loop cost.** The whole message history is re-sent in every call, so cost grows with loop length. For 10-turn loops, that's expensive. Persist to a DB for crash recovery, not to save re-sending cost.
- **Wrote the tool_use block myself.** The model creates it. My code only reads it and runs the tool. I did not know this until the flow was explained.
- **Hardcoded the tool name and input.** I wrote `TOOL_FUNCS["get_policy"]` and fixed input. Use block.name and block.input.
- **Single `*` instead of `**`.** Single star unpacks dict keys, not keyword arguments.
- **One user message per tool_result.** Put all results of one turn in one user message, as a list, after the loop.
- **Missing end_turn branch and final guard.** The loop needs an end_turn return and a GuardTripped raise after the loop. The timeout raise also needs a message.

## 60-second interview answer
"An agent loop is a fixed scaffolding where the model requests a tool, your code runs it, and you feed the result back. The model's decision to use a tool is flexible judgment; the loop itself is deterministic. I control flow with stop_reason checks. Each tool_use gets a unique id; every tool_result must carry that same id — structurally, this prevents orphaned requests and API rejection. The model has no memory between calls; all context lives in my message list. If I lose the list, context is gone. I enforce termination with code — a max-iteration counter, a wall-clock timeout, a token budget — not just a prompt instruction. And for governance, I log every turn: stop_reason, tool name, inputs, result, the unique id, timestamp, and model version. The audit trail shows what happened, not just why."
