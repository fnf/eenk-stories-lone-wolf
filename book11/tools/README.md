# book11/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).
Order: pipeline `book.json` (enrich_p1 then enrich_p2 then enrich_p3 then enrich_p5 then enrich_p6 then enrich_p9 then enrich_p10 then enrich_p11 after draft).

- `enrich_p1.py` — P1 combat/RNT (69 sids: 40 combat/40 blocks threshold4 B6-7arg/timed1/temp8/pre3/double1/immune22/unarmed2/venom2/mind1/evade4-R1-201optimistic+R2-201BoneSword + 29 RNT 25 silent/4 loud disc7/circle3/item2/bow6 + arrow 0-safe; `// P1:` markers, fail-loud exit 1)
- `enrich_p2.py` — P2 gates/bulk (75 keys incl58: 70 TODO + 2 Baylon extras 154/298 + 3 Fireseed 2/272/331; disc11/rank1 Rope1/light2/Bow3 + takes14/limits + meals8-Hunt5/plain3-R3 + econ0 + positional3-INT73-R1 + restores4 + honesty1 + split58-op + R1-198toolkit/267cap/277drink/246triple/Fireseed+R2-119optional/129optional/210forced/338Somm+R3-5/203optional/231plain/338Fireseed; `// P2:` markers + `// P2: split long`, fail-loud exit 1)
- `enrich_p3.py` — P3 meal/heal (12 sids: 8 meals 5 Hunt/3 plain R3 Senara+3 loud + 4 costs 118/217/313 gated + 234 Laumspur-gated; generics Curing310 + heal-post40 triple Laumspur/Haina/Flask win-only + R1-threshold4-win-or-threshold + R3-print-gated, no Alether; `// P3:` markers, fail-loud exit 1)
- `enrich_p5.py` — P5 danger/notices (3 legs/3 knots: 67+132 surrender twins + 126 stay, max label 58/85; 1 notice 234 Laumspur 0-divert unconditional; skips RNT6+gated7+combat5+victory1+END-loss12+/puzzle2 + R3-P2-only-split; `// P5:` markers, fail-loud exit 1)
- `enrich_p6.py` — P6 ills/small (14 placements/12 uniques: s3x2+s7x2 reuse, K2x3 25/188/315 + K5x1 345 rest K1, xhtml figure-verified 1:1; 20 illN via draft kept + cover 480x800 EPUB kept + map skipped v1 + R3-MARKER-note; `// P6:` markers, fail-loud exit 1)
- `enrich_p9.py` — P9 Bow/loud (36 sids: Bow strict held+arrow 10 + cover held-only 339 + arrow erases 6 sole-inbound + Rope noun + loud END 19 + 146 END-first + 191 Rod destroy-R1hadgate; danger3/notice1 preserved; `// P9:` markers, fail-loud exit 1)
- `enrich_p10.py` — P10 gates (28 sids: 168 meals4 + 12 consume4 + 40/54 Sword + 280 Rod + 285 Curing + rank 190/247/26/165/340/86/14/88/125/65 + R1 20/48/275/348/117/228/161/215/301/343 + 234 label + 338 quiver-arrows-35branch-SommR2-FireseedR3; fallbacks open; caps/rank-fns/no-fully-gated audits generic30; `// P10:` markers, fail-loud exit 1)
- `enrich_p11.py` — P11 audits (0 sids patched: takes20-R3-5/203optional + single-consume40 + Vet21+Fireseed-R1 + meals8-Hunt5/plain3-R3 + Curing310/heal40 + timed1/threshold4/capped0/evade4/temp8 + RNT29 + missile6 + psychic/mind/venom/unarmed/immune + Vashna0/rings0/wager0/stash0 + global labels; generic350 audit-only, fail-loud exit 1)
