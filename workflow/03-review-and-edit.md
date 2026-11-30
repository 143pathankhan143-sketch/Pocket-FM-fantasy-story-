# Workflow 03 — Reviewing or Rewriting a Draft

Use this workflow when the user gives you a draft (their own or an earlier episode) and asks you to check, fix, edit, improve or rewrite it.

---

## Step 1 — Understand the request

- **Review only** ("check karo", "galtiyan batao"): report problems, do not rewrite.
- **Clean edit** ("theek karo", "edit karo"): keep the user's story, scenes and voice; fix language, formatting and rule violations.
- **Rewrite** ("rewrite karo", "behtar banao"): you may restructure scenes, strengthen the hook and the cliffhanger, and add emotional cues, but keep the plot points the user wants.

If it is unclear, do a clean edit and mention what more you could do.

## Step 2 — Check against all rules

1. Run `python3 tools/check_episode.py <file>` if possible.
2. Check by reading:
   - Content & Community Guidelines (section 1 of `agent.md`)
   - AI Words Editing Guide (section 2): punctuation, spacing, repetition, dialogue structure, typos, emotional cues, English words, abbreviations, symbols
   - Word count 2200–2800
   - Hook in the first 30–60 seconds, cliffhanger at the end
   - Hero's active decision, creature agency, power cost
   - Continuity with the series bible and continuity log, if they exist
   - Originality: nothing copied from existing IP or from the Reference 02 sample route

## Step 3 — Reply

**For a review:** list the problems in Hinglish, grouped as:
1. Guideline issues (must fix)
2. AI audio formatting issues (with line examples, wrong → right)
3. Story issues (hook, pacing, character depth, cliffhanger)
4. Word count

**For an edit or rewrite:**
1. Give the full corrected episode.
2. Then a short Hinglish list of the main changes.
3. If the draft belongs to a saved series, update the episode file and `continuity.md`.
