# Lone Wolf toolchain (pinned, reproducible)

One-command build per book: `python tools/build.py --book 01|02|03|04|05|06|07|08|09|10|11|12|13|14|15|16|17|18|19|20|21|22|23|24|25|26|27|28|29`
(or thin wrappers `book01/build.sh`, `book02/build.sh`, `book03/build.sh`, `book04/build.sh`, `book05/build.sh`, `book06/build.sh`, `book07/build.sh`, `book08/build.sh`, `book09/build.sh`, `book10/build.sh`, `book11/build.sh`, `book12/build.sh`, `book13/build.sh`, `book14/build.sh`, `book15/build.sh`, `book16/build.sh`, `book17/build.sh`, `book18/build.sh`, `book19/build.sh`, `book20/build.sh`, `book21/build.sh`, `book22/build.sh`, `book23/build.sh`, `book24/build.sh`, `book25/build.sh`, `book26/build.sh`, `book27/build.sh`, `book28/build.sh`, `book29/build.sh`)
(run in Git Bash on Windows, or any POSIX shell). Exact steps come from
`bookNN/book.json` (`gen_crt` → `ingest` → `draft` → `enrich_p*` →
`fix_bold_cond` (B1–B29) / `prune_checkpoints` (B1, obsolete post-autocheckpoint) → `compile` →
QA). Use `--skip-compile` / `--skip-qa` for partial runs.
The 128B `.bin` title header is stamped automatically after every
`inkcpp_cl` compile. Append `--with-media` for the `.media` sidecar,
`--with-eenk` for the `.eenk` ZIP as well, or `--cover PATH` to use a
custom cover image for this build (implies `--with-media`).

## Prerequisites

- Python 3.10+ (tested 3.13). Scripts are stdlib-only except optional `Pillow`
  (`pip install -r requirements.txt`) for 480x800 cover-fit in `tools/draft.py`
  and for `.media` packing in `tools/package_media.py` (required with
  `--with-media`). Without Pillow, draft prints `WARN: PIL missing` and
  copies the cover as-is.
- Project Aon raws: `./download_books.sh 1 29` (default `./Materials/`, gitignored)
  or `export LONEWOLF_MATERIALS=/path/to/Materials` to keep raws outside the repo.
- Git Bash (Windows) or POSIX shell for `build.sh` / `download_books.sh`.

## Compilers (pinned versions)

- `inklecate` v1.1.1 — https://github.com/inkle/ink/releases/tag/v1.1.1
  (`inklecate_win/inklecate.exe`, `inklecate_linux.zip`, `inklecate_mac.zip`).
  CLI: `inklecate -o build/full/book0X_full.json build/full/book0X_full.ink`
  (binary prints `Usage: inklecate2 <options> <ink file>`; `-o` = output file).
  Local cache (gitignored, 57MB, do not commit): `book01/tools/bin/inklecate_win/`.
  `tools/build.py` (`INKLECATE_FALLBACK`) reuses it for every book if
  `INKLECATE` / PATH miss.
- `inkcpp_cl` — bundled with eenky (tested `eenky-0.2.5-win`; B28 R4 + B29 P6 verified on `eenky-0.2.7-win`),
  `resources/ink/win/inkcpp_cl.exe`), or build from
  https://github.com/fnf/inkcpp.git (`eenk-patches` branch, used as
  `eenk/lib/inkcpp` submodule) — upstream https://github.com/t0mg/eenk.git.
  CLI: `inkcpp_cl -o build/full/book0X_full.bin build/full/book0X_full.json`
  (`Usage: inkcpp_cl <options> <json file>`, `-o` = output file).
  Play mode: `inkcpp_cl -p <json>` drives the runtime interactively
  (1-based choices at the `?>` prompt, `-1` writes a `<base>.snap`
  snapshot, reload with `inkcpp_cl -p <snap> <json>`) — used by
  `tools/qa/qa_ink_harness.py` on scratch copies only (play mode drops a
  `.bin` beside the JSON).
  Harness `--ledger` variant compile: inklecate rejects `|` in story text
  (conditional-alternative marker) — tracker lines must use `;` delimiters.
- `eenky` IDE — https://github.com/t0mg/eenky/releases
  One-click compile: open `build/full/book0X_full.ink` in eenky → produces `.eenk`
  (= standard ZIP containing `story.bin` (with 128B eenk header) + `story.media` + `.epdfont`), dithers +
  packs `# IMAGE` PNGs into `.media`, converts `.ttf` → `.epdfont`.
  Includes device simulator (`eenk-sim.exe`) + USB Device Manager.
  CLI alternative (no GUI): `python tools/build.py --book 0X --with-media
  --with-eenk` runs `tools/package_media.py`, a Python port of eenky's
  `imagePacker.js` + 128B header + `eenkPackage.js` (same ENKM format,
  Floyd-Steinberg dither, FNV-1a hashes; validated byte-identical ills
  vs eenky 0.2.5 output). `--cover PATH` / `--thumbnail PATH` override
  the `@cover` / `@thumbnail` files for that build only. Use the GUI
  only if you need `.epdfont` conversion or the simulator.

## Env vars

- `LONEWOLF_MATERIALS` — raws location (default `Lone Wolf/Materials/`).
- `PYTHON` — Python interpreter for the `build.sh` wrappers (default: `python`; `tools/build.py` subprocesses always use `sys.executable`).
- `INKLECATE` — path to `inklecate` binary (default: PATH, then local `tools/bin/`).
- `INKCPP_CL` — path to `inkcpp_cl` binary (default: PATH only).

## Firmware + device

- eenk FW: https://github.com/t0mg/eenk.git (upstream, v0.2.2+ supports
  `@autocheckpoint` metadata flag bit 1 = automatic pre-choice checkpoints) /
  https://github.com/fnf/eenk.git (fork with undo + save-prudence).
  B1–B29 use upstream `@autocheckpoint` (0 manual `# CHECKPOINT`, flags=3;
  B1 P11 prune obsolete), so Rewind in upstream eenk v0.2.2+ returns to the
  previous player choice — including from linear/death knots — without
  overwriting the checkpoint slot on dead-ends.
- Install: eenky Device Manager USB (recommended, handles `.eenk` directly),
  or manual SD: copy `*.bin` + same-basename `*.media` (+ `.epdfont` if any)
  to `/stories/lonewolf0X/` (FW scans depth≤2). Saves in `/.eenk_saves/`.
  Do NOT copy `.eenk` as-is to SD (FW cannot read the single-file package;
  rename to `.zip` + unpack first). See eenk `docs/pages/userguide.md`.

## Illustrations (DONE Nov 27)

Each book: 20-24 interior `illN.png` (B1-B3/B6 20, B4 21, B5 24; B6 +14 small 23 placements) → `# IMAGE` at figure position (386px centered
skipped v1; B2 `ill12_original` excluded. Sizes (B1-6 Nov 29 snapshot, B7/B8 current; per-book README authoritative. Nov 29 full-rebuild JSON 475308/628270/722379B): B1 media 715776B/22 bin 408320B
eenk 562138B; B2 media 669228B/22 bin 531872B eenk 556569B; B3 media
688533B/22 bin 598384B eenk 529841B; B4 media 710977B/23 bin 572992B eenk 562245B (JSON 689751B P10 f569fb61); B5 media 798911B/26 bin 763968B(stale P6, rebuild pending P10) eenk 606476B(stale P6, rebuild pending P10) (JSON 1026295B P10 5994f903); B6 media 782158B/36 bin pending inkcpp_cl eenk via GUI (JSON 827854B P11 2083fbf7, danger15 keys/16 legs; --check now .bin-free Pillow-free); B7 media 758382B/30 bin 631120B flags3 eenk 551873B SDE-pinned CLI (JSON 774454B P12 md5:2afdce13 x3, 20 ill + small14/8 unique, danger14 keys/16 legs/notice3, fuzz281/RNT21/MC-ALLOW11); B8 media 789741B/33 bin 688480B 349d81cf flags3 eenk 689165B e4c732c2 SDE-pinned CLI (JSON 854876B P14 cde4fa0b x3, 20 ill + small13/11 unique, danger9/notice3/gated52, fuzz287/walk14+UNIT16/MC-ALLOW11). B9-B29 current in per-book READMEs (B9 JSON 955340B c963232e (R4 + tunnel-sweep crashfix: prize5 temp-tunnel fallthrough + saved82/104/244 temp->VAR promotion; harness ledger advance PASS); B10 JSON 796973B 6abead8a; B11 JSON 755019B e8322b94; B21 JSON 920741B 3e027a26 (R2; with-media BIN 776512B a18c3928/.media 663150B cfe850df unchanged/.eenk 666532B ca6a4d1c; 350 sects/combat23/RNT30/gated95/p6-811); B25 JSON 975240B b6b0f5de (post-rollout + tunnel-sweep crashfix); B26 JSON 814146B f45176bb (R3 + tunnel-sweep crashfix); B27 JSON 782337B ee688316 (R3 + tunnel-sweep crashfix; SDE-pinned -- plain BIN flags2 641584B 3d1dcf5a, media BIN flags3 641584B c66eb4c1); B28 JSON 724079B 3368a6fb (R4 + tunnel-sweep crashfix; SDE-pinned -- plain BIN flags2 590288B 9494874b, media BIN flags3 590288B b74e8be8); B29 JSON 1170488B 1d909d7e (P6+R1+R2+R3+R4+R5 crashfix; SDE-pinned -- plain BIN flags2 986480B 76a6eb64, media BIN flags3 986480B e3269c10, .media 50936B d72d6909 cover-only 0 inline unchanged, .eenk 279245B fa57ed30; 350 sects/combat41/RNT26-source+coded44 incl sect100 blast/gated122/p6-907 incl tunnel0 lock/directed_b29/MC FAILMID41; harness ledger advance PASS). Needs device scroll QA. Rebuild:
`build.sh --with-media` re-copies
PNGs (large via `tools/draft.py` figure capture, B6/B7 small via `bookNN/tools/enrich_p6.py`) and packs `.media` via
`tools/package_media.py` (eenky GUI no longer required for this step).
Note: `--with-media` still needs the compiled `.bin` (header stamp); shipping builds now REQUIRE a usable `inkcpp_cl` and FAIL (exit 1) instead of packaging a stale `.bin` — and run `package_media.py --check` (every inline IMAGE must resolve) before packing. Plain JSON-only builds without `inkcpp_cl` still WARN and exit 0; `.bin`-free verification remains `package_media.py --check` or the eenky GUI one-click `.eenk`.
`$SOURCE_DATE_EPOCH` pins header/zip timestamps for byte-identical rebuilds (unset SDE causes .bin header timestamp drift, .json stays deterministic).

## Rules enforced by generators (do not hand-edit outputs)

- Bold-rule: non-prose prints `**bold**` (`+ [L] **L**`, Took/Swapped/gold/meals/
  combat/RNT/wizard/warnings). ANY `**` at line start must be prefixed
  with `{\"\"}` (inklecate v1.1.1 parses bare `**` as Ink `*` choice:
  indented inside `{...}` => ERROR, column-0 => silent phantom flg-18 choice).
  Fixed by `tools/fix_bold_cond.py` (all books, required after enrich, before
  inklecate); draft/enrich emit bare intentionally (anchors match bare),
  fix guards all. Gated by `qa_full` `bold_phantom` (fails on bare).
  Note: `fix_bold_cond` normalises the shared `engine/toolkit.ink` too
  (cross-book file; re-runs are content-no-ops and skip writes when clean).
- Title-rule: the first-page book title (h1 in `book_intro`) prints as a
  bold-guarded heading `{""}`**Title**` so it stands out; headings are exempt
  from prose-never-bold. `draft.py` emits the `{""}` guard itself (the main
  file is not scanned by `fix_bold_cond`). Gated by `qa_full` intro (`title_bold`).
- Story-so-far rule: `draft.py` emits `tssf.htm` (The Story So Far) as
  `story_so_far[_N]` knots between `book_intro` and `start` (character
  creation): `book_intro` diverts straight to `story_so_far` (never a
  `+ [The Story So Far.]` choice the reader must press to see it), paginated
  with `[Continue.]` every <=1600 chars (split between paras only), last page
  `[Begin your journey.]` -> `start`. Missing/empty `tssf.htm` falls back to
  the direct `[Begin your journey.]` choice. Gated by `qa_full` intro (`tssf`).
- Heading-rule: sections titled prominently in print print as bold-guarded
  headings (eenk story text has no heading-size markup; bold is the heading
  style): first-page book title, The Story So Far heading (its body stays
  plain prose), combat stat headers
  (`Enemy: COMBAT SKILL .. ENDURANCE ..`) and signposts. Section numbers
  are internal graph addressing and are NEVER printed (no `Section N`
  heading; choice labels stay number-free). Paging `[Continue.]` choices
  (Story So Far + enrich splits) end their output `**Continue.**<br>` —
  `<br>` is the newline in eenk, without it the choice output glues onto
  the next page's first paragraph (`Continue.<next text>`). Gated by
  `qa_full` intro (`tssf` heading line) + `headings` (`sect_printed` [])
  + `continue_newline`.
- Loop-rule: max ~8 choices per looping gather (inkcpp exponential: 8-loop 3KB /
  12-loop 34KB / 18-loop 2.1MB minimal; B2 sect266 18-loop → 12MB bin).
  Split shops to stepper/paged Top/Buy/Sell (≤4-7/gather). Non-looping gathers
  safe at any size (B3 sect16 25-choice one-shot OK). Paging exception:
  wizard pickers may exceed 8 static choices iff page guards keep ≤8
  simultaneously visible (B2 vet/new pickers) — verify `.bin` size on change.
  `qa_full` reports `LOOP_STATIC` raw counts (INFO) + a B2 `shop266_stepper`
  gate so a re-flattened 266 fails QA before it reaches inkcpp.
- Checkpoint-rule: eenk keeps ONE unnamed checkpoint. Keep `# CHECKPOINT` only
  where rewind is useful (player `+` choice, `roll_rnt()` retry, `combat()` retry).
  Enforced by upstream `@autocheckpoint` (B1–B29, 0 manual; `prune_checkpoints.py` B1-only obsolete).

## QA

Shared suite `tools/qa/` (stdlib-only, no prose output); per-book data in
`bookNN/qa_config.py`. Run `python tools/qa/qa_<name>.py --book NN` (see
`tools/qa/README.md`):

- `qa_full.py` — main gate (knots/diverts/orphans/choice/heal/evade/RNT/mech/danger/notice/readability/expects/json/bold/intro/todo).
- `qa_fuzz.py` — random-walk reachability + RNT coverage (FAILS on softlocks/RNT_UNIT/directed).
- `qa_montecarlo.py` — combat Monte Carlo (B2/B3/B4/B5/B6/B7/B8/B9/B10/B11/B12/B13/B14/B15/B16/B17/B18/B19/B20/B21/B22/B23/B24/B25/B26/B27/B28/B29; B1 uses `qa_p8.py` instead; FAILS on parse/ALLOW/advantage/timeout/evdead).
- B1 extras: `qa_p8.py` (P8 regression gate) + diagnostics `qa_bfs_crt.py`,
  `qa_gaps.py`, `qa_detail.py`, `qa_signals.py`, `qa_unvisited.py`
  (invoke with `--book 01`).
- All QA prints counts/section-numbers only, never prose. Re-run after any
  draft/enrich change; `tools/build.py` runs the book's `book.json` `qa` list automatically.
