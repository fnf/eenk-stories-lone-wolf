# book15/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

- `enrich_p1.py` — P1 combat/RNT coding (34 combat + 35 RNT sects;
  WIZ refinements: sects59/289 true Sun-Knight guards, sects121/297
  Strength election coding).
- `enrich_p2.py` — P2 gates/takes/offers/losses/basic meals/numbered
  diverts/footnote mechanics/readability splits (TODO 97 -> 0).
- `enrich_p3.py` — P3 meal hunt-first loud prints, restore actual-delta
  upgrades, Curing-loss re-verifies + generic sweeps (Curing ticks 316,
  Laumspur post-combat offers 34, Alether pre-combat offers 33 (sect244 excluded R1)).
- `enrich_p5.py` — P5 danger suffixes on ungated pure-death choice legs
  (sects209/291; 0 entry notices coded, candidates fail the
  single-item test) + terminal/death-only-closure census audits.
- `enrich_p6.py` — P6 illustrations/small media pass (`// P6:`; 20 large
  verified 1:1 + 24 small placements / 14 distinct inserted at figure
  position, PNGs copied to `build/full`; 0 sect-png specials).
- `enrich_p9.py` — P9 bow strict/label/loud audit (`// P9:`; census 56
  bow sects partitioned, BOW1 fire gates x11 + BOW3 x2 inbound at 47/343->180 (R1),
  0-safe entry arrow erases x9, sect270 GWM-Bow +5; silver-bow sync
  verified, already coded at WIZ).
- `enrich_p10.py` — P10 formal discipline/possession/Sommerswerd gate
  audit + consumes audit + silver-retention ruling (`// P10:`; GM legs
  26 formalized visibility-only with open fallbacks, retained 0,
  Somm/SilverRod/rank/END-safe legs x1ea, danger legs kept open).
- `enrich_p11.py` — P11 audit-only invariants, fail-loud (`// P11:` harness
  parity, PATCHES empty, writes nothing; 350 knots/497 diverts, combat34,
  RNT35, danger2/notice0, bow56, gates67, meals23, loud census, WIZ/media44,
  MC/directed QA-GATE locks: directed b15_gm,
  helm True cs2/end0, other checks held False).
Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p5 -> enrich_p6 -> enrich_p9 -> enrich_p10 -> enrich_p11 -> fix_bold_cond -> compile -> qa
(qa_full + qa_fuzz + qa_montecarlo).
Later phases add `enrich_pN.py` passes here, wired into `book.json`
`pipeline` after draft and before fix_bold_cond.
