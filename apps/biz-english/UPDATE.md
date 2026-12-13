# HBI Academy weekly update

The app is the claude.ai artifact `cc5b23ff-ca1e-4e9d-9255-b0c77fce511e` ("한백투자아카데미").
Its source is `apps/biz-english/index.html` plus `audio/*.mp3`. Work on branch `claude/optimistic-hypatia-qmthmh`.

## Each run
1. Research what changed in Bangladesh since the date of the newest `UPDATES` entry in `index.html`, with sources:
   labour law and the RMG minimum wage gazette, VAT/income tax and withholding rates, Bangladesh Bank FX and
   remittance rules, BIDA work permits and investment rules, energy/infrastructure policy, the political and
   LDC-graduation timeline, the BDT/USD rate. Fix any figure in the knowledge base (`KB`) that is now wrong,
   with its source and date. Do not change a figure without a source.
2. Add one new conversation lesson (a `RAW` entry, `tr:'c'`, fitting a level `lv` 0–5) on a realistic situation
   HBI will meet, in the same `d`/`k` format (`Speaker|English|Korean`, `A` = Jay). Keep it practical and polite.
   Every few weeks a meeting lesson (`tr:'m'`) or vocabulary (`V`) is fine instead.
3. Add one entry at the top of `UPDATES` (`{d:'YYYY-MM-DD',t:'…',x:'…'}`) saying, in Korean, what changed.
4. Audio for new sentences (the host speech.platform.bing.com must be allowed in the environment):
   `NODE_PATH=$(npm root -g) node extract_texts.js && pip install -q edge-tts && python3 make_audio.py && python3 update_aud.py`
5. Check the page loads without errors (Playwright, desktop and 390px wide).
6. Republish: `get_artifact` for the live version, then `publish_files` with `index.html` and only the NEW `audio/*.mp3`
   files (at most 256 files per call). Keep the title "한백투자아카데미".
7. Commit and push to `claude/optimistic-hypatia-qmthmh`.
8. If anything fails, publish nothing broken: report what failed.

## Add 2 fixed lessons each week (since 2026-12-11)
- Append new `{tr:'c'|'m', ...}` entries to the END of `RAW` (never in the middle: ids follow position, and progress is saved by id).
- New speakers: add a voice in `make_audio.py` (female names go in `F`).
- Then run extract_texts.js → make_audio.py → update_aud.py and publish index.html plus the new audio files only.
- Lessons, words, scripts and Q&A made with the in-app ✨ buttons live in each browser's localStorage (hbi-gen, hbi-genw, hbi-gens, hbi-kbqa); they are not in this file.
