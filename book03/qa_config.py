"""Book 03 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
Healing overlap skips 164/200/208: timed-routing keeps phase-1 heal1 +
phase-2 heal0 by design. RNT bespoke skips: 29/146 sword+MoM priority gates,
152 wager loop, 158 single-round CRT compare, 272 sword gate (fuzz-OK).
Readability allow sect1: single-entry intro, fidelity, scroll handles.
MC timeout/evdead False by design (164/200/208 timed + capped timeouts allow mid-low).
"""
QA = {
    "book": "03",
    "full_json": "book03_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_capped_carry|_capped|_drain|_surprise|_ally|_javek|_kalkoth)?\(",
    "capped_re": r"combat_capped(?:_carry)?\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_capped_carry|_capped|_drain|_surprise|_ally|_javek|_kalkoth)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|special \?|bonus_weaponskill|baknar_oil|bone_rib|silverhelm|SilverHelm|waistcoat|Waistcoat|alether|Alether",
    "nodigit_scan": True,
    "healing_overlap_skip": [164, 200, 208],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [262],
    "rnt_bespoke_skip": [29, 146, 152, 158, 272],
    "readability_allow": [1],
    "readability_fail": True,
    "readability_split_marker": None,
    "readability_focus": [350, 223, 34],
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "expected_combat_knots": 29,
    "expected_combat_blocks": 42,
    "expected_rnt_knots": 33,
    "expected_combat_list": [14, 32, 68, 78, 83, 88, 89, 99, 103, 106, 108, 123, 137, 138, 147, 161, 164, 180, 200, 208, 241, 259, 260, 263, 265, 270, 296, 304, 343],
    "expected_rnt_list": [29, 54, 73, 74, 80, 86, 94, 96, 134, 142, 146, 149, 152, 155, 158, 167, 179, 183, 185, 211, 232, 258, 262, 272, 283, 284, 291, 302, 322, 323, 327, 331, 346],
    # --- qa_fuzz ---
    "stitch_mode": "fixed",
    "negation": True,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "b03_rare",
    # --- qa_montecarlo (158 pseudo single-round included: 30 knots / 43 blocks) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 43, "knots": 30, "evAllow": 7, "drain": 2, "surprise": 2, "capped": 5, "r1": 0, "double": 3, "javek": 1, "ally": 1, "carry": 3},
    "mc_allow_midlow": [137, 158, 164, 200],
    "mc_check_timeouts_zero": False,
    "mc_check_evdead_zero": False,
    "mc_check_sword": True,
    "mc_check_shield": True,
    "mc_check_helm": True,
    "mc_check_waist": True,
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
