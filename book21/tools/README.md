# book21/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

P6 state (Dec 10): `enrich_p6.py` RE-DERIVED for B21 (final audit,
B20-P6 pattern: 786 fail-loud checks -- structure 350 knots/537
diverts, combat23 tuples + immunity families F1x9/F2x3/F3x1 +
Alether offers x23, RNT30 bands, END losses 41 sects/45 occ +
restores x9, meals x12, gold pays 51 occ/25 sects, danger
{187:18}/notice{}, gated92 cond dict exact (plain44/newdisc14/
barditem1/bow7/gold15/winrounds2/itemmisc9), bow census (gate x7,
use_arrow x7 sects, GWM-Bow +5 x5), loud census, Senior wizard
(5-of-16/GWM1/kit 5-of-10/Kai Weapon +5) audit, VAR census
136/134/76 + full reset coverage, capped Curing x327, media20
(ill1-20 exact, frontmatter unpacked) + cover 480x800, labels
<=85/digit-free, qa_config final locks asserted exact).
Audit-only (PATCHES empty; TODO was already 0 at P5). Directed_b21
+ MC enabled at QA-GATE in shared `tools/qa/qa_fuzz.py` (see
`../decisions.log` qa-*). P6-fix in `enrich_p2.py`: RNT sects
55/91/157/283 vars renamed pick/tot<SID> -> roll<SID> so qa_fuzz
RNT_UNIT partitions 30/30 (semantics unchanged). Standalone
p1/p2/p3/p5/p6 reruns patched=[] RC0 (p4 standalone RC1 stage-local, chunks unchanged; p6 audit-only).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
