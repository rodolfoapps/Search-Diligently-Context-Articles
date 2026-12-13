# Daniel and the Minor Prophets addendum to the batch brief

Read `docs/BATCH_BRIEF.md` and `docs/WRITING_RULES.md` first and follow them, with these substitutions and additions. Where they differ, this file wins. House rule (WRITING_RULES): **Latter-day Saint readings are one tradition among others.** Never write "the Church teaches/reads"; write "Latter-day Saints read…", "In Latter-day Saint teaching…", "the Latter-day Saint edition's footnote".

## Substitutions

- **Books:** Daniel (12), Hosea (14), Joel (3), Amos (9), Obadiah (1), Jonah (4), Micah (7), Nahum (3), Habakkuk (3), Zephaniah (3), Haggai (2), Zechariah (14), Malachi (4). Output: `content/old-testament/<slug>/<slug>-NNN.json` with `"book": "<Name>"`, `"status": "draft"` (slugs: daniel, hosea, joel, amos, obadiah, jonah, micah, nahum, habakkuk, zephaniah, haggai, zechariah, malachi).
- **Outlines:** `_book-outline.json` in each folder; `unit.current` is one subsection id. Do not edit outlines; report concerns.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; for house style skim `jeremiah-031.json`, `ezekiel-037.json`, `isaiah-040.json`.
- **Hebrew/Aramaic:** `python3 -I scripts/tools/heb.py --book <Code> show 2:4` (codes: Dan, Hos, Joel, Amos, Obad, Jonah, Mic, Nah, Hab, Zeph, Hag, Zech, Mal; also `words`, `count`). **Do not run fetch_sources.sh.** KJV and Restoration scripture: `python3 scripts/tools/showv.py "Malachi 4:5"` (also "3 Nephi 24:1", "Doctrine and Covenants 116:1", "Joseph Smith—History 1:38").
- **Helpers:** `/tmp/claude-0/s/941062253094/scratchpad/<book>-<chapters>/`. Never overwrite another writer's files. **Don't commit;** the orchestrator commits your files as WIP.
- **All references follow the KJV.** Hebrew/Aramaic numbering differs — note offsets in `review.checks`:
  - Daniel: KJV 4:1–3 = Aram. 3:31–33; KJV 4:4–37 = 4:1–34; KJV 5:31 = 6:1; KJV 6:1–28 = 6:2–29. Daniel 2:4b–7:28 is Aramaic.
  - Hosea: KJV 1:10–11 = Heb. 2:1–2; 2:1–23 = 2:3–25; 11:12 = 12:1; 12:1–14 = 12:2–15; 13:16 = 14:1; 14:1–9 = 14:2–10.
  - Joel: KJV 2:28–32 = Heb. 3:1–5; KJV 3:1–21 = Heb. 4:1–21.
  - Jonah: KJV 1:17 = Heb. 2:1; 2:1–10 = 2:2–11. Micah: KJV 5:1 = Heb. 4:14; 5:2–15 = 5:1–14. Nahum: KJV 1:15 = Heb. 2:1; 2:1–13 = 2:2–14. Zechariah: KJV 1:18–21 = Heb. 2:1–4; 2:1–13 = 2:5–17. Malachi: KJV 4:1–6 = Heb. 3:19–24.
- **Validator:** 10+ verse chapters need ≥5 Breakdown rows; Historical Context labels in fixed order; Traditions groups in order restoration, jewish, early-christian, other-ancient; Traditions 700–1100 words (Obadiah, Haggai and other short chapters too); entries 2–4 sentences; Historical Context bullets ≤45 words; quotations ≤12 words; never "in this chapter". Run `python3 scripts/build.py --check` until your files have no errors or warnings.

## Historical Context: Author and Date lines (adapt only with chapter evidence; quotes ≤12 words)

- **Daniel:** Author: "Chapters 1–6 tell of Daniel in the third person; chapters 7–12 are his first-person visions. Jewish and Christian tradition, Jesus's words in Matthew 24:15 and Latter-day Saint readers take Daniel as the author; most scholars date the final book to about 167–164 BC." Date: "Set from Nebuchadnezzar's third year (1:1, about 605 BC) to Cyrus's third year (10:1, about 536 BC)," plus the chapter's own date. Present the traditional sixth-century view and the scholarly second-century view side by side, as equals, once per chapter at most.
- **The Twelve:** use the book's superscription (Hos 1:1; Joel 1:1; Amos 1:1; Obad 1; Jonah 1:1 with 2 Kings 14:25; Mic 1:1; Nah 1:1; Hab 1:1; Zeph 1:1; Hag 1:1; Zech 1:1; Mal 1:1) and the usual dates: Hosea and Amos mid-8th century BC (Amos "two years before the earthquake"); Micah late 8th; Nahum between 663 and 612 BC; Zephaniah under Josiah; Habakkuk about 605; Obadiah after 586 (debated); Joel undated (debated); Jonah set under Jeroboam II, date of writing debated; Haggai 520 BC; Zechariah 1–8 520–518 BC (chs. 9–14 often dated later); Malachi 5th century BC. Note that Jewish tradition counts the Twelve as one book (Bava Batra 14b; Sirach 49:10) — **hosea-001 only**.

## Restoration material (verify every lead; present as Latter-day Saint readings, labelled; leave the group out rather than stretch)

- **Daniel 2:** the stone "cut out without hands" filling the earth — D&C 65:2 (main, ch. 2; ch. 7 refers back).
- **Daniel 7:9–14, 22:** the Ancient of Days as Adam at Adam-ondi-Ahman — D&C 116:1; 27:11; 107:53–56; Joseph Smith's published teaching (verify, e.g. Joseph Smith Papers, "Instruction on Priesthood," 1840). ch. 7 main.
- **Daniel 1:** the diet — the Word of Wisdom (D&C 89) only as a thematic link, labelled.
- **Daniel 12:** resurrection, the book sealed (compare 2 Nephi 27; Ether 4), Michael (D&C 27:11; 107:54 — Michael as Adam). Ch. 10 introduces Michael; ch. 12 the resurrection.
- **Hosea:** few; check footnotes (e.g. 13:14 with 1 Corinthians 15:55; Mosiah 16:7–8).
- **Joel 2:28–32:** quoted by Moroni to Joseph Smith, "not yet fulfilled, but was soon to be" (Joseph Smith—History 1:41); Acts 2:16–21. joel-002 main.
- **Amos 3:7** (prophets and secrets) and **8:11–12** (famine of hearing the word): common Latter-day Saint readings (prophets; apostasy); verify footnotes.
- **Obadiah 21:** "saviours … upon mount Zion" — Joseph Smith's teaching on temple work for the dead (verify the published source).
- **Micah 4:1–3 = Isaiah 2:2–4** (read isaiah-002 first; don't repeat); **Micah 5:8** remnant of Jacob as a lion — quoted by Jesus in 3 Nephi 20:16; 21:12 (compare the texts).
- **Nahum 1:15** (feet on the mountains; Isaiah 52:7; Mosiah 15:14–18 — read isaiah-052 first).
- **Zechariah 12:10; 13:6** (wounds in his hands) — D&C 45:51–53; **14:4** (Mount of Olives cleft) — D&C 45:48; 133:20. **9:9** (king on an ass; Matthew 21:5). **11:12–13** (thirty pieces; Matthew 27:9 — jeremiah-019 and -032 already cover the Matthew attribution; one clause).
- **Malachi 3–4 is quoted by Jesus in 3 Nephi 24–25:** compare KJV with 3 Nephi verse by verse (note differences) in malachi-003 and -004. **3:1** (messenger), **3:8–12** (tithes; D&C 64:23; 119), **3:16** (book of remembrance; Moses 6:5), **4:5–6** (Elijah: D&C 2; 110:13–16; 128:17–18; Moroni's different wording in Joseph Smith—History 1:38–39; Elijah's coming to the Kirtland temple on 3 April 1836, during Passover). malachi-004 main for Elijah.
- **JST changes:** check the Latter-day Saint edition footnotes per chapter (e.g. Amos 7:3, 6; Jonah 3:10).

## Good sources for Traditions (verify each)

- **Jewish:** Talmud and Midrash (Sefaria); Targum Jonathan to the Prophets; Rashi, Ibn Ezra, Radak, Abravanel, Malbim (dates); haftarot (e.g. Jonah on Yom Kippur afternoon — jonah-001 main; Hosea 14:2–10 Shabbat Shuvah — hosea-014; Malachi 3:4–24 Shabbat HaGadol — malachi-003/004; Zechariah 2:14–4:7 Hanukkah — zechariah-004; Zechariah 14 Sukkot first day — zechariah-014; Habakkuk 2:20–3:19 Shavuot second day — habakkuk-003; Obadiah for Vayishlach; Amos 9:7–15 Acharei Mot; Hosea 2:1–22 Bamidbar; Joel 2:15–27 Shabbat Shuvah); Dead Sea Scrolls (the Habakkuk Pesher 1QpHab — habakkuk-001/002; Daniel fragments and the Prayer of Nabonidus 4Q242 — daniel-004; 4Q246 "Son of God" text — daniel-007; the Nahum Pesher 4QpNah — nahum-002; the Minor Prophets scroll from Wadi Murabba'at and the Greek Naḥal Ḥever scroll — hosea-001 one clause); Josephus Antiquities 10.10–11 (Daniel), 9.10.2 (Jonah), 11.8.5 (Alexander shown Daniel); 1 Maccabees 1–4 (Antiochus IV, the abomination — daniel-011 main); the Greek additions to Daniel (Prayer of Azariah and Song of the Three — daniel-003; Susanna, Bel and the Dragon — one clause in daniel-001 or -006; ezekiel-008 already uses Bel 36).
- **Early Christian:** Hippolytus's Commentary on Daniel (the earliest surviving Christian commentary, c. 204); Jerome's Commentary on Daniel and his dispute with Porphyry (daniel-011 or -009); Jerome and Theodore of Mopsuestia, Cyril of Alexandria and Theodoret on the Twelve; Augustine City of God 18.27–35 and 20.23 (Daniel 7); Matthew 12:39–41 (sign of Jonah — jonah-001 or -002 main); Acts 2 (Joel); Acts 15:16–17 (Amos 9:11–12 — amos-009); Romans 1:17, Galatians 3:11 and Hebrews 10:38 (Habakkuk 2:4 — habakkuk-002 main); Matthew 2:6 (Micah 5:2); Matthew 21:5 and John 12:15 (Zechariah 9:9); John 19:37 and Revelation 1:7 (Zechariah 12:10); Matthew 11:10, 17:10–13 and Luke 1:17 (Malachi 3:1; 4:5–6); Matthew 2:15 (Hosea 11:1); Romans 9:25–26 (Hosea 1:10; 2:23); Luke 23:30 and Revelation 6:16 (Hosea 10:8). Medieval hymn *Dies irae* (Zephaniah 1:15 — zephaniah-001).
- **Background (Hermeneutics):** Babylonian Chronicle and Nebuchadnezzar's building inscriptions (daniel-001, -004; check jeremiah files for what's used); Belshazzar as Nabonidus's son and co-regent (Nabonidus Chronicle; Verse Account of Nabonidus — daniel-005 main; check isaiah-045/046 and jeremiah-050/051 first); Darius the Mede debate (daniel-006); Seleucid and Ptolemaic history (daniel-011); Tiglath-pileser III and Samaria (Hosea); Uzziah's earthquake at Hazor (amos-001); Samaria ivories (amos-003 or -006) and the Samaria ostraca; Bethel; the Kuntillet Ajrud and Khirbet el-Qom inscriptions; Nineveh's size and fall in 612 (jonah-003 for size; nahum-002/003 for the fall; Babylonian Chronicle of the fall of Nineveh); Thebes (No-amon) sacked 663 BC (nahum-003); locust plagues (joel-001); Persian administration under Darius I, Behistun (haggai-001; zechariah-001); Elephantine for Malachi's era (check what's used). **Check `content/old-testament/` before using any parallel.**

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole tree (e.g. `grep -ril "behistun" content/old-testament/`). If a finished chapter already makes the same point, pick something else; the same source for a different, chapter-specific fact is fine — say what's new. Check again before you finish (other writers work at the same time). List clashes in `review.checks` and your report.

## House decisions

- Archaeology and ancient Near Eastern background go in Hermeneutics; Traditions is for how readers interpreted the chapter.
- No Qur'an or Islamic sources. Every Traditions entry must discuss this chapter's material. If you can't verify something, drop it.
- Report Latter-day Saint positions plainly as Latter-day Saint readings; never "the Church teaches." Leave the Restoration group out of a chapter rather than stretch.
- Quote only pre-1929 public-domain translations; paraphrase modern ones.
- Citations in this brief are leads, not facts. Check each.
- Hard passages (e.g. Hosea's marriage, Nahum's violence) are stated plainly and briefly.
- Later commentators (medieval Jewish commentators, later Fathers, Calvin) are allowed where earlier sources are thin; give dates.

## Assignments of shared material

- The Twelve as one book; Minor Prophets scrolls: hosea-001.
- Daniel's date (traditional vs. scholarly): daniel-001 main; others one clause at most. Four kingdoms: daniel-002 main, daniel-007 refers back. Son of man: daniel-007. Seventy weeks: daniel-009. Antiochus IV and the abomination of desolation: daniel-011 (daniel-008 and -009 one clause; daniel-012:11 refers back). Michael: daniel-010. Resurrection: daniel-012.
- Sign of Jonah: jonah-001 or -002 (the Jonah writer chooses one). Yom Kippur reading: jonah-001.
- Habakkuk 2:4 and Paul / Luther: habakkuk-002. Habakkuk Pesher: habakkuk-001 (method) and -002 (2:4, the Teacher of Righteousness).
- Elijah and Malachi 4:5–6: malachi-004. 3 Nephi comparisons: malachi-003 and -004 only.
