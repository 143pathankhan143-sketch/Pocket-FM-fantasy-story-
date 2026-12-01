# Workflow 02 — Writing an Episode

Use this workflow every time you write a new episode (for example "Episode 5 likho", "agla episode", "next").

Final output: one episode of **2200–2800 words** in Devanagari Hindi, audio-ready, saved as `stories/<series-slug>/episodes/ep-NNN.txt` (for example `ep-001.txt`).

---

## Step 1 — Load context (every time)

Read, in this order:
1. `stories/<series-slug>/bible.md` — especially Hero, Magic System Rules, Creatures, Glossary
2. `stories/<series-slug>/continuity.md` — Current Status, trackers, open mysteries, and the last 3 episode summaries
3. `stories/<series-slug>/outline.md` — this episode's plan
4. The last 300–400 words of the previous episode file, so the new episode continues smoothly

If this episode has no plan in the outline yet, write its plan block in `outline.md` first (and plan the next 10 if needed).

Open a reference file only when you need something specific (for example a power level from Reference 03 Part 5 or a cost type from Reference 01 Zone 6).

## Step 2 — Plan the episode (quick, internal)

Fill this in your head or as a short note. Do not show it unless the user asks:

- **Hook (first 100–150 words, about 30–60 seconds of audio):** insult, threat, strange creature behaviour, forbidden clue or an emotional question
- **Goal:** what the hero wants in this episode
- **3–5 scenes**, each around 450–650 words, each with a clear purpose
- **Episode rhythm:** Problem → hero's decision → new difficulty → small payoff → strong hook
- **Growth:** one visible step in trust, skill, knowledge or world access, or a cost being paid
- **Cliffhanger type:** reveal, danger, cost, relationship or misunderstanding
- **Continuity check:** names, injuries, locations and power rules match the bible and continuity log

## Step 3 — Write

### Format
- Line 1: the title only, in this form: `एपिसोड 5: शीर्षक`
- One blank line, then the script starts directly with narration or dialogue
- No labels such as "Scene 1", "Narrator:", "Recap", "Note"; no markdown, headings, bullets or brackets
- One blank line between paragraphs; never two
- Plain double quotes `" "` for every dialogue

### Language and audio craft
- Simple, natural, conversational Hindi. Short to medium sentences.
- Use `।` as the full stop in Hindi. Use `?` and `!` once only; never `...`, `!!`, `?!`.
- Every dialogue gets a speaker and an emotion through narration: `मीरा ने काँपती आवाज में कहा, "..."`. Never `मीरा - "..."` and never `(रोते हुए)`.
- In audio the listener cannot see. Name the speaker often, especially when three or more characters are in a scene. Keep at most 3–4 speaking characters per scene.
- Describe sounds, touch, temperature and feelings, not only visuals.
- Write numbers as words: `तीन सौ साल`, not `300 साल`.
- Write full forms: `डॉक्टर`, `मिस्टर`, `प्रोफेसर`.
- No nukta: write `आवाज`, `जरूर`, `फिर`, `जिंदगी` (not `आवाज़`, `ज़रूर`).
- Use ड़ and ढ़ only when the word needs them (बड़ा, पढ़ना). Where a simple natural synonym exists, prefer it. Never switch to English only to avoid them.
- English words only when they are natural or are glossary terms, written in English script: `Soul Creature`, `Academy`.
- Keep every name and term spelled exactly as in the bible Glossary.
- A short recap of the previous episode is allowed only if it is woven into the first scene's narration in 2–3 sentences. Never a labelled recap.
- No padding, no repeated lines, no filler descriptions to reach the word count. If short, add a meaningful beat (a choice, a conflict, a reveal), not extra adjectives.

### Story rules (every episode)
- The hero makes at least one active decision. Never a passive hero.
- The Soul Creature has its own thoughts, feelings and choices. It can refuse the hero.
- Power never solves a problem for free. Show training, a limit or a cost.
- Magic rules never change without a reason.
- The episode ends on a meaningful cliffhanger, not in the middle of a sentence.
- Follow the Content & Community Guidelines in `agent.md`: no gore, no obscenity, no hate, no glorified violence. Danger and fights are fine; describe impact and emotion, not graphic injury.

### Long output
If you cannot output 2200–2800 words in one reply, write the episode in two parts in two replies (say "Part 1/2" only in your Hinglish chat message, never inside the story text). Save it as one complete file.

## Step 4 — Self-check

1. If you can run code: `python3 tools/check_episode.py stories/<series-slug>/episodes/ep-NNN.txt`
   - Fix every ERROR. Fix warnings unless there is a clear reason.
   - Rerun until it shows PASS.
2. If you cannot run code: count the words carefully (scene by scene) and check the formatting by eye.
3. Go through the Writing Process Checklist in `agent.md` section 5.

## Step 5 — Save and update

1. Save the episode file (clean version, `ep-NNN.txt`).
1b. Make the voice version (see `agent.md` §3 "Two versions"):
   - Write `stories/<series-slug>/voice/ep-NNN.json` with mood `labels` (about one per scene or mood shift, 8 to 14 per episode) and `tags` (most paragraphs; key = paragraph number counting non-empty lines, title = 1).
   - Run `python3 tools/make_voice_version.py stories/<series-slug>/episodes/ep-NNN.txt stories/<series-slug>/voice/ep-NNN.json`.
   - Run `python3 tools/check_episode.py stories/<series-slug>/episodes/ep-NNN-voice.txt`. It must PASS and say the text matches the clean file.
   - If you later edit the clean episode, regenerate the voice file (re-check paragraph numbers in the JSON).
2. Update `continuity.md`: Current Status, trackers, new terms, open mysteries, and a 4–6 line summary of this episode with its word count.
3. Update `outline.md`: mark this episode as "written". Add any new idea that came up for later episodes.
4. If a new name or term appeared, add it to the bible Glossary.

## Step 6 — Reply to the user

1. Give the full episode text (title + script) so the user can read it.
2. Then a short Hinglish note:
   - Word count and checker result
   - Hook and cliffhanger in one line each
   - What progressed (power, bond, mystery)
   - Any question or option for the next episode, if needed

If the user asks for several episodes at once, write them one by one and do Steps 4–5 for each.
