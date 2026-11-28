# Agentic Governance Lab

A personal learning OS built on Claude Code. Four AI helpers plan, teach, test
and take notes, so I can focus on learning and building a portfolio for
hybrid "build + govern" agentic AI roles.

## The team
| Helper | Type | Job |
|---|---|---|
| Roadmap Architect | subagent | Plans each week from real progress. Keeps the mindmap. |
| Explainer | skill `/explain` | Teaches at my level, or one level harder. |
| Examiner | skill `/examine` | Socratic, interview and predict modes. Moves my level. |
| Clerk | subagent (Haiku) | Files notes, flashcards, logs. Nothing else. |
| Helpers | skills `/review` `/wrap` `/plan-week` `/fetch-reference` | Daily drill, session close, weekly plan, official sources. |

Why two are skills and two are subagents: a subagent works in its own context and
returns one summary. Teaching and testing need live back-and-forth, so they run in
the main chat as skills.

## Setup (once, ~30 min)
1. **Install Claude Code.** Easiest: install Claude Desktop, sign in with your Pro
   account, open the **Code** tab. (Or install the terminal version from the Claude Code docs.)
2. **Check billing.** If an `ANTHROPIC_API_KEY` environment variable is set,
   Claude Code bills the API instead of your Pro plan. Remove it for this repo.
3. **Create the repo.** New private GitHub repo `agentic-governance-lab`. Copy this
   kit in. `git init`, commit, push.
4. **Open the folder in Claude Code.** CLAUDE.md loads automatically.
5. **First run:** `/examine baseline` → `/wrap` → `/plan-week 10`.

## Daily use
- Start: open the repo in Claude Code. Say "What's today's session?"
- During: `/explain`, build in pair mode, `/examine`.
- End: `/wrap`.
- Sunday: `/plan-week`.
- On the phone: `/review`-style drills in the claude.ai Project (see below).

## How claude.ai (web/mobile) and Claude Code work together
| Where | Use it for |
|---|---|
| **Claude Code** (desktop app or terminal, this repo) | The main home. Agents, skills, notes, project code, git. |
| **claude.ai Project "Agents and Governance"** | Reading PDFs, long thinking chats, voice-mode revision on the phone. Keep the blueprint there. |
| **GitHub** | The bridge. Code and notes live in the repo. |
| **Claude Code on the web** (cloud sessions on your GitHub repo) | Work from any device, or let a task run while you're away. |

To revise on the phone: add the repo's `notes/` and `revision/` folders to the
claude.ai Project via its GitHub option (if your Project shows one), or paste
`revision/flashcards.md` into the Project as a doc each Sunday.

## Rules
Synthetic data only · no secrets in git · nothing from my employer.
