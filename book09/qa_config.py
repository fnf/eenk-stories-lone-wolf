"""Book 09 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold (Dec 04): p8 disabled, montecarlo disabled, expects TODO.
Regexes/params copied from book08 (generic gates); counts/lists/focus stay
TODO until P0 ingest+draft produce observed-good values.
P1 baseline (Dec 04): expects locked 38/42/3 (combat 38 knots/42 blocks, RNT 3 auto: 72 1-way cost + 92/300 2-way);
readability focus [1,146,300,350] (83.6/47.6/45.2/70.5 wrapped); p8 off, MC off.
P2 enrich (Dec 04): expects 38/42/20 (RNT 20: 18 hand + 92/300 auto); mix_skip 8/347 gated.
P5 (Dec 04): danger 5 (55/211+288/211 patrol twins, 108/340+272/340 wagon twins, 278/44 fight) + notices 210/307/324 (Ring/Vashna+Sword gated, RNT6 + victory4 skips) + MC enable.
P6 (Dec 04): review p9-p15 locked, expects hold 38/42/20 + danger5/notice3 + MC ALLOW12 (no growth); fuzz walk 240/350 info-only (19 P2 disc-gate roots, Kai-configs never satisfy Magnakai gates; item gates walk-open).
P16 R1 (Dec 04): expects hold 38/42/20 + danger5/notice3 + MC ALLOW12 (FAILMID11 82=5.4 pass, no growth); fuzz loop-skip 201/314 kept (pick201 avoids branch misclassify).
P17 R2 (Dec 04): expects hold 38/42/20 + danger5/notice3 + MC ALLOW12 (FAILMID11 82=5.4 pass, no growth); wager/swap/stake choices preserve diverts, walk240/350 hold.
P18 R3 (Dec 04): expects hold 38/42/20 + danger5/notice3 + MC ALLOW12 (FAILMID11 82=5.4 pass, no growth); steal-restore/gates/escape preserve diverts, walk240/350 hold.
P19 R4 (Dec 04): expects hold 38/42/20 + danger5/notice3 + MC ALLOW12 (FAILMID11 82=5.4 pass, no growth); laumspur/display/loud/label preserve diverts, walk240/350 hold.
"""

QA = {
    "book": "09",
    "full_json": "book09_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b9_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [8, 347],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1, 146, 300, 350],  # P1 observed: sect1 83.6w/5014ch + sect146 47.6w/2857ch + sect300 45.2w/2713ch + sect350 70.5w/4229ch; split at P2
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "danger_choices": {55: 211, 108: 340, 272: 340, 278: 44, 288: 211},
    "notice_texts": {210: "without a Psychic Ring or the Dagger of Vashna", 307: "without the Sommerswerd", 324: "without the Sommerswerd"},
    "expected_combat_knots": 38,  # P1 observed-good
    "expected_combat_blocks": 42,  # P1 observed-good
    "expected_rnt_knots": 20,  # P2 observed-good (18 hand + 92/300 auto)
    "expected_combat_list": [3, 10, 32, 36, 46, 82, 85, 86, 97, 98, 104, 116, 119, 127, 128, 129, 148, 166, 182, 188, 191, 214, 217, 220, 238, 244, 249, 254, 260, 277, 285, 301, 308, 309, 316, 322, 327, 336],  # P1 observed-good
    "expected_rnt_list": [8, 38, 72, 91, 92, 95, 99, 137, 141, 201, 215, 216, 229, 230, 231, 239, 286, 300, 314, 347],  # P2 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [201, 314],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (disabled P0; enable at P5) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 42, "knots": 38, "evAllow": 8, "drain": 0, "surprise": 3, "capped": 1, "r1": 0, "double": 7, "javek": 0, "ally": 0, "carry": 0, "temp": 14, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 3, "thresh": 0},
    "mc_allow_midlow": [10, 82, 85, 128, 129, 148, 182, 188, 214, 220, 277, 336],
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
