# Book 11 — The Prisoners of Time (11tpot)

R3 review fixes: 3 behavior (5/203optional/338Fireseed/231plain) + hygiene10 + keeps5/defer1 green (JSON 765967B 5cb4c159 SDE1700000000 eenky-0.2.7, BIN 624560B flags3 <3.375MB, 40/40/29 hold + danger3/notice1 + MC39 ALLOW18-hold + TODO0 + fuzz299/MC PASS). R2 6+15 JSON763857B d78314ac BIN622752B. R1 15 JSON762511B d1a143e1 BIN621696B. P6 JSON755019B e8322b94 BIN616912B. Sixth Magnakai book. 350 sections.

## Inputs (local-only, never commit)

`../Materials/11 - The Prisoners of Time/xhtml/en/xhtml/lw/11tpot/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (P1 40-combat/29-RNT + WM/Bow/psi/circles/venom; P2 pack/meals/light/offers/flags; P3 Curing/meals/Laumspur/Haina/Flask + New3/Scion8 wizards; chrono-P4 section-side only (logical-P4 wizards); P5 rank bonuses Scion-WM+4/unarmed-1 Mentora-missile+2 + threshold B6-7arg + R1 Fireseed/Ironheart-WM/mind-gate/WM-stale/parity + R2 Ironheart-armed/rings-note/Tutelary-helper/P1-R1-retags + R3 heal-loud/P20-retag/P4-disambig 2943L). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`. Pipeline: gen_crt→ingest→draft→enrich_p1→enrich_p2→enrich_p3→enrich_p5→enrich_p6→enrich_p9→enrich_p10→enrich_p11→fix_bold_cond→compile→qa.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json` 765967B 5cb4c159 inkVersion21 deterministic eenky-0.2.7 + `.bin` 624560B flags3 auto SDE1700000000 CLI <3.375MB + `.media` 742401B/34 ENKM 5f65d190 + `.eenk` 648175B SDE-pinned CLI, 20 ills + 12 smalls/14 placements + cover 480x800 143858B EPUB + thumb).
- `tools/` — committable enrich passes, per-book op lists by design (must not embed book text). P1: `enrich_p1.py` (69 sids combat/RNT R1-201optimistic+R2-BoneSword, `// P1:` markers). P2: `enrich_p2.py` (75 keys incl58 gates/bulk+split-op R1-Fireseed/231Hunt→plainR3/73INT/198toolkit/267cap/277drink/246triple+R2-119optional/129optional/210forced/338Somm+R3-5/203optional/338Fireseed, `// P2:` markers). P3: `enrich_p3.py` (12 sids meals5Hunt/3plain-R3/costs + Curing310 + heal-post40-thresholdR1, `// P3:` markers). P5: `enrich_p5.py` (3 legs/3 knots danger + 1 notice, `// P5:` markers). P6: `enrich_p6.py` (14 placements/12 uniques small, `// P6:` markers). P9: `enrich_p9.py` (36 sids Bow/loud/arrow/Rod-R1hadgate, `// P9:` markers). P10: `enrich_p10.py` (28 sids gates/consumes R1-hiddenrank10+R2-34branch-Somm+R3-35branch-Fireseed, `// P10:` markers). P11: `enrich_p11.py` (audits generic350-R3-5Leave-231plain, no markers emitted). All idempotent argless.
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. R3: p8 off, MC on (39/39/ev3/temp8/winbranch1/thresh4 + ALLOW18), expects 40/40/29 + danger3/notice1 + mix_skip75 + focus58 (P5 data, P6/R1/R2/R3 no change).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 11`) or `python ../tools/build.py --book 11 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 11` → `../tools/ingest.py --book 11` → `../tools/draft.py --book 11 --force` → `tools/enrich_p1.py` → `tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py` → `tools/enrich_p9.py` → `tools/enrich_p10.py` → `tools/enrich_p11.py`
→ `../tools/fix_bold_cond.py --book 11` → `build/full/book11_full.ink` → `inklecate -o .json` (eenky 0.2.7) → `inkcpp_cl -o .bin` (eenky 0.2.7) → QA (`python ../tools/qa/qa_*.py --book 11`)
→ `build.py --with-media --with-eenk` for `.media` + `.eenk` ZIP (official CLI, no GUI needed) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf11/` (see `../TOOLCHAIN.md`). GUI one-click `.eenk` remains a fallback.
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.
Compilers: set `$INKLECATE` + `$INKCPP_CL` (eenky 0.2.7 inklecate_win + inkcpp_cl); `$SOURCE_DATE_EPOCH=1700000000` pins header/zip (0 fails ZIP pre-1980).

## Choice style (P3 rule, inherited from Book 1/2/3/4/5/6/7/8/9/10)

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

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full` + `qa_fuzz` + `qa_montecarlo` (R3: full PASS 350/531/530/13term 40/40/29 orphans0 todo0 readability max34.9/sect58 25.9 mech0/0 danger3/notice1 bold0 heal310/40, fuzz PASS 299/350 SOFTLOCKS0 29/29 UNIT FULLY_GATED[] GATED_ONLY[17,19,127,287]-BowRNT, MC PASS 39/39/ev3/temp8/win1/thresh4 ALLOW18 FAILMID18-hold).

## Install + test checklist (handoff)

- [x] `python ../tools/build.py --book 11 --with-media --with-eenk` green (SDE1700000000, flags3, .bin<3.375MB, JSON 5cb4c159 R3 idempotent-clean generic350)
- [ ] Device: New hero (Superior pick3 + WM3 + kit) reaches sect1; Veteran (Scion pick8 + WM8 + carry) reaches sect1
- [ ] Device: combat win/lose/evade/timeout, death→game_over, victory→350; meal/END-loss/heal paths; save/rewind/scroll
- [ ] Deferred: plain-disc OPENs19 R1-kept-R3 + rings ungranted-still-R3 (no take, 270 0-safe) + serpent12/168 keep-4-R3-DEFER + Bow-RNT 0-safe-R1-kept + 298 MC-unparsed + 073INT/234herb/261timing KEEP + 026/264 labels84/85 pass + 294gated/forced-death/40choice/339cover KEEP + wager n/a + stash unused + map v1; R3 done, engine/shared untouched, no commit/push
