---
topic: EU AI Act Annex III scope (high-risk insurance)
track: C-governance
level: L1 (solid; L2 pending exam)
updated: 2026-12-02
source: Reg. (EU) 2024/1689 Art. 6(2), Art. 6(3), Annex III point 5(c); https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6 ; https://ai-act-service-desk.ec.europa.eu/en/essential-services ; https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02024R1689-20260727 (consolidated 27.07.2026). Checked 2026-12-02. Omnibus date (2 Dec 2027): TODO: clarify source.
---

# EU AI Act: Annex III scope (high-risk insurance)

## One line
An AI system is high-risk under Annex III if it falls in a listed area. For insurance, the listed area is risk assessment and pricing for natural persons in life and health insurance (point 5(c)).

## Parts (3–5)
- Trigger: Art. 6(2). Systems listed in Annex III are high-risk.
- Insurance entry: Annex III point 5(c). Risk assessment and pricing of natural persons, life and health insurance only.
- Outside 5(c): motor, liability, home, disability. Health claims management in general. Life product design, unless used for individual risk assessment and pricing. The Commission says it will monitor whether to add more lines.
- Escape: Art. 6(3). Not high-risk if there is no significant risk of harm and no material influence on the decision. The provider documents this first. Authorities can challenge it.
- No escape for profiling: Art. 6(3) last subparagraph. Profiling of natural persons (GDPR Art. 4(4)) is always high-risk.
- Timing is a separate question: Annex III high-risk duties apply from 2 Dec 2027 (Digital Omnibus).

## Workflow
1. Is the system in a listed Annex III area? If not, Art. 6(2) does not apply.
2. Insurance: is it risk assessment or pricing, for natural persons, in life or health insurance? If no, it is not 5(c). Check other duties (e.g. Art. 50).
3. If yes, does it profile natural persons? If yes, it is high-risk with no escape.
4. If not profiling, can the provider document no significant risk and no material influence (Art. 6(3))?
5. State the timing separately: duties apply from 2 Dec 2027.

## Example (insurance / in-car voice)
- Medical-cost model for a risk group, used to set health premiums: in scope (Commission example). A group model still counts if the premiums affect individuals.
- Reviewing life-insurance applications: in scope (Commission example).
- AI that routes health claims to a claims adjuster (the person who reviews a claim and decides approval and payout): generally outside 5(c). Re-check if it also scores claimant risk or influences the payout.
- Motor pricing AI: not in 5(c).

## How it links to other notes
- references/eu-ai-act/annex-iii-scope.md (source card; has an Unsure list: the other Annex III areas are not verified)
- Flashcards 0001, 0002, 0010–0015 (overlapping; drill in Anki)
- P1 ClaimPilot (claims triage): document the Art. 6(3) reasoning.

## Traps I fell into
- Mixed up WHAT is in scope (life/health pricing) with WHEN duties apply (2 Dec 2027). See card 0010.
- Needed "claims adjuster" explained.

## 60-second interview answer
Give the verdict first: high-risk or not, under Annex III. Cite Art. 6(2) and point 5(c). Match the facts to the rule: is it risk assessment or pricing, for natural persons, in life or health insurance? Then close the escape routes. Art. 6(3) needs no significant risk and no material influence, documented first. Profiling is always high-risk. Finish with timing: Annex III duties apply from 2 Dec 2027.
