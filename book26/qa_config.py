"""Book 26 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from the predecessor (Book 25) qa_config STRUCTURE
with Book 26 identity (book "26", book26_full.json, b26_ prefix in
mech_code_re) and reset to P0 state. Predecessor-final data values NOT
carried over — the clone trap: a predecessor final has a directed test
enabled + Monte Carlo enabled with locked expects/lists +
danger_choices/readability_focus locked; Book 26 must not inherit any
of those. P0 state here: directed_test "none" (no directed test for
this book yet; deferred to QA-GATE phase), montecarlo_enabled False
(MC keys inert empty placeholders: mc_expect {}, mc_allow_midlow [],
all mc checks False, helm cs/end 0; locked at MC-enable phase),
readability_focus [] (readability splits deferred to P2, gate FAIL
expected until then), expected combat/rnt knots/blocks/lists None
TODO (locked at P1 numeric triage, NOT locked blindly at P0),
danger_choices {}, notice_texts {}, mech allows + rnt skips [] +
rnt_unit_loop_skip [], readability_fail True cloned, orphan_allow []
at P0 (investigation: maintext graph indegree-0 is [1] only and
350/350 sections reachable from sect1 on maintext edges alone, 582
edges, terminals 104/149/249/271/329 + finale 350; re-verify at P1
and adjust then if puzzle diverts / ingest method change the graph).
Rulings A-D are recorded in decisions.log p0-rulings and NOT coded
at P0. Later phases update this header phase-by-phase (predecessor
pattern).

P1 (Dec 11): numeric triage locked -- expected_combat_knots/blocks
46/46 (p.combat46 census, CS33-56/END30-70, draft combat() calls
46/46 identical sects/stats) and expected_rnt_knots 68 (RNT68
census: source maintext pick-a-number set == source maintext
random.htm-link set == ingest rnt-signal list == 23 draft roll_rnt
knots union 49 hand-rnt TODO knots, overlap x4 sects44/48/158/262
-- 19 roll-only + 45 hand-only + 4 overlap = 68; band/mod coding
deferred P2 -- rules.ink still P0 stub, qa_full expect FAIL
rnt 23!=68 until P2 codes the bands, B25 P1 pattern) both lists;
orphan_allow [] confirmed (no puzzle diverts in B26: the sole lock
is explicit bronze-portal legs sects270/53/260/21/281/90 already
plain draft choices with no TODO, footnotz 8 entries + per-section
footnotes sects25/318 checked at P1, neither hides a lock divert;
graph 582 maintext edges / BFS 350/350 from sect1 / indegree-0 [1]
only / terminals 104/149/249/271/329 + finale 350 unchanged;
draft chunk sect diverts 582 -- draft.py internal diverts=585
overcounts the last target of 3-way RNT branches sects28/121/322
by one each in emit_rnt_branches, ink emits each once, and the
book_intro/story_so_far/start/new_character flow in the main file
is counted by neither number); mech_untodoed_allow [63, 73]
P2-debt (deterministic mech prose without draft TODO nor
mech-code, each verified in source at P1: sect63 restore 3
ENDURANCE, sect73 gather food for 2 Meals with potion-item restore
prose in the same knot; source-wide lose/restore-ENDURANCE and
Meals-gather scan at P1 found no other untodoed+uncoded sect --
every other hit is TODO-marked or draft-coded combat/RNT; emptied
as coded at P2; mech_nodigit flags the same sects63/73 and carries
NO allow per B24/B25 P1 precedent, its gate FAIL at P1 cleared by
P2 coding). rnt_mix_skip / rnt_bespoke_skip [] held (loud-shape
derivation deferred with RNT coding at P2). All other P0 values
held (directed none, MC OFF, readability focus []/fail True,
danger/notice {}, mech_nodigit []); combat_call_re / capped_re /
mech_code_re verified as the B25-final generic forms with the
b26_ prefix (combat variants incl _win_branch/_rnt_trap/_capped/
_surprise/_temp/_threshold retained for later phases).

P2 (Dec 11): enrich_p2 coded (rank/discipline/item gates, takes/
erases incl. sect330 Bag capacity + worn Vest, forced GH meals
x4, deterministic losses/restores incl. combat-adjacent x13,
RNT bands+mods x68; see decisions.log p2-*). Locks changed:
mech_untodoed_allow [] (sects63/73 coded: sect63 restore +3,
sect73 loot tunnel incl. +2 Meals gain; mech_nodigit cleared by
the same coding, allow [] held); readability_focus [1, 197]
(sole P1 violators split in enrich_p2: sect1 cut after 4th prose
line, sect197 after 6th); rnt_bespoke_skip [166] (sect166 top
band is "10 or higher" -- unreachable on bare rolls 0-9, reached
only via the GH +2 modified total; the partition check requires
every destination reachable on bare rolls, so 166 alone is
bespoke-skipped with this recorded reason); rnt_mix_skip []
verified empty at P2 (the other 67 sects partition bare rolls:
parity sects44/48/158/262 are single-divert knots passing
outright; every 2-/3-way threshold pair is bare-reachable).
ALL OTHER P1 VALUES HELD (combat46/RNT68 + lists, orphan [],
directed none, MC OFF, danger/notice {}); TODO after P2: 28 held
(immunity19 + evade-deferred7 + evade-rounds1 + temp-mods1,
P5 owned).

P3 (Dec 11): enrich_p3 coded (6-path creation wizard in rules.ink:
completions 0-5 -> Senior..Sun Knight rank_level 5-10, disc quota
5+c, GWM quota 1+c, CS RNT+25/+1-per-completion bounds, END
RNT+30/+2-per-completion bounds, pouch RNT+20 cap 50 GC-only,
kit 5-of-10 max-2-Weapons Broadsword-first, Kai Weapon 1-of-10,
imp flags-only x16 incl. new Sun Knight tier; meal hunted prints
loud x4 sects37/290/315/332; generic Curing tick on healing(0)
x304 via retained RetCuring, cap 10/adventure; see
decisions.log p3-*). ALL QA VALUES HELD at P3 (B25 P3 precedent:
no values changed -- combat46/RNT68 + lists, orphan [],
readability_focus [1, 197], directed none, MC OFF, danger/notice
{}, mech/rnt allows [] + rnt_bespoke_skip [166]); TODO after P3:
28 held (immunity19 + evade-deferred7 + evade-rounds1 +
temp-mods1, P5 owned). qa_full at P3: FAIL todo28 only (expected).

P4 (Dec 11): enrich_p4 coded (bow strict gates x6 pure plus BOW2
x1 sect222 plus compound tightening x3 sects32/228/251 plus
spend-1 erases x7 sects19/102/164/211/256/259/304 plus spend-2
sect146, danger census asserted, media38 inserts 18 small/12
distinct plus ill20 verified 1:1, illstrat errata ill19
text333-vs-href328 plus small5 sect131-as-first-rep with actual
first sect35 shared with small8; see decisions.log p4-*).
Locks: danger_choices {} locked empty (census: 0 genuine choice
legs to death terminals [104,149,249,271,329]; forced RNT
entries x4 sects28/36/193/265 plus factual win-rounds leg
sect316->271 held ungated/unmarked P5-owned per B26 factual form
form), notice_texts {} locked empty. ALL OTHER VALUES HELD
(combat46/RNT68 plus lists, orphan [], readability_focus
[1, 197], rnt skips []/[166], directed none, MC OFF). TODO
after P4: 28 held (immunity19, evade-deferred7, evade-rounds1,
temp-mods1, P5 owned). qa_full at P4: FAIL todo28 only.

P5 (Dec 11): enrich_p5 coded (real combat clone in rules.ink +
immunity F1x11/F3x6/FP-54-147, evade census [cannot x5 / anytime
Tomb x2 / after-3 sect136 / deferred-choice x7], win-rounds x13
gated legs incl. sect316->271 recode to forced routing, invuln
first-2 sects146/215, Leomin ally +5 sect109, Tomb no-psychic x2,
Magnara +3 / Raumas +1 / sect299 Magnara ruling / Illuminatus
standing underground +2 (sect318 footnote), alt-weapon max-term
rule, vest reader wired, gate audit sect118 Magnara leg; see
decisions.log p5-*). ALL QA VALUES HELD at P5 (B25 P5 precedent:
header only -- combat46/RNT68 + lists, orphan [], readability_focus
[1, 197], rnt skips []/[166], danger/notice {}, directed none,
MC OFF). TODO after P5: 0. qa_full at P5: PASS all gates (todo PASS;
JSON SKIP -- compile output directed to /tmp per phase pattern).

P6 (Dec 11): enrich_p6 coded AUDIT-ONLY (PATCHES empty, no chunk
or rules mutation; 1418 fail-loud checks re-derived from source
XHTML + post-P5 chunks + rules.ink: structure 582/BFS350, combat46
setter families, RNT68 bands+mods, losses 50 sects/53 occ, gated
sect legs x121 cond dict, bow spends, loud census, VAR 93/91/16 +
reset-union, healing 304/46, media38, labels, pool completeness;
see decisions.log p6-*). ALL QA VALUES HELD at P6 (directed none,
MC OFF inert placeholders, expects 46/46/68 + lists, orphan [],
readability [1, 197], rnt_mix_skip [] / rnt_bespoke_skip [166] /
rnt_unit_loop_skip [], danger/notice {}, mech []/[]). QA-GATE
next phase flips directed_test + Monte Carlo and must update the
enrich_p6 qa_config asserts to the enabled finals in the same
edit (B25 pattern); it also owns the sect166 qa_fuzz RNT_UNIT
bespoke finding from the first full build.py run (see
decisions.log p6-baseline). TODO after P6: 0. qa_full at P6: PASS.

QA-GATE (Dec 11, same final phase): directed_test=directed_b26
in shared tools/qa/qa_fuzz.py (static conditional reachability,
Senior5 + Superior6 + Sentinel7 + Defender8 + Guardian9 +
SunKnight10 presets modelled on the b26_rank_level VAR with
b26_is_sun_knight()==10 exact, census121 leg-identical to
enrich_p6 GATED_COND; see decisions.log qa-directed); MC ENABLED
with real N2000 probes (mc_expect observed-good 46/46/evAllow3/
temp0/all-else0, mc_allow_midlow FAILMID46 = all 46 combat sects
mids 0.0-0.7, timeouts flipped True on probe evidence, all other
check flags held False; see decisions.log qa-mc-enable).
Sect166 ruling (config-only, B24 mix-skip form):
rnt_mix_skip [166] / rnt_bespoke_skip [] -- read-first proof:
qa_full rnt_partition skips bespoke-then-mix (either entry
covers sect166 there), qa_fuzz rnt_unit_test checks mix_skip
FIRST while its bespoke branch is book03-hardcoded (sects
29/146/152/158/272 only) and its loop_skip sits AFTER the 2-/3-way
branches, so the P2 bespoke entry could never reach sect166 in
qa_fuzz (RNT_UNIT 67/68 at first full build); moving sect166 to
mix_skip fixes both tools with NO shared-logic change and no
bespoke entry kept (qa_full needs no bespoke entry for the
partition -- both skips are honoured before the bare-roll check).
NO book chunk/rules change at QA-GATE; enrich_p6 sect166 band
frag-locks stay unmoved (GH+2 mod line + <=6/<=9 bands ->
239/317/291 still asserted in enrich_p6 and in directed_b26
textual locks -- coverage retained there, see decisions.log
qa-sect166). P6-stage data values ALL HELD (combat46/RNT68 +
lists, orphan [], readability_focus [1,197], danger {} + notice
{} P4/P5 locks unmoved, mech allows []/[]) -- only
directed_test + MC keys + rnt skip form changed at QA-GATE.
Enrich_p6 asserts the enabled finals exact so the P6-stage
holds never shipped; p6 checks 1420 (1418+2 split MC asserts).

R1 review (Dec 11): 4 parallel audits parent-verified (numeric
source-first: 1 live defect sect6 GH mod +2->+1; wizard/rules:
Bow lose-pool + Kai special-count + Quiver arrows-clear +
Back fixes; prose/graph/media exact; labels x103 renamed).
ALL QA VALUES HELD at R1 (combat46/RNT68 lists, orphan [],
readability [1,197], danger/notice {}, directed_b26, MC on,
rnt_mix_skip [166]); p6 checks 1420->1438. Finals JSON
810627B cb1a8afc / plain BIN 664816B 71986324 deterministic
x2 + snapshot/plain-restore; B25 regression PASS. See
decisions.log r1-*.

R2 review (Dec 11): 4 parallel audits parent-verified (clone parity exact 0 live; wizard completions-shrink over-quota clear; BoneSword GWM legs; reset/Bag-cap order; Ashexa guard into helper; dead code x4 VAR 93/91->92/90; labels x27; stale predecessor comments repointed; p6 locks). ALL QA VALUES HELD at R2 (combat46/RNT68, orphan [], readability [1,197], danger/notice {}, directed_b26, MC on, rnt_mix_skip [166]); p6 checks 1438->1455. Finals JSON 813587B 1a2b6a0a / plain BIN 666032B e13e5a3e deterministic x2 + snapshot/plain-restore; B25 regression PASS. See decisions.log r2-*.

R3 review (Dec 11): 4 parallel audits parent-verified (state/VAR dynamic; rebuild ownership/idempotency exact; boundary inequalities; residual docs/labels). Fixes: sect74 Curing tick moved after the -2 cost (p3 template; at END 2 the cost now kills before any +1, was tick-then-cost); sect1 Sun-crystal sets only on the record path (p2 _crystal1 crystal_ok guard, latent unreachable); combat-entry KaiSurge reset (p5 template; named-delta deliberately NOT entry-reset -- sect-side setters run before the call); sect109 (39.0 wrapped, sole near-limit knot) split cut3 via split_pass IMAGE-anchor fallback + readability_focus [1,109,197]; Bag-loss over-capacity ruled-kept + documented (cap revert only, gains gated; helper/tunnel comments p6-locked); p2 R2_LABELS downstream-p4 note; digit-label exception annotated (sects90/281 button sequences). ALL QA VALUES HELD except readability_focus +109; p6 checks 1455->1461. Finals JSON 814165B d5d37100 / plain BIN 666448B 144d2f04 deterministic x2 (SDE) + snapshot/plain-restore (snapshot BIN 510eaef0/.media a886adf1 unchanged/.eenk 6945b6b5); B25 regression qa_full+qa_fuzz PASS. See decisions.log r3-*.

"""

QA = {
    "book": "26",  # final identity
    "full_json": "book26_full.json",
    "orphan_allow": [],  # P1 confirmed: indegree-0=[1] only, BFS 350/350 from sect1, 582 edges; no puzzle diverts exist to change the graph
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P0 cloned generic 7-arg combat_capped form
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b26_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [166],  # QA-GATE ruling (B24 mix-skip form): sect166 top band "10 or higher" mod-reachable only (GH+2 total; bare roll <=9 always lands <=9 band) -- qa_full partition skips bespoke-then-mix (either covers), qa_fuzz rnt_unit_test checks mix_skip FIRST (bespoke branch is book03-hardcoded, loop_skip after 3-way) -- see header QA-GATE
    "rnt_bespoke_skip": [],  # QA-GATE derivation: [] (qa_full partition skips via mix_skip above before bespoke check matters; qa_fuzz bespoke branch is book03-hardcoded, so bespoke entry never reached sect166 -- sect166 moved to mix_skip, B24 sect339 form; header QA-GATE)
    "readability_allow": [],
    "readability_fail": True,  # gate-on (cloned); focus [1, 197] split at P2
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1, 109, 197],  # P2 locked: sole P1 violators sects1/197 split in enrich_p2 (sect1 cut4, sect197 cut6); R3: sect109 (39.0 wrapped combat knot) split cut3, focus-tracked
    "mech_untodoed_allow": [],  # P2 emptied: sect63 restore +3 and sect73 loot/meals tunnel coded in enrich_p2
    "mech_nodigit_allow": [],  # P2 held []: sects63/73 cleared by the same coding (no allow ever carried)
    "danger_choices": {},  # P4 locked empty: census 0 genuine choice legs to death terminals [104,149,249,271,329]; forced RNT x4 (28/149, 36/104, 193/249, 265/329) plus factual sect316->271 held P5 (B24 form), census asserted in enrich_p4
    "notice_texts": {},  # P4 locked empty (0 notices coded; no ungated genuine death choice leg exists)
    "expected_combat_knots": 46,  # P1 locked: combat46 census (p.combat sects, CS33-56/END30-70)
    "expected_combat_blocks": 46,  # P1 locked 46 (draft combat() calls 46/46, one block per knot)
    "expected_rnt_knots": 68,  # P1 locked: RNT68 census (23 draft rolls + 49 hand-rnt, overlap x4 sects44/48/158/262; bands coded from P2)
    "expected_combat_list": [8, 24, 25, 26, 27, 31, 33, 40, 45, 47, 50, 57, 89, 91, 93, 108, 109, 111, 113, 119, 127, 128, 136, 143, 146, 156, 163, 179, 183, 196, 208, 215, 226, 234, 244, 282, 292, 293, 298, 299, 302, 316, 328, 340, 342, 348],  # P1 locked
    "expected_rnt_list": [6, 7, 9, 12, 13, 14, 15, 19, 20, 23, 28, 29, 36, 38, 43, 44, 48, 55, 71, 79, 81, 99, 105, 106, 112, 121, 129, 155, 158, 159, 164, 166, 169, 178, 180, 184, 187, 188, 192, 193, 219, 223, 227, 253, 259, 261, 262, 265, 268, 269, 272, 274, 276, 278, 280, 285, 287, 300, 301, 309, 310, 318, 322, 325, 331, 337, 338, 347],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],  # held empty
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b26",  # QA-GATE: directed_b26 in qa_fuzz (static conditional reachability, Senior5 + Superior6 + Sentinel7 + Defender8 + Guardian9 + SunKnight10 presets; census121)
    # --- qa_montecarlo (enabled at QA-GATE with real probes) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19-B25 policy, B26 evidence)
    "mc_expect": {"blocks": 46, "knots": 46, "evAllow": 3, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (46/46 exactly as predicted pre-probe; evAllow3 = allow_evade=1 x3 sects27/299 anytime + sect136 after-3; temp0 = 0 combat_temp callers (sect109 ally is combat_cs_mod=+5 setter, not temp/ally dot); winbranch0/thresh0 = win-rounds x13 via plain combat + gated sect legs, 0 _win_branch/_threshold calls)
    "mc_allow_midlow": [8, 24, 25, 26, 27, 31, 33, 40, 45, 47, 50, 57, 89, 91, 93, 108, 109, 111, 113, 119, 127, 128, 136, 143, 146, 156, 163, 179, 183, 196, 208, 215, 226, 234, 244, 282, 292, 293, 298, 299, 302, 316, 328, 340, 342, 348],  # QA-GATE observed FAILMID46 at N2000 (mids 0.0-0.7; ALL 46 combat sects <=5 threshold, none above to exclude; harness mid CS15/END25 vs B26 creation ranges CS25-34/END30-39, vet6 26-35/32-41, Sentinel7 27-36/34-43, Defender8 28-37/36-45, Guardian9 29-38/38-47, SunKnight10 30-39/40-49 + Kai Weapon +5 -- balance note only)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: flip probe PASS tot_t=0 at N2000 (no timeouts fail; all cells resolve win/dead <=50 rounds; B20-B25 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip probe FAIL evDead nonzero at N2000 [27=21.4, 136=49.1, 299=19.3] (evade sects27/136/299 have a real evade-death population, unlike evAllow0 books)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous (dbl0/r1=0, SWORD sects0, flip PASS with 0 sects; B19/B21-B25 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: opt-in string absent in B26 lean clone (rules has only ~ double_eloss = 0 reset; has_sommerswerd/Sommerswerd occ0 -- no Sommerswerd in B26), flip probe PARSE unchanged double0; B19/B21-B25 precedent
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (shield occ = shield-spell/prose + kai-name Shield suffix rules x1; setters has_shield/shield*=1 occ0; Korlinium Vest sect330 is +2CS worn armour via b26_bonus_vest, not a parser shield_item) and flip mean 0.1->0.1 (shieldMean FAIL), no obtainable Shield item -> no flip per B18-B25 standard
    "mc_check_helm": False,  # QA-GATE KEPT False: census SilverHelm grants=0 (occ0 rules/chunks; no veteran helm grant) and flip (True,cs0 held) mean 0.1->0.1 (helmMean FAIL), no obtainable item -> no flip per B19-B25 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip probed at held cs0, mean unchanged)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/chunks occ0); flip mean 0.1->0.2 raw-rise, no obtainable item -> no flip per B18-B25 standard
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
