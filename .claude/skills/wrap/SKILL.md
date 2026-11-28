---
name: wrap
description: End-of-session wrap-up. Summarises the session and hands it to the clerk subagent to file notes, flashcards, the log and any exam result. Use for /wrap or when the learner says they are done for today.
---

# Wrap

1. Build a short session summary from this conversation:
   - Date, rough duration
   - Topics covered (with track A–E)
   - Key points per topic (bullets, learner's level of detail)
   - Mistakes the learner made
   - Exam result block, if `/examine` ran
   - Artefacts produced (files, commits)
   - Sources used (URL + article/clause ID)
2. Delegate to the **clerk** subagent with that summary. Ask it to file everything.
3. Show the learner the clerk's file list, then one line: "Next step: …"
   (take it from the current week in `roadmap/weekly/`).
4. If it is Sunday or the week's goals are done, suggest `/plan-week`.
