# Book 10 — The Dungeons of Torgar (10tdot)

P10 review R7 P22 wired (JSON 796973B 6abead8a deterministic x2 eenky-0.2.7, BIN 653504B flags3 <3.375MB, 43/44/27 combat/RNT hold + danger7/notice3 + MC PASS ALLOW18, TODO0). Fifth Magnakai book. 350 sections.

## Inputs (local-only, never commit)

`../Materials/10 - The Dungeons of Torgar/xhtml/en/xhtml/lw/10tdot/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text.
- `rules.ink` — committable per-book extensions (P1 real combat B09-pattern + b10_effective_cs WM/Psi/circles + Bow/ammo + venom/unarmed/win_rounds, B10WM empty-safe; P2 multi-slot pack + b10 takes/econ/flag VARs + meal/light/remove/stash helpers + weapon/bow offers; P3 Curing tick + Hunt/plain meals + Laumspur +4 win-only + Alether +2 pre-combat; P4 New 3/Superior + WM3 + kit 5/10 paged + Veteran 7/Mentora + WM7 + carry paged, 7-deep undo, steppers/paged <=8, @autocheckpoint zero manual; P5 no rules change, danger/notices/ills section-side only; P6 (P9-P15) no rules change, Bow/loud/gates/nouns/172-honest section-side only; P7 (P16-P19) no rules change, arrow/wager/takes section-side only, display/entry-dead already; P8 (P20) psychic_mult x2/x3 + halve_lloss INT + 25 exit clears (81/254/172, 3086L); P9 (P21) Vashna 1-hand/WM/armed/force/gate + 54/340 (3098L); P10 (P22) no rules change, honesty/labels section-side only, VAR dead kept (3098L). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`. Pipeline: gen_crt→ingest→draft→enrich_p1→enrich_p2→enrich_p3→enrich_p5→enrich_p6→enrich_p9→enrich_p10→enrich_p11→enrich_p12→enrich_p13→enrich_p14→enrich_p15→enrich_p16→enrich_p17→enrich_p18→enrich_p19→enrich_p20→enrich_p21→enrich_p22→fix_bold_cond→compile→qa.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json` 796973B 6abead8a inkVersion21 deterministic x2 eenky-0.2.7 + `.bin` 653504B flags3 auto SDE1700000000 CLI <3.375MB + `.media` 726523B/33 ENKM + `.eenk` 661605B SDE-pinned, 20 ills + 11 smalls + cover 480x800 196085B EPUB + thumb).
- `tools/` — committable enrich passes, per-book op lists by design (must not embed book text). P1: `enrich_p1.py` (70 sids combat/RNT, `// P1:` markers). P2: `enrich_p2.py` (104 sids gates/bulk, `// P2:` markers). P3: `enrich_p3.py` (11 explicit meals/cost + Curing307 + Laumspur-post43 + Alether-pre43, `// P3:` markers). P5: `enrich_p5.py` (7 legs/5 knots danger + 3 notices, `// P5:` markers). P6: `enrich_p6.py` (24 placements/11 uniques small, `// P6:` markers). P9: `enrich_p9.py` (45 sids Bow/loud, `// P9:` markers). P10: `enrich_p10.py` (5 sids gates, `// P10:` markers). P11: `enrich_p11.py` (4 sids nouns, `// P11:` markers). P12: `enrich_p12.py` (audit-only, 0 patches/0 markers). P13: `enrich_p13.py` (audit-only, 0 patches/0 markers). P14: `enrich_p14.py` (1 sid 172-honest, `// P14:` markers). P15: `enrich_p15.py` (verify-only, 0 patches/0 markers). P16: `enrich_p16.py` (5 sids arrow4/wager1, `// P16:` markers). P17: `enrich_p17.py` (1 sid 296-takes, `// P17:` markers). P18: `enrich_p18.py` (audit-only, 0 patches/0 markers). P19: `enrich_p19.py` (audit-only, 0 patches/0 markers). P20: `enrich_p20.py` (31 sids psi10/psychic2/304/172/286/54/capped4/RNT6/gates4/arrows2/340/265, `// P20:` markers). P21: `enrich_p21.py` (3 sids 54/304/340 Vashna+END-first, `// P21:` markers). P22: `enrich_p22.py` (6 sids 200/65/222/306 honesty + 140/206 rank labels, `// P22:` markers). All idempotent argless.
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite. P10: p8 off, MC on, expects final 43/44/27 + danger7/notice3 + mix_skip94 + focus1 + orphan_allow[30] + MC capped4/winbranch4/double1 + ALLOW18 (R7 hold; ALLOW +81/254/349 logged).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 10`) or `python ../tools/build.py --book 10 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 10` → `../tools/ingest.py --book 10` → `../tools/draft.py --book 10 --force` → `tools/enrich_p1.py` → `tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py` → `tools/enrich_p9.py` → `tools/enrich_p10.py` → `tools/enrich_p11.py` → `tools/enrich_p12.py` → `tools/enrich_p13.py` → `tools/enrich_p14.py` → `tools/enrich_p15.py` → `tools/enrich_p16.py` → `tools/enrich_p17.py` → `tools/enrich_p18.py` → `tools/enrich_p19.py` → `tools/enrich_p20.py` → `tools/enrich_p21.py` → `tools/enrich_p22.py`
→ `../tools/fix_bold_cond.py --book 10` → `build/full/book10_full.ink` → `inklecate -o .json` (eenky 0.2.7) → `inkcpp_cl -o .bin` (eenky 0.2.7) → QA (`python ../tools/qa/qa_*.py --book 10`)
→ `build.py --with-media --with-eenk` for `.media` + `.eenk` ZIP (official CLI, no GUI needed) → install via eenky Device Manager USB or copy `.bin`+`.media` to SD `/stories/lonewolf10/` (see `../TOOLCHAIN.md`). GUI one-click `.eenk` remains a fallback.
Re-running the draft wipes enrich output; always re-run enrich passes after.
Note: indented `**bold**` inside `{...}` must be written with the empty-string guard (inklecate v1.1.1 parses bare `**` as nested choice, ERROR); bare `**` at col-0 is a silent phantom choice. `../tools/fix_bold_cond.py` guards all (engine+rules+sections) after enrich; draft/enrich emit bare intentionally, new prints should still prefer the guarded form.
Compilers: set `$INKLECATE` + `$INKCPP_CL` (eenky 0.2.7 inklecate_win + inkcpp_cl); `$SOURCE_DATE_EPOCH=1700000000` pins header/zip (0 fails ZIP pre-1980).

## Choice style (P3 rule, inherited from Book 1/2/3/4/5/6/7/8/9)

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

Link-graph resolve, no orphans/softlocks, auto-play fuzz, combat Monte Carlo, save/load, e-ink readability. See `../TOOLCHAIN.md` + `../tools/qa/README.md`. This book's QA list (`book.json`): `qa_full` + `qa_fuzz` + `qa_montecarlo` (P10: full PASS 350/535/533/16term 43/44/27 orphans0[allow30] todo0 readability max37.0/sect1 36.4 mech0/0 danger7/notice3 bold0 heal307/43, fuzz PASS 307/350 0softlocks 27/27 UNIT FULLY_GATED[] GATED_ONLY[190,192,203,205,261,336], MC PASS 44/43/ev5/dbl1/temp6/cap4/win4 ALLOW18 FAILMID18).

## Install + test checklist (handoff)

- [ ] `python ../tools/build.py --book 10 --with-media --with-eenk` green (SDE1700000000, flags3, .bin<3.375MB)
- [ ] Device: New hero (Superior pick3 + WM3 + kit) reaches sect1; Veteran (Mentora pick7 + WM7 + carry) reaches sect1
- [ ] Device: combat win/lose/evade/timeout, death→game_over, victory→350
- [ ] Deferred: 28 R1 approx whole (needs win_branch_temp) + signals TODO + map v1 + orphan30 allow + positional/distinct-types + Stornlands VAR dead kept (pre-existing); P10 done R7 via P22, no other deferred
