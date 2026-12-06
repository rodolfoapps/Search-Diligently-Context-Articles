# Isaiah addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Isaiah. Where they differ, this file wins.

## Substitutions

- **Book:** Isaiah. Output: `content/old-testament/isaiah/isaiah-NNN.json`, with `"book": "Isaiah"`, `"status": "draft"`.
- **Outline:** `content/old-testament/isaiah/_book-outline.json`; `unit.current` is one subsection id. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim `isaiah-037.json` (already written; do not rewrite it) and two recent chapters for house style (e.g. `job-038.json`, `psalms-022.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Isa show 6:1-3` (also `words`, `count`). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Isaiah 6:1"`; Book of Mormon/D&C verses with the same tool if it has them (e.g. "2 Nephi 12:16"); otherwise verify on churchofjesuschrist.org.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/isaiah-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **All Bible references and verse numbers follow the KJV.** Hebrew and KJV verse numbers agree in Isaiah except at a few chapter seams (e.g. KJV 9:1 = Heb 8:23; KJV 9:2–21 = Heb 9:1–20; KJV 64:1 = Heb 63:19b, 64:2–12 = Heb 64:1–11). Note any offset in `review.checks`.
- **Validator:** chapters of 10+ verses need at least 5 Breakdown rows; Historical Context labels in fixed order; Traditions groups in order restoration, jewish, early-christian, other-ancient; Traditions 700–1100 words; `parallel-panels` rows need left/right cells. Run `python3 scripts/build.py --check` until your files have no errors or warnings.

## Historical Context: standard lines (adapt only with chapter evidence)

- **Author, chs. 1–39:** "The book is headed “the vision of Isaiah the son of Amoz” (1:1), a prophet in Jerusalem under Uzziah, Jotham, Ahaz and Hezekiah (about 740–700 BC)." Add a chapter-specific clause if the chapter names him (e.g. 2:1, 6:1, 7:3, 13:1, 20:2).
- **Author, chs. 40–66:** "The Church, following Jesus, the New Testament writers and the Book of Mormon, accepts Isaiah son of Amoz as author of the whole book; Nephi copied chs. 48–49 from the brass plates, taken from Jerusalem about 600 BC (1 Nephi 20–21). Most scholars assign chs. 40–55 to an unnamed prophet of the Babylonian exile and 56–66 to a later hand." Verify the 1 Nephi 20–21 references; shorten for 45 words max. State the Church's position plainly; give the scholarly view in one clause, without arguing.
- **Date written:** chs. 1–39: "Isaiah's ministry, about 740–700 BC" plus the chapter's own dating clue (e.g. 6:1 “the year that king Uzziah died”; 14:28 “the year that king Ahaz died”; 20:1 Sargon's capture of Ashdod, 711 BC). Chs. 40–66: "The Church dates it to Isaiah's lifetime, as prophecy; scholars date chs. 40–55 to about 550–539 BC and 56–66 after 538 BC."
- **Parallel accounts:** always list Book of Mormon/D&C quotations of the chapter with references (see the table below), plus Bible parallels (2:2–4 ≈ Micah 4:1–3; chs. 36–39 ≈ 2 Kings 18–20).

## Restoration material (the centre of gravity for many chapters; verify every lead)

The Book of Mormon quotes about a third of Isaiah, often with differences from the KJV. Where a chapter is quoted, the Restoration group must give: where it is quoted, by whom and why (the speaker's own framing), and the most significant textual differences (compare verse by verse; quote both readings briefly). Leads:

- **Isa 2–14 = 2 Nephi 12–24** (Nephi's record, framed by 2 Nephi 11 and 25); e.g. 2 Ne 12:16 adds a line about “the ships of the sea”; 2 Ne 12:2 “the mountain of the Lord's house”; Isa 9:1 and 2 Ne 19:1 differ (“the Red Sea”). Check each variant.
- **Isa 11:** D&C 113:1–6 (the stem of Jesse, the rod, the root); Moroni quoted Isa 11 to Joseph Smith and said it was about to be fulfilled (Joseph Smith—History 1:40). Also 2 Nephi 21 and 30:9–15.
- **Isa 29:** 2 Nephi 26–27 (Nephi's adaptation, “a book that is sealed”), Joseph Smith—History 1:63–65 (Martin Harris and Charles Anthon), and the Church's footnotes on 29:4, 11–14.
- **Isa 48–49 = 1 Nephi 20–21** (Nephi; 1 Ne 19:23 “liken all scriptures unto us”); 1 Nephi 22 interprets 49:22–23. 1 Ne 20:1 adds “or out of the waters of baptism.”
- **Isa 50–51 (and 52:1–2) = 2 Nephi 7–8** (Jacob's sermon, 2 Ne 6–10; 2 Ne 6:6–7 quotes 49:22–23).
- **Isa 52:** D&C 113:7–10 (“put on thy strength,” the loosed bands); 3 Nephi 16:18–20 and 20:32–45 (Jesus quotes 52:8–10, 1–3, 6–7, 11–15); Mosiah 12:20–24 and 15:13–18 (Abinadi on 52:7–10); 1 Ne 13:37.
- **Isa 53 = Mosiah 14** (Abinadi before Noah's priests; Mosiah 15 interprets it). Also Mosiah 15:10–13 (“he shall see his seed”).
- **Isa 54 = 3 Nephi 22** (Jesus quotes it; 3 Nephi 23:1–3: “great are the words of Isaiah”). 
- **Isa 55:** 2 Nephi 9:50–51 and 26:25 echo 55:1–2.
- **Other links:** Isa 1:18 (D&C 50:12?), 4:5–6 (D&C 45:63? check), 24:5 (D&C 1:15–16 “broken mine everlasting covenant”), 28:10, 13 (“line upon line,” 2 Nephi 28:30; D&C 98:12), 35 (D&C 133:29, check), 40:3 (D&C 33:10; 65:1?), 45:8? , 54:2 (“lengthen thy cords... strengthen thy stakes,” D&C 82:14; 101:21 — the source of “stake”), 60–62, 63:1–9 (D&C 133:46–53, the Lord in red apparel), 64:1–5 (D&C 133:40–45), 65:17–25 (D&C 101:23–31, Article of Faith 10; JST?), 66:… Verify each against the Church's footnotes before using.
- **Jesus's commandment:** 3 Nephi 23:1 (“search these things diligently; for great are the words of Isaiah”) and 20:11. Use it once (Isaiah 1) and refer back; don't repeat in every chapter.
- **JST changes** to Isaiah are few (e.g. 29, 42:19–23, others); check the Church's footnotes and appendix per chapter.

State Church interpretations plainly (e.g. the Church reads Isaiah 53 as fulfilled in Jesus Christ; 7:14 Immanuel as Christ, per Matthew 1:23 and 2 Nephi 17:14 and the Church's footnotes). Don't invent Church interpretations of a verse the Church hasn't interpreted.

## New Testament

Isaiah is among the most quoted books in the New Testament (e.g. 6:9–10; 7:14; 9:1–2; 40:3; 42:1–4; 53; 61:1–2 in Luke 4:16–21). Put New Testament use in the early-christian group or the overview as fits house style (check `psalms-022.json`).

## Good sources for Traditions (verify each)

- **Jewish:** the Great Isaiah Scroll (1QIsa^a, Qumran, ca. 125 BC — introduce it in Isaiah 1 Hermeneutics; later chapters may cite a specific variant only); Qumran pesharim on Isaiah (4Q161–165); the Targum of Jonathan on Isaiah (e.g. “the servant, the Messiah” at 52:13); Ascension of Isaiah (the sawing tradition; Talmud Yevamot 49b; Hebrews 11:37); Ben Sira 48:22–25; Josephus (Antiquities 11.1 on Cyrus reading 44:28; 13.3 on Onias and 19:19); Talmud Bava Batra 14b–15a; Rashi; Ibn Ezra (who hinted at a second author of 40–66); Radak; Abravanel; haftarah use (the seven haftarot of consolation from Isa 40–61; Isa 1 on Shabbat Hazon).
- **Early Christian:** Justin Martyr (Dialogue with Trypho on 7:14 and 53); Irenaeus; Origen; Eusebius's Commentary on Isaiah; Jerome (Commentary on Isaiah: “ignorance of Scripture is ignorance of Christ”; Jerome on 7:14 almah); Cyril of Alexandria; Theodoret; the Sanctus (6:3) in the liturgy; Handel's *Messiah* is too late — skip.
- **Background (Hermeneutics):** Assyrian annals (Tiglath-pileser III, Sargon II, Sennacherib), the Siloam inscription and Hezekiah's tunnel (22:9–11), the Lachish reliefs, Bullae of Hezekiah and possibly Isaiah (Ophel 2015/2018, with the scholarly debate), the Cyrus Cylinder (44–45), Babylonian idol processions (46:1), Moabite Stone (15–16), Egyptian 25th dynasty (18–20), Tyre (23). **Check `content/old-testament/` first** — 2 Kings 15–20 and 2 Chronicles 26–32 already use many of these.

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole content tree:

```
grep -ril "qeiyafa" content/old-testament/
```

If a finished chapter already makes **the same point** with it, pick something else. Using the same source for a **different, chapter-specific fact** is fine; say what is new. Check again just before you finish, because other writers (the other Isaiah writers) work at the same time. List clashes in `review.checks` and your report.

## House decisions

- **Archaeology and ancient Near Eastern background** go in Hermeneutics, not Traditions. Traditions is for how ancient and Restoration readers interpreted the chapter.
- **Sources:** no Qur'an or Islamic sources. Every Traditions entry must actually discuss this chapter's material. If you can't verify something, drop it.
- **Restoration positions** follow the Church's official teaching as published, stated plainly. If no Restoration scripture or Church footnote speaks to a chapter, leave the group out rather than stretch. Label thematic links as such; prefer direct quotations, allusions, JST changes and the Church's own footnote cross-references.
- **Quoting:** quote only pre-1929 public-domain translations; paraphrase modern ones.
- **Citations in this brief are leads, not facts.** Check each before using it; earlier briefs had wrong leads.
- **Violence and hard passages** are stated plainly and briefly, without softening or sensationalizing.

- **Later commentators** (medieval and later Jewish commentators, later Church Fathers) are allowed where earlier sources are thin; give each its date.


## Assignments of shared material (to avoid repeats)

- Great Isaiah Scroll introduction: ch. 1 only. 3 Nephi 23:1: ch. 1 only. 
- Cyrus Cylinder: ch. 45 (main treatment); ch. 44 may mention it in a clause.
- Isaiah's martyrdom (Ascension of Isaiah, Yevamot 49b): ch. 1 or 6 — ch. 6 writer takes it.
- Servant Songs overview (42:1–9; 49:1–13; 50:4–11; 52:13–53:12): explain the term in ch. 42 and refer back.
- Isaiah 36, 38, 39: read `2-kings-018.json`–`020.json`, `2-chronicles-032.json` and `isaiah-037.json` first; cover only what is new to Isaiah's version (e.g. Hezekiah's psalm 38:9–20, absent from Kings).
- Isaiah 2:2–4: compare `micah`? (not yet written) — treat the parallel in ch. 2.
