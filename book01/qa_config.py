"""Book 01 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
Shared scripts load this file via importlib from the book dir.
Toolkit path is relative to the book dir so a later engine/ move is a config change.
"""
QA = {
    "book": "01",
    "full_json": "book01_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_capped)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b\d{1,3}\b",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon",
    "mech_code_re": r"combat(_capped)?\(|require_meal|add_gold|take_gold|take_special|offer_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc",
    "nodigit_scan": False,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": [189, 312],
    "rnt_skip_21": False,
    "rnt_mix_skip": [],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": False,
    "readability_split_marker": None,
    "readability_focus": [],
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "expected_combat_knots": 29,
    "expected_combat_blocks": 39,
    "expected_rnt_knots": 22,
    "expected_combat_list": [17, 29, 34, 43, 55, 63, 72, 112, 133, 136, 138, 169, 170, 180, 191, 208, 220, 227, 229, 231, 246, 253, 255, 260, 283, 336, 339, 340, 342],
    "expected_rnt_list": [2, 7, 17, 21, 22, 36, 44, 49, 89, 158, 160, 188, 205, 226, 237, 275, 279, 283, 294, 302, 314, 337],
    # --- qa_fuzz ---
    "stitch_mode": "none",
    "negation": False,
    "extra_divs_reachable": False,
    "rnt21_three_stage": True,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": True,
    "directed_test": "b01_21_312",
    # --- qa_montecarlo (Book 1 has no montecarlo gate; BFS/CRT lives in qa_bfs_crt) ---
    "montecarlo_enabled": False,
    # --- qa_p8 (Book-1-only behaviour) ---
    "p8_enabled": True,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
