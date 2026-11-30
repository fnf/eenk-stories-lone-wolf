# Book 6 — The Kingdoms of Terror (06tkot)

P11 DONE + ills34 (review5 Psi/wield/presell/inn-gates/strands/meal/prose/labels + 20 ills + 14 small). Full-auto Inkle-like Ink port. JSON 827854B 2083fbf7 (deterministic x3). First Magnakai book.

## Inputs (local-only, never commit)

`../Materials/06 - The Kingdoms of Terror/xhtml/en/xhtml/lw/06tkot/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (creation wizards, combat variants, Magnakai/Bow/Horse/Lorestone systems). No book text. P6: real rules (combat family + threshold/win_branch_evade + Bow strict + circles + Curing/Hunt + consumables + 212 picker + Quiver + wizards + sword gated + danger15 + END-revert + Bronin prints).
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json`, `.bin`, `.media`, `.eenk`).
- `tools/enrich_p1.py` … `tools/enrich_p6.py` — committable enrich passes, per-book op lists by design (must not embed book text). P4 is rules-only (no enrich_p4 step).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. (expects 28 combat knots / 28 blocks / 22 RNT, MC enabled thresh2/winbranch2, danger/notice gates).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 06`) or `python ../tools/build.py --book 06 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 06` → `../tools/ingest.py --book 06` → `../tools/draft.py --book 06 --force`
→ `tools/enrich_p1.py` → `tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py`
→ `../tools/fix_bold_cond.py --book 06` → `build/full/book06_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin` → QA (`python ../tools/qa/qa_*.py --book 06`)
→ `build.py --with-media` / `--with-eenk` for `.media` / `.eenk` (20 ills + 14 small + 480x800 cover; `.bin` pending `inkcpp_cl`, see `decisions.log` ills34; `--with-media` needs `.bin`, `--check` is .bin-free)
→ open `build/full/book06_full.ink` in eenky GUI for one-click `.eenk` (+`.media`) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf06/` (see `../TOOLCHAIN.md`).
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.

## Choice style (P3 rule, inherited from Book 1/2/3/4/5)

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

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full`, `qa_fuzz`, `qa_montecarlo` (per-book spot-lists live in `qa_config.py`).
