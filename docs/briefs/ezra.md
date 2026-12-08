# Ezra addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Ezra. Where they differ, this file wins.

## Substitutions

- **Book:** Ezra. Output: `content/old-testament/ezra/ezra-NNN.json`, with `"book": "Ezra"`.
- **Outline:** `content/old-testament/ezra/_book-outline.json`; every chapter falls inside one subsection. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `2-chronicles-033.json`, `1-kings-019.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Ezra ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Ezra 1:1"`.
- **Verse numbering:** Hebrew and KJV number Ezra the same throughout; note it in `review.checks`.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/ezra-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- In Hebrew Bibles Ezra and Nehemiah are one book; say so once, in Ezra 1.
- **Language:** Ezra 4:8–6:18 and 7:12–26 are in Aramaic, not Hebrew. Note it in Historical Context (Language) for those chapters. `heb.py` covers the Aramaic too.
- **Parallel accounts:** 1 Esdras (Greek) retells Ezra; 2 Chronicles 36:22–23 = Ezra 1:1–3 (read `2-chronicles-036.json`; don't repeat its Cyrus Cylinder point). Ezra 2 = Nehemiah 7 (the Nehemiah 7 writer works in parallel; Ezra 2 owns the list itself, Nehemiah 7 owns the differences).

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
- Author: "Not named as a whole; Ezra speaks in the first person in 7:27–9:15. The Talmud credits Ezra; many scholars see Ezra–Nehemiah as one work compiled in the 4th century BC from memoirs and Persian documents."
- Date written: "Unknown. Its events run from 538 to about 430 BC across Ezra–Nehemiah; most scholars date the finished book to the late 5th or 4th century BC."
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Ezra (verify each with showv.py and the Latter-day Saint edition's footnotes)

- **Ezra 2:61–63** (priests whose genealogy could not be found, "put from the priesthood"): D&C 85:11–12 quotes it. This is the home chapter for that point.
- **Temple building delayed (4–6):** Haggai 1 and D&C 95:1–3 (the Saints chastened for not building the Kirtland temple) as a labelled thematic link.
- **Ezra 7:10** ("prepared his heart to seek the law of the LORD"): check footnotes; D&C 88:118 only as a labelled link.
- **Mixed marriages (9–10):** state what the text says plainly; any Restoration link only if footnoted or clearly labelled thematic.

## Good sources for Ezra Traditions (verify each)

- **Jewish:** Talmud Sanhedrin 21b–22a (Ezra and the Assyrian script), Bava Batra 15a, Megillah 3a; 1 Esdras; Josephus, *Antiquities* 11.1–5 (Whiston); Seder Olam 29–30; Rashi; Ibn Ezra.
- **Early Christian:** Bede, *On Ezra and Nehemiah* (paraphrase; modern translation); Augustine, *City of God* 18.36; Jerome's preface to Ezra; Origen.
- **Background and archaeology (Hermeneutics):** the Elephantine papyri (Bagohi, Sanballat's sons, the Passover letter); Persian administration and the Aramaic chancery style of Ezra 4–7; the Cyrus Cylinder (check earlier uses); the Behistun inscription (check `1-chronicles-029`); Persian-period Yehud seals and coins.

## Chapter notes, to be verified before use

- **Ch. 1:** Cyrus's decree; the temple vessels returned; Sheshbazzar.
- **Ch. 2:** the list of returnees; the priests without records (2:61–63; D&C 85).
- **Ch. 3:** the altar rebuilt; the foundation laid; weeping and shouting together (3:12–13; check `2-chronicles-007` and `-005`, which already use Ezra 3:11–13).
- **Ch. 4:** opposition; the Aramaic letters to Artaxerxes (chronology out of order: Darius, then Xerxes/Ahasuerus and Artaxerxes, then back to Darius).
- **Chs. 5–6:** Haggai and Zechariah; Tattenai's inquiry; Cyrus's memorandum found at Ecbatana; the temple finished (515 BC); Passover.
- **Ch. 7:** Ezra the scribe; Artaxerxes' letter (Aramaic).
- **Ch. 8:** the journey; fasting at the Ahava; refusing an escort.
- **Ch. 9:** Ezra's prayer of confession.
- **Ch. 10:** the assembly in the rain; the list of those who put away foreign wives.
