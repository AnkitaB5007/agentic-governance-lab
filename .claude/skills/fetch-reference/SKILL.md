---
name: fetch-reference
description: Finds an official source for a governance, cloud or agent topic and stores a short reference card in references/. Use for /fetch-reference, when a citation is needed, or when unsure of an article, clause or control number.
argument-hint: <topic or question>
---

# Fetch reference

1. **Look locally first.** Grep `references/` for the topic. If a card exists and
   was checked in the last 90 days, use it.
2. **Search official sources only**, in this order:
   - EU AI Act: eur-lex.europa.eu (Reg. (EU) 2024/1689 and Omnibus Reg. (EU) 2026/1744),
     digital-strategy.ec.europa.eu, ai-act-service-desk.ec.europa.eu
   - NIST: nist.gov, airc.nist.gov (AI 100-1, AI 600-1, Playbook)
   - ISO: iso.org (abstracts only; the standard text is paid)
   - Claude / agents: code.claude.com/docs, docs.claude.com
   - Azure: learn.microsoft.com
   Secondary sources (law-firm briefings, IAPP) only to explain, never as the citation.
3. **Write a card** at `references/<framework>/<slug>.md`:
   ```
   # <title>
   source: <URL>
   id: <article / clause / function ID>
   checked: <YYYY-MM-DD>
   ## Key points (paraphrased, max 6 bullets)
   ## How it links to my projects
   ```
4. Paraphrase. Quote at most one short phrase. Never paste long text.
5. Reply with the card path and a 2-line answer to the original question.
