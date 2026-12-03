# Book 3 — The Caverns of Kalte (03tcok)

Full-auto Inkle-like Ink port. Illustrations DONE (20 IMAGE + 480x800 cover, .media/.bin/.eenk built Nov 27).

## Inputs (local-only, never commit)

`../Materials/03 - The Caverns of Kalte/xhtml/en/xhtml/lw/03tcok/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (creation wizards, combat variants, slot/red/special systems). No book text. (Replaces the old per-book `toolkit.ink` P8–P13 extension history — now one file, no forks.)
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json`, `.bin`, `.media`, `.eenk`).
- `tools/enrich_p2.py` … `enrich_p13.py` — committable enrich passes, per-book op lists by design (must not embed book text). No toolkit patches (retired Wave 2B).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite.

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 03`) or `python ../tools/build.py --book 03 [--skip-qa] [--skip-compile]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 03` → `../tools/ingest.py --book 03` → `../tools/draft.py --book 03 --force` → `tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p4.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py` → `tools/enrich_p7.py` → `tools/enrich_p8.py` → `tools/enrich_p9.py` → `tools/enrich_p10.py` → `tools/enrich_p11.py` → `tools/enrich_p12.py` → `tools/enrich_p13.py` → `tools/enrich_p14.py` → `../tools/fix_bold_cond.py --book 03` (uses `@autocheckpoint` metadata, no manual `# CHECKPOINT` tags — see `../TOOLCHAIN.md`)
→ `build/full/book03_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin` → QA (`python ../tools/qa/qa_*.py --book 03`)
→ open `build/full/book03_full.ink` in eenky GUI for one-click `.eenk` (+`.media`) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf03/` (see `../TOOLCHAIN.md`).
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.
Note P9: danger suffix (Danger!) on 7 free-choice→death + entry notices 170/328 (!Sword) 139 (!Laumspur) 100/330 (both-roads) + drop prints 196/116/157, 0 divert, 350 verified-no-split (37.7 wrapped).
Note P10: Red-split (233 pickup/139 gate/116 consume + heal-post 29 knots) + Kalkoth carryover (138/263 save, 32 consume, was2 skips K3) + multi-swaps (12 offers, 119/223 discards) + 24/196 comments + 42/99/304/116 single-in asserts, 0 divert, TODO 0.
Note P12: Red-dedup/parity + combat/slot/zero/dup guards + Javek save + wizard Back/Restart + 158 Alether + 16 Red/Dropped + armed MagicSpear + drop/backpack feedback + heal-post guards, 0 divert, TODO 0.
Note P13: 299 MoM-gate + 84 Triangle-offer + potion loops + vet-autoEND + Waistcoat-revert + capped-clear + Javek-save + oil/kalkoth helpers + Back-to-path, 0 divert, TODO 0.
Note P11: Kalkoth dead-vs-fresh (-1 skip / 0 full / >0 residual, 138/263 kills -1, 32 skips dead) + sect10 once-only (v10_* gates, 90/171/289/225 flags) + heal 158/164/200/208 residual 0->1 + QA parity (numeric JSON sort, kalkoth/carry regex, stitch-fix, directed rare-chains), 0 divert, TODO 0.
Note P14: 12 kit actual-delta (+got12, conditional evening meal, No-Backpack branch) + Dropped Key/Crystal/Bracelet 303/267/258 + 152 Paid/Pouch + Alether Drink print + vet_meals pack-aware cap, 0 divert, TODO 0.
Note P15: p12 sect16 head anchor guard-aware (p8-new pre-guards col-0; bare-substring orphaned {""} onto marker, +39B JSON) + full-rebuild parity verified (fresh == incremental 5b087bf3), 0 divert, TODO 0.

## Choice style (P3 rule, inherited from Book 1/2)

Body prose stays faithful; choice labels show the core action only:
strip conditional-wish prefixes and turn/go-to-number suffixes
(no section numbers in labels), capitalize first letter, keep labels
distinct per knot. Gating conditions and diverts unchanged.
See `decisions.log` (`pilot | choice_style`).

No page numbers anywhere in displayed text: nav sentences covered
by choices are deleted from body, RNT keeps ranges but drops targets,
single-exit Turn-to deleted (silent divert). Mechanics numbers
(RNT ranges, CS/END, gold) stay. See `decisions.log`
(`pilot | no_page_numbers`).

## Display style (bold rule, from P0)

Anything not part of the book prints in **bold** to separate itself
from book text:
- Choice transcript after pick: `+ [Label] **Label** -> sectN`
  (button normal, printed transcript bold).
- Engine prints: auto-pickups (`Took ...`, `Swapped ...`), gold/meals
  feedback, combat/RNT prompts, creation wizard prompts, warnings.
Book prose itself stays normal weight.

## QA gates

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full`, `qa_fuzz`, `qa_montecarlo` (per-book spot-lists live in `qa_config.py`).
