"""Book 18 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (Dec 10): scaffold cloned from book17 structure (b17_->b18_ prefix in mech_code_re) with pattern renames only; B17-final data values NOT carried over. Reset to P0 state per B17 P0 precedent (book17/qa_config.py header history + book17/decisions.log scaffold entry at HEAD): directed_test "none" (qa_fuzz DIRECTED_SKIPPED), montecarlo_enabled False (MC keys inert placeholders, locked at MC-enable phase), readability_focus [] (readability splits deferred to the P2 phase, gate FAIL expected until then), expects None TODO (locked at P1 numeric triage -- investigation maintext census combat34/RNT33 noted, NOT locked blindly at P0), orphan_allow [] (P0 ingest Dec 10: 350 sects/497 edges/0 unresolved, orphans_raw [1] start only / filtered 0 -- zero unreachable, zero indegree-0 excl. start), danger_choices/notice_texts {}, mech allows + rnt skips [], MC expect/allow empty placeholders. P1-P6 phases update this header phase-by-phase (B17 pattern).

P1 (Dec 10): census locked 34 combat knots/34 blocks + 33 RNT knots + lists
(maintext p.combat/RNT-link censuses, source-verified; draft calls 34/34,
no evade-form additions); orphan_allow [] held (zero unreachable/indegree-0
excl. start, no riddle diverts -- sect344 footnote ->98 creates no edge,
sect98 already reachable); rnt_mix_skip [] derived by raw 0-9 sim (every
silent band hit raw, no <=9-band-via-mods-only sect unlike B17 [56,206]);
mech allows untodoed [13,19,59,225] / nodigit [19,51,59,210,346] P2 debt
(untodoed restore/END-cost prose sects13/19/59/225 + restor/no-digit prose
sects51/210/346, B17 sect16 precedent); capped_re set to the 7-arg
combat_capped form (sect303 capped-1, evade_max gate live); readability_
focus [] (splits deferred P2, gate FAIL expected at P1 like B17);
danger_choices/notice_texts {}, directed_test "none" (qa_fuzz
DIRECTED_SKIPPED), montecarlo_enabled False (MC keys inert placeholders,
locked at MC-enable phase), readability_fail True cloned.

P2 (Dec 10): TODO 129->0 via enrich_p2 (takes/gates/meals/gold/Lune/nav/
evade + debt sects coded or FP-ruled per sect, see decisions.log p2-*);
mech_untodoed_allow + mech_nodigit_allow EMPTIED (debt sects
13/19/51/59/210/225/346 + discovered 95/103/164/254 now coded);
readability_focus [121,238,270,271] (splits in enrich_p2: 1 cut each,
sect270 2 cuts for P2 take prints on its last page;
gate passes on split pages); expects 34/34/33 + lists + orphan_allow []
HELD; danger_choices/notice_texts {} held, directed_test "none",
montecarlo_enabled False held (locked at QA-GATE phase).

P3 (Dec 10): wizards re-verified + meal/restore print upgrades coded
(enrich_p3: 13 forced-meal hunted prints loud, actual-delta restores
sects19/59/103/51/210/346/98; rules.ink Grand Thane Veteran any-9/GWM7,
undo slots 9/7, kit Quarterstaff-in whole-chain, GT helper live);
expects 34/34/33 + lists, orphan_allow [], readability_focus
[121,238,270,271], danger_choices/notice_texts {}, mech allows [],
rnt skips [] all HELD (DATA unchanged, doc-note only -- B17 P3
precedent: no wizard expects/locks set at P3, directed presets are
QA-GATE scope); directed_test "none", montecarlo_enabled False held.
P4 (Dec 10): danger/notice + media + bow-strict coded (enrich_p4:
danger 1 leg sect232->251 ungated-coded, notice 0; media 34
placements/31 distinct verified section-side, packaging via shared
package_media --check not pipeline; bow census 47, BOW1 x6 + entry
erases x7); expects 34/34/33 + lists, orphan_allow [],
readability_focus [121,238,270,271], notice {}, mech allows [],
MC OFF, directed "none" all held (DATA change ONLY danger_choices
{232:251} locked observed-good; no media/bow numeric locks -- B17
P4 precedent, counts enforced fail-loud in enrich_p4).
P5 (Dec 10): formal discipline-gate audit coded (enrich_p5: 48 new
visibility gates + heat exemptions x5; gated census 72 =
disc29/tier25/item6/somm3/bow6/price3, history9 + healing1 +
END2 + danger1 ruled open, full 496-leg partition enforced
fail-loud in enrich_p5); expects 34/34/33 + lists,
orphan_allow [], readability_focus [121,238,270,271],
danger_choices {232:251} held ungated-coded, notice {}, mech
allows [], MC OFF, directed "none" all held (DATA unchanged,
doc-note only -- B17 P5 precedent: no gate-count QA lock).
P6 (Dec 10): whole-book final audit via enrich_p6 (audit-only
PATCHES empty, writes nothing, fail-loud; structure 350/496diverts/
496distinct, terminals10, orphans raw [1], ingest497 + footnote
344->98 reverse only, combat34 (plain28/temp5/capped1 sect303),
RNT33, END-loss dict incl. sect345 conditional 6/10 (P6 sweep fix
in enrich_p2), gates72 exact, bow47, loud/WIZ/media34 locks, VAR
census 84/82/39; numeric source sweep 1 discrepancy found+fixed
(sect345), see decisions.log p6-*); expects 34/34/33,
danger/notice/rnt skips held.
QA-GATE (Dec 10, same P6): directed_test=b18_gm static conditional
reachability in qa_fuzz (census72 plain29/tier25/bow6/somm3/item6/
price3, END0/or1 sect23; 12 optimal New4 + 9 optimal Vet9 tier
presets + size5-8 rank discrimination + null/possession/price/bow/
somm-vet/victory350/danger232/all-on -- see decisions.log
p6-directed); MC ENABLED mirroring B17-initial policy
(montecarlo_enabled True, mc_expect/mc_allow observed-good from the
P6 N2000 probe, ALL check flags held False incl timeouts (baseline
tot_t=4725 nonzero) and helm cs/end 0/0 (helm flipped True cs2 at R1, below) -- see decisions.log
p6-mc-*; DATA changes at P6 are ONLY directed_test + MC keys).
R1 (Dec 10): sect297 RNT band corrected <=8-><=9 (source 8-9), so the
>=10 band is mods-only-positive and rnt_mix_skip becomes [297] (B17
[56,206] precedent; P1 raw-sim derivation superseded). Curing tick
wired x316 (enrich_p3 generic pass; MC/directed data re-probed at R1
verification -- see decisions.log r1-*). DATA change at R1: ONLY
rnt_mix_skip (plus MC keys if the helm probe flips, logged there).
R2 (Dec 10): snapshot-before-mutation fixes (sect113 both-held consume,
sect317 short317 gate), confiscation per-category prints, shop339 Buy
Bow bow_held gate, offer_weapon Bow/Silver swap legs, gold-take and
sect234 print partitions, label renames x17 in enrich_p2 R2_RENAMES
-- see decisions.log r2-*. DATA unchanged at R2 (directed/MC/
rnt_mix_skip [297] all held; the rnt_unit_loop_skip comment 32/33 fix
above is comment-only).
"""
QA = {
    "book": "18",  # P0
    "full_json": "book18_full.json",
    "orphan_allow": [],  # P1 held: zero orphans (ingest filtered 0; raw [1] start only; no riddle diverts)
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P1: 7-arg form, sect303 capped1 (allow/ev/max groups for evade_max)
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b18_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [297],  # R1: sect297 >=10 band mods-only-positive after <=9 fix (P1 [] derivation superseded, B17 [56,206] precedent)
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,  # P2: gate-on, passes on split pages (focus [121,238,270,271])
    "readability_split_marker": "// P2: split long",
    "readability_focus": [121, 238, 270, 271],  # P2: split sects in enrich_p2 (270: 2 cuts; gate passes on split pages)
    "mech_untodoed_allow": [],  # P2: emptied (debt sects13/19/59/225 coded in enrich_p2)
    "mech_nodigit_allow": [],  # P2: emptied (sects19/51/59/210/346 coded in enrich_p2)
    "danger_choices": {232: 251},  # P4: sole ungated-coded danger leg (stage-local census; live siblings 5/227/264 are P5-owned discipline legs)
    "notice_texts": {},  # P4: 0 coded (no candidate passes single-item test, B13/B15/B16 precedent)
    "expected_combat_knots": 34,  # P1: maintext p.combat census 34 == draft combat calls 34
    "expected_combat_blocks": 34,  # P1: one combat block per combat knot
    "expected_rnt_knots": 33,  # P1: maintext RNT-link census 33 (30 silent + 3 loud)
    "expected_combat_list": [9, 26, 33, 39, 50, 52, 57, 58, 63, 73, 98, 107, 137, 144, 155, 165, 167, 172, 178, 183, 192, 216, 239, 253, 269, 273, 278, 303, 304, 306, 311, 314, 336, 344],  # P1: p.combat sects
    "expected_rnt_list": [10, 16, 19, 22, 41, 65, 70, 72, 93, 101, 127, 128, 141, 143, 153, 159, 160, 162, 163, 195, 207, 248, 252, 281, 291, 296, 297, 322, 325, 328, 334, 341, 343],  # P1: RNT-link sects
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # locked [] at P6 (RNT_UNIT 33/33 deterministic cover)
    "rnt_unit_283_detail": False,
    "directed_test": "b18_gm",  # QA-GATE (P6): directed_b18 in qa_fuzz (static conditional reachability, Guardian/SunKnight/SunLord/SunThane/GrandThane derived from preset size)
    # --- qa_montecarlo (enabled at QA-GATE P6) ---
    "montecarlo_enabled": True,  # QA-GATE (P6): enabled mirroring B17-initial policy
    "mc_expect": {"blocks": 34, "knots": 34, "evAllow": 3, "drain": 0, "surprise": 0, "capped": 1, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 5, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # P6 observed-good PARSE (34 blocks/34 knots; evAllow3 = evade sects50/63/336; capped1 = sect303; temp5)
    "mc_allow_midlow": [9, 26, 33, 39, 50, 52, 57, 58, 63, 73, 98, 107, 137, 144, 155, 165, 167, 172, 178, 183, 192, 216, 239, 253, 269, 273, 278, 303, 304, 306, 311, 314, 336, 344],  # P6 observed-good ALLOW34 (all 34 parsed sects harness-mid<=5 at N2000; harness mid CS15/END25 far below B18 creation ranges)
    "mc_check_timeouts_zero": False,  # QA-GATE KEPT False: baseline probe tot_t=4725 nonzero at N2000 (50-round unresolved fights at extreme ratios; deterministic per-sect seeds), so a True check cannot pass (decisions.log p6-mc-sword)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip FAILS by design (evAllow3, evDead ~69% on sects50/63/336; faithful evade-death rates nonzero, decisions.log p6-mc-sword)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0; rules opt-in inert at 0 double knots, decisions.log p6-mc-sword)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in present but inert (0 double_eloss=1 knots in B18 chunks)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield grants=0 (rules occ0; section Shield words are prose); flip mean-pass hypothetical-only (decisions.log p6-mc-armour)
    "mc_check_helm": True,  # R1 FLIPPED True cs2: probe PASS N2000+N10000 (mean 0.1->0.2, no per-sect drop >0.1; B17 r1 precedent, decisions.log r1-mc-helm)
    "mc_helm_cs": 2,  # R1: SilverHelm +2 CS (toolkit reader)
    "mc_helm_end": 0,  # R1 held 0 with mc_helm_cs=2
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/sections occ0) and flip mean does not rise (0.1->0.1, decisions.log p6-mc-armour)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
