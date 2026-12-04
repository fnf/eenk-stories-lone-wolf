"""Book 08 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

No logic here; per-book differences live in the QA dict below.
P0 scaffold (Dec 02): p8 disabled, montecarlo disabled, expects TODO.
Regexes/params copied from book07 (generic gates); counts/lists/focus stay
TODO until P0 ingest+draft produce observed-good values.
P0 triage (Dec 02): expects locked 37/39/4 (combat 37 knots/39 blocks incl
13 x2 + 287 x2 sequential, RNT 4 auto: 86 1-way cost + 28/102/296 2-way);
readability focus [1, 350] (96.4/55.8 wrapped); p8 off, MC off.
P1-3 (Dec 02): TODO 155->0, RNT 4->16 (12 hand wired), orphans 4->0 (riddles
112/126/141/338->3/16/59/7), sect1/350 split (4pp/3pp), expects 37/39/16.
P5 (Dec 02): danger 9 (31/132/142/211/216/258/283/337/344 free-choice death,
 RNT6 + combat13 + forced6 + victory267 skips) + notices 211/283 + MC enable
 (venom/rdrain b8_, Magnakai-tier ALLOW, Kai-baseline conservative).
P6 (Dec 02): small13 (11 unique, s5 x2 + s11 x2 reuse, K 5/1/1/1/1/1/1/1/3/1/1/1/2)
 + large20 verified + cover 480x800 + thumb.
P10 (Dec 02): 21 discipline gates + 123/194/204/305 item gates + 214 labels + 130 flag + 258 notice3 + 168/201 caps + jar37 + R1/Psi/Tutelary/SilverBow/Helm/Mace/quiver rules.
P11 (Dec 02): Sword4/Lodestone/Pass gates + 305/242 choices + 269 toolkit + 287/13 combat + loud2/labels/caps; expects unchanged (gated44->49 INFO-only).
P12 (Dec 02): single-potion 331/349/178/156 + Bow-kept/Mace/Bow-loss + multi-Sack/Map/labels/top-up; expects unchanged (gated49->51 INFO-only).
P13 (Dec 02): Alether-pre/214/Ring/Vet/269/labels/dup; expects unchanged (gated51->52 INFO-only).
P14 (Dec 02): 13-cap6/258-gate/316-afford/269-comments; expects unchanged (gated52 INFO-only).
P15 (Dec 04): RNT presentation verify 16/16 + loud sweep 18/86 (0 patched, P1/P9 intact); expects unchanged (gated52).
"""

QA = {
    "book": "08",
    "full_json": "book08_full.json",
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b8_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1, 350],  # P0 observed: sect1 96.4w/5784ch + sect350 55.8w/3347ch; split at P2
    "mech_untodoed_allow": [],
    "mech_nodigit_allow": [],
    "danger_choices": {31: 237, 132: 263, 142: 21, 211: 75, 216: 21, 258: 75, 283: 165, 337: 200, 344: 21},
    "notice_texts": {211: "hand weapons cannot harm", 258: "hand weapons cannot harm the Helghast", 283: "calling to the dwarf is fatal"},  # P10: 258 added (211 parity)
    "expected_combat_knots": 37,  # P0 observed-good (13 x2 + 287 x2 sequential)
    "expected_combat_blocks": 39,  # P0 observed-good
    "expected_rnt_knots": 16,  # P1 observed-good (4 auto + 12 hand wired)
    "expected_combat_list": [8, 13, 30, 38, 40, 41, 47, 52, 74, 88, 101, 106, 110, 155, 159, 162, 164, 169, 183, 199, 205, 231, 233, 241, 251, 252, 257, 265, 287, 298, 305, 308, 313, 323, 333, 339, 346],  # P0 observed-good
    "expected_rnt_list": [17, 18, 28, 45, 54, 77, 86, 102, 117, 122, 176, 209, 246, 284, 296, 310],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "none",
    # --- qa_montecarlo (enabled P5; B8 venom/rdrain, Kai-baseline conservative, Magnakai declinable kept) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 39, "knots": 37, "evAllow": 6, "drain": 0, "surprise": 0, "capped": 1, "r1": 0, "double": 4, "javek": 0, "ally": 0, "carry": 0, "temp": 17, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 1, "thresh": 0},
    # P5: 30/183 34/48 drain2 Helghast (mid 0.8/0.0 worst-case no-Psi/no-Spirit, high 80.8/15.6); 308 38/48 drain2 double (mid 0.4, high 21.7, boss); 47 28/40 drain2 (mid 0.0, high 99.5); 101 23/30 -3 no-Animal (mid 2.9, high 100); 110 25/45 ev3 MB-only (mid 2.1, high 100); 159 28/45 pre5 halve-unmodelled (mid 0.0 worst-case, high 100, Paido halve helps real); 199 26/43 halve-unmodelled (mid 0.2, high 100); 257 capped2 (mid 0.0, high 61.9, timeout163); 323 24/42 ev3 unarmed-R1-2 unmodelled (mid 3.3, high 100); 339 23/33 ev3 -8 no-Nexus (mid 0.3, high 100, evDead46).
    "mc_allow_midlow": [30, 47, 101, 110, 159, 183, 199, 257, 308, 323, 339],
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
