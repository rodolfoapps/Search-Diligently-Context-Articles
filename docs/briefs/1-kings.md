# 1 Kings addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for 1 Kings. Where they differ, this file wins.

## Substitutions

- **Book:** 1 Kings. Output: `content/old-testament/1-kings/1-kings-NNN.json`, with `"book": "1 Kings"`.
- **Outline:** `content/old-testament/1-kings/_book-outline.json`. `unit.current` is one subsection id, except ch. 9 → `["dedication", "glory"]` and ch. 14 → `["man-of-god", "kings"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim `1-samuel-017.json` and `1-samuel-028.json` for the closest house style.
- **Hebrew:** `python3 -I scripts/tools/heb.py --book 1Kgs ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "1 Kings 4:21"`.
- **Verse offsets** (verified). Use KJV numbering in the text; note offsets in `review.checks`:
  - KJV 4:21–34 = Hebrew 5:1–14; KJV 5:1–18 = Hebrew 5:15–32
  - KJV 22:43 = Hebrew 22:43–44 (the clause "nevertheless the high places..." is Hebrew 22:44); KJV 22:44–53 = Hebrew 22:45–54
- **Parallel accounts:** much of 1 Kings is retold in 2 Chronicles 1–18, and 1 Kings 1–2 overlaps 1 Chronicles 23–29. Use the "Parallel accounts" label and note real differences. Those Chronicles chapters are not written yet, so you own these comparisons. 2 Samuel is being written at the same time; check `content/old-testament/2-samuel/` before finishing.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/1kgs-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole content tree:

```
grep -ril "qeiyafa" content/old-testament/
```

If a finished chapter already makes **the same point** with it, pick something else. Using the same source for a **different, chapter-specific fact** is fine; say what is new. Check again just before you finish, because other writers (including the Ruth and 1 Samuel writers) work at the same time. List clashes in `review.checks` and your report.

## House decisions

- **Archaeology and ancient Near Eastern background** go in Hermeneutics, not Traditions. Traditions is for how ancient and Restoration readers interpreted the chapter.
- **Sources:** no Qur'an or Islamic sources. Every Traditions entry must actually discuss this chapter's material. If you can't verify something, drop it.
- **Restoration positions:** follow docs/WRITING_RULES.md (“Latter-day Saint readings are one tradition among others”). Report them accurately and plainly as Latter-day Saint readings; never “the Church teaches.” If no Restoration scripture or Latter-day Saint edition footnote speaks to a chapter, leave the group out rather than stretch.
- **Quoting:** quote only pre-1929 public-domain translations; paraphrase modern ones.
- **Citations in this brief are leads, not facts.** Check each before using it; earlier briefs had wrong leads.
- **Violence and hard passages** are stated plainly and briefly, without softening or sensationalizing.

## Historical Context

4–6 bullets. Use this exact wording unless a chapter has its own evidence:
- Author: "Not named in the text. The Talmud credits Jeremiah; many scholars see Kings as the last part of a larger history compiled in the 7th–6th century BC from older sources it names, such as 'the book of the acts of Solomon' (11:41)."
- Date written: "Unknown. The last event in 2 Kings falls in 561 BC (2 Kings 25:27), so the finished book is later than that; many scholars posit an earlier edition under Josiah (late 7th century BC)."
- Verify Bava Batra 15a. In Hebrew Bibles 1 and 2 Kings are one book; the Septuagint calls them 3–4 Kingdoms. Say so once, in ch. 1.
- **Dates of kings:** the regnal numbers in Kings are notoriously hard to reconcile. When you give BC dates, say whose chronology you follow (e.g. Thiele) and that others differ by a few years.

## The Greek text of Kings

The Septuagint of 1 Kings differs markedly from the Masoretic text in places (e.g. the "miscellanies" added after 2:35 and 2:46, a different order in chs. 20–21, a long alternative Jeroboam story after 12:24). Mention these where they bear on a chapter; verify through reliable scholarly sources.

## Restoration material that may bear on 1 Kings (verify each)

- **The temple (6–8):** 2 Nephi 5:16 (Nephi's temple "after the manner of the temple of Solomon"); D&C 124:38–39 (washings and anointings in the temple); D&C 109 (Kirtland dedicatory prayer) as a labelled comparison with Solomon's prayer in ch. 8; check footnotes. Leviticus and Exodus chapters already used D&C 124:38–39 for the tabernacle; use a new point.
- **Solomon's wives (11):** Jacob 2:23–24 ("David and Solomon truly had many wives and concubines, which thing was abominable before me") and D&C 132:38–39 ("in nothing did they sin save in those things which they received not of me"). State both plainly, as scripture. `1-samuel-025.json` and 2 Samuel use these for David; here they are for Solomon.
- **Elijah (17–19):** the sealing power: Helaman 10:4–10 and 11:4–17 (Nephi seals the heavens, drought and famine, a close parallel to 1 Kings 17); D&C 110:13–16; D&C 128:17–18; Malachi 4:5–6 (3 Nephi 25:5–6; JS—History 1:38–39); the Bible Dictionary "Elijah." Choose which chapter carries which, to avoid repeating: ch. 17 (sealing the heavens, Helaman 10–11), ch. 18 (the contest; D&C 110 only if it fits), ch. 19 (still small voice).
- **"A still small voice" (19:12):** Helaman 5:30; 3 Nephi 11:3; D&C 85:6.
- **JST 1 Kings:** check footnotes (e.g. 3:1, 11:4, 22:22–23); quote exactly.

## Good sources for 1 Kings Traditions (verify each)

- **Jewish:** Josephus, *Antiquities* 8 (Whiston; incl. Solomon's exorcisms, 8.2.5); Sirach 47:12–23 and 48:1–12; Wisdom of Solomon 7–9; Talmud (Sanhedrin 21b, Solomon's wives and the king's law; Gittin 68a–b, Ashmedai; Sanhedrin 101b–102a, Jeroboam; Sanhedrin 113a, Elijah and Hiel; Shabbat 56b, Solomon's wives; Berakhot 31a on Solomon's prayer?); Mishnah Middot and Tamid for the temple; Seder Olam; Targum; Rashi; Radak.
- **Early Christian:** Matthew 6:29, 12:42; Luke 4:25–26; James 5:17–18 (three years and six months); Romans 11:2–4 (the seven thousand); Acts 7:47–49; Revelation 2:20; Ambrose, *On Naboth* (De Nabuthae); Augustine, *City of God* 17.8 and 18.34; Gregory the Great on Elijah; Chrysostom on Elijah and the widow; Origen.
- **Archaeology and background (Hermeneutics):** six-chambered gates at Hazor, Megiddo, Gezer (Yadin; low-chronology critics); the Megiddo "stables"; the Ain Dara temple (tripartite plan); Phoenician craftsmen; the Tell Qasile "gold of Ophir" ostracon; Sheba (Saba); Shishak's campaign and the Karnak list (14:25); the Tel Rehov apiary; the Tel Dan cultic platform (12:29); the Kurkh Monolith (Ahab at Qarqar, 853 BC); the Samaria ivories (22:39); Ugaritic Baal as rain god (check `judges-` chapters first); Jezreel; the Mesha stele on Omri (check earlier uses; new point only).

## Chapter notes, to be verified before use

- **Ch. 1:** Abishag; Adonijah's feast; Nathan and Bathsheba; Solomon anointed at Gihon.
- **Ch. 2:** David's charge; Adonijah, Abiathar (Eli's line ends, cf. 1 Samuel 2:27–36), Joab, Shimei.
- **Ch. 3:** Pharaoh's daughter; Gibeon dream; "an understanding heart"; the two mothers.
- **Ch. 4:** officials and districts; "Judah and Israel... as the sand"; Solomon's 3,000 proverbs and 1,005 songs.
- **Ch. 5:** Hiram and cedars; the levy.
- **Ch. 6:** 480 years (6:1) and the date of the exodus; no sound of hammer (6:7); the oracle and cherubim.
- **Ch. 7:** palace; Hiram the bronze-worker; Jachin and Boaz; the molten sea.
- **Ch. 8:** the ark brought in; the cloud; Solomon's prayer; "the heaven of heavens cannot contain thee."
- **Ch. 9:** the LORD's answer; Cabul; forced labor; Ezion-geber fleet.
- **Ch. 10:** the queen of Sheba; 666 talents (10:14); horses from Egypt and Kue.
- **Ch. 11:** foreign wives; Ashtoreth, Milcom, Chemosh; Hadad, Rezon, Jeroboam; Ahijah's torn garment.
- **Ch. 12:** Rehoboam's answer; "to your tents, O Israel"; calves at Bethel and Dan.
- **Ch. 13:** the man of God, Josiah named (fulfilled 2 Kings 23:15–18); the old prophet; the lion.
- **Ch. 14:** Ahijah and Jeroboam's wife; Shishak takes the gold shields.
- **Ch. 15:** Abijam, Asa, Nadab, Baasha.
- **Ch. 16:** Elah, Zimri, Omri (Samaria built), Ahab and Jezebel; Hiel rebuilds Jericho (Joshua 6:26; check `joshua-006.json`).
- **Ch. 17:** Elijah seals the heavens; the ravens; Zarephath; the widow's son.
- **Ch. 18:** Obadiah; Carmel; "how long halt ye"; fire; the rain.
- **Ch. 19:** Jezebel's threat; the juniper; Horeb; wind, earthquake, fire, still small voice; Elisha's call.
- **Ch. 20:** Ben-hadad's siege; "let not him that girdeth on his harness boast"; "god of the hills"; Ahab spares Ben-hadad.
- **Ch. 21:** Naboth's vineyard; Jezebel's letters; Ahab's repentance.
- **Ch. 22:** Micaiah; the lying spirit; Ahab dies at Ramoth-gilead; Jehoshaphat; Ahaziah.
