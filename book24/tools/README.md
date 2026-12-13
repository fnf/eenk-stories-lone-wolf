# book24/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run) —
once re-derived per phase; see P0 note below.

Final state (Dec 11, P6+QA-GATE): `enrich_p1.py` RE-DERIVED for B24 (puzzle diverts
sect297 Answer40->40 wrong248 kept, sect148 Answer280->280 wrong248
kept, sect158 Answer221->221 wrong26 kept; hub319 gate coded at P2;
no B21-sect251-style footnote leg — full-book footnote scan found no
B24 analogue beyond cf.-174 narratives, not coded).
`enrich_p2.py` RE-DERIVED for B24 at P2 (rank gates x15 + danger321,
GC-only pouch cap50 via b24_gain_gold/b24_pay_gold, shop237 buy-only,
takes/erases incl. lab potions/vials/Ghilev/tools/vault/chalice/keys,
RNT bands x38, forced meals x23, deterministic losses/restores +
readability splits x11; see `../decisions.log` p2-*).
`enrich_p3.py` RE-DERIVED for B24 at P3 (4-path wizard census asserts:
New Senior5 / 1-completion Superior6 / 2-completion Sentinel7 /
3-completion Defender8, GWM quotas 1-4, GC creation pouch, B24 kit
Axe/Broadsword/Lute, improved flags-only incl. Defender tier; meal
loud prints x19 GH-exempt + generic Curing x314; see
`../decisions.log` wiz-*/p3-*). `enrich_p4.py` RE-DERIVED at P4
(media46 inserts + bow-strict fire gates x5/spends x6 + sect66
replenish lock, danger census {46,116,243}/notice {}) and
`enrich_p5.py` RE-DERIVED at P5 (combat specials: immunity F1x2/F2x1/
F3x8, Zorkaan hub175 vial variants + survive-3, GuardDog/FarmerSon
enemy-loss shapes, sect80 single-round, win-rounds x3, Kai named
deltas x4 weapons, gate audit +37 legs; TODO 18 -> 0; see
`../decisions.log` p4-*/p5-*). `enrich_p6.py` RE-DERIVED at P6
AUDIT-ONLY (PATCHES empty: source possess audit found no residual
gate; 1281 fail-loud final locks (1171 P6 + 87 R1 + 12 R2 + 10 R3 +1 tunnel-sweep) incl. gated101 census, combat36/
RNT38, GC txns, VAR233 census, media46, QA-GATE directed/MC finals,
pool-completeness locks; see `../decisions.log` p6-*/qa-*).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
