"""Book 04 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold (Nov 29): p8 disabled, montecarlo disabled.
Expects = draft P0 observed-good (combat 45/55, RNT 28 draft + 6 hand-rnt deferred).
P1 (Nov 29): real combat (45 knots / 58 blocks = 55 + 3 capped-carry residuals),
RNT 34 (ingest signal list), mix_skip gated+RNT (67/117/173, B2-122 precedent),
overlap_skip timed-routing heal1+heal1 (36/47/56 both legs fought, Healing suppressed; B3-164/200/208 precedent).
P2 (Nov 29): gates+bulk 87 knots TODO 96->0, nodigit_allow 281/298 (explicit no-restore lore).
P3 (Nov 29): Alether/heal/meal (45/58 + 37 + 13, no QA change). P4 (Nov 29): wizards New/Veteran, QA green. P5 (Nov 29): OR/rank/potion/heal/warnings (danger hotfix landed P7).
P6 (Nov 29): montecarlo enabled (45/58, evAllow14 drain1 surprise1 capped5
carry3 temp2 breath2 oneround1, r1_0 double0); timeouts unchecked
(capped-survive 193/260 + oneround 333 timeouts by design); evdead checked
(trial all-zero); ALLOW starter [122,193,260,325,333] (trial FAILMID
122/193/333 subset; see decisions.log MC triage).
P7 (Nov 29): review round (danger/notice gate data; mc_check_sword documented vacuous).
P8 (Nov 29): review round 2 (labels 21/297/165, DVal/backpack prints, wizard Back/warning; expects unchanged).
P9 (Nov 29): review round 3 (labels/typo/wording 15 knots, tools-aware drop 22, vet Laumspur intent, gated census 33->36; expects unchanged).
P10 (Nov 29): review round 4 (133 bold repair + potion gate, 13 label knots, 272 loud print, armoury Back; expects unchanged).
"""

QA = {
    "book": "04",
    "full_json": "book04_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_capped_carry|_capped|_drain|_surprise|_temp|_breath|_oneround)?\(",
    "capped_re": r"combat_capped(?:_carry)?\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_capped_carry|_capped|_drain|_surprise|_temp|_breath|_oneround)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [36, 47, 56],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [67, 117, 173],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": None,
    "readability_focus": [],
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [281, 298],
    "danger_choices": {105: 267, 109: 347, 161: 144, 235: 177},
    "notice_texts": {168: "without the Sommerswerd", 246: "without the Sommerswerd",
                     296: "without the Sommerswerd", 133: "any END loss here"},
    "expected_combat_knots": 45,
    "expected_combat_blocks": 58,
    "expected_rnt_knots": 34,
    "expected_combat_list": [14, 26, 36, 46, 47, 53, 56, 62, 65, 77, 88, 89, 90, 93, 108, 114, 122, 125, 133, 138, 143, 147, 153, 169, 176, 186, 193, 194, 196, 198, 202, 208, 233, 234, 260, 277, 284, 285, 287, 299, 308, 310, 316, 325, 333],
    "expected_rnt_list": [11, 13, 31, 35, 43, 50, 59, 63, 67, 75, 96, 112, 117, 126, 128, 154, 173, 183, 189, 194, 207, 211, 225, 234, 240, 247, 249, 271, 304, 309, 312, 319, 343, 345],
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (enabled P6) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 58, "knots": 45, "evAllow": 14, "drain": 1, "surprise": 1, "capped": 5, "r1": 0, "double": 0, "carry": 3, "temp": 2, "breath": 2, "oneround": 1},
    "mc_allow_midlow": [122, 193, 260, 325, 333],
    "mc_check_timeouts_zero": False,
    "mc_check_evdead_zero": True,
    "mc_check_sword": True,  # vacuous in B4 (no dbl/R1; regression guard only)
    "mc_check_shield": True,
    "mc_check_helm": False,
    "mc_check_waist": False,
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
