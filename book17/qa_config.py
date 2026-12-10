"""Book 17 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (Dec 10): scaffold from book16 structure (b16_->b17_ prefix in mech_code_re).
P1 (Dec 10): census locked 52 combat knots/52 blocks + 32 RNT knots + lists
(maintext p.combat/RNT-link censuses, source-verified); orphan_allow [239]
(sect239 fn15 no-path declaration; riddle diverts 69->10/213->20/322->100
rescue the 20/100 clusters); rnt_mix_skip [56,206] (<=9 band via mods only);
mech allows [16]/[16] P2 debt (sect16 restore prose); readability_focus []
(sect1 split deferred P2, gate FAIL expected at P1 like B16);
danger_choices/notice_texts empty, directed_test "none" (qa_fuzz
DIRECTED_SKIPPED), montecarlo_enabled False (MC keys inert placeholders,
locked at MC-enable phase), readability_fail True cloned.
P2 (Dec 10): TODO 143->0 (gates/takes/meals/gold/nav/evade coded or
FP/kept-loss ruled per decisions.log p2-*); readability_focus [1]
(1-cut P2 split of sect1); mech allows emptied (sect16 restore coded);
orphan_allow [239] held (fn15 no-path); expects held 52/52/32.
P3 (Dec 10): wizards + meal-heal upgrades coded (enrich_p3 sects
16/155/270/298/314; rules.ink New/Vet wizards); expects 52/52/32,
orphan_allow [239], danger {}, notice {}, mech allows [], MC OFF,
directed "none" all held (DATA unchanged, doc-note only — B16 P3/WIZ
precedent: no wizard expects/locks set at P3, directed presets are
QA-GATE scope).
P4 (Dec 10): danger/notice + media + bow-strict coded (enrich_p4:
danger 2 legs sects64->238/90->215 ungated-coded, notice 0; media
44 placements/33 distinct verified section-side, packaging via shared
package_media not pipeline; bow census 24, BOW1 x9 + entry erases x3);
expects 52/52/32, orphan_allow [239], notice {}, mech allows [],
MC OFF, directed "none" all held (DATA change ONLY danger_choices
{64:238, 90:215} locked observed-good; no media/bow numeric locks --
B16 P5/P6/P9 precedent, counts enforced fail-loud in enrich_p4).
P5 (Dec 10): formal discipline-gate audit coded (enrich_p5: 47 new
visibility gates; gated census 81 = disc54/somm9/item9/bow9, history5 +
mind5 + danger-Somm1 ruled open; danger {64:238, 90:215} held
ungated-coded); expects 52/52/32, orphan_allow [239], notice {},
mech allows [], MC OFF, directed "none" all held (DATA unchanged,
doc-note only -- B16 P10 precedent: no gate-count QA lock, census
enforced fail-loud in enrich_p5).
[P5-era note superseded at P6/R1: the update-checklist and
directed_test "none" lines above describe the pre-P6 state only;
shipped data below is directed_test=b17_gm + MC enabled.]
P6 (Dec 10): whole-book final audit via enrich_p6 (B16-P11 pattern,
B17-adapted: audit-only PATCHES empty, writes nothing, fail-loud;
structure 350/537diverts/537distinct, terminals17, orphans raw
[1,239] with orphan_allow [239] held, riddle-extra 69->10/213->20/
322->100, combat52 partition, RNT32, END-loss/gold/meals censuses,
danger {64:238,90:215} with sect64 judgment-(a) verdict KEEP
(superseded at R1: danger {90:215}, gates82),
bow24, loud/WIZ/media44 locks, VAR census 63;
numeric source sweep 0 discrepancies, see decisions.log p6-*);
expects 52/52/32, danger/notice/rnt skips held.
QA-GATE (Dec 10, same P6): directed_test=b17_gm static conditional
reachability in qa_fuzz (census82 bow9/somm10/tier21/plain33/item9 at R1,
END0/or1 sect180; 12 optimal New4 + 6 optimal Vet8 tier presets +
null/possession/bow/somm-vet/victory350/danger90(64-gated)/rank136/all-on
ceiling; Guardian>=5/SunKnight>=6/SunLord>=7/SunThane>=8 DERIVED
from preset size); MC enabled mirroring B16 final (expect51/allow50
observed-good, timeouts True, evdead/sword/dbl/shield/helm/waist
held False with census/flip proofs in decisions.log p6-mc-* (sword/dbl
flipped True at R2); helm
cs/end held 0/0 B16-standard, flipped True/cs2 at R1); legal-CS sanity log-only flagged
15/52 Vet-headline (23/52 New). Pipeline complete through P6
(= B16 P11 + QA-GATE); no later phase scoped.
R1 review: sect96 kai-cost deduction fix, sect75 weapon-loss tunnel +
pick-print order, sect77 Power-Spike-as-Dagger + Dessi foe flag, sect58
optional Onyx Key take, two-handed bonus fix (sects67/137), Somm-bar
WM/GWM leak fix, Curing tick wired (298 healing(0) knots), Dessi
unarmed guard (sects243/336), sect64 Somm gate (danger {90:215},
gates82, supersedes P6 judgment-(a) KEEP), label honesty sweep (73
renames in enrich_p5), Restored-0 guards sects16/155, Laumspur tunnel
at threshold break-off, helm MC flip True cs2 (B17 flip passed mean,
cf B15 precedent / B16 flip failed), VAR63 = 61 b17_ + gm + retained.
See decisions.log r1-*.
R2 review: sects110/167 Somm-vs-undead double (double_eloss setters;
mc_expect double 0->2, sword/dbl_rules_cond flip True on N2000+N10000
probe, B13 precedent), Dessi melee-held gate x4 clones, sect123 raw-pick
print, sect171 quiver in sp171 + prints, immune_mb parity sects35/281,
decliner-clause label sweep x17 + sect330/254 rank naming, ALLOW51->50
relabel (50 entries), stale P6/QA-GATE header markers. See decisions.log r2-*.
R3 review: Dessi no-stack guard vs Somm double x4 clones (sects110/167;
completes P2 single-double ruling), sect77 spike-fight Somm suppression
(p1 conditional setter; SOMM_BARRED census 5->6 conditional), survivor
Lost prints x35 fixed draft losses (p2; LOUD Lost-any 45), label sweep
x11 legs (sect136 elective Slow Fall disjunct superseding R2 kept rank
leg, sects24/283 Neither-bow complements, sects254/180/117 forms,
sects85/234 anaphora, Psi-surge mind legs x5), latent parity (has_1h/
gwm_has_1h barred+spike terms, win_branch Evade max_rounds gate, GWM
undo trailing clears), doc hygiene; public sync at R3. See decisions.log r3-*.
"""

QA = {
    "book": "17",
    "full_json": "book17_full.json",
    "orphan_allow": [239],  # P1: sect239 footnote-declared no-path (fn15); clusters rescued by riddle diverts 69->10/213->20/322->100 (see decisions.log p1-orphans)
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+\)",
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b17_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [56, 206],  # P1: <=9 upper band reachable only via +2/+4 mods (raw 0-9 sim misses 104)
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,  # gate on; passes at final via readability_focus [1] sect1 split (R1 comment fix)
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1],  # P2: 1-cut split (sect105 B16 precedent)
    "mech_untodoed_allow": [],  # P2: emptied (sect16 restore coded)
    "mech_nodigit_allow": [],  # P2: emptied (sect16 restore coded)
    "danger_choices": {90: 215},  # R1: sole ungated-coded danger leg (sect64->238 gated on Sommerswerd at P5; was {64,90} P4-P6)
    "notice_texts": {},  # P4: 0 coded (no candidate passes single-item test, B13/B15/B16 precedent)
    "expected_combat_knots": 52,  # P1: maintext p.combat census 52 (50 draft calls + evade-form sects35/281)
    "expected_combat_blocks": 52,  # P1: 52 knots x1 block each (0 dual-block elections in B17)
    "expected_rnt_knots": 32,  # P1: maintext RNT-link census 32
    "expected_combat_list": [21, 23, 27, 31, 35, 38, 42, 43, 45, 50, 53, 67, 74, 77, 81, 89, 96, 110, 111, 121, 125, 130, 132, 137, 142, 145, 154, 167, 210, 214, 216, 230, 237, 239, 242, 243, 260, 264, 275, 277, 278, 279, 281, 285, 287, 288, 308, 310, 336, 337, 341, 347],  # P1
    "expected_rnt_list": [3, 18, 19, 36, 51, 56, 60, 62, 75, 86, 113, 123, 124, 131, 148, 175, 176, 182, 185, 188, 189, 197, 201, 206, 218, 246, 268, 274, 296, 301, 323, 344],  # P1
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # locked [] at P6 (RNT_UNIT 32/32 deterministic cover)
    "rnt_unit_283_detail": False,
    "directed_test": "b17_gm",  # QA-GATE (P6): directed_b17 in qa_fuzz (static conditional reachability, Guardian/SunKnight/SunLord/SunThane derived from preset size)
    # --- qa_montecarlo (enabled at QA-GATE P6) ---
    "montecarlo_enabled": True,
    "mc_expect": {"blocks": 51, "knots": 51, "evAllow": 11, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 2, "javek": 0, "ally": 0, "carry": 0, "temp": 6, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 2, "thresh": 2},  # P6 observed-good PARSE (51 blocks/51 knots parsed; sect45 eend-margin expression invisible to harness call_re, thresh2 of 3 parsed; evAllow11 = evade sects 21/35/89/110/130/145/264/275/278/281/310)
    "mc_allow_midlow": [21, 23, 27, 31, 35, 38, 42, 43, 50, 53, 67, 74, 77, 81, 89, 96, 110, 111, 121, 125, 130, 132, 137, 142, 145, 154, 167, 210, 214, 216, 230, 237, 239, 242, 243, 260, 264, 275, 277, 278, 281, 285, 287, 288, 308, 310, 336, 337, 341, 347],  # P6 observed-good ALLOW50 (50 of 51 parsed sects harness-mid<=5; sect45 unparsed + sect279 ECS20 not mid-low excluded; harness mid CS15/END25 far below B17 creation ranges; R1 note: harness-invisible mechanics (psi-immune30, kai-cost sect96, ignore-first sects110/167, twohand67/137, unarmed243/336, somm-bar5, doubles, sect45 margin) absorbed by ALLOW50)
    "mc_check_timeouts_zero": True,  # QA-GATE True: tot_t=0 all cells at N=2000
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip FAILS by design (evAllow11, evDead nonzero on the 11 evade sects; faithful evade-death rates nonzero, decisions.log p6-mc-sword)
    "mc_check_sword": True,  # R2 FLIP (was vacuous False at dbl0): cond-double sects110/167 (Somm-vs-undead reminder coded R2); probe mid win no/yes 0.0->0.3 (110) + 0.0->1.4 (167) at N2000, 0.0->0.5/+1.2 at N10000, 0 negative lines (B13 sect131 precedent; decisions.log r2-mc-sword)
    "mc_dbl_rules_cond": True,  # R2 FLIP with sword: rules-side gate double_eloss==1 and has_sommerswerd()==1 present x4 clones; sects31/279 b17_psychic_double setters remain b17_-prefixed/harness-invisible (separate mechanic)
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield grants=0 (rules/sections occ0); flip mean-pass hypothetical-only (decisions.log p6-mc-armour)
    "mc_check_helm": True,  # R1 FLIP: SilverHelm Vet grant1 (+2 CS via toolkit); B17 all-flips probe mean 1.6->2.0 PASS with 0 per-sect negative lines (DIFFERS from B16 whose flip FAILED mean; B15 flip precedent; decisions.log r1-helm)
    "mc_helm_cs": 2,  # R1: faithful SilverHelm +2 CS (active with mc_check_helm True)
    "mc_helm_end": 0,  # faithful SilverHelm END+0 (held with mc_helm_cs=2)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/sections occ0); flip mean-pass hypothetical-only (decisions.log p6-mc-armour)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
