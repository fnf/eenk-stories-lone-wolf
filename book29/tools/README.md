# book29/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

Current state (P0-P6 + QA-GATE + R1-R4 complete): `enrich_p1.py` (census locks
over source XHTML + draft chunks + ingest outputs, fail-loud;
numbered-puzzle legs x3 sects[62,291,314] -> sects[12,41], the only P1
chunk mutations), `enrich_p2.py` (bulk mechanics, patched=209 sects +
splits x26; TODO 239->25 temp-mods P5-owned; RNT25 sect-flow rolls +
gates x66 legs + economy/shops x16+95/wagers x4 steppers/meals x7),
`enrich_p3.py` (creation wizard splice tiers 0-8 + Curing tick x309 on
healing(0) knots; VAR coverage 135/135 incl. P5 foe_end_delta census (R4: ring_active VAR removed)),
`enrich_p4.py` (bow-strict gates x12 + generic spends x11 + onset
handoff amounts 2/1/2 + media0 audit, maps empty),
`enrich_p5.py` (combat clone splice + plain combat() x41 parameterized
+ temp-mods x25 consumed TODO->0 + onset spends sects83/121/328 +
elixir/potion offer tunnels; P6 amendment: sect100 Kai-blast LIVE
foe_end_delta reader, patched=43 sects incl. sects35/253) and
`enrich_p6.py` (AUDIT-ONLY final locks, PATCHES empty, 907 checks incl. R5 tunnel0 lock:
structure549/combat41/RNT26-source+coded44/gated122/bow/gold/shops/wagers/meals/
media0/wizard tiers0-8/signals28/TODO0 + qa_config FINAL asserts
directed_b29 + MC-on) wired into the `book.json` pipeline after draft,
before fix_bold_cond.

See `../decisions.log` (p0-*/p1-*/p2-*/p3-*/p4-*/p5-*/p6-*/qa-*/r1-*/r2-*/r3-*/r4-*/r5-*) and `../README.md`.
