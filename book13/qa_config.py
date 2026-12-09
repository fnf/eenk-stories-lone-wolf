"""Book 13 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold: p8 disabled, montecarlo disabled, expects TODO (None = not locked yet).
P1 (Dec 09): expects locked 51/51/35 + lists, orphans allow [15,26,146] riddle-footnote triage, MC still OFF (variant tallies in mc_expect for later MC phase); mech gates [10,199,230] stay failing as P3 heal-owned (allows []).
P2 (Dec 09): TODO 0 (except [10,199,230] P3-owned restores under logged mech allows below), riddle diverts coded so orphan_allow emptied, readability_focus splits 1/260/286/309, expects held 51/51/35.
P3 (Dec 09): mech allows emptied (explicit +3 restores coded sects10/199/230; P3-owned phase closed), expects held 51/35.
P5 (Dec 09): danger 3 legs/3 knots (ungated -> pure death sect30; gated-coded death legs 0, forced RNT 8 skipped) + notices 0 coded; MC enable (expect/allow observed-good, see decisions.log).
P6 (Dec 09): illustrations/small only (20 ill verified 1:1 + 22 small/13 unique inserted); no qa_config data change, expects/danger/MC held.
P9 (Dec 09): bow-strict/label/loud audit (enrich_p9; quiver cap6 correction, Bow RNT+3 picker labels, 29 loud prints); no qa_config data change, expects/danger/MC held.
P10 (Dec 09): discipline/possession gates + consumes audit (enrich_p10; danger3 intact); no qa_config data change, expects/danger/MC held.
QA-GATE (Dec 09): directed_test=b13_gm static conditional-reachability in qa_fuzz (12 optimal legal presets + null + fungi + AND110 + all-on; no initial-state injection in harness); mc_check_sword flipped True via mc_dbl_rules_cond opt-in (sect131 cond-double proof in decisions.log, ALLOW37/expects unchanged); boss legal-CS sanity log-only (9/9 flagged at CS25, no config/stat change).
R1 (Dec 09): worn Robe/Mask gates read carried-or-worn (b13_has_worn_*; directed harness regex-compatible); takes57/25 + offers21 tallies are enrich_p11-internal (no qa_config data change; danger/MC/expects held).
R2 (Dec 09): dose drink offers (pre/post-combat tunnels) + sect66-independent print fixes coded rails-side; Took-print census 60 (57 TAKES + 3 Took-Quiver); no qa_config data change (danger/MC/expects held).
R3 (Dec 09): special-weapon equivalences (sect81/243/295), sect301 gated post-tunnel print, sect66 Alether top-up, cs_now header snapshots; enrich_p11 locks exact MC_ALLOW list + gate conditions; directed WORN leg-level ev checks; no qa_config data change (danger/MC/expects held).
Later phases must update: expected_combat_knots/blocks + expected_combat_list
(numeric triage TODO at P1; signal sects are not expects),
expected_rnt_knots + expected_rnt_list (triage TODO at P1),
rnt_mix_skip, readability_focus, danger_choices, notice_texts,
montecarlo_enabled + mc_expect + mc_allow_midlow.
Regexes/params cloned from book12 (generic gates + threshold); b13_ prefix for per-book code.
No ALLOW-list growth without a decisions.log entry.
"""

QA = {
    "book": "13",
    "full_json": "book13_full.json",
    "orphan_allow": [],  # P2: riddle diverts coded in sect48/158/227 (146/26/15 real diverts); emptied
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b13_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],  # P1 triage done: no over-threshold/gated RNT mods (decisions p1-rnt-census)
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1, 260, 286, 309],  # P2 splits (each 2 pages <=40w)
    "mech_untodoed_allow": [],  # P3: explicit +3 restores coded sects10/199/230 (decisions.log p3-restores); allows removed
    "mech_nodigit_allow": [],  # P3: same; allows removed
    "danger_choices": {12: 30, 70: 30, 268: 30},  # P5 observed-good (3 legs/3 knots, ungated -> pure death sect30)
    "notice_texts": {},  # P5: 0 coded (no B11-234 coded pattern in B13)
    "expected_combat_knots": 51,  # P1 observed-good (38 plain + 10 temp + 1 win_branch + 2 threshold; numeric-stats triage == draft list)
    "expected_combat_blocks": 51,  # P1 observed-good (1 block per knot)
    "expected_rnt_knots": 35,  # P1 observed-good (8 auto-silent + 26 hand-silent + 1 cost-loud sect52)
    "expected_combat_list": [3, 11, 25, 27, 31, 38, 45, 47, 54, 55, 56, 74, 80, 86, 90, 100, 107, 114, 120, 125, 131, 137, 144, 147, 149, 156, 157, 167, 185, 186, 202, 212, 216, 221, 225, 237, 243, 258, 262, 263, 272, 275, 283, 291, 295, 301, 302, 315, 325, 339, 345],  # P1 observed-good
    "expected_rnt_list": [9, 14, 29, 36, 52, 59, 68, 78, 81, 82, 91, 104, 116, 124, 130, 151, 161, 174, 176, 182, 220, 226, 241, 245, 248, 251, 270, 303, 305, 307, 313, 319, 330, 331, 336],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "b13_gm",  # QA-GATE: directed_b13 in qa_fuzz (static conditional reachability, deterministic optimal fillers)
    # --- qa_montecarlo (disabled at P0; enable with combat/danger tuning) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 51, "knots": 51, "evAllow": 4, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 1, "javek": 0, "ally": 0, "carry": 0, "temp": 10, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 1, "thresh": 2},  # P5 observed-good PARSE (P1 tallies + double1=harness double_eloss-string sect131, missed in P1 call-variant tally)
    "mc_allow_midlow": [11, 25, 27, 31, 38, 45, 47, 54, 56, 80, 86, 90, 100, 114, 120, 125, 131, 147, 149, 156, 157, 167, 186, 202, 212, 216, 221, 237, 243, 258, 262, 291, 295, 301, 302, 315, 325],  # P5 observed-good ALLOW37 harness-mid<=5 (per-sid stats in decisions.log)
    "mc_check_timeouts_zero": True,  # P5 observed-good: probe total timeouts 0 across all sim cells
    "mc_check_evdead_zero": False,  # P5 observed evDead nonzero 38/80/125/295 (21.5/22.8/66.8/95.3): evade sects can die pre-evade by design
    "mc_check_sword": True,  # QA-GATE: cond-double modelled via mc_dbl_rules_cond (rules-side Somm gate); sect131 delta +3.9 (proof in decisions.log). P5 False superseded.
    "mc_dbl_rules_cond": True,  # QA-GATE: dbl cond detection also reads rules.ink pattern (opt-in, other books unaffected)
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
