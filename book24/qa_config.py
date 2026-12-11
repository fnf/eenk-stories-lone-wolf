"""Book 24 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from book23 qa_config STRUCTURE with B24 identity
(book "24", book24_full.json, b24_ prefix in mech_code_re) and reset to
P0 state. B23-final data values NOT carried over — the B23-final clone
trap: B23 final has directed_test "directed_b23" + Monte Carlo enabled
with locked expects/lists + danger_choices/readability_focus locked;
B24 must not inherit any of those. P0 state here: directed_test "none"
(directed_b24 deferred to QA-GATE phase), montecarlo_enabled False (MC
keys inert empty placeholders: mc_expect {}, mc_allow_midlow [], all
mc checks False, helm cs/end 0; locked at MC-enable phase),
readability_focus [] (readability splits deferred to P2, gate FAIL
expected until then), expected combat/rnt knots/blocks/lists None TODO
(locked at P1 numeric triage, NOT locked blindly at P0), danger_choices
{}, notice_texts {}, mech allows + rnt skips [], readability_fail True
cloned, orphan_allow [40, 221, 280] at P0 only (per B24 investigation:
in-degree-0 sects [1, 40, 221, 280] minus start sect1; puzzle legs
319 hub ->297->40 / ->148->280 and 158->221 are P1-owned; re-derive at
P1 and remove/adjust then). Rulings A-D are recorded in decisions.log
p0-rulings and NOT coded at P0. P1-P6+QA-GATE phases update this header
phase-by-phase (B23 pattern).

P1 (Dec 11): numeric triage locked -- expected_combat_knots/blocks
36/36 (p.combat36 census, CS19-58/END18-46, draft combat() calls
36/36 identical sects) and expected_rnt_knots 38 (RNT38 census:
20 draft roll_rnt knots union 19 hand-rnt TODO knots, overlap x1
sect62; band/mod coding deferred P2 per parent P1 scope --
rules.ink still B23-clone placeholder, GC-cap50 economy not coded
against clone) both lists; orphan_allow [] (puzzle diverts
297->40, 148->280, 158->221 coded; post-P1 graph 547 diverts =
544 maintext choice edges + 3 puzzle diverts / 0 unreachable-from-1
350/350, indegree-0 [1]; ingest edges 551 = 544 + 7 footnote-area
hrefs (3 answer confirmations 40->297/280->148/221->158 + 4
narrative cf.-174 cross-refs 174->149/275->174/306->174/321->174)
-- no edges-count field exists in the qa schema (B23 precedent:
qa_full DIVERTS print is the observed lock, 547 post-P1);
mech_untodoed_allow [49,110,124,230,326] P2-debt (deterministic
mech prose without draft TODO, each verified at P1: sects49/110/
230 Fie grants 2 Meals clone x3, sect326 hay-loft store 2 Meals,
sect124 Curing cost 2 ENDURANCE; B23 P1 precedent; emptied as
coded at P2; mech_nodigit on sect124 carries no allow per B23 P1
sect57 precedent, cleared by P2 coding). rnt_mix_skip /
rnt_bespoke_skip [] held (loud-shape derivation deferred with RNT
coding). All other P0 values held (directed none, MC OFF,
readability focus []/fail True, danger/notice {}, mech_nodigit []).

P2 (Dec 11): rules.ink re-derived B24 (GC cap50 pouch helpers
b24_gain_gold/b24_pay_gold, b24_rank_level contract + rank helpers,
B24 item toggles; clone wizard pouch lines converted to GC, wizard
paths/quotas still P3 placeholder) and enrich_p2 coded (RNT38 bands/
parity/danger321/lodging328, rank gates x15, hub319 Grand Nexus gate,
shop237 GC buy-only, fixed pays 45/203 + gates 65/159, chalice
gates263/270 + hand-overs296/335, meals x23 (19 exempt + 4 forced
sects13/63/162/194) + gains sects19/49/110/230/326, deterministic
losses sects3/53/62/67/94/124/333/284/39 + restore sect226, takes
labs128/274/Ghilev225/Phosphor186/Chalice91/310/Mace-Shovel71/323/
tools79/vault292/KaiClothes156/348/Keys54/165/vials256/349+
tray gates40/280 & uses87/195/327/169/271, forfeit tunnels61/289/334,
readability splits x11). Locks: mech_untodoed_allow [] emptied (P1
debts sects49/110/124/230/326 coded), mech_nodigit [] cleared
(sect124 coded), readability_focus locked to the 11 P1 violators
[350,102,227,1,226,261,124,318,234,348,40], danger_choices {} HELD
empty (sect321 is an RNT-distributed branch, not a (Danger!) choice
leg; the (Danger!) census/lock is P4-owned per B22/B23 pattern),
notice_texts {} held, rnt_mix_skip [339] locked (sect339 else band
->103 is reachable only via the +3/+2/+1 discipline mod stack on a
bare roll max 9, so the bare-roll partition check cannot see it;
loud/bespoke derivation otherwise held for P6), rnt_bespoke_skip []
held. All P1 locks held (combat36/RNT38 + lists,
orphan[], directed none, MC OFF). TODO after P2: 18 (immunity11 +
temp-mods7, P5-owned).

P3 (Dec 11): rules.ink wizard re-derived B24 4-path (New Senior5 /
1-completion Superior6 / 2-completion Sentinel7 / 3-completion
Defender8, GWM quota 1-4, GC cap50 pouch direct per ruling B, kit
Axe/Broadsword/Lute, improved flags-only incl. Defender tier) and
enrich_p3 coded (meal hunted-print upgrades x19 GH-exempt sects,
forced x4 sects13/63/162/194 untouched, generic Curing tick x314
knots cap10). Locks: header paragraph only -- ALL VALUES HELD
(combat36/RNT38 + lists, orphan[], readability_focus 11 locked,
rnt_mix_skip [339], danger_choices {} held empty (P4 census),
notice {}, directed none, MC OFF; wizard shape is enforced
fail-loud in enrich_p3 censuses, no qa data lock exists for it per
B23 P3 precedent). TODO after P3: 18 held (immunity11 + temp-mods7,
P5-owned).
P4 (Dec 11): enrich_p4 re-derived B24 (bow strict gates x5 +
entry erases x6 + sect66 Arrow replenish, danger suffixes
sects46/116/243 -> {229,134}, media46 inserts 26 small/12
distinct + ill20 verified 1:1). Locks: danger_choices
{46:[229,134], 116:[229,134], 243:[229,134]} locked (6 legs;
sect321 RNT branch stays P2-coded, sect80->111 factual leg
P5-owned uncoded), notice_texts {} locked empty. ALL OTHER
VALUES HELD (combat36/RNT38 + lists, orphan[], readability_focus
11 locked, rnt_mix_skip [339], directed none, MC OFF).
TODO after P4: 18 held (immunity11 + temp-mods7, P5-owned).

P5 (Dec 11): enrich_p5 re-derived B24 (Kai Weapon named triggers
x4 weapons, Zorkaan hub175 vial-variant effects + survive-3,
sect80 single-round loss-comparison, Guard Dog enemy-ignore +
sects101/312 unarmed, Farmer's Son halved enemy losses, surprise
ignore rounds sects9/138/185/211 + sect206 ignore-4, win-rounds
sects52/160/299, sect4 surge backlash -1, immunity F1x2/F2x1/F3x8,
37-leg gate audit incl. sects168/231 siblings). Locks: header
paragraph only -- ALL VALUES HELD (combat36/RNT38 + lists,
orphan[], readability_focus 11 locked, rnt_mix_skip [339],
danger_choices {46,116,243} + notice {} P4 locks unmoved --
sect80->111 leg is now P5-gated as a loss-comparison leg, still
not a danger leg, directed none, MC OFF). TODO after P5: 0.
QA-GATE (Dec 11, same final phase): directed_test=directed_b24
in shared tools/qa/qa_fuzz.py (static conditional reachability,
Senior5 + Superior6 + Sentinel7 + Defender8 presets modelled on
the b24_rank_level VAR, census101; see decisions.log qa-directed);
MC ENABLED with real N2000 probes (mc_expect observed-good
36/36/evAllow0/temp0/all-else0, mc_allow_midlow FAILMID32,
timeouts flipped True on probe evidence, all other check flags
held False; see decisions.log qa-mc-enable). P6-stage data values
ALL HELD (combat36/RNT38 + lists, orphan [], readability_focus 11
locked, rnt_mix_skip [339] / rnt_bespoke_skip [] derivation locked,
danger {46,116,243} + notice {} P4 locks unmoved, mech allows
[]/[]) -- only directed_test + MC keys changed at QA-GATE.
Enrich_p6 asserts the enabled finals exact so the P6-stage holds
never shipped.

"""

QA = {
    "book": "24",  # P0
    "full_json": "book24_full.json",
    "orphan_allow": [],  # P1: puzzle diverts coded (297->40, 148->280, 158->221); allow removed
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P0 cloned generic 7-arg combat_capped form
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b24_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [339],  # P2 locked: sect339 else band mod-reachable only (PATH+3/GH+2/GN+1 stack; bare roll <=9 always lands middle band)
    "rnt_bespoke_skip": [],  # QA-GATE derivation: [] (every RNT sect partitions clean under bare-roll check; sect62 single-dest auto-passes; sect339 else band handled by rnt_mix_skip [339])
    "readability_allow": [],
    "readability_fail": True,  # gate-on (cloned); focus [] at P0
    "readability_split_marker": "// P2: split long",
    "readability_focus": [350, 102, 227, 1, 226, 261, 124, 318, 234, 348, 40],  # P2 locked: 11 P1 violators split (enrich_p2 split_pass)
    "mech_untodoed_allow": [],  # P2 emptied: sects49/110/124/230/326 coded in enrich_p2
    "mech_nodigit_allow": [],  # P0 reset
    "danger_choices": {46: [229, 134], 116: [229, 134], 243: [229, 134]},  # P4 locked: 6 legs/3 knots ungated choices -> death terminals 229/134 (sect321 stays RNT-coded P2, not a choice leg; sect80->111 leg gated at P5 as loss-comparison, not a danger leg)
    "notice_texts": {},  # P4 locked empty (0 notices coded; all ungated death legs pass danger test or are P5 factual sect80)
    "expected_combat_knots": 36,  # P1 locked: combat36 census
    "expected_combat_blocks": 36,  # P1 locked 36 (draft combat() calls 36/36)
    "expected_rnt_knots": 38,  # P1 locked: RNT38 census (20 draft rolls + 19 hand-rnt, overlap x1 sect62; bands coded from P2)
    "expected_combat_list": [4, 9, 24, 29, 31, 52, 53, 68, 73, 75, 80, 84, 92, 101, 126, 136, 138, 154, 160, 161, 182, 185, 196, 206, 211, 217, 223, 245, 264, 265, 277, 282, 299, 304, 312, 317],  # P1 locked
    "expected_rnt_list": [3, 16, 20, 33, 62, 94, 105, 106, 107, 117, 119, 124, 135, 145, 155, 178, 180, 197, 201, 222, 228, 234, 249, 252, 258, 272, 283, 288, 294, 295, 313, 315, 318, 320, 321, 328, 339, 343],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # P0 reset
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b24",  # QA-GATE: directed_b24 in qa_fuzz (static conditional reachability, Senior5 + Superior6 + Sentinel7 + Defender8 presets; census101)
    # --- qa_montecarlo (OFF at P0; enabled at QA-GATE phase with real probes) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19-B23 policy, B24 evidence)
    "mc_expect": {"blocks": 36, "knots": 36, "evAllow": 0, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (36/36; evAllow0 = allow_evade=0 x36; temp0 = 0 combat_temp callers, conditional setters sect-side)
    "mc_allow_midlow": [4, 9, 24, 29, 31, 52, 68, 73, 75, 80, 84, 92, 126, 136, 138, 154, 160, 161, 182, 185, 196, 206, 211, 217, 223, 245, 264, 277, 282, 299, 304, 317],  # QA-GATE observed FAILMID32 at N2000 (mids 0.0-1.7; sects53 mid99.2/101 82.4/265 82.2/312 81.0 above <=5 threshold not allowed; harness mid CS15/END25 vs B24 creation ranges CS25-34/END30-39, vet6 26-35/32-41, Sentinel7 27-36/34-43, Defender8 28-37/36-45 + Kai Weapon +5 -- balance note only)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: flip probe PASS tot_t=0 at N2000 (all cells resolve win/dead <=50 rounds; B20/B21/B22/B23 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip vacuous PASS (evAllow0, 0 evade sects, evDead all 0.0 at N2000; no evade-death population -- B19 vacuous precedent)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0, flip PASS PARSE unchanged double0; B19/B21/B22/B23 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in present x3 clones (double_eloss==1 and has_sommerswerd()==1) but inert, flip PARSE unchanged double0 (0 double knots in B24 chunks; B19/B21/B22/B23 precedent)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (no setter in rules/chunks; rules occ is kai-name Shield suffix, chunk hit is Spell Shield prose only) and flip mean 9.8->10.9 raw-rise, no obtainable item -> no flip per B18-B23 standard
    "mc_check_helm": False,  # QA-GATE KEPT False: census SilverHelm grants=0 (no setter in rules/chunks; no veteran helm grant) and flip (True,cs2) mean 9.8->10.9 raw-rise, no obtainable item -> no flip per B19-B23 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip cs2 probed, mean raw-rise)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/chunks occ0); flip mean 9.8->10.3 raw-rise, no obtainable item -> no flip per B18-B23 standard
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
