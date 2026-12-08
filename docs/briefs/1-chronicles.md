# 1 Chronicles addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for 1 Chronicles. Where they differ, this file wins.

## Substitutions

- **Book:** 1 Chronicles. Output: `content/old-testament/1-chronicles/1-chronicles-NNN.json`, with `"book": "1 Chronicles"`.
- **Outline:** `content/old-testament/1-chronicles/_book-outline.json`. `unit.current` is one subsection id, except ch. 4 → `["judah", "simeon-east"]` and ch. 22 → `["census", "temple-charge"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; for lists skim `numbers-026.json` and `joshua-015.json`; for narrative skim `2-samuel-006.json`.
- **Hebrew:** `python3 -I scripts/tools/heb.py --book 1Chr ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "1 Chronicles 6:1"`.
- **Verse offsets** (verified). Use KJV numbering in the text; note offsets in `review.checks`:
  - KJV 6:1–15 = Hebrew 5:27–41; KJV 6:16–81 = Hebrew 6:1–66
  - KJV 12:4 = Hebrew 12:4–5 (from "and Jeremiah" is Hebrew 12:5); KJV 12:5–40 = Hebrew 12:6–41
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/1chr-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.

## The key rule for Chronicles: don't retell Samuel, read the Chronicler

Much of 1 Chronicles 10–21 repeats 1–2 Samuel almost word for word, and those chapters are **already written** (`content/old-testament/1-samuel/1-samuel-031.json`, `content/old-testament/2-samuel/2-samuel-*.json`). For every parallel chapter:
- **Read the matching Samuel chapter file first** (Historical Context "Parallel accounts" bullets there already list many differences).
- **Do not repeat** its background, archaeology, or Traditions points.
- **Focus on what Chronicles does differently and why:** what it adds (Levites, singers, the ark procession's music, David's temple preparations), what it leaves out (Bathsheba, Absalom, Michal's barrenness reason, the Saul-David conflict), and how it reshapes (21:1 Satan; numbers; the Philistine idols burned). That is the Chronicler's theology: worship, the temple, "all Israel," seeking the LORD, immediate retribution.
- Where Samuel's writer already compared the two accounts, take a different angle or go deeper; say so in `review.checks`.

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
- Author: "Not named in the text. The Talmud credits Ezra; many scholars see a single author or school (the 'Chronicler') writing in the Persian period, using Samuel, Kings, and other sources."
- Date written: "Unknown. Its genealogies run past the return from exile (3:17–24; 9:1–34), so it is later than 539 BC; most scholars place it in the 4th century BC."
- In Hebrew Bibles 1 and 2 Chronicles are one book, the last in the Jewish canon; the Septuagint calls it *Paraleipomena*, "things left out." Say so once, in ch. 1. Verify Bava Batra 15a.

## Restoration material that may bear on 1 Chronicles (verify each)

- **Genealogies and records (1–9):** D&C 128:24 ("a book containing the records of our dead"); D&C 85:3–5, 9 ("the book of the law of God"; names not found written); 1 Nephi 5:14–16 (Lehi's genealogy on the brass plates). Use where they genuinely fit; label thematic links.
- **The birthright given to Joseph (5:1–2):** Jeremiah 31:9 ("Ephraim is my firstborn"); D&C 133:34 (the blessing of Ephraim); 2 Nephi 3 (Joseph's seed); Ether 13:7–8. State the Church's teaching on Ephraim's birthright plainly.
- **Levites and priesthood (6, 23–26):** D&C 84 and 107 have been used many times (Numbers, Leviticus); find a new point or a footnoted text.
- **Lost records (29:29: "the book of Samuel the seer, ... Nathan the prophet, ... Gad the seer"):** the Bible Dictionary "Lost books"; 1 Nephi 19:10 (Zenock, Neum, Zenos) as a labelled thematic link.
- **David's doxology (29:10–13):** "thine is the greatness... the kingdom" behind Matthew 6:13 and 3 Nephi 13:13; verify.
- **JST 1 Chronicles:** check footnotes; e.g. 21:15 (JST changes "repented"?), quote exactly.

## Good sources for 1 Chronicles Traditions (verify each)

- **Jewish:** Talmud (Bava Batra 15a, Ezra wrote Chronicles; Megillah 13a, "the book of Chronicles was given only for interpretation"; Sanhedrin 101b?; Temurah 16a, Jabez = Othniel); Leviticus Rabbah 1:3 (the names in 4:18 as names of Moses); Targum to Chronicles; Rashi (attributed) and Radak on Chronicles; Josephus where he follows Chronicles (Antiquities 7 for David's temple preparations).
- **Early Christian:** Matthew 1 and Luke 3 (genealogies); Jerome, Letter 53 (Chronicles as "an epitome of the Old Testament") and his preface to Chronicles; Augustine; Theodoret, *Questions on Chronicles*; Pseudo-Jerome's *Questions on Chronicles*.
- **Background (Hermeneutics):** king lists and genealogies in the ancient Near East (Sumerian King List, Assyrian King List); the Persian-period setting; how the Chronicler used Samuel–Kings (often from a Hebrew text close to 4QSam-a; verify); the Levitical singers and the Psalms headings (Asaph, Heman, Ethan/Jeduthun).

## Chapter notes, to be verified before use

- **Ch. 1:** Adam to Abraham to Esau's line, compressed from Genesis (check genesis-005, -010, -011, -036 to avoid repeating).
- **Ch. 2:** Judah; Achar the troubler (2:7; Joshua 7); Caleb's line.
- **Ch. 3:** David's sons; the kings of Judah; the post-exilic line to Elioenai (dating evidence).
- **Ch. 4:** the prayer of Jabez (4:9–10); Simeon.
- **Ch. 5:** Reuben's birthright to Joseph; the eastern tribes; the Hagrite war; exile by Pul and Tilgath-pilneser (5:26).
- **Ch. 6:** high priests to the exile; the singers Heman, Asaph, Ethan; Levitical cities (compare joshua-021).
- **Chs. 7–8:** the northern tribes; Benjamin; Saul's line; Eshbaal and Merib-baal name forms (2-samuel chapters already discuss "bosheth"; add only what is new).
- **Ch. 9:** those who returned; gatekeepers and their duties.
- **Ch. 10:** Saul's death, and the Chronicler's verdict (10:13–14).
- **Chs. 11–12:** David anointed by "all Israel"; Jerusalem; the mighty men; supporters at Ziklag and Hebron.
- **Ch. 13:** the first attempt to move the ark; Uzza.
- **Ch. 14:** Hiram; David's sons; Philistine idols burned (14:12 vs 2 Samuel 5:21).
- **Ch. 15:** Levites carry the ark properly; singers and instruments; Michal (one verse).
- **Ch. 16:** the psalm (Psalms 105:1–15; 96; 106:1, 47–48); ministers before the ark and at Gibeon.
- **Ch. 17:** Nathan's oracle (compare 2-samuel-007; "I will settle him in mine house and in my kingdom," 17:14).
- **Chs. 18–20:** wars; no Bathsheba; Elhanan and "Lahmi the brother of Goliath" (20:5 vs 2 Samuel 21:19).
- **Ch. 21:** the census: "Satan" (21:1); 600 shekels of gold (vs 50 of silver); fire from heaven; the site of the temple (22:1).
- **Ch. 22:** David gathers materials; "a man of rest"; "thou hast shed blood abundantly" (22:8).
- **Chs. 23–26:** Levitical divisions; 24 priestly courses (Abijah's course, Luke 1:5); singers who "prophesy" with instruments (25:1); gatekeepers.
- **Ch. 27:** army divisions and officers.
- **Ch. 28:** David's charge; the pattern (*tabnit*) "by the Spirit" (28:12, 19; cf. Exodus 25:9, 40).
- **Ch. 29:** freewill offerings; David's prayer ("all things come of thee"); Solomon anointed; David's death; the lost books of Samuel, Nathan, Gad.
