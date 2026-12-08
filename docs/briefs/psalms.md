# Psalms addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Psalms. Where they differ, this file wins.

## Substitutions

- **Book:** Psalms. Output: `content/old-testament/psalms/psalms-NNN.json`, with `"book": "Psalms"`.
- **Outline:** `content/old-testament/psalms/_book-outline.json`; `unit.current` is one subsection id. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `proverbs-008.json`, `job-038.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Ps ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Psalms 1:1"`.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/psalms-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **All Bible references and verse numbers in the JSON follow the KJV.**
- **Hebrew numbering:** In Hebrew, a psalm's superscription is verse 1 (sometimes vv. 1–2, e.g. Ps 51, 52, 54, 60), so Hebrew verse numbers run one or two ahead of the KJV in titled psalms. KJV and Hebrew psalm numbers are the same. Use KJV verse numbers in the JSON; note the offset in `review.checks`.
- **One psalm per file; psalms are short.** Overview 90–160 words still; the Breakdown is by stanza (3–6 rows; the validator requires at least 5 rows for chapters of 10+ verses). Structure: real chiasms, acrostics (9–10, 25, 34, 37), refrains (42–43, 46), parallelism — name them only where they're there.
- **Unit tab:** each psalm sits in one subsection; the unit notes should place the psalm in its collection (e.g. the 15–24 group, the Korah psalms).
- **Traditions length:** psalms are short; 700–1100 words of Traditions is still required. Don't pad; use real reception.
- **Avoid repeating yourselves:** many Psalms writers work in parallel. The same commentator (Augustine, Rashi, Radak, Midrash Tehillim) will recur — that's fine, but each entry must discuss its own psalm. Don't repeat a background parallel.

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
- Author: one bullet per psalm, from its own superscription: e.g. "The superscription names David (“A Psalm of David”). The Hebrew *ledawid* can mean “by,” “for” or “of” David." For psalms without a title: "No superscription; untitled psalms in Book One are often read with the psalm before them." Adapt the wording; don't invent authors.
- Date written: give the setting the title claims (e.g. 3: Absalom's revolt, 2 Sam 15–18) and, briefly, the scholarly range; for psalms with no clue, say "Unknown." 
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Psalms (verify each with showv.py and the Latter-day Saint edition's footnotes)

- **Messianic psalms the New Testament and Church cite:** Ps 2 (Acts 4:25–27; 13:33; Hebrews 1:5), 8 (Hebrews 2:6–9), 16 (Acts 2:25–31), 22 (Matthew 27:46; the Latter-day Saint edition's footnotes), 24 (temple entry; D&C 133 and temple teaching if footnoted), 40 (Hebrews 10:5–7), 45 (Hebrews 1:8–9), 69 (John 2:17; Romans 15:3). State these as the Church and the New Testament read them.
- **JST changes:** the JST revises several psalms (e.g. Ps 11, 14, 24); check the Latter-day Saint edition's JST footnotes and appendix for each psalm and quote changes accurately.
- **Book of Mormon/D&C quotations and echoes:** e.g. Ps 24:3–4 and Alma 5:19; Ps 51:17 and 3 Nephi 9:20 / 2 Nephi 2:7 ("broken heart and contrite spirit"); Ps 82:6 ("Ye are gods"; John 10:34; D&C 76:58 if footnoted); Ps 90 ("A Prayer of Moses"); Ps 110 (Melchizedek; Hebrews 5–7; Alma 13:14–19; JST Genesis 14:25–40; D&C 107:2–4); Ps 118:22 (the rejected stone; Matthew 21:42; Jacob 4:15–17); Ps 22 and 69 at the crucifixion; Ps 119 (the law); Ps 137; Ps 139. Verify every lead.
- **Psalms 96, 105, 106:** 1 Chronicles 16:8–36 quotes them; read `1-chronicles-016.json` first and cover only what is new.
- **Psalm 18 = 2 Samuel 22:** read `2-samuel-022.json` first and cover only what is new to the psalm. **Psalm 53 ≈ Psalm 14; Psalm 70 ≈ Psalm 40:13–17; Psalm 60:5–12 and 57:7–11 ≈ 108:** coordinate and don't repeat.

## Good sources for Psalms Traditions (verify each)

- **Jewish:** Talmud Berakhot 9b–10a (Ps 1–2 as one psalm; David's 103 "Hallelujahs"), Bava Batra 14b–15a (ten elders behind Psalms); Midrash Tehillim; Rashi; Ibn Ezra; Radak (David Kimhi, the great medieval Psalms commentator); liturgical use (e.g. Ps 30 at Hanukkah, Ps 92 on the Sabbath per the Mishnah Tamid 7:4 day-psalms; check each).
- **Early Christian:** New Testament quotations (the most-quoted Old Testament book); Augustine's *Expositions of the Psalms* (*Enarrationes*); Athanasius's *Letter to Marcellinus*; Hilary of Poitiers; Cassiodorus; Theodore/Diodore (Antiochene literal readings); the Septuagint's different numbering (LXX Ps 9–10 joined; LXX numbers run one behind from 10 to 147) — always cite Hebrew/KJV numbers.
- **Background (Hermeneutics):** Ugaritic parallels (Ps 29 and Baal's thunder — check content/ first); the Egyptian *Hymn to the Aten* and Ps 104; Dead Sea Psalms scrolls (11QPsa); the Ketef Hinnom amulets (Num 6, used in numbers-006 — check); musical terms (*selah*, *maskil*, *miktam*, "upon Gittith") — explain once per term where it first appears and refer back.
