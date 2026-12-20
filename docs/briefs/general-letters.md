# General letters addendum to the batch brief (Hebrews–Jude)

Read `docs/BATCH_BRIEF.md`, `docs/WRITING_RULES.md`, `docs/briefs/matthew.md`, `docs/briefs/mark-luke.md`, `docs/briefs/john.md`, `docs/briefs/acts.md` and `docs/briefs/pauline-letters.md` first and follow them, with these substitutions and additions. Where they differ, this file wins.

House rule: **Latter-day Saint readings are one tradition among others.** Never write "the Church teaches/reads"; write "Latter-day Saints read…", "In Latter-day Saint teaching…", "the Latter-day Saint edition's footnote". Avoid "the Church" for the Latter-day Saint church in your own voice, even in history ("Latter-day Saints in 1836", "an 1842 revelation", "a Latter-day Saint institute manual"). An ancient writer's "church" (*ekklēsia*), quotations and titles are fine. Never state a present-day practice or a claim about what people "commonly" do without a source; leave it out instead.

## Substitutions

- **Books and outputs:** `content/new-testament/<slug>/<slug>-NNN.json` with `"book"` as in the outline: hebrews, james, 1-peter, 2-peter, 1-john, 2-john, 3-john, jude. One-chapter books are `<slug>-001.json`. `"status": "draft"`. Outlines: each book's `_book-outline.json` (do not edit; report concerns).
- **House style:** read `romans-003.json`, `1-corinthians-015.json`, `philippians-004.json` and `1-thessalonians-004.json` first.
- **Greek:** `python3 -I scripts/tools/grk.py --book Heb show 1:1` (codes: Heb Jas 1Pet 2Pet 1John 2John 3John Jude). Known differences from the KJV, verify each with grk.py and say so plainly in Language without taking sides:
  - **1 John 5:7–8:** the SBL text lacks "in heaven, the Father, the Word, and the Holy Ghost: and these three are one. And there are three that bear witness in earth" (the "Johannine Comma"). 1-john-005 is the main home for its history (absent from Greek manuscripts before the late medieval period, its Latin origin, Erasmus's third edition of 1522, its place in the KJV, the Catholic Church's 1897 and 1927 rulings, and what Latter-day Saint readers make of "these three are one" with 3 Nephi 11:27, 36 and D&C 20:28 — deuteronomy-006 uses D&C 20:28, so use a different angle or point there). Elsewhere one clause.
  - **3 John:** the SBL text has 15 verses where the KJV has 14 (KJV 14 = SBL 14–15). Say so in 3-john-001's Language.
  - Other variants that matter (e.g. Hebrews 2:7b, 1 Peter 4:14b, Jude 22–23, 1 John 4:3): verify before mentioning.
- **Helpers:** `/tmp/claude-0/s/941062253094/scratchpad/<book>-<chapters>/`. Don't commit; don't run fetch_sources.sh; never overwrite another writer's file. Run `python3 scripts/build.py --check` until your files have no errors or warnings.
- **Before writing anything, grep the whole `content/` tree** for each source you plan to use, including the drafts other writers in this batch are making as you go. If it's already used for the same point, use something else or give a clause and a cross-link.

## Authorship and setting (main homes; elsewhere one clause and a cross-link)

State the traditional and Latter-day Saint view beside the scholarly view, as equals, in a few sentences.

- **Hebrews — hebrews-001 main.** No author is named. Eastern tradition and the KJV title credit Paul; P46 places it after Romans; Clement of Alexandria (a Hebrew letter put into Greek by Luke, in Eusebius 6.14); Origen's "who wrote the epistle, in truth God knows" (Eusebius 6.25); Tertullian's Barnabas (On Modesty 20); later proposals (Luther's Apollos; Harnack's Priscilla). Joseph Smith and Latter-day Saint usage generally cite it as Paul's. Date: before or after AD 70, with the reasons.
- **James — james-001 main.** James the Lord's brother (point to acts-015 and Galatians 1–2 for him; acts-021 and others use Josephus Antiquities 20.9.1 on his death — point, don't repeat). Its slow acceptance (Eusebius 2.23.25; 3.25), and the scholarly view of a later writer.
- **1 Peter — 1-peter-001 main.** Silvanus (5:12), "Babylon" as Rome (5:13), the provinces of 1:1. Traditional view and the scholarly view of a later writer.
- **2 Peter — 2-peter-001 main.** The most disputed letter in the New Testament: Origen and Eusebius's disputed books (3.3.1; 3.25.3), Jerome's note on its different style (On Illustrious Men 1), Peter's eyewitness claim at 1:16–18. **Its relation to Jude** (2 Peter 2 reuses most of Jude 4–18) — 2-peter-002 main; jude-001 one clause.
- **1–3 John — 1-john-001 main** for authorship of all three letters and their relation to John's Gospel (point to john-001 and john-021 for the Gospel; don't retell). "The elder" of 2 John 1 and 3 John 1, and Papias's "John the elder" (Eusebius 3.39) — 2-john-001 main.
- **Jude — jude-001 main.** "The brother of James" (point to james-001), Hegesippus on Jude's grandsons (Eusebius 3.20).

## Assignments of shared material (main treatment in one chapter; others one clause and a cross-link)

### Hebrews
- **JST:** Hebrews has many changes (e.g. 1:6–7, 4:3, 6:1–3, 7:3, 7:19–21, 7:25–26, 11:1, 11:35, 11:40, 12:9?). Check each against the edition's footnotes and appendix; don't invent. psalms-110 already uses JST Hebrews 7:3 — hebrews-007 treats it as part of Hebrews' own argument and points there.
- **Melchizedek — hebrews-007 main for Hebrews' own argument** ("without father, without mother"; Levi in Abraham's loins; a change of priesthood means a change of law). genesis-014 and psalms-110 already hold JST Genesis 14, Alma 13, D&C 107:1–4, Philo, b. Nedarim 32b and 11QMelchizedek: point to them. New material: early Christian debate on who Melchizedek was (Jerome, Letter 73; Epiphanius, Panarion 55 on the Melchizedekians; Hippolytus — verify), D&C 84 and 107 only for points not yet made.
- **The high priest and Gethsemane (4:15–5:10):** hebrews-005 main for Christ as high priest; point to luke-022 for Gethsemane and Mosiah 3:7, and to John 17.
- **6:1–6 (the principles; falling away beyond renewal):** hebrews-006 main; check matthew-012 and others for D&C 76:31–35 before using it.
- **The tabernacle and the Day of Atonement (ch. 9):** leviticus-016, exodus-025 to -040 cover the ritual; hebrews-009 is about Hebrews' reading of it (the "parable" of 9:9, blood and testament in 9:15–17).
- **New covenant (Jeremiah 31 in Hebrews 8):** jeremiah-031 and 2-corinthians-003 hold it; hebrews-008 one paragraph and a pointer.
- **Faith — hebrews-011 main:** the definition of 11:1 and the JST "assurance"; Ether 12:6–22 (the Book of Mormon's own roll of faith, main here); Alma 32:21 (john-020 uses it — check); Lectures on Faith 1 (check 2-thessalonians-002). Enoch "translated" (11:5) — genesis-005 holds it; point. Jewish rolls of the faithful (Sirach 44–50; 1 Maccabees 2:51–64; 4 Maccabees 16–18).
- **12:22–24 (mount Sion, the general assembly and church of the firstborn, the spirits of just men made perfect):** hebrews-012 main; D&C 76:54, 66–69 and D&C 129:3 (check use). 12:9 "Father of spirits".
- **13:2 entertaining angels:** hebrews-013; Genesis 18 (genesis-018) holds Abraham's guests — point.

### James
- **1:5 and Joseph Smith's First Vision — james-001 main.** The 1832, 1835 and 1838 accounts (Joseph Smith Papers) on how James 1:5 moved him; Joseph Smith—History 1:11–13. 1-kings-003 uses JS—H 1:11–13 for Solomon's wisdom — this chapter is the main treatment; point back there. Don't settle questions about the accounts' differences; state them neutrally if you mention them.
- **Faith and works (2:14–26) — james-002 main for James's side.** Luther's "epistle of straw" (1522 Preface to the New Testament) and his placement of James at the end; Augustine and Calvin on reconciling James and Paul; the Council of Trent; Latter-day Saint readings (2 Nephi 25:23 is in romans-003 — use a different text or point). romans-003 holds justification: one clause and a pointer for Paul's side. Rahab (2:25) — joshua-002 holds her; point.
- **The tongue (ch. 3):** Proverbs and Sirach 28 (check proverbs files).
- **Anointing the sick (5:14–16) — james-005 main.** Catholic sacrament of anointing (Council of Trent, Session 14; earlier Innocent I's letter to Decentius, 416), Orthodox holy unction, Protestant readings, the Latter-day Saint practice of anointing and blessing by elders (D&C 42:43–44 is in john-011, luke-004, romans-014 — use a different angle, e.g. D&C 24:13–14 or 66:9 — verify). Mark 6:13 (mark-006) — point.
- **Elijah's prayer (5:17–18):** 1-kings-017 and -018 hold the drought; point.

### 1 Peter
- **Royal priesthood (2:9):** exodus-019 holds Exodus 19:6; 1-peter-002 is about Peter's use of it and the Reformation "priesthood of all believers" (Luther, 1520) beside the Latter-day Saint reading of priesthood (one clause each; point to Hebrews 7 for Melchizedek).
- **Household duties (2:18–3:7):** ephesians-005 holds the household code as a form; one clause and a pointer.
- **The spirits in prison (3:18–20) and the gospel preached to the dead (4:6) — 1-peter-003 main for 3:18–20, 1-peter-004 main for 4:6.** D&C 138 is already used in many files (luke-016, matthew-027, isaiah-061, genesis-007, job-014); in 1-peter-003 use President Joseph F. Smith's reading of 1 Peter 3–4 that opens the vision (D&C 138:6–10 — check which verses luke-016 and matthew-027 use) and point to the others. Christian readings side by side: Christ's descent to the dead (the "harrowing of hell"; the Apostles' Creed "he descended into hell" — ephesians-004 mentions it; check), Clement of Alexandria (Stromata 6.6), Augustine's Letter 164 (Christ preaching in Noah through the Spirit), and the modern reading of the "spirits" as the fallen angels of 1 Enoch (genesis-006 holds 1 Enoch's Watchers; point). Baptism "the like figure" (3:21) — point to Romans 6. Baptism for the dead (4:6) — 1-corinthians-015 holds it; one clause.
- **"Babylon" (5:13):** 1-peter-005 one clause; Revelation (not this batch) will hold it.

### 2 Peter
- **Partakers of the divine nature (1:4) — 2-peter-001 main.** Irenaeus (Against Heresies 5, preface), Athanasius (On the Incarnation 54), Orthodox theosis, the Latter-day Saint teaching of exaltation (D&C 132:20; Lorenzo Snow's couplet — verify wording and date from a primary source; Joseph Smith's King Follett discourse, 7 April 1844 — check matthew-005, john-010, psalms-082 before using). State each plainly; don't merge them.
- **Calling and election sure and the more sure word of prophecy (1:10, 19) — 2-peter-001 main.** D&C 131:5–6; Joseph Smith's 14 and 21 May 1843 discourses (Joseph Smith Papers). 1:20–21 "no prophecy… of any private interpretation" — both Catholic and Protestant uses.
- **The Transfiguration (1:16–18):** matthew-017 holds it; one clause.
- **A thousand years as one day (3:8):** psalms-090 and genesis-001 hold Psalm 90:4 and Abraham 3:4; 2-peter-003 uses other material (Barnabas 15 on the six thousand years; Irenaeus 5.28.3; Justin's Dialogue 81) and points there. The elements melting (3:10–13) and new heavens (Isaiah 65 — isaiah-065 holds it).
- **Paul's letters "hard to be understood" (3:15–16):** the earliest reference to a collection of Paul's letters as scripture.

### 1–3 John and Jude
- **1 John 1:1–4 and the Word:** john-001 holds the prologue; one clause.
- **Antichrist (2:18–22; 4:3; 2 John 7) — 1-john-002 main.** Point to 2-thessalonians-002 (man of sin) and Revelation; Polycarp's Philippians 7 (check); Irenaeus; Jacob 7, Alma 30 as Latter-day Saint anti-Christ narratives (check use).
- **"We shall be like him" (3:2):** Moroni 7:48 (psalms-017 uses it — check), D&C 130:1.
- **Try the spirits (4:1–3):** 1-thessalonians-005 holds D&C 50; 2-corinthians-011 holds D&C 129. Use different material or point.
- **God is love (4:8, 16):** Augustine's Homilies on 1 John (Tractates 7–10; "love, and do what you will", 7.8).
- **The Johannine Comma (5:7–8):** 1-john-005 main (see Greek, above).
- **"The elect lady" (2 John 1) — 2-john-001 main.** Readings as a woman or a congregation; D&C 25:3, where Emma Smith is called "an elect lady", and Joseph Smith's 17 March 1842 remarks at the Female Relief Society's founding (Relief Society Minute Book, Joseph Smith Papers — verify).
- **Hospitality to travelling teachers (2 John 10; 3 John 5–8):** Didache 11–12 is used in several files — use another source or point.
- **Diotrephes (3 John 9):** early church order; point to 1-timothy-003.
- **Jude's use of 1 Enoch (vv. 14–15) and Michael's dispute over the body of Moses (v. 9) — jude-001 main.** genesis-005 holds 1 Enoch 1:9 for Enoch: give Jude's angle (the canon debate: Tertullian, On the Apparel of Women 1.3; Jerome, On Illustrious Men 4; Augustine, City of God 15.23), with Moses 6–7 as the Latter-day Saint Enoch (check genesis-005 and point). Michael and the Testament (Assumption) of Moses (Origen, First Principles 3.2.1; Clement), and D&C 107:54 / 128:21 on Michael as Adam (check daniel-007 and daniel-012 before using). The angels who left their estate (v. 6) — genesis-006 holds the Watchers; point.

## Good sources for Traditions (verify each)

- **Jewish:** Philo (on Melchizedek, the Logos as high priest, the tabernacle); Josephus; Sirach, Wisdom and 4 Maccabees; Dead Sea Scrolls (11QMelchizedek is in genesis-014; the Songs of the Sabbath Sacrifice; 1QS on the two spirits — john-003 uses 1QS 3); the Mishnah and Talmud (Yoma on the Day of Atonement — leviticus-016 uses some; Avot); midrash on Abraham, Enoch and Moses; modern Jewish readers of Hebrews and James (paraphrase only).
- **Early Christian:** 1 Clement (36 echoes Hebrews 1); Origen; Eusebius, Church History (book 2–3 for authorship); Chrysostom's 34 Homilies on Hebrews; Augustine's Homilies on 1 John; Bede on the Catholic Epistles; Didymus; Oecumenius; Luther (Prefaces of 1522); Calvin's commentaries (1549–51). Always with dates.
- **Other ancient:** Plato and Philo on copies and shadows (Hebrews 8:5; 10:1); Greek athletics (Hebrews 12:1); Stoic and popular moralists on the tongue (Plutarch, On Talkativeness); Greco-Roman hospitality.

## Restoration material (verify every lead; label as Latter-day Saint readings; leave the group out rather than stretch)

- Check `content/book-of-mormon/` and `content/doctrine-and-covenants/` for files that already treat a passage before making it a main point.
- Don't invent JST changes; where none exist for a chapter, say nothing about the JST.

## House decisions

As in the earlier briefs. Contested questions (faith and works, falling away in Hebrews 6, the spirits in prison, the divine nature, the Johannine Comma) are stated plainly with the main readings side by side; no advocacy and no settling. Later Christian writers (Luther, Calvin, Trent, modern theologians) go in the early-christian group with their dates, as elsewhere.

## Writer assignments

H1 Hebrews 1–2 · H2 Hebrews 3–4 · H3 Hebrews 5–7 · H4 Hebrews 8–10 · H5 Hebrews 11 · H6 Hebrews 12–13 · J1 James 1–2 · J2 James 3–5 · P1 1 Peter 1–2 · P2 1 Peter 3–5 · S1 2 Peter 1–3 · N1 1 John 1–3 · N2 1 John 4–5, 2 John, 3 John · D1 Jude
