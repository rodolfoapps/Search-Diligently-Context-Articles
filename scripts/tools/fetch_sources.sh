#!/usr/bin/env bash
# Download the reference texts the research tools need into .cache/ (not committed).
#   KJV + LDS scriptures: github.com/bcbooks/scriptures-json (public domain text)
#   Hebrew Bible: Westminster Leningrad Codex, github.com/openscriptures/morphhb
#   Greek NT: SBL Greek New Testament, MorphGNT edition, github.com/morphgnt/sblgnt
# Usage: scripts/tools/fetch_sources.sh [OSIS book codes for Hebrew, default: all]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p "$ROOT/.cache/src" "$ROOT/.cache/heb" "$ROOT/.cache/grk"
for f in old-testament new-testament book-of-mormon doctrine-and-covenants pearl-of-great-price; do
  curl -sSfL -o "$ROOT/.cache/src/$f.json" "https://raw.githubusercontent.com/bcbooks/scriptures-json/master/$f.json"
done
BOOKS="${*:-Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal}"
for b in $BOOKS; do
  curl -sSfL -o "$ROOT/.cache/heb/$b.xml" "https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/$b.xml"
done
GRK="61-Mt:Matt 62-Mk:Mark 63-Lk:Luke 64-Jn:John 65-Ac:Acts 66-Ro:Rom 67-1Co:1Cor 68-2Co:2Cor 69-Ga:Gal 70-Eph:Eph 71-Php:Phil 72-Col:Col 73-1Th:1Thess 74-2Th:2Thess 75-1Ti:1Tim 76-2Ti:2Tim 77-Tit:Titus 78-Phm:Phlm 79-Heb:Heb 80-Jas:Jas 81-1Pe:1Pet 82-2Pe:2Pet 83-1Jn:1John 84-2Jn:2John 85-3Jn:3John 86-Jud:Jude 87-Re:Rev"
for pair in $GRK; do
  curl -sSfL -o "$ROOT/.cache/grk/${pair#*:}.txt" "https://raw.githubusercontent.com/morphgnt/sblgnt/master/${pair%%:*}-morphgnt.txt"
done
echo "Sources saved in $ROOT/.cache"
