# 20-Week Roadmap — Hybrid "Build + Govern" Agentic AI Architect

Start: Mon 30 Nov 2026 · End: ~25 Apr 2027 · Budget: ~10 h/week (8–12)
Owner of this file: `roadmap-architect` (adapts it via `/plan-week`).

## The strategy in 4 lines
1. **Learn by shipping.** Every week produces one visible artefact.
2. **Every build has a governance twin.** Each project ships with its risk memo, system card and eval report.
3. **One domain story.** Healthcare and health insurance. Your in-car voice-assistant work is a strength in your story (speech, latency, safety-critical UX), not a project.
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
| P1 | **ClinicIntake** — clinic appointment-intake voice agent. Tools: `check_calendar`, `create_appointment_request`. Sends a structured request to a human receptionist queue. Admin only: no diagnosis, no medical advice, no urgency judgement. Emergency keywords (e.g. chest pain, breathing trouble) trigger a code-enforced stop + transfer to a human + a message to call emergency services. | Single agent, tools, MCP server, evals, Docker, CI | Risk classification memo (not Annex III; why; symptom-based triage would move toward Annex III point 5(d) emergency triage or medical-device rules — **verify with /fetch-reference**), Art. 50 AI disclosure at call start, GDPR Art. 9 health-data awareness, NIST Map. Synthetic scripted transcripts only. | W5 |
| P2 | **UnderwriteGuard** — multi-agent health-insurance underwriting assistant (synthetic applicants) | Orchestrator-workers, human review gate, Azure deploy, observability | High-risk Annex III point 5(c) (risk assessment and pricing, life/health): Art. 9–15 mapped to features (as ADRs + user stories + acceptance criteria), fairness tests, FRIA. Note: health *claims management* is generally outside 5(c) per the Commission — do not frame a claims reviewer as 5(c) (verify with /fetch-reference). | W10 |
| P3 | **ComplyCopilot** — healthcare AI compliance copilot: description of a medical AI tool in → EU AI Act + medical-device classification and gap analysis out, with citations | RAG over legal text, MCP "frameworks" server, eval suite | NIST ↔ ISO 42001 ↔ EU AI Act crosswalk, ISO 42005 impact assessment. Medical-device rules: verify with /fetch-reference before any citation. | W15 |
| P4 | **Capstone: Governed Agent Platform** — P3 audits P1 + P2; AIMS-lite pack | Monitoring dashboard, incident runbook | ISO 42001 AIMS-lite: policy, roles, risk register, Statement of Applicability; post-market monitoring | W18 |
| Bonus | *Optional, only if ahead:* clinical note drafter (transcript → draft note, clinician approves) | Human approval gate, structured output | Human oversight; GDPR Art. 9; medical-device boundary check (verify with /fetch-reference) | After W15, backlog |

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
| W1 (7 Dec) | Multi-agent patterns (swap — agent loop already L2 pre-week; loop reaches L3 via the Build column) | NIST AI RMF 1.0: 4 functions, trustworthy characteristics | 2-tool agent in Python (Claude API) + code-enforced iteration cap/timeout + JSONL audit log. Tools: `check_calendar`, `create_appointment_request` | `projects/p1-clinic-intake/hello_agent.py` + note |
| W2 (14 Dec) | Structured output, context engineering | EU AI Act: roles (provider/deployer), risk tiers, Art. 5, Art. 50 (+ GDPR link, Art. 9 health data) | P1 skeleton: scripted transcript → appointment-request JSON for the receptionist queue; admin-only scope in the system prompt | P1 risk classification memo v1 (not Annex III; 5(d) / medical-device boundary marked "verify with /fetch-reference") |
| W3 (21 Dec) *lighter if holidays* | MCP: servers, tools, resources | Record-keeping as a design habit | MCP server `clinic-calendar` (synthetic slots) + Claude Code audit-log hook. Add code-enforced emergency-keyword stop + human transfer | MCP server + `logs/audit.jsonl` |
| W4 (28 Dec) *lighter if holidays* | Evals: golden sets, LLM-as-judge (tool vocab: DeepEval, RAGAS — you build your own; just speak to these) | NIST Measure (MS) subcategories | 20-case golden set for P1: booking, reschedule, emergency keywords, out-of-scope asks (diagnosis, advice, "is this urgent?") | `eval_report.md` v1 |
| W5 (4 Jan) | Docker, GitHub Actions (CI runs evals as policy-as-code) | NIST AI 600-1: 12 GenAI risks → P1 risk table; Art. 50 disclosure at call start checked in evals | Containerise P1; policy-as-code CI gate (OPA/Rego) — block deploy if eval score < threshold, emergency-stop test fails, or risk-tier field unset | 🚀 **Ship P1 + P0 README**, LinkedIn post #1 |

## Phase 2 — Multi-agent + cloud + high-risk (W6–W10) → ships P2
| Week | Learn (A/B) | Govern (C/D) | Build | Artefact |
|---|---|---|---|---|
| W6 (11 Jan) | Multi-agent patterns: orchestrator-worker, handoff, evaluator-optimizer | Art. 6 + Annex III 5(c); Art. 6(3) derogation; health-insurance value chain (underwriting vs claims; claims management generally outside 5(c) per the Commission — verify with /fetch-reference) | P2 design doc + diagram; translate Art. 9–15 duties into ADRs + user stories + acceptance criteria | Classification memo: why P2 is high-risk (5(c)) and P1 is not, + ADR/user-story backlog for Art. 9–15 |
| W7 (18 Jan) | Agent SDK orchestration / subagents | Art. 9 risk management, Art. 10 data governance; GDPR↔AI Act interplay: lawful basis, DPIA (GDPR Art. 35) vs FRIA, automated individual decision-making (GDPR Art. 22) | Orchestrator + extractor + risk-scorer (synthetic health-insurance applicants); rebuild the P1 intake flow in **LangGraph** for 2nd-framework literacy (postings expect ≥2 agent frameworks) — primary build stays Claude Agent SDK | Risk register v1 |
| W8 (25 Jan) | Human-in-the-loop: gates, escalation, overrides (guardrail tool vocab: NeMo Guardrails, Lakera Guard — you build your own; just speak to these) | Art. 14 human oversight, Art. 12 logging | Reviewer gate + structured decision logs | Oversight design note |
| W9 (1 Feb) | Azure: Container Apps, Managed Identity, Key Vault, App Insights; Claude via API or Microsoft Foundry | Art. 15 accuracy, robustness, cybersecurity | Deploy P2; prompt-injection tests | Live demo URL (synthetic) |
| W10 (8 Feb) | Fairness metrics, proxy discrimination | Art. 13 instructions for use; Art. 26 deployer duties; Art. 27 FRIA | Fairness test suite | 🚀 **Ship P2**, post #2 |

## Phase 3 — Governance engineering (W11–W15) → ships P3
| Week | Learn (A) | Govern (C) | Build | Artefact |
|---|---|---|---|---|
| W11 (15 Feb) | RAG with citations over legal text | ISO/IEC 42001 clauses 4–10, PDCA, AIMS scope; recognise-level: AIMS integrates with an existing ISO/IEC 27001 ISMS (Annex A overlap) | Ingest AI Act + NIST texts + medical-device regulation text (ISO: own paraphrased notes only; confirm the exact device regulation via /fetch-reference) | P3 skeleton: tool description in → AI Act + medical-device classification out |
| W12 (22 Feb) | MCP server design for knowledge tools | ISO 42001 Annex A + Statement of Applicability; crosswalk NIST ↔ ISO ↔ EU | MCP server `frameworks` (lookup + crosswalk tools) | Crosswalk table; start STAR story bank |
| W13 (1 Mar) | Evals for governance outputs | ISO/IEC 42005 impact assessment; ISO/IEC 23894 risk | 25 golden cases incl. traps (health underwriting 5(c) vs health claims; intake admin vs symptom triage; medical-device boundary) | Accuracy report |
| W14 (8 Mar) | Agent security: prompt injection, tool least privilege; map to OWASP Top 10 for LLM Applications (prompt injection, excessive agency categories); guardrail tool vocab: NeMo Guardrails, Lakera Guard | NIST Manage + incident response | Threat model + hardening | Threat model doc |
| W15 (15 Mar) | — | — | Polish | 🚀 **Ship P3**, post #3, mock interview #1 |

## Phase 4 — Capstone + job sprint (W16–W20)
| Week | Focus | Artefact |
|---|---|---|
| W16 (22 Mar) | Capstone design: P3 audits P1 (clinic intake) + P2 (health underwriting); AI policy, roles/RACI, risk register, SoA; third-party/vendor AI risk assessment — model/provider due diligence (Art. 25 responsibilities along the AI value chain; ISO/IEC 42001 Annex A supplier controls) | AIMS-lite pack v1 + vendor risk assessment template |
| W17 (29 Mar) | Monitoring dashboard (eval trend, override rate, incidents, model/eval drift over time); post-market monitoring (Art. 72), serious incidents (Art. 73). **Start applying (5/week).** CV + LinkedIn rewrite | Dashboard + drift report + incident runbook |
| W18 (5 Apr) | Capstone polish; 5-min demo video; blog | 🚀 **Ship P4** |
| W19 (12 Apr) | Interview sprint: agent system design + governance case + behavioural, 2 mocks/week (`/examine interview`) | Mock scores ≥ 80% |
| W20 (19 Apr) | Applications, follow-ups. Optional cert decision (e.g. IAPP AIGP, ISO/IEC 42001 Lead Implementer, or Claude certifications: CCAR-P, CCAR-F, CCDV-F — cheap edge, the portfolio is Claude-built) — after the portfolio, not before | Pipeline tracker |

## Backlog (pull in only if ahead)
- Claude Code redesigned Projects (coordinator + parallel threads) — watch usage limits.
- Agent memory patterns in depth.
- US state AI laws and UK approach (for global roles).
- OpenTelemetry tracing for agents.
- Bonus project: clinical note drafter (transcript → draft note, clinician approves). Only if P3 ships on time.

## Change log
<!-- roadmap-architect: one line per change -->
- 2026-11-28 — v1 created.
- 2026-11-28 — v2: market-aligned patch (job-posting research) — added LangGraph 2nd-framework, GDPR, ISO 27001 context, policy-as-code (OPA/Rego), third-party assessment, drift detection, OWASP LLM Top 10, eval/guardrail tooling vocabulary, regulation→ADRs framing, Claude certs.
- 2026-11-28 — W1 plan (`roadmap/weekly/2026-W50.md`): swapped W1 Learn topic to multi-agent patterns (agent loop already L2 from pre-week baseline + socratic exams); W1 Build now explicitly targets agent-loop L3 via code-enforced termination + JSONL audit log. No ship dates moved.
- 2026-12-02 — v3: domain switch from automotive/motor insurance to healthcare. P1 ClaimPilot → ClinicIntake (admin-only voice intake, emergency stop). P2 re-scoped to health-insurance underwriting (5(c)). P3 → healthcare AI compliance copilot (adds medical-device classification). P4 audits new P1 + P2. Bonus: clinical note drafter. In-car voice kept as a story strength. W1–W5, W6, W11, W13, W16 examples updated. No ship dates moved (W5 / W10 / W15 / W18). W1 topics unchanged.
