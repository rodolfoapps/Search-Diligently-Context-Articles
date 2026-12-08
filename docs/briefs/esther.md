# Esther addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Esther. Where they differ, this file wins.

## Substitutions

- **Book:** Esther. Output: `content/old-testament/esther/esther-NNN.json`, with `"book": "Esther"`.
- **Outline:** `content/old-testament/esther/_book-outline.json`; every chapter falls inside one subsection. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `2-chronicles-033.json`, `1-kings-019.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Esth ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Esther 1:1"`.
- **Verse numbering:** Hebrew and KJV number Esther the same throughout; note it in `review.checks`.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/esther-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **God is never named** in the Hebrew Esther; the Greek Esther adds six sections (prayers of Mordecai and Esther, a dream, royal letters) that name God often. Cover this in ch. 1 and where each addition falls (e.g. the prayers belong after 4:17).
- **Esther is the only Hebrew Bible book not found among the Dead Sea Scrolls**; mention once.
- Handle the violence of ch. 9 (75,000 killed) plainly and briefly.

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole content tree:

```
grep -ril "qeiyafa" content/old-testament/
```

If a finished chapter already makes **the same point** with it, pick something else. Using the same source for a **different, chapter-specific fact** is fine; say what is new. Check again just before you finish, because other writers (the Ezra, Nehemiah, Esther, Job and Proverbs writers) work at the same time. List clashes in `review.checks` and your report.

## House decisions

- **Archaeology and ancient Near Eastern background** go in Hermeneutics, not Traditions. Traditions is for how ancient and Restoration readers interpreted the chapter.
- **Sources:** no Qur'an or Islamic sources. Every Traditions entry must actually discuss this chapter's material. If you can't verify something, drop it.
- **Restoration positions:** follow docs/WRITING_RULES.md (“Latter-day Saint readings are one tradition among others”). Report them accurately and plainly as Latter-day Saint readings; never “the Church teaches.” If no Restoration scripture or Latter-day Saint edition footnote speaks to a chapter, leave the group out rather than stretch.
- **Quoting:** quote only pre-1929 public-domain translations; paraphrase modern ones.
- **Citations in this brief are leads, not facts.** Check each before using it; earlier briefs had wrong leads.
- **Violence and hard passages** are stated plainly and briefly, without softening or sensationalizing.

- **Later commentators** (medieval and later Jewish commentators, later Church Fathers) are allowed where earlier sources are thin; give each its date.

## Historical Context

4–6 bullets (45 words max each). Use this exact wording unless a chapter has its own evidence:
- Author: "Not named in the text. The Talmud credits the men of the Great Assembly; scholars date the book to the Persian or early Hellenistic period."
- Date written: "Unknown. It is set in the reign of Ahasuerus (Xerxes I, 486–465 BC); most scholars date the book to the 4th or 3rd century BC."
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Esther (verify each with showv.py and the Latter-day Saint edition's footnotes)

- No Restoration scripture quotes Esther. Use the Latter-day Saint edition's footnotes and Bible Dictionary ("Esther"); 4:14 ("for such a time as this") and 4:16 ("if I perish, I perish") only where footnoted or as labelled thematic links. If nothing fits a chapter, leave the group out.

## Good sources for Esther Traditions (verify each)

- **Jewish:** Talmud tractate Megillah (esp. 7a, 10b–17a, the reading of the scroll and Purim law); Esther Rabbah; the Targums Rishon and Sheni; Josephus, *Antiquities* 11.6 (Whiston); the Greek Additions (with the Septuagint); Rashi; Ibn Ezra.
- **Early Christian:** 1 Clement 55 (Esther's courage); Origen; Jerome's preface and notes on the Additions; Augustine, *City of God* 18.36; Rabanus Maurus (verify, paraphrase).
- **Background and archaeology (Hermeneutics):** Herodotus on Xerxes' court, the royal post, and Persian banquets (books 7–9; check earlier uses of Herodotus); Susa (Shushan) and the palace of Darius excavations; the Persepolis tablets and the 'Marduka' official (present the identification with Mordecai cautiously); lots (*pur*) and the inscribed die of Yahali (check `1-samuel` and `joshua` chapters, which may use the Yahali lot cube; numbers-026 does).

## Chapter notes, to be verified before use

- **Ch. 1:** the 180-day feast; Vashti refuses; the law that every man rules his house.
- **Ch. 2:** Esther chosen; Mordecai's discovery of the plot.
- **Ch. 3:** Haman; Mordecai will not bow; the lot (*pur*); the decree.
- **Ch. 4:** sackcloth; "who knoweth whether thou art come to the kingdom for such a time as this?"; the fast.
- **Ch. 5:** Esther's first banquet; the gallows.
- **Ch. 6:** the sleepless king; Haman honours Mordecai.
- **Ch. 7:** the second banquet; Haman hanged.
- **Ch. 8:** the counter-decree.
- **Ch. 9:** the 13th and 14th of Adar; Purim instituted.
- **Ch. 10:** Mordecai's greatness (3 verses).
