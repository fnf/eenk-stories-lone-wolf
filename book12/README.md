# Book 12 — The Masters of Darkness (12tmod)

Ship complete: B01-B12 regression SDE1700000000 all exit 0 (qa_full PASS x12 + fuzz PASS x12 softlocks0 + MC PASS x11 B02-B12, B01 qa_p8 PASS; TODO 0; JSON/BIN/MEDIA hash-match B01-B11 recorded, `.eenk` container-only drift B01-B11 see decisions.log ship lines) + B12 final JSON 796417B a36fe7fb BIN 662192B flags3 aff33623 MEDIA 802158B/34 ENKM 707842f7 EENK 693582B a60daaa9 cover 480x800 172705B (inkVersion21 eenky-0.2.7 deterministic). P9-P11 review/hardening complete + R1 review round + R2 review round + R3 review round (see decisions.log r1/r2/r3 lines). P6 ills/media complete (20 ills + 12 smalls/22 placements + cover 480x800). P1-P5 complete (65 combat + 40 RNT locked, danger 16 legs, TODO 0). Seventh Magnakai book. 350 sections.

## Inputs (local-only, never commit)

`../Materials/12 - The Masters of Darkness/xhtml/en/xhtml/lw/12tmod/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (Magnakai LIST + `b12_has_disc` + P2 multi-slot `pack_used`/`add_pack` + P1: B12WM/Bow/psi/circle/rank helpers + combat/temp/win_branch with venom/flat/ignore/no-damage/permanent-loss flags + P2: Kika/stake/Gnallia/pocket/wearable VARs + `b12_offer_weapon`/`b12_offer_bow` + wearable/Adgana bonuses in `b12_effective_cs` + P3: `b12_require_meal`/`b12_require_meal_plain` (Gnallia+2 fallback) + `b12_curing_tick` + Laumspur drink/offer + New/Veteran wizards with 9-deep undo + P5: Archmaster Psi-surge variant + Curing restore-20 once). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`. Pipeline (P11): gen_crt→ingest→draft→enrich_p1→enrich_p2→enrich_p3→enrich_p5→enrich_p6→enrich_p9→enrich_p10→enrich_p11→fix_bold_cond→compile→qa.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json` 796417B a36fe7fb inkVersion21 deterministic eenky-0.2.7 + `.bin` 662192B flags3 auto SDE1700000000 CLI <3.375MB + `.media` 802158B/34 ENKM 707842f7 + `.eenk` 693582B a60daaa9 SDE-pinned CLI, 20 ills + 12 smalls/22 placements + cover 480x800 172705B EPUB + thumb).
- `tools/` — committable enrich passes. P1: `enrich_p1.py` (105 sids: 65 combat + 40 RNT, `// P1:` markers, argless/idempotent). P2: `enrich_p2.py` (86 sids: gates/takes/limits/splits/Somm restructures + sect317 armoury R2 + sect308 search offers R3, `// P2:` markers). P3: `enrich_p3.py` (12 sids: 8 meals + Gnallia note + sect13/183 fixed losses + sect50 restore R3; generics Curing285/heal-post65/loud18, `// P3:` markers). P5: `enrich_p5.py` (15 sids: danger16 legs, `// P5:` markers; rules Archmaster psi/curing). P6: `enrich_p6.py` (22 placements/12 uniques small, `// P6:` markers). P9: `enrich_p9.py` (19 sids: Bow strict/held + erases + loud audit, `// P9:` markers). P10: `enrich_p10.py` (31 sids: rank/circle/possession gates + consumes, `// P10:` markers). P11: `enrich_p11.py` (audit-only, no markers).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. P2: p8 off, MC off, expects 65/65/40 locked + lists + mix_skip [74, 209, 324] + readability_focus [94,166] + split marker. P5: MC on + danger16/notice0. P6/P9-P11: no QA data change (B11 parity; danger/MC verified exact by p11 audit).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 12`) or `python ../tools/build.py --book 12 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 12` → `../tools/ingest.py --book 12` → `../tools/draft.py --book 12 --force` → `book12/tools/enrich_p1.py` → `book12/tools/enrich_p2.py` → `book12/tools/enrich_p3.py` → `book12/tools/enrich_p5.py` → `book12/tools/enrich_p6.py` → `book12/tools/enrich_p9.py` → `book12/tools/enrich_p10.py` → `book12/tools/enrich_p11.py` → `../tools/fix_bold_cond.py --book 12` → `build/full/book12_full.ink` → `inklecate -o .json` (eenky 0.2.7) → `inkcpp_cl -o .bin` (eenky 0.2.7) → QA (`python ../tools/qa/qa_*.py --book 12`)
→ `build.py --with-media --with-eenk` for `.media` + `.eenk` ZIP (official CLI, no GUI needed) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf12/` (see `../TOOLCHAIN.md`). GUI one-click `.eenk` remains a fallback.
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.
Compilers: set `$INKLECATE` + `$INKCPP_CL` (eenky 0.2.7 inklecate_win + inkcpp_cl); `$SOURCE_DATE_EPOCH=1700000000` pins header/zip (0 fails ZIP pre-1980).

## Choice style (P3 rule, inherited from Book 1/2/3/4/5/6/7/8/9/10/11)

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

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full` + `qa_fuzz` + `qa_montecarlo` (ship: full PASS 350/516/516/21term 65/65/40 danger16/notice0 TODO0 readability max39.3, fuzz PASS 295/350 SOFTLOCKS0 FULLY_GATED[] RNT40/40, MC PASS 65/65/ev9/temp12/win6 ALLOW22 shield 48.0->56.9).

## Install + test checklist (handoff)

- [x] `python ../tools/build.py --book 12 --with-media --with-eenk` green (SDE1700000000, flags3, .bin<3.375MB, JSON a36fe7fb deterministic)
- [ ] Device: New hero (Superior pick3 + WM3 + kit) reaches sect1; Veteran (Archmaster9 + WM9 + carry) reaches sect1
- [ ] Device: combat win/lose/evade/timeout, death→game_over, victory→350; meal/starve/heal paths; save/rewind/scroll
- [ ] Deferred: map v1 skip + Medal/rings/Vashna/Fireseed closed-but-present 0-safe + sect314 all-gated honest (no fallback invented) + sect61 stake>=10-gated fighter legs (R1, fully-gated {12,61,314}) + Curing20 once/book interpretation (100-days=once/book VAR) + Pillow env requirement for cover-fit/media (py -3 Pillow 13.0.0) + B02 pipa-readiness KEEP-real; engine/shared registration-only, no commit/push
