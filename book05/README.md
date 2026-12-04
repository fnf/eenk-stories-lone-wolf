# Book 5 — Shadow on the Sand (05sots)

P11 DONE + ills24 (Issue #3 RNT loud + 24 ills). Full-auto Inkle-like Ink port. JSON 1025017B 5c7b82de (deterministic x2, SDE-pinned 1700000000 flags3).

## Inputs (local-only, never commit)

`../Materials/05 - Shadow on the Sand/xhtml/en/xhtml/lw/05sots/sect*.htm` (400 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (creation wizards, combat variants, Jakan/Blowpipe/Trident/Mace + Oede/Prism/Keys/Cube/Canteen systems). No book text. P10: real rules (confiscate/restore, bleed399+63 cure+print, puzzles 58/331, shops + Alether-multi, losses + Weapon+Special, win_branch, vet/new wizards + Back).
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json`, `.bin`, `.media`, `.eenk`).
- `tools/enrich_p1.py` … `enrich_p11.py` — committable enrich passes, per-book op lists by design (must not embed book text). P4 is rules-only (no enrich_p4 step).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. (expects 39 combat knots / 39 blocks / 34 RNT, MC enabled capped3/winbranch4, danger/notice gates, directed b05_rare).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 05`) or `python ../tools/build.py --book 05 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 05` → `../tools/ingest.py --book 05` → `../tools/draft.py --book 05 --force`
→ `tools/enrich_p1.py` → `enrich_p2.py` → `enrich_p3.py` → `enrich_p5.py` → `enrich_p6.py` → `enrich_p7.py` → `enrich_p8.py` → `enrich_p9.py` → `enrich_p10.py` → `enrich_p11.py`
→ `../tools/fix_bold_cond.py --book 05` → `build/full/book05_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin` → QA (`python ../tools/qa/qa_*.py --book 05`)
→ `build.py --with-media` / `--with-eenk` for `.media` / `.eenk` (24 ills + 480x800 cover), or open `build/full/book05_full.ink` in eenky GUI for one-click `.eenk` (+`.media`) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf05/` (see `../TOOLCHAIN.md`).
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.

## Choice style (P3 rule, inherited from Book 1/2/3/4)

Body prose stays faithful; choice labels show the core action only:
strip conditional-wish prefixes and turn/go-to-number suffixes
(no section numbers in labels), capitalize first letter, keep labels
distinct per knot. Gating conditions and diverts unchanged.
See `decisions.log` (`pilot | choice_style` in Book 1).

Exceptions by design (P10): item/discipline gates use noun labels
(e.g. Have-neither, Show-Pendant, Use-Prism); rank gates use Yet-pattern;
Go allowed for map directions (Go east/west).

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

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full`, `qa_fuzz`, `qa_montecarlo` (per-book spot-lists live in `qa_config.py`).
