# 20-Week Roadmap — Hybrid "Build + Govern" Agentic AI Architect

Start: Mon 30 Nov 2026 · End: ~25 Apr 2027 · Budget: ~10 h/week (8–12)
Owner of this file: `roadmap-architect` (adapts it via `/plan-week`).

## The strategy in 4 lines
1. **Learn by shipping.** Every week produces one visible artefact.
2. **Every build has a governance twin.** Each project ships with its risk memo, system card and eval report.
3. **One domain story.** Insurance, bridged from your automotive voice work.
4. **Prove, don't assume.** Levels move only through `/examine`.
5. **Budget-safe.** One topic per session, max 5 Claude sessions/week, ~40% offline.
   Multi-agent grows one agent at a time (ladder R1–R5). See `budget.md`.

## The topic loop (every topic, every time)
Explain (`/explain`) → Mini build (pair mode) → Prove (`/examine`) → `/wrap` → `/clear`.
Gate: move on at L3, or after 2 attempts (then revisit from backlog).

## Portfolio (what interviewers will see)
| # | Project | Builder skill shown | Governance skill shown | Ship week |
|---|---|---|---|---|
| P0 | **Learning OS** (this repo) | Claude Code: CLAUDE.md, skills, subagents, hooks | Audit-log hook, human-in-the-loop by design | W5 (README) |
| P1 | **ClaimPilot** — in-car voice → motor claim (FNOL) intake agent | Single agent, tools, MCP server, evals, Docker, CI | EU AI Act classification (not Annex III), Art. 50 disclosure, NIST Map | W5 |
| P2 | **UnderwriteGuard** — multi-agent life/health underwriting assistant (synthetic data) | Orchestrator-workers, human review gate, Azure deploy, observability | High-risk Annex III 5(c): Art. 9–15 mapped to features, fairness tests, FRIA | W10 |
| P3 | **ComplyCopilot** — governance agent: AI system description in → classification + gap analysis out, with citations | RAG over legal text, MCP "frameworks" server, eval suite | NIST ↔ ISO 42001 ↔ EU AI Act crosswalk, ISO 42005 impact assessment | W15 |
| P4 | **Capstone: Governed Agent Platform** — P3 audits P1 + P2; AIMS-lite pack | Monitoring dashboard, incident runbook | ISO 42001 AIMS-lite: policy, roles, risk register, Statement of Applicability; post-market monitoring | W18 |

Every project ships: repo · README with architecture diagram · risk classification memo ·
system card · eval report · 2-min demo GIF/video · 60-sec pitch · 3 STAR stories.

## Weekly rhythm (~10 h)
| Day | Time | Mode | Command |
|---|---|---|---|
| Daily | 10 min | Review | `/review` (phone OK) |
| Mon | 1 h | Learn | `/explain <topic>` |
| Tue | 2 h | Build | pair mode |
| Wed | 1.5 h | Build | pair mode |
| Thu | 1 h | Govern | map the build to a framework |
| Sat | 2.5 h | Build / Ship | pair mode |
| Sun | 1 h | Prove + plan | `/examine` → `/wrap` → `/plan-week` |

---

## Phase 0 — Set up and baseline (W0: 30 Nov – 6 Dec)
- [ ] Install Claude Code (Claude Desktop → **Code** tab, or terminal). Sign in with Pro.
- [ ] Make sure no `ANTHROPIC_API_KEY` env var is set in the shell you use for Claude Code (it would bill the API instead of Pro).
- [ ] Create private GitHub repo `agentic-governance-lab`; add this kit; push.
- [ ] Run `/examine baseline` (~20 min) → `/wrap`.
- [ ] Run `/plan-week 10` → Week 1 plan.
- [ ] For project code later: create a Claude Console (API) account with a small prepaid credit and a spend limit. API billing is separate from Pro.
- **Artefact:** baseline result in `learner/assessments/`.

## Phase 1 — Agent foundations + governance basics (W1–W5) → ships P1
| Week | Learn (A/B) | Govern (C) | Build | Artefact |
|---|---|---|---|---|
| W1 (7 Dec) | Agent loop, tool use, `stop_reason` | NIST AI RMF 1.0: 4 functions, trustworthy characteristics | 2-tool agent in Python (Claude API) | `projects/p1/hello_agent.py` + note |
| W2 (14 Dec) | Structured output, context engineering | EU AI Act: roles (provider/deployer), risk tiers, Art. 5, Art. 50 | P1 skeleton: transcript → FNOL JSON | P1 risk classification memo v1 |
| W3 (21 Dec) *lighter if holidays* | MCP: servers, tools, resources | Record-keeping as a design habit | MCP server `policy-db` (synthetic policies) + Claude Code audit-log hook | MCP server + `logs/audit.jsonl` |
| W4 (28 Dec) *lighter if holidays* | Evals: golden sets, LLM-as-judge | NIST Measure (MS) subcategories | 20-case golden set for P1 | `eval_report.md` v1 |
| W5 (4 Jan) | Docker, GitHub Actions (CI runs evals) | NIST AI 600-1: 12 GenAI risks → P1 risk table | Containerise P1 | 🚀 **Ship P1 + P0 README**, LinkedIn post #1 |

## Phase 2 — Multi-agent + cloud + high-risk (W6–W10) → ships P2
| Week | Learn (A/B) | Govern (C/D) | Build | Artefact |
|---|---|---|---|---|
| W6 (11 Jan) | Multi-agent patterns: orchestrator-worker, handoff, evaluator-optimizer | Art. 6 + Annex III 5(c); Art. 6(3) derogation; insurance value chain | P2 design doc + diagram | Classification memo: why P2 is high-risk and P1 is not |
| W7 (18 Jan) | Agent SDK orchestration / subagents | Art. 9 risk management, Art. 10 data governance | Orchestrator + extractor + risk-scorer (synthetic applicants) | Risk register v1 |
| W8 (25 Jan) | Human-in-the-loop: gates, escalation, overrides | Art. 14 human oversight, Art. 12 logging | Reviewer gate + structured decision logs | Oversight design note |
| W9 (1 Feb) | Azure: Container Apps, Managed Identity, Key Vault, App Insights; Claude via API or Microsoft Foundry | Art. 15 accuracy, robustness, cybersecurity | Deploy P2; prompt-injection tests | Live demo URL (synthetic) |
| W10 (8 Feb) | Fairness metrics, proxy discrimination | Art. 13 instructions for use; Art. 26 deployer duties; Art. 27 FRIA | Fairness test suite | 🚀 **Ship P2**, post #2 |

## Phase 3 — Governance engineering (W11–W15) → ships P3
| Week | Learn (A) | Govern (C) | Build | Artefact |
|---|---|---|---|---|
| W11 (15 Feb) | RAG with citations over legal text | ISO/IEC 42001 clauses 4–10, PDCA, AIMS scope | Ingest AI Act + NIST texts (ISO: own paraphrased notes only) | P3 skeleton |
| W12 (22 Feb) | MCP server design for knowledge tools | ISO 42001 Annex A + Statement of Applicability; crosswalk NIST ↔ ISO ↔ EU | MCP server `frameworks` (lookup + crosswalk tools) | Crosswalk table; start STAR story bank |
| W13 (1 Mar) | Evals for governance outputs | ISO/IEC 42005 impact assessment; ISO/IEC 23894 risk | 25 golden cases incl. traps (motor vs life) | Accuracy report |
| W14 (8 Mar) | Agent security: prompt injection, tool least privilege | NIST Manage + incident response | Threat model + hardening | Threat model doc |
| W15 (15 Mar) | — | — | Polish | 🚀 **Ship P3**, post #3, mock interview #1 |

## Phase 4 — Capstone + job sprint (W16–W20)
| Week | Focus | Artefact |
|---|---|---|
| W16 (22 Mar) | Capstone design: P3 audits P1 + P2; AI policy, roles/RACI, risk register, SoA | AIMS-lite pack v1 |
| W17 (29 Mar) | Monitoring dashboard (eval trend, override rate, incidents); post-market monitoring (Art. 72), serious incidents (Art. 73). **Start applying (5/week).** CV + LinkedIn rewrite | Dashboard + incident runbook |
| W18 (5 Apr) | Capstone polish; 5-min demo video; blog | 🚀 **Ship P4** |
| W19 (12 Apr) | Interview sprint: agent system design + governance case + behavioural, 2 mocks/week (`/examine interview`) | Mock scores ≥ 80% |
| W20 (19 Apr) | Applications, follow-ups. Optional cert decision (e.g. IAPP AIGP or ISO/IEC 42001 Lead Implementer) — after the portfolio, not before | Pipeline tracker |

## Backlog (pull in only if ahead)
- Claude Code redesigned Projects (coordinator + parallel threads) — watch usage limits.
- Agent memory patterns in depth.
- US state AI laws and UK approach (for global roles).
- OpenTelemetry tracing for agents.

## Change log
<!-- roadmap-architect: one line per change -->
- 2026-11-28 — v1 created.
