# Assessment: Agent loop
Date: 2026-11-28  
Mode: socratic  
Score: 72%  
Level assigned: L2  

## Strong areas
- Loop control flow: correctly traced stop_reason transitions and when to continue vs. stop.
- Unique-id matching: clearly explained how parallel tool calls each get their own tool_use id and must each receive a matching tool_result.
- Statelessness → context loss: understood that model memory lives in the message list, not in model weights; losing the list means losing context.

## Gaps
1. **Hard vs. soft termination safeguards.** Initially named only prompt instructions as termination criteria. Did not distinguish code-enforced caps (iteration counter, wall-clock timeout, token/cost budget) as the only hard guarantees.
2. **Audit-logging completeness.** Named stop_reason and tool name as audit fields. Missed the data fields: tool inputs, tool result, timestamp, model/version. EU AI Act Art. 12 requires the full decision record.

## Evidence
- Correctly traced the FNOL example (3 tool calls → claim #123).
- Identified stop_reason as the control signal.
- Explained structural id matching for parallel calls.
- Needed prompting on hard vs. soft safeguards and complete logging fields.

## Next steps
- L3 hands-on: minimal Python agent loop with max-iteration cap + JSONL audit log per turn.
