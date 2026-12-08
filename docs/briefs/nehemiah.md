# Nehemiah addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Nehemiah. Where they differ, this file wins.

## Substitutions

- **Book:** Nehemiah. Output: `content/old-testament/nehemiah/nehemiah-NNN.json`, with `"book": "Nehemiah"`.
- **Outline:** `content/old-testament/nehemiah/_book-outline.json`; every chapter falls inside one subsection. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `2-chronicles-033.json`, `1-kings-019.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Neh ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Nehemiah 1:1"`.
- **Verse numbering:** Verified offsets (use KJV numbering; note them in `review.checks`):
  - KJV 4:1–6 = Hebrew 3:33–38; KJV 4:7–23 = Hebrew 4:1–17
  - KJV 7:68 ("Their horses... their mules") is not in the Leningrad Codex (most Hebrew manuscripts lack it; the KJV took it from Ezra 2:66); KJV 7:69–73 = Hebrew 7:68–72
  - KJV 9:38 = Hebrew 10:1; KJV 10:1–39 = Hebrew 10:2–40
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/nehemiah-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- `ezra-001.json` explains that Ezra–Nehemiah is one book in Hebrew Bibles; don't repeat it.
- **Nehemiah 7 = Ezra 2** (the list of returnees). The Ezra 2 writer works in parallel and owns the list itself; Nehemiah 7 owns the differences between the two lists.
- **Nehemiah 8:8** ("gave the sense") is the classic proof text for the Targum/interpretation (Megillah 3a); this is its home.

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
- Author: "Much of it is Nehemiah’s own first-person memoir (1:1–7:5; 12:31–13:31). The Talmud credits Ezra with the combined book (Bava Batra 15a) but says Nehemiah wrote most of it (Sanhedrin 93b); many scholars see Ezra–Nehemiah compiled in the 4th century BC."
- Date written: "Unknown. Nehemiah came to Jerusalem in 445 BC and returned about 432 BC (13:6); most scholars date the finished book to the late 5th or 4th century BC."
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Nehemiah (verify each with showv.py and the Latter-day Saint edition's footnotes)

- **"I am doing a great work, so that I cannot come down" (6:3):** check footnotes; widely quoted by Church leaders, but cite scripture or official Church publications only.
- **The law read publicly (8):** Mosiah 2–6 (King Benjamin's assembly) as a labelled thematic link; check footnotes.
- **Covenant renewal (9–10):** check footnotes; earlier chapters (Exodus 24, Joshua 24) already used Mosiah 5–6 and 18, so use a new angle.
- **Sabbath (13:15–22):** D&C 59:9–13 as a labelled link only if footnoted or clearly apt.

## Good sources for Nehemiah Traditions (verify each)

- **Jewish:** Talmud Megillah 3a (Nehemiah 8:8 and the Targum), Sanhedrin 93b (why the book isn't called by Nehemiah's name), Bava Batra 15a; Josephus, *Antiquities* 11.5.6–8 (Whiston); 2 Maccabees 1:18–36 and 2:13 (Nehemiah's fire and library); Sirach 49:13; Rashi; Ibn Ezra.
- **Early Christian:** Bede, *On Ezra and Nehemiah* (paraphrase); Augustine; Jerome; Chrysostom on 'the joy of the LORD is your strength' (verify).
- **Background and archaeology (Hermeneutics):** the Elephantine papyri (Sanballat governor of Samaria; Johanan the high priest); Geshem the Arab (Tell el-Maskhuta silver bowl, 'Qaynu son of Geshem'; check `2-chronicles-021`, which uses the Qedar bowl); the Persian-period wall in the City of David (Eilat Mazar's claim and critics); Wadi Daliyeh papyri (later Sanballats); Persian cupbearers.

## Chapter notes, to be verified before use

- **Ch. 1:** news from Jerusalem; Nehemiah's prayer; cupbearer.
- **Ch. 2:** Artaxerxes' permission; the night inspection; Sanballat, Tobiah, Geshem.
- **Ch. 3:** the builders, gate by gate.
- **Ch. 4:** mockery; sword and trowel.
- **Ch. 5:** debt slavery; Nehemiah forgoes the governor's allowance.
- **Ch. 6:** plots; "I am doing a great work"; the wall finished in 52 days.
- **Ch. 7:** guards; the register (differences from Ezra 2).
- **Ch. 8:** Ezra reads the law; "gave the sense"; Booths.
- **Ch. 9:** the great confession, a retelling of Israel's history.
- **Ch. 10:** the sealed covenant and its terms.
- **Ch. 11:** resettling Jerusalem by lot.
- **Ch. 12:** priests and Levites; the dedication of the wall with two choirs.
- **Ch. 13:** Tobiah evicted from the temple; tithes; Sabbath; mixed marriages ('remember me, O my God').
