# book20/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

P6 state (Dec 10): `enrich_p6.py` RE-DERIVED for B20 (final audit,
B19-P6 pattern: 832 fail-loud checks at R6 -- structure 350/568, combat26
tuples + psychic families A11/C3/B4, RNT44 bands + loud shapes,
END-losses 51/51, gold pays, meals x5, danger25/notice239,
gated134 exact vs enrich_p5, bow census, loud bold census,
wizard/Sun-Prince/Kai-ray/Somm+4/Skarn+5 audit, VAR census
106/104/55 + full reset coverage, media47 runtime-derived from
enrich_p4 maps + qurtstff unpacked lock, labels <=85/digit-free,
qa_config final locks asserted exact). Audit-only (PATCHES empty;
TODO was already 0 at P5): sects15/83 enrolled rnt_mix_skip +
sects48/229/281/303 rnt_unit_loop_skip with manual enumeration
here (RNT_UNIT 44/44); directed_b20 + MC enabled at QA-GATE (see
`../decisions.log` qa-*); Curing tick wired at R1 x324 via
enrich_p3 generic pass (healing 324/26 held); label renames x79
(+R4 x28 via R4_RENAMES, +R5 x6 via R5_RENAMES, +R6 x2 via R6_RENAMES, total 134; gated134 = LEGS86+PRE48 with R4
portal gold gates sects143/257)
via enrich_p5 rename tables. Standalone p1-p6 reruns patched=[].

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
