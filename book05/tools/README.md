# book05/tools — enrich passes (P11 DONE, Issue #3 RNT loud)

- `enrich_p1.py` — combat/RNT mechanics (39/39/34).
- `enrich_p2.py` — gates+inventory (125 TODOs → 0, puzzles 58/331, confiscate/sword/bleed wiring).
- `enrich_p3.py` — Alether/heal/meal (offer_alether 39/39, heal-post, meal-after Laumspur).
- `enrich_p5.py` — Sword-gates + danger + notices + readability splits.
- `enrich_p6.py` — review1: bleed-every-section + prints/labels + Mace !Sword gate.
- `enrich_p7.py` — review2: gates (79/188/265/305/30/391) + Arrow-auto + actual-delta + labels.
- `enrich_p8.py` — review3: deducts (22/278/354/371) + gates (122) + pickups/shop (182/388) + bare-hands 91 + bleed-cure/kourshah/jakan + labels.
- `enrich_p9.py` — review4: 156/161 + 63/14/310/333/19 + prints/labels/meal + 162 info.
- `enrich_p10.py` — review5: 270/253/56/162/353 + loud/gates/labels + 200/160/69 + 127/win_branch/325/166.
- `enrich_p11.py` — Issue #3 follow-up: RNT loud 23/127/372 (pre-1/branch -1, 0 diverts).

No p4 by design (rules-only: creation wizards + vet carryover in `rules.ink`).
P6 also touches `rules.ink` (`// P6:` markers: erase/restore/armed/Laumspur/331/guards).
P7 also touches `rules.ink` (`// P7:` markers: trap-dead/shop-refund/choose-loss/armoury).
P8 also touches `rules.ink` (`// P8:` markers: bleed-cure/kourshah/weapon-wrappers/capped-hygiene/2evade-cleanup).
P9 also touches `rules.ink` (`// P9:` markers: Jakan-Arrow/loss-gating/Special-B5/count/2evade/sword/dart).
P10 also touches `rules.ink` (`// P10:` markers: bleed-print/shops/Alether/loss/weapon/cure/guards/388/win_branch/wizards/comments).

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).
