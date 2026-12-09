# book14/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

Passes in pipeline order: enrich_p1 (`// P1:` combat/RNT), enrich_p2 (`// P2:` gates/takes/meals/diverts), enrich_p3 (`// P3:` meal/heal/restore), enrich_p5 (`// P5:` danger/notices), enrich_p6 (`// P6:` illustrations), enrich_p9 (`// P9:` bow strict/label/loud), enrich_p10 (`// P10:` discipline/possession/Sommerswerd gates + consumes + silver ruling + sect239 3-item gate), enrich_p11 (`// P11:` audit-only invariants, no markers emitted, fail-loud).
Pipeline:
gen_crt -> ingest -> draft -> enrich_p1 -> enrich_p2 -> enrich_p3 -> enrich_p5 -> enrich_p6 -> enrich_p9 -> enrich_p10 -> enrich_p11 -> fix_bold_cond -> compile -> qa (`book.json`; qa_full + qa_fuzz + qa_montecarlo).

Pipeline complete (P1-P11; R1/R2 review edits landed in the existing passes, see `../decisions.log`). New phases would add `enrich_pN.py` passes here, wired into `book.json` `pipeline` after draft and before fix_bold_cond.
