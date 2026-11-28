# Budget plan — learn fully, never get stuck mid-week

There are **two separate meters**. Don't mix them up.

| Meter | What uses it | Limit | Who controls it |
|---|---|---|---|
| **1. Claude Pro plan** | claude.ai chats + Claude Code sessions (learning, pair coding, subagents) | 5-hour session limit + weekly limit, shared across claude.ai and Claude Code | Anthropic sets it; you pace it |
| **2. API credit** | Your own agents in P1–P4 calling Claude | Pay per token | **You** set a hard monthly spend limit in the Claude Console |

Azure is a third bill for P2–P4 deploys: use free credits, scale to zero, set a budget alert, delete resources after demos.

---

## Meter 1 — Pro plan rules
1. **One topic per session.** Explain → mini build → examine → `/wrap` → `/clear`.
2. **Sessions ≤ 90 min.** Long chats make every new turn more expensive.
3. **Max 5 Claude sessions per week.** The rest is offline work.
4. **Models:** Sonnet by default (`/model sonnet`). Clerk on Haiku. Opus only when stuck.
5. **Plan once a week** (`/plan-week` on Sunday). Not daily.
6. **Pair mode:** you write the code; Claude reviews the diff. Cheaper and you learn more.
7. **Read official texts yourself.** Paste only the paragraph you need explained.
8. **Flashcards offline:** import `revision/anki.csv` into Anki (free). Use `/review` with Claude max 2×/week.
9. **One subagent at a time.** No parallel threads or agent teams.
10. **Midweek check:** look at your usage on Wednesday. If you have used more than ~60% of the week, switch the rest of the week to offline tasks.

### Weekly split of Pro usage (target)
| Mode | Share |
|---|---|
| Build (pair mode) | 35% |
| Learn (`/explain`) | 25% |
| Prove (`/examine`) | 20% |
| Clerk + plan | 10% |
| Buffer | 10% |

### Weekly split of your ~10 hours
| Type | Hours | Examples |
|---|---|---|
| With Claude | ~6 | 5 sessions |
| Offline | ~4 | read framework text, write code solo, Anki, write README/posts |

---

## Meter 2 — API rules for your own agents
1. **Hard spend limit** in the Console before the first API call. Start small; raise only with a reason.
2. **Develop on Haiku.** Switch to Sonnet only for the final eval run and the demo.
3. **Small tests daily (5 cases), full eval weekly (20–25 cases).**
4. **Cap everything:** `max_tokens` per call, max loop turns per agent (e.g. 6), max agents per run.
5. **Prompt caching** for long, stable prompts (system prompt, regulation text).
6. **Record and replay:** save real responses as test fixtures. Unit tests run on recordings, not live calls.
7. **Log tokens and cost per run** in `logs/`. This is also a governance artefact (cost and resource monitoring).

## The multi-agent ladder (P2) — add one agent at a time
Each rung is one week. Measure tokens per run before you climb.

| Rung | Week | System | Question to answer |
|---|---|---|---|
| R1 | W1–W5 | 1 agent + tools (P1) | Baseline tokens per run |
| R2 | W6 | 2 agents with a handoff | What does the second agent cost? Is it worth it? |
| R3 | W7 | Orchestrator + 2 workers | Does orchestration improve the eval score enough to pay for itself? |
| R4 | W8 | + human review gate | How often does a human override? |
| R5 | W9 | Deploy on Azure + monitoring | Cost per case in production |

Interview line you'll earn: *"I added agents one at a time and measured the cost and quality of each step. I only kept an agent when the eval gain justified the extra tokens."*
