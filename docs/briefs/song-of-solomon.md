# Song of Solomon addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Song of Solomon. Where they differ, this file wins.

## Substitutions

- **Book:** Song of Solomon. Output: `content/old-testament/song-of-solomon/song-of-solomon-NNN.json`, with `"book": "Song of Solomon"`.
- **Outline:** `content/old-testament/song-of-solomon/_book-outline.json`; `unit.current` is one subsection id, except ch. 2 → `["longing", "spring"]`, ch. 3 → `["spring", "wedding"]`, ch. 5 → `["wedding", "second-search"]`, ch. 6 → `["second-search", "praise"]`, ch. 8 → `["praise", "seal"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `proverbs-008.json`, `job-038.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Song ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Solomon's Song 1:1"`.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/song-of-solomon-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **All Bible references and verse numbers in the JSON follow the KJV.**
- **Hebrew numbering:** KJV 6:13 = Hebrew 7:1; KJV 7:1–13 = Hebrew 7:2–14. Otherwise the same.
- **Speakers:** the Hebrew marks gender, so who speaks can often be known; say so in the Breakdown ("the woman:", "the man:", "the daughters of Jerusalem:"), and note where it is disputed.
- **Plain treatment:** it is love poetry between a man and a woman; state that plainly and modestly, without explicit description, then give the allegorical readings as Traditions. Restoration group as above.

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole content tree:

```
grep -ril "qeiyafa" content/old-testament/
```

If a finished chapter already makes **the same point** with it, pick something else. Using the same source for a **different, chapter-specific fact** is fine; say what is new. Check again just before you finish, because other writers (the Ecclesiastes, Song of Solomon and Psalms writers) work at the same time. List clashes in `review.checks` and your report.

## House decisions

- **Archaeology and ancient Near Eastern background** go in Hermeneutics, not Traditions. Traditions is for how ancient and Restoration readers interpreted the chapter.
- **Sources:** no Qur'an or Islamic sources. Every Traditions entry must actually discuss this chapter's material. If you can't verify something, drop it.
- **Restoration positions:** follow docs/WRITING_RULES.md (“Latter-day Saint readings are one tradition among others”). Report them accurately and plainly as Latter-day Saint readings; never “the Church teaches.” If no Restoration scripture or Latter-day Saint edition footnote speaks to a chapter, leave the group out rather than stretch.
- **Quoting:** quote only pre-1929 public-domain translations; paraphrase modern ones.
- **Citations in this brief are leads, not facts.** Check each before using it; earlier briefs had wrong leads.
- **Violence and hard passages** are stated plainly and briefly, without softening or sensationalizing.

- **Later commentators** (medieval and later Jewish commentators, later Church Fathers) are allowed where earlier sources are thin; give each its date.

## Historical Context

4–6 bullets (45 words max each). Use this exact wording unless a chapter has its own evidence:
- Author: "The title names Solomon (1:1), though the Hebrew *lishlomoh* can mean “by,” “for” or “about” Solomon. The Talmud credits Hezekiah and his company with writing it down; scholars' dates range from Solomon's time to the Persian period."
- Date written: "Unknown. Tradition places it in Solomon's reign (10th century BC); its language, including a Persian loanword (*pardes*, 4:13), leads many scholars to a later date."
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Song of Solomon (verify each with showv.py and the Latter-day Saint edition's footnotes)

- **Joseph Smith Translation:** the JST manuscript notes that "The Songs of Solomon are not inspired writings." The Church prints this in the Song 1 chapter footnote and the Bible Dictionary ("Song of Solomon"), not in the JST appendix. State it plainly in every chapter's Restoration group (one short entry per chapter, worded freshly for that chapter's content; quote the JST note in ch. 1 only and refer back to it afterward). Verify the exact wording and where the Church publishes it.
- Check each chapter's Church footnotes for anything else; there will be little. Do not add allegorical Restoration readings the Church does not publish.

## Good sources for Song of Solomon Traditions (verify each)

- **Jewish:** Rabbi Akiva in Mishnah Yadayim 3:5 ("all the Writings are holy, but the Song of Songs is the holy of holies"); Tosefta Sanhedrin 12:10 (singing it at banquets); Targum to the Song (Israel's history from Exodus to the Messiah); Song of Songs Rabbah; Rashi's allegory; Ibn Ezra; the Passover reading custom (check date).
- **Early Christian:** Origen's *Commentary* and *Homilies on the Song* (Christ and the Church/soul; prologue on who should read it); Hippolytus's fragmentary commentary (the earliest Christian one; check proverbs files that use Hippolytus); Gregory of Nyssa's *Homilies*; Bernard of Clairvaux's *Sermons* (12th century); Theodore of Mopsuestia read it literally and was condemned at Constantinople 553 (verify).
- **Background (Hermeneutics):** Egyptian love songs (Papyrus Harris 500, Chester Beatty I) with "my sister" for the beloved; the Sumerian Inanna–Dumuzi songs; the *wasf* (descriptive song) form; geography (Tirzah, Lebanon, En-gedi, Heshbon's pools); spices and trade.
