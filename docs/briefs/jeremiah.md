# Jeremiah addendum to the batch brief

Read `docs/BATCH_BRIEF.md` and `docs/WRITING_RULES.md` first and follow them, with these substitutions and additions. Where they differ, this file wins. Note the house rule (WRITING_RULES): **Latter-day Saint readings are one tradition among others.** Never write "the Church teaches/reads"; write "Latter-day Saints read…", "In Latter-day Saint teaching…", "the Latter-day Saint edition's footnote".

## Substitutions

- **Book:** Jeremiah. Output: `content/old-testament/jeremiah/jeremiah-NNN.json`, with `"book": "Jeremiah"`, `"status": "draft"`.
- **Outline:** `content/old-testament/jeremiah/_book-outline.json`; `unit.current` is one subsection id. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `isaiah-040.json`, `isaiah-053.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Jer show 1:5` (also `words`, `count`). **Do not run fetch_sources.sh.** KJV and Restoration scripture: `python3 scripts/tools/showv.py "Jeremiah 1:5"` (also "1 Nephi 5:13", "Doctrine and Covenants 1:1", "Abraham 3:23").
- **Helpers:** `/tmp/claude-0/s/941062253094/scratchpad/jeremiah-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **All Bible references and verse numbers follow the KJV.** Hebrew differs at 8:23 (= KJV 9:1) and 9:1–25 (= KJV 9:2–26). Note offsets in `review.checks`.
- **Validator:** chapters of 10+ verses need at least 5 Breakdown rows; Historical Context labels in fixed order; Traditions groups in order restoration, jewish, early-christian, other-ancient; Traditions 700–1100 words; `parallel-panels` rows need left/right cells; Historical Context bullets ≤45 words; Traditions entries 2–4 sentences. Run `python3 scripts/build.py --check` until your files have no errors or warnings.

## Historical Context: standard lines (adapt only with chapter evidence)

- **Author:** "The book is headed “the words of Jeremiah the son of Hilkiah, of the priests that were in Anathoth” (1:1). Many chapters were dictated to his scribe Baruch (36:4, 32)." Adapt: prose narratives about Jeremiah in the third person (e.g. chs. 26–29, 32–45) — "Most scholars credit these third-person accounts to Baruch or to editors close to Jeremiah." Ch. 52: "An appendix nearly identical to 2 Kings 24:18–25:30; 51:64 marks the end of Jeremiah's own words."
- **Date written:** "Jeremiah's ministry, about 627–585 BC (1:2–3)" plus the chapter's own date where it gives one (e.g. 25:1, 26:1, 27:1, 28:1, 32:1, 36:1, 39:1). Use the chapter's dated king; if undated, say so briefly.
- **Parallel accounts:** 2 Kings 22–25 and 2 Chronicles 34–36 (read the matching files first); Jer 52 = 2 Kgs 24:18–25:30; 39:1–10 ≈ 52:4–16; 10:12–16 = 51:15–19; 49:7–22 ≈ Obadiah; 48 ≈ Isaiah 15–16 (read isaiah-015/016).

## Restoration material (verify every lead)

- **Lehi's contemporary:** Jeremiah and Lehi prophesied in Jerusalem in the same years (1 Nephi 1:4 "many prophets"; 1 Nephi 5:13 — the brass plates contain "many prophecies … by the mouth of Jeremiah"; 1 Nephi 7:14 — "they have cast him into prison"; Helaman 8:20). Use these where the chapter's setting fits (e.g. Zedekiah's reign: chs. 21, 24, 27–29, 32–34, 37–39); introduce the link once in ch. 1 and refer back.
- **Mulek:** Helaman 8:21 and Mosiah 25:2 say a son of Zedekiah, Mulek, escaped; Jer 39:6 and 52:10 say Zedekiah's sons were slain. Chapter 38:6 names "Malchiah the son of Hammelech" (KJV; "the king's son"). Present the Book of Mormon account and the scholarly discussion plainly in chs. 39 and 52 (and 38 if you use the name); don't overstate.
- **Jer 1:5 (foreordination):** Abraham 3:22–23; Alma 13:3; D&C 138:53–56; Latter-day Saint teaching on premortal life. Ch. 1.
- **Jer 3:14–18** ("one of a city, and two of a family … to Zion"): gathering; check footnotes (e.g. D&C 133 or the Articles of Faith). **Jer 16:14–21** ("fishers … hunters"; a new exodus from "the land of the north"): D&C 133:26–27? and Latter-day Saint teaching on missionary gathering — verify footnotes. **Jer 23:3–8** (the Branch; gathering) and **33:14–16**. **Jer 31:31–34** (new covenant; Hebrews 8:8–12, 10:16–17; D&C 84 if footnoted); 31:15 (Rachel weeping; Matthew 2:18). **Jer 30:3; 32:37–41; 50:4–5** ("a perpetual covenant").
- **JST changes:** check the Latter-day Saint edition's footnotes per chapter (few expected).
- **Joseph Smith/teachings:** only published sources; label thematic links as thematic.

## New Testament

Jer 7:11 ("den of robbers," Matt 21:13); 31:15 (Matt 2:18); 31:31–34 (Hebrews 8, 10; Luke 22:20; 1 Cor 11:25); 9:24 (1 Cor 1:31); 32:6–9 with Zech 11:12–13 (Matt 27:9–10 names Jeremiah); 6:16 (Matt 11:29).

## Good sources for Traditions (verify each)

- **Jewish:** the Septuagint's shorter Jeremiah (about one-seventh shorter) and its different order (the oracles to the nations follow 25:13), with the Qumran fragments 4QJer^b and 4QJer^d agreeing with it — introduce once in ch. 25 (main treatment) and refer back; Lamentations' traditional attribution to Jeremiah (Bava Batra 15a; LXX preface to Lamentations) — ch. 9 or 52; 2 Maccabees 2:1–8 (Jeremiah hides the tent, ark and altar on Mount Nebo) — ch. 3 (3:16, "ark of the covenant … shall not come to mind"); 2 Maccabees 15:12–16 (Jeremiah "who prays much for the people," giving Judas a golden sword) — ch. 15 (15:1); Epistle of Jeremiah and Baruch (apocrypha); Paraleipomena Jeremiou (4 Baruch); Lamentations Rabbah proems; Pesikta Rabbati 26 (Jeremiah's lament); Seder Olam; Josephus Antiquities 10 (Jeremiah, Zedekiah, Gedaliah, Egypt); Targum Jonathan; Rashi, Radak, Abravanel; haftarot (Jer 1–2 the first two "three of rebuke"; 31:1–19 Rosh Hashanah second day, Rachel weeping; 8:13–9:23 Tisha b'Av morning).
- **Early Christian:** Origen's Homilies on Jeremiah (the earliest surviving Christian commentary, Greek); Jerome's Commentary on Jeremiah (books on chs. 1–32); Theodoret; tradition of Jeremiah's death by stoning in Egypt (Lives of the Prophets 2; Tertullian Scorpiace 8; Hebrews 11:37 "stoned"); Lactantius; Augustine City of God 18.33 (Jeremiah and the date of Pythagoras / Josiah).
- **Background (Hermeneutics):** the Babylonian Chronicles (605 Carchemish; 597 capture of Jerusalem on 2 Adar); Lachish ostraca (esp. letters 3, 4, 6 — "watching for the signals of Lachish," cf. Jer 34:7; letter 6 "weakening the hands," cf. 38:4); Arad ostraca; bullae of Berechiah son of Neriah the scribe (provenance debated), Gemariah son of Shaphan (City of David, 36:10), Jehucal son of Shelemiah and Gedaliah son of Pashhur (City of David, 37:3; 38:1); the Jehoiachin ration tablets (52:31–34); Nebo-Sarsekim tablet (39:3); Mizpah (Tell en-Nasbeh); Tahpanhes (Tell Defenneh; 43:8–13); Carchemish (46:2); Queen of Heaven / Ishtar cakes (7:18; 44:17–19); Topheth (7:31; 19). **Check `content/old-testament/` first** — 2 Kings 22–25, 2 Chronicles 34–36 and Isaiah already use some of these.

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole content tree:

```
grep -ril "qeiyafa" content/old-testament/
```

If a finished chapter already makes **the same point** with it, pick something else. Using the same source for a **different, chapter-specific fact** is fine; say what is new. Check again just before you finish, because other writers (the other Jeremiah writers) work at the same time. List clashes in `review.checks` and your report.

## House decisions

- **Archaeology and ancient Near Eastern background** go in Hermeneutics, not Traditions. Traditions is for how ancient and Restoration readers interpreted the chapter.
- **Sources:** no Qur'an or Islamic sources. Every Traditions entry must actually discuss this chapter's material. If you can't verify something, drop it.
- **Restoration positions:** follow docs/WRITING_RULES.md (“Latter-day Saint readings are one tradition among others”). Report them accurately and plainly as Latter-day Saint readings; never “the Church teaches.” If no Restoration scripture or Latter-day Saint edition footnote speaks to a chapter, leave the group out rather than stretch.
- **Quoting:** quote only pre-1929 public-domain translations; paraphrase modern ones.
- **Citations in this brief are leads, not facts.** Check each before using it; earlier briefs had wrong leads.
- **Violence and hard passages** are stated plainly and briefly, without softening or sensationalizing.

- **Later commentators** (medieval and later Jewish commentators, later Church Fathers) are allowed where earlier sources are thin; give each its date.


## Assignments of shared material (to avoid repeats)

- Lehi as Jeremiah's contemporary and the brass plates (1 Ne 5:13): introduce in ch. 1; later chapters cite the specific verse only.
- Septuagint's shorter text and different order: ch. 25 (main); ch. 46 may note the LXX placement in one clause.
- Lamentations' attribution to Jeremiah: ch. 9.
- Lachish ostraca: ch. 34 (letter 4, 34:7) and ch. 38 (letter 6, "weaken the hands") only; check 2-kings-025 and others first.
- City of David bullae: Gemariah in ch. 36; Jehucal and Gedaliah son of Pashhur in ch. 38 (37:3 may point to ch. 38).
- Jehoiachin ration tablets: check 2-kings-025 first; ch. 52 covers only what's new.
- Nebo-Sarsekim tablet: ch. 39.
- Mulek: ch. 39 (main) and ch. 52 (one clause).
- Queen of Heaven: ch. 7 (main), ch. 44 refers back.
- Jeremiah's death tradition (stoned in Egypt): ch. 43 or 44 — the ch. 43–44 writer takes it.
- 2 Maccabees 2:1–8 (hidden ark): ch. 3. 2 Maccabees 15:12–16: ch. 15.
- Jer 10:12–16 and 51:15–19 are the same text: the ch. 10 writer covers it; ch. 51 refers back.
