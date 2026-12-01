# 2 Samuel addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for 2 Samuel. Where they differ, this file wins.

## Substitutions

- **Book:** 2 Samuel. Output: `content/old-testament/2-samuel/2-samuel-NNN.json`, with `"book": "2 Samuel"`.
- **Outline:** `content/old-testament/2-samuel/_book-outline.json`. Every chapter falls inside one subsection, so `unit.current` is one id. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim `1-samuel-017.json` and `1-samuel-028.json`, the closest house style.
- **Hebrew:** `python3 -I scripts/tools/heb.py --book 2Sam ...`. The tool now counts each ketiv/qere pair once (as the qere). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "2 Samuel 18:33"`.
- **Verse offsets** (verified). Use KJV numbering in the text; note offsets in `review.checks`:
  - KJV 18:33 = Hebrew 19:1; KJV 19:1–43 = Hebrew 19:2–44
- **Parallel accounts:** much of 2 Samuel is retold in 1 Chronicles 11–21 (and ch. 22 is Psalm 18). Use the "Parallel accounts" Historical Context label where it applies, and note real differences between the accounts (e.g. 24:1 versus 1 Chronicles 21:1; 21:19 versus 1 Chronicles 20:5; 8:4 versus 1 Chronicles 18:4). Those Chronicles and Psalms chapters are not written yet, so you own these comparisons.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/2sam-<your-chapters>/`. Never overwrite another writer's files.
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
- **Restoration positions** follow the Church's official teaching as published, stated plainly. If no Restoration scripture or Church footnote speaks to a chapter, leave the group out rather than stretch. Label thematic links as such; prefer direct quotations, allusions, JST changes and the Church's own footnote cross-references.
- **Quoting:** quote only pre-1929 public-domain translations; paraphrase modern ones.
- **Citations in this brief are leads, not facts.** Check each before using it; earlier briefs had wrong leads.
- **Violence and hard passages** are stated plainly and briefly, without softening or sensationalizing.

## Historical Context

4–6 bullets. Use this exact wording unless a chapter has its own evidence:
- Author: "Not named in the text. The Talmud assigns the books of Samuel to Samuel, completed by Gad and Nathan (1 Chronicles 29:29); many scholars see it as part of a larger history compiled in the 7th–6th century BC from older sources, including a court history of David."
- Date written: "Unknown. Tradition places it soon after the events (10th century BC); many scholars date its final form to the 7th–6th century BC, drawing on older court and prophetic sources."
- In Hebrew Bibles 1 and 2 Samuel are one book; `1-samuel-001.json` already says so. Don't repeat it.

## The text of Samuel

As in 1 Samuel, 4QSam-a and the Septuagint often differ from the Masoretic text; handle real differences in Hermeneutics (e.g. 4QSam-a at 2 Samuel 24 and the angel's sword; Septuagint additions at 13:21, Amnon was his firstborn; the "Mephibosheth/Meribbaal" and "Ishbosheth/Eshbaal" name forms in Chronicles). Verify through reliable scholarly sources.

## Restoration material that may bear on 2 Samuel (verify each)

- **David and Uriah (11–12):** D&C 132:39 ("in none of these things did he sin against me save in the case of Uriah and his wife; and, therefore he hath fallen from his exaltation"). State it plainly as scripture. `1-samuel-025.json` already uses D&C 132:39 and Jacob 2:24 for David's wives; here use it for Uriah, a different point.
- **Joseph Smith on David's repentance:** Acts 2:29–34 (David's sepulchre, "not ascended") and Joseph Smith's teaching that a murderer like David could not obtain forgiveness but received a promise his soul would not be left in hell (discourse of 10 March 1844; verify wording on josephsmithpapers.org before quoting).
- **Uzzah (6:6–7):** D&C 85:8 ("put forth his hand to steady the ark of God"). Direct allusion; verify.
- **The Davidic covenant (7):** check the Church's footnotes; Isaiah 11:1 / D&C 113:1–6 (stem of Jesse); Jeremiah 23:5; Luke 1:32–33. JST changes in ch. 7 if footnoted.
- **Zion (5:7, first use for Jerusalem's stronghold):** Moses 7:18–19 and D&C 97:21 ("the pure in heart") as a labelled thematic link.
- **The census (24:1):** check whether the Church's footnote or JST changes the subject of "he moved David" (compare 1 Chronicles 21:1, "Satan stood up against Israel").
- **JST 2 Samuel:** check footnotes for any changes (e.g. 12:13, 24:1, 24:16).

## Good sources for 2 Samuel Traditions (verify each)

- **Jewish:** Josephus, *Antiquities* 7 (Whiston); Talmud (Shabbat 56a, "whoever says David sinned is mistaken," Uriah's divorce bill; Sanhedrin 107a, Bathsheba destined for David; Sanhedrin 21a and Avot 5:16, Amnon and Tamar; Berakhot 3b–4a, David's harp at midnight; Yoma 22b, the census; Makkot 11a, Ahithophel; Sotah 10b, Absalom's hair; Sukkah 53a–b, David and the deep); Mishnah Sanhedrin 2; Targum Jonathan; Rashi; Radak; Midrash Tehillim on Psalm 18 for ch. 22.
- **Early Christian:** Acts 2:29–34, 13:22, 34–36; Hebrews 1:5 (7:14); Luke 1:32–33; Romans 1:3; 2 Timothy 2:8; Revelation 22:16; Ambrose, *Apology of David*; Augustine, *City of God* 17.8–12 (Nathan's prophecy); Gregory the Great, *Pastoral Rule* 3.2 (Nathan's parable as a model of rebuke; verify); Origen; Chrysostom on David and Shimei.
- **Archaeology and background (Hermeneutics):** the Tel Dan stele ("house of David"); the possible "bt dwd" on the Mesha stele (debated); the City of David's Stepped Stone Structure and Large Stone Structure (Eilat Mazar's claim and its critics); Warren's Shaft and the *tsinnor* (5:8); Hiram of Tyre; the Ammonite crown and Rabbah (Amman Citadel); Hittite and foreign mercenaries (Uriah the Hittite, Ittai of Gath, the Cherethites and Pelethites); Araunah's Hurrian name; Gibeon's pool (2:13; check `joshua-009.json` first).

## Chapter notes, to be verified before use

- **Ch. 1:** the Amalekite's story versus 1 Samuel 31; "How are the mighty fallen"; the Book of Jasher (Joshua 10 already discussed it; add only what is new).
- **Ch. 2:** David king at Hebron; Ish-bosheth; the contest at the pool of Gibeon; Asahel.
- **Ch. 3:** Abner defects; Joab kills Abner; David's lament.
- **Ch. 4:** Ish-bosheth murdered; Mephibosheth's lameness introduced.
- **Ch. 5:** king over all Israel; Jebus taken; "the stronghold of Zion"; Hiram; Philistines at Baal-perazim.
- **Ch. 6:** the ark to Jerusalem; Uzzah; David dances; Michal.
- **Ch. 7:** "I will build thee an house"; the eternal throne; David's prayer.
- **Ch. 8:** David's wars; his officers; Cherethites and Pelethites.
- **Ch. 9:** kindness (*hesed*) to Mephibosheth.
- **Ch. 10:** Hanun shames David's envoys; the Ammonite-Aramean war.
- **Ch. 11:** "at the time when kings go forth to battle"; Bathsheba; Uriah's refusal; the murder by letter.
- **Ch. 12:** Nathan's parable; "Thou art the man"; the child's death; Solomon/Jedidiah; Rabbah taken.
- **Ch. 13:** Amnon and Tamar; Absalom's revenge. Handle plainly and briefly.
- **Ch. 14:** the wise woman of Tekoa; Absalom's return.
- **Ch. 15:** Absalom steals hearts; David flees over the Kidron and up Olivet (cf. John 18:1); Ittai's loyalty; Hushai.
- **Ch. 16:** Ziba; Shimei curses; Ahithophel's counsel.
- **Ch. 17:** Hushai defeats Ahithophel's counsel; Ahithophel hangs himself (cf. Judas, Matthew 27:5).
- **Ch. 18:** Absalom's hair caught; Joab kills him; "O my son Absalom" (KJV 18:33).
- **Ch. 19:** David's grief and return; Shimei pardoned; Mephibosheth; Barzillai; Judah and Israel quarrel.
- **Ch. 20:** Sheba son of Bichri; Joab kills Amasa; the wise woman of Abel.
- **Ch. 21:** the Gibeonites and Saul's sons; Rizpah; the giants (21:19 Elhanan and Goliath versus 1 Chronicles 20:5).
- **Ch. 22:** David's song = Psalm 18; differences between the two.
- **Ch. 23:** "the last words of David"; the mighty men; the water from Bethlehem's well; Uriah in the list (23:39).
- **Ch. 24:** the census; Gad; the plague; Araunah's threshing floor bought (the future temple site, 2 Chronicles 3:1).
