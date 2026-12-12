# Agent loop (LLM tool-use loop)
source: https://code.claude.com/docs/en/agent-sdk/agent-loop
source2: https://docs.claude.com/en/api/handling-stop-reasons
id: Claude Messages API — stop_reason field; tool_use / tool_result blocks
checked: 2026-11-28

## Key points (paraphrased, max 6 bullets)
- The agent loop = the model repeatedly requesting a tool and your app returning
  the result, with no user input in between, until the task is finished.
- Each model turn carries a `stop_reason`. `stop_reason: "tool_use"` means the
  model wants to run a tool; `end_turn` means it gave a final answer (loop stops).
- A `tool_use` block has `id`, `name`, `input` (matching the tool's `input_schema`).
  Your code runs it and returns a `tool_result` matched back by that `id`.
- Other stop reasons: `max_tokens` (hit output cap), `refusal` (model declined),
  `pause_turn` (a server-tool loop hit its iteration limit — send content back).
- The loop is fixed scaffolding; the model's tool *choices* are flexible judgment.
  Weights never change — the model does not "learn" across loops.
- Safety: always append the tool result before the next call, and cap max iterations
  (else the model can repeat the same call forever).

## How it links to my projects
- P1 ClaimPilot: driver transcript → `get_policy(plate)` → `create_fnol(...)` loop,
  ending at `end_turn`. Set a max-iteration cap.
- Governance: every loop turn is a discrete, loggable action — maps to EU AI Act
  Art. 12 (logging) and Art. 14 (human oversight) when I design P2.
