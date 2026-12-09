# book12/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

Order: pipeline `book.json` (enrich_p1 -> enrich_p2 -> enrich_p3 -> enrich_p5 -> enrich_p6 -> enrich_p9 -> enrich_p10 -> enrich_p11 after draft, before fix_bold_cond).

- `enrich_p1.py` — P1 combat/RNT (105 sids: 65 combat [47 plain + 12 temp + 6 win_branch; immune15 MB-only + 6 both, psychic-x2 5, unarmed 9, timed-win 7, venom-wound 3, flat 2, ignore-losses 2, permanent 1, no-damage 1, Helshezag-perm 4, pre-loss 5, evade 9] + 40 RNT [9 auto-silent + 27 hand-silent + 4 cost-loud; bow 5, gate 74 mix_skip]; `// P1:` markers, fail-loud exit 1)

- `enrich_p2.py` — P2 gates/bulk (86 sids: 73 TODO sids + 11 extras [Somm 22/83/104/170/342, bow 5/231/259/264, 238, 220] + sect317 armoury (R2: weapon/bow/arrow/rope/herbs takes) + sect308 search offers (R3: Key/Cube on non-Divination leg); declinable discipline/rank/item/Kika/Gold/Medal gates + pack/special/weapon/bow takes + Kika/stake + wearables/Adgana/Helshezag + meal-structure-only [eat logic P3] + splits 94/166; `// P2:` markers, fail-loud exit 1)

- `enrich_p3.py` — P3 meals/heal/costs (12 sids: 8 meals [6 Hunt 36/137/157/174/271/284 + 2 plain 144/338] + Gnallia 93 eat-note + sect13/183 explicit fixed losses + sect50 restore (R3); generics Curing285 + heal-post65 Laumspur win-only + loud18 fixed losses; `// P3:` markers, fail-loud exit 1)

- `enrich_p5.py` — P5 danger (15 sids, 16 legs: ungated choice -> pure death terminal `(Danger!)` suffix, 0 divert; gated have-trap 8 + forced 12 skipped (R1 tally fix incl. 76/69); notices 0 coded; `// P5:` markers, fail-loud exit 1)

- `enrich_p6.py` — P6 ills/small (22 placements/12 uniques: s4x5+s10x4+s5x3+s7x2 reuse, K2x3 196/200/229 + K3x1 100 rest K1, xhtml figure-verified 1:1; 20 illN via draft verified 1:1 + cover 480x800 EPUB kept + map skipped v1; `// P6:` markers, fail-loud exit 1)

- `enrich_p9.py` — P9 review (19 sids: Bow strict held+arrow 15 legs + held-only aim/attempt 2 legs, arrow erases at 5 sole-inbound targets, loud-END sweep verified 0 new; `// P9:` markers, fail-loud exit 1)

- `enrich_p10.py` — P10 review2 (31 sids: hidden-rank gates 21 + circle 2 + possession 9 legs incl Fireseed consume at 302, sect181 label fix, sect61 fighter legs stake>=10-gated (R1, supersedes OPEN); danger legs kept ungated-coded; `// P10:` markers, fail-loud exit 1)

- `enrich_p11.py` — P11 audit-only (no markers emitted: takes/divert-preservation/Vet/meals/heal-xor/timed/evade/RNT/dead-clears/danger16/smalls/MC-allow invariants, generic counts printed; fail-loud exit 1)

Later phases add further enrich passes in `book.json` pipeline order after draft and list each
here with its `// Pn:` marker.
