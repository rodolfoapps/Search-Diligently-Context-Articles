#!/usr/bin/env python3
"""Greek lookup in the SBL Greek New Testament (MorphGNT SBLGNT, lemmatized).

Run scripts/tools/fetch_sources.sh first. Lemmas are Greek dictionary forms (e.g. βασιλεία).

  python3 -I scripts/tools/grk.py --book Matt show 5:3            # words of a verse with lemma and parse
  python3 -I scripts/tools/grk.py --book Matt count 5:1-7:29 μακάριος   # occurrences of a lemma in a range
  python3 -I scripts/tools/grk.py --book Matt words 1:1-2         # word count per verse
  python3 -I scripts/tools/grk.py --book Matt find 1:1-28:20 δικαιοσύνη  # same as count, all verses listed

Ranges: C:V, C:V-V, or C:V-C:V. Book codes: Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil
Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev.
The SBLGNT is a critical text: it lacks some verses and phrases found in the KJV's Textus Receptus
(e.g. Matt 17:21, 18:11, 23:14). Say so when a KJV verse is missing here.
"""
import argparse
import pathlib
import unicodedata

CACHE = pathlib.Path(__file__).resolve().parents[2] / ".cache" / "grk"


def parse_range(r):
    a, _, b = r.partition("-")
    c1, v1 = map(int, a.split(":"))
    if not b:
        return (c1, v1), (c1, v1)
    if ":" in b:
        c2, v2 = map(int, b.split(":"))
    else:
        c2, v2 = c1, int(b)
    return (c1, v1), (c2, v2)


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if not unicodedata.combining(ch))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book", default="Matt")
    ap.add_argument("cmd", choices=["show", "words", "count", "find"])
    ap.add_argument("range")
    ap.add_argument("lemma", nargs="?")
    args = ap.parse_args()
    path = CACHE / f"{args.book}.txt"
    if not path.exists():
        raise SystemExit(f"{path} not found: run scripts/tools/fetch_sources.sh")
    verses = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        bcv, pos, parse, text, word, normed, lemma = line.split(" ")
        key = (int(bcv[2:4]), int(bcv[4:6]))
        verses.setdefault(key, []).append((text, lemma, pos, parse))
    a, b = parse_range(args.range)
    keys = sorted(k for k in verses if a <= k <= b)
    if args.cmd == "show":
        for k in keys:
            print(f"{k[0]}:{k[1]}")
            for text, lemma, pos, parse in verses[k]:
                print(f"  {text}\t{lemma}\t{pos} {parse}")
    elif args.cmd == "words":
        for k in keys:
            print(f"{k[0]}:{k[1]}\t{len(verses[k])}")
        print("total", sum(len(verses[k]) for k in keys))
    else:
        if not args.lemma:
            raise SystemExit("count/find needs a lemma")
        # Exact lemma match first (keeps breathings and accents, so εἷς "one" is not
        # confused with εἰς "into"); fall back to an accent-blind match only if none.
        exact = unicodedata.normalize("NFC", args.lemma)
        hits = [(k, t) for k in keys for t, lem, _, _ in verses[k] if unicodedata.normalize("NFC", lem) == exact]
        if not any(unicodedata.normalize("NFC", lem) == exact for v in verses.values() for _, lem, _, _ in v):
            target = norm(args.lemma)
            hits = [(k, t) for k in keys for t, lem, _, _ in verses[k] if norm(lem) == target]
        for k, t in hits:
            print(f"{k[0]}:{k[1]}\t{t}")
        print(f"{len(hits)} occurrence(s) of {args.lemma} in {len(set(k for k, _ in hits))} verse(s)")


if __name__ == "__main__":
    main()
