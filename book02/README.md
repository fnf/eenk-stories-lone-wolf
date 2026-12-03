# Book 2 — Fire on the Water (02fotw)

Full-auto Inkle-like Ink port. Illustrations DONE (20 IMAGE + 480x800 cover, .media/.bin/.eenk built Nov 27).

## Inputs (local-only, never commit)

`../Materials/02 - Fire on the Water/xhtml/en/xhtml/lw/02fotw/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (creation wizards, drain/surprise, economy/carryover mechanics). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json`, `.bin`, `.media`, `.eenk`, incl. per-pass `draft_p*.json`).
- `tools/enrich_p2.py` … `enrich_p7.py`, `enrich_p9.py` … `enrich_p14.py` — committable enrich passes, per-book op lists by design (must not embed book text). No `enrich_p8` (this book); no toolkit patches (retired Wave 2B).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite.

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 02`) or `python ../tools/build.py --book 02 [--skip-qa] [--skip-compile]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 02` → `../tools/ingest.py --book 02` → `../tools/draft.py --book 02 --force` → `tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p4.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py` → `tools/enrich_p7.py` → `tools/enrich_p9.py` → `tools/enrich_p10.py` → `tools/enrich_p11.py` → `tools/enrich_p12.py` → `tools/enrich_p13.py` → `tools/enrich_p14.py` → `../tools/fix_bold_cond.py --book 02` (required after enrich; uses `@autocheckpoint` metadata, no manual `# CHECKPOINT` tags — see `../TOOLCHAIN.md`)
→ `build/full/book02_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin` → QA (`python ../tools/qa/qa_*.py --book 02`)
→ open `build/full/book02_full.ink` in eenky GUI for one-click `.eenk` (+`.media`) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf02/` (see `../TOOLCHAIN.md`).
Re-running the draft wipes enrich output; always re-run enrich passes + fix_bold_cond after. Keep the P13 shop stepper (Top3/Buy4/Sell4, ≤4/gather) — never re-flatten to a wide loop (inkcpp blowup; see `decisions.log` P13 + `../TOOLCHAIN.md` loop-rule).

Display style (bold rule): anything not part of the book prints in **bold**
(choice transcripts, engine prints, combat/RNT/wizard feedback); book prose
stays normal weight. Indented `**` inside `{...}` needs the `{\"\"}` prefix
— enforced by `fix_bold_cond.py`, not by hand. See `../TOOLCHAIN.md`.

## Choice style (P3 rule, inherited from Book 1)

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

## QA gates

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full`, `qa_fuzz`, `qa_montecarlo` (B1-only `qa_p8`/diagnostics skipped; per-book spot-lists live in `qa_config.py`).
