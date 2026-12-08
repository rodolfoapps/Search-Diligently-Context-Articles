# Job addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Job. Where they differ, this file wins.

## Substitutions

- **Book:** Job. Output: `content/old-testament/job/job-NNN.json`, with `"book": "Job"`.
- **Outline:** `content/old-testament/job/_book-outline.json`; `unit.current` is one subsection id, except ch. 42 → `["whirlwind", "epilogue"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `2-chronicles-033.json`, `1-kings-019.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Job ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Job 1:1"`.
- **Verse numbering:** Verified offsets (use KJV numbering; note them in `review.checks`):
  - KJV 41:1–8 = Hebrew 40:25–32; KJV 41:9–34 = Hebrew 41:1–26
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/job-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **Poetry:** chs. 3–42:6 are poetry with prose frames (1–2; 42:7–17). Structure tabs should reflect the speech cycles and the poetic parallelism.
- **Translation:** Job has the most difficult Hebrew in the Bible and many rare words; where the KJV is uncertain, say so honestly.
- **The Satan (1–2):** in Hebrew *ha-satan*, "the adversary," with the article. Present readings fairly.
- **Restoration doctrine on suffering:** see below; state plainly without overreaching.

## Don't repeat a parallel another chapter already uses

Before you make any ancient parallel, scholar's thesis or Traditions source a chapter's main point, search the whole content tree:

```
grep -ril "qeiyafa" content/old-testament/
```

If a finished chapter already makes **the same point** with it, pick something else. Using the same source for a **different, chapter-specific fact** is fine; say what is new. Check again just before you finish, because other writers (the Ezra, Nehemiah, Esther, Job and Proverbs writers) work at the same time. List clashes in `review.checks` and your report.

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
- Author: "Not named in the text. The Talmud records the view that Moses wrote it, alongside others; many scholars date its composition to the 6th–4th century BC."
- Date written: "Unknown. Its setting is patriarchal and outside Israel (Uz); scholarly dates for its writing range from the 7th to the 4th century BC."
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Job (verify each with showv.py and the Latter-day Saint edition's footnotes)

- **D&C 121:10** ("thou art not yet as Job") and D&C 122:5–9 (Joseph Smith in Liberty Jail): direct links; decide which chapter carries which (e.g. ch. 1–2 for 121:10; chs. 16–19 or 23 for 122).
- **"I know that my redeemer liveth" (19:25–26):** check footnotes; Restoration teaching on resurrection (Alma 11:42–45; Alma 40); the hymn is not scripture.
- **"When the morning stars sang together, and all the sons of God shouted for joy" (38:4–7):** D&C 128:23 quotes it; Abraham 3:22–26 and D&C 138:53–56 on the premortal existence. Home chapter: 38.
- **"If a man die, shall he live again?" (14:14):** Alma 40; check footnotes.
- **Satan's role (1–2):** Moses 4:1–4; D&C 29:36–40 as labelled links; state the Church's teaching plainly.
- **JST Job:** check footnotes; quote exactly.

## Good sources for Job Traditions (verify each)

- **Jewish:** Talmud Bava Batra 14b–16b (Job's authorship and date; the opinion that Job never existed but was a parable; Job among the gentile prophets); the *Testament of Job*; the Qumran Targum of Job (11QtgJob); Aristeas the Exegete (in Eusebius); the Septuagint's longer ending (42:17b–e, Job = Jobab of Edom); Rashi; Ibn Ezra; Saadia Gaon; Maimonides, *Guide* 3.22–23 (check `2-chronicles-024`'s use of the *Guide*).
- **Early Christian:** James 5:11; 1 Clement 17; Gregory the Great, *Moralia in Job* (the 1844–50 Oxford translation is public domain; quote from it); Chrysostom's commentary on Job; Origen; Augustine; Jerome (Vulgate of 19:25–26).
- **Background and archaeology (Hermeneutics):** *Ludlul bel nemeqi* (the 'Babylonian Job'); the *Babylonian Theodicy*; the Sumerian 'Man and his God'; the Egyptian *Dispute between a Man and his Ba*; Ugaritic Lotan/Leviathan and Yam (check `judges-`, `1-kings-018` for Baal uses); Mesopotamian astronomy (Pleiades, Orion, 9:9; 38:31); ostrich, behemoth (hippopotamus?), leviathan (crocodile?) - present readings fairly.

## Chapter notes, to be verified before use

- **Chs. 1–2:** Uz; the heavenly court; the two tests; "the LORD gave, and the LORD hath taken away"; the friends' seven days of silence.
- **Ch. 3:** Job curses his day.
- **Chs. 4–14 (round one):** Eliphaz's night vision (4:12–21); Bildad; Zophar; Job's "though he slay me, yet will I trust in him" (13:15, with the Hebrew ketiv/qere issue); 14:14.
- **Chs. 15–21 (round two):** "miserable comforters" (16:2); "my witness is in heaven" (16:19); 19:25–26; the prosperity of the wicked (21).
- **Chs. 22–27 (round three):** the cycle breaks down (Bildad's short speech, Zophar missing; scholars rearrange); Job's oath of innocence (27).
- **Ch. 28:** the wisdom poem; "the fear of the Lord, that is wisdom."
- **Chs. 29–31:** Job's past honour, present shame, and oath of clearance (31, a list of sins he denies; compare Egyptian Book of the Dead 125).
- **Chs. 32–37:** Elihu, the young speaker absent from prologue and epilogue.
- **Chs. 38–41:** the LORD from the whirlwind; creation; the animals; behemoth; leviathan.
- **Ch. 42:** "I abhor myself, and repent in dust and ashes" (translation debated); the friends rebuked; Job's fortunes doubled; his daughters named and given inheritance.
