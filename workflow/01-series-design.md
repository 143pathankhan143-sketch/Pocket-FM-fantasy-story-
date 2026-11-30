# Workflow 01 — Designing a New Series

Use this workflow when the user wants to start a new Ultimate Fantasy story, or when no `stories/<series-slug>/bible.md` exists yet.

Goal: design an **original** series together with the user, save it as a Series Bible and an Outline, and then start Episode 1.

Talk to the user in **Hinglish** throughout. Story content (names, lines, titles) is in **Devanagari Hindi**.

---

## Step 0 — Read the references (once per series)

Read these before you suggest any idea:

1. `references/01-creative-choices.md` — full
2. `references/03-story-writing-guide.md` — full
3. `references/02-beat-sheet-100-episodes.md` — sections 1–5, 7, 8, 9 (structure, rules, payoff map, what to avoid). Read section 6 (sample beat sheet) only to learn pacing; **never copy its plot.**

## Step 1 — Find out what the user wants (short)

Ask at most 4–5 questions in one message, each with 3–4 numbered options plus "aap khud batao". Example topics:

1. Story type: Underdog / Royal Politics / Mystery and Found Family / Supernatural Romance / Adventure / Political / something new
2. Hero: student, healer, map-maker, soldier, royal heir, rebel, or a Soul Creature itself; male or female
3. Emotional anchor: creature bond, lost parent, rival-to-ally, found family, romance
4. Tone: dark and intense / emotional / adventure-fun / mystery-thriller
5. Any idea the user already has

If the user says "tum hi decide karo", skip the questions and go to Step 2.

## Step 2 — Pitch 3 original concepts

Give 3 clearly different concepts. For each, in Hinglish (names in Devanagari):

- Title (Hindi) and one-line logline
- Hero: who, wound, want vs need
- First Soul Creature: species (prefer an original species), personality, power, weakness
- World and the first forbidden territory
- Secret power + its cost
- First personal villain and the larger threat
- Episode 1 hook (first 30–60 seconds)
- "Yeh sample route se kaise alag hai": 2–3 differences

Originality rules for pitches:
- Do not reuse the sample route from Reference 02 (unbonded hero + missing soul + Soul Registrar + Soul Market + Sealed Realm) as the main spine.
- Avoid the patterns in Reference 02 "What To Avoid" unless the user asks for one, and even then give it a fresh twist.
- Do not imitate any existing film, novel, anime, game, serial or Pocket FM show.
- Prefer original creature species over plain dragon or wolf.

Ask the user to pick one, mix them, or ask for 3 new ones.

## Step 3 — Build the Series Bible

1. Copy `templates/series-bible-template.md` to `stories/<series-slug>/bible.md`.
2. Fill **every** section. Make decisions; do not leave blanks for the user to fill unless they asked for that.
3. Run the checks inside the template: World Simple Test, Originality Check, Zone 9 Self-Check.
4. Names: easy for AI voice to say, clearly different from each other (not "रिया" and "रीना"), no ड़, ढ़ or nukta in names.
5. Glossary: fix the spelling of every name and magic term now. Decide which few core terms stay in English script (for example Soul Creature, Soul Bond, Gateway) and keep everything else in Hindi.
6. Show the user a short Hinglish summary of the bible (not the whole file) and ask for approval or changes.

## Step 4 — Build the Outline

1. Copy `templates/outline-template.md` to `stories/<series-slug>/outline.md`.
2. Fill the 7-act plan for 100 episodes, built from this series' own goal, world and villain.
3. Make sure a satisfying arc lands near the contest minimum (around Episode 36–45 at 2200–2800 words each, roughly 1,00,000 words). Confirm the exact number with the user if they know the official rules.
4. Fill the Retention & Payoff Map and tick the rhythm checks.
5. Write a detailed episode-by-episode plan for **Episodes 1–10 only**.
6. Show the user the act plan and the Episode 1–10 titles with one-line summaries. Ask for approval.

## Step 5 — Create the Continuity Log

Copy `templates/continuity-log-template.md` to `stories/<series-slug>/continuity.md`. Leave the summaries empty until episodes are written.

## Step 6 — Start writing

Once the user approves (or says "shuru karo"), follow `workflow/02-episode-writing.md` for Episode 1.

---

## If you cannot create files

Some environments do not allow file writing. In that case:
- Put the bible, outline and continuity log in the chat as separate clearly titled blocks.
- Ask the user to save them with the exact file names above, and to share them again in future chats.
