# book09/tools — enrich passes (R4 final)

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).
Order: pipeline `book.json` (p1→p2→p3→p5→p6→p9→p10→p11→p12→p13→p14→p15→p16→p17→p18→p19).

- `enrich_p1.py` — combat/RNT wiring (60 sids: 38 knots/42 blocks + 20 RNT).
- `enrich_p2.py` — gates/bulk/riddles/splits (145 sids + 4 splits: disc/item gates, takes, Lune, steals, riddles 115/204/241-combo).
- `enrich_p3.py` — meal/heal (5 explicit + Curing312 + heal-post38: Hunt-split vs plain, Laumspur win-only).
- `enrich_p5.py` — danger/notices (3 notices + 5 danger legs).
- `enrich_p6.py` — small illustrations (20 placements, 12 uniques).
- `enrich_p9.py` — review: Bow strict held+arrow + Fire verbs (6) + Animal noun + arrow erases (3) + loud END (22). 32 sids.
- `enrich_p10.py` — review2: 134 Psi-rank + 100/193 Invitation + 91 pack1 edge + 261 nothing-net + caps/flags audit (33 checks). 5 sids.
- `enrich_p11.py` — review3: Fireseed nouns (3) + Sword/Ring/Mirror/light/item gates + combat-revert audit.
- `enrich_p12.py` — review4: 29 Sabito convert + 273 Firesphere/Map steal + single-consume audit. 2 sids.
- `enrich_p13.py` — review5: Vet carry/ring/meal/label audit-only (43 checks, 0 patches).
- `enrich_p14.py` — review6: 184 2-shot honest + timed/capped/evade audit. 1 sid.
- `enrich_p15.py` — RNT presentation verify 20/20 (loud3/silent17) + global loud sweep + labels audit. 0 patches.
- `enrich_p16.py` — R1: 91-pack6 + 201-roll-aware + 273-second + 204-single + 261-coin/split + 29-full + 177-Bow + labels (145/253/237/67/130/133/173). 14 sids.
- `enrich_p17.py` — R2: 204-wager/50/302 + Torch4 + 201/273/235-honest + 261-priority + 177/13/58-arrows + 5-swap + 71-label + bulk-Left6. 20 sids.
- `enrich_p18.py` — R3: 201/273-stash/155-restore + 240-gate + 346-clear + 314-escape + labels (253/237). 8 sids.
- `enrich_p19.py` — R4: Laumspur-honesty + display/clears + loud (177/25/29/346/261) + label (289). 6 sids.
