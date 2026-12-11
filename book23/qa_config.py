"""Book 23 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from book22 qa_config STRUCTURE with B23 identity
(book "23", book23_full.json, b23_ prefix in mech_code_re) and reset to
P0 state. B22-final data values NOT carried over — the B22-final clone
trap: B22 final has directed_test "directed_b22" + Monte Carlo enabled
with locked expects/lists + danger_choices/readability_focus locked;
B23 must not inherit any of those. P0 state here: directed_test "none"
(directed_b23 deferred to QA-GATE phase), montecarlo_enabled False (MC
keys inert empty placeholders: mc_expect {}, mc_allow_midlow [], all
mc checks False, helm cs/end 0; locked at MC-enable phase),
readability_focus [] (readability splits deferred to P2, gate FAIL
expected until then), expected combat/rnt knots/blocks/lists None TODO
(locked at P1 numeric triage, NOT locked blindly at P0), danger_choices
{}, notice_texts {}, mech allows + rnt skips [], readability_fail True
cloned, orphan_allow [75, 211, 240] at P0 only (per P0 ingest output:
orphans_raw [1, 75, 211, 240] / filtered [75, 211, 240]; puzzle legs
113->240, 178->75, 306->211 are P1-owned and in-degree-0 sect1 is the
start; re-derive at P1 and remove/adjust then). Rulings A-D are recorded
in decisions.log p0-rulings and NOT coded at P0. P1-P6+QA-GATE phases
update this header phase-by-phase (B22 pattern).

P1 (Dec 11): numeric triage locked -- expected_combat_knots/blocks
17/17 (p.combat17 census, CS24-54/END20-50, draft combat() calls
17/17 identical stats) and expected_rnt_knots 40 (RNT40 census:
17 draft roll_rnt knots union 28 hand-rnt TODO knots, overlap x5
sects117/122/239/314/330; band/mod coding deferred P2 per parent
P1 scope -- rules.ink still B22-clone placeholder, Lune-pouch
economy not coded against clone) both lists; orphan_allow []
(puzzle diverts 113->240, 178->75, 306->211 coded; post-P1 graph
524 diverts/0 unreachable-from-1, indegree-0 [1]; footnote scan:
no sect251-style missing link in B23, sects240/75/211 footnote
backlinks are confirmations not coded, sects320/323 footnote
hrefs are narrative cross-references not legs);
mech_untodoed_allow [9,57,124,223] P2-debt (deterministic mech
prose without draft TODO, each verified at P1: sect9 Curing cost
2 END, sect57 healing cost 3 END, sect124 gather-food grant
2 Meals, sect223 Curing cost 2 END; B22 P1 precedent; emptied as
coded at P2; mech_nodigit on sect57 carries no allow per B22 P1
sects15/267 precedent, cleared by P2 coding). rnt_mix_skip /
rnt_bespoke_skip [] held (loud-shape derivation deferred with RNT
coding). All other P0 values held (directed none, MC OFF,
readability focus []/fail True, danger/notice {}, mech_nodigit []).

P2 (Dec 11): Lune-unit economy + gates/takes/confiscation/shops/meals/
RNT/drains coded (decisions.log p2-*). mech_untodoed_allow [] emptied
(P1 debts sects9/57/124/223 coded at P2) and mech_nodigit [] cleared
(sect57 coded); readability_focus locked to the 20 coded split sects
(P1 violators); all P1 locks held (combat17/RNT40 lists, orphan [],
directed "none", MC OFF).

P3 (Dec 11): wizard rewrite (variable veteran + Lune conversion) +
meal loud prints + Curing tick + sect1 Caeno gate (decisions.log
wiz-*/p3-*). ALL VALUES HELD at P3 (B22 P3 precedent): directed
"none", montecarlo_enabled False, readability_focus 20 locked sects,
combat17/RNT40 lists, orphan [], mech allows [] -- header paragraph
only, no value changes.

P4 (Dec 11): bow-strict fire gates/spends + notice + media56 inserts
coded in enrich_p4; danger_choices {} locked empty (census: sole
ungated choice leg into a death terminal is sect118->162, coded as
notice not danger -- sole live sibling ->83 gated by the single
Sadanzo Scroll possession, B20 notice pattern; sect55->36 held
P2-gated Stone Dagger; forced RNT death branches x5 unmarked) +
notice_texts {118: "without the Sadanzo Scroll"} locked (entry
warning print, leg kept ungated/unmarked). No media/bow numeric qa
locks (B22 P4 precedent; counts enforced fail-loud in enrich_p4).
TODO held 19 (immunity7/temp-mods12, all P5-owned -- no bow TODOs
existed at P3, P4 adds none and clears none). All other P3 locks
held (combat17/RNT40 expects+lists, orphan [], readability_focus
20, mech allows [], rnt skips []); directed_test none +
montecarlo_enabled False held until QA-GATE (P6).

P5 (Dec 11): combat specials coded in enrich_p5 (Karvas whole/timed
temps, immunity F1x4+F3x2 + sect81 non-combat shape, cannot-evade
x3, sect60 single-round loss comparison, sect216 unarmed, Bandits
win-rounds gates, Kai Weapon named deltas at equipmnt printed
totals, Alether pre-combat offers x17, non-TODO gate audit +4 legs,
evade audit x2; see decisions.log p5-*). ALL VALUES HELD at P5
(B22 P5 precedent): directed "none", montecarlo_enabled False,
danger_choices {} + notice_texts {118} locked at P4 unmoved,
combat17/RNT40 expects+lists, readability_focus 20, orphan [],
mech allows [], rnt skips [] -- header paragraph only.

P6 (Dec 11): final audit locks via enrich_p6 (AUDIT-ONLY -- source
possess-turn scan found no residual positive gate: all 67 positive
possession legs already gated P2/P4/P5, remaining scan hits are
neither/none/yet-to-attain complements kept open; PATCHES={}):
gated81 cond dict exact (plain37/sentinel7/newdisc5/bow5/gold6/
item12/combat-outcome9), combat17 tuples + P5 setter families
(immune_mb F1x4/F3x2, kai_immune [217,244], Karvas cs_mod=5 x8,
timed sect25/107, survive60 loss legs, force_unarmed216, Bandits
win-rounds, named deltas +1/+2/+3, Alether x17, allow_evade=0
x17), RNT40 bands + roll mods, END losses 43sects/48occ + digit
restores, meals x25, Lune pays occ17/10sects + gains occ10/6sects,
shop166/sell120/loot246 txns, confiscation setters130/247 (+
terminal 36/162) clears39/131/150/211/324, rank VAR setter x1
rules-only, VAR census 196/194/101 (rules ^VAR declarations),
media56 ill20+small36/12 distinct + cover 480x800. Sect266
both-legs-gold-gated stage reading stands (no decline leg in
source). DATA changes at P6 stage: NONE (audit-only; gated
census unmoved at 81).

QA-GATE (Dec 11, same final phase): directed_test=directed_b23
static conditional reachability in qa_fuzz (census81 plain37/
sentinel7/newdisc5/bow5/gold6/item12/outcome9; Senior5 per-GM-disc
optimal presets + Veteran6-Superior presets + Sentinel7 presets
(rank_sentinel modelled; sentinel legs reachable only under
Sentinel presets) + bow/gold/item/outcome routes + survive60/
timed25/unarmed216/Alether/confiscation/Lune textual locks +
all-on ceiling + victory search + legal union -- see
decisions.log qa-directed); MC ENABLED with real N2000 probes
(mc_expect observed-good 17/17/evAllow0/temp0/all-else0,
mc_allow_midlow FAILMID13, timeouts flipped True on probe
evidence (tot_t=0), all other checks held False incl helm 0/0
-- see decisions.log qa-mc-*). DATA changes at QA-GATE:
directed_test + MC keys only. Enrich_p6 asserts the enabled
finals exact.

R1+R2 reviews (Dec 11, post-QA-GATE; DATA below already holds the
R2 finals): Lune pays occ18/10sects + gains occ9/6sects (R2 farm32
pay-all + dead Tinderbox sell leg dropped), VAR census 205/203/101,
p6 1199 checks, directed victory equality 4368/8008/11440. Stage
paragraphs above describe their own phase (P6-stage occ17/VAR196
figures superseded by this postscript; see decisions.log r1-*/r2-*).
"""

QA = {
    "book": "23",  # P0
    "full_json": "book23_full.json",
    "orphan_allow": [],  # P1: puzzle diverts coded (113->240, 178->75, 306->211); allow removed
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P1: generic 7-arg combat_capped form (cloned)
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b23_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],  # P1 held [] (loud-shape derivation deferred with RNT coding)
    "rnt_bespoke_skip": [],  # P1 held [] (loud-shape derivation deferred with RNT coding)
    "readability_allow": [],
    "readability_fail": True,  # gate-on (cloned); focus [] at P0
    "readability_split_marker": "// P2: split long",
    "readability_focus": [70, 170, 55, 187, 280, 132, 162, 331, 12, 174, 226, 124, 220, 35, 340, 323, 283, 48, 90, 325],  # P2 locked: splits coded for the 20 P1 violators (B22 P2 precedent)
    "mech_untodoed_allow": [],  # P2 emptied: P1 debts coded (sect9 Curing -2, sect57 healing -3, sect124 +2 Meals, sect223 Curing -2)
    "mech_nodigit_allow": [],  # P2: sect57 coded, cleared
    "danger_choices": {},  # P4 locked empty (census: 0 danger-coded legs; sect118->162 coded as notice, sect55->36 P2-gated held)
    "notice_texts": {118: "without the Sadanzo Scroll"},  # P4 locked: sect118 entry warning (single Scroll-gated sibling)
    "expected_combat_knots": 17,  # P1 locked: combat17 census
    "expected_combat_blocks": 17,  # P1 locked 17 (draft combat() calls 17/17)
    "expected_rnt_knots": 40,  # P1 locked: RNT40 census (17 draft rolls + 28 hand-rnt, overlap x5; bands coded from P2)
    "expected_combat_list": [10, 25, 34, 60, 83, 103, 107, 128, 159, 203, 216, 217, 244, 254, 275, 284, 301],  # P1 locked
    "expected_rnt_list": [20, 28, 40, 51, 66, 70, 72, 76, 98, 100, 102, 106, 109, 112, 114, 117, 119, 122, 124, 175, 179, 182, 189, 197, 199, 201, 204, 206, 209, 210, 235, 238, 239, 289, 290, 313, 314, 315, 326, 330],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # P0 reset
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b23",  # QA-GATE: directed_b23 in qa_fuzz (static conditional reachability, Senior5 + Veteran6-Superior + Sentinel7 presets; census81)
    # --- qa_montecarlo (OFF at P0; enabled at QA-GATE phase with real probes) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19-B22 policy, B23 evidence)
    "mc_expect": {"blocks": 17, "knots": 17, "evAllow": 0, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (17/17; evAllow0 = allow_evade=0 x17; temp0 = 0 combat_temp callers, conditional setters sect-side)
    "mc_allow_midlow": [10, 25, 34, 60, 83, 103, 128, 159, 203, 254, 275, 284, 301],  # QA-GATE observed FAILMID13 at N2000 (harness mid CS15/END25 vs B23 creation ranges CS25-34/END30-39, vet6 26-35/32-41, Sentinel7 27-36/34-43 + Kai Weapon +5 -- balance note only)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: flip probe PASS tot_t=0 at N2000 (all cells resolve win/dead <=50 rounds; B20/B21/B22 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip vacuous PASS (evAllow0, 0 evade sects, evDead all 0.0 at N2000; no evade-death population -- B19 vacuous precedent)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0, flip PASS PARSE unchanged double0; B19/B21/B22 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in present x3 clones (double_eloss==1 and has_sommerswerd()==1) but inert, flip PARSE unchanged double0 (0 double knots in B23 chunks; B19/B21/B22 precedent)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (no setter in rules/chunks; rules occ is the kai-name Shield suffix, chunk hits are spell/prose only) and flip mean 8.2->10.8 raw-rise, no obtainable item -> no flip per B18-B22 standard
    "mc_check_helm": False,  # QA-GATE KEPT False: census SilverHelm grants=0 (no setter in rules/chunks; no veteran helm grant) and flip (True,cs2) mean 8.2->10.8 raw-rise, no obtainable item -> no flip per B19-B22 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip cs2 probed, mean raw-rise)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/chunks occ0); flip mean 8.2->9.2 raw-rise, no obtainable item -> no flip per B18-B22 standard
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
