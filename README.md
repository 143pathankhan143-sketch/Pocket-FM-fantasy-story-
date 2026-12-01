# Pocket FM Ultimate Fantasy — Hindi Audio Story Agent

Yeh repo ek AI agent ka poora setup hai jo Pocket FM ke **Ultimate Fantasy (Soul Creature)** contest ke liye Hindi (Devanagari) audio stories likhta hai. Agent aapse Hinglish mein baat karega aur story Hindi mein likhega.

---

## Files ka map

```
agent.md                              Agent ka main brain: saare rules + kaunsi file kab padhni hai
README.md                             Yeh file (aapke liye guide)

references/                           Teenon PDFs ka saaf text (agent yahi padhega)
  01-creative-choices.md              1.pdf: world, creatures, growth, secret power, cost, villain, emotional track
  02-beat-sheet-100-episodes.md       2.pdf: 100 episodes / 7 acts beat sheet, world bible, portal rules
  03-story-writing-guide.md           3.pdf: story guide, power levels, hooks, submission checklist, script format

workflow/                             Agent kaam kaise karega, step by step
  01-series-design.md                 Nayi series design karna (aapse milkar)
  02-episode-writing.md               Har episode likhna, check karna, save karna
  03-review-and-edit.md               Aapka draft check ya rewrite karna

templates/                            Nayi series ke liye khaali formats
  series-bible-template.md            Hero, creature, world, villain, magic rules, glossary
  outline-template.md                 7-act plan + episode-by-episode plan
  continuity-log-template.md          Har episode ke baad ki yaaddasht (names, powers, mysteries)

examples/
  style-guide-examples.md             Galat vs sahi Hindi formatting
  sample-episode-opening.txt          Sahi format ka chhota sample

tools/
  check_episode.py                    Episode ka word count aur formatting check
  make_voice_version.py               Clean episode se emotion tags wala voice version banata hai

stories/                              Aapki series yahan save hongi
source-pdfs/                          Original teen PDFs (sirf record ke liye)
```

### PDFs agent ko seedha kyun nahi padhwaate?
`1.pdf` aur `3.pdf` se text nikalne par Hindi ki "ि" maatra gayab ho jaati hai ("दिए" ki jagah "दए", "किसी" ki jagah "कसी"). Isliye teenon PDFs ka saaf, theek kiya hua text `references/` mein rakha gaya hai. Content wahi hai; sirf spelling theek ki gayi hai, aur jahan editor ne kuch joda hai wahan "Editor note" likha hai.

---

## Agent ko kaise use karein

### Option 1: Coding agent (Claude Code, Cursor, Codex, Arena Agent jaise tools)
Yeh tools poora repo padh sakte hain, files bana sakte hain aur checker chala sakte hain. Sabse achha tareeka yahi hai.

1. Repo ko agent mein kholo.
2. Agent ko bolo: **"agent.md padho aur uske rules follow karo."**
   - Kuch tools file ka khaas naam dhoondhte hain. Agar aapka tool `AGENTS.md`, `CLAUDE.md` ya `SKILL.md` maangta hai, toh `agent.md` ki copy us naam se bana lo.
3. Phir neeche diye prompts mein se koi ek do.

### Option 2: Chat AI (ChatGPT, Claude, Gemini jaise chat apps)
1. Yeh files upload karo: `agent.md`, teenon `references/` files, `workflow/` ki teenon files, `templates/` ki teenon files, aur `examples/style-guide-examples.md`.
2. Pehla message: **"agent.md tumhara system instruction hai. Iske saare rules follow karo."**
3. Chat app files save nahi kar sakta. Isliye jab agent bible, outline ya episode de, toh use khud `stories/<series-name>/` mein save kar lo, aur agli chat mein bible + continuity log wapas upload kar do.

---

## Shuru karne ke prompts

**Nayi series:**
> Ultimate Fantasy ke liye ek nayi original series shuru karte hain. Mujhe 3 concepts do.

**Agar aap khud kuch decide nahi karna chahte:**
> Tum hi decide karo. 3 original concepts do, main ek chunta hoon, phir bible aur outline banao.

**Episode likhwana:**
> Episode 1 likho.
> Agla episode likho.
> Episode 7 likho, isme hero aur uske creature ke beech pehli ladai dikhao.

**Draft check karwana:**
> Yeh mera draft hai, Pocket FM rules ke hisaab se check karo aur galtiyan batao.
> Is episode ko rules ke hisaab se rewrite karo.

---

## Episode checker

Agar aapke computer par Python hai:

```bash
python3 tools/check_episode.py stories/<series-name>/episodes/ep-001.txt
```

Yeh check karta hai:
- Word count (2200–2800)
- Punctuation se pehle space, double space
- Emoji aur symbols
- `...` aur `!!`
- `डॉ.` jaise short forms
- Script-style dialogue (`रोहन - "..."`)
- Brackets
- Nukta
- Repeated words
- Hindi mein `.` ki jagah `।`

Result **PASS** ya **FAIL** aata hai.

### Har episode ke do version
| File | Kis kaam ki | Emotion kaise |
|---|---|---|
| `ep-001.txt` | **Contest submission** | Sirf shabdon mein (`काँपती आवाज में कहा`). Brackets ya labels nahi. |
| `ep-001-voice.txt` | AI voice / recording | Upar wala text + `TENSE/SUSPENSEFUL` jaise mood labels aur `[say with gentle warmth]` jaise tags |

Voice version banane ke liye:

```bash
python3 tools/make_voice_version.py stories/<series-name>/episodes/ep-001.txt stories/<series-name>/voice/ep-001.json
python3 tools/check_episode.py stories/<series-name>/episodes/ep-001-voice.txt
```

Checker voice file ke tags hata kar baaki saare rules check karta hai, aur yeh bhi dekhta hai ki dono files ka story text bilkul same ho. **Contest mein sirf clean `ep-001.txt` bhejna.**

---

## Project ke fixed decisions
- **Word count:** 2200–2800 words per episode. Reference 03 mein 2200–2500 likha hai, lekin is project mein 2200–2800 final hai.
- **Language:** Agent aapse Hinglish mein baat karega; story sirf Hindi (Devanagari) mein hogi.
- **Nukta:** Story mein nukta nahi hoga (`आवाज`, `जरूर`, `फिर`).
- **Beat sheet:** Reference 02 ki 100-episode kahani sirf structure ka example hai. Agent us plot ko copy nahi karega.
- **Contest rules:** Official contest rules aur deadline hamesha final hain. Submit karne se pehle unhe ek baar confirm kar lena.
