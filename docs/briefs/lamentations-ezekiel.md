# Lamentations and Ezekiel addendum to the batch brief

Read `docs/BATCH_BRIEF.md` and `docs/WRITING_RULES.md` first and follow them, with these substitutions and additions. Where they differ, this file wins. House rule (WRITING_RULES): **Latter-day Saint readings are one tradition among others.** Never write "the Church teaches/reads"; write "Latter-day Saints read…", "In Latter-day Saint teaching…", "the Latter-day Saint edition's footnote".

## Substitutions

- **Books:** Lamentations (5 chapters) and Ezekiel (48). Output: `content/old-testament/lamentations/lamentations-NNN.json` (`"book": "Lamentations"`) and `content/old-testament/ezekiel/ezekiel-NNN.json` (`"book": "Ezekiel"`), `"status": "draft"`.
- **Outlines:** `_book-outline.json` in each folder; `unit.current` is one subsection id. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `jeremiah-031.json`, `jeremiah-039.json`, `isaiah-053.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Lam show 1:1` / `--book Ezek show 37:16` (also `words`, `count`). **Do not run fetch_sources.sh.** KJV and Restoration scripture: `python3 scripts/tools/showv.py "Ezekiel 37:16"` (also "2 Nephi 3:12", "Doctrine and Covenants 27:5").
- **Helpers:** `/tmp/claude-0/s/941062253094/scratchpad/<book>-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator commits your files as WIP. Don't commit yourself.
- **All Bible references and verse numbers follow the KJV.** Ezekiel's Hebrew differs: KJV 20:45–49 = Hebrew 21:1–5; KJV 21:1–32 = Hebrew 21:6–37. Note offsets in `review.checks`.
- **Validator:** chapters of 10+ verses need at least 5 Breakdown rows; Historical Context labels in fixed order; Traditions groups in order restoration, jewish, early-christian, other-ancient; Traditions 700–1100 words; Traditions entries 2–4 sentences; Historical Context bullets ≤45 words; quotations ≤12 words; never "in this chapter". Run `python3 scripts/build.py --check` until your files have no errors or warnings.

## Historical Context: standard lines (adapt only with chapter evidence; keep any quotation ≤12 words)

**Lamentations**
- **Author:** "The poems are anonymous. Jewish and Christian tradition credits Jeremiah (compare 2 Chronicles 35:25); most scholars assign them to one or more poets in Judah soon after 586 BC."
- **Date written:** "Soon after Jerusalem fell to Babylon in 586 BC (2 Kings 25:8–10); chapter 5 may be somewhat later."
- **Parallel accounts:** 2 Kings 25; Jeremiah 39 and 52; Psalms 74, 79, 137. Read `jeremiah-009.json` (it already uses Bava Batra 15a and the Septuagint's opening line for authorship) and `jeremiah-052.json`.

**Ezekiel**
- **Author:** "Ezekiel son of Buzi, a priest among the exiles “by the river of Chebar” (1:1–3). The book speaks in his own first-person voice; scholars debate how much was arranged by later editors."
- **Date written:** "Ezekiel's ministry, 593–571 BC (1:2; 29:17), dated by the years of King Jehoiachin's exile," plus the chapter's own date where it gives one (1:1–2; 8:1; 20:1; 24:1; 26:1; 29:1; 29:17; 30:20; 31:1; 32:1; 32:17; 33:21; 40:1). If undated, say so briefly.
- **Parallel accounts:** Jeremiah (contemporary; chs. 21–24, 37–44 for Jerusalem; 46–51 for the nations); 2 Kings 24–25; Isaiah 23 (Tyre), 19 (Egypt); Revelation 4, 18, 20–22.

## Restoration material (verify every lead; present as Latter-day Saint readings)

- **Ezek 37:15–28, the two sticks:** Latter-day Saint edition heading and footnotes link the "stick of Judah" and "stick of Joseph" to the Bible and the Book of Mormon (2 Nephi 3:12; 1 Nephi 13:39–41; D&C 27:5). Main treatment in ch. 37. Give the reading plainly and, beside it as an equal, the plain-sense reading (writing tablets for the two kingdoms rejoined under one king, vv. 19–22). No apologetics.
- **37:1–14, dry bones:** resurrection reading (D&C 138:43; check footnotes). ch. 37.
- **Watchman (3:17–21; 33:1–9):** check footnotes (e.g. D&C 88:81; Jacob 1:19; D&C 101:45). Main treatment ch. 3; ch. 33 refers back.
- **18 (each soul answers for its own sin):** the second Article of Faith; ch. 18 main.
- **34 (shepherds):** check footnotes (e.g. D&C, Alma 5:38–39; 1 Nephi 22:25).
- **36:24–28 (gathering; new heart):** check footnotes; ch. 36.
- **38–39 (Gog):** Latter-day Saint readings of the last days (check D&C 29 and footnotes); label thematic links as thematic.
- **47:1–12 (river from the temple; Dead Sea healed):** Joseph Smith's published teaching on Judah's return, the temple and the Dead Sea's waters healed (verify in a published source, e.g. *Joseph Smith Papers* / History of the Church 5:337 or *Teachings*); ch. 47.
- **Lamentations:** Restoration material is thin. Use only Latter-day Saint edition footnotes or Restoration scripture that actually speak to the passage (e.g. 3:22–26). If nothing fits a chapter, leave the group out.
- **JST changes:** check the Latter-day Saint edition footnotes per chapter.

## New Testament

Ezek 1 and 10 (Revelation 4:6–8); 9:4 (Revelation 7:3; 9:4); 34 (John 10:11–16; Luke 15:4–7); 36:25–27 (John 3:5); 37:27 (2 Corinthians 6:16; Revelation 21:3); 38–39 (Revelation 20:8; 19:17–18); 40–48 (Revelation 21–22; 47 with Revelation 22:1–2 and John 7:38); 26–28 (Revelation 18). Lam 3:30 (Matthew 5:39); 4:20 (the LORD's anointed).

## Good sources for Traditions (verify each)

- **Jewish:**
  - *Lamentations:* Tisha b'Av reading (Megillah; Tractate Soferim 18); Lamentations Rabbah (proems and its many "Ekhah" midrashim); Targum Lamentations; the acrostics and the pe–ayin order in chs. 2–4 (Lamentations Rabbah 2:20 / Sanhedrin 104b explains it); Rashi, Ibn Ezra; Qumran 4QLam and 4Q179/4Q501 laments; Kinot of the Ninth of Av.
  - *Ezekiel:* Mishnah Hagigah 2:1 and Megillah 4:10 (restrictions on reading the chariot, ch. 1, as haftarah); b. Hagigah 13a–b (the child who understood *hashmal*); b. Shabbat 13b (Hananiah ben Hezekiah reconciling Ezekiel with the Torah — ch. 45 or 44); b. Sanhedrin 92b (who the dry bones were); b. Bava Batra 15a (the men of the Great Assembly "wrote" Ezekiel); haftarot (1 Shavuot; 36:16–38 Parah; 37:1–14 Passover Sabbath; 37:15–28 Vayigash; 38:18–39:16 Sukkot Sabbath; 43:10–27 Tetzaveh; 44:15–31 Emor; 45:16–46:18 HaChodesh; 22 Kedoshim/Acharei; 28:25–29:21 Va'era); Targum Ezekiel; Rashi, Radak, Malbim; Qumran Pseudo-Ezekiel (4Q385–391, dry bones), the Temple Scroll and New Jerusalem texts (chs. 40–48); merkavah and Hekhalot mysticism.
- **Early Christian:** Origen's fourteen Homilies on Ezekiel (Jerome's Latin); Jerome's Commentary on Ezekiel; Gregory the Great's Homilies on Ezekiel (chs. 1–4 and 40); Theodoret; Irenaeus AH 3.11.8 (four living creatures = four Gospels) — ch. 1 only; Tertullian, On the Resurrection 30 and Irenaeus AH 5.15.1 (dry bones) — ch. 37; Origen First Principles 1.5.4 and Tertullian Against Marcion 2.10 (king of Tyre as the fallen cherub) — ch. 28; the shut east gate as Mary (Ambrose; Jerome) — ch. 44; the tav mark (Origen, Jerome) — ch. 9. For Lamentations: Origen's fragments, Ambrose, Jerome's letters, Gregory, Rabanus Maurus (later, give date), Paschasius Radbertus.
- **Background (Hermeneutics):**
  - *Lamentations:* Mesopotamian city laments — `psalms-102` already uses the *Lament for Sumer and Urim*; use the *Lament over the Destruction of Ur*, or the Nippur/Uruk/Eridu laments, for different points. The burn layers of 586 BC (City of David, Area G; "House of Ahiel"; "Burnt Room"); famine in sieges (Assyrian treaty curses on eating children — check Deuteronomy 28 and 2-kings-006 first); the Edomite role (4:21–22; Obadiah; Arad ostraca); the 4:20 "anointed" as Zedekiah.
  - *Ezekiel:* the Chebar canal (*nār kabari*, Murashu archive at Nippur — check ezra and jeremiah-029 first); Tel-abib (*til abūbi*, "mound of the flood"); Jehoiachin ration tablets (dating by his exile — check 2-kings-025 and jeremiah-052); throne bearers and lamassu (ch. 1); brick siege drawings (ch. 4); Tammuz mourning (ch. 8); Pelatiah; Danel in the Ugaritic Aqhat (14:14; 28:3 — jeremiah-009 uses Aqhat's mourners, a different point); Tyre's trade (ch. 27, a ship list); Nebuchadnezzar's 13-year siege of Tyre (Josephus Against Apion 1.21, Antiquities 10.11.1) and Alexander's causeway (332 BC; Arrian) — ch. 26 main; Hophra and Egypt (chs. 29–32; jeremiah-043 already uses the year-37 tablet BM 33041 for 29:17–20 — do not repeat); Gog, Gyges of Lydia (Gugu), Meshech and Tubal (Mushki, Tabal); the Jerusalem temple plan and gate types (Megiddo, Gezer, Hazor six-chambered gates, ch. 40); Ezekiel at the Dura-Europos synagogue (dry bones, ch. 37; art goes in Traditions as reception). **Check `content/old-testament/` first** — Jeremiah, 2 Kings and Isaiah already use some of these.

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole content tree:

```
grep -ril "aqhat" content/old-testament/
```

If a finished chapter already makes **the same point** with it, pick something else. Using the same source for a **different, chapter-specific fact** is fine; say what is new. Check again just before you finish, because other writers work at the same time. List clashes in `review.checks` and your report.

## House decisions

- **Archaeology and ancient Near Eastern background** go in Hermeneutics, not Traditions. Traditions is for how ancient and Restoration readers interpreted the chapter.
- **Sources:** no Qur'an or Islamic sources. Every Traditions entry must actually discuss this chapter's material. If you can't verify something, drop it.
- **Restoration positions:** follow docs/WRITING_RULES.md. Report them accurately and plainly as Latter-day Saint readings; never "the Church teaches." If no Restoration scripture or Latter-day Saint edition footnote speaks to a chapter, leave the group out rather than stretch.
- **Quoting:** quote only pre-1929 public-domain translations; paraphrase modern ones.
- **Citations in this brief are leads, not facts.** Check each before using it.
- **Violence, sexual imagery (chs. 16, 23) and hard passages** are stated plainly and briefly, without softening or sensationalizing.
- **Later commentators** (medieval and later Jewish commentators, later Church Fathers, Calvin) are allowed where earlier sources are thin; give each its date.

## Assignments of shared material (to avoid repeats)

- **Lamentations authorship:** lamentations-001 (main). jeremiah-009 already has Bava Batra 15a and the Septuagint opening line — point to it and add only what is new (2 Chr 35:25, Targum, modern view). Other Lamentations chapters: one clause at most.
- **Acrostic form:** lamentations-001 explains the alphabet acrostic; ch. 2 or 4 the pe–ayin order (one of them, the ch. 2 writer takes it); ch. 3 the triple acrostic; ch. 5 the 22-line non-acrostic.
- **Tisha b'Av reading:** lamentations-001 (main); others refer back.
- **Ezekiel's call and the chariot (merkavah):** ch. 1 (Hagigah 2:1, 13a–b; Irenaeus's four Gospels). Ch. 10 refers back and covers only what is new (cherubim named, the glory's departure).
- **Chebar, Tel-abib, the exile's dating:** ch. 1 (Chebar), ch. 3 (Tel-abib).
- **Watchman:** ch. 3 (main), ch. 33 refers back.
- **Glory leaving the temple:** chs. 10–11; its return: ch. 43.
- **Tammuz:** ch. 8. **Tav mark:** ch. 9. **Noah, Daniel, Job / Danel:** ch. 14 (ch. 28:3 refers back).
- **Individual responsibility:** ch. 18 (main); ch. 33:10–20 refers back.
- **Tyre's siege and Alexander:** ch. 26 (main); ch. 29:17–20 one clause.
- **King of Tyre as fallen cherub / Eden:** ch. 28.
- **Two sticks and dry bones:** ch. 37.
- **Gog's identity:** ch. 38 (main), ch. 39 refers back.
- **Temple measurements and Qumran Temple Scroll / New Jerusalem:** ch. 40 (main); chs. 41–42 add only what is new.
- **Ezekiel vs. Torah (Shabbat 13b):** ch. 45. **Shut east gate:** ch. 44.
- **River from the temple:** ch. 47. **City named "The LORD is there":** ch. 48.
