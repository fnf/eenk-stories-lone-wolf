"""Book 20 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (Dec 10): scaffold cloned from book19 structure (book19->book20 prefix in
mech_code_re) with pattern renames only; B19-final data values NOT carried
over. Reset to P0 state per B19/B18 P0 precedent (book19/qa_config.py P0
header + book19/decisions.log scaffold entries): directed_test "none"
(qa_fuzz DIRECTED_SKIPPED; directed_b20 deferred to QA-GATE),
montecarlo_enabled False (MC keys inert placeholders, locked at MC-enable
phase), readability_focus [] (readability splits deferred to the P2 phase,
gate FAIL expected until then), expects None TODO (locked at P1 numeric
triage -- pre-scaffold investigation maintext census combat26/RNT44 noted,
NOT locked blindly at P0), orphan_allow [10, 57] per P0 ingest output
(puzzle answers via diverts 239->10, 297->57, 338->57 coded at P1; remove
allow then), danger_choices/notice_texts {}, mech allows + rnt skips [],
readability_fail True cloned. P1-P6 phases update this header
phase-by-phase (B19 pattern).

P1 (Dec 10): numeric triage locked -- expected_combat_knots/blocks 26/26
(combat26 census; 23 plain + 3 Skarn-Ska combat_temp sects64/185/211) and
expected_rnt_knots 44 (RNT44 census; 42 coded at P1, sects129/151 drains
P2-bound, draft roll_rnt lines already counted) + both lists; orphan_allow
[] (puzzle diverts 239->10, 297->57, 338->57 coded, answer sects fed);
rnt_mix_skip [] derived (no >=9 second thresholds in B20 bands);
rnt_bespoke_skip [15, 83] (loud pick-loss then THREE secret-name guess
legs: qa 3-way partition shape inapplicable, legs are not RNT bands);
mech_untodoed_allow [138, 167] P2-debt (deterministic -4 END prose losses,
B19 P1 mech-allow precedent; emptied at P2 coded-loss sweep). All other
P0 values held (directed none, MC OFF, readability focus []/fail True).

P2 (Dec 10): mech_untodoed_allow [] (sects138/167 deterministic -4 END
losses coded by enrich_p2, debt emptied); readability_focus locked to the
11 split sects [160,90,23,84,33,13,232,89,180,53,290] (enrich_p2 split
pass, B19 P2 precedent; gate expected PASS). All other P1 locks held
(expects 26/26/44, orphan [], rnt skips, directed none, MC OFF).

P3 (Dec 10): wizard pickers + meal hunted-print upgrades coded
(enrich_p3, meals sects88/95/158/196/204); doc-note only, NO data/lock
change (expects 26/26/44 + lists, orphan [], readability_focus held,
danger/notice {}, mech allows [], rnt skips, MC OFF, directed none --
no wizard locks at P3 per B19 precedent; VAR census is P6 scope).

P4 (Dec 10): danger/notice + media + bow-strict coded (see decisions.log
p4-*); danger_choices {5:[171,56], 15:[96,289], 28:128, 39:[96,289],
44:[96,289], 70:209, 71:[171,56], 77:209, 83:[96,289], 105:[13,126],
153:[96,289], 249:128, 276:325, 319:[96,289], 328:[96,289]} locked
(25 legs/15 knots, ungated choice -> death terminal; sect13 paged-death
terminal included via sect105) + notice_texts {239: "without the Kunae
Ring"} locked (sole live sibling single-item gated; entry warning).
Media 47 placements/32 distinct + bow census21 enforced fail-loud in
enrich_p4 (no qa_config media/bow numeric locks, B19 P4 precedent).
All other data held: expects 26/26/44 + lists, orphan_allow [],
readability_focus [160,90,23,84,33,13,232,89,180,53,290], mech allows
[], rnt skips, MC OFF, directed none; todo FAIL (immunity19/temp14 =
33, P5-owned) expected until P5.

P5 (Dec 10): mechanics completion coded (see decisions.log p5-*):
psychic immunity 3 families x19 + Kai-ray, Sun Prince tier gates +
formal gate audit (86 new gates), temp mods x14, combat markers
(doubles/ignore/threshold), Somm/Skarn audit, sect76/48 fixes.
Doc-note ONLY, NO data change: danger_choices (25 legs) + notice
{239} held exact (sect276 siblings gated, danger leg unmoved),
expects 26/26/44 + lists held (combat mix now 13 plain + 11 temp +
2 threshold, all matched by combat_call_re), orphan [],
readability_focus held, mech allows [], rnt skips held,
rnt_unit_loop_skip [] HELD for P6 (qa_fuzz rnt_unit 38/44 on
sects15/83/48/229/281/303 loud shapes is the named P6-owned gate),
MC OFF, directed none. TODO 33 -> 0 at P5 (qa_full PASS).

P6 (Dec 10): final audit locks via enrich_p6 (807 checks): sects15/83
enrolled rnt_mix_skip [15,83] (loud pick-loss pre-choice, 3-way
parse-FAIL shape -- mix-skip-first, B19 P6 sect120 precedent) +
sects48/229/281/303 enrolled rnt_unit_loop_skip [48,229,281,303]
(loud pick-loss pre-choice, B19 P6 sects17/284 precedent);
rnt_bespoke_skip emptied (bespoke branch is book03-only in qa_fuzz).
DATA changes at P6: ONLY the three rnt skip lists above. Enrich_p6
asserts all loud shapes fragment-exact with manual enumeration.
qurtstff.png FINAL: left unpacked (frontmatter-only, 0 IMAGE
warrant; parent ruling). Laumspur tunnels held x2 (threshold/ray
exits untunnelled; parent ruling).

QA-GATE (Dec 10, same final phase per parent scope; B19 split this
after P6): directed_test=b20_gm static conditional reachability in
qa_fuzz (census130 plain40/tierpos36/tiercomp7/rankband4/tieronly3/
item12/swordjoint7/somm5/skarn4/bow3/gold2/endband2/edged3/
arrowitem1/notedged1; 11 optimal New4 + 11 optimal Vet11 Sun-Prince
presets + rank discrimination + NULL + platinum/skarn/somm/
sunprince/puzzle/gold/bow/sect283/edged/end route presets +
kai-ray/gold-pay/meal textual locks + all-on + victory searches +
legal union 350/130/21-terminals -- see decisions.log qa-directed);
MC ENABLED with real N2000 probes (mc_expect observed-good
26/26/evAllow1/temp11/double1/thresh2, mc_allow_midlow ALLOW26,
timeouts/sword/dbl_rules_cond flipped True on probe evidence, all
other checks held False incl helm 0/0 -- see decisions.log qa-mc-*;
shared qa_montecarlo h9 threshold-parser extension, additive).
DATA changes at QA-GATE: directed_test + MC keys only. Enrich_p6
asserts the enabled finals exact.

R1 (Dec 10): numeric re-sweep vs source 0 discrepancies (combat26
CS/END, RNT44 targets+thresholds incl 3-way sects181/300/335 manual,
meals/gold/Kai-ray/tier numbers); Curing tick WIRED x324 via
enrich_p3 generic_curing_pass + rules b20_curing_tick (supersedes
P3/P5 dormancy; healing 324/26 disjoint held); label-honesty sweep
x79 renames via enrich_p5 R1_RENAMES (all <=85, 0 digits). No qa
data change (MC locks held; curing/labels do not move gates).

R2 (Dec 10): wizard-reset completeness re-audit clean (all VARs
reset incl ray_only/kai_ray_used/immunity trio in
b20_clear_combat_flags + b20_wiz_reset; kai_ray_used entry resets
x3 clones); sequential-mutation sweep 0 defects; clone parity
(ray guard x3 identical, tunnels x2 by ruling). No qa data change.

R3 (Dec 10): final verification sweep (deterministic x2 exact-
command builds RC0, JSON 915073B dd1de93b; packaged snapshot
.media/.eenk/.bin produced + hashed, sidecars removed, plain
restored; standalone p1-p6 reruns patched=[]; B16-B19 regressions
PASS) -- see decisions.log r3-*. P0-P6 paras above are stage
history where superseded by QA-GATE/R1/R2/R3 paras.

R4 (Dec 10): independent re-audit round (4 parallel read-only audits,
parent-verified). Fixes, all via enrich stages: (1) 3 RNT mods
restored missed at P1 (sect181 GrandHuntmastery+1, sect208 Sun Thane
rank+1, sect335 rank-above-Sun Knight +1/level) -- supersedes the
R1/R3 "0 numeric discrepancies" verdicts for mods only (combat26 /
RNT44 bands+targets / END51 / meals / gold amounts re-verified clean
again); (2) portal second-coin choices gated at sects143/257
({gold>=1}->195, {gold>=2}->103/309, too-few fallback ->game_over;
was a free-coin live bug at gold 0/1) -- gated census 130 -> 134
(86+48), directed_b20 census134/gold6; (3) print guards: sect315
actual-delta restores (snapshot pre315a/pre315h), sect48
Deliverance +0 guard, sects48/281/303 Platinum restore pre-snapshot
guards, sects129/151 zero-gold drain print, sect307 Skarn take guard;
(4) label sweep x28 via enrich_p5 R4_RENAMES (total renames 126; all
<=85, 0 digits). Clone/wizard/reset/media/bow/danger audits clean
(held). NO MC data change (no combat call touched; MC PASS held).
-- see decisions.log r4-*.

R5 (Dec 10): independent re-audit round (4 parallel read-only audits,
parent-verified). Numeric/RNT/combat/Gold, sequential-mutation/prints,
clone-parity/wizard-reset categories CLEAN (0 live defects; sect76
Sun-Lord-conditional -2 verified fixed at P5; combat-clone Deliverance
+20 print latent-dead by creation END-max floor 30, ruled-kept).
Fixes: label residuals x6 via enrich_p5 R5_RENAMES (total renames 132;
all <=85): sect63 bare "Not." history complement, sects58/290 generic
"Neither of these ..." complements, sects41/265 "No Gold Crowns." state
assertion on a plain leg visible to gold holders, sect261 non-edged
parenthetical now "e.g.". Doc hygiene: gated figures 134 in READMEs,
TOOLCHAIN MC list B2-B20, rules.ink laumspur/header comments. NO QA
data change (labels only; gated census 134/directed/MC unchanged;
p6 checks 823 -> 828).
-- see decisions.log r5-*.

R6 (Dec 10): independent re-audit round (4 parallel read-only audits,
parent-verified). Fixes via enrich stages: (1) sect222 third-Arrow
erase-1 + sect291 erase-all-remaining coded in enrich_p4 (271 RNT
result sects own-text spends missed by P4 RESULT classification --
175/203 erase-free held); (2) sect260 Arrows take records Quiver
if not held (enrich_p2 _arrows_take, B18 form) -- closes P4 LOUD
no-quiver edge, wizard warnings now accurate; (3) label residuals
x2 via enrich_p5 R6_RENAMES (total renames 134): sect243 complement
names Demoness Shamath, sect77 place-to-hide purpose. Numeric /
death-fallthrough / clone / reset / determinism categories clean
(0 live defects; dated stage paras above held as history). NO QA
data change (no gated choice added -- census134/directed/MC held;
p6 checks 828 -> 832, loud Took10/9 Fired6/5).
-- see decisions.log r6-*.
"""

QA = {
    "book": "20",  # P0
    "full_json": "book20_full.json",
    "orphan_allow": [],  # P1: puzzle diverts coded (239->10, 297->57, 338->57); allow removed
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P1: generic 7-arg combat_capped form
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b20_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [15, 83],  # P6: loud pick-loss pre-choice sects (pick 0=10 is the END-loss amount, then 3 secret-name guess legs; NOT RNT bands -- 3-way parse-FAIL shape in both harnesses, mix-skip-first enrollment per B19 P6 sect120 precedent; shapes asserted fragment-exact + loss bands manually enumerated in enrich_p6. Supersedes P1 rnt_bespoke_skip [15,83] (bespoke handling is book03-only in qa_fuzz, so bespoke enrollment never passed fuzz)
    "rnt_bespoke_skip": [],  # P6: emptied (sects15/83 moved to rnt_mix_skip above; qa_fuzz bespoke branch is book03-only)
    "readability_allow": [],
    "readability_fail": True,  # gate-on cloned; focus [] at P0 (splits land at P2)
    "readability_split_marker": "// P2: split long",
    "readability_focus": [160, 90, 23, 84, 33, 13, 232, 89, 180, 53, 290],  # P2: locked when splits coded (enrich_p2 split_pass, // P2: split long)
    "mech_untodoed_allow": [],  # P2: emptied (sects138/167 -4 END losses coded by enrich_p2)
    "mech_nodigit_allow": [],
    "danger_choices": {5: [171, 56], 15: [96, 289], 28: 128, 39: [96, 289], 44: [96, 289], 70: 209, 71: [171, 56], 77: 209, 83: [96, 289], 105: [13, 126], 153: [96, 289], 249: 128, 276: 325, 319: [96, 289], 328: [96, 289]},  # P4: 25 legs/15 knots ungated choice -> death terminal (secret-name x9 knots + ring-trap x2 + nest x2 + sect105 [13,126] + sect276; sect13 paged-death terminal)
    "notice_texts": {239: "without the Kunae Ring"},  # P4: sole coded notice (B14 sect239 pattern; Answer10 sibling gated on single Kunae Ring, incorrect leg ungated ->172 unmarked)
    "expected_combat_knots": 26,  # P1 locked: combat26 census
    "expected_combat_blocks": 26,  # P1 locked 26 (P5 mix: 13 plain + 11 combat_temp + 2 combat_threshold)
    "expected_rnt_knots": 44,  # P1 locked: RNT44 census (42 coded + sects129/151 draft rolls counted)
    "expected_combat_list": [24, 30, 32, 46, 64, 69, 74, 92, 93, 94, 121, 147, 185, 193, 197, 211, 212, 226, 234, 254, 282, 299, 304, 310, 318, 345],  # P1 locked
    "expected_rnt_list": [6, 9, 15, 17, 37, 42, 43, 48, 51, 57, 62, 66, 83, 129, 130, 133, 144, 149, 151, 161, 162, 166, 173, 178, 181, 184, 205, 208, 229, 240, 247, 250, 264, 271, 273, 281, 300, 303, 306, 308, 317, 324, 333, 335],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [48, 229, 281, 303],  # P6: loud pick-loss pre-choice sects (48/281/303 Platinum-restore pickx2 capped; 229 odd/even loss; RNT is the loss amount, branches are player choices after the loss -- B19 P6 sects17/284 loop-skip precedent, B14/B15/B16 line; shapes asserted fragment-exact in enrich_p6)
    "rnt_unit_283_detail": False,
    "directed_test": "b20_gm",  # QA-GATE: directed_b20 in qa_fuzz (static conditional reachability, tiers Guardian..SunPrince derived from preset size; New4 + Vet11 presets; census134 at R4)
    # --- qa_montecarlo (inert placeholders at P0; locked at MC-enable phase) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19 policy, B20 evidence). NOTE: combat_threshold 9-arg form needed additive parser h9 extension in tools/qa/qa_montecarlo.py (B6 threshold precedent; regressions B17/B18/B19 PASS, see decisions.log qa-mc-parser)
    "mc_expect": {"blocks": 26, "knots": 26, "evAllow": 1, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 1, "javek": 0, "ally": 0, "carry": 0, "temp": 11, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 2},  # QA-GATE observed-good PARSE N2000 (26/26 incl threshold sects64/185 thresh2; evAllow1 sect64 evade-after-3; temp11 = combat_temp sects; double1 sect121 undead cond)
    "mc_allow_midlow": [24, 30, 32, 46, 64, 69, 74, 92, 93, 94, 121, 147, 185, 193, 197, 211, 212, 226, 234, 254, 282, 299, 304, 310, 318, 345],  # QA-GATE observed-good ALLOW26 = FAILMID26 at N2000 (ALL parsed sects mid<=5: max sect92 mid0.7, sect121 mid0.6-uncond/0.0-cond; harness mid CS15/END25 far below B20 creation ranges New CS25-34/END30-39 + bonuses, Vet CS32-41/END44-53 + Somm+12/Skarn+5)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: flip probe PASS tot_t=0 at N2000 (all cells resolve win/dead/evaded <=50 rounds; B17/B19-QA-GATE precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip FAILS (evDead=[64] 48.0% at N2000, evAllow1 sect64 evade-after-3; faithful evade-death rate)
    "mc_check_sword": True,  # QA-GATE FLIP True (B17 R2 pattern): sect121 cond-double probe mid no=0.0 yes=0.6 delta+0.6 at N2000, 0 negative lines, swordMean PASS
    "mc_dbl_rules_cond": True,  # QA-GATE FLIP True with sword: rules-side gate double_eloss==1 and has_sommerswerd()==1 present x3 clones; sect121 knot text lacks has_sommerswerd() so knot-only detection misclassifies uncond (B13 opt-in)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (rules occ0; kit 4-of-10 has no Shield) and flip mean flat 0.1->0.1 shieldMean FAIL at N2000
    "mc_check_helm": False,  # QA-GATE KEPT False: SilverHelm Vet grant1 (rules vet carry step x1) BUT flip (True,cs2) mean flat 0.1->0.1 helmMean FAIL at N2000 (B19-identical col0 artifact)
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip cs2 probed, mean flat)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/sections occ0); flip mean 0.1->0.1 rounded (raw rise mean-only, no obtainable item -> no flip per B18/B19 standard)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
