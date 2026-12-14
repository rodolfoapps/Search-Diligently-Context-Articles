# Matthew addendum to the batch brief (first New Testament book)

Read `docs/BATCH_BRIEF.md` and `docs/WRITING_RULES.md` first and follow them, with these substitutions and additions. Where they differ, this file wins. House rule (WRITING_RULES): **Latter-day Saint readings are one tradition among others.** Never write "the Church teaches/reads"; write "Latter-day Saints read…", "In Latter-day Saint teaching…", "the Latter-day Saint edition's footnote". Jewish, early Christian, Latter-day Saint and scholarly readings are presented side by side, in the same voice; none is the verdict on the others.

## Substitutions

- **Book:** Matthew (28 chapters). Output: `content/new-testament/matthew/matthew-NNN.json` with `"book": "Matthew"`, `"status": "draft"`.
- **Outline:** `content/new-testament/matthew/_book-outline.json`; `unit.current` is one subsection id (or an array when a chapter straddles two). Do not edit it; report concerns.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json` for shape and density; for house style skim `content/old-testament/isaiah/isaiah-053.json`, `jeremiah-031.json`, `malachi-004.json`.
- **Greek:** `python3 -I scripts/tools/grk.py --book Matt show 5:3` (also `words`, `count 5:1-7:29 μακάριος`). This is the SBL Greek New Testament, a critical text: it lacks some KJV verses and phrases (e.g. 6:13b doxology, 17:21, 18:11, 23:14). When the KJV has a verse the SBLGNT lacks, say so plainly and briefly (Hermeneutics or Breakdown), without taking sides. **Hebrew** for Old Testament quotations: `heb.py --book <Code>`. KJV and Restoration scripture: `python3 scripts/tools/showv.py "Matthew 5:3"` (also "3 Nephi 12:3", "Joseph Smith—Matthew 1:4", "Doctrine and Covenants 45:16"). **Do not run fetch_sources.sh.**
- **Hermeneutics background** for the New Testament is Second Temple Jewish and Greco-Roman (not ancient Near Eastern): Josephus, Philo, the Dead Sea Scrolls, the Mishnah (with its c. AD 200 date stated), inscriptions, coins, papyri, archaeology (Capernaum, Nazareth, Herod's building, Galilee boat, the Caiaphas ossuary, the Pilate inscription, the crucified man Yehohanan, first-century tombs). Each paragraph: one background fact plus what it changes in reading THIS chapter.
- **Helpers:** `/tmp/claude-0/s/941062253094/scratchpad/matthew-<chapters>/`. Never overwrite another writer's files. **Don't commit;** the orchestrator commits your files as WIP.
- **Validator:** 10+ verse chapters need ≥5 Breakdown rows; Historical Context labels in fixed order (Author, When revealed (Restoration), Date written, Date of events, Language, First audience, Setting (events), Parallel accounts); Traditions groups in order restoration, jewish, early-christian, other-ancient; Traditions 700–1100 words; entries 2–4 sentences; Historical Context bullets ≤45 words; quotations ≤12 words; never "in this chapter" or "profound". Run `python3 scripts/build.py --check` until your files have no errors or warnings.

## Historical Context lines (adapt with chapter evidence; quotes ≤12 words)

- **Author:** "The title 'according to Matthew' and early tradition (Papias in Eusebius, Church History 3.39.16; Irenaeus, Against Heresies 3.1.1) name the apostle Matthew, the tax collector of 9:9. Latter-day Saint readers likewise accept Matthew as author. Most modern scholars see an anonymous Jewish-Christian author who used Mark." Vary the wording; keep both views, one sentence each.
- **Date written:** traditional view (first of the Gospels; Irenaeus) and majority scholarly view (about AD 80–90; some before 70) side by side.
- **Date of events:** the chapter's own span (birth before Herod's death, 4 BC; ministry about AD 27/28–30/33).
- **Language:** Greek; Papias says Matthew arranged the sayings "in the Hebrew dialect" — matthew-001 main, others only when the chapter has Semitic wording worth noting.
- **Parallel accounts:** always include Mark/Luke/John parallels for the chapter's episodes, and Restoration parallels where they exist (3 Nephi, Joseph Smith—Matthew, D&C, JST).

## Shared gospel material: Matthew is its home

Matthew comes first, so **material shared with Mark and Luke gets its full treatment here**; Mark, Luke and John will point back to Matthew later. Treat shared episodes fully (baptism, temptation, calling of the disciples, healings, feeding of the 5,000, walking on water, Peter's confession, transfiguration, entry into Jerusalem, temple cleansing, Olivet discourse, Last Supper, Gethsemane, trial, crucifixion, empty tomb). Leave material unique to John (e.g. Cana, Nicodemus, Lazarus, the farewell discourse) and unique to Luke (e.g. the good Samaritan, prodigal son, Emmaus) to those books; one clause at most. The Synoptic problem (two-source hypothesis as the majority view; Augustinian, Griesbach and Farrer alternatives in one clause): **matthew-001 only**.

## Old Testament quotations already treated

The Old Testament files already discuss Matthew's uses of many passages: Isaiah 7:14 (isaiah-007), Micah 5:2 (micah-005), Hosea 11:1 (hosea-011), Jeremiah 31:15 (jeremiah-031), Isaiah 9:1–2 (isaiah-009), Isaiah 53:4 (isaiah-053), Isaiah 42:1–4 (isaiah-042), Isaiah 6:9–10 (isaiah-006), Zechariah 9:9 (zechariah-009), Zechariah 11:12–13 and the Jeremiah attribution (jeremiah-019, -032; zechariah-011), Daniel 7:13 (daniel-007), Daniel's abomination (daniel-009, -011), Malachi 3:1 and 4:5 (malachi-003, -004), Jonah's sign (jonah-001/-002), Psalm 22 (psalms-022), Psalm 110 (psalms-110), Psalm 118 (psalms-118), Deuteronomy 6 and 8 (temptation). **Grep the relevant Old Testament file before writing.** In Matthew, focus on how Matthew uses the passage (his fulfillment formula, his context, the Greek he follows), not on what the Old Testament file already says; cross-link in a clause.

## Restoration material (verify every lead; present as Latter-day Saint readings, labelled; leave the group out rather than stretch)

- **JST:** Matthew has more Joseph Smith Translation changes than any other New Testament book. Check the Latter-day Saint edition footnotes and the JST appendix for each chapter (churchofjesuschrist.org study pages). Notable: JST Matthew 3 (John's ministry), 4:1 (Jesus "led up of the Spirit… to be with God"), 5:21ff., 6:13 ("suffer us not to be led into temptation"), 7:1–2 ("Judge not unrighteously"), 7:6–11 additions, 9:15–21, 13:29, 16:25–29, 17:10–14, 18:11, 19:13, 21:33ff., 23:6ff., 26:22–26 (sacrament), 27:3–5 (Judas). Report each as "the Joseph Smith Translation adds/reads…".
- **3 Nephi 12–14 = Matthew 5–7** (the sermon at the temple in Bountiful): compare verse by verse in matthew-005, -006, -007 and note the differences (e.g. 3 Nephi 12:1–2 added beatitudes for believers; 12:3 "who come unto me"; 12:22 lacks "without a cause"; 12:48 "even as I, or your Father"; 13:9–13 shorter Lord's Prayer; 13:25 addressed to the twelve; 14:1 etc.). Check every difference with showv.py. These three files are the only home for the comparison; others refer back.
- **Joseph Smith—Matthew = Matthew 23:39–24:51** (Pearl of Great Price): compare in matthew-024 (main; matthew-023 one clause for 23:39). D&C 45:16–59 parallels the Olivet discourse (matthew-024 one clause; already treated in `content/doctrine-and-covenants/`, check it).
- **Other leads:** 3:16–17 the Godhead at the baptism (Joseph Smith's teaching; verify); 3:13–15 baptism by immersion "to fulfil all righteousness" (2 Nephi 31:5–10); 16:18–19 the rock and keys (Joseph Smith on revelation as the rock — verify in Joseph Smith Papers; D&C 128:10); 17:1–9 transfiguration and keys (D&C 63:21; Joseph Smith's teaching; verify); 13 the wheat and tares (D&C 86:1–7; D&C 101:65–66); 25:1–13 ten virgins (D&C 45:56–57); 26:26–29 sacrament (3 Nephi 18; Moroni 4–5; D&C 20:75–79); 28:19–20 baptism and commission (Mormon 9:22; D&C 68:8); 22:23–30 marriage in the resurrection (present the Latter-day Saint reading and the plain-sense reading neutrally); 11:10–14 John as Elias (D&C 27:7; JST); 19:3–9 divorce (only as a footnote link); 10:1–8 the Twelve's commission (D&C 18:26–37 only as a thematic link). D&C 1:1 and other files already in `content/doctrine-and-covenants/` may cover some of these: check before making one your main point.

## Good sources for Traditions (verify each)

- **Jewish:** Second Temple sources discussing the same material (Dead Sea Scrolls, e.g. 4Q521 on the anointed one and the blind seeing, 4Q525 beatitudes, the Community Rule on hating enemies; Josephus on John the Baptist, Antiquities 18.5.2, and on Pharisees and Sadducees; Philo); rabbinic parallels (Mishnah, Tosefta, Talmud, Midrash on Sefaria; Hillel's golden rule, Shabbat 31a; the Kaddish and the Lord's Prayer; Sabbath rules, Mishnah Shabbat 7:2; korban; oaths, Mishnah Shevuot; divorce, Mishnah Gittin 9:10 for Hillel and Shammai) — always give dates and say rabbinic texts are later; medieval and modern Jewish readings of Jesus and Matthew (e.g. Maimonides, Mishneh Torah, Kings 11:4 uncensored text, with date; Claude Montefiore, The Synoptic Gospels, 1909; Israel Abrahams, Studies in Pharisaism and the Gospels, 1917–24; Joseph Klausner, Jesus of Nazareth, Eng. 1925). Paraphrase modern (post-1929) Jewish scholars only. Treat 23 (the woes) and 27:25 with care: report the history of their use against Jews and modern Christian responses (Nostra Aetate, 1965, paraphrased) plainly and briefly.
- **Early Christian:** the Didache (Lord's Prayer, 6:9–13; two ways); Ignatius; Justin Martyr (Dialogue, First Apology); Irenaeus; Origen's Commentary on Matthew and Against Celsus; Tertullian On Prayer; Cyprian On the Lord's Prayer; Hilary of Poitiers on Matthew; John Chrysostom, Homilies on Matthew (newadvent); Jerome, Commentary on Matthew; Augustine, Our Lord's Sermon on the Mount, Harmony of the Gospels, City of God; Gregory the Great; the Gospel of the Nazarenes/Hebrews fragments; Ephrem's Diatessaron commentary. Later commentators allowed with dates: Bede, the Catena Aurea of Aquinas (1260s), Luther, Calvin's Harmony of the Gospels (1555), Erasmus, Tolstoy or Bonhoeffer only as paraphrase. Eastern liturgical use (Beatitudes in the Divine Liturgy; Lord's Prayer) is welcome.
- **Other ancient:** Greco-Roman writers who discuss the same material: Tacitus Annals 15.44 (Christus under Pilate — matthew-027 only), Josephus's Testimonium (Antiquities 18.3.3; disputed authenticity stated — matthew-027 one clause), Suetonius, Pliny the Younger's letter on Christians singing to Christ, Celsus (via Origen) on the virgin birth (matthew-001) and on the resurrection (matthew-028), Mara bar Serapion, Lucian, Seneca and Epictetus only where they treat the same saying. Herod's massacre and Macrobius, Saturnalia 2.4.11 (matthew-002).

## Don't repeat a parallel another chapter already uses

Before you make any parallel, scholar's thesis or Traditions source a chapter's main point, grep the whole tree, including `content/old-testament/`, `content/doctrine-and-covenants/` and `content/book-of-mormon/` (e.g. `grep -ril "Didache" content/`). If a finished chapter already makes the same point, pick something else; the same source for a different, chapter-specific fact is fine; say what's new. Check again before you finish (ten other writers are drafting Matthew at the same time). List clashes in `review.checks` and your report.

## House decisions

- Background (archaeology, history, Greco-Roman and Second Temple context) goes in Hermeneutics; Traditions is for how readers interpreted the chapter.
- No Qur'an or Islamic sources. Every Traditions entry must discuss this chapter's material. If you can't verify something, drop it.
- Quote only pre-1929 public-domain translations; paraphrase modern ones.
- Citations in this brief are leads, not facts. Check each.
- Present, don't endorse or debunk: miracles, the virgin birth and the resurrection are reported as the text and each tradition present them, with scholarly views stated neutrally.
- Later commentators are allowed where earlier sources are thin; give dates.

## Assignments of shared material (main treatment in one chapter; others one clause and a cross-link)

- Synoptic problem; Papias on authorship and language; Matthew's five discourses and fulfillment formulas; the genealogy compared with Luke 3: matthew-001.
- Star of Bethlehem, Herod's death date, Macrobius: matthew-002. Nazareth and "He shall be called a Nazarene": matthew-002.
- John the Baptist (Josephus Ant. 18.5.2; Qumran comparison): matthew-003; his death: matthew-014. Baptism and the Godhead: matthew-003. Temptation: matthew-004.
- Beatitudes (4Q525): matthew-005. Antitheses and the law: matthew-005. Lord's Prayer (Didache 8, Kaddish, Tertullian, Cyprian): matthew-006. Golden rule (Hillel): matthew-007.
- Miracles and their ancient context (healers, exorcists): matthew-008; Capernaum archaeology: matthew-008. Tax collectors and Matthew's call: matthew-009. The Twelve and their commission: matthew-010.
- Sabbath controversies (Mishnah Shabbat): matthew-012. Sign of Jonah: matthew-012 (jonah file has the Old Testament side; matthew-016 one clause). Parables as a form (rabbinic meshalim): matthew-013.
- Feeding miracles: matthew-014 (5,000) and -015 (4,000). Washing and korban: matthew-015. Peter, rock and keys; Caesarea Philippi: matthew-016. Transfiguration; Elijah/Elias: matthew-017 (malachi-004 has the Old Testament side). Temple tax (the shekel in the fish): matthew-017.
- Church discipline and forgiveness (seventy times seven): matthew-018. Divorce (Hillel and Shammai); rich young man: matthew-019. Labourers in the vineyard: matthew-020.
- Entry and temple cleansing; Psalm 118: matthew-021. Taxes to Caesar (the denarius); Sadducees and resurrection; the great commandment (Shema): matthew-022.
- Pharisees in history; Moses's seat (the Chorazin seat): matthew-023. Olivet discourse, the temple's fall in AD 70 (Josephus, Wars 6), Joseph Smith—Matthew: matthew-024. Ten virgins, talents, sheep and goats: matthew-025.
- Passover and the Last Supper; the sacrament; Gethsemane: matthew-026. Pilate (the Caesarea inscription), Caiaphas (the ossuary), crucifixion practice (Yehohanan), 27:25 and its reception, Tacitus: matthew-027. Resurrection, the guard story, the Great Commission and the Trinitarian formula (Didache 7): matthew-028.

## Writer assignments

- W1: 1, 2, 3 · W2: 4, 5 · W3: 6, 7 · W4: 8, 9, 10 · W5: 11, 12, 13 · W6: 14, 15, 16 · W7: 17, 18, 19 · W8: 20, 21, 22 · W9: 23, 24 · W10: 25, 26 · W11: 27, 28
