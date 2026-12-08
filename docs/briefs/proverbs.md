# Proverbs addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Proverbs. Where they differ, this file wins.

## Substitutions

- **Book:** Proverbs. Output: `content/old-testament/proverbs/proverbs-NNN.json`, with `"book": "Proverbs"`.
- **Outline:** `content/old-testament/proverbs/_book-outline.json`; `unit.current` is one subsection id, except ch. 22 → `["solomon", "the-wise"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `2-chronicles-033.json`, `1-kings-019.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Prov ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Proverbs 1:1"`.
- **Verse numbering:** Hebrew and KJV number Proverbs the same throughout; note it in `review.checks`.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/proverbs-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **Collections, not narrative:** chs. 10–29 are mostly independent two-line sayings. For those chapters the Breakdown should group verses by theme or by catchword clusters where scholars identify them, and the Overview should name what stands out in that chapter's selection (a recurring theme, a famous saying, a cluster). Don't pretend to a plot.
- **Structure:** look for real patterns (antithetic parallelism in 10–15, numerical sayings in 30, the acrostic of 31:10–31); use `sequence` honestly where there is none.
- **Avoid repeating yourselves:** the five Proverbs writers work in parallel; before using a parallel (Amenemope, Ptahhotep, Ahiqar, Sirach), search the Proverbs folder and other chapters.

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
- Author: "The book names Solomon (1:1; 10:1; 25:1), “the wise” (22:17; 24:23), Agur (30:1), and Lemuel (31:1). The Talmud credits Hezekiah and his company with writing it down (cf. 25:1)."
- Date written: "Unknown. Its collections range from Solomon (10th century BC) to Hezekiah's scribes (about 700 BC); many scholars date the final editing to the Persian period."
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Proverbs (verify each with showv.py and the Latter-day Saint edition's footnotes)

- **Wisdom (8):** Church teaching identifies Jesus Christ as Jehovah of the Old Testament; check footnotes to Proverbs 8:22–31 and state only what the Church publishes; D&C 93:29 (intelligence "was not created or made") and Abraham 3 as labelled links if footnoted.
- **"Trust in the LORD with all thine heart" (3:5–6):** check footnotes; Alma 37:36–37 as a labelled link.
- **Chastening (3:11–12):** Hebrews 12:5–6 (early Christian); D&C 95:1 and 101:4–5 ("whom I love I also chasten").
- **"Where there is no vision, the people perish" (29:18):** check footnotes; note the Hebrew sense (*chazon*, prophetic revelation).
- **"Train up a child" (22:6):** D&C 68:25–28; Mosiah 4:14–15.
- **Wine (20:1; 23:29–35):** D&C 89 as a labelled thematic link.
- **The woman of strength (31:10–31):** check footnotes; Church publications on women only if footnoted.

## Good sources for Proverbs Traditions (verify each)

- **Jewish:** Talmud Bava Batra 15a (Hezekiah's company), Shabbat 30b (the sages' doubt over Proverbs' contradictions, 26:4–5), Berakhot 57b; Sirach and the Wisdom of Solomon (as later Jewish wisdom); Philo on Wisdom (*sophia*); Midrash Mishle; Rashi; Ibn Ezra; Ralbag; Saadia.
- **Early Christian:** New Testament quotations: Romans 12:20 (25:21–22); Hebrews 12:5–6 (3:11–12); James 4:6 and 1 Peter 5:5 (3:34 LXX); 1 Peter 4:8 (10:12) and 4:18 (11:31 LXX); 2 Peter 2:22 (26:11); the Arian controversy over 8:22 ('the LORD possessed/created me'; Athanasius, *Against the Arians* 2); Basil, *Homily on the Beginning of Proverbs*; Origen; Augustine.
- **Background and archaeology (Hermeneutics):** the Egyptian *Instruction of Amenemope* and its close match with 22:17–24:22 (the 'thirty sayings', 22:20) - this is its home section; the *Instruction of Ptahhotep*; the Aramaic *Words of Ahiqar* (Elephantine); Mesopotamian proverb collections; Egyptian Ma'at and the scales of the heart (16:2; 21:2; 24:12); Massa as a north-Arabian tribe (30:1; 31:1).

## Chapter notes, to be verified before use

- **Ch. 1:** the purpose (1:2–6); "the fear of the LORD is the beginning of knowledge"; Wisdom cries in the streets.
- **Chs. 2–7:** the father's lectures; the strange woman; 3:5–6; 4:7; 6:6 (the ant); 6:16–19 (seven abominations).
- **Ch. 8:** Wisdom's speech; 8:22–31 (beside the LORD at creation).
- **Ch. 9:** the two banquets of Wisdom and Folly.
- **Chs. 10–15:** antithetic pairs (righteous/wicked, wise/fool, diligent/sluggard).
- **Chs. 16–22:16:** the LORD's sovereignty (16:1–9); "pride goeth before destruction" (16:18); "a good name" (22:1); "train up a child" (22:6).
- **22:17–24:34:** the thirty sayings and Amenemope; 23:29–35 on wine; 24:23–34.
- **Chs. 25–29:** Hezekiah's collection; 25:21–22 (coals of fire); 26:4–5 (answer a fool / answer not a fool); 27:17 (iron sharpeneth iron); 29:18.
- **Ch. 30:** Agur: "give me neither poverty nor riches"; numerical sayings.
- **Ch. 31:** Lemuel's mother; the acrostic of the woman of strength (*eshet chayil*; check `ruth-003.json`, which uses the same phrase).
