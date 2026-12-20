# John addendum to the batch brief

Read `docs/BATCH_BRIEF.md`, `docs/WRITING_RULES.md`, `docs/briefs/matthew.md` and `docs/briefs/mark-luke.md` first and follow them, with these substitutions and additions. Where they differ, this file wins. House rule: **Latter-day Saint readings are one tradition among others.** Never write "the Church teaches/reads"; write "Latter-day Saints read…", "In Latter-day Saint teaching…", "the Latter-day Saint edition's footnote".

## Substitutions

- **Book:** John (21). Output: `content/new-testament/john/john-NNN.json`, `"book": "John"`, `"status": "draft"`. Outline: `content/new-testament/john/_book-outline.json` (do not edit; report concerns).
- **House style:** the finished Matthew, Mark and Luke files; read `matthew-005.json`, `luke-022.json` and `mark-016.json` first.
- **Greek:** `python3 -I scripts/tools/grk.py --book John show 1:1`. The SBL Greek text **lacks 5:3b–4 (the angel troubling the water) and 7:53–8:11 (the woman taken in adultery) entirely**. Say so plainly, without taking sides; the KJV, the Latter-day Saint edition and most churches read them as scripture. **john-008 is the main home for 7:53–8:11** (its manuscript history; Augustine, Adulterous Marriages 2.7.6, on why some removed it; the Didascalia; Papias via Eusebius 3.39.17; its placement after Luke 21:38 in some manuscripts); john-007 one clause; john-005 for 5:4.
- **Helpers:** `/tmp/claude-0/s/941062253094/scratchpad/john-<chapters>/`. Don't commit; don't run fetch_sources.sh; never overwrite another writer's file. Validator as before; run `python3 scripts/build.py --check` until your files have no errors or warnings. Write "Joseph Smith–Matthew" with an en dash if you need it.

## John and the other Gospels

Most of John is his own. Where he overlaps the Synoptics (the temple cleansing, the feeding of the 5,000 and walking on water, the anointing at Bethany, the entry, the arrest, trial and crucifixion, the empty tomb), grep `content/new-testament/matthew|mark|luke/` first, give the shared core a sentence and a cross-link, and spend the chapter on **John's version and its differences** (placement, chronology, wording, theology). Assigned main treatments of John–Synoptic differences: the temple cleansing at the start of the ministry (john-002); the crucifixion on the day of preparation, when Passover lambs were killed, against the Synoptic Passover meal (john-019 main; john-013 and john-018 one clause); the anointing of feet by Mary (john-012; point to matthew-026 and luke-007); Peter's denials and the trial before Annas (john-018).

## Historical Context lines (adapt; quotes ≤12 words)

- **Author:** "The book names no author but claims the witness of 'the disciple whom Jesus loved' (21:20–24). Irenaeus (Against Heresies 3.1.1) and later tradition name John son of Zebedee, writing at Ephesus; Latter-day Saint readers likewise identify the beloved disciple with John the apostle. Many scholars see a Johannine circle shaping the beloved disciple's testimony." Vary the wording; keep both views.
- **Date written:** traditional view (late in John's life, at Ephesus) and the usual scholarly range (about AD 90–100), with the Rylands papyrus P52 (John 18:31–33, 37–38; usually dated about AD 125–175) as the earliest New Testament fragment — **john-018 main**; others no mention.
- **Language:** Greek, simple vocabulary, Semitic idiom, misunderstandings and double meanings (anōthen in 3:3, 7; "lifted up"). Clement of Alexandria's "spiritual gospel" (Eusebius, Church History 6.14.7): **john-001 only**.
- **Parallel accounts:** Synoptic parallels where they exist; Restoration parallels (D&C 93, D&C 7, D&C 76, 3 Nephi 15–19, JST) where they exist.

## Assignments of shared material (main treatment in one chapter; others one clause and a cross-link)

- Logos background (Philo; Stoics and Heraclitus; Targum *Memra*; Wisdom in Proverbs 8, Sirach 24, Wisdom of Solomon 7–9 — check proverbs-008 first); the prologue as a hymn; JST John 1; D&C 93:6–18: john-001. The Lamb of God and the first disciples: john-001.
- The seven signs (2:11 "beginning of miracles"): john-002 main. Cana's wine and Dionysus legends (Pausanias 6.26.1–2; Pliny, Natural History 2.231; stated as a proposal): john-002. Stone jars and purity: point to mark-007.
- Born of water and the Spirit (Moses 6:59–60; baptism by immersion; Justin, First Apology 61): john-003. *Anōthen* ("again"/"from above"): john-003. Nicodemus: john-003 (john-007 and -019 one clause).
- Samaritans and Gerizim (luke-017 already uses Antiquities 13.9.1 for the temple's destruction; use other material); Jacob's well; "spirit and truth" and JST John 4:24: john-004.
- Bethesda (the excavated twin pools; Copper Scroll 3Q15 "Beth Eshdatayin"; the Asclepius-shrine proposal) and 5:4: john-005. "The resurrection of the just/unjust" and D&C 76:15–17 (John 5:29 prompting the Vision, 16 February 1832): john-005 main.
- Manna expectations (2 Baruch 29:8; Ecclesiastes Rabbah 1:9 — check exodus-016 first); the bread of life and the sacrament (point to matthew-026 for the institution); Capernaum synagogue: point to mark-001: john-006.
- Sukkot water-drawing and lights (m. Sukkah 4:9–5:4 — **several Psalms and Zechariah files already use these; grep and pick other passages or a narrower point**): john-007 main, john-008 one clause for "light of the world."
- "I am" (*egō eimi*) sayings and 8:58 with Exodus 3:14 (check exodus-003); Latter-day Saint identification of Jesus with Jehovah (3 Nephi 15:5; D&C 110:3–4; verify): john-008 main; john-006, -010, -011, -014, -015 one clause each. "The Jews" in John (*hoi Ioudaioi*) and 8:44: **john-008 main** — the term's range (Judeans, leaders, the crowd), its later use against Jews, and modern responses (paraphrase post-1929 scholarship; Nostra Aetate already used in matthew-023 and -027, so use other material); john-005, -009, -010, -019 one clause.
- Expulsion from the synagogue (*aposynagōgos*, 9:22; 12:42; 16:2) and the Birkat ha-Minim (b. Berakhot 28b–29a; J. Louis Martyn's 1968 thesis and its critics, paraphrased): john-009 main. The Pool of Siloam (the 2004 excavation): john-009.
- The good shepherd; Hanukkah (10:22; 1 Maccabees 4:52–59; 2 Maccabees 10:1–8 — check 1-chronicles and daniel files); "other sheep" (3 Nephi 15:16–24; 16:1–3): john-010 main. "Ye are gods" (10:34): point to psalms-082 and give only John's argument.
- Lazarus and Bethany; Caiaphas's prophecy (11:49–52): john-011. Joseph Smith's teaching on the resurrection only as a labelled link. Mary anoints Jesus' feet; the Greeks seek Jesus; the grain of wheat: john-012.
- The washing of feet and its Latter-day Saint practice (D&C 88:138–141; Kirtland, 1833 and 1836; verify in Joseph Smith Papers); the Maundy Thursday rite (*Mandatum*): john-013 main.
- The two Comforters (14:16–23; Joseph Smith's 27 June 1839 discourse, verify; D&C 130:3; D&C 88:3–4): john-014 main. Paraclete as a term: john-014; john-015 and -016 one clause. The vine (Isaiah 5 and Psalm 80 already have their own files — point to them; the temple's golden vine is in luke-021, so don't use it): john-015.
- The prayer (the "high priestly prayer," a name from David Chytraeus, 16th century; verify); 17:3 and D&C 132:24; 17:21–23 and 3 Nephi 19:23, 29: john-017 main.
- Annas and Caiaphas (matthew-026 and -027 already use the ossuary and Josephus on Caiaphas; use other material), Pilate's praetorium, P52: john-018. Gabbatha and the *lithostrotos* (the Ecce Homo pavement debate), the title in three languages, the seamless tunic and Josephus on the high priest's tunic (Antiquities 3.7.4), the water and blood, unbroken bones (point to exodus-012 for Exodus 12:46), the day of preparation: john-019.
- Mary Magdalene in the garden and "Touch me not" (JST "Hold me not"); Thomas; the breathing of the Spirit (20:22; compare D&C 84; verify): john-020. The beloved disciple's fate and D&C 7 (the parchment of John, 1829); 3 Nephi 28 one clause; Polycrates and Irenaeus on John at Ephesus (Eusebius 3.23, 3.31, 5.24): john-021 main.

## Good sources for Traditions (verify each)

- **Jewish:** Philo on the Logos and on manna; Targum Neofiti and Pseudo-Jonathan (Memra, the Shekinah dwelling); Dead Sea Scrolls dualism (1QS 3:13–4:26, the two spirits of light and darkness) — john-001 or -003, others one clause; m. Sukkah; m. Pesachim; b. Berakhot 28b–29a; rabbinic readings of Jacob's well, Moses and manna; Samaritan traditions (Taheb) where verifiable; Montefiore, Abrahams, Klausner (pre-1929); modern Jewish scholars paraphrased only.
- **Early Christian:** Heracleon (the earliest known commentary on John, c. 170, preserved in Origen) — john-001 one clause, john-004 main; Origen's Commentary on John (books 1, 2, 6, 10, 13, 19, 20, 28, 32 survive); Irenaeus; Tertullian; Clement; John Chrysostom, Homilies on John; Augustine, Tractates on the Gospel of John (124 tractates; ccel/newadvent); Cyril of Alexandria, Commentary on John; Theodore of Mopsuestia; Ephrem; the Odes of Solomon; Ignatius (Philadelphians 7, Romans 7 — echoes of John); Gnostic use (the Apocryphon of John and the Valentinians) one clause, with Irenaeus's response; the Acts of John (john-021 one clause). Later: Aquinas's Lectures on John (1270s), Luther, Calvin's Commentary on John (1553), with dates. The Gospel of John in liturgy: the Last Gospel (1:1–14) at the end of the Latin Mass (john-001); Holy Week readings (Good Friday Passion from John 18–19 — john-018 one clause).
- **Other ancient:** Heraclitus and Stoic logos (john-001); Asclepius cult (john-005); Dionysus legends (john-002); Greco-Roman friendship (15:13; Aristotle, Ethics 9.8; Plato, Symposium 179b) — john-015; Roman crucifixion and the *titulus* (Suetonius, Caligula 32; Domitian 10) — john-019 (check matthew-027 first); Pliny the Younger on hymns to Christ "as to a god" (Letters 10.96) — john-020 for "My Lord and my God."

## Restoration material (verify every lead; label as Latter-day Saint readings; leave the group out rather than stretch)

- **JST John:** major changes at 1:1–34 (e.g. "In the beginning was the gospel preached through the Son"), 1:18 ("no man hath seen God at any time, except he hath borne record of the Son"), 4:1–4, 4:24, 6:44, 13:8–10, 14:30, 20:17. Check each against the edition's footnotes and appendix.
- **D&C 93:** "the fulness of John's record" (93:6–18) and the Word, grace for grace (93:12–13) — john-001 main.
- **D&C 7:** John tarrying — john-021 main.
- **D&C 76:15–17:** John 5:29 — john-005 main.
- **3 Nephi:** "other sheep" (15:16–24; 16:1–3) — john-010; the prayer for oneness (19:23, 29) — john-017; the Comforter promised (3 Nephi 12:2; 18:36–37) — john-014 one clause.
- **Others:** 3:5 (Moses 6:59–60), 3:16 (one clause; Mosiah 3:17 only as a link); 5:39 (search the scriptures); 7:17 (doing the will to know the doctrine); 10:16; 14:2 ("many mansions"; D&C 76; 98:18); 14:6 (2 Nephi 9:41; 31:21); 15:13 (D&C 98:13); 17:3 (D&C 132:24); 20:22–23 (D&C 84; 132:46 only as links). Check `content/doctrine-and-covenants/` and `content/book-of-mormon/` before making any of these a main point.

## House decisions

As in matthew.md and mark-luke.md. John's language about "the Jews" and 8:44 is handled plainly and briefly, with the history of its misuse stated, never quoted approvingly.

## Writer assignments

- J1: 1–2 · J2: 3–4 · J3: 5–6 · J4: 7–8 · J5: 9–10 · J6: 11–12 · J7: 13–15 · J8: 16–17 · J9: 18–19 · J10: 20–21
