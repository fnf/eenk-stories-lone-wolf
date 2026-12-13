# book25/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run) —
once re-derived per phase; see phase notes below and `../decisions.log`.

Final state (Dec 11, P6+QA-GATE + R1 + R2 reviews): `enrich_p1.py` RE-DERIVED
for B25 (puzzle diverts x7: sect219->12, sects39/256/293/348->20
wrong195, sects11/300->105 wrong183; combat39/RNT44 census locks;
sect38 documented unreachable fn7).
`enrich_p2.py` RE-DERIVED for B25 at P2 (rank gates x7 sects/x8 legs + RNT rank
mods sects47/318, Duadon gates x5, discipline/item gates, takes/erases
incl. keys/jars/pipe/buds, loot tunnels sects101/109/330/333, RNT bands
x44, forced meals x7 + gains, deterministic losses/restores +
readability split sect282, GC loot sects101/330; R1: sect312 coded
-3 END loss, GW-Bow proficiency cond, sects251/296 loss reorder,
sect30 list print, hurl181 +Flute, label rename pass (Use-it x37 named,
complements x28 honest); R2: generic-complement extension (bare Do-not/
Not/Nor-a/Choose-not x46 from sibling blocks), hurl181 generic tokens
pruned to Torch (17 choices); see `../decisions.log` p2-*/r1-*/r2-*).
`enrich_p3.py` RE-DERIVED for B25 at P3 (5-path wizard census asserts:
New Senior5 / Superior6 / Sentinel7 / Defender8 / Guardian9, GWM quotas
1-5, GC creation pouch, B25 kit Axe/Sword/Quiver/Flute/Dagger/Bow/
2-Meals/Rope/Laumspur/Broadsword, improved flags-only incl. Guardian
tier; meal loud prints x4 GH-exempt + generic Curing x311; R1: veteran
Spike declaration page marker; see `../decisions.log` wiz-*/p3-*).
`enrich_p4.py` RE-DERIVED at P4 (media47 inserts + bow-strict fire
gates x12 + sect276 second-shot x1 + entry spends x10, danger {}
census; R1: GW-Bow helper call-site locks x3, sect276 labels named;
see `../decisions.log` p4-*).
`enrich_p5.py` RE-DERIVED at P5 (combat specials: immunity F1x1/F3x5,
zombie survive-3/Kai-screen-absent -3/Platinum shield (R1 total-pool
wording), sect265 double-bind, sect312 blindness -15, evade-after-N
x7, sect237 win-rounds, Kai named deltas x6 weapons, gate audit +3
legs sects168/255; TODO 19 -> 0; see `../decisions.log` p5-*).
`enrich_p6.py` RE-DERIVED at P6 AUDIT-ONLY, extended at R1 (PATCHES
empty: source possess audit found no residual gate at P6; 1240
fail-loud final locks (1148 P6 + 35 R1 + 36 R2 + 20 R3 +1 tunnel-sweep lock) incl. gated116 census,
combat39/RNT44, END losses 50/52, VAR263 census, media47, QA-GATE
directed/MC finals, pool-completeness locks + R1 pool/guard/label
locks; R2: pack_used //-truncation lock, sect265 post-surge frags,
wizard Back-chain (23 targets), generic-label residue, lose_last
order; R3: comment-stripped frag locks, per-stitch wizard Back table
x34, label-residue locks; see `../decisions.log` p6-*/qa-*/r1-*/r2-*/r3-*).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
