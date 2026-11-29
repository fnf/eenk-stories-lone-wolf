"""Book 05 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P2 (Nov 29): gates+bulk 116 knots, TODO 125→0, puzzles 58/331, orphans 0, mech 0/0.
Expects = P1 observed-good (39/39/34 unchanged). MC enabled P5 (39/39/6/0/3/7/0/0/0/0/0/4/0/1/2/1/1/1, 18-field blocks/knots/evAllow/drain/surprise/capped/r1/double/javek/ally/carry/temp/breath/oneround/doubleUncond/rntTrap/parry/cap2ev, ALLOW starter 20/223/253/330/353).
P5 (Nov 29): Sword gates 212/264/289/333 + danger 163/204/311/335 + notices
357/355 + 264 MS fix + readability 1/200 Continue-split (B2-350 pattern).
(P10: 333 warning removed P9, gate kept; 333 ungated notice, not ungated choice.)
P7 (Nov 29): review2 gates/actual/labels/rules-sync; expects unchanged (39/39/34).
P8 (Nov 29): review3 deducts/gates/shop/bleed-cure/kourshah/jakan + MC trap/pre/helm/sword + TODO gate; expects unchanged (39/39/34), gated45, sword off, helm 0CS/2END.
P9 (Nov 29): review4 156/161/63/14/310/333/19/2/10/69/176/169/40/labels16/meal2/162 + Jakan-Arrow/loss-gating/Special-B5/count/2evade/sword/dart + QA mech-narrow/capped/notice353/sword-on; expects unchanged (39/39/34), gated46, 333 notice removed.
P10 (Nov 29): review5 270/253/56/162/353/63/20/135/161/labels8/200/160/69/loud6/127/4/91/168/355/325/166 + Alether-multi/win_branch/bleed-print/shops-gated/dead-guards/388-swap/wizards-Back/comments + QA RNT-trap/gated-WARN/split-P10/mc-winbranch/directed-b05; expects unchanged (39/39/34), gated46, capped3/winbranch4/parry1, directed b05_rare.
"""

QA = {
    "book": "05",
    "full_json": "book05_full.json",
    # --- qa_full ---
    # P10: +win_branch_parry/win_branch (4/91/168/355 fight-to-win; longer first).
    "combat_call_re": r"->\s*combat(_win_branch_parry|_win_branch|_capped_parry|_capped_2evade|_capped|_drain|_surprise|_temp|_oneround|_double|_rnt_trap)?\(",
    # P9: plain/parry 7-arg only (2evade 5-arg has no allow/ev/max to check; evade-always).
    # P10: capped_parry 0 calls (4->win_branch_parry); regex kept for plain 330/361.
    "capped_re": r"combat_capped(?:_parry)?\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    # P9: exclude generic bleed tick/cure (added 399/400, vacuous) so mech gates catch real gaps.
    # P10: +win_branch (4 win_branch calls must count as mech-code).
    "mech_code_re": r"combat(_win_branch_parry|_win_branch|_capped_parry|_capped_2evade|_capped|_drain|_surprise|_temp|_oneround|_double|_rnt_trap)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_(?!b5_bleed_cure)|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|special \?|rank_|has_one_arm|has_jewelled|has_onyx|has_graveweed|has_copper|has_cube|has_prism|has_ever|b5_(?!bleed)",
    "nodigit_scan": True,
    # P10: 162 one-arm bypass needs heal0 (exclusive branch with heal1 combat leg).
    "healing_overlap_skip": [162],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    # P10: one-line-per-skip (mixed gate+RNT or N-way, manually verified):
    # 23: 3-way with negative threshold (roll<=-1 unparseable).
    # 180: Mindblast gate + 2-way RNT.
    # 224: Onyx/Animal gates + 4-way RNT.
    # 239: Tincture gate + 2-way RNT (AND mods).
    # 282: MindOverMatter gate + 3-way RNT.
    # 312: SixthSense/Hunting gate + 3-way RNT.
    # 357: combat trap (RNT inside combat_rnt_trap, not section branch).
    # 360: double-RNT compare (roll1 vs roll2, not single threshold).
    # 372: MindOverMatter gate + 2-way RNT.
    "rnt_mix_skip": [23, 180, 224, 239, 282, 312, 357, 360, 372],
    "rnt_bespoke_skip": [127, 162, 357, 360],
    "readability_allow": [],
    "readability_fail": True,
    # P10: P5 marker kept (1/200); P10 splits (160/69) handled in qa_full via // P10: split long.
    "readability_split_marker": "// P5: split long",
    "readability_focus": [1, 200, 160, 69],
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "danger_choices": {163: 18, 204: 390, 311: 230, 335: 390},
    # P9: 333 removed (no combat, warning lied); 353 added (P8 notice was ungated).
    "notice_texts": {212: "without the Sommerswerd", 264: "without the Sommerswerd",
                     289: "without the Sommerswerd", 353: "without the Sommerswerd",
                     357: "ends the fight even if", 355: "lasts too long"},
    "expected_combat_knots": 39,
    "expected_combat_blocks": 39,
    "expected_rnt_knots": 34,
    "expected_combat_list": [4, 12, 20, 46, 57, 64, 91, 106, 110, 119, 123, 135, 159, 162, 168, 178, 190, 194, 223, 231, 240, 244, 253, 273, 280, 299, 316, 324, 330, 334, 353, 355, 357, 361, 370, 375, 387, 389, 393],
    "expected_rnt_list": [11, 15, 23, 48, 49, 56, 118, 125, 127, 146, 152, 162, 180, 198, 205, 222, 224, 229, 239, 242, 247, 275, 282, 301, 305, 312, 323, 325, 336, 357, 360, 372, 381, 392],
    # P10: INFO-only drift WARN (not FAIL); 46 stable since P9 (+19 count-gate).
    "expected_gated_count": 46,
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [127, 162, 357, 360],
    "rnt_unit_283_detail": False,
    # P10: b05_rare (BFS 106/173/175 + RNT 15/49 static; UNVISITED is sampling rarity).
    "directed_test": "b05_rare",
    # --- qa_montecarlo (enabled P5; B4-P6 pattern + B5 double/parry/trap/2evade + P10 winbranch) ---
    "montecarlo_enabled": True,
    # P10: capped 7->3 (330/361 + 2evade 20; 4/91/168/355 ->winbranch), winbranch 4, parry 1 kept (4 win_branch_parry R1 blank modeled).
    "mc_expect": {"blocks": 39, "knots": 39, "evAllow": 6, "drain": 0, "surprise": 3, "capped": 3, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 4, "breath": 0, "oneround": 1, "doubleUncond": 2, "rntTrap": 1, "parry": 1, "cap2ev": 1, "winbranch": 4},
    "mc_allow_midlow": [20, 223, 253, 330, 353],
    "mc_check_timeouts_zero": False,
    "mc_check_evdead_zero": True,
    # P9: sword on (B4 parity regression guard; no sw today so no fail, future dbl/R1 auto-gated).
    # P10: sword vacuous explicit (0 dbl/r1 knots today, 0 checks run, PASS; dblU 240/370 excluded as 100/100 0-delta).
    "mc_check_sword": True,
    "mc_check_shield": True,
    # P9: helm on trial (B5 0CS/2END; END-only benefit, expect PASS).
    # P10: helm trial PASS (87.2->87.6 mean, END-only, no fail; kept on).
    "mc_check_helm": True,
    "mc_helm_cs": 0,
    "mc_helm_end": 2,
    "mc_check_waist": False,
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
