# Ecclesiastes addendum to the batch brief

Read `docs/BATCH_BRIEF.md` first and follow it, with these substitutions and additions for Ecclesiastes. Where they differ, this file wins.

## Substitutions

- **Book:** Ecclesiastes. Output: `content/old-testament/ecclesiastes/ecclesiastes-NNN.json`, with `"book": "Ecclesiastes"`.
- **Outline:** `content/old-testament/ecclesiastes/_book-outline.json`; `unit.current` is one subsection id, except ch. 1 → `["prologue", "experiment"]`, ch. 6 → `["counsel", "who-knows"]`, ch. 11 → `["no-one-knows", "youth-age"]`, ch. 12 → `["youth-age", "epilogue"]`. Do not edit the outline; report concerns instead.
- **Gold standard:** `content/old-testament/genesis/genesis-001.json`; skim two recent chapters for house style (e.g. `proverbs-008.json`, `job-038.json`).
- **Hebrew:** `python3 -I scripts/tools/heb.py --book Eccl ...` (counts each ketiv/qere pair once). **Do not run fetch_sources.sh.** KJV: `python3 scripts/tools/showv.py "Ecclesiastes 1:1"`.
- **Helpers:** `/tmp/claude-0/-home-user-Search-Diligently-Context-Articles/fc021819-ed5e-5bed-8976-421853f6c71a/scratchpad/ecclesiastes-<your-chapters>/`. Never overwrite another writer's files.
- **Commits:** the orchestrator may commit your files mid-work as WIP. Don't commit yourself.
- **All Bible references and verse numbers in the JSON follow the KJV.**
- **Hebrew numbering:** KJV 5:1 = Hebrew 4:17; KJV 5:2–20 = Hebrew 5:1–19. Otherwise the same. Note it in `review.checks` where relevant.
- **Tone:** Ecclesiastes questions; present its doubts honestly, then the book's own frame (the epilogue). Don't harmonize too early.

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
- Author: "The book names “the Preacher” (Qoheleth), “the son of David, king in Jerusalem” (1:1, 12). The Talmud credits Hezekiah and his company with writing it down; most scholars date its composition to the 5th–3rd century BC."
- Date written: "Unknown. Jewish and Christian tradition read it as Solomon's late work; its Hebrew, with Persian loanwords such as *pardes* (2:5), leads most scholars to the Persian or early Hellenistic period."
Verify any Talmud reference in these lines before relying on it.

## Restoration material that may bear on Ecclesiastes (verify each with showv.py and the Latter-day Saint edition's footnotes)

- **"Vanity" (*hevel*, breath, vapor):** the theme word; check footnotes.
- **"To every thing there is a season" (3:1–8):** check footnotes; Alma 34:32–35 (this life the time to prepare) as a labelled link if not footnoted.
- **"He hath set the world in their heart" (3:11):** footnotes give "eternity" for *olam*.
- **"Cast thy bread upon the waters" (11:1):** check footnotes.
- **"The spirit shall return unto God who gave it" (12:7):** Alma 40:11 (spirits taken home to God) — check the footnote; Abraham 3:22–23 and premortal life only as Church teaching published, plainly.
- **"Fear God, and keep his commandments" (12:13):** check footnotes; D&C 59 or Mosiah 2 only if footnoted or labelled.

## Good sources for Ecclesiastes Traditions (verify each)

- **Jewish:** Talmud Shabbat 30b and Mishnah Yadayim 3:5 (the sages' debate whether Ecclesiastes "defiles the hands"); Bava Batra 15a; Targum Qohelet (reads it as Solomon's prophecy); Qohelet Rabbah; Rashi; Ibn Ezra; Rashbam (12th century, plain sense); Sukkot reading custom (check date).
- **Early Christian:** Jerome's *Commentary on Ecclesiastes* (AD 388); Gregory of Nyssa's *Homilies on Ecclesiastes*; Origen's three Solomonic books (Proverbs/ethics, Ecclesiastes/physics, Song/contemplation); Romans 8:20 ("subject to vanity", LXX *mataiotēs*); Augustine *City of God* 20.3.
- **Background (Hermeneutics):** the Gilgamesh Epic's alewife Siduri (Old Babylonian version, cf. 9:7–9) — check `content/` first, Gilgamesh is used elsewhere; the Egyptian Harper's Songs (job-021 uses one — find a different point); Persian loanwords; Qumran fragments of Ecclesiastes (4QQoh a, b).
