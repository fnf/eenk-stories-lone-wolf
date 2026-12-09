# book13/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

Passes in pipeline order: enrich_p1 (`// P1:` combat/RNT), enrich_p2
(`// P2:` gates/takes/meals-basic, TODO->0), enrich_p3 (`// P3:` heals/meals),
enrich_p5 (`// P5:` danger/notices), enrich_p6 (`// P6:` illustrations/small),
enrich_p9 (`// P9:` bow-strict/label/loud audit), enrich_p10 (`// P10:`
discipline/possession gates + consumes; rank/excess-learn census recorded).
enrich_p11 (audit-only invariants, no markers emitted; PATCHES empty, writes nothing,
fail-loud exit 1 on any tally drift).
Pipeline:
gen_crt -> ingest -> draft -> enrich_p1 -> enrich_p2 -> enrich_p3 -> enrich_p5 -> enrich_p6 -> enrich_p9 -> enrich_p10 -> enrich_p11 -> fix_bold_cond -> compile -> qa (`book.json`; qa_full + qa_fuzz + qa_montecarlo).

Later phases add `enrich_pN.py` passes here (combat/RNT first), wire each
into `book.json` `pipeline` in order after draft and before fix_bold_cond,
and list each here with its `// Pn:` marker.
