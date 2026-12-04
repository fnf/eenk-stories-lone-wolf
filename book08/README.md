# Book 8 — The Jungle of Horrors (08tjoh)

P15 DONE RNT presentation (Issue #3 follow-up, verify 16/16 + loud sweep 0). Full-auto Inkle-like Ink port complete. JSON 862394B 686c432c (deterministic x3, eenky 0.2.7). Third Magnakai book. 350 sections.

## Inputs (local-only, never commit)

`../Materials/08 - The Jungle of Horrors/xhtml/en/xhtml/lw/08tjoh/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (4045L: combat family + Bow strict + ranks + circles + kit/wizards + pack/offers + healing + P10 R1/Psi/Tutelary/SilverBow-Helm-Mace/quiver + P11 Alether+2/towel/comments/flask + P12 Tutelary-fix/Bow-loss/offer-guard/reserved + P13 Alether-pre/meals-tail/Vet-Lantern-Oede/Back-chain/reserved + P14 win_branch-timeout + P15 no-change). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`. Pipeline: gen_crt→ingest→draft→enrich_p1→p2→p3→p5→p6→p9→p10→p11→p12→p13→p14→p15→fix_bold_cond→compile→qa.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json` 862394B 686c432c inkVersion21 deterministic x3 eenky-0.2.7 + `.bin` 694752B 055db34f flags3 + `.media` 789741B/33 f4d831e4 + `.eenk` 690467B 650ae9af SDE1700000000 CLI `--with-media --with-eenk`).
- `tools/` — committable enrich passes, per-book op lists by design (must not embed book text). P1 combat/RNT (53), P2 gates/bulk/riddles/splits (89+2), P3 meal/heal (7), P5 danger/notices (2+9), P6 small (13), P9 review strict/labels/loud (67), P10 review2 gates/caps/jar/notice (31+36), P11 review3 Sword/Pass/choices/toolkit/combat/loud/labels/caps (18), P12 review4 consume/Bow/Sack/Map/labels (19), P13 review5 Alether/214/Ring/Vet/269/labels/dup (15+generic38), P14 review6 13/258/316/269 (4), P15 RNT presentation verify16/16+loud0. All idempotent argless.
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. Expects 37/39/16, danger9/notice3, MC ALLOW11 enabled, gated52.

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 08`) or `python ../tools/build.py --book 08 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 08` → `../tools/ingest.py --book 08` → `../tools/draft.py --book 08 --force` → enrich_p1 → enrich_p2 → enrich_p3 → enrich_p5 → enrich_p6 → enrich_p9 → enrich_p10 → enrich_p11 → enrich_p12 → enrich_p13 → enrich_p14 → enrich_p15
→ `../tools/fix_bold_cond.py --book 08` → `build/full/book08_full.ink` → `inklecate -o .json` (eenky 0.2.7) → `inkcpp_cl -o .bin` (eenky 0.2.7) → QA (`python ../tools/qa/qa_*.py --book 08`)
→ `build.py --with-media --with-eenk` for `.media` + `.eenk` ZIP (official CLI, no GUI needed) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf08/` (see `../TOOLCHAIN.md`). GUI one-click `.eenk` remains a fallback.
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.
Compilers: set `$INKLECATE` + `$INKCPP_CL` (eenky 0.2.7 inklecate_win + inkcpp_cl); `$SOURCE_DATE_EPOCH=1700000000` pins header/zip (0 fails ZIP pre-1980).

## Choice style (P3 rule, inherited from Book 1/2/3/4/5/6/7)

Body prose stays faithful; choice labels show the core action only:
strip conditional-wish prefixes and turn/go-to-number suffixes
(no section numbers in labels), capitalize first letter, keep labels
distinct per knot. Gating conditions and diverts unchanged.
See `decisions.log` (`pilot | choice_style` in Book 1/2/3).
P9 honesty: Bow/Fireseed verb/noun labels, have-no fallbacks, Laumspur-inclusive healing, Prefer-strip, danger `(Danger!)` kept.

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
P9 loud: all END losses show `Lost X END. (END: {lw_end})`, arrow/fireseed/healing consumes loud.

## QA gates

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full` + `qa_fuzz` + `qa_montecarlo` (all PASS exit 0: full 350/573/19 gated52 + fuzz 287/350 walk14/16+UNIT16/16 + MC N2000 ALLOW11). Inventory stress caps verified (pack8/weapons2/quiver6x2/meals8/gold50). Loop11 raw@168 ≤8 visible stepper .bin-OK. B1-7 regression PASS.

## Install + test checklist (handoff)

Install: eenky Device Manager USB with `.eenk`, or manual SD: copy `book08_full.bin` + same-basename `book08_full.media` to `/stories/lonewolf08/` (FW scans depth≤2). Do NOT copy `.eenk` as-is to SD (unpack first).
Test: New Superior (Bow+Arrows, Fireseeds3, Laumspur1) → 272 Bow 28 RNT + Fireseed 207 consume; 125 second-Arrow 90 erase; 132 Fireseed 15 crush; 216/344 Div 142; 184/291 Nexus 345; 276 Path 227; 190/288 Curing 146/156; 261/268/317 healing 349/178/331 consume; 258 dive 27 vs hand-weapon 75 danger; 31/132/142/211/216/258/283/337/344 danger + 211/258/283 notices; P10 gates Div8/Path2/Invis/Animal/Hunt/Psi2/ranked6 + 123 Fireseed/194 light/204 Map/305 Bow2 + 214 labels + 130 Jako flag; P11 Sword 60/113/189/275 + Lodestone 348 + Pass 14 + 305 Fire-vs-Fight + 242 swap menu + 269 toolkit loss + 287 double + Alether +2 + 83/97 loud + 49/130/135 labels + 201 full + 168 SilverBow block; P12 single-potion 331/349/178/156 + 87/269 Bow-kept + 269 Mace + 258/187 Bow loud + 89/299 board + 214 Short-Sword/Mace + 143 Pass + 37 Ask + 194 light + 64/321 multi-Sack + 306 Map/Meal + 312 Scroll + 168 1-arrow; P13 Alether pre-offer (38, 74 excluded) + 214 gates/fallback + 116 gate + 316/242 have-ring + 269 meal/message + 135/107 labels + 87/42/228/191/202 guards + 13/74 revert; P14 13 total6 abort + 258 Mace/Spear gate + 316 cannot-afford swap + 269 Map comments; P15 RNT stakes16/16 + You-pick16/16 + END18/86 + arrow5 loud; Vet SilverBow/Helm/Mace/Lantern/Oede carry; riddles 112/126/141/338 number-entry; shop 168 2-per-1C/2nd-quiver + 201 cap + jar37; 100 Lorestone restore; combat evade 38/110/205/323/339/346; readability (sect1/350 paging); saves in `/.eenk_saves/`.
Known approximations: 71 future -3 out-of-scope, 156 2-day abstracted, 139 sell-keep, 269 toolkit10 Sword-last armor-END-retained, 349 rack+carried (+ P10: 214 weapon gates, 74 psychic stack, halve rounding deferred; P11: jar/Adgana/dead reserved, 42 auto-take, 4/161 source-faithful; P12: 269 Pass-kept, Oede carryover-only, 145 clamp, Special-12/Vet-quiver deferred; P13: 214 gates lifted, Oede Vet-carry, 74 Alether excluded; P14: 13 total6 abort fixed, 258/316 gates tightened; P15: RNT presentation verify, no new defers). Arrow 2-per-1C fixed P10, 1-arrow top-up P12. See `decisions.log` p9-defer + p10-defer + p11-defer + p12-defer + p13-defer + p14-defer + p15-defer.
