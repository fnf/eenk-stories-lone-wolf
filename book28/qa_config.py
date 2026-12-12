"""Book 28 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from the Book 27 qa_config STRUCTURE with
Book 28 identity (book "28", book28_full.json, b28_ prefix in
mech_code_re) and reset to P0 state. Predecessor-final data values
NOT carried over — the clone trap: a predecessor final has a
directed test enabled + Monte Carlo enabled with locked
expects/lists + danger_choices/readability_focus locked; Book 28
must not inherit any of those. P0 state here: directed_test
"none" (no directed test for this book yet; deferred to QA-GATE
phase), montecarlo_enabled False (MC keys inert empty
placeholders: mc_expect {}, mc_allow_midlow [], all mc checks
False, helm cs/end 0; locked at MC-enable phase),
readability_focus [] (readability splits deferred to P2, gate
FAIL expected until then), expected combat/rnt knots/blocks/lists
None TODO (locked at P1 numeric triage, NOT locked blindly at
P0), danger_choices {}, notice_texts {}, mech allows + rnt
skips [] + rnt_unit_loop_skip [], readability_fail True cloned.
orphan_allow [] at P0: parent investigation expects indegree-0
[1] only (sect1 is the start knot, excluded), BFS-from-1 300/300,
no orphans expected — an investigation expectation only, NOT
locked blindly. P1 must re-derive indegree/BFS/terminals from
real ingest/draft runs and lock the orphan_allow value — see
decisions.log p0-graph. Rulings A-D are recorded in
decisions.log p0-rulings and NOT coded at P0. Later phases
update this header phase-by-phase (predecessor pattern).

P1 (Dec 12): numeric triage locked from real ingest/draft/source
runs (see decisions.log p1-*) -- expected_combat_knots/blocks
27/27 (labelled p.combat census, CS28-57/END25-50, draft calls
27/27 identical stats/tails) and expected_rnt_knots 31 (source
census: 18 draft roll_rnt knots + 16 hand-rnt TODO knots, overlap
x3 sects218/221/275; band/mod coding deferred P2, qa_full expect
FAIL rnt18!=31 until P2) both lists; orphan_allow [] FINAL P1
(indegree-0 [1] start only, BFS-from-1 300/300, terminals
[23,93,226,271,300], unreachable []); meal census x6
[7,9,89,97,154,295] recorded here + decisions (no meal expect
key exists in the qa schema; coding P2); mech_untodoed_allow []
and mech_nodigit_allow [] (fresh-draft detector replica flags
x0 both gates: no digit+keyword line and no restore+endurance
line without TODO/mech-code, so no sect155-type P2-debt allow is
justified). rnt_mix_skip/rnt_bespoke_skip [] held (derivation
with RNT coding at P2). ALL OTHER P0 VALUES HELD (directed none,
MC OFF inert, readability focus []/fail True, danger/notice {}).

P2 (Dec 12): bulk mechanics coded (see decisions.log p2-*) --
data changes ONLY: rnt_unit_loop_skip [234] (loud pre-choice
RNT Ren-win amount, outcome not branching; B14/B15/B16/B19
precedent). readability_focus [] HELD (post-coding wrapped max
38.6, zero knots >40, zero splits -- see p2-splits). rnt_mix_skip/
rnt_bespoke_skip [] HELD (all 31 partition; no mixed/bespoke
knot). combat27/RNT31 locks, orphan [], mech allows [], danger/
notice {}, directed none, MC OFF all HELD.
P3 (Dec 12): creation wizard coded (see decisions.log p3-*) --
NO value changes: directed none, MC OFF inert, combat27/RNT31
locks, orphan [], rnt_unit_loop_skip [234], readability_focus []
HELD (post-tick wrapped max 38.6, zero knots >40, zero splits),
danger/notice {}, mech allows [], healing_overlap_skip [] all
held.

P4 (Dec 12): bow-strict + danger/notice + media coded in
enrich_p4 (see decisions.log p4-*) -- fire legs gated x7,
generic arrow spends x3 + Atonement spend/retrieve x2/x2,
notice sect168 coded, small inserts 16 placements/12 distinct
(36 total placements scan-verified). Locks: danger_choices {}
census-empty (sole genuine choice leg sect168->23 has all
live siblings P2-gated -> notice bucket per B20/B23; forced
RNT entries x4 unmarked), notice_texts {168: "without
Kai-alchemy, Grand Nexus or Sabito Root"} (B20 form entry
warning, leg ungated/unmarked). ALL OTHER VALUES HELD
(directed none, MC OFF inert, combat27/RNT31 locks, orphan [],
rnt_unit_loop_skip [234], readability_focus [] HELD -- media
inserts are code lines, post-insert wrapped max 38.6, zero
knots >40, zero splits, mech allows []).

P5 (Dec 12): combat-27 coding + combat-adjacent offers in
enrich_p5 (see decisions.log p5-*) -- NO VALUE CHANGES:
combat27/RNT31 locks, orphan [], rnt_unit_loop_skip [234],
readability_focus [] held (post-P5 wrapped max 38.6, zero knots
>40, zero splits), danger {} / notice {168} held (P4 locks;
post-P5 danger/notice gates re-verified PASS in qa_full),
mech allows [], healing_overlap_skip [] all HELD. Directed
none + MC OFF inert held for P6 (qa_full FULL PASS first time
at P5: todo 12->0, all gates incl. bold_phantom PASS).

P6/QA-GATE (Dec 12): enrich_p6 coded AUDIT-ONLY (PATCHES empty,
no chunk or rules mutation; fail-loud census re-derived from
source XHTML + post-P5 chunks + rules.ink + ingest signals:
structure 448/BFS300, combat27 setters, RNT31 bands,
gated82 cond census, bow spends, danger/notice, media36,
wizard tiers 0-7, signals 28; see decisions.log p6-*).
directed_test=directed_b28 in shared tools/qa/qa_fuzz.py
(static conditional reachability, Senior5 + Superior6 +
Sentinel7 + Defender8 + Guardian9 + SunKnight10 + SunLord11
+ SunThane12 presets modelled on the b28_rank_level VAR with
b28_is_* >= helpers as coded in rules, census82 leg-identical
to enrich_p6 gated census, legal union 300/300 from sect1,
victory all 8 tier sizes reach sect300; see decisions.log
qa-directed); MC ENABLED with real N2000 probes (mc_expect
observed-good 27/27/evAllow0/all-else0, mc_allow_midlow
FAILMID27 = all combat sects mids <=5 (highest sect148=4.0,
no sect above 5 excluded), timeouts flipped True on probe
evidence tot_t=0, all other check flags held False, helm 0/0;
see decisions.log qa-mc-enable). Signal counts: 28-signal
ingest sums locked in enrich_p6 + decisions.log p6-signals
(B27 final schema: counts live in the audit + book.json
signal_method_note, no qa_config signal key exists -- combat82/
rnt31 headline counts in book.json note). NO book chunk/rules
change at P6; P1-P5 data values ALL HELD (combat27/RNT31 +
lists, orphan [], readability_focus [], danger {} + notice
{168:...} P4 locks unmoved, mech allows [], rnt skips []/[]
with rnt_unit_loop_skip [234]) -- only directed_test + MC
keys changed at QA-GATE. Enrich_p6 asserts the enabled finals
exact so the P5-stage holds never ship.

R1 (Dec 12): 4-angle fresh audits (see decisions.log r1-*);
fixes in enrich_p2/p3/p4/p5 + rules region (heal-cost tick-
after-cost x5 sects29/98/210/241/285, label sweep Use-it x40
named + complements x26 + sect103 x1 + bow complements x3,
dead VAR b28_win_rounds removed readers x0); p6 locks
835->854; NO qa_config VALUE CHANGES (census82 held,
combat27/RNT31 locks, orphan [], danger {} + notice {168},
directed_b28 + MC-on finals all held).

R2 (Dec 12): fresh boundary/shrink/idempotency/label+afford
audits (see decisions.log r2-*); fixes in enrich_p2/p3/p5/p6 +
rules header comment (kai-type reader name guard, elliptical
complements x16 named superseding R1 Yet/Have keep, rename
paired-side validation, splice hardening, p6 vacuous chunk
check fixed, dead code removed); p6 locks 854->859; NO
qa_config VALUE CHANGES (gated census82 held -- no afford
gate added, labels/kai-guard do not change conds/targets;
combat27/RNT31 locks, orphan [], danger {} + notice {168},
directed_b28 + MC-on finals all held).

R3 (Dec 12): final fresh audits (see decisions.log r3-*):
numeric completeness third pass (digits + word-numbers,
FN sects71/136/254 re-derivation, sect8 half, sects18/243
ignore word-digits, heal/lose order re-verify), idempotency/
ownership final, boundary re-entry sweep, labels/media/
docs/converter readiness; fixes enrich_p5 report_missing
fail-loud + enrich_p6 locks; p6 locks 859->863; NO
qa_config VALUE CHANGES (gated census82 held; combat27/RNT31
locks, orphan [], danger {} + notice {168}, directed_b28 +
MC-on finals all held).

R4 (Dec 12): 4 parallel audits parent-verified, 0 LIVE findings
(see decisions.log r4-*); hardening in enrich_p2/p3/p4/p5/p6 +
rules header + shared qa_full/qa_fuzz (FN setters assign-form,
trade192 swap guard + quiver-arrows print, sect274 labels named,
fresh name keep, learn guard, wiz_reset presets, not-fired print,
audit find-guards, dead code, SUNKNIGHT typo, qa_full b28_ gate
token INFO count 52); p6 locks 863->869; NO qa_config VALUE
CHANGES (gated census82 held; combat27/RNT31 locks, orphan [],
danger {} + notice {168}, directed_b28 + MC-on finals all held).
"""

QA = {
    "book": "28",  # book identity (scaffolded P0, finals locked P1+)
    "full_json": "book28_full.json",
    "orphan_allow": [],  # P1 FINAL: indegree-0 [1] start only, BFS-from-1 300/300, unreachable [] -- see header + decisions.log p1-graph
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # generic combat_capped form (name + 5 numeric args; groups capture numeric args 2/3/5 = eend/allow/immune; 0 capped callers in B28, MC capped0)
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b28_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,  # gate-on cloned; focus [] at P0 (splits deferred to P2)
    "readability_split_marker": "// P2: split long",
    "readability_focus": [],  # HELD [] (P2 census: wrapped max 38.6, zero knots >40, zero splits -- see header)
    "mech_untodoed_allow": [],  # P1: detector replica flags x0 at fresh draft, no P2-debt allow justified (see header + decisions.log p1-locks)
    "mech_nodigit_allow": [],  # P1 held []: restore+endurance detector flags x0 at fresh draft (see header)
    "danger_choices": {},  # P4 locked EMPTY: sole genuine choice leg sect168->23 has all live siblings P2-gated (->56 KaiAlchemy+SunThane / ->221 GrandNexus / ->102 Sabito) = notice bucket (B20/B23 form); forced RNT entries x4 (61/271, 133/226, 164/271, 238/93) unmarked; closure == death set [23,93,226,271] -- see decisions.log p4-danger
    "notice_texts": {168: "without Kai-alchemy, Grand Nexus or Sabito Root"},  # P4 locked: sect168 entry warning (B20 form; leg ->23 ungated/unmarked, 0 diverts) -- see header + decisions.log p4-danger
    "expected_combat_knots": 27,  # P1 locked: combat27 census (labelled p.combat sects, CS28-57/END25-50)
    "expected_combat_blocks": 27,  # P1 locked 27 (draft combat() calls 27/27, one block per knot)
    "expected_rnt_knots": 31,  # P1 locked: RNT31 census (18 draft rolls + 16 hand-rnt, overlap x3 sects218/221/275; bands coded from P2)
    "expected_combat_list": [17, 18, 39, 50, 54, 63, 71, 72, 76, 77, 82, 106, 115, 135, 136, 143, 148, 172, 174, 179, 200, 224, 225, 243, 254, 262, 292],  # P1 locked
    "expected_rnt_list": [10, 11, 20, 30, 35, 49, 61, 65, 73, 86, 91, 118, 133, 146, 149, 151, 164, 170, 181, 216, 218, 221, 222, 227, 234, 238, 250, 252, 268, 275, 277],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [234],  # P2: loud pre-choice RNT Ren-win amount (x10), branches are player return/explore choices; RNT outcome not branching (B14/B15/B16/B19 precedent)
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b28",  # QA-GATE: directed_b28 in qa_fuzz (static conditional reachability, Senior5 + Superior6 + Sentinel7 + Defender8 + Guardian9 + SunKnight10 + SunLord11 + SunThane12 presets modelled on the b28_rank_level VAR with b28_is_* >= helpers as coded; census82 = enrich_p6 gated census)
    # --- qa_montecarlo (enabled at QA-GATE phase; inert placeholders at P0) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19-B27 policy, B28 evidence)
    "mc_expect": {"blocks": 27, "knots": 27, "evAllow": 0, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (27/27 plain combat() calls only, 0 variants; evAllow0 = allow_evade=0 at all 27; temp0 = 0 combat_temp callers (temp sects are b28_combat_cs_mod setters, not temp); drink/onset tunnels are -> tunnel / code lines the parser passes through, no stitch needed)
    "mc_allow_midlow": [17, 18, 39, 50, 54, 63, 71, 72, 76, 77, 82, 106, 115, 135, 136, 143, 148, 172, 174, 179, 200, 224, 225, 243, 254, 262, 292],  # QA-GATE observed FAILMID27 at N2000 (all 27 combat sects mids <=5; highest sect148=4.0, then sect76=1.8 -- no sect above 5, none excluded; harness mid CS15/END25 vs B28 creation ranges CS25-34..32-41 / END30-39..44-53 by path + Kai Weapon -- balance note only, per-sect reasons in decisions.log qa-mc-enable)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: probe PASS tot_t=0 at N2000 (no timeouts fail; all cells resolve win/dead <=50 rounds; B20-B27 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip vacuous PASS (evAllow0, no evade sects, evDead dict empty; B19/B27 vacuous precedent)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous PASS (dbl0/r1=0, SWORD sects0; B19-B27 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: opt-in string absent in B28 lean clone (rules has only ~ double_eloss = 0 reset; Sommerswerd occ0 rules/chunks), flip probe PARSE unchanged double0; B19-B27 precedent
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (shield occ = Shield-spell/prose/kai-name suffix only, no shield setters; no obtainable Shield item) -> no flip per B18-B27 standard (flip mean 0.3->1.0 probed, held on census)
    "mc_check_helm": False,  # QA-GATE KEPT False: census helm grants=0 (occ = Kai-name Helm suffix + prose, no Silver Helm item/veteran grant) and flip (True,cs0 held) mean 0.3->0.3 (helmMean FAIL), no obtainable item -> no flip per B19-B27 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip probed at held cs0, mean unchanged; B28 has no helm grant per p5-handoff)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat-item grants=0 as MC +2END item (Angsei waistcoat take sect237 coded foe-CS reader only, no waist_item setter); flip mean 0.3->0.3, no obtainable item -> no flip per B18-B27 standard
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
