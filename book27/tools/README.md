# book27/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

Current state (P6/QA-GATE + R1-R3 reviews done): all six passes landed and wired into
`book.json` pipeline in order (draft -> enrich_p1 -> enrich_p2 ->
enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 -> fix_bold_cond ->
compile -> qa).

- `enrich_p1.py` — census locks + numbered-puzzle diverts (sect137->246 / sect226->12); audit asserts over source/draft/ingest.
- `enrich_p2.py` — bulk mechanics: gates (92 legs), RNT60 bands/mods, economy/loot/meals/claw/items, readability splits sects1/225; R1 label sweep (Use-it/Do-not/possess/Nor-Bow renames) + sect72 Flute pool; R2 pronoun complements named; R3 Poghlam full-END loud branch.
- `enrich_p3.py` — creation wizard (7 veteran paths completions 0-6, Sun Lord top) spliced into `rules.ink`; Curing tick; meal prints.
- `enrich_p4.py` — bow strict gates x6 + spends x7 (rules helpers), danger {137:294} + notice sect55, media42 inserts; R2 bow complements named.
- `enrich_p5.py` — real combat clone in `rules.ink` (11 combats, immunity F1/F3, companion/named/claw/Omaldro readers, sect37 win-rounds, sect347 legs); TODO 8 -> 0.
- `enrich_p6.py` — final audit-only locks (PATCHES empty, fail-loud, 892 checks after R3 + tunnel-sweep lock): structure/combat11/RNT60/gated100/bow/danger-notice/media42/wizard tiers/signals28/TODO0 + qa_config FINAL asserts (directed_b27, Monte Carlo on). No chunk/rules mutation; rerun md5-stable.

See `../decisions.log` (p1-* .. p6-*, qa-*, r1-* .. r3-*) and `../README.md`.
