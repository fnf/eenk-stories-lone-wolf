"""Book 22 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from book21 qa_config structure with B22 identity
(book "22", book22_full.json, b22_ prefix in mech_code_re) and pattern
renames only. B21-final data values NOT carried over — reset to P0 state
per the B21-clone trap (B21 final has a directed_test + Monte Carlo
enabled; B22 must not inherit either): directed_test "none"
(qa_fuzz DIRECTED_SKIPPED; directed_b22 deferred to QA-GATE phase),
montecarlo_enabled False (MC keys inert empty placeholders, locked at
MC-enable phase), readability_focus [] (readability splits deferred to
P2, gate FAIL expected until then), expects + combat/rnt lists None TODO
(locked at P1 numeric triage, NOT locked blindly at P0), orphan_allow
[80, 120] at P0 only (per P0 ingest output: orphans_raw [1, 80, 120] /
filtered [80, 120]; unreachable-from-1 [15, 80, 120, 350] forms the
puzzle chain 80/120 -> 15 -> 350, sect350 terminal; re-derive at P1
and remove/adjust then), danger_choices {},
notice_texts {}, mech allows + rnt skips [], readability_fail True
cloned. P1-P6 phases update this header phase-by-phase (B21 pattern).

P1 (Dec 11): numeric triage locked -- expected_combat_knots/blocks
25/25 (p.combat25 census, CS30-53/END28-50, draft combat() calls
25/25) and expected_rnt_knots 38 (RNT38 census: 19 draft roll_rnt
knots union 24 hand-rnt TODO knots, overlap x5 sects12/37/128/202/
311; band/mod coding deferred P2 per parent P1 scope -- rules.ink
still B21-clone placeholder, GM helpers not coded against) both
lists; orphan_allow [] (puzzle diverts 2->80, 107->120 coded;
post-P1 graph 531 diverts/0 unreachable-from-1; footnote scan: no
sect251-style missing link in B22, sects80/120 footnote backlinks
are confirmations not coded); mech_untodoed_allow
[138,153,220,267] P2-debt (deterministic mech prose without draft
TODO: sect138 room/meal cost 2 Nobles, sects153/220 meal grants
3 Meals, sect267 restore 3 END; B21 P1 sects28/159 precedent;
emptied as coded at P2; mech_nodigit on sects15/267 carries no
allow per B21 P1, cleared by P2 coding). rnt_mix_skip /
rnt_bespoke_skip [] held (loud-shape derivation deferred with RNT
coding). All other P0 values held (directed none, MC OFF,
readability focus []/fail True, danger/notice {}, mech_nodigit []).
P2 (Dec 11): gates/takes/Nobles/shops/confiscation + RNT bands/meals/
restores coded (decisions.log p2-*); mech_untodoed_allow EMPTIED (P1
debt sects138/153/220/267 coded; FP-flagged sects recorded there only
if qa_full requires, B21 sects40/327 precedent); readability_focus
LOCKED [1,119,49,8] (splits coded at P2); mech_nodigit cleared
(sect15 restore-to-original, sect267 +3); expected RNT 38 met by
coded roll_rnt knots (P1 list held); rnt_mix_skip/rnt_bespoke_skip []
held (loud-shape derivation deferred to QA-GATE). All other P1 locks
held (combat25, orphan [], directed none, MC OFF).
P3 (Dec 11): wizards coded (new Senior held + veteran Superior builder,
meal loud prints, sects24/78 gates, capped Curing x325; decisions.log
wiz-*/p3-*); qa values ALL HELD (directed none, MC OFF,
readability_focus [1,119,49,8], mech_untodoed_allow [], combat25/RNT38
lists, orphan []) -- B21 P3 precedent changed no directed/MC values;
directed_b22 + MC enable remain QA-GATE (P6). qa_full at P3 fails only
todo immunity7/temp-mods6 (P5-owned).

P4 (Dec 11): bow-strict fire gates/spends + danger suffixes + media44
inserts coded in enrich_p4; danger_choices {2:303, 107:158, 133:236,
163:316, 292:27} locked (5 legs/5 knots: ungated choices -> death
terminals, live siblings code-ungated at P4 so danger not notice;
B21 P4 precedent) + notice_texts {} held (0 notices coded,
census-checked). No media/bow numeric qa locks (B21 P4 precedent;
counts enforced fail-loud in enrich_p4). TODO held 13 (immunity7/
temp-mods6, all P5 debts -- no bow TODOs existed at P3, P4 adds none
and clears none). All other P3 locks held (combat25/RNT38
expects+lists, orphan_allow [], readability_focus [1,119,49,8],
mech_untodoed_allow [], rnt skips []); directed_test none +
montecarlo_enabled False held until QA-GATE.
P5 (Dec 11): combat specials coded in enrich_p5 (psychic immunity
x7, temp/named mods x6, Kholo double-psi, Kai Weapon named triggers,
ignore/unarmed/timed shapes, Alether/Seota hooks, discipline gate
audit x40 legs; decisions.log p5-*); qa values ALL HELD (directed
none, MC OFF, danger lock {2:303, 107:158, 133:236, 163:316, 292:27}
unmoved, combat25/RNT38 lists, readability_focus [1,119,49,8]) --
B21 P5 precedent (doc-note only). qa_full at P5 PASS all gates
(todo 13 -> 0); directed_b22 + MC remain QA-GATE (P6).

P6 (Dec 11): final audit locks via enrich_p6 (sect174 Blanket gate
coded there; all other checks audit-only): gated83 cond dict exact
(plain45/superior3/newdisc12/bow9/gold11/itemmisc3), combat25
tuples + P5 setter families (immune_mb x7, psychic_double x2,
ignore/unarmed/force/survive, named deltas, oxygen mod), RNT38
bands + roll-mods, END losses 39sects/45occ + restores, meals x8,
gold pays occ27/14sects, danger lock unmoved, VAR census
165/163/90, media44 ill1-20+small1-12 + cover 480x800. Sect170
Barrakeesh history leg stays OPEN documented (no visited setter;
cross-book history legs ungated in all prior books). DATA changes
at P6 stage: sect174 gate only (gated82->83).

QA-GATE (Dec 11, same final phase): directed_test=directed_b22
static conditional reachability in qa_fuzz (census83 plain45/
superior3/newdisc12/bow9/gold11/itemmisc3; Senior5 per-GM-disc
optimal presets + Veteran6-Superior presets + NULL + bow/gold/
superior/item route presets + survive/psychic_double/named-delta/
oxygen/force-unarmed/Alether/Seota textual locks + all-on ceiling
+ victory search + legal union -- see decisions.log qa-directed);
MC ENABLED with real N2000 probes (mc_expect observed-good
25/25/evAllow0/temp0/all-else0, mc_allow_midlow ALLOW25, timeouts
flipped True on probe evidence (tot_t=0), all other checks held
False incl helm 0/0 -- see decisions.log qa-mc-*). DATA changes
at QA-GATE: directed_test + MC keys only. Enrich_p6 asserts the
enabled finals exact. Frontmatter PNGs FINAL: left unpacked.

R1 review (Dec 11): 4 parallel audits parent-verified. DATA changes:
directed census83 -> census87 (sect347 plain leg gated, sects23/30/232
gold legs gated; plain46/gold14 in directed_b22 + enrich_p6 GATED_COND).
All other qa values HELD (danger lock unmoved, MC checks held False,
combat25/RNT38, readability focus). Curing silent-tick RULED-KEEP
(B19/B20/B21 precedent) -- no MC/quota flips.
R2 review (Dec 11): directed_b22 COND_LOCK gains the sect126 doll
pack form + sect232 lock; ev() models pack_cap/has_backpack/
pack_used<; Senior toggles purified (R1). R3 review (Dec 11):
DATA VALUES HELD (census87, MC keys) -- sect164 tunnel gates,
label texts and rules comments only; enrich_p6 R3 locks assert
the rename texts and R1/R2 behaviour fixes. No qa flips at R3.
"""

QA = {
    "book": "22",  # P0
    "full_json": "book22_full.json",
    "orphan_allow": [],  # P1: puzzle diverts coded (2->80, 107->120); allow removed
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P1: generic 7-arg combat_capped form
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b22_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],  # P1 held [] (loud-shape derivation deferred with RNT coding)
    "rnt_bespoke_skip": [],  # P1 held [] (loud-shape derivation deferred with RNT coding)
    "readability_allow": [],
    "readability_fail": True,  # gate-on (cloned); focus [] at P0
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1, 119, 49, 8],  # P2 locked: splits coded for the 4 P1 violators (B21 P2 precedent)
    "mech_untodoed_allow": [],  # P2: P1 debt emptied (138/153/220/267 coded)
    "mech_nodigit_allow": [],
    "danger_choices": {2: 303, 107: 158, 133: 236, 163: 316, 292: 27},  # P4: 5 legs/5 knots ungated choices -> death terminals (siblings code-open at P4; sect133 Deliverance sibling P5 audit)
    "notice_texts": {},  # locked {} at P4 (0 notices coded; all 5 danger knots fail the single-gated-sibling test)
    "expected_combat_knots": 25,  # P1 locked: combat25 census
    "expected_combat_blocks": 25,  # P1 locked 25 (draft combat() calls 25/25)
    "expected_rnt_knots": 38,  # P1 locked: RNT38 census (19 draft rolls + 24 hand-rnt, overlap x5; bands coded from P2)
    "expected_combat_list": [11, 19, 67, 74, 86, 89, 96, 105, 106, 110, 122, 131, 154, 166, 169, 176, 207, 208, 222, 224, 233, 245, 269, 270, 340],  # P1 locked
    "expected_rnt_list": [8, 12, 36, 37, 40, 47, 55, 63, 85, 91, 100, 111, 124, 128, 129, 130, 142, 181, 189, 195, 202, 203, 214, 219, 227, 229, 237, 248, 260, 263, 274, 294, 305, 311, 312, 313, 314, 337],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # P0 reset
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b22",  # QA-GATE: directed_b22 in qa_fuzz (static conditional reachability, Senior5 + Veteran6-Superior presets; census87 at R1)
    # --- qa_montecarlo (OFF at P0; enabled at QA-GATE phase with real probes) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19/B20/B21 policy, B22 evidence)
    "mc_expect": {"blocks": 25, "knots": 25, "evAllow": 0, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (25/25; evAllow0 = no in-combat evade in B22; temp0 = 0 combat_temp callers, conditional setters sect-side)
    "mc_allow_midlow": [11, 19, 67, 74, 86, 89, 96, 105, 106, 110, 122, 131, 154, 166, 169, 176, 207, 208, 222, 224, 233, 245, 269, 270, 340],  # QA-GATE observed-good ALLOW25 = FAILMID25 at N2000 (ALL parsed sects harness-mid<=5: max sect269 mid1.4; harness mid CS15/END25 far below B22 creation ranges CS25-34/END30-39 (vet 26-35/32-41) + Kai Weapon +5 -- balance note only, no source-faithful mechanic retuned)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: flip probe PASS tot_t=0 at N2000 (all cells resolve win/dead <=50 rounds; B20/B21 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip vacuous PASS (evAllow0, 0 evade sects, evDead all 0.0 at N2000; no evade-death population -- B19 vacuous precedent)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0, flip PASS PARSE unchanged double0; B19/B21 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in present x3 clones (double_eloss==1 and has_sommerswerd()==1) but inert, flip PARSE unchanged double0 (0 double knots in B22 chunks; B19/B21 precedent)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (no setter in rules/chunks; kit 5-of-10 has no Shield; rules occ is the kai-name suffix only) and flip mean 0.3->0.4 rounded raw-rise mean-only, no obtainable item -> no flip per B18-B21 standard
    "mc_check_helm": False,  # QA-GATE KEPT False: census SilverHelm grants=0 (no SilverHelm setter in rules/chunks; vet builder has no helm grant) and flip (True,cs2) mean 0.3->0.4 rounded raw-rise mean-only, no obtainable item -> no flip per B19-B21 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip cs2 probed, mean raw-rise rounded)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/chunks occ0); flip mean 0.3->0.4 rounded raw-rise mean-only, no obtainable item -> no flip per B18-B21 standard
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
