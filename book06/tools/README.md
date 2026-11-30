# book06/tools — enrich passes (P10 DONE, review4)

- `enrich_p1.py` — combat/RNT mechanics (28/28/22, TARGET/trap/capped/threshold; P10 155-R1/Bet-GC/arrow-loud).
- `enrich_p2.py` — gates+bulk (147 TODOs → 0, shops/ships/gamble/meals/nav, 212 20GC gate + P9 169/273/Bow6/253/111/266 + P10 307/offers4/borrowed/62/Wager-GC/Bow6-verify).
- `enrich_p3.py` — Alether/heal/meal + combat polish (threshold/win_branch_evade/Jakan-break/212 picker/Curing).
- `enrich_p5.py` — Sword-gating + Bow/Quiver/arrow strict + danger15 keys/16 legs/notices + 98 Bronin (P9; P10 209/loud/per-leg).
- `enrich_p6.py` — review1: 212 END-revert + 76/98 Short/Bone labels + Bow honesty + small 23 placements + P9 132/148/85/341/245 labels + P10 Fire-Bow/labels14/filecmp/danger-mirror.
- P7: Sold22 loud (76/98 22 legs).
- P8: review2 26 TARGET/trap + 155/Bronin/Laumspur + loud/labels + RNT ranges + small off-by-one + P1 idempotence (see decisions.log).
- P9: review3 gates8/dangers11/labels5/loud4/Bronin3 (see decisions.log p9-review3).
- P10: review4 Sword-double/155-R1/Vet-Bone + 209/307/offers4 + borrowed/arrow/62 loud + Fire-Bow/labels14 + QA/docs (see decisions.log p10-review4).
- P11: review5 Psi-TARGET/wield-one/presell/inn-gates/strands-Bow/meal-choice/threshold-prose/potion-list/labels/loud + vet-hygiene + QA/docs (see decisions.log p11-review5).

No p4 by design (rules-only: creation wizards + WM 3-pick + kit/carryover in `rules.ink`).
P6 also touches `rules.ink` (`// P6:` markers: b6_remove_helmet/chainmail/waistcoat).

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent when re-running full chain in pipeline order after `draft --force`; p1-after safe (P8 marker-keep), other out-of-order (p3-before-p2) unsupported (see decisions.log p1-idempotence).
