# book28/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

Current state (P0-P6 + R1-R4 complete): `enrich_p1.py` (census-only, PATCHES empty,
patched=[]; fail-loud locks over source XHTML + draft chunks + ingest
outputs), `enrich_p2.py` (bulk mechanics, patched=167 sects +
R1 label rename + R2 complements x16 named (patched=16 sects) + R4 sect274 labels x2 named;
TODO 145->12 temp-mods P5-owned), `enrich_p3.py` (creation wizard
splice + meals x6 + sect27 retained recode + Curing tick x273;
VAR coverage 87/87 (R1: dead b28_win_rounds removed; R2: kai-type
name guard)), `enrich_p4.py` (bow-strict gates x7 +
generic spends x3 + Atonement spend/restore x2/x2 + notice sect168
+ danger pass + media36 inserts), `enrich_p5.py` (lean combat clone
splice + plain combat() x27 parameterized + temp-mods12 consumed
TODO->0 + onset spends sects77/174 + post-combat drink offer tunnel;
patched=27 sects; R3: report_missing fail-loud) and `enrich_p6.py` (AUDIT-ONLY final locks,
PATCHES empty, 870 checks (R1: +19, R2: +5, R3: +4, R4: +6, tunnel-sweep: +1 locks): structure448/combat27/RNT31/gated82/
bow/gold/meals/media36/wizard tiers0-7/signals28/TODO0 + qa_config
FINAL asserts directed_b28 + MC-on) wired into the `book.json`
pipeline after draft, before fix_bold_cond.

See `../decisions.log` (p0-*/p1-*/p2-*/p3-*/p4-*/p5-*/p6-*/qa-*/r1-*/r2-*/r3-*/r4-*) and `../README.md`.
