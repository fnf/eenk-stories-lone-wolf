"""Book 07 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold (Dec 26): p8 disabled, montecarlo disabled.
P1 combat/RNT (Dec 26): expects 39/40/21 (221 wired, 129 helper-RNT excluded).
Expects = P1 observed-good (combat 39 knots/40 blocks incl 212 x2 + 221,
RNT 21 inline: 8 auto + 13 hand; 129 Adgana-RNT lives in rules helper).
P2 gates+bulk: TODO 90->0, readability 1 split, orphan34 wired via 100, 250 nodigit fixed.
P5 (Dec 01): content gates 66/313/224/15 + Bow+Arrow 10 + arrows strict (79/152/206 +1, 232/196/314 0) + danger 22/186/220/282 + notices 66/282 + MC enable (venom/rdrain, Magnakai-tier ALLOW11, Kai-baseline conservative).
P6 (Dec 01): review1 (Sword 98/298/287/259 + Bow/disc gaps 69/295/276/164/265/117 + arrows 50/276 + labels + loud 122/Helmet/Waistcoat) + small14 + danger twin 304/64 (skips 282-Fight/2-46/107/287 logged).
P7 (Dec 01): review2 (26 WM-sword/27 mace-whole/214 Psi/233 choice/56 cap6/BoneSword + 14 disc gates + light nouns + loud33 + Adgana non-win/spear-stash rules; defers Broadsword/0-arrow/info-only/100-306/335/device).
P9 (Dec 02): review3 (Div 135/187 + Path 239 gates + 241 floor/131 Bow/15 cap6 + 107 label + 59/104 loud; expects unchanged 39/40/21, danger5/notice2, MC ALLOW11; fuzz 280/350).
P10 (Dec 02): review4 (27 auto/178+221 fallback+gather H3 + 250/200/309/315 danger + 5 loud/270 label/314+196+124+180 comments; expects 39/40/21, danger9/notice2, MC ALLOW11; fuzz 281/350 RNT21/21).
P11 (Dec 02): review5 (214 Nexus-waive/43 convert-only + 161/236 rack offers + 2/46 danger both-arches + 314/196/232 comments; expects 39/40/21, danger11 keys/13 legs/notice2, MC ALLOW11).
P12 (Dec 02): review6 (222 -3/131+32 WM-loss + 265/107/287 danger + 66 fatal/257 notice + 252 label + 5/27/43/79 comments; expects 39/40/21, danger14 keys/16 legs/notice3, MC ALLOW11).
P13 (Dec 04): Issue #3 follow-up RNT loud (241 0-damage + 129 Adgana 13-site prints; expects unchanged 39/40/21, danger14/notice3, MC ALLOW11; fuzz 281/350 RNT21/21).
"""

QA = {
    "book": "07",
    "full_json": "book07_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b7_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1],
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "danger_choices": {22: 77, 186: 64, 220: 28, 282: 159, 304: 64, 250: 300, 200: 254, 309: 254, 315: 254, 2: [349, 163], 46: [349, 163], 265: 121, 107: 51, 287: 84},
    "notice_texts": {66: "without a Sword", 282: "opening the doors is fatal", 257: "evading leads"},
    "expected_combat_knots": 39,
    "expected_combat_blocks": 40,
    "expected_rnt_knots": 21,
    "expected_combat_list": [8, 19, 27, 40, 45, 50, 62, 75, 76, 78, 81, 93, 118, 126, 142, 174, 178, 198, 202, 206, 212, 214, 219, 221, 233, 235, 245, 249, 253, 257, 280, 285, 290, 299, 301, 314, 316, 319, 325],
    "expected_rnt_list": [26, 35, 39, 55, 85, 86, 116, 128, 148, 166, 169, 175, 185, 225, 241, 255, 266, 327, 328, 337, 343],
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (enabled P5; B7 venom/rdrain, Kai-baseline conservative, Magnakai declinable kept) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 40, "knots": 39, "evAllow": 9, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 7, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 7, "thresh": 0},
    # P5: 40/50/75/206/316/319 win_branch 28-30/35-39 timed spikes (mid 0-1% vs high 100%, Magnakai-tier, slow still wins); 174 Sword-gated 33/45 (mid lacks Sword, high 96%); 202 non-Sword 25/45 (mid 2% vs high 100%); 219 pre6 + weapon-down -4R1-2 + venom x2 unless Curing (mid 4% worst-case vs high 100%); 221 Zagothal 29/28 ev2 + Invis free (mid 4% vs high 100%, boss); 301 22/60 ev4 + venom x2 unless Curing (mid 2% worst-case vs high 100%, boss).
    "mc_allow_midlow": [40, 50, 75, 174, 202, 206, 219, 221, 301, 316, 319],
    "mc_check_timeouts_zero": True,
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
