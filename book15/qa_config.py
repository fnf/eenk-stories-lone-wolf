"""Book 15 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (Dec 09): scaffold from book14 structure (b14_->b15_ prefix in mech_code_re).
P1 (Dec 09): expects locked 34/34/35 + lists (34 combat knots/blocks, 35 RNT
knots: 34 branching picks + loud pick==END-loss sect147; sect323 non-pick
item mention excluded), rnt_mix_skip [105] (parity branch; static sim has no
parity op, manually verified), rnt_unit_loop_skip [147] (RNT is the loss
amount, branch is a player choice), orphan_allow [5,40,72,194] retained
(entry mechanisms censused for P2, diverts not yet coded), readability_focus
[] (P2 splits sects25/140), mech allows empty (mech_untodoed [145,173,188,238]
/mech_nodigit [173,188] remain P2+ debt), danger_choices/notice_texts empty,
directed_test "none" (qa_fuzz DIRECTED_SKIPPED), montecarlo_enabled False (MC
keys inert placeholders, locked at MC-enable phase).
P2 (Dec 09): TODO 0, numbered diverts coded (89->40, 221->5) so orphan_allow
reduced to [72,194] (footnote-declared unreachable, see decisions.log),
readability_focus [25,140] (P2 splits), expects held 34/34/35, mech allows
emptied (145/173/188/238 mechanics coded at P2). MC still OFF.
P3 (Dec 09): meal-variant upgrades (GH hunt-first loud prints x10; plain/
GHGN variants 0 source sects, not cloned) + retained Curing ticks 316 +
Laumspur post-combat offers 34 + Alether pre-combat offers 34 (+2 CS/local
pending) + restore actual-delta upgrades sects33/173/188/236; expects/
danger/notice/mech allows/healing_overlap_skip unchanged (heal0 316/heal1
34 disjoint, no skip needed), MC still OFF.
WIZ (Dec 10): New/Veteran wizards coded in rules.ink (entry tunnels) +
enrich_p1 sects59/289 Sun-Knight guard refinement + sects121/297 Strength
election; expects/orphan_allow/mech allows/MC data unchanged,
directed_test still "none" (fuzz presets bypass creation wizards).
P5 (Dec 10): danger 2 legs/2 knots (ungated -> pure death sects209/181+
291/334; gated-coded death legs 0, forced RNT 5 skipped) + notice 0 coded
(candidates 209 ungated sibling / 291 two-condition discipline sibling /
forced 63/66/115/193/224 choice-free; B13 precedent, none invented);
MC enable (expect/allow observed-good, see decisions.log; timeouts
checked zero, evdead unchecked vacuous with 0 evade sects, sword/dbl/
shield/helm/waist checks held False QA-GATE-owned).
P6 (Dec 10): illustrations/small media only (20 ill verified 1:1 +
24 small/14 unique inserted at figure position, 0 sect-png specials);
no qa_config data change, expects/danger/notice/MC held.
P9 (Dec 10): bow strict/label/loud audit via enrich_p9 (BOW1 fire
gates x12 + BOW3 x1 at sect180->111, entry arrow erases x9, sect270
GWM-Bow +5 inside its RNT branch with thresholds/targets unchanged);
doc-note only, NO data change (expects 34/34/35, danger {209:181,
291:334}, notice {}, MC locks, orphan_allow [72,194] all held;
RNT_UNIT sect270/289 partition shapes survive unchanged).
P10 (Dec 10): formal discipline/possession/Sommerswerd gate audit +
consumes audit + silver-retention ruling via enrich_p10 (GM legs 26
formalized visibility-only with open fallbacks, retained 0,
rank/Somm/SilverRod/END-safe legs x1ea; danger legs 209/291 kept
ungated-coded, sect180 hub untouched); doc-note only, NO data change
(expects 34/34/35, danger {209:181,291:334}, notice {}, MC locks,
orphan_allow [72,194] all held -- locks must not move at P10).
P11 (Dec 10): audit-only invariants via enrich_p11 (PATCHES empty,
writes nothing, fail-loud generic=327; structure/combat/RNT/danger/bow/
gates/meals/loud/WIZ/media classes locked exact on generated graph;
P10 judgment calls (a)-(e) verdict-proven verified-as-coded, no gate fix,
so no lock substring/map changes); doc-note only, NO data change
(expects 34/34/35, danger {209:181,291:334}, notice {}, MC locks,
directed_test "none", MC check flags held, orphan_allow [72,194] all held).
QA-GATE (Dec 10): directed_test=b15_gm static conditional-reachability in qa_fuzz (12 optimal New + 5 Vet tier + null + possession + bow + Somm-Vet + dualOR/sect158/END + all-onx2/ceiling; Guardian derived len>=5, SunKnight derived len>=6, sect158 mid complement New-only); MC helm flipped True mc_helm_cs2/mc_helm_end0 (Vet SilverHelm +2 CS faithful, mean 0.2->0.8), sword/dbl/shield/waist/evdead held False (vacuous/blocker + census proof decisions.log); legal-CS sanity log-only flagged 2/34 tasked Vet-headline (3/34 coded kai_bonus sect121); expects/danger/notice/ALLOW34 held.
R1 review (Dec 10): doc-note only, NO data change (expects 34/34/35, danger {209:181,291:334}, notice {}, MC locks incl helmTrue, directed_test b15_gm, orphan_allow [72,194] all held - locks must not move at R1); directed bow discrimination moved to inbound BOW3 legs 47/343->180 + aim-leg BOW1-at-arrows1 (qa_fuzz b15 block; supersedes P11 generic=327 paragraph above: enrich_p11 generic now 371 with R1 exact locks).
R2 review (Dec 10): doc-note only, NO data change (expects/danger/notice/MC/orphan_allow all held; enrich_p11 generic count rises with R2 locks - see decisions.log r2-baseline); fixes: sect292 Oede/Sabito gate + sect212 consume (Vet carry-over dose, new VAR b15_has_oede_sabito + wizard step), sect81/86/345 Jadin missile bonus wired, sect59 Guardian+1 latent branch, sect156 guarded wipe prints, wizard display counts, gates66->67 (possession7), directed possession preset +oede_sabito (qa_fuzz b15 block).
R3 review (Dec 10): doc-note only, NO data change (expects/danger/notice/MC/orphan_allow/directed/gates67 all held; enrich_p11 generic count rises with R3 locks - see decisions.log r3-baseline); fixes: Jadin missile bonus wired sects93/115 (supersedes R2 sect93 exclusion; 81/86/345 held), honest negation labels (10 rank-only truncated labels expanded to full named disjunctions incl sect291 danger label, sect22 Mastership word restored, 7 bare [Do not.] legs named); open-fallback negation complements kept open per series policy (decisions.log r3-kept).
Pipeline complete (P0-P11+WIZ+QA-GATE+R1+R2+R3 review); any future phase must update: readability_focus/allow, danger_choices, notice_texts,
montecarlo_enabled + mc_expect + mc_allow_midlow.
Regexes/params cloned from book14; b15_ prefix for per-book code.
No ALLOW-list growth without a decisions.log entry.
directed_test "none" disables the directed test safely (qa_fuzz falls through to DIRECTED_SKIPPED).
"""

QA = {
    "book": "15",
    "full_json": "book15_full.json",
    "orphan_allow": [72, 194],  # P2: 5/40 now reachable via coded diverts 221->5/89->40; 72/194 footnote-declared unreachable/superfluous (fn8/fn11), stay by design
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b15_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [105],  # P1: parity branch (even/odd, sim has no parity op); P1-coded + manually verified
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,  # cloned from B14 (P0 draft FAILs expected, B14/B13 P0 precedent; splits at P2)
    "readability_split_marker": "// P2: split long",
    "readability_focus": [25, 140],  # P2: split long (2 cuts each)
    "mech_untodoed_allow": [],  # P2: emptied; 145/173/188/238 mechanics coded at P2 (see decisions.log p2-mech)
    "mech_nodigit_allow": [],  # P2: emptied; [173,188] +3 restores coded at P2
    "danger_choices": {209: 181, 291: 334},  # P5 observed-good (2 legs/2 knots, ungated -> pure death)
    "notice_texts": {},  # P5: 0 coded (no candidate passes single-item test, B13 precedent)
    "expected_combat_knots": 34,  # P1 observed-good (27 plain + 5 temp [6/244/249/305/335] + 2 win_branch [44/254]; see decisions.log p1-combat; 0 threshold/capped/surprise/rnt_trap)
    "expected_combat_blocks": 34,  # P1 observed-good (1 block per knot)
    "expected_rnt_knots": 35,  # P1 observed-good (10 draft silent-auto verified/modded + 24 hand-silent coded + 1 loud pick-loss sect147; sect323 non-pick excluded)
    "expected_combat_list": [6, 7, 32, 44, 54, 57, 75, 111, 113, 116, 121, 122, 154, 179, 198, 206, 218, 228, 232, 244, 248, 249, 250, 254, 268, 272, 281, 283, 285, 297, 305, 318, 326, 335],  # P1 observed-good
    "expected_rnt_list": [31, 35, 50, 56, 59, 63, 66, 70, 71, 76, 81, 84, 86, 93, 102, 105, 115, 131, 142, 147, 160, 163, 178, 188, 193, 207, 208, 224, 238, 253, 270, 289, 317, 336, 345],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [147],  # P1: RNT is END-loss amount (0=10), branch is player bow choice (P9 gate); roll outcome not branching
    "rnt_unit_283_detail": False,
    "directed_test": "b15_gm",  # QA-GATE: directed_b15 in qa_fuzz (static conditional reachability, Guardian/SunKnight derived from preset size)
    # --- qa_montecarlo (disabled at P0; enable with combat/danger tuning) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 34, "knots": 34, "evAllow": 0, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 5, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 2, "thresh": 0},  # P5 observed-good PARSE (34/34/0ev/5temp/2winbranch; double0=harness sees no double_eloss=1 knots, B15 psychic doubles are b15_ VARs invisible to harness)
    "mc_allow_midlow": [6, 7, 32, 44, 54, 57, 75, 111, 113, 116, 121, 122, 154, 179, 198, 206, 218, 228, 232, 244, 248, 249, 250, 254, 268, 272, 281, 283, 285, 297, 305, 318, 326, 335],  # P5 observed-good ALLOW34 harness-mid<=5 (all combat sects; per-sid stats in decisions.log)
    "mc_check_timeouts_zero": True,  # P5 observed-good: probe total timeouts 0 across all sim cells (verified at lock run, no timeouts fail)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: vacuous (evAllow0, evDead dict empty; harness populates only allow>0 sects) (decisions.log qa-gate-sword)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip experiment PARSE double=0, SWORD sects=0 vacuous PASS, no per-sect delta (proof decisions.log qa-gate-sword)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in string present x3 but inert (0 double_eloss knots; b15 psychic_double sects32/250 + guardian_double VAR setters0, invisible to harness)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield grants=0 (rules 0 occ, 0 sect adds); temp-flip mean 0.2->0.8 hypothetical only (decisions.log qa-gate-armour)
    "mc_check_helm": True,  # QA-GATE FLIPPED True: Vet SilverHelm grants=1 (+2 CS label/toolkit bonus_silverhelm); temp-flip mean 0.2->0.8 PASS, PARSE/ALLOW34 unchanged (decisions.log qa-gate-armour)
    "mc_helm_cs": 2,  # QA-GATE faithful +2 CS (SilverHelm label); mc_helm_end 0 held
    "mc_helm_end": 0,
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules 0 occ, 0 sect adds); temp-flip mean 0.2->0.3 hypothetical only (decisions.log qa-gate-armour)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
