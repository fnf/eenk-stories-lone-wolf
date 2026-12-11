# book23/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run) —
once re-derived per phase; see P0 note below.

Final state (Dec 11, P6+QA-GATE+R3): `enrich_p1.py` RE-DERIVED for B23 (puzzle diverts
sect113 Answer240->240 wrong203 kept, sect178 Answer75->75 wrong258
kept, sect306 Answer211->211 wrong275 kept; no B22 sect251-style
footnote leg — full-book footnote scan found no B23 analogue).
`enrich_p2.py` RE-DERIVED for B23 at P2 (Sentinel/discipline/item/gold
gates, takes/erases, Lune-unit pouch cap200 via b23_gain_lune/
b23_pay_lune, shop166/loot246, asterisk confiscation, RNT bands x40,
forced meals x25, drains/restores + readability splits x20; R1 one-shot loot/exch37 budget/farm32 gate/confiscation snapshot + R3 sect153 ticket erase added later; see
`../decisions.log` p2-*/r1-*/r2-*/r3-*). `enrich_p3.py` RE-DERIVED for B23 at P3
(meal loud prints x24 GH-exempt + sect1 Caeno gate + generic Curing
x333 + wizard census asserts incl. variable veteran builder
(New Senior5 / 1-completion Superior6 / 2-completion Sentinel7,
Lune conversion x4, improved flags-only); see `../decisions.log`
wiz-*/p3-*). `enrich_p4.py` RE-DERIVED at P4 (media56 inserts + bow-strict fire gates x5/spends x5 + sect118 notice, danger census {}) and `enrich_p5.py` RE-DERIVED at P5 (combat specials: Karvas whole/timed +5, immunity F1x4/F3x2, cannot-evade x3, sect60 single-round, sect216 unarmed, Bandits win-rounds, named Kai triggers, Alether x17, gate audit +4 legs; TODO 19 -> 0; see `../decisions.log` p4-*/p5-*). `enrich_p6.py` RE-DERIVED at P6 AUDIT-ONLY (PATCHES empty at P6: source possess audit found no residual gate; 1246 fail-loud final locks after R1+R2+R3 incl. gated81 census, combat17/RNT40, Lune txns, VAR206 census, media56, QA-GATE directed/MC finals + R1/R2/R3 review lock blocks (R3: pool-completeness, DAG + confiscation-window locks); stale TODO-word comments in enrich_p2/p5 reworded at P6 per B22 precedent; see `../decisions.log` p6-*/qa-*/r1-*/r2-*/r3-*).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
