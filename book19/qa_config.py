"""Book 19 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (Dec 10): scaffold cloned from book18 structure (b18_->b19_ prefix in
mech_code_re) with pattern renames only; B18-final data values NOT carried
over. Reset to P0 state per B18 P0 precedent (book18/qa_config.py header
history + book18/decisions.log scaffold entries): directed_test "none"
(qa_fuzz DIRECTED_SKIPPED; directed_b19 deferred to QA-GATE),
montecarlo_enabled False (MC keys inert placeholders, locked at MC-enable
phase), readability_focus [] (readability splits deferred to the P2 phase,
gate FAIL expected until then), expects None TODO (locked at P1 numeric
triage -- pre-scaffold investigation maintext census combat32/RNT45 noted,
NOT locked blindly at P0), orphan_allow per P0 ingest output (see QA dict
comment), danger_choices/notice_texts {}, mech allows + rnt skips [],
readability_fail True cloned. P1-P6 phases update this header
phase-by-phase (B18 pattern).

P6 (Dec 10): final audit locks via enrich_p6 (see decisions.log p6-*):
evade primary-15 audit + sect311 evade-rounds coded (TODO 1->0);
sect72 loud pick-as-loss stanza locked fragment-exact in enrich_p6
(membership in expected_rnt_list held; B18 sect72-analog pattern, no
new key); sect120 4-way RNT coverage enrolled via rnt_mix_skip
[87,120,122] (else band >9 is mods-only-positive GH+2/rank; falls
through qa_full partition by shape -- enrich_p6 enumerates with
mods) + pre-choice loud sects17/284 enrolled in rnt_unit_loop_skip
[17,284] (RNT is the loss amount, branches are player choices;
B14/B15/B16 loop-skip precedent); veteran/Somm final audit asserted
in enrich_p6 (no data change); curing tick stays dormant per
B18-initial-P6 disposition (p6-curing-deferred-R; healing 318/32) (superseded at R1: tick wired x317 excl. duel304).
DATA changes at P6: ONLY rnt_mix_skip + rnt_unit_loop_skip above.
directed_test "none" + montecarlo_enabled False placeholders HELD (superseded at QA-GATE+R1):
B18 initial P6 enabled directed/MC only inside its combined
QA-GATE step (bea29f4 incl. shared qa_fuzz directed_b18); B19
splits QA-GATE after P6 (shared directed_b19 implementation is
outside book19/-only P6 scope) -- QA phase owns directed presets
both wizard paths + MC enable probes/locks. All other data held:
expects 32/32/46 + lists, orphan [], danger {18:242,75:221,177:269,
252:303,340:221}, notice {}, mech allows [], readability focus
[80,112,238,251,300,323].

QA-GATE (Dec 10, after P6): directed_test=b19_gm static conditional
reachability in qa_fuzz (census94 plain29/tierpos33/tiercomp6/combo6/
bow8/somm5/weapon3/item4; 12 optimal New4 + 10 optimal Vet10
Grand-Crown-derived tier presets + rank discrimination sizes 5-10 +
tiercomp-in-New + null/possession/weapon/bow/combo/somm-vet/victory
presets + puzzle/danger/history open legs + sect72/duel/psychic/meal
textual locks + all-on/legal-union -- see decisions.log qa-directed);
MC ENABLED with real N2000 probes (montecarlo_enabled True,
mc_expect/mc_allow31 observed-good, mc_check_timeouts_zero True on
tot_t=0 probe (superseded at R1: False, capped timeouts), ALL other check flags held False incl helm 0/0 -- see
decisions.log qa-mc-*; DATA changes at QA-GATE are ONLY directed_test
+ MC keys). enrich_p6 audit assert updated to these enabled locks
(qa-p6lock-fix). Curing tick stays dormant (R-candidate).

R1 (Dec 10): review round (see decisions.log r1-*): capped3 +
winbranch2 coded at P1 (mc_expect capped/winbranch, danger_choices
drops sects75/340 forced branches), Curing tick wired x317 excl.
sect304 (no qa data change; healing overlap gate only), label
sweep ~64 renames (no data change), mc timeouts flipped False
(capped faithful timeouts tot_t=14397 N2000, B18 precedent).
P6 asserts updated (plain22/capped3/winbranch2, tunnels x9,
loud Lost 67/58, tick317).

R2 (Dec 10): review round (see decisions.log r2-*): sect154
wielded-proxy pool +Silver Bow/BoneSword (enrich_p2/p4/p6 locks),
sect304 wb_end clamp at 0 (enrich_p5/p6 lock), label corrections
x4 rename-on-rename (sects37 p2/153/179/258 p5), stale inline
comments fixed (capped_re/notice); P3-P6 phase paras above are
stage history -- their dormant/danger5 mentions are superseded
by the QA-GATE/R1/R2 paras. No qa data change (danger3,
mc_expect capped3/winbranch2 held from R1).

P5 (Dec 10): formal discipline-gate audit + deferred combat mechanics
coded (see decisions.log p5-*): gated choice legs 94 (plain29/tier33+
below-comp6/combo-bow6/Somm5/item4/weapon3/pure-bow8); psychic
immunity 2 families distinct (psi_immune x10 except-Kai-surge/Kai-blast,
kai_immune x6 all-psychic); temps sects237/276; Somm +4 sects3/162/201;
duel sect304 coded bespoke via combat_duel (outside combat_call_re --
sect304 has no p.combat block, expects 32/32 census held); sect193
cannot-evade confirmed. mech_untodoed_allow [] (duel coded, allow[304]
removed); all other data held: expects 32/32/46 + lists, orphan_allow [],
readability_focus [80,112,238,251,300,323], danger_choices
{18:242,75:221,177:269,252:303,340:221} held (P4 locks unmoved),
notice {}, mech_nodigit [], rnt_mix_skip [87,122], MC OFF, directed
none; todo FAIL (evade-rounds1 only, sect311) expected until P6.

P4 (Dec 10): danger/notice + media + bow-strict coded (see decisions.log
p4-*); danger_choices {18:242, 75:221, 177:269, 252:303, 340:221} locked
(puzzle-incorrect x3 + post-combat loss-report x2, all ungated-coded;
forced RNT-to-death x5 + combat-win-to-victory x5 skipped), notice_texts
{} held (0 candidates pass single-item test). Media 41 placements/34
distinct + bow census57 enforced fail-loud in enrich_p4 (no qa_config
media/bow numeric locks, B17/B18 P4 precedent). All other data held:
expects 32/32/46 + lists, orphan_allow [], readability_focus
[80,112,238,251,300,323], mech allows [304]/[], rnt_mix_skip [87,122],
MC OFF, directed none; todo FAIL (immunity16/temp2/evade1) expected
until P5. Curing tick stays dormant (p3-curing; healing 318/32 held).

P3 (Dec 10): wizard re-derived (Veteran fixed-n=6 Grand Crown any-10/GWM8
CS31-40/END42-51, New kit Broadsword-in; see decisions.log p3-*/wiz-*);
meal/restore print upgrades coded (sects12/21/30/104/216/239/268/339/341).
NO data change at P3 (B18 P3 precedent): expects 32/32/46 + lists,
orphan_allow [], readability_focus [80,112,238,251,300,323],
danger/notice {}, mech allows [304]/[], rnt_mix_skip [87,122], MC OFF,
directed none all held; todo FAIL (immunity16/temp2/evade1) expected
until P5. Curing tick dormant at P3 (decisions.log p3-curing; healing
census 318/32 enforced in enrich_p3, no qa_config lock).

P2 (Dec 10): gates/takes/meals/losses/splits coded (see decisions.log
p2-*; TODO 124->19, only immunity16/temp-mods2/evade-rounds1 deferred
to P5/P4 remain, todo GATE FAIL expected at P2); readability splits
sects80/112/238/251/300/323 coded // P2: split long (gate ok, focus
locked to the six split sects); mech allows emptied of the P1 restores
(sects30/104/216 coded) -- mech_untodoed_allow [304] only (duel
mechanics deferred P5), mech_nodigit_allow [] (all restores coded).

P1 (Dec 10): census locked 32 combat knots/32 blocks + 46 RNT knots
(maintext p.combat32/RNT-text46 censuses, source-verified -- combat
CS/END 32/32 match incl. count-prefixed sects111/162/193/213; RNT46 =
RNT-link45 + sect72 text-only pick); numbered puzzle diverts coded
(18/320->23, 177->130, 210->10, 251->64, 252->60), orphan_allow []
(raw orphans [1] start only post-P1); rnt_mix_skip [87,122] derived
by raw 0-9 sim (second thresholds 9 -> top bands mods-only, B18 R1
sect297 precedent); mech allows untodoed [104,216,233] / nodigit
[30,104,216] P2 debt (uncoded restore prose sects30/104/216 +
sect233 adjudication, B18 P1 precedent); readability_focus []
(splits deferred P2, gate FAIL expected at P1); danger_choices/
notice_texts {}, directed_test "none", montecarlo_enabled False held.
"""
QA = {
    "book": "19",  # P0
    "full_json": "book19_full.json",
    "orphan_allow": [],  # P1: puzzle-answer sects 10/23/60/64/130 gained numbered-divert inbounds (generated 18/320->23, 177->130, 210->10, 251->64, 252->60); qa_full raw orphans [1] only
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P1: generic 7-arg combat_capped form; R1: capped3 sects75/116/340 live
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b19_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [87, 120, 122],  # P1 [87,122] + P6 +120: 3-way second thresholds 9 -> top bands (sect87 >=10, sect122 >=10) reachable only via mods (GWM-Bow+5 / rank+1-per-level), B18 R1 sect297 precedent; sect120 4-way third threshold 9 -> else band (>9) mods-only-positive (GH+2 / rank-above-SunKnight), falls through qa_full partition by shape, enumerated with mods in enrich_p6
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,  # P2: gate-on, passes on split pages (focus [80,112,238,251,300,323])
    "readability_split_marker": "// P2: split long",
    "readability_focus": [80, 112, 238, 251, 300, 323],  # P2: split sects coded // P2: split long (gate ok max39.7)
    "mech_untodoed_allow": [],  # P5: duel sect304 coded bespoke (combat_duel, dynamic END/Bronze Disc -4/threshold-10); P2 allow[304] removed; P1 debt sects104/216/233 coded at P2
    "mech_nodigit_allow": [],  # P2: restores sects30/104/216 coded, allow emptied (P1 debt cleared)
    "danger_choices": {18: 242, 177: 269, 252: 303},  # P4: ungated choice -> pure death (puzzle-incorrect x3); R1: sects75/340 became combat_capped forced branches (skipped like forced RNT-to-death x5)
    "notice_texts": {},  # P4: 0 coded (no candidate passes single-item test, B13/B15/B16/B17/B18 precedent; all 3 danger knots (R1: sects75/340 capped) have ungated live siblings)
    "expected_combat_knots": 32,  # P1: maintext p.combat census 32 == draft combat calls 32 (CS/END 32/32, count-prefix sects111/162/193/213 incl.)
    "expected_combat_blocks": 32,  # P1: one combat block per combat knot
    "expected_rnt_knots": 46,  # P1: RNT text-set 46 (link45 + sect72 text-only) == roll_rnt knots 46 (39 silent-band + 5 loud single-divert + 2 loud pre-choice)
    "expected_combat_list": [2, 3, 14, 27, 44, 75, 111, 116, 123, 127, 141, 147, 162, 168, 169, 181, 188, 193, 194, 201, 213, 217, 237, 241, 265, 276, 283, 299, 306, 311, 322, 340],  # P1: p.combat sects
    "expected_rnt_list": [17, 25, 26, 28, 41, 43, 45, 48, 50, 65, 69, 71, 72, 79, 83, 87, 94, 98, 105, 114, 119, 120, 122, 139, 146, 156, 173, 176, 184, 190, 208, 212, 214, 226, 228, 231, 232, 256, 280, 284, 286, 294, 313, 314, 324, 329],  # P1: RNT text-set sects (silent39 + loud7)
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [17, 284],  # P6: loud pre-choice RNT-as-loss sects (pick is END-loss amount, branches are player choices after the loss; RNT outcome not branching) -- B14 sect284 / B15 sect147 / B16 sects121+330 loop-skip precedent; shapes asserted fragment-exact in enrich_p6 (qa_fuzz RNT_UNIT by-design skip counts them OK)
    "rnt_unit_283_detail": False,
    "directed_test": "b19_gm",  # QA-GATE: directed_b19 in qa_fuzz (static conditional reachability, Guardian..GrandCrown derived from preset size; New4 + Vet10 presets)
    # --- qa_montecarlo (enabled at QA-GATE P6) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real probes (below; B18-initial policy, B19 evidence)
    "mc_expect": {"blocks": 32, "knots": 32, "evAllow": 1, "drain": 0, "surprise": 0, "capped": 3, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 5, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 2, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (32/32; evAllow1 sect311; temp5 sects3/162/201+237/276; duel304 outside call_re) + R1 capped3 sects75/116/340 + winbranch2 sects217/241
    "mc_allow_midlow": [2, 3, 14, 27, 44, 75, 111, 116, 123, 127, 147, 162, 168, 169, 181, 188, 193, 194, 201, 213, 217, 237, 241, 265, 276, 283, 299, 306, 311, 322, 340],  # QA-GATE observed-good ALLOW31 (all parsed sects mid<=5 at N2000 except sect141 mid5.1; harness mid CS15/END25 far below B19 creation ranges New25-34/Vet31-40)
    "mc_check_timeouts_zero": False,  # R1 FLIPPED False: capped3 sims return faithful 1-round "timeout" exits (tot_t=14397 at N2000, B18 capped precedent tot_t=4725); QA-GATE True held only while B19 had 0 capped sects
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip FAILS (evDead=[311] at 69.7%, evAllow1 sect311; faithful evade-death rate, decisions.log qa-mc)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0; rules opt-in inert at 0 double knots, decisions.log qa-mc)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in present (double_eloss x14 rules occ) but inert, flip PARSE unchanged double0 (0 double knots in B19 chunks)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield grants=0 (rules occ0) and flip mean flat 0.4->0.4 shieldMean FAIL (decisions.log qa-mc)
    "mc_check_helm": False,  # QA-GATE KEPT False: SilverHelm Vet grant1 (rules vet leg) BUT flip (True,cs2) mean flat 0.4->0.4 helmMean FAIL at N2000 (decisions.log qa-mc)
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip cs2 probed, mean flat)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/sections occ0); flip mean 0.4->0.5 rises mean-only (B18-initial standard: no flip without held item/per-sect proof)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
