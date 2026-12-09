"""Book 14 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P1 (Dec 09): expects locked 41/41/48 + lists, orphan_allow [3,20] riddle-footnote
triage (P2 diverts coded in sects127/181/319), rnt_mix_skip [53,177,232,335]
(over-threshold + parity sects; static sim cannot express either, manually verified),
mech_untodoed_allow [43,49,68,254,284] coded loud picks
(gate-token gap, see decisions.log), readability_focus [1] P2 split; MC still OFF.
P2 (Dec 09): TODO 0, riddle diverts coded so orphan_allow emptied, readability sect1 split (2 cuts), expects held 41/41/48, mech allows unchanged (P1 loud picks).
P3 (Dec 09): meal-variant upgrades (GH hunt-first 6 + dual sect86) + Curing ticks 309 + Laumspur offers 41 + restore upgrades (sects6/21/83/208 actual-delta, sects190/298 +2 coded); expects/mech allows unchanged (P1 loud picks [43,49,68,254,284] then still required; emptied at R3), MC still OFF.
P5 (Dec 09): danger 2 legs/2 knots (ungated -> pure death sects85/153+328/15; gated-coded death legs 0, forced RNT 12 skipped) + notice 1 coded (sect239 B11-234 pattern); MC enable (expect/allow observed-good, see decisions.log).
P6 (Dec 09): illustrations/small/sect-specials media only (20 ill verified 1:1 + 14 small/12 unique + 4 sect-specials inserted); no qa_config data change, expects/danger/MC held.
P9 (Dec 09): bow strict/label/loud only (16 BOW1 fire legs + 9 entry erases + Silver Bow rules sync); no qa_config data change, expects/danger/notice/MC held.
P10 (Dec 09): discipline/possession/Sommerswerd gate formalization + consumes audit + silver-retention ruling (sects102/199 plain-Bow-only loss); no qa_config data change, expects/danger {85:153,328:15}/notice {239}/MC held (locks must not move at P10).
P11 (Dec 09): sect239 third-item ruling -- raw sect239 sentence lists Statuette of Slutar (sect176 take toggle) with Vashna/Helshezag ->61, changed in enrich_p10 (3-item OR gate+label) + enrich_p5 warning companion; data change ONLY notice_texts {239} substring (names all three items, old substring retained inside it); expects/danger/MC/directed held.
QA-GATE (Dec 09): directed_test=b14_gm static conditional-reachability in qa_fuzz (12 optimal New + 5 Vet guardian + null + possession + bow + Somm-Vet + AND228 + END + all-onx2; Guardian derived len>=5, multi-line election/fn13 legs); MC helm flipped True mc_helm_cs2/mc_helm_end0 (Vet SilverHelm +2 CS faithful, mean 8.8->13.7), sword/dbl/shield/waist held False (vacuous/blocker + census proof decisions.log); legal-CS sanity log-only flagged 5/32 at Vet max; expects/danger/notice/ALLOW32 held.
R1 (Dec 09): review fixes only (sect218/236 losses, sect128 abort, loss prints, sect20 arrows gate, fired-gated Bow+5, Torch wizard accounting, labels); expects/danger/notice/MC/directed held, NO data change.
R2 (Dec 09): review fixes only (pick-as-END-loss x6 coded with death guards, sect115 after meal; sect128 abort dead-guard; sect110 loss-before-take; sect230 Kika choice; Vet pack keep-gates; psi-immune guards; Guardian-honest labels; wizard pack displays); expects/danger/notice/MC/directed held, NO data change.
R3 (Dec 09): review locks only (P11 exact conditions/amounts/orders + MC check-flag rulings; directed leg-ev unions in qa_fuzz; Vet bow-without-arrows warning; wiz_reset abort clear); mech_untodoed_allow emptied (R2 pick-loss coding made it redundant); expects/danger/notice/MC_ALLOW/directed held.
Pipeline complete (P1-P11+R1-R3); any future phase must update: readability_focus,
danger_choices, notice_texts, montecarlo_enabled + mc_expect + mc_allow_midlow.
Regexes/params cloned from book13 (generic gates + threshold); b14_ prefix for per-book code.
No ALLOW-list growth without a decisions.log entry.
directed_test "none" disables the directed test safely (qa_fuzz falls through to DIRECTED_SKIPPED).
"""

QA = {
    "book": "14",
    "full_json": "book14_full.json",
    "orphan_allow": [],  # P2: riddle diverts coded in sects127/319->3, 181->20, 220->8; emptied
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b14_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [53, 177, 232, 335],  # P1: 53/335 over-threshold mods (raw 0-9 sim cannot reach upper branch); 177/232 parity branches (even/odd, sim has no parity op); all P1-coded + manually verified
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1],  # P1: sect1 55.6 wrapped, P2 split
    "mech_untodoed_allow": [],  # R3 emptied: R2 pick-loss coding added lw_end/check_death mech code to all five former entries (sect115 never allowed); allow redundant post-R2
    "mech_nodigit_allow": [],  # TODO P1: triage
    "danger_choices": {85: 153, 328: 15},  # P5 observed-good (2 legs/2 knots, ungated -> pure death)
    "notice_texts": {239: "without the Dagger of Vashna or Helshezag, or the Statuette of Slutar"},  # P5 B11-234 pattern; P11: +Statuette of Slutar third item (raw sect239 ->61 group)
    "expected_combat_knots": 41,  # P1 observed-good (33 plain-formula + 3 temp + 5 win_branch; 0 threshold/capped/surprise/rnt_trap)
    "expected_combat_blocks": 41,  # P1 observed-good (1 block per knot)
    "expected_rnt_knots": 48,  # P1 observed-good (5 auto-silent + 37 hand-silent coded + 5 single loud + 1 loud-choice sect284)
    "expected_combat_list": [5, 14, 39, 58, 62, 72, 89, 92, 102, 118, 122, 126, 128, 129, 132, 135, 151, 162, 169, 182, 195, 197, 205, 206, 210, 211, 219, 221, 229, 263, 279, 280, 281, 286, 288, 292, 299, 303, 318, 330, 334],  # P1 observed-good
    "expected_rnt_list": [19, 26, 35, 36, 43, 49, 53, 67, 68, 73, 74, 75, 95, 97, 99, 115, 136, 144, 147, 164, 168, 170, 177, 189, 212, 222, 227, 232, 238, 245, 248, 252, 254, 268, 269, 274, 277, 283, 284, 287, 291, 295, 312, 329, 332, 335, 338, 345],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [284],  # P1: loud pick+1, branches are player choices (RNT outcome not branching)
    "rnt_unit_283_detail": False,
    "directed_test": "b14_gm",  # QA-GATE: directed_b14 in qa_fuzz (static conditional reachability, Guardian derived from preset size)
    # --- qa_montecarlo (disabled at P0; enable with combat/danger tuning) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 41, "knots": 41, "evAllow": 1, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 3, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 5, "thresh": 0},  # P5 observed-good PARSE (41/41/1/3temp/5winbranch; double0=harness sees no double_eloss=1 knots, B14 psychic/guardian doubles are b14_ VARs invisible to harness)
    "mc_allow_midlow": [5, 14, 39, 58, 62, 72, 89, 92, 102, 122, 128, 129, 132, 169, 182, 195, 197, 206, 210, 211, 219, 221, 229, 263, 279, 280, 281, 288, 292, 299, 303, 318],  # P5 observed-good ALLOW32 harness-mid<=5 (per-sid stats in decisions.log)
    "mc_check_timeouts_zero": True,  # P5 observed-good: probe total timeouts 0 across all sim cells (verified at lock run)
    "mc_check_evdead_zero": False,  # P5 observed evDead nonzero sect126 (49.2): evade sect can die pre-evade by design
    "mc_check_sword": False,  # QA-GATE KEPT False: flip experiment PARSE double=0, SWORD sects=0 vacuous PASS, no per-sect delta (proof decisions.log qa-gate-sword)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules Somm-cond string present but inert (0 double_eloss knots; b14 psychic/guardian doubles are b14_ VARs, sects135/279/286/303/318/334)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield grants=0 (rules wizard/takes); temp-flip mean 8.8->13.7 hypothetical only (decisions.log qa-gate-armour)
    "mc_check_helm": True,  # QA-GATE FLIPPED True: Vet SilverHelm grants=1 (+2 CS label/toolkit bonus); observed mean 8.8->13.7 PASS (decisions.log qa-gate-armour)
    "mc_helm_cs": 2,
    "mc_helm_end": 0,
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0; temp-flip mean 8.8->9.4 hypothetical only (decisions.log qa-gate-armour)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
