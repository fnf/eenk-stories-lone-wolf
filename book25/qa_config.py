"""Book 25 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from the predecessor qa_config STRUCTURE with Book 25
identity (book "25", book25_full.json, b25_ prefix in mech_code_re) and reset
to P0 state. Predecessor-final data values NOT carried over — the clone trap:
a predecessor final has a directed test enabled + Monte Carlo enabled with
locked expects/lists + danger_choices/readability_focus locked; Book 25 must
not inherit any of those. P0 state here: directed_test "none" (no directed
test for this book yet; deferred to QA-GATE phase), montecarlo_enabled False
(MC keys inert empty placeholders: mc_expect {}, mc_allow_midlow [], all mc
checks False, helm cs/end 0; locked at MC-enable phase), readability_focus []
(readability splits deferred to P2, gate FAIL expected until then), expected
combat/rnt knots/blocks/lists None TODO (locked at P1 numeric triage, NOT
locked blindly at P0), danger_choices {}, notice_texts {}, mech allows + rnt
skips [], readability_fail True cloned, orphan_allow [12, 20, 38] at P0 only
(sects 12/20 are puzzle destinations whose diverts are P1-owned and not yet
coded; sect 38 is the documented unreachable sect; re-derive at P1 and
remove/adjust then). Rulings A-D are recorded in decisions.log p0-rulings
and NOT coded at P0. Later phases update this header phase-by-phase
(predecessor pattern).

P1 (Dec 11): numeric triage locked -- expected_combat_knots/blocks
39/39 (p.combat39 census, CS25-55/END20-58, draft combat() calls
39/39 identical sects) and expected_rnt_knots 44 (RNT44 census:
16 draft roll_rnt knots union 30 hand-rnt TODO knots, overlap x2
sects128/151; band/mod coding deferred P2 per parent P1 scope --
rules.ink still B24-clone placeholder, GC economy not coded
against clone) both lists; orphan_allow [38] (puzzle diverts
219->12, 39/256/293/348->20, 11/300->105 coded; post-P1 graph
566 sect diverts = 559 maintext + 7 puzzle diverts / BFS
349/350 unreachable [38] only, indegree-0 [1,38]; sect38 stays:
its own footnote fn7 states it is unreachable and superfluous,
equivalent to sect301; sect105 was already reachable pre-P1 via
sect266; ingest edges 567 = 559 maintext + 8 footnote-area hrefs
(7 answer confirmations 12->219/20->39,256,293,348/105->11,300
plus sect38->301 unreachable note) -- no edges-count field exists
in the qa schema (B24 precedent: qa_full DIVERTS print is the
observed lock, 566 sect diverts post-P1 by draft-count method);
mech_untodoed_allow [10,13,52,102,156,258,262] P2-debt
(deterministic mech prose without draft TODO, each verified at
P1: sect10 Curing cost 2 ENDURANCE, sect13 Curing cost 3
ENDURANCE, sect52 Huntmastery effort cost 3 ENDURANCE, sect102
Curing cost 1 ENDURANCE, sect156 lose 1 ENDURANCE, sect258 lose
2 ENDURANCE, sect262 gather sufficient for 2 Meals; B24 P1
precedent; emptied as coded at P2; mech_nodigit on sects10/13/102
carries no allow per B24 P1 sect124 precedent, cleared by P2
coding). rnt_mix_skip / rnt_bespoke_skip [] held (loud-shape
derivation deferred with RNT coding). All other P0 values held
(directed none, MC OFF, readability focus []/fail True,
danger/notice {}, mech_nodigit []).

P2 (Dec 11): mech_untodoed_allow [] (P1 debts sects10/13/52/102/156/
258/262 coded in enrich_p2: Curing/effort/amulet/dust losses + sect262
+2 Meals gain; mech_nodigit cleared by the same coding);
readability_focus [282] (sole P1 violator split in enrich_p2);
rnt_mix_skip [] / rnt_bespoke_skip [] verified empty at P2 (all 44
RNT band thresholds partition bare rolls 0-9; parity sects128/151 are
single-divert knots passing the partition check outright). All other
P1 values held (directed none, MC OFF, danger/notice {}, orphan [38]).

P4 (Dec 11): enrich_p4 re-derived B25 (bow strict gates x12 +
sect276 second-shot gate x1 + entry erases x10, danger census 0
legs (all 9 death entries forced branches + sect175 single-exit
closure; no paged/END-death terminal), media47 inserts 27
small/12 distinct + ill20 verified 1:1, illstrat sect91/small1
erratum (actual sects141/200)). Locks: danger_choices {} locked
empty (B25 census 0 choice legs -> death terminals; B23 danger {}
precedent), notice_texts {} locked empty. ALL OTHER VALUES HELD
(combat39/RNT44 + lists, orphan [38], readability_focus [282],
rnt_mix_skip [] / rnt_bespoke_skip [], directed none, MC OFF).
TODO after P4: 19 held (immunity7 + temp-mods5 + evade-rounds7,
P5-owned).

P5 (Dec 11): enrich_p5 re-derived B25 (immunity F1x1/F3x5, zombie
survive-3/Kai-screen-absent -3/Platinum -5, sect265 double-bind,
sect312 -15, evade x7, sect237 win-rounds, Kai Weapon named
triggers x6 weapons asterisk-gated, 3-leg gate audit incl.
sects168/255). Locks: header paragraph only -- ALL VALUES HELD
(combat39/RNT44 + lists, orphan [38], readability_focus [282],
rnt skips []/[]/[], danger {} + notice {} P4 locks unmoved,
directed none, MC OFF). TODO after P5: 0.
QA-GATE (Dec 11, same final phase): directed_test=directed_b25
in shared tools/qa/qa_fuzz.py (static conditional reachability,
Senior5 + Superior6 + Sentinel7 + Defender8 + Guardian9 presets
modelled on the b25_rank_level VAR, census116; see decisions.log
qa-directed); MC ENABLED with real N2000 probes (mc_expect
observed-good 39/39/evAllow7/temp0/all-else0, mc_allow_midlow
FAILMID37 (R1 count correction), timeouts flipped True on probe evidence, all other
check flags held False; see decisions.log qa-mc-enable).
P6-stage data values ALL HELD (combat39/RNT44 + lists,
orphan [38], readability_focus [282], rnt skips []/[]/[]
derivation locked, danger {} + notice {} P4 locks unmoved,
mech allows []/[]) -- only directed_test + MC keys changed at
QA-GATE. Enrich_p6 asserts the enabled finals exact so the
P6-stage holds never shipped.

R2 (Dec 11): values ALL HELD (combat39/RNT44, orphan [38], readability
[282], rnt skips []/[]/[], danger/notice {}, mech []/[], directed_b25,
MC on FAILMID37/timeouts True -- no gate set changed; pack_used() tail
terms restored to the compiled function (cond text unchanged), sect265
doubling reader moved post-surge (MC mid unchanged), label/hurl181/doc
hygiene in enrich_p2/p5/p6 + rules.ink; p6 checks 1219 (1183+36)).

R3 (Dec 11): values ALL HELD again (no gate set changed; label renames
only in enrich_p2, frag locks now comment-stripped in enrich_p6; p6
checks 1239 (1219+20)).

"""

QA = {
    "book": "25",  # P0
    "full_json": "book25_full.json",
    "orphan_allow": [38],  # P1: puzzle diverts coded (219->12, 39/256/293/348->20, 11/300->105); 12/20 removed; 38 documented unreachable (own footnote fn7, equivalent to sect301) kept
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P0 cloned generic 7-arg combat_capped form
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b25_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],  # P0 reset
    "rnt_bespoke_skip": [],  # P0 reset
    "readability_allow": [],
    "readability_fail": True,  # gate-on (cloned); focus [] at P0
    "readability_split_marker": "// P2: split long",
    "readability_focus": [282],  # P2 locked: sole P1 violator sect282 split in enrich_p2 (split_pass cuts=(2,))
    "mech_untodoed_allow": [],  # P2 emptied: deterministic sects10/13/52/102/156/258/262 coded in enrich_p2 (sect262 is the +2 Meals gather gain)
    "mech_nodigit_allow": [],  # P0 reset
    "danger_choices": {},  # P4 locked empty: census 0 choice legs (gated or ungated) -> death terminals [61,227,249,269,297,323,336]; all 9 entries are forced branches (+ sect175 closure) -- B23 danger {} precedent, census asserted in enrich_p4
    "notice_texts": {},  # P4 locked empty (0 notices coded; no ungated death choice leg exists)
    "expected_combat_knots": 39,  # P1 locked: combat39 census
    "expected_combat_blocks": 39,  # P1 locked 39 (draft combat() calls 39/39)
    "expected_rnt_knots": 44,  # P1 locked: RNT44 census (16 draft rolls + 30 hand-rnt, overlap x2 sects128/151; bands coded from P2)
    "expected_combat_list": [2, 4, 17, 25, 31, 64, 68, 70, 76, 78, 84, 90, 94, 97, 119, 127, 140, 172, 180, 183, 184, 187, 190, 195, 207, 213, 216, 221, 222, 237, 250, 265, 268, 277, 279, 311, 312, 324, 343],  # P1 locked
    "expected_rnt_list": [13, 16, 21, 32, 34, 47, 57, 73, 89, 92, 102, 108, 111, 117, 118, 128, 134, 142, 144, 148, 151, 156, 158, 161, 173, 178, 198, 208, 228, 235, 241, 258, 261, 264, 272, 273, 291, 303, 308, 318, 320, 329, 334, 346],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # P0 reset
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b25",  # QA-GATE: directed_b25 in qa_fuzz (static conditional reachability, Senior5 + Superior6 + Sentinel7 + Defender8 + Guardian9 presets; census116)
    # --- qa_montecarlo (OFF at P0; enabled at QA-GATE phase with real probes) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19-B24 policy, B25 evidence)
    "mc_expect": {"blocks": 39, "knots": 39, "evAllow": 7, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (39/39; evAllow7 = allow_evade=1 x7 evade-after-N sects; temp0 = 0 combat_temp callers, conditional setters sect-side)
    "mc_allow_midlow": [2, 4, 17, 25, 31, 64, 68, 70, 76, 78, 84, 90, 94, 97, 119, 127, 140, 172, 180, 183, 184, 187, 190, 195, 207, 213, 216, 221, 222, 250, 265, 277, 279, 311, 312, 324, 343],  # QA-GATE observed FAILMID37 at N2000 (R1: label corrected 38->37, list unchanged) (mids 0.0-2.9; sects237 mid75.8/268 mid49.7 above <=5 threshold not allowed; harness mid CS15/END25 vs B25 creation ranges CS25-34/END30-39, vet6 26-35/32-41, Sentinel7 27-36/34-43, Defender8 28-37/36-45, Guardian9 29-38/38-47 + Kai Weapon +5 -- balance note only)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: flip probe PASS tot_t=0 at N2000 (all cells resolve win/dead <=50 rounds; B20-B24 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip probe FAIL evDead nonzero at N2000 [84=49.1, 97=85.0, 190=71.8, 207=68.2, 265=96.3, 279=87.7, 324=70.1] (evade-after-N sects have a real evade-death population, unlike evAllow0 books)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0, flip PASS PARSE unchanged double0; B19/B21-B24 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in present x3 clones (double_eloss==1 and has_sommerswerd()==1) but inert, flip PARSE unchanged double0 (0 double knots in B25 chunks; B19/B21-B24 precedent)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (kai-name Shield suffix + Spell Shield prose only; no setter in rules/chunks) and flip mean 3.5->5.5 raw-rise, no obtainable item -> no flip per B18-B24 standard
    "mc_check_helm": False,  # QA-GATE KEPT False: census SilverHelm grants=0 (no setter in rules/chunks; no veteran helm grant) and flip (True,cs0 held) mean 3.5->3.5, no obtainable item -> no flip per B19-B24 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip probed at held cs0, mean unchanged)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/chunks occ0); flip mean 3.5->3.9 raw-rise, no obtainable item -> no flip per B18-B24 standard
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
