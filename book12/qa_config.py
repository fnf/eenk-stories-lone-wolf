"""Book 12 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold: p8 disabled, montecarlo disabled, expects TODO.
P1 (Dec 09): expects locked 65/65/40 + lists, mix_skip 74 gated, MC still OFF (variant tallies in mc_expect for P5).
P2 (Dec 09): TODO 0, expects held 65/65/40, readability_focus 94/166 split.
P3 (Dec 09): TODO hold 0 + Curing285/heal-post65 Laumspur + loud16; mech regex holds (b12_+require_meal/laumspur covers), no additions; MC still OFF (enable at P5 danger/MC tuning).
P5 (Dec 09): danger 16 legs/15 knots (ungated -> pure death terminals; gated have-trap 8 + forced 12 skipped) + notices 0 coded; MC enable (expect/allow observed-good, see decisions.log). (R1 tally corrected 7/13->8/12; R2 docstring fix.)
P6 (Dec 09): ills/small media via enrich_p6 + package_media, no QA data change (B11 parity: no ill/small expects fields in any book qa_config; enrich_p6 verifies 20 ill + 22 small/12 + cover 480x800).
P9-P11 (Dec 09): Bow strict + loud audit + rank/circle/possession gates + audit-only pass, no QA data change (B11 parity: danger16/MC ALLOW22 verified exact by enrich_p11; combat structure unchanged, gates are choice-visibility only).
Later phases must update: expected_combat_knots/blocks + expected_combat_list
(triage 65), expected_rnt_knots + expected_rnt_list (triage 40),
rnt_mix_skip, readability_focus, danger_choices, notice_texts,
montecarlo_enabled + mc_expect + mc_allow_midlow.
Regexes/params cloned from book11 (generic gates + threshold).
"""

QA = {
    "book": "12",
    "full_json": "book12_full.json",
    "orphan_allow": [],
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b12_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [74, 209, 324],  # P1: sect74 Nexus+Principalin gate bypasses roll; P2: 209/324 over-threshold RNT mods (raw 0-9 static check cannot reach upper branch, P1-coded)
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [94, 166],  # P2 splits (each 2 pages <=40w)
    "mech_untodoed_allow": [],  # R3: 13/183 fixed losses coded in P3 explicit (were FP allow); P3: 144/338 meal logic coded, removed
    "mech_nodigit_allow": [],  # R3: sect50 restore-to-max coded in P3 explicit (was FP allow)
    "danger_choices": {25: 208, 54: 40, 56: 208, 120: 38, 121: 331, 141: 40, 176: [208, 340], 190: 208, 193: 208, 210: 345, 233: 73, 252: 132, 306: 3, 320: 19, 344: 277},  # P5 observed-good (16 legs/15 knots)
    "notice_texts": {},  # P5: 0 coded (no B11-234 coded pattern in B12)
    "expected_combat_knots": 65,  # P1 observed-good (47 plain + 12 temp + 6 win_branch)
    "expected_combat_blocks": 65,  # P1 observed-good
    "expected_rnt_knots": 40,  # P1 observed-good (9 auto-silent + 27 hand-silent + 4 cost-loud)
    "expected_combat_list": [2, 4, 5, 7, 8, 15, 16, 22, 23, 27, 32, 35, 39, 45, 55, 57, 58, 67, 68, 75, 83, 88, 100, 102, 104, 108, 109, 114, 133, 136, 148, 158, 160, 161, 170, 171, 175, 182, 189, 192, 194, 195, 198, 205, 213, 224, 226, 230, 231, 239, 247, 248, 259, 264, 268, 275, 276, 289, 291, 292, 307, 337, 342, 347, 348],  # P1 observed-good
    "expected_rnt_list": [1, 6, 21, 37, 46, 47, 59, 64, 74, 86, 91, 92, 96, 98, 99, 107, 110, 111, 124, 129, 135, 145, 155, 172, 178, 180, 186, 203, 204, 206, 209, 242, 253, 255, 256, 257, 273, 290, 324, 334],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (disabled at P0+P1; enable at P5 danger/MC tuning) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 65, "knots": 65, "evAllow": 9, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 12, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 6, "thresh": 0},  # P5 observed-good (P1 tallies confirmed by MC PARSE; immune15+both6, psychic5, unarmed9, venom3, flat2, ignore2, perm1, nodmg1, hels-perm4, preloss5 logged in decisions.log)
    "mc_allow_midlow": [5, 15, 39, 57, 67, 75, 88, 102, 104, 109, 133, 148, 158, 171, 189, 192, 195, 230, 275, 291, 342, 347],  # P5 observed-good ALLOW22 Kai-baseline mid<=5 (per-sid stats in decisions.log)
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
