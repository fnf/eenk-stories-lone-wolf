"""Book 10 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold (Dec 06): p8 disabled, montecarlo disabled, expects TODO.
Regexes/params copied from book09 (generic gates); counts/lists/focus stay
TODO until P0 ingest+draft produce observed-good values.
P1 baseline (Dec 06): expects locked 43/44/27 (combat 43 knots/44 blocks, RNT 27: 6 auto + 17 hand + 4 cost);
readability focus [1] (110.4w/6624ch); mix_skip 94 gated.
P2 (Dec 07): orphan_allow [30] (footnote dup of 299, no inbound by design);
readability split marker // P2: split long + focus [1] post-split pages;
expects hold 43/44/27.
P5 (Dec 07): danger 7 (190/63+347 + 316/63+347 password twins, 114/189 + 221/207 + 246/343) + notices 71/228/256 (Sword/Bullwhip twins + Bullwhip/light, RNT6 + gated8 + combat1 + victory1 skips) + MC enable.
P7 (Dec 07): R1-R4 final expects = observed-good hold 43/44/27 + danger7/notice3 + mix_skip94 + focus1 + orphan_allow[30] + MC ALLOW15 (no ALLOW growth; P16 5 sids arrow4/wager1 + P17 1 sid takes + P18/P19 audit-only 0).
P8 (Dec 07): R5 P20 31 sids psi10/psychic2/304/172/286/54/capped4/RNT6/gates4/arrows2/340/265; mc capped0->4/winbranch8->4/double3->1 + ALLOW15->18 (+81/254/349 logged); 43/44/27 hold.
P9 (Dec 07): R6 P21 3 sids 54/304/340 Vashna+END-first; mc hold capped4/winbranch4/double1 + ALLOW18 (no growth); 43/44/27 hold.
P10 (Dec 07): R7 P22 6 sids 200/65/222/306 honesty + 140/206 rank labels; mc hold capped4/winbranch4/double1 + ALLOW18 (no growth); 43/44/27 hold.
"""

QA = {
    "book": "10",
    "full_json": "book10_full.json",
    "orphan_allow": [30],
    "state_bfs_allow": [219],  # QA_STATE_BFS ruled-keep closed leg sect219 (decisions.log p2-gates-carry/p2-memory-flags/p13-audit)
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch_temp|_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b10_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [94],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1],  # P1 observed: sect1 110.4w/6624ch; split at P2
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "danger_choices": {114: 189, 190: [63, 347], 221: 207, 246: 343, 316: [63, 347]},
    "notice_texts": {71: "without the Sommerswerd or a Bullwhip", 228: "without the Sommerswerd or a Bullwhip", 256: "without a Bullwhip, Firesphere, Torch and Tinderbox, or Lantern"},
    "expected_combat_knots": 43,  # P1 observed-good
    "expected_combat_blocks": 44,  # P1 observed-good
    "expected_rnt_knots": 27,  # P1 observed-good (6 auto + 17 hand + 4 cost)
    "expected_combat_list": [2, 23, 28, 33, 41, 54, 76, 81, 109, 113, 115, 118, 119, 126, 132, 133, 143, 148, 168, 170, 172, 180, 187, 208, 211, 216, 245, 251, 252, 254, 274, 286, 288, 304, 311, 312, 315, 318, 320, 336, 344, 348, 349],  # P1 observed-good
    "expected_rnt_list": [11, 16, 27, 44, 48, 66, 70, 94, 96, 103, 108, 128, 144, 166, 194, 203, 212, 218, 224, 234, 235, 267, 281, 284, 293, 330, 332],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (disabled P0; enable at P5) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 44, "knots": 43, "evAllow": 5, "drain": 0, "surprise": 0, "capped": 4, "r1": 0, "double": 1, "javek": 0, "ally": 0, "carry": 0, "temp": 7, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 4, "thresh": 0},  # P20: 41/187/336/349 win_branch->capped, 81/254 double removed (133 only); Dec 11: sect28 win_branch_temp R1 (temp 6->7, winbranch stays 4),
    "mc_allow_midlow": [2, 28, 81, 109, 113, 118, 148, 172, 187, 252, 254, 286, 288, 318, 320, 336, 348, 349],  # P20: +81/254 psychic (Kai-baseline no-Psi hard, Psi x2/x3 easy) +349 capped (timeout->234 valid)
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
