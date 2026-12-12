"""Book 29 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from the Book 28 qa_config STRUCTURE with
Book 29 identity (book "29", book29_full.json, b29_ prefix in
mech_code_re) and reset to P0 state. Predecessor-final data values
NOT carried over — the clone trap: a predecessor final has a
directed test enabled + Monte Carlo enabled with locked
expects/lists + danger_choices/readability_focus locked; Book 29
must not inherit any of those. P0 state here: directed_test
"none" (no directed test for this book yet; deferred to QA-GATE
phase), montecarlo_enabled False (MC keys inert empty
placeholders: mc_expect {}, mc_allow_midlow [], all mc checks
False, helm cs/end 0; locked at MC-enable phase),
readability_focus [] (readability splits deferred to P2, gate
FAIL expected until then), expected combat/rnt knots/blocks/lists
None TODO (locked at P1 numeric triage, NOT locked blindly at
P0), danger_choices {}, notice_texts {}, mech allows + rnt
skips [] + rnt_unit_loop_skip [], readability_fail True cloned.
orphan_allow [] at P0 (placeholder only): static P0 investigation
counts are indegree-0 [1, 12, 41] (sect1 is the start knot,
excluded), BFS-from-1 348/350 unreachable [12, 41], terminals
(out-degree 0) [253, 350], numbered.htm occurrences x3 in sect
files — an investigation expectation only, NOT locked blindly.
P1 must re-derive indegree/BFS/terminals (incl. any numbered-
puzzle resolution for sects12/41) from real ingest/draft runs
and lock the orphan_allow value — see decisions.log p0-graph.
Rulings A-D are recorded in decisions.log p0-rulings and NOT
coded at P0. Later phases update this header phase-by-phase
(predecessor pattern).

P1 (Dec 12): numeric triage locked from real ingest/draft/source
runs (see decisions.log p1-*) — expected_combat_knots/blocks
41/41 (labelled p.combat census, CS30-54/END26-60, draft calls
41/41 identical stats, tails allow/evade 0 x41, immune 1 sect100
only) and expected_rnt_knots 26 (source census: 14 draft roll_rnt
knots + 18 hand-rnt TODO knots, overlap x10; fresh-draft union x22
with list-form sects[38,185,200,339] missing the draft split —
rnt expect FAIL until P2 coding covers all 26) both lists;
orphan_allow [] FINAL P1 (pre-patch indegree-0 [1,12,41] /
BFS 348, numbered-puzzle legs coded p1-puzzles make indegree-0
[1] / BFS-from-1 350/350, terminals [253,350], emitted diverts
544 fresh -> 547 post-patch); meal census x7 [55,97,184,216,299,
308,347] recorded here + decisions (no meal expect key in the qa
schema; draft-rule replica source-verified, GH-intersection x0
corrected, coding P2); mech_untodoed_allow [] and
mech_nodigit_allow [] HELD (fresh-draft detector replica flags
x12/x6 — real deterministic-prose sects, P2-owned coding, gates
FAIL visible as debt, no allow justified).
rnt_mix_skip/rnt_bespoke_skip [] held (derivation with RNT coding
at P2). ALL OTHER P0 VALUES HELD (directed none, MC OFF inert,
readability focus []/fail True, danger/notice {}).

P2 (Dec 12): bulk mechanics coded (see decisions.log p2-*) --
TODO 239 -> 25 (temp-mods x25 P5-owned only; bow wish legs x12
kept open for P4 with no TODO lines); RNT26 source set coded as
25 sect-flow rolls (silent x10 + mixed sect120 + loud x14;
sect100 Kai-blast pick FP-consumed as P5-owned combat form, so
expected_rnt_knots/lists lock 25 with sect100 removed -- enrich_p1
qa cross-check made dual-stage 26|25); rnt_mix_skip [120, 185]
(Magi leg + RNT bands / Karmo loss + route choices);
mech_untodoed_allow [50, 119, 329] FINAL P2 (FP-verified foe-stat
P5 sect50, weapon-print P5 sect119, undisturbed-sack sect329);
mech_nodigit_allow [] (full-restore gains coded sects61/135/297);
readability: splits coded x26 sects (SPLIT_TARGETS in enrich_p2,
max wrapped excl347 40.0), readability_allow [347] (combat knot,
healing(1) anchor absent -- decisions p2-splits),
readability_focus [] held; economy/wager/gates/meals/mech x14
drains + gains coded per p2-* entries. ALL OTHER P1 VALUES HELD
(directed none, MC OFF inert, danger/notice {} for P4).
P3 (Dec 12): creation wizard coded (see decisions.log p3-*) --
NO value changes: directed none, MC OFF inert, combat41/RNT25
locks, orphan [], mech_untodoed_allow [50, 119, 329],
mech_nodigit_allow [], readability_allow [347] HELD (post-tick
knots>40 excl347 x0), readability_focus [], rnt_mix_skip
[120, 185], rnt_unit_loop_skip [], danger/notice {},
healing_overlap_skip [] all held (qa_full FAIL todo temp-mods
x25 only, P5-owned; qa_fuzz PASS VISIT350/350 softlocks0).

P4 (Dec 12): danger/notice + bow-strict + media coded (see
decisions.log p4-*) -- danger_choices {} / notice_texts {}
FINAL P4 (census: no game_over death terminals; terminals
[253,350] both -> END, sect253 alternate-ending form 121w /
sect350 victory 1098w; choice legs: 35->253 x1 open w/ gated
sibling, forced 107->350 x1, direct game_over choices x0;
all-choice-gated [91,120,189,211,228,290,333] stage-local);
bow fire legs x12 strict-gated + spends x11 loud (onset
sects83/121/328 P5 handoff amounts 2/1/2); media IMAGE
occ0/distinct0 locked by enrich_p4 audits (source figures
x0). ALL OTHER P3 VALUES HELD.

P5 (Dec 12): combat clone + danger/notice correction coded
(see decisions.log p5-*) -- danger_choices {} / notice_texts
{35: notice-substr} (death set {253} after the sect253 ->
game_over routing correction; sole leg 35->253 ungated with
its only sibling gated = notice bucket per the B28 P4
live-ungated-sibling test; close DEATH_TERMS {253} audit
asserted in enrich_p5). sect253 ->game_over x1 / ->END x0,
sect350 ->END victory held. ALL OTHER P4 VALUES HELD
(directed none, MC OFF inert, combat41/RNT25 locks, orphan [],
mech_untodoed_allow [50, 119, 329], mech_nodigit_allow [],
readability_allow [347], readability_focus [], rnt_mix_skip
[120, 185], rnt_unit_loop_skip [], healing_overlap_skip []).
P6/QA-GATE (Dec 12): enrich_p6 coded AUDIT-ONLY (PATCHES empty,
844 checks; fail-loud census re-derived from source XHTML +
post-P5 chunks + rules.ink + ingest signals: structure
547/BFS350, combat41 setters incl. winround14, Kai-blast frags,
RNT26 bands/mods, gated115 cond census, bow12 + spends,
danger/notice, meals x7, healing309/41, gold/shops/wagers,
media0, wizard tiers 0-8, signals 28; see decisions.log
p6-*). Kai-blast amendment landed in enrich_p5 (p6-kaiblast-fix):
expected_rnt_knots/lists 25->26 incl sect100 (qa_full roll_rnt()
census counts the blast roll knot), rnt_unit_loop_skip [100]
(blast damage not sect branching). directed_test=directed_b29
in shared tools/qa/qa_fuzz.py (static conditional reachability,
Senior5..GrandThane13 presets modelled on the b29_rank_level
VAR with b29_is_* >= helpers as coded in rules, census115
leg-identical to enrich_p6 gated census, legal union 350/350
from sect1, victory all 9 tier sizes reach sect350; see
decisions.log qa-directed); MC ENABLED with real N2000 probes
(mc_expect observed-good 41/41/evAllow0/all-else0,
mc_allow_midlow FAILMID41 = all combat sects mids <=5 (highest
sects48/194=1.4, no sect above 5 excluded), timeouts flipped
True on probe evidence tot_t=0, all other check flags held
False, helm 0/0; see decisions.log qa-mc-enable). Signal counts:
28-signal ingest sums locked in enrich_p6 + decisions.log
p6-signals (B28 final schema: counts live in the audit + book.json
signal_method_note, no qa_config signal key exists). NO book
chunk/rules change at P6 itself (blast lands in enrich_p5);
combat41/RNT26 + lists, orphan [], readability_allow [347] /
focus [], danger {} + notice {35:...} P5 locks, mech allows
[50,119,329]/[], rnt_mix_skip [120,185] all HELD -- only
expected_rnt (blast), rnt_unit_loop_skip, directed_test + MC
keys changed at QA-GATE. Enrich_p6 asserts the enabled finals
exact so the P5-stage holds never ship.
R1 (Dec 12): review fixes landed in enrich passes (decisions.log
r1-*): sect88 fall -2 before RNT; sect100 blast damage = pick
(0 counts 1, temp blast_pick100, never last_rnt); Karmo sects
38/185/200/339 Drink-choice tunnels (doses>0) + next-combat END
doubling with restore at alive exits (b29_karmo_active/snap);
Kirusami sect119 b29_kirusami_enhanced (undead x3, round-1 cost
4 vs 3, suppress_terms-gated cost); sect243->61 KaiScreen+Grand
Thane gate (grandthane 9->10, gated 115->116 legs/81 sects,
KaiScreen occ 7->8, directed census116/ALLON347-miss-unchanged/
NULL253/victory-union350 held); label renames x11 (Use-it x9 +
advanced x2 named by cond discipline, sects47/238/250/263/293);
menus paged (shops13/45/245 4+3 pages, wizard vet_completions
5+3 pages, max visible 7; Back bold census 27->28, single-line
chain held x27); enrich_p6 checks 844->852, VAR coverage
130->136. NO qa_config VALUE CHANGES (expected_rnt 26 held:
Karmo rolls stay in sect knots x38/185/200/339, blast roll
sect100 unchanged; directed_test/danger/notice/MC keys held).
R2 (Dec 12): review fixes landed in enrich passes (decisions.log
r2-*): Karmo restore-before-offer at both combat win exits
(dead-restore -> game_over before b29_offer_potions; abort/evade
unchanged); wizard vet_cs Back-to-completions page=0 reset
(sole cross-domain temp-page leg, census in enrich_p3/p6);
menus <=8 (shops13/45/245 sell paged to page1 + named
shop{N}_exit gathers, per-page visible x6 + exits x2 = 8 max
merged; sect114 box-decide choices in named wager114_box
gather after the wager tunnel, wager gather x6/box x3);
enrich_p6 checks 852->857, Back single-line chain x27->x26
(vet_cs Back now a multi-line page-reset block). NO
qa_config VALUE CHANGES (expected_rnt 26/combat41 held,
directed census116 + ALLON347-miss + victory/union350
re-probed unchanged in qa_fuzz runs; danger/notice/MC held).
R3 (Dec 12): review fixes landed in enrich passes (decisions.log
r3-*): sects48/194 doomwolf one-round routing in sects157/324
form (abort_after=1 setter; win+win_rounds==1 ->141/283,
aborted lloss<=eloss ->141/283 (equal-loss unstated in source,
157-mirror partition ruled), aborted lloss>eloss ->32/315;
winround 14->20, gated 116->122 legs/81->83 sects, divert occ
547->549; directed census122 re-probed (winround route PERFECT
20/20 size12, ALLON347-miss-same3, NULL253, victory all-tiers,
union350); Karmo Drink legs sects38/185/200/339 gated
{ and b29_karmo_active == 0 } (repeat-drink same visit hidden
until next combat clears active); doc-minors swept md5-neutral
(verified by C-revert rebuild identical). enrich_p6 checks
857->862. NO qa_config VALUE CHANGES (expected_rnt 26/combat41/
MC/danger/notice held; directed comment only).
R4 (Dec 12): 4-audit review fixes landed in enrich passes + shared
qa_fuzz directed_b29 lock (decisions.log r4-*): sect200 entry pay3
coded; sect72 ring per-drain rolls (coded RNT census 26->44,
loop_skip +260); dose/quiver/sell/wager-leave guards; bow labels
x3 + sect100 leg named; Sun Thane prints ==12; hardening/dead-code.
enrich_p6 checks 862->906. qa_config VALUE CHANGES R4 only:
expected_rnt_knots/list 26->44 coded + loop_skip [100,260]
(directed census122/MC/danger/notice re-probed unchanged).
"""

QA = {
    "book": "29",  # book identity (scaffolded P0, finals locked P1+)
    "full_json": "book29_full.json",
    "orphan_allow": [],  # FINAL P1 (see header + decisions.log p1-graph; pre-patch unreach [12,41] resolved by puzzle legs)
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # generic combat_capped form (0 capped callers bookwide at P6 census; regex held for harness parity)
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b29_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [120, 185],  # P2: sect120 Magi leg+RNT bands; sect185 Karmo loud loss + route choices (decisions p2-rnt)
    "rnt_bespoke_skip": [],
    "readability_allow": [347],  # P2: combat knot healing(1) anchor absent; pre-combat split form inapplicable (decisions p2-splits)
    "readability_fail": True,  # gate-on cloned; focus [] at P0 (splits deferred to P2)
    "readability_split_marker": "// P2: split long",
    "readability_focus": [],  # P0 [] (P2 census locks any splits)
    "mech_untodoed_allow": [50, 119, 329],  # P2: FP-verified sects (foe-stat P5 sect50, weapon-print P5 sect119, undisturbed-sack sect329; decisions p2-mechallow)
    "mech_nodigit_allow": [],  # P2: gains coded at sects61/135/297 (full-restore), gate clears with no allow
    "danger_choices": {},  # P5 FINAL {} (death set {253} after routing correction; sole leg 35->253 ungated with only sibling gated = notice bucket, B28 P4 test; decisions p5-danger)
    "notice_texts": {35: "Without a dose of Tazheng"},  # P5 locked: sect35 entry warning (leg ->253 ungated/unmarked, 0 diverts); decisions p5-danger
    "expected_combat_knots": 41,  # P1 lock (p.combat census, decisions p1-census)
    "expected_combat_blocks": 41,  # P1 lock
    "expected_rnt_knots": 44,  # R4 amendment: coded roll census (source RNT26 minus sect72 entry roll relocated per-drain to 19 drain sects + sect100 blast = 44); see header R4 para
    "expected_combat_list": [2, 23, 28, 48, 51, 54, 60, 66, 70, 83, 100, 101, 109, 116, 118, 121, 131, 150, 157, 158, 161, 174, 194, 195, 207, 222, 230, 242, 256, 257, 262, 265, 268, 296, 304, 307, 319, 324, 328, 342, 347],  # P1 lock
    "expected_rnt_list": [18, 20, 28, 29, 37, 38, 42, 46, 57, 75, 81, 86, 88, 91, 100, 117, 120, 134, 136, 145, 150, 151, 159, 169, 174, 185, 189, 200, 207, 210, 211, 228, 234, 235, 236, 260, 275, 287, 290, 304, 323, 333, 339, 340],  # R4: coded44 (source26 - sect72 + 19 per-drain ring-roll sects)
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [100, 260],  # P6/R4: sect100 blast roll sets damage; sect260 per-drain ring roll is a modifier not a branch (2-div knot) -- qa_fuzz RNT_UNIT loop-skip form (cf B28 [234])
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b29",  # QA-GATE: directed_b29 in qa_fuzz (static conditional reachability, Senior5..GrandThane13 presets modelled on b29_rank_level VAR with b29_is_* >= helpers as coded; census122 = enrich_p6 gated census, R1 +sect243, R3 +sects48/194)
    # --- qa_montecarlo (enabled at QA-GATE phase; inert placeholders at P0) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19-B28 policy, B29 evidence)
    "mc_expect": {"blocks": 41, "knots": 41, "evAllow": 0, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (41/41 plain combat() only, 0 variants; evAllow0 = allow_evade=0 at all 41; temp0 = 0 combat_temp callers (temp sects are b29_*_mod setters, not temp); blast/elixir tunnels are tunnel/code lines the parser passes through)
    "mc_allow_midlow": [2, 23, 28, 48, 51, 54, 60, 66, 70, 83, 100, 101, 109, 116, 118, 121, 131, 150, 157, 158, 161, 174, 194, 195, 207, 222, 230, 242, 256, 257, 262, 265, 268, 296, 304, 307, 319, 324, 328, 342, 347],  # QA-GATE observed FAILMID41 at N2000 (all 41 combat sects mids <=5; highest sects48/194=1.4 -- no sect above 5, none excluded; harness mid CS15/END25 vs B29 creation ranges CS25-34..33-42 / END30-39..46-55 by path + Kai Weapon -- balance note only, per-sect reasons in decisions.log qa-mc-enable)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: probe PASS tot_t=0 at N2000 (no timeouts fail; all cells resolve win/dead <=50 rounds; B20-B28 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip vacuous PASS (evAllow0, no evade sects, evDead dict empty; B19/B28 vacuous precedent)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous PASS (dbl0/r1=0, SWORD sects0; B19-B28 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: opt-in string absent in B29 lean clone (rules has only ~ double_eloss = 0 reset; Sommerswerd occ0 rules/chunks), flip probe PARSE unchanged double0; B19-B28 precedent
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (shield occ = Old Kingdom Spell Shield sect78 + prose x5 sects, no shield setters; Wardstone sects225/241 is a foe-CS setter not a shield item; no obtainable Shield item) -> no flip per B18-B28 standard (flip mean 0.2->0.4 probed, held on census)
    "mc_check_helm": False,  # QA-GATE KEPT False: census helm grants=0 (occ = overwhelming/helm-substring prose only, no Silver Helm item/veteran grant) and flip (True,cs0 held) mean 0.2->0.2 (helmMean FAIL), no obtainable item -> no flip per B19-B28 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip probed at held cs0, mean unchanged; B29 has no helm grant)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat-item grants=0 as MC +2END item (angsei waistcoat prose sects127/215 only, no waist_item setter; angsei census x0 combat setters) -> no flip per B18-B28 standard (flip mean 0.2->0.2)
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
