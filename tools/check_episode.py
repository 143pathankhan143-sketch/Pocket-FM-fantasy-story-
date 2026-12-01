#!/usr/bin/env python3
"""
Pocket FM episode checker.

Checks one or more episode files (.txt) against the rules in agent.md:
  - word count (default 2200-2800, title line excluded)
  - spaces before punctuation, double spaces, trailing spaces
  - emojis and special symbols (# @ = * _ ~ ^ | < > [ ] { } etc.)
  - "..." / ".." / ",," and repeated punctuation like "!!" or "??"
  - abbreviations (डॉ. मि. Dr. Mr. etc.)
  - Latin full stop "." used after Devanagari text (use "।")
  - nukta letters (ज़ फ़ क़ ख़ ग़) -- Pocket FM style writes them without nukta
  - script-style dialogue ("रोहन - ..." or "रोहन: ...")
  - unbalanced double quotes in a paragraph
  - immediately repeated words ("हाँ, हाँ")
  - markdown leftovers (#, **, bullet lines)
  - brackets / parentheses (stage directions are not allowed)

Voice mode (--voice, or automatic for files ending in -voice.txt):
  The voice version (ep-NNN-voice.txt) may contain mood label lines such as
  WARM/INTIMATE and inline English tags such as [say with gentle warmth].
  These are stripped first, then every normal rule is checked on the story
  text. The stripped text is also compared with the clean ep-NNN.txt, so the
  two versions never drift apart.

Usage:
    python3 tools/check_episode.py stories/my-series/episodes/ep-001.txt
    python3 tools/check_episode.py stories/my-series/episodes/*.txt
    python3 tools/check_episode.py ep.txt --min 2200 --max 2800
    python3 tools/check_episode.py stories/my-series/episodes/ep-001-voice.txt

Exit code is 0 when there are no ERRORs (warnings are allowed), 1 otherwise.
Only the Python standard library is used.
"""

import argparse
import os
import re
import sys
import unicodedata

MIN_WORDS = 2200
MAX_WORDS = 2800

DEVANAGARI = "\u0900-\u097F"
TITLE_RE = re.compile(r"^\s*(एपिसोड|Episode|EPISODE)\b")

ABBREVIATIONS = [
    "डॉ.", "मि.", "मिसेज.", "श्री.", "श्रीमती.", "कु.", "प्रो.", "सं.",
    "Dr.", "Mr.", "Mrs.", "Ms.", "Prof.", "Sr.", "Jr.", "St.", "etc.",
]

NUKTA_LETTERS = {
    "ज़": "ज", "फ़": "फ", "क़": "क", "ख़": "ख", "ग़": "ग",
}

SPECIAL_SYMBOLS_RE = re.compile(r"[#@=*_~^|<>\[\]{}\\/+%&$]")
BRACKETS_RE = re.compile(r"[()]")
SPACE_BEFORE_PUNCT_RE = re.compile(r"[ \t]+[।?!,;:.](?=\s|$|[\"”])")
REPEATED_PUNCT_RE = re.compile(r"(\.\.+|,,+|!!+|\?\?+|।।+|\?!|!\?)")
LATIN_STOP_AFTER_HINDI_RE = re.compile(rf"[{DEVANAGARI}]\.(?!\.)")
SCRIPT_DIALOGUE_RE = re.compile(rf"^\s*[{DEVANAGARI}A-Za-z]+(\s[{DEVANAGARI}A-Za-z]+)?\s*[-–—]\s*[\"“]")
COLON_DIALOGUE_RE = re.compile(r":\s*[\"“]")
MARKDOWN_RE = re.compile(r"^\s*(#{1,6}\s|[-*•]\s|\d+\.\s)|\*\*")
VOICE_LABEL_RE = re.compile(r"^[A-Z][A-Z ]*(/[A-Z][A-Z ]*)*$")
VOICE_TAG_RE = re.compile(r"\[[^\[\]\n]+\] ?")
WORD_RE = re.compile(rf"[{DEVANAGARI}A-Za-z0-9]")
REPEATED_WORD_RE = re.compile(rf"(?<![{DEVANAGARI}\w])([{DEVANAGARI}\w]+)[,\s]+\1(?![{DEVANAGARI}\w])")


def is_emoji(ch: str) -> bool:
    cp = ord(ch)
    if 0x1F000 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF or 0x1F900 <= cp <= 0x1F9FF:
        return True
    if cp in (0xFE0F, 0x200D):
        return True
    return unicodedata.category(ch) == "So"


def count_words(lines):
    total = 0
    for line in lines:
        for token in line.split():
            if WORD_RE.search(token):
                total += 1
    return total


def strip_voice(lines):
    """Remove mood label lines and [tags]; keep line numbers stable."""
    out, n_labels, n_tags, problems = [], 0, 0, []
    for i, line in enumerate(lines, start=1):
        if VOICE_LABEL_RE.match(line.strip()) and line.strip():
            out.append("")
            n_labels += 1
            continue
        n_tags += len(VOICE_TAG_RE.findall(line))
        line = VOICE_TAG_RE.sub("", line)
        if "[" in line or "]" in line:
            problems.append(f"Line {i}: tag ka bracket adhoora hai.")
        out.append(line)
    return out, n_labels, n_tags, problems


def normalized_body(lines):
    paras = [l.strip() for l in lines if l.strip()]
    return paras


def check_file(path, min_words, max_words, voice=False):
    errors, warnings, info = [], [], []

    with open(path, encoding="utf-8") as fh:
        raw = fh.read()

    raw = raw.replace("\r\n", "\n")
    raw_lines = raw.split("\n")
    lines = raw_lines
    if voice:
        lines, n_labels, n_tags, problems = strip_voice(raw_lines)
        errors.extend(problems)
        info.append(f"Voice mode: {n_labels} mood labels, {n_tags} tags hata kar check kiya.")
        if n_tags == 0:
            warnings.append("Voice file mein ek bhi [tag] nahi mila.")
        clean_path = re.sub(r"-voice(\.txt)$", r"\1", path)
        if clean_path != path and os.path.exists(clean_path):
            with open(clean_path, encoding="utf-8") as fh:
                clean_lines = fh.read().replace("\r\n", "\n").split("\n")
            a, b = normalized_body(lines), normalized_body(clean_lines)
            if a == b:
                info.append(f"Story text {os.path.basename(clean_path)} se bilkul match karta hai.")
            else:
                diff_at = next((k for k, (x, y) in enumerate(zip(a, b), 1) if x != y), min(len(a), len(b)) + 1)
                errors.append(
                    f"Tags hatane ke baad text {os.path.basename(clean_path)} se match nahi karta "
                    f"(paragraph {diff_at} par farq). Dono versions ka story text same hona chahiye."
                )

    # Title handling
    first_content_idx = next((i for i, l in enumerate(lines) if l.strip()), None)
    body_lines = lines
    if first_content_idx is None:
        errors.append("File khaali hai.")
        return errors, warnings, info, 0
    title = lines[first_content_idx].strip()
    if TITLE_RE.match(title):
        body_lines = lines[first_content_idx + 1:]
        info.append(f"Title: {title}")
    else:
        warnings.append(
            "Pehli line episode title nahi lagti. Format: 'एपिसोड 1: शीर्षक' aur uske baad seedha script."
        )

    words = count_words(body_lines)
    if words < min_words:
        errors.append(f"Word count {words} hai, kam se kam {min_words} chahiye ({min_words - words} words kam).")
    elif words > max_words:
        errors.append(f"Word count {words} hai, zyada se zyada {max_words} allowed ({words - max_words} words zyada).")
    else:
        info.append(f"Word count {words} (range {min_words}-{max_words}) theek hai.")

    # Blank line rules
    blank_run = 0
    for i, line in enumerate(raw_lines, start=1):
        if line.strip() == "":
            blank_run += 1
            if blank_run == 2:
                warnings.append(f"Line {i}: ek se zyada blank lines. Paragraphs ke beech sirf ek blank line rakho.")
        else:
            blank_run = 0

    nukta_hits = {}
    for i, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        ln = f"Line {i}"

        if line != line.rstrip():
            warnings.append(f"{ln}: line ke end mein extra space hai.")
        if "  " in line.strip():
            errors.append(f"{ln}: do ya zyada spaces ek saath hain.")
        if SPACE_BEFORE_PUNCT_RE.search(line):
            errors.append(f"{ln}: punctuation se pehle space hai (jaise 'है ।'). Sahi: 'है।'")
        m = REPEATED_PUNCT_RE.search(line)
        if m:
            errors.append(f"{ln}: '{m.group(0)}' jaise repeated dots/punctuation allowed nahi.")
        if any(is_emoji(ch) for ch in line):
            errors.append(f"{ln}: emoji ya symbol character mila.")
        m = SPECIAL_SYMBOLS_RE.search(line)
        if m:
            errors.append(f"{ln}: special symbol '{m.group(0)}' mila.")
        if BRACKETS_RE.search(line):
            errors.append(f"{ln}: brackets () mile. Stage directions ki jagah narration mein emotion likho.")
        if MARKDOWN_RE.search(line):
            errors.append(f"{ln}: markdown heading/bullet/bold mila. Episode plain text hona chahiye.")
        for abbr in ABBREVIATIONS:
            if re.search(rf"(?<![{DEVANAGARI}\w]){re.escape(abbr)}", line):
                errors.append(f"{ln}: short form '{abbr}' mila. Full form likho (jaise डॉक्टर, मिस्टर).")
        if LATIN_STOP_AFTER_HINDI_RE.search(line):
            warnings.append(f"{ln}: Hindi sentence ke end mein '.' hai. Hindi mein '।' use karo.")
        if SCRIPT_DIALOGUE_RE.search(line):
            errors.append(f"{ln}: script-style dialogue ('नाम - \"...\"'). Sahi: 'रोहन ने कहा, \"...\"'")
        elif COLON_DIALOGUE_RE.search(line) and not TITLE_RE.match(line):
            warnings.append(f"{ln}: dialogue se pehle ':' hai. Behtar: 'उसने कहा, \"...\"' (comma ke saath).")
        if line.count('"') % 2 != 0:
            warnings.append(f"{ln}: double quotes balanced nahi hain.")
        if "“" in line or "”" in line:
            warnings.append(f"{ln}: curly quotes “ ” mile. Simple double quotes \" \" use karo.")
        m = REPEATED_WORD_RE.search(line)
        if m:
            warnings.append(f"{ln}: word repeat hua: '{m.group(0)}'. Zaroori na ho toh hatao.")
        for letter in NUKTA_LETTERS:
            if letter in line:
                nukta_hits.setdefault(letter, []).append(i)

    for letter, line_nos in nukta_hits.items():
        sample = ", ".join(str(n) for n in line_nos[:8])
        more = "" if len(line_nos) <= 8 else f" (+{len(line_nos) - 8} aur)"
        warnings.append(
            f"Nukta wala '{letter}' {len(line_nos)} jagah mila (lines {sample}{more}). "
            f"Pocket FM style mein '{NUKTA_LETTERS[letter]}' likho."
        )

    # English word ratio (info only)
    body_text = "\n".join(body_lines)
    latin_words = re.findall(r"\b[A-Za-z]{2,}\b", body_text)
    if words:
        ratio = len(latin_words) / words * 100
        info.append(f"English words: {len(latin_words)} ({ratio:.1f}%).")
        if ratio > 8:
            warnings.append("English words 8% se zyada hain. Sirf zaroori English words rakho.")

    dialogue_lines = sum(1 for l in body_lines if '"' in l)
    paras = sum(1 for l in body_lines if l.strip())
    if paras:
        info.append(f"Paragraphs: {paras}, dialogue wale paragraphs: {dialogue_lines}.")

    return errors, warnings, info, words


def main():
    parser = argparse.ArgumentParser(description="Pocket FM episode checker")
    parser.add_argument("files", nargs="+", help="Episode .txt files")
    parser.add_argument("--min", type=int, default=MIN_WORDS, help="Minimum words (default 2200)")
    parser.add_argument("--max", type=int, default=MAX_WORDS, help="Maximum words (default 2800)")
    parser.add_argument("--voice", action="store_true",
                        help="Voice version: mood labels aur [tags] allowed (files ending in -voice.txt par apne aap)")
    args = parser.parse_args()

    any_error = False
    for path in args.files:
        try:
            voice = args.voice or path.endswith("-voice.txt")
            errors, warnings, info, _ = check_file(path, args.min, args.max, voice=voice)
        except FileNotFoundError:
            print(f"\n=== {path} ===\nERROR: file nahi mili.")
            any_error = True
            continue

        print(f"\n=== {path} ===")
        for msg in info:
            print(f"INFO    {msg}")
        for msg in errors:
            print(f"ERROR   {msg}")
        for msg in warnings:
            print(f"WARNING {msg}")
        status = "PASS" if not errors else "FAIL"
        print(f"RESULT  {status} ({len(errors)} errors, {len(warnings)} warnings)")
        any_error = any_error or bool(errors)

    sys.exit(1 if any_error else 0)


if __name__ == "__main__":
    main()
