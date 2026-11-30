"""Book 06 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P2 gates+bulk (Nov 29): TODO 147->0, readability 1 split, untodoed 102/134/331 FP allow, mech 0/0.
P3 Alether/heal/meal + combat polish (Nov 30): threshold 78/344 + win_branch_evade 92 + 340 break-0 + 212 picker.
P5 (Nov 30): Sword 295 gate + danger 226/318/310/347 + notices 295/26 + Bow-counts-to-2 + Quiver 212 + arrow strict (340 no-erase/301 erase, legs Bow+Arrow) + MC enable (threshold/win_branch_evade/VAR-safe, Magnakai declinable kept).
P8 (Nov 30): review2 26 TARGET-dead fix + trap>dead + 155 unarmed + Bronin clear + Laumspur multi + 220/307/252/253/49/16 loud + RNT ranges 7 + 123 label + small off-by-one + P1 idempotence.
P10 (Nov 30): review4 26 Sword-double/155 R1/Vet-Bone + 209/307/40/48/109/158 + borrowed/arrow/62 loud + Fire-Bow/labels14 + QA/docs sync.
P11 (Nov 30): review5 Psi-TARGET/wield-one/presell/inn-gates/strands/meal-choice/threshold-prose/potion-list/labels/loud + mech b6-curing-negative + draft-P1-P5 + package-Pillow-free.
P9 (Nov 30): review3 169/273/Bow6 gates + 26 unarmed/Bronin/heal + 253 broke + 17 barter + 4/Bronin + 111/266 loud + Bronin prints + danger 299/316/321/295/244x2/117/143/217/285/228/288 + 132/148/85/341 labels + 245 wager loud + QA/docs (fuzz21/MC timeouts/README).
Expects = P2 observed-good (combat 28/28 incl 92 win_branch_evade + 201 win_branch, RNT 22 true after 252/298 dummy removal).
"""

QA = {
    "book": "06",
    "full_json": "book06_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch_evade|_win_branch|_rnt_trap|_capped|_drain|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped(_carry|_parry|_2evade)?\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn[ -]to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch_evade|_win_branch|_rnt_trap|_capped|_drain|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b6_(?!curing_tick)|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    # P1: 26 combat-RNT trap (Jakan-0, 4 divs incl dup fallback) + 284 double-RNT bet compare (3 divs, no single-threshold).
    # P3: +340 Jakan break-0 (any-0 fail to 103, 3 divs incl dup, bespoke threshold).
    "rnt_mix_skip": [26, 284, 340],
    # P10: bespoke only gates qa_full partition; fuzz uses mix_skip (fuzz branch is book03-only).
    "rnt_bespoke_skip": [26, 284],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1],
    "mech_untodoed_allow": [102, 134, 331],
    "mech_nodigit_allow": [],
    "danger_choices": {226: 242, 318: 349, 310: 323, 347: 161, 299: 161, 316: 161, 321: 257, 295: 257, 244: [218, 329], 117: 52, 143: 52, 217: 311, 285: 192, 228: 84, 288: 84},
    "notice_texts": {295: "without the Sommerswerd", 26: "with the Jakan"},
    "expected_combat_knots": 28,
    "expected_combat_blocks": 28,
    "expected_rnt_knots": 22,
    "expected_combat_list": [12, 26, 37, 42, 47, 71, 77, 78, 92, 114, 116, 138, 155, 156, 159, 164, 194, 201, 208, 215, 234, 254, 270, 282, 283, 337, 343, 344],
    "expected_rnt_list": [26, 34, 56, 69, 72, 91, 95, 97, 101, 126, 142, 163, 170, 178, 243, 261, 268, 271, 284, 291, 317, 340],
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    # P1: 26 trap (no RNT branch) + 91 gold-cost with 2 unrelated choices (no conds) + 284 bet compare.
    # P10: fuzz RNT_UNIT 21 = full 22 minus 26 trap (combat_rnt_trap, no roll_rnt).
    "rnt_unit_loop_skip": [26, 91, 284],  # P11: 26 dead in fuzz (trap-only, not in roll_rnt list); kept for doc parity
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (enabled P5; B6 threshold/win_branch_evade/VAR-safe, Kai-baseline conservative, Magnakai declinable kept) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 28, "knots": 28, "evAllow": 13, "drain": 0, "surprise": 1, "capped": 0, "r1": 0, "double": 1, "javek": 0, "ally": 0, "carry": 0, "temp": 8, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 2, "thresh": 2},
    # P8: 26 = 28/50 no-evade tourney final by design (TARGET pool, not real death); mid Kai-baseline 0.1% vs high 100%, Magnakai declinable.
    "mc_allow_midlow": [26],
    "mc_check_timeouts_zero": True,
    "mc_check_evdead_zero": True,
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
