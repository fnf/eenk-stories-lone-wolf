# book10/tools — enrich passes (P10 review R7 P22)

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).
Order: pipeline `book.json` (P1: enrich_p1 after draft, P2: enrich_p2 after p1, P3: enrich_p3 after p2, P5: enrich_p5 after p3, P6: enrich_p6 after p5, P9: enrich_p9 after p6, P10: enrich_p10 after p9, P11: enrich_p11 after p10, P12: enrich_p12 after p11, P13: enrich_p13 after p12, P14: enrich_p14 after p13, P15: enrich_p15 after p14, P16: enrich_p16 after p15, P17: enrich_p17 after p16, P18: enrich_p18 after p17, P19: enrich_p19 after p18, P20: enrich_p20 after p19, P21: enrich_p21 after p20, P22: enrich_p22 after p21).

- `enrich_p1.py` — P1 combat/RNT (70 sids: 43 combat/44 blocks timed/temp/pre/double/immune/unarmed/halve/sequential/evade + 27 RNT 22 silent/5 loud Hunt/Animal/Invis/Curing/circles + arrow 0-safe; `// P1:` markers, fail-loud exit 1)
- `enrich_p2.py` — P2 gates/bulk (104 sids: 98 TODO + 6 extras; TODO107→0 declinable disc/rank/item gates + takes/limits + Lune/Kika econ + Bullseyes loop + meals + positional losses + honesty memory flags + sect1 split; `// P2:` + `// P2: split long` markers, fail-loud exit 1)
- `enrich_p3.py` — P3 meal/heal (11 explicit: 10 Hunt-first meals loud-END + 29 Blanket gate; generics Curing307 + Laumspur-post43 win-only + Alether-pre43; `// P3:` markers, fail-loud exit 1)
- `enrich_p5.py` — P5 danger/notices (7 legs/5 knots: 190x2+316x2 password twins + 114 + 221 + 246 Oede free-choice, max label 50/85; 3 notices 71/228 Sword/Bullwhip twins + 256 Bullwhip/light 0-divert unconditional; skips RNT6+gated8+combat1+victory1; `// P5:` markers, fail-loud exit 1)
- `enrich_p6.py` — P6 ills/small (24 placements/11 uniques: s1x2+s4x3+s6x5+s7x2+s8x3+s10x2+s11x3 reuse, K2x4 85/168/176/231 rest K1, xhtml figure-verified 1:1; 20 illN via draft kept + cover 480x800 EPUB kept + map skipped v1; `// P6:` markers, fail-loud exit 1)
- `enrich_p9.py` — P9 Bow strict held+arrow + Fire verbs (14: 8/22/26/52/59/67/121/131/153/155/213/283/319/329, 131 >=2) + arrow erases (10: 36/70/76/96/109/119/131/147/293 single + 344 2-shot honest, 0-safe) + loud END (26: 27 minus 29 P3). 45 sids.
- `enrich_p10.py` — P10 gates: 107 Psi-surge + 185 Bullwhip + rank 19/4/263 (Mentora/Principalin/Tutelary) + pack edge (265/340 0-safe) + 340 nothing-net + caps/flags audit. 5 sids.
- `enrich_p11.py` — P11 nouns: Rope 62/123 + Div 78/185 + Sword/Bullwhip/light/key/Dagger/Stornlands gates + Shield/Vashna carry-only + combat-revert audit. 4 sids.
- `enrich_p12.py` — P12 convert/steal + single-consume audit-only (Laumspur43/Alether44/Laumwort/Blanket/Rope/Kika/Lune, 0 patches).
- `enrich_p13.py` — P13 Vet carry/meal/label audit-only (Mentora7/WM7/weapons2/pack8/50GC/Special + Hunt-first10/Blanket29 + Curing307/heal43 xor, 0 patches).
- `enrich_p14.py` — P14 172 halve-END honest + timed8/capped0/evade5/temp6 audit. 1 sid.
- `enrich_p15.py` — P15 RNT verify 27/27 (loud4/silent23, mix_skip94) + arrow14 + global loud sweep + labels audit. 0 patches.
- `enrich_p16.py` — P16 R1 logic+labels: 16/44/66/284 arrow honesty (enemy fires, removed invented b10_use_arrow) + 218 wager opp double-0 auto-loss (4 dice tracked, player-first, 6 rolls + Lune-first + tie-push + exit29 kept) + pack edges 265/340 + roll-aware 340 + Bow/arrow/label audit. 5 sids.
- `enrich_p17.py` — P17 R2 takes+loud: 296 takes Sword/Dagger/Bow/Blanket/Quiver+3Arrows + 16 Lune + Leave loud (->155 kept, 271 pattern) + torch guards 256/145/277 + stash unused + honest/priority/swap/arrows/Left audit. 1 sid.
- `enrich_p18.py` — P18 R3 steal-restore/gates/RNT/labels audit-only (no mass-confiscation, stash unused, 340 covers all, P10/P11 gates + 346 Div/314 single/240/273 rank + 27/27 RNT + Fire verbs, 0 patches).
- `enrich_p19.py` — P19 R4 Laumspur/display/clears/loud/label audit-only (win-only43/pre44/Laumwort/Blanket/Rope/Kika/Lune + eff+delta/entry-dead5 + END27/loud4/silent23 + labels, 0 patches).
- `enrich_p20.py` — P20 R5 psi10/psychic2/304/172/286/54/capped4/RNT6/gates4/arrows2/340/265 (31 sids, `// P20:` markers).
- `enrich_p21.py` — P21 R6 Vashna 54/304 + END-first 340 (3 sids, `// P21:` markers).
- `enrich_p22.py` — P22 R7 honesty 200/65/222/306 + rank labels 140/206 (6 sids, `// P22:` markers).
