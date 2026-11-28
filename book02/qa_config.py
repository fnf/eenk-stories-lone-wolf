"""Book 02 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
MECH_UNTODOED allow [242]: documented false positive (digit+keyword prose hit
with mechanics already encoded; no TODO nor mech-code token on that knot).
"""
QA = {
    "book": "02",
    "full_json": "book02_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_capped|_drain|_surprise)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_capped|_drain|_surprise)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": True,
    "rnt_mix_skip": [122],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": False,
    "readability_split_marker": "// P9: split long victory",
    "readability_focus": [],
    "mech_untodoed_allow": [242],
    "mech_nodigit_allow": [],
    "expected_combat_knots": 31,
    "expected_combat_blocks": 46,
    "expected_rnt_knots": 29,
    "expected_combat_list": [5, 7, 17, 30, 34, 60, 66, 85, 90, 106, 110, 128, 131, 146, 157, 158, 162, 185, 237, 241, 268, 270, 276, 282, 296, 298, 306, 326, 332, 345, 348],
    "expected_rnt_list": [7, 10, 12, 21, 22, 31, 45, 57, 81, 99, 105, 114, 116, 122, 151, 152, 169, 175, 183, 197, 201, 210, 238, 270, 278, 280, 300, 308, 316],
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [238, 308],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 46, "knots": 31, "evAllow": 25, "drain": 2, "surprise": 1, "capped": 0, "r1": 2, "double": 7, "javek": 0, "ally": 0, "carry": 0},
    "mc_allow_midlow": [7, 270],
    "mc_check_timeouts_zero": True,
    "mc_check_evdead_zero": True,
    "mc_check_sword": True,
    "mc_check_shield": True,
    "mc_check_helm": False,
    "mc_check_waist": False,
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
