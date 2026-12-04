# Book 7 — Castle Death (07cd)

P13 DONE Issue #3 RNT loud (presentation-only). Full-auto Inkle-like Ink port. JSON 786557B md5:e18dd2ef (deterministic x3). Second Magnakai book.

## Inputs (local-only, never commit)

`../Materials/07 - Castle Death/xhtml/en/xhtml/lw/07cd/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (creation wizards, combat variants, Magnakai/Bow/Lorestone systems). No book text. P13: 3343L (combat/Adgana/WM/circles/strip + mace/spear P7 + restore-cap P9 + WM-loss P12 + Adgana-loud P13; comment-only B6 P10 P11).
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json` 786557B, `.bin` 640960B flags3, `.media` 758382B/30, `.eenk` 553706B SDE1700000000-pinned; P13 CLI `--with-media --with-eenk`).
- `tools/enrich_p1.py` … — committable enrich passes, per-book op lists by design (must not embed book text). P13: p1 (62 combat/RNT) + p2 (99 gates/bulk) + p3 (12 explicit + generic 350 Curing/heal-post) + p5 (19 content-gates/danger) + p6 (31 review1/small) + p7 (28 review2/loud33) + p9 (8 review3) + p10 (13 review4) + p11 (9 review5) + p12 (13 review6) + p13 (1 RNT-loud); no p4 by design (rules-only wizards), no p8 (P8 final had no enrich).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. P13: expects 39/40/21 + danger14 keys/16 legs/notice3 + MC ALLOW11/FAILMID11 (unchanged, presentation-only; fuzz 281/350 RNT21/21).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 07`) or `python ../tools/build.py --book 07 [--skip-qa] [--skip-compile] [--with-media] [--with-eenk]`. Exact steps from `book.json` (P13: P12 chain + enrich_p13):

`../tools/gen_crt.py --book 07` → `../tools/ingest.py --book 07` → `../tools/draft.py --book 07 --force` → `tools/enrich_p1.py` → `tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py` → `tools/enrich_p7.py` → `tools/enrich_p9.py` → `tools/enrich_p10.py` → `tools/enrich_p11.py` → `tools/enrich_p12.py` → `tools/enrich_p13.py` → `../tools/fix_bold_cond.py --book 07`
→ `build/full/book07_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin` → QA (`python ../tools/qa/qa_*.py --book 07`)
→ `build.py --with-media --with-eenk` for `.media` (20 ills + small14/8 unique + 480x800 cover + 152 thumb, ENKM/30) + `.eenk` ZIP (official CLI, no GUI needed) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf07/` (see `../TOOLCHAIN.md`). GUI one-click `.eenk` remains a fallback.
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.

## Choice style (P3 rule, inherited from Book 1/2/3/4/5/6)

Body prose stays faithful; choice labels show the core action only:
strip conditional-wish prefixes and turn/go-to-number suffixes
(no section numbers in labels), capitalize first letter, keep labels
distinct per knot. Gating conditions and diverts unchanged.
See `decisions.log` (`pilot | choice_style` in Book 1/2/3).

No page numbers anywhere in displayed text: nav sentences covered
by choices are deleted from body, RNT keeps ranges but drops targets,
single-exit Turn-to deleted (silent divert). Mechanics numbers
(RNT ranges, CS/END, gold) stay.

## Display style (bold rule, from P0)

Anything not part of the book prints in **bold** to separate itself
from book text:
- Choice transcript after pick: `+ [Label] **Label** -> sectN`
  (button normal, printed transcript bold).
- Engine prints: auto-pickups (`Took ...`, `Swapped ...`), gold/meals
  feedback, combat/RNT prompts, creation wizard prompts, warnings.
Book prose itself stays normal weight.

## QA gates

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`, P13): `qa_full` FULL PASS + `qa_fuzz` 281/350 RNT21/21 0 softlocks + `qa_montecarlo` ALLOW11/FAILMID11 (per-book spot-lists live in `qa_config.py`).
