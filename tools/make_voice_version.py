#!/usr/bin/env python3
"""
Build the voice-tagged version of an episode from its clean version.

The clean file (ep-NNN.txt) stays the contest submission. The voice file
(ep-NNN-voice.txt) contains the exact same story text plus:
  - section mood labels on their own line, e.g. WARM/INTIMATE
  - inline English delivery tags in square brackets, e.g. [say with gentle warmth]

The tags live in a small JSON plan so the story text is never retyped.

Plan format (stories/<slug>/voice/ep-NNN.json):
{
  "labels": {"2": "TENSE/SUSPENSEFUL", "8": "WARM/INTIMATE"},
  "tags":   {"2": "narrate slowly with a dark tone", "11": "say with surprise"}
}
Keys are paragraph numbers counted over non-empty lines (title line = 1).
A tag is placed before the first double quote of the paragraph if the tag
starts with a speaking verb (say, whisper, shout, ...); otherwise at the
start of the paragraph.

Usage:
    python3 tools/make_voice_version.py stories/<slug>/episodes/ep-001.txt stories/<slug>/voice/ep-001.json
Writes stories/<slug>/episodes/ep-001-voice.txt next to the clean file.
"""

import json
import os
import sys

SPEAK_VERBS = ("say", "whisper", "shout", "scream", "call", "order", "cry", "plead", "mutter", "laugh")


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    clean_path, plan_path = sys.argv[1], sys.argv[2]
    with open(clean_path, encoding="utf-8") as fh:
        lines = fh.read().replace("\r\n", "\n").split("\n")
    with open(plan_path, encoding="utf-8") as fh:
        plan = json.load(fh)
    labels = {int(k): v for k, v in plan.get("labels", {}).items()}
    tags = {int(k): v for k, v in plan.get("tags", {}).items()}

    out, n = [], 0
    for line in lines:
        if not line.strip():
            out.append(line)
            continue
        n += 1
        if n in labels:
            out.append(labels[n].upper())
            out.append("")
        if n in tags:
            tag = f"[{tags[n]}]"
            if tags[n].lower().startswith(SPEAK_VERBS) and '"' in line:
                i = line.index('"')
                line = f"{line[:i]}{tag} {line[i:]}"
            else:
                line = f"{tag} {line}"
        out.append(line)

    unused = [k for k in list(labels) + list(tags) if k > n]
    if unused:
        print(f"WARNING: plan mein paragraph numbers {sorted(set(unused))} file mein nahi hain (total {n}).")

    root, ext = os.path.splitext(clean_path)
    voice_path = f"{root}-voice{ext}"
    with open(voice_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"Likha: {voice_path} ({len(labels)} labels, {len(tags)} tags, {n} paragraphs)")


if __name__ == "__main__":
    main()
