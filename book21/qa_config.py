"""Book 21 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (Dec 10): scaffold cloned from book20 qa_config structure with B21
identity (book "21", book21_full.json, b21_ prefix in mech_code_re).
B20-final data values NOT carried over — reset to P0 state per the
B20-clone trap (B20 final has directed_test "b20_gm" + Monte Carlo
enabled; B21 must not inherit either): directed_test "none"
(qa_fuzz DIRECTED_SKIPPED; directed_b21 deferred to QA-GATE phase),
montecarlo_enabled False (MC keys inert empty placeholders, locked
at MC-enable phase), readability_focus [] (readability splits
deferred to P2, gate FAIL expected until then), expects + combat/rnt
lists None TODO (locked at P1 numeric triage, NOT locked blindly at
P0), orphan_allow [23, 125] at P0 only (investigation orphans;
re-derive at P1 ingest and remove/adjust then), danger_choices {},
notice_texts {}, mech allows + rnt skips [], readability_fail True
cloned. P1-P6 phases update this header phase-by-phase (B20 pattern).

P1 (Dec 10): numeric triage locked -- expected_combat_knots/blocks 23/23
(p.combat23 census, CS33-44/END35-40, draft combat() calls 23/23) and
expected_rnt_knots 30 (RNT30 census: 11 draft roll_rnt sects + 19
hand-rnt bands; band/mod coding deferred P2 per parent P1 scope --
rules.ink still B20-clone placeholder, GM helpers not coded against)
both lists; orphan_allow [] (puzzle diverts 40->23, 174->125 coded;
sect251 footnote nothing-to-offer ->321 coded as verified missing
link; post-P1 graph 535 edges/0 unreachable). rnt_mix_skip /
rnt_bespoke_skip [] held (loud-shape derivation deferred with RNT
coding to P2/P6, contra B20 P1 bespoke [15,83] -- B21 has no P1-coded
loud RNT shapes); mech_untodoed_allow [28, 159] P2-debt (deterministic
+3/+2 END prose restores without draft TODO, B20 P1 sects138/167
precedent; emptied at P2 coded-loss/restore sweep; mech_nodigit on
the same sects carries no allow per B20 P1, cleared by P2 coding).
All other P0 values held (directed none, MC OFF, readability focus
[]/fail True, danger/notice {}, mech allows []).

P2 (Dec 10): gates/takes/gold/meals/drains/FP/shops coded in
enrich_p2; mech_untodoed_allow [40, 327] (28/159 debt emptied,
deterministic restores coded B20 precedent; 40/327 FP-allow rulings
sect40 prize booked sect23 / sect327 Fernant-not-player funds); readability splits coded at
sects287/150/281/235/344/1/290/232 and readability_focus locked to
that list (B20 P2 precedent); TODO 236->37 with ALL remaining
TODOs P3/P5-owned (hand-rnt15 P3 wizard incl. mech-item2 on
sects126/212, immunity13/temp5/evade2 P5). All other P1 locks held
(combat23/RNT30 census, orphan_allow [], directed none, MC OFF).

P3 (Dec 10): Senior wizard + meal loud prints + RNT-15 + capped Curing
tick wired in enrich_p3/rules.ink; expect-rnt now 30/30 PASS and
rnt_partition PASS (roll<SID> band naming, no skip enrolment);
TODO 37->20 (immunity13/temp5/evade2 P5 debts only). NO data change
at P3 (B20 P3 precedent): combat23/RNT30 expects+lists, orphan_allow
[], readability_focus, mech allows [40, 327], rnt skips [] all held;
directed_test none + montecarlo_enabled False held until QA-GATE.

P4 (Dec 10): bow-strict fire gates/spends + danger suffix + media
verify coded in enrich_p4; danger_choices {187: 18} locked (1 leg:
sect187 choose-not ->18 death terminal, live siblings ->123/47
code-ungated at P4 so danger not notice; B20 P4 precedent) +
notice_texts {} held (0 notices coded, census-checked). TODO held
20 (immunity13/temp-mods5/evade-rounds2, all P5 debts -- no bow
TODOs existed at P3, P4 adds none and clears none). All other P3
locks held (combat23/RNT30 expects+lists, orphan_allow [],
readability_focus, mech allows [40, 327], rnt skips []);
directed_test none + montecarlo_enabled False held until QA-GATE.
P5 (Dec 10): combat audit coded in enrich_p5 (immunity families F1/F2/F3,
temp mods, ignore-rounds, weaponless round-1, sect31 win-rounds gates,
gates x37 legs incl. sect187 siblings, sect33 Bow ruling, Alether drink
offer, Cowana post-combat swallow); qa_full todo PASS total=0. NO data
change at P5 (B20 P5 precedent): danger_choices {187:18} unmoved (danger
leg stays ungated; only its discipline siblings were gated), expects/
lists, orphan_allow [], readability_focus, mech_untodoed_allow [40, 327]
(FP rulings, not debts), rnt skips [] all held; directed none + MC OFF.

P6 (Dec 10): final audit locks via enrich_p6 (audit-only, all
checks): gated92 cond dict exact (plain44/newdisc14/barditem1/
bow7/gold15/winrounds2/itemmisc9), combat23 tuples + immunity
families F1x9/F2x3/F3x1, RNT30 bands, END losses 41sects/45occ +
restores x9, meals x12, gold-pay occ51/25sects, danger {187:18}
held, VAR census 136/134/76, media20 ill1-20 + cover 480x800.
DATA changes at P6 stage: NONE (all P5 data held; rnt skips
[]/[]/[] confirmed -- B21 has no loud RNT shapes, every RNT sect
partitions clean in qa_full/qa_fuzz).
qurtstff/frontmatter PNGs FINAL: left unpacked (0 IMAGE warrant).

QA-GATE (Dec 10, same final phase per parent scope; B20 split
pattern): directed_test=b21_senior static conditional
reachability in qa_fuzz (census92 plain44/newdisc14/barditem1/
bow7/gold15/winrounds2/itemmisc9; 9 optimal Senior5 per-GM-disc
presets + 4 new-disc presets + NULL + bow/gold/win-rounds/item/
barditem route presets + immunity/temp/Alether/Cowana/sect33
textual locks + all-on ceiling + victory search + legal union
350/92/5-terminals -- see decisions.log qa-directed);
MC ENABLED with real N2000 probes (mc_expect observed-good
23/23/evAllow2/temp5/all-else0, mc_allow_midlow ALLOW23,
timeouts flipped True on probe evidence (tot_t=0), all other
checks held False incl helm 0/0 -- see decisions.log qa-mc-*).
DATA changes at QA-GATE: directed_test + MC keys only.
Enrich_p6 asserts the enabled finals exact.

R1 (Dec 10) + R2 (Dec 13): census figures in the dated paras above are
stage-local and superseded -- R1 gold gates moved gated92->95 (gold
15->18; census95 cond dict in enrich_p6 + directed_b21). DATA unchanged
at R1/R2 (directed_test/MC finals held); R2 = ->-> tunnel-return crash
fix (sects30/132/142/155/184/242/249/317) + print-only label honesty +
audit hardening (enrich_p3 exact-16 LIST + value-exact reset audit),
no qa_config data change. R3 (Dec 13): gated95->96 (sect7 bought7
decline gate, itemmisc10; directed_b21 census96, VAR137) --
DATA unchanged at R3.
"""

QA = {
    "book": "21",  # P0
    "full_json": "book21_full.json",
    "orphan_allow": [],  # P1: puzzle diverts coded (40->23, 174->125) + sect251 footnote ->321; allow removed
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P1: generic 7-arg combat_capped form
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b21_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],  # P6 held [] (no loud/mix RNT shapes in B21; every RNT sect partitions clean)
    "rnt_bespoke_skip": [],  # P6 held [] (B21: no loud RNT shapes; R1 doc hygiene removed the B20-clone sects15/83 comment)
    "readability_allow": [],
    "readability_fail": True,  # gate-on; focus x8 locked at P2
    "readability_split_marker": "// P2: split long",
    "readability_focus": [287, 150, 281, 235, 344, 1, 290, 232],  # P2: split sects locked (B20 P2 precedent)
    "mech_untodoed_allow": [40, 327],  # P2: 28/159 debt emptied (coded); 40/327 FP-allow (prize booked sect23 / Fernant pays 20GC not player funds; B02/B06 FP-allow precedent)
    "mech_nodigit_allow": [],
    "danger_choices": {187: 18},  # P4: 1 leg/1 knot ungated choice -> death terminal sect18 (choose-not leg; siblings ->123/47 gated at P5)
    "notice_texts": {},  # locked {} at P4, held P6
    "expected_combat_knots": 23,  # P1 locked: combat23 census
    "expected_combat_blocks": 23,  # P1 locked 23 (draft combat() calls 23/23)
    "expected_rnt_knots": 30,  # P1 locked: RNT30 census (11 draft rolls + 19 hand-rnt bands coded P2/P3)
    "expected_combat_list": [5, 21, 31, 43, 44, 50, 60, 94, 120, 135, 162, 192, 204, 210, 230, 248, 257, 261, 266, 279, 300, 303, 331],  # P1 locked
    "expected_rnt_list": [42, 46, 51, 55, 91, 98, 126, 136, 138, 144, 156, 157, 170, 173, 197, 212, 216, 244, 260, 263, 270, 280, 283, 292, 297, 308, 322, 325, 337, 345],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # locked [] at P6
    "rnt_unit_283_detail": False,
    "directed_test": "b21_senior",  # QA-GATE: directed_b21 in qa_fuzz (static conditional reachability, Senior 5-of-16 presets; census95 after R1)
    # --- qa_montecarlo (ENABLED at QA-GATE, N2000 probes) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19/B20 policy, B21 evidence)
    "mc_expect": {"blocks": 23, "knots": 23, "evAllow": 2, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 5, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (23/23; evAllow2 sects21/331 evade-after-3; temp5 = combat_temp sects44/162/192/257/261; all else 0)
    "mc_allow_midlow": [5, 21, 31, 43, 44, 50, 60, 94, 120, 135, 162, 192, 204, 210, 230, 248, 257, 261, 266, 279, 300, 303, 331],  # QA-GATE observed-good ALLOW23 = FAILMID23 at N2000 (ALL parsed sects mid<=5: max sect31/257 mid0.3; harness mid CS15/END25 far below B21 creation ranges CS25-34/END30-39 + Kai Weapon +5 -- balance note only, no source-faithful mechanic retuned)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: flip probe PASS tot_t=0 at N2000 (all cells resolve win/dead/evaded <=50 rounds; B20 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip FAILS (evDead=[21, 331] 49.4%/49.2% at N2000, evAllow2 sects21/331 evade-after-3; faithful evade-death rate)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0, flip PASS PARSE unchanged double0; B19 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in present x3 clones (double_eloss==1 and has_sommerswerd()==1) but inert, flip PARSE unchanged double0 (0 double knots in B21 chunks; B19 precedent)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (no setter in rules/chunks; kit 5-of-10 has no Shield) and flip mean flat 0.1->0.1 shieldMean FAIL at N2000
    "mc_check_helm": False,  # QA-GATE KEPT False: census SilverHelm grants=0 (Senior new-only wizard, no Vet grant; b21_has_helmet setter x0) and flip (True,cs2) mean flat 0.1->0.1 helmMean FAIL at N2000
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip cs2 probed, mean flat)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/sections occ0); flip mean 0.1->0.1 rounded (raw rise mean-only, no obtainable item -> no flip per B18/B19/B20 standard)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
