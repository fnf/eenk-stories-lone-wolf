# book22/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run) —
once re-derived per phase; see P0 note below.

P6 state (Dec 11): `enrich_p1.py` RE-DERIVED for B22 (puzzle diverts
sect2 Answer80->80 wrong303 kept, sect107 Answer120->120 wrong158
kept; B21 sect251 footnote leg NOT carried — full-book footnote scan
found no B22 analogue). `enrich_p2.py` RE-DERIVED for B22 at P2 (gates/takes/Nobles/shops/
confiscation/RNT bands/meals/restores + readability splits
sects1/119/49/8; see `../decisions.log` p2-*).
`enrich_p3.py` RE-DERIVED for B22 at P3 (meal loud prints x8 +
sects24/78 gates + generic Curing x325 + wizard census asserts
incl. veteran Superior builder and improved flags-only; see
`../decisions.log` wiz-*/p3-*). `enrich_p4.py` RE-DERIVED for B22 at P4 (danger suffixes x5 +
bow-strict fire gates x9/entry spends x6 new + sect247 spend-2 held +
media44 inserts 20 ill verified/24 small; see `../decisions.log`
p4-*). `enrich_p5.py` RE-DERIVED for B22 at P5 (combat specials x25:
psychic immunity/named Kai triggers/Kholo/ignore/unarmed/timed +
Alether/Seota hooks + discipline gate audit x40 legs + evade audit;
see `../decisions.log` p5-*). `enrich_p6.py` RE-DERIVED for B22 at P6 (final audit, 921 (890 at P6/R1 + R2 locks + 10 R3 locks)
fail-loud checks: structure 350 knots/531 diverts/terminals10,
combat25 tuples + P5 setter families (immune_mb x7, Kholo
psychic_double x2, ignore/unarmed/force/survive, named deltas,
oxygen mod, Alether offers x24), RNT38 bands + roll-mods, END
losses 40 sects/46 occ (R1 sect208) + restores, meals x8, gold pays 27/14,
danger lock {2:303,107:158,133:236,163:316,292:27}, gated87 cond
dict exact (plain46/superior3/newdisc12/bow9/gold14/itemmisc3; R1),
bow/confiscation census, loud census, Senior+Veteran wizard
audit, VAR census 165/163/90 + reset coverage, capped Curing
x325, media44 (ill1-20 + small1-12, frontmatter unpacked) +
cover 480x800, labels <=85/digit-free, qa_config finals asserted;
ONE coded patch: sect174 Blanket gate (PATCHES={174}, marker
// P6:; sect170 history leg stays open documented). Directed_b22
+ MC enabled at QA-GATE in shared `tools/qa/qa_fuzz.py` (see
`../decisions.log` qa-*). Standalone p1/p2/p3/p5/p6 reruns
patched=[] RC0 on the final chunks (p4 standalone is stage-local
by design).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
