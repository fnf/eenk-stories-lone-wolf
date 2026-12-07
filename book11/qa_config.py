"""Book 11 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold (Dec 07): p8 disabled, montecarlo disabled, expects TODO.
P1 (Dec 07): expects locked 40/40/29 + lists, mix_skip 75 gated, focus 58.
P2 (Dec 07): TODO 0 + split 58 (4/8 cuts 3 pages), orphans 0 no allow, focus 58.
P3 (Dec 07): TODO hold 0 + Curing310/heal-post40 triple; mech regex holds (b11_+potion/laumspur covers Haina/Flask/Curing), no additions.
Regexes/params copied from book10 (generic gates + threshold); danger/notice P4 observed-good.
P4 (Dec 07): danger 3 (67/98+132/98 surrender twins + 126/236 stay) + notice 234 Laumspur; skips RNT6+gated7+combat5+victory1+END-loss12+/puzzle2; MC still off (P5).
P5 (Dec 07): MC enable (39/39/ev3/temp8/winbranch1/thresh4, 298 VAR-allow unparsed by shared regex, ALLOW18 Kai-baseline mid<=5) + threshold B6-7arg.
P6 (Dec 07): docs+regression finalize, no QA data change (JSON e8322b94 x4, B01-B11 green, ALLOW18 hold).
"""

QA = {
    "book": "11",
    "full_json": "book11_full.json",
    "orphan_allow": [],
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b11_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [75],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [58],  # P2 observed: sect58 split 4/8 3 pages, max <40w
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "danger_choices": {67: 98, 126: 236, 132: 98},  # P4 observed-good
    "notice_texts": {234: "without Laumspur"},  # P4 observed-good
    "expected_combat_knots": 40,  # P1 observed-good
    "expected_combat_blocks": 40,  # P1 observed-good
    "expected_rnt_knots": 29,  # P1 observed-good (13 auto + 12 hand + 4 cost)
    "expected_combat_list": [10, 22, 31, 34, 37, 41, 68, 72, 77, 84, 97, 103, 105, 108, 120, 127, 128, 155, 187, 194, 199, 201, 204, 206, 220, 225, 226, 227, 240, 256, 257, 259, 270, 273, 274, 298, 319, 327, 329, 341],  # P1 observed-good
    "expected_rnt_list": [1, 5, 13, 24, 39, 60, 62, 75, 76, 95, 109, 138, 151, 157, 189, 192, 193, 198, 243, 244, 276, 284, 299, 312, 316, 322, 332, 333, 349],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (enabled P5; 298 VAR-allow unparsed by shared regex, fuzz covers) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 39, "knots": 39, "evAllow": 3, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 8, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 1, "thresh": 4},  # P5 observed-good
    "mc_allow_midlow": [10, 31, 37, 41, 72, 77, 84, 103, 105, 120, 187, 199, 204, 225, 259, 327, 329, 341],  # P5 observed-good, each logged in decisions.log
    "mc_check_timeouts_zero": False,
    "mc_check_evdead_zero": False,
    "mc_check_sword": True,
    "mc_check_shield": True,
    "mc_check_helm": True,
    "mc_helm_cs": 0,
    "mc_helm_end": 2,
    "mc_check_waist": True,
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
