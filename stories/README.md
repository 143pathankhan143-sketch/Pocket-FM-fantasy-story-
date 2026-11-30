# stories/

Har series ka apna folder yahan banega. Agent yahan series ki saari files save karega.

```
stories/
  <series-slug>/            jaise: roshni-ki-chabi
    bible.md                Series Bible (templates/series-bible-template.md se)
    outline.md              7-act plan + agle 10 episodes ka plan (templates/outline-template.md se)
    continuity.md           Har episode ke baad update hone wala log (templates/continuity-log-template.md se)
    episodes/
      ep-001.txt            Episode 1 (title + script, plain text)
      ep-002.txt
      ...
```

## Rules
- Folder ka naam (series slug) English lowercase mein, words ke beech hyphen: `roshni-ki-chabi`
- Episode files `.txt` hain, `.md` nahi, kyunki submission plain text hota hai (markdown symbols nahi chahiye)
- Episode file ka naam 3 digit number ke saath: `ep-001.txt`, `ep-012.txt`, `ep-100.txt`
- Episode check karne ke liye: `python3 tools/check_episode.py stories/<series-slug>/episodes/ep-001.txt`
