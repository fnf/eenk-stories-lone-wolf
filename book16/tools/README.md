# book16/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

- `enrich_p1.py` — P1 combat/RNT coding (36 combat + 37 RNT sects;
  sect14 win_branch+evade, sect345 Deathstaff election).
- `enrich_p2.py` — P2 gates/takes/offers/losses/gold/basic meals/
  riddle diverts/readability split (sect105) coding; TODO 0.
- `enrich_p3.py` — P3 meal-variant upgrades (GH hunt-first loud prints
  x8 incl sect112 double-call) + retained Curing ticks (314) + restore
  actual-delta upgrades (sects46/58/89/117/155/207/293/335); no
  Alether/Wine machinery (0-census rulings, see `decisions.log` p3-*);
  Laumspur knot offers still none (WIZ wires the +4 dose in `rules.ink`
  combat-clone win exits + wizard grants; enrich_p3 rules-text ban on
  the 2 laumspur names lifted at WIZ, knot ban held).
- `enrich_p5.py` — P5 danger suffixes on ungated pure-death choice
  legs (`// P5:`; 1 leg sect235->141, 0 notices coded, fail-loud
  terminal/closure census audits; see `decisions.log` p5-*).
- `enrich_p6.py` — P6 illustrations/small media pass (`// P6:`; 20 large
  verified 1:1 + 24 small placements / 14 distinct inserted at figure
  position, PNGs copied to `build/full`; 0 sect-png specials).
- `enrich_p9.py` — P9 bow strict/label/loud audit (`// P9:`; census 43,
  BOW1 x14 fire gates, entry arrow erases x8 0-safe loud, GWM-Bow +5
  fired-gated sects120/198/301, sect330 pick-spend held, sect329 take
  gap asserted; see `decisions.log` p9-*).
- `enrich_p10.py` — P10 formal gate audit + sect329 take-list gap fix
  (`// P10:`; 56 new visibility-only gates with open fallbacks, sect329
  list takes coded, consumes/silver audits, sects236/93/345/60/SunLord
  rulings; see `decisions.log` p10-*).
- `enrich_p11.py` — P11 audit-only invariants (`// P11:` unused;
  PATCHES empty, writes nothing, fail-loud; structure/combat/RNT/
  danger/bow/gates/meals/loud/WIZ/media exact locks; P10 verdicts
  (a)-(n) in `decisions.log`; P10-fix sect21 gate coded, locks
  gates86/GM-plain35 superseding the original gates85 lock).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p5 -> enrich_p6 -> enrich_p9 -> enrich_p10 -> enrich_p11 -> fix_bold_cond -> compile -> qa
(qa_full + qa_fuzz + qa_montecarlo).
Pipeline complete through QA-GATE + R1+R2+R3 reviews (see `../README.md`).
