# book26/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).

Current state (R3 review, Dec 11): all passes landed; full
`build.py --book 26` green (qa_full + qa_fuzz directed_b26 +
qa_montecarlo PASS, deterministic plain x2). The per-phase
state paragraphs below are historical stage records.

P1 state (Dec 11): `enrich_p1.py` RE-DERIVED for B26, audit-only
(PATCHES empty — B26 has no puzzle diverts; the bronze-portal legs
sects270/53/260/21/281/90 are already explicit draft choices).
It fail-loud asserts the source/draft/ingest census (combat46,
RNT68, graph582, portal/footnotes, mech sects63/73) and rewrites
nothing, so re-runs are diff-free. `enrich_p2.py` .. `enrich_p6.py`
land one per phase (P2-P6) and are wired into `book.json` pipeline
in order; at that stage a full `build.py --book 26` run passed
enrich_p1 and enrich_p2 and failed at enrich_p4 (expected at P3 —
run gen_crt -> ingest -> draft --force manually, then enrich_p1 ->
enrich_p2). See `../decisions.log` p1-*/p2-* and `../README.md`.

P2 state (Dec 11): `enrich_p2.py` RE-DERIVED for B26 (rank gates:
Sun Knight exact x8 sects + "or higher" legs + compound Bow x4 +
sect153 three-way + sect206 pure-rank; discipline/item/portal
possession gates; takes/erases incl. sect1 Sun-crystal counted,
sect139 Bronze Disc, sect330 Vest worn + Bag capacity + Sunderer,
positional sects186/235, choice sects41/103/165, implied-loot
tunnels sects73/167, armoury sect238; forced GH meals x4 sects
37/290/315/332; deterministic losses x14 coded + restores
sects63/190/315; RNT bands+mods x68 incl. parity sects48/158/262,
picked-number sect44, rank mods sects184/268; readability splits
sects1/197; see `../decisions.log` p2-*). `enrich_p1.py` draft
asserts are dual-stage tolerant (fresh-draft and post-P2 shapes).

P3 state (Dec 11): `enrich_p3.py` RE-DERIVED for B26 — generates
the 6-path creation wizard into `rules.ink` between the
`// P3 WIZARD BEGIN/END` markers (replacing the P0
new_character stub; P2 helpers intact, no duplicate pack
definitions), upgrades the 4 GH-meal hunted prints to loud END
form (sects37/290/315/332), wires the generic Curing tick on
every healing(0) knot (x304, cap 10/adventure), and fail-loud
audits the wizard census (completion presets 1-5, kit order,
imp flags-only x16, reset-union over every declared b26_* VAR,
no Sun-crystal pre-grant, chunk tick/meal censuses). Idempotent
(markers; re-run md5-identical).

P4 state (Dec 11): `enrich_p4.py` RE-DERIVED for B26 — adds the
rules bow helpers (`b26_bow_held`/`b26_use_arrow`/
`b26_use_two_arrows`), codes strict fire gates x6 + BOW2 x1 +
compound tightening x3, loud arrow spends x7 spend-1 + x1
spend-2 (sect146), asserts the danger census (0 genuine choice
legs; factual sect316->271 held for P5), and inserts the 18
small media placements (ill20 verified 1:1, sect35 carries
two smalls) with PNG copies to build/full; see
`../decisions.log` p4-*. Idempotent (markers; re-run
md5-identical). `enrich_p2.py` sect32 verify token is
dual-stage tolerant (pre/post-P4 compound forms);
`enrich_p1.py`/`enrich_p3.py` needed no change (reruns green
post-P4). Full build then passed enrich_p4 and failed at
enrich_p5 (expected at P4).

P5 state (Dec 11): `enrich_p5.py` RE-DERIVED for B26 — generates the
real combat clone into `rules.ink` between the `// P5 COMBAT`
markers (replacing the P0 placeholder combat() stub; P3 wizard
region untouched except creation-reset clears for the new combat
VARs in enrich_p3's own reset templates): immunity F1x11
(Mindblast-only, immune_mb already 1) + F3x6 (kai_immune setter +
immune_mb 0->1) + FP sects54/147; evade consumed (cannot-evade x5
asserted allow=0, Tomb anytime x2, after-3 sect136, deferred
pre-combat choice legs x7 audit-consumed); win-rounds gated legs
x13 incl. sect316 forced-routing recode (enrich_p4 FACTUAL +
all-gated + gated-death censuses dual-staged); invulnerable
sects146/215 (ignore_eloss_rounds=2, sect146 setter after the P4
spend block); Leomin ally +5 sect109; Tomb no-psychic x2 (distinct
b26_no_psychic setter); Kai named deltas (Magnara +3 x3,
Raumas +1, sect299 Magnara-route +3 ruling, Illuminatus standing
underground +2 sect318 footnote — brief-census deviation, source
governs); alt-weapon wield-assumed max(kai, alt+5) term; vest
reader wired; sect118 Magnara gate (gate-audit census x113, sole
miss). TODO 28 -> 0. See `../decisions.log` p5-*. Idempotent
(markers; re-run md5-identical). Full build then passed enrich_p5
and failed at enrich_p6 (expected at P5).

P6 state (Dec 11): `enrich_p6.py` RE-DERIVED for B26 AUDIT-ONLY
(PATCHES empty — no chunk/rules mutation; standalone reruns
md5-identical pre- and post-fix_bold_cond, dual-stage labels).
1461 fail-loud checks at R3 (1455 at R2, 1438 at R1, 1420 at landing, 1418 at P6 stage): source XHTML re-scan (combat46 stats,
RNT68 pick+random sets, graph582/BFS/terminals, footnote sects
25/318, figure media38), generated-chunk censuses (combat46
tuples + F1/F3/no-psychic/invuln/ally/win-rounds/named/underground
setters, RNT68 bands + every mod line, END losses 50/53 + capped
restores, meals/gold/potions, danger inbound classification,
gated sect-leg cond dict x121 with deterministic classifier +
tunnel conds x16, bow gates/spends x8, loud census, labels
<=85/no sect-number leaks (button-sequence digits sects90/281 excepted), healing 304/46), rules audits (VAR 92/90/16,
6-path quotas disc5-10/GWM1-6/rank5-10, imp x16, reset-union x92,
Back-chain x27, clear flags, effective_cs readers, pool
completeness incl. documented Sun-crystal/Vest exclusions), media
PNG presence + cover 480x800, and qa_config FINAL locks
(directed_b26 / MC on). See `../decisions.log` p6-*/qa-*.
QA-GATE (Dec 11): shared `tools/qa/qa_fuzz.py` gained the
additive-only `directed_b26` branch (directed_b25 and all other
branches untouched -- 750 insertions / 0 deletions in qa_fuzz);
the qa_fuzz sect166 bespoke RNT_UNIT finding is resolved
config-only via `rnt_mix_skip [166]` / `rnt_bespoke_skip []`
(B24 sect339 form; qa_fuzz checks mix_skip first, its bespoke
branch is book03-hardcoded -- see `../qa_config.py` header
QA-GATE + `../decisions.log` qa-sect166). Full build.py cycle
passes enrich_p1..p6 (1420 checks at QA-GATE; 1461 at R3) -> compile (deterministic
x2) -> qa_full + qa_fuzz (RNT_UNIT 68/68 + DIRECTED_BOOK26=OK)
+ qa_montecarlo (ASSERT PASS); snapshot
`--with-media --with-eenk` verified then plain restored.

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
