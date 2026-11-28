# Book 1 — Flight from the Dark (01fftd)

Full-auto Inkle-like Ink port. Illustrations DONE (20 IMAGE + 480x800 cover, .media/.bin/.eenk built Nov 27).

## Inputs (local-only, never commit)

`../Materials/01 - Flight from the Dark/xhtml/en/xhtml/lw/01fftd/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (creation wizard, combat pair, pack fns). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`.
- `book01.ink` — LOCAL-ONLY (contains transcribed prose, gitignored). One knot per section. (Pilot leftover; B2/B3 have no such file — all prose drafts are local-only.)
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json`, `.bin`, `.media`, `.eenk`).
- `tools/enrich_p2.py` … `enrich_p6.py`, `enrich_p9.py` — committable enrich passes (must not embed book text). No `enrich_p7`/`p8` (this book); no toolkit patches (retired Wave 2B). Plus `tools/smoke*.ink` / `combat_smoke.ink` / `fight_smoke.ink` (B1-only smoke fixtures).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite.

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 01`) or `python ../tools/build.py --book 01 [--skip-qa] [--skip-compile]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 01` → `../tools/ingest.py --book 01` → `../tools/draft.py --book 01 --force` → `tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p4.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py` → `tools/enrich_p9.py` → `../tools/fix_bold_cond.py --book 01` → `../tools/prune_checkpoints.py --book 01`
→ `build/full/book01_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin` → QA (`python ../tools/qa/qa_*.py --book 01`)
→ open `build/full/book01_full.ink` in eenky GUI for one-click `.eenk` (+`.media`) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf01/` (see `../TOOLCHAIN.md`).
Re-running the draft wipes enrich output; always re-run enrich passes + fix_bold_cond + prune_checkpoints after.

Checkpoints (P11): kept only where rewind is useful (player `+` choice,
`roll_rnt` retry, or `combat` retry). Linear bridges, offer-only detours,
and instant-death terminals have no checkpoint, so Rewind goes to the
previous choice instead of replaying the current dead-end.
(Kept as hygiene only — FW `Undo last choice` covers rewind; see `../TOOLCHAIN.md`.)

## Choice style (P3 rule)

Body prose stays faithful; choice labels show the core action only:
strip conditional-wish prefixes and turn/go-to-number suffixes
(no section numbers in labels), capitalize first letter, keep labels
distinct per knot. Gating conditions and diverts unchanged.
See `decisions.log` (`pilot | choice_style`).

Bold transcripts (P10): `+ [Label] **Label** ->` — button normal,
printed choice bold to distinguish from book prose. Toolkit offers,
combat, RNT feedback unchanged. See `decisions.log` (`p10 | bold_choices`).

No page numbers anywhere in displayed text: nav sentences covered
by choices are deleted from body, RNT keeps ranges but drops targets,
single-exit Turn-to deleted (silent divert). Mechanics numbers
(RNT ranges, CS/END, gold) stay. See `decisions.log`
(`pilot | no_page_numbers`).

## QA gates

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full`, `qa_fuzz`, `qa_p8` (P8 regression gate; B1 skips `qa_montecarlo`).
