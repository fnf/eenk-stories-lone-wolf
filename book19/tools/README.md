# book19/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

P1 state (Dec 10): `enrich_p1.py` RE-DERIVED for B19 (combat32 verified
markers / RNT46 incl. sect72 loud / puzzle numbered diverts x6; see
`../decisions.log` p1-*; rules.ink unchanged at P1).
P2 state (Dec 10): `enrich_p2.py` RE-DERIVED for B19 (gates in TODO
sects + Platinum sect1 gate/sect302 record + armoury sect149 rack +
Naphtha sect82 gate/sect288 erase + Iron Disc chain + takes/forced/
erases/deterministic drains + 5 forced meals + 2 meal gains + uncoded
losses/restores bookwide census + survivor prints x38 + readability
splits sects80/112/238/251/300/323; gold TODOs all FP -- B19 has 0
Gold Crown transactions and 0 Lune sects, so the B18 gold/shop/
confiscation/Lune logic was dropped wholesale; see `../decisions.log`
p2-*; rules.ink P2 toggles/helper added). TODO 124->19 (immunity16/
temp-mods2/evade-rounds1 deferred P5/P4; qa_full readability+mech ok,
todo FAIL only at P2 stage). P3 state (Dec 10): `enrich_p3.py` RE-DERIVED
for B19 (7 genuine meals: forced sects12/21/239/268/339 hunted-loud +
gains sects27/188 untouched; restores sect30/104/216 actual-delta +
sect341 print-only; wizard census Grand Crown any-10/GWM8/CS31-40/
END42-51 + kit Broadsword-in + Platinum Vet toggle + parity offers
removed; Curing tick dormant at P3 per B17/B18 P3 partition (wired R1 x317); see
`../decisions.log` p3-*/wiz-*; rules.ink wizard/meal-comment edits).
TODO held 19 (immunity16/temp-mods2/evade-rounds1 deferred P5/P4;
qa_full todo FAIL only at P3 stage).
P4 state (Dec 10): `enrich_p4.py` RE-DERIVED for B19 (danger legs
sects18/75/177/252/340 at P4 (final danger3 post-R1) puzzle-incorrect + post-combat loss-report,
notice 0 + media 41 placements/34 distinct incl. 21 small inserts +
bow census57 pure-fire BOW1x6/BOW2x2 + arrival erases x6 with combo
legs deferred P5; see `../decisions.log` p4-*; rules.ink unchanged
at P4). TODO held 19 (immunity16/temp-mods2/evade-rounds1 deferred
P5; qa_full todo FAIL only at P4 stage). P5 state (Dec 10): `enrich_p5.py` RE-DERIVED for B19 (formal gate
audit gated94 incl. Grand Crown gates-only x12 + combo bow x6 +
audit-sweep plain/tier/below-comp legs x67 new, psychic immunity
2 families psi10/kai6, temps sects237/276, Somm gates x5 + +4 x3,
sect193 cannot-evade confirmed; bespoke duel sect304 via new
combat_duel clone in rules.ink; see `../decisions.log` p5-*).
TODO 19->1 (evade-rounds sect311 only, P6-owned; qa_full todo FAIL
only at P5 stage).

P6 state (Dec 10): `enrich_p6.py` RE-DERIVED for B19 (final audit,
B18-initial-P6 pattern: 279 fail-loud checks (266+R2 x3+R3 x10: exact plain22 tuples, sect122/rank-mod/sect69/sect321/BOW2/sect304 locks; loud Lost census 67occ->73occ) -- structure 350/532,
combat32 + duel304, RNT46, gates94 exact, bow erases, loud census,
WIZ/VAR94, media41 runtime-derived; sole coded patch sect311
evade-after-4-rounds closing TODO 1->0; sect72 stanza locked;
sect120 enrolled rnt_mix_skip + sects17/284 rnt_unit_loop_skip with
with-mods enumeration here; veteran/Somm audit PASS; curing tick
dormant 318/32 per B18-initial-P6 (p6-curing-deferred-R, held at
QA-GATE; wired R1 x317 excl. sect304); directed_b19 + MC enabled at QA-GATE (see
`../decisions.log` qa-*); enrich_p6 audit asserts the enabled locks.
p6-*). TODO 0; qa_full PASS, qa_fuzz RNT_UNIT 46/46.

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
