# Book 9 — The Cauldron of Fear (09tcof)

R4 DONE review round 4 (P19) + full QA gate + packaging. Full-auto Inkle-like Ink port complete. JSON 940214B fe933c6c (deterministic x2, eenky 0.2.7). Fourth Magnakai book. 350 sections.

## Inputs (local-only, never commit)

`../Materials/09 - The Cauldron of Fear/xhtml/en/xhtml/lw/09tcof/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (4309L: combat family + Bow strict + ranks + circles + Lune/pack/offers/stash/wager/stolen/laumspur + Curing/meal/Laumspur + New 3/Superior + Vet 6/Principalin wizards). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`. Pipeline: gen_crt→ingest→draft→enrich_p1→p2→p3→p5→p6→p9→p10→p11→p12→p13→p14→p15→p16→p17→p18→p19→fix_bold_cond→compile→qa.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json` 940214B fe933c6c inkVersion21 deterministic x2 eenky-0.2.7 + `.bin` 737776B e5b34e63 flags3 + `.media` 768446B/34 9509dffc + `.eenk` 687934B fbc4c862 SDE1700000000 CLI `--with-media --with-eenk`).
- `tools/` — committable enrich passes, per-book op lists by design (must not embed book text). P1 combat/RNT (60), P2 gates/bulk/riddles/splits (145+4), P3 meal/heal (5+312/38), P5 danger/notices (3+5), P6 small (20), P9 Bow/labels/loud (32), P10 gates/91-edge/261-net+caps (5+33), P11 Fireseed-labels/Sword/combat (3), P12 Sabito-convert/273-steal (2), P13 Vet-audit (0+43), P14 184/timed (1), P15 RNT-verify-20/20+loud-sweep (0), P16 R1 fixes/labels (14), P17 R2 wager/restore/loud/labels (20), P18 R3 steal-restore/gates/RNT/labels (8), P19 R4 laumspur/display/loud/labels (6). All idempotent argless.
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. Expects 38/42/20, danger5/notice3, MC ALLOW12 enabled.

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 09`) or `python ../tools/build.py --book 09 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 09` → `../tools/ingest.py --book 09` → `../tools/draft.py --book 09 --force` → enrich_p1 → enrich_p2 → enrich_p3 → enrich_p5 → enrich_p6 → enrich_p9 → enrich_p10 → enrich_p11 → enrich_p12 → enrich_p13 → enrich_p14 → enrich_p15 → enrich_p16 → enrich_p17 → enrich_p18 → enrich_p19
→ `../tools/fix_bold_cond.py --book 09` → `build/full/book09_full.ink` → `inklecate -o .json` (eenky 0.2.7) → `inkcpp_cl -o .bin` (eenky 0.2.7) → QA (`python ../tools/qa/qa_*.py --book 09`)
→ `build.py --with-media --with-eenk` for `.media` + `.eenk` ZIP (official CLI, no GUI needed) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf09/` (see `../TOOLCHAIN.md`). GUI one-click `.eenk` remains a fallback.
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.
Compilers: set `$INKLECATE` + `$INKCPP_CL` (eenky 0.2.7 inklecate_win + inkcpp_cl); `$SOURCE_DATE_EPOCH=1700000000` pins header/zip (0 fails ZIP pre-1980).

## Choice style (P3 rule, inherited from Book 1/2/3/4/5/6/7/8)

Body prose stays faithful; choice labels show the core action only:
strip conditional-wish prefixes and turn/go-to-number suffixes
(no section numbers in labels), capitalize first letter, keep labels
distinct per knot. Gating conditions and diverts unchanged.
See `decisions.log` (`pilot | choice_style` in Book 1/2/3).
P9 honesty: Fire-your-Bow verbs, Fireseed nouns (P11/P16 Throw), Invitation nouns (P10), have-no fallbacks, danger `(Danger!)` kept. P16: Pay/Use verbs (145/253/67/130/133/173/237). P17: Stake/Swap/Return/Left (204/5/71/bulk). P18: Invitation/Enter/Fire (240/253/237). P19: Use-Sabito (289).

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
P9 loud: all END losses show `Lost X END. (END: {lw_end})`, arrow/fireseed/Sabito/healing consumes loud.

## QA gates

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full` + `qa_fuzz` + `qa_montecarlo` (all PASS exit 0: full 350/580/11 + fuzz walk240/350 info-only + UNIT20/20 + MC N2000 ALLOW12). Inventory stress caps verified (pack8/weapons2/meals8/gold50/arrow-loud11, no raw adds). Deferred: Boza multi-flask only (Laumspur P19 + steal-restore P18 + wager P17 done, see `decisions.log` `p19-qa`).

## Install + test checklist (handoff)

- [ ] `python ../tools/build.py --book 09 --with-media --with-eenk` green (SDE1700000000, flags3, .bin<3.375MB)
- [ ] Device: New hero (Superior pick3 + WM3 + kit) reaches sect1; Veteran (Principalin pick6 + WM6 + carry) reaches sect1
- [ ] Device: Bow leg (120→12→229), Fireseed leg (67→16), Sword leg (207→336), Ring leg (67→214), riddle 204→50, combo 241→326, shop 331, meal 175 (Hunt vs plain)
- [ ] Device: combat win/lose/evade/timeout (3/82/98/104), death→game_over, victory 239→350
- [ ] Deferred noted: Boza single souvenir (Laumspur R4 + steal-restore R3 + wager R2 fixed)
