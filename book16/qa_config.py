"""Book 16 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (Dec 10): scaffold from book15 structure (b15_->b16_ prefix in mech_code_re);
expects None (TODO lock at P1 numeric triage, not signals), orphan_allow
[6,10,110,246,313,350] raw unreachable set from P0 ingest triage (entry
mechanisms censused at P1/P2, riddle-divert hypothesis not coded at P0),
readability_focus [] (splits triaged at P1/P2), mech allows empty,
danger_choices/notice_texts empty, directed_test "none" (qa_fuzz
DIRECTED_SKIPPED), montecarlo_enabled False (MC keys inert placeholders,
locked at MC-enable phase), readability_fail True cloned (P0 draft FAIL
expected; cleared by later splits).
Pipeline complete through P0 only; any future phase must update: readability_focus/allow, danger_choices, notice_texts,
montecarlo_enabled + mc_expect + mc_allow_midlow.
Regexes/params cloned from book15; b16_ prefix for per-book code.
No ALLOW-list growth without a decisions.log entry.
directed_test "none" disables the directed test safely (qa_fuzz falls through to DIRECTED_SKIPPED).
P1 (Dec 10): expects locked 36/37/37 + lists (36 combat knots/37 blocks:
sect345 Deathstaff election carries 2 blocks; sect14 evade-form coded as
win_branch+evade reconciles draft-observed 35 to census 36; 37 RNT knots:
10 draft silent-auto + 6 draft loud + 19 hand-coded silent + parity sect285
+ loud arrow-loss sect330), rnt_mix_skip [2, 74, 285] (sect285 parity, sim has no parity op; sects2/74
<=9 branches reachable only via +3 discipline mods, sim ignores mods;
manually verified), rnt_unit_loop_skip [121, 330] (RNT is the
loss amount; branch is on post-loss END/arrow state, not on the roll),
orphan_allow [6,10,110,246,313,350] retained (entry mechanisms censused for
P2, diverts not coded), readability_focus [] (P2 splits sect105), mech
allows set to remaining P2 debt (see decisions.log p1-baseline),
danger_choices/notice_texts empty, directed_test "none" (qa_fuzz
DIRECTED_SKIPPED), montecarlo_enabled False (MC keys inert placeholders,
locked at MC-enable phase).
P2 (Dec 10): TODO 0, numbered riddle diverts coded (164->6, 189->10,
235->110) so orphan_allow emptied [] (all 6 raw unreachable sects reachable
via diverts + 6->246/110->246 + 246->313/350; sect1 title-fallback
unchanged), readability_focus [105] (1-cut P2 split), expects held
36/37/37, mech allows emptied (sect117 coded + RunicDisc/Somm/rank RNT
mods sects143/150 + Kai-screen mod sect316 coded at P2). MC still OFF.
P3 (Dec 10): meal-variant upgrades (GH hunt-first loud prints x8 sects
91/112/159/207/222/248/297/347 incl sect112 double-call; plain/GHGN
variants 0 source sects, not cloned) + retained Curing ticks 314
(healing(0) 314 / healing(1) 35 disjoint) + restore actual-delta
upgrades sects46/58/89/117/155/207/293/335 (fixed + full); Laumspur
0 sects / Alether 0 hits / Wine 0 effect tokens (no offer machinery
cloned, see decisions.log p3-*); expects 36/37/37, orphan [],
danger {}, notice {}, mech allows [], healing_overlap_skip [] all
held, MC still OFF, directed none.
WIZ (Dec 10): New/Veteran wizards coded in rules.ink (entry tunnels) +
Laumspur drink/offer (+4 post-combat via combat-clone win exits, no
sect-knot sweep); expects 36/37/37, orphan_allow [], danger {}, notice {},
mech allows [], MC OFF, directed "none" all held (DATA unchanged,
doc-note only, B15 WIZ precedent).
P5 (Dec 10): danger 1 leg/1 knot (ungated -> pure death sect235/141;
gated-coded death legs 0, forced RNT 10 skipped) + notice 0 coded
(candidate 235 ungated sibling / forced 37/74/86/143/150/177/186/237/
246/331 choice-free; B13/B15 precedent, none invented);
MC enable (expect/allow observed-good, see decisions.log; timeouts
checked zero, evdead unchecked (evAllow9, evDead nonzero on allow
sects), sword/dbl/shield/helm/waist checks held False QA-GATE-owned,
helm cs/end P5 placeholders 0/0 per B15 P5-held evidence).
P6 (Dec 10): illustrations/small media only (20 ill verified 1:1 +
24 small/14 unique inserted at figure position, 0 sect-png specials);
no qa_config data change, expects 36/37/37 + danger {235:141} +
notice {} + MC/directed held.
P9 (Dec 10): bow strict/label/loud audit via enrich_p9 (census43,
BOW1 fire gates x14, entry arrow erases x8, sects120/198/301 GWM-Bow
+5 fired-gated with thresholds/targets unchanged, sect330 pick-spend
held); no qa_config data change, expects 36/37/37 + danger {235:141}
+ notice {} + MC locks (incl ALLOW35) + orphan [] + directed none held.
P10 (Dec 10): formal gate audit + sect329 take-list gap fix via
enrich_p10 (56 new visibility-only gates: plain GM 33, Guardian 7,
SunKnight 5, Somm 3, item possession 7, wielding proxy 1; sect329
list takes coded incl Sack pack toggle in rules.ink; sects236/93/
345/60/Sun-Lord-election/silver rulings logged in decisions.log);
no qa_config data change, expects 36/37/37 + danger {235:141} +
notice {} + MC locks (incl ALLOW35) + orphan [] + directed none held,
rnt skips held.
P11 (Dec 10): audit-only invariants via enrich_p11 (PATCHES empty,
writes nothing, fail-loud; generic=357): structure/combat36-37/
RNT37/danger{235:141}/bow43/gates85/meals24/loud/WIZ/media44
locked exact on generated graph + rules.ink; P10 judgment
verdicts (a)-(n) in decisions.log (no gate fix at P11; gates85
vs P10-claimed 86 incl sect21->294 open -- finding locked);
no qa_config data change, expects 36/37/37 + danger {235:141}
+ notice {} + MC locks (incl ALLOW35) + orphan [] + directed
none + rnt skips held.
P10-fix/P11-fix (Dec 10): sect21 gate coded + locks 85->86, data held
(KaiAlchemy plain visibility gate on sect21->294 in enrich_p10, label
kept verbatim, siblings ->169/->108 open; enrich_p11 locks gates86/
GM-plain35 incl KaiAlchemy15, generic p11 357 unchanged / p10
363->367; NO data change, expects 36/37/37 + danger {235:141} +
notice {} + MC locks (incl ALLOW35) + orphan [] + directed none +
rnt skips held; QA dict identical apart from this docstring).
QA-GATE (Dec 10): directed_test=b16_gm static conditional-reachability
in qa_fuzz (census86 bow14/wield1/Somm7/tier20/plain35/item9, END0/or0;
12 optimal New + 7 optimal Vet7 tier + null/possession/bow/Somm-Vet/
wield236/danger235/all-on ceiling; Guardian>=5/SunKnight>=6/SunLord>=7
DERIVED from preset size); MC checks ALL held False except timeouts
True (helm temp-flip True/cs2 mean 0.6->0.6 FAIL helmMean at N2000 and
N10000, held 0/0 despite Vet SilverHelm grant1; sword/dbl/shield/waist/
evdead held False with census/blocker proofs, decisions.log qa-gate-*);
legal-CS sanity log-only flagged 3/35 Vet-headline ecs>=cap (8/35 New);
expects/danger/notice/ALLOW35/mc_expect/orphan/rnt skips held.
R1 (Dec 10): review round enrich/rules only (RNT mods sects7/74/162/171/
263/331, sect21 fee, sect226 furs, sect345 fn17, survivor prints, labels);
no qa_config data change, expects/danger/notice/ALLOW35/mc_expect/orphan/
rnt skips/directed census86 held; current generic locks p11 363 / p10 367
(superseding the 357 figures in the P11/P10-fix paragraphs above).
R2 (Dec 10): review round enrich/rules only (sect345 possession-gated
delta345 + Sommerswerd suppression, Paid/Lost/Took-0 print guards,
honest/named labels, amount-named take labels, special-count fix);
no qa_config data change, all locks above held.
R3 (Dec 10): review round enrich/rules only (sect82/vet-pouch 0-print
guards, Silver-Bow offer early-exit, named Leave companions x28/25,
rank-gate complements closed x16 + sects29/252/65 labels, latent/doc
hygiene); no qa_config data change, all locks above held.
"""

QA = {
    "book": "16",
    "full_json": "book16_full.json",
    "orphan_allow": [],  # P2: emptied (riddle diverts 164->6/189->10/235->110 coded; 246/313/350 reachable via 6/110->246; see decisions.log p2-diverts)
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b16_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [2, 74, 285],  # P1: sect285 parity (sim has no parity op) + sects2/74 <=9 branches reachable only via +3 mods (sim ignores mods); manually verified
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,  # cloned from B15 (readability gate on; sect105 split at P2 keeps it green)
    "readability_split_marker": "// P2: split long",
    "readability_focus": [105],  # P2: 1-cut split (48.9 wrapped -> 2 pages; see decisions.log p2-enrich)
    "mech_untodoed_allow": [],  # P2: emptied (sect117 mechanics coded at P2)
    "mech_nodigit_allow": [],  # P2: emptied (sect117 mechanics coded at P2)
    "danger_choices": {235: 141},  # P5 observed-good (1 leg/1 knot, ungated -> pure death)
    "notice_texts": {},  # P5: 0 coded (no candidate passes single-item test, B13/B15 precedent)
    "expected_combat_knots": 36,  # P1 observed-good (17 temp + 1 win_branch sect14 + 18 plain incl flag sects; sect345 inside plain, 2 blocks)
    "expected_combat_blocks": 37,  # P1 observed-good (36 knots; sect345 Deathstaff election = 2 blocks)
    "expected_rnt_knots": 37,  # P1 observed-good (10 draft silent-auto + 6 draft loud + 19 hand silent + parity285 + arrow-loss330)
    "expected_combat_list": [11, 14, 36, 39, 48, 52, 54, 97, 99, 103, 118, 123, 130, 132, 135, 140, 142, 152, 158, 180, 206, 208, 216, 229, 232, 254, 257, 267, 268, 284, 304, 305, 306, 334, 336, 345],  # P1 observed-good
    "expected_rnt_list": [2, 7, 15, 23, 37, 38, 42, 64, 69, 74, 86, 120, 121, 131, 143, 150, 162, 171, 177, 186, 196, 198, 237, 246, 263, 269, 282, 285, 290, 296, 301, 316, 321, 330, 331, 337, 341],  # P1 observed-good
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [121, 330],  # P1: RNT is loss amount (END sect121 / arrows sect330); branch on post-loss END/arrow state
    "rnt_unit_283_detail": False,
    "directed_test": "b16_gm",  # QA-GATE: directed_b16 in qa_fuzz (static conditional reachability, Guardian/SunKnight/SunLord derived from preset size)
    # --- qa_montecarlo (enabled at P5; MC checks held False at QA-GATE, see below) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 37, "knots": 36, "evAllow": 9, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 18, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 1, "thresh": 0},  # P5 observed-good PARSE (37 blocks/36 knots; temp18 = 17 temp knots + sect345 temp block; evAllow9 excludes sect14 winbranch)
    "mc_allow_midlow": [11, 14, 36, 39, 48, 52, 54, 97, 99, 103, 118, 123, 130, 132, 135, 140, 142, 152, 158, 206, 208, 216, 229, 232, 254, 257, 267, 268, 284, 304, 305, 306, 334, 336, 345],  # P5 observed-good ALLOW35 harness-mid<=5 (sect180 mid7.8 excluded; per-sid stats in decisions.log)
    "mc_check_timeouts_zero": True,  # P5 observed-good: probe total timeouts 0 across all sim cells (ASSERT failed only midLow)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip FAILS by design (evAllow9, evDead 66.6-96.8 on sects11/39/52/99/158/208/268/304/334; faithful evade-death rates nonzero, non-vacuous proof decisions.log qa-gate-sword)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip experiment PARSE double0/r1=0 unchanged, SWORD sects0 vacuous PASS, no per-sect delta (Sommerswerd Vet grant1 censused; proof decisions.log qa-gate-sword)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: rules opt-in string present x3 but inert (0 double_eloss=1 knots; b16_psychic_double/b16_guardian_double setters0 sects, invisible to harness)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield grants=0 (rules/sections word occ0); temp-flip mean 0.6->0.6 FAIL shieldMean + hypothetical-only (decisions.log qa-gate-armour)
    "mc_check_helm": False,  # QA-GATE KEPT False: SilverHelm Vet grant1 (+2 CS label/toolkit bonus_silverhelm) BUT temp-flip (True,cs2/end0) mean 0.6->0.6 ASSERT FAIL helmMean at N2000 and N10000 (PARSE/ALLOW35 unchanged) -- no B15-pattern delta proof, held (decisions.log qa-gate-armour)
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (flip to faithful 2 rejected on experiment evidence above; inert while check False)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/sections word occ0); temp-flip PASS mean 0.6->0.6 printed (unrounded sum>) hypothetical only (decisions.log qa-gate-armour)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
