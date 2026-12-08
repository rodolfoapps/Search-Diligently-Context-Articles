# 2 Kings addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for 2 Kings. Where they differ, this file wins.

## Substitutions

- **Book:** 2 Kings. Output: `content/old-testament/2-kings/2-kings-NNN.json`, with `"book": "2 Kings"`.
- **Outline:** `content/old-testament/2-kings/_book-outline.json`. `unit.current` is one subsection id, except ch. 6 → `["miracles", "aram"]` and ch. 23 → `["josiah", "jerusalem-falls"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim finished `1-kings-` chapters (e.g. 1-kings-017, 1-kings-022) for the closest house style.
- **Hebrew:** `python3 -I scripts/tools/heb.py --book 2Kgs ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "2 Kings 11:21"`.
- **Verse offsets** (verified). Use KJV numbering in the text; note offsets in `review.checks`:
  - KJV 11:21 = Hebrew 12:1; KJV 12:1–21 = Hebrew 12:2–22
- **Parallel accounts:** 2 Chronicles 21–36 retells much of 2 Kings (not yet written; you own the comparisons). **2 Kings 18:13–20:19 is nearly identical to Isaiah 36–39**, and `content/old-testament/isaiah/isaiah-037.json` is already written: read it and don't repeat its points (Sennacherib's prism, the Lachish reliefs, Adrammelech, etc.); add only what is new, and leave the rest of Isaiah 36, 38–39 for the Isaiah chapters if the point is Isaiah-specific. Jeremiah 52 parallels 2 Kings 24:18–25:30.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/2kgs-<your-chapters>/`. Never overwrite another writer's files.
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
- Author: "Not named in the text. The Talmud credits Jeremiah; many scholars see Kings as the last part of a larger history compiled in the 7th–6th century BC from older sources it names, such as 'the book of the chronicles of the kings of Judah.'"
- Date written: "Unknown. The last event falls in 561 BC (25:27), so the finished book is later than that; many scholars posit an earlier edition under Josiah (late 7th century BC)."
- `1-kings-001.json` already explains that Kings was one book; don't repeat it.
- **Dates of kings:** say whose chronology you follow (e.g. Thiele) and that others differ; anchor to fixed dates where possible (Qarqar 853, Jehu's tribute 841, Samaria 722, Sennacherib 701, Jerusalem 597 and 586/587).

## Restoration material that may bear on 2 Kings (verify each)

- **Elijah taken up (2):** D&C 110:13–16; the Bible Dictionary "Elijah" and "Translated beings"; D&C 133:54–55 if it fits. `1-kings-017/018/019` already use some Elijah material; check them and use a new point.
- **Naaman (5):** Luke 4:27; Church footnotes; any Book of Mormon link only if footnoted or labelled thematic.
- **"They that be with us are more" (6:16–17):** check footnotes.
- **The fall of Samaria and the ten tribes (17):** 2 Nephi 29:13; 3 Nephi 15:15–16:3, 17:4; D&C 110:11; Article of Faith 10. State the Church's teaching on the scattering and gathering plainly.
- **Josiah and the book of the law (22–23):** the brass plates contained "the five books of Moses" (1 Nephi 5:11); Lehi's contemporaries.
- **The last kings (24–25):** Lehi left "in the commencement of the first year of the reign of Zedekiah" (1 Nephi 1:4); Jeremiah in prison (1 Nephi 7:14); Mulek, son of Zedekiah, survived and came to the promised land (Omni 1:15; Mosiah 25:2; Helaman 6:10; 8:21), set against 25:7 ("slew the sons of Zedekiah before his eyes"). State the Book of Mormon account plainly.
- **JST 2 Kings:** check the Latter-day Saint edition's footnotes for changes; quote exactly.

## Good sources for 2 Kings Traditions (verify each)

- **Jewish:** Josephus, *Antiquities* 9–10 (Whiston); Sirach 48:1–25 and 49:1–7; *Lives of the Prophets* (Elisha, Isaiah, Jeremiah); Talmud (Sanhedrin 103b and Yevamot 49b on Manasseh and Isaiah; Sanhedrin 107b on Elisha and Gehazi; Sotah 47a on the bears; Bava Batra 15a; Megillah 14b on Huldah; Sanhedrin 104a on Hezekiah; Taanit 22b?); the Prayer of Manasseh; Targum; Rashi; Radak.
- **Early Christian:** Luke 4:25–27; Luke 9:54; Matthew 1:7–12; Hebrews 11:35, 37; 1 Peter? (check); the *Ascension of Isaiah* (Isaiah sawn asunder; early Christian additions); Ambrose; Augustine on Elijah's chariot; Ephrem; Jerome; Chrysostom on Naaman.
- **Archaeology and background (Hermeneutics):** the Mesha stele for ch. 3 (this is its home chapter; check earlier uses and make points not yet made); the Tel Dan stele (Hazael's claim to have killed Joram and Ahaziah, versus Jehu in ch. 9); the Black Obelisk of Shalmaneser III (Jehu's tribute, 841 BC); the Samaria ostraca; Tiglath-pileser III and Ahaz; Sargon II's annals on Samaria; the Siloam tunnel and inscription (20:20); Hezekiah's bulla and LMLK jars; the Babylonian Chronicle (597 BC); the Lachish letters; the Arad ostraca; Gedaliah's seal; Jehoiachin's ration tablets (25:27–30).

## Chapter notes, to be verified before use

- **Ch. 1:** Ahaziah inquires of Baal-zebub; fire on the captains (Luke 9:54).
- **Ch. 2:** the chariot of fire; the mantle; "a double portion"; healing the waters; the bears and the "little children" (translate *ne'arim* honestly).
- **Ch. 3:** the Moabite campaign; Mesha sacrifices his son; "great indignation against Israel."
- **Ch. 4:** the widow's oil; the Shunammite's son raised; the poisoned pot; the hundred fed.
- **Ch. 5:** Naaman; "Are not Abana and Pharpar"; Gehazi.
- **Ch. 6:** the axe head; horses and chariots of fire; the siege and cannibalism (state plainly).
- **Ch. 7:** the four lepers; the flight of the Arameans.
- **Ch. 8:** the Shunammite's land restored; Hazael; Jehoram and Ahaziah of Judah.
- **Chs. 9–10:** Jehu anointed; Joram, Jezebel, Ahab's house and Baal's worshippers killed; the Black Obelisk.
- **Ch. 11:** Athaliah; Joash hidden; the covenant.
- **Ch. 12:** Joash repairs the temple; the chest; Hazael bought off.
- **Ch. 13:** Jehoahaz, Joash; Elisha's arrows; the bones that revive a dead man.
- **Ch. 14:** Amaziah; "thou hast indeed smitten Edom"; Jeroboam II; Jonah son of Amittai (14:25).
- **Ch. 15:** Azariah/Uzziah the leper; Zechariah to Pekah; Tiglath-pileser ("Pul").
- **Ch. 16:** Ahaz; the Syro-Ephraimite war; the Damascus altar.
- **Ch. 17:** Samaria falls; why it fell; the Samaritans' origin.
- **Ch. 18:** Hezekiah; Nehushtan, the brass serpent destroyed (Numbers 21; check numbers-021); the Rabshakeh.
- **Ch. 19:** the prayer; Isaiah's answer; 185,000 slain (check isaiah-037 first).
- **Ch. 20:** Hezekiah's illness; the shadow on the dial; Babylon's envoys; the tunnel.
- **Ch. 21:** Manasseh; Amon.
- **Ch. 22:** the book of the law found; Huldah.
- **Ch. 23:** Josiah's reform; Passover; Megiddo and Necho; Jehoahaz, Jehoiakim.
- **Ch. 24:** Jehoiakim; Jehoiachin and the 597 deportation; Zedekiah appointed.
- **Ch. 25:** the siege; Zedekiah blinded; the temple burned; Gedaliah; Jehoiachin released.
