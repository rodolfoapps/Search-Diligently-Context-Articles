# 2 Chronicles addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for 2 Chronicles. Where they differ, this file wins.

## Substitutions

- **Book:** 2 Chronicles. Output: `content/old-testament/2-chronicles/2-chronicles-NNN.json`, with `"book": "2 Chronicles"`.
- **Outline:** `content/old-testament/2-chronicles/_book-outline.json`. `unit.current` is one subsection id, except ch. 5 → `["temple-build", "dedication"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim finished `1-chronicles-` chapters (e.g. 1-chronicles-021, 1-chronicles-029) for house style on Chronicles.
- **Hebrew:** `python3 -I scripts/tools/heb.py --book 2Chr ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "2 Chronicles 2:1"`.
- **Verse offsets** (verified). Use KJV numbering in the text; note offsets in `review.checks`:
  - KJV 2:1 = Hebrew 1:18; KJV 2:2–18 = Hebrew 2:1–17
  - KJV 14:1 = Hebrew 13:23; KJV 14:2–15 = Hebrew 14:1–14
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/2chr-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.

## The key rule for Chronicles: don't retell Kings, read the Chronicler

Most of 2 Chronicles retells 1–2 Kings, and **all of 1–2 Kings is already written** (`content/old-testament/1-kings/`, `content/old-testament/2-kings/`; also `isaiah-037.json`). 1 Chronicles is being finished at the same time (`content/old-testament/1-chronicles/`). For every parallel chapter:
- **Read the matching Kings chapter file(s) first.** Their "Parallel accounts" bullets already list many differences from Chronicles; go deeper or take a new angle, don't repeat them.
- **Do not repeat** their background, archaeology, Restoration, or Traditions points.
- **Focus on what Chronicles does differently and why:** what it adds (Abijah's speech, Asa's reform and illness, Jehoshaphat's judges and the Levitical singers' victory, Uzziah's leprosy for burning incense, Hezekiah's Passover and letters to the north, Manasseh's captivity and repentance, Josiah's Passover, the prophets' warnings and the "seventy years," Cyrus's decree); what it omits (almost all of the northern kingdom, Elijah and Elisha's stories, Solomon's apostasy); and how it reshapes (immediate retribution; "seek the LORD"; all Israel; the temple and the Levites).
- Many 2 Chronicles chapters have **no** Kings parallel (e.g. 13–15, 17, 19–20, 29–31). There, treat the chapter on its own terms.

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
- Author: "Not named in the text. The Talmud credits Ezra; many scholars see a single author or school (the “Chronicler”) writing in the Persian period, using Samuel, Kings, and other sources."
- Date written: "Unknown. It ends with Cyrus's decree of 538 BC (36:22–23) and its genealogies run later still, so it is post-exilic; most scholars place it in the 4th century BC."
- `1-chronicles-001.json` already explains that Chronicles was one book; don't repeat it.

## Restoration material that may bear on 2 Chronicles (verify each)

- **"Believe his prophets, so shall ye prosper" (20:20):** D&C 21:4–6 (receive the prophet's word "as if from mine own mouth"); 2 Nephi 1:20 / Alma 37:13 (keep the commandments and prosper) as labelled links; check footnotes.
- **"If my people... shall humble themselves" (7:14):** check footnotes; Alma 32:13–16 or Mosiah 4:11 only as labelled thematic links.
- **Uzziah's incense (26:16–21):** priesthood authority; Numbers and Kings chapters already used Hebrews 5:4 and Article of Faith 5 (search first); use a new angle or a footnoted text.
- **Manasseh's repentance (33:12–13, 18–19):** D&C 58:42–43 (repentance and forgiveness); the Prayer of Manasseh (Apocrypha); 2-kings-021 had no Restoration group, so this is the home for it.
- **The prophets mocked (36:15–16):** 1 Nephi 1:19–20 and 2:13 (Lehi mocked in Jerusalem in Zedekiah's reign); 2-kings-024/025 already use Lehi and Mulek; use a new point.
- **Seventy years and Cyrus (36:21–23):** Jeremiah 25:11–12; 29:10; Isaiah 44:28–45:1; Ezra 1:1–3 (same decree).
- **JST 2 Chronicles:** check footnotes (e.g. 18:20–22, the lying spirit; 1-kings-022 already interpreted it); quote exactly.

## Good sources for 2 Chronicles Traditions (verify each)

- **Jewish:** Talmud (Bava Batra 15a; Sanhedrin 101b–103a on Manasseh's prayer and return; Gittin 57b on Zechariah's blood; Yoma 9a; Pesachim 56a on Hezekiah's acts; Berakhot 10a); the Prayer of Manasseh; Targum to Chronicles; Josephus where he follows Chronicles (e.g. Uzziah, Antiquities 9.10.4; Manasseh, 10.3.2); Radak on Chronicles.
- **Early Christian:** Matthew 23:35 and Luke 11:51 (Zechariah son of Jehoiada, 24:20–22; "from Abel to Zacharias" spans the Hebrew canon, which ends with Chronicles); Apostolic Constitutions 2.22 (quotes the Prayer of Manasseh); Jerome's preface; Theodoret; Augustine.
- **Background (Hermeneutics):** the Persian-period setting; the Cyrus Cylinder (36:22–23; check whether earlier chapters use it); the Arad temple and ostraca (check `2-kings-` and `1-kings-` uses); Hezekiah's tunnel (2-kings-020 already uses it; 32:30 is the most precise description, so add only the new detail); the Lachish reliefs (check isaiah-037, 2-kings-018/019); Esarhaddon's and Ashurbanipal's vassal lists naming Manasseh (deuteronomy-028 and 2-kings-021 use them; 33:11's Babylon detail is the new point); Necho at Carchemish (35:20).

## Chapter notes, to be verified before use

- **Ch. 1:** Gibeon; wisdom asked; horses from Egypt and Kue.
- **Chs. 2–4:** Huram's letter; Mount Moriah (3:1, the first and only explicit link of the temple to Moriah); dimensions; the bronze altar (4:1, missing from Kings).
- **Ch. 5:** the ark brought in; singers and trumpets "as one"; the cloud.
- **Ch. 6:** Solomon's prayer (compare 1-kings-008; note the ending with Psalm 132:8–10 instead of Exodus).
- **Ch. 7:** fire from heaven; "if my people... shall humble themselves" (7:14).
- **Ch. 8:** Solomon's works; Pharaoh's daughter moved "because the places are holy."
- **Ch. 9:** the queen of Sheba; Solomon's death (no apostasy).
- **Ch. 10:** the division (all Israel; "to your tents").
- **Ch. 11:** Rehoboam's fortresses; priests and Levites come south.
- **Ch. 12:** Shishak; "that they may know my service, and the service of the kingdoms" (12:8).
- **Ch. 13:** Abijah's speech on Mount Zemaraim; "a covenant of salt" (13:5).
- **Chs. 14–16:** Asa: Zerah the Ethiopian; Azariah's prophecy ("the LORD is with you, while ye be with him"); the covenant; Hanani rebukes the Syrian alliance; Asa's foot disease and physicians (16:12).
- **Chs. 17–20:** Jehoshaphat: teaching Levites; alliance with Ahab (ch. 18 = 1 Kings 22); judges appointed (19:5–11); the singers lead the army (20:21–22); "believe his prophets."
- **Ch. 21:** Jehoram; Elijah's letter (21:12–15, the only time Elijah writes).
- **Chs. 22–23:** Ahaziah; Athaliah; Jehoiada's covenant.
- **Ch. 24:** Joash; the chest; Zechariah son of Jehoiada stoned (Matthew 23:35).
- **Ch. 25:** Amaziah; Edomite gods.
- **Ch. 26:** Uzziah's engineering; pride; leprosy for burning incense.
- **Ch. 27:** Jotham.
- **Ch. 28:** Ahaz; Oded the prophet and the return of captives from Samaria (cf. Luke 10:30–37, the Good Samaritan, often linked).
- **Chs. 29–31:** Hezekiah cleanses the temple; the great Passover in the second month; letters to Israel; tithes heaped up.
- **Ch. 32:** Sennacherib (compare 2-kings-018/019 and isaiah-037; keep to Chronicles' changes); the tunnel; Hezekiah's pride.
- **Ch. 33:** Manasseh taken to Babylon in hooks, repents, restored; Amon.
- **Chs. 34–35:** Josiah's reform (begins at 16, before the book is found); the Passover; death at Megiddo and Jeremiah's lament (35:25).
- **Ch. 36:** Jehoahaz to Zedekiah; mocking the messengers; the land's sabbaths, seventy years; Cyrus's decree (the last words of the Hebrew Bible).
