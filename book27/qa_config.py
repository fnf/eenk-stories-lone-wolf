"""Book 27 QA config — data only, imported by Lone Wolf/tools/qa/ shared scripts.

P0 (scaffold): cloned from the predecessor (Book 26) qa_config STRUCTURE
with Book 27 identity (book "27", book27_full.json, b27_ prefix in
mech_code_re) and reset to P0 state. Predecessor-final data values NOT
carried over — the clone trap: a predecessor final has a directed test
enabled + Monte Carlo enabled with locked expects/lists +
danger_choices/readability_focus locked; Book 27 must not inherit any
of those. P0 state here: directed_test "none" (no directed test for
this book yet; deferred to QA-GATE phase), montecarlo_enabled False
(MC keys inert empty placeholders: mc_expect {}, mc_allow_midlow [],
all mc checks False, helm cs/end 0; locked at MC-enable phase),
readability_focus [] (readability splits deferred to P2, gate FAIL
expected until then), expected combat/rnt knots/blocks/lists None
TODO (locked at P1 numeric triage, NOT locked blindly at P0),
danger_choices {}, notice_texts {}, mech allows + rnt skips [] +
rnt_unit_loop_skip [], readability_fail True cloned.
orphan_allow [5, 12, 60, 246] at P0: parent-verified pre-P1 maintext
graph candidates only (indegree-0 [1, 5, 12, 60, 246], BFS-from-1
212/350, terminals 13 deadends + sect350; 1 is the start knot, not an
orphan). Puzzle-destination pattern (cf. Books 24/25) is P1-owned:
P1 must resolve/reason each candidate (puzzle diverts, footnote
legs, or genuine orphans) and replace this placeholder list with
the P1-locked value — see decisions.log p0-graph. Rulings A-D are
recorded in decisions.log p0-rulings and NOT coded at P0. Later
phases update this header phase-by-phase (predecessor pattern).

P1 (Dec 11): numeric triage locked from real ingest/draft/source
runs (see decisions.log p1-*) -- expected_combat_knots/blocks
11/11 (labelled p.combat census, CS32-49/END20-42, draft calls
11/11 identical) and expected_rnt_knots 60 (source census: 22
draft roll_rnt knots + 38 hand-rnt TODO knots, overlap x0; band/
mod coding deferred P2, qa_full expect FAIL rnt22!=60 until P2,
B26 P1 pattern) both lists; orphan_allow [5, 60] FINAL P1
(sects12/246 resolved by numbered-puzzle diverts sect226->12 /
sect137->246 in enrich_p1; sects5/60 print-documented
unreachable superfluous, FN6->175 / FN9->217, B25 sect38
precedent, no fake legs; post-P1 BFS 348/350 unreachable
[5,60], indegree-0 [1,5,60], terminals 13 deadends + sect350);
meal census x8 [20,27,31,128,291,314,322,327] recorded here +
decisions (no meal expect key exists in the qa schema; coding
P2); mech_untodoed_allow [155] P2-debt (deterministic
endurance-restore prose, digit 3, no TODO/mech-code; emptied as
coded at P2); mech_nodigit_allow [] held (same sect155 flagged,
NO allow per B26 P1 precedent, gate FAIL is the visible P2
debt). rnt_mix_skip/rnt_bespoke_skip [] held (derivation with
RNT coding at P2). ALL OTHER P0 VALUES HELD (directed none, MC
OFF, readability focus []/fail True, danger/notice {}).

P2 (Dec 11): bulk mechanics coded in enrich_p2 + rules.ink (see
decisions.log p2-*) -- gates/rnt/loot/gold/meals/claw/sect155/
splits; TODO census after enrich_p2 = exactly the P5-owned 8
(immunity x4 sects97/126/315/338, temp-mods x3 sects37/186/297,
evade-deferred sect347). mech_untodoed_allow [] (sect155 coded,
P1 debt emptied; gate PASS), mech_nodigit_allow [] held (gate
PASS), readability_focus [1, 225] (split knots locked per B26
convention; wrapped after splits <=40, gate PASS), rnt_mix_skip
[] (all 60 silent/boring at census; rnt_partition PASS on bare
simulation, no mixed knot needs a skip), rnt_bespoke_skip []
held. ALL OTHER P1 VALUES HELD (directed none, MC OFF inert,
danger/notice {}, expects combat11/rnt60 locked P1).

P3 (Dec 11): wizard coded in enrich_p3 (see decisions.log p3-*)
-- no qa_config values changed at P3 (directed/MC still inert
placeholders, all P2 locks held); wizard tier quintets locked
later at QA-GATE in enrich_p6.

P4 (Dec 11): bow-strict + danger/notice + media42 coded in
enrich_p4 (see decisions.log p4-*) -- fire legs gated x6,
arrow spends x7 at release knots, danger sect137->294 coded,
notice sect55 coded, small inserts 22 placements/12 distinct
(42 total placements scan-verified). Locks: danger_choices
{137: 294} (census: 2 genuine choice legs into the 13 pure
death terminals; sect137 correct sibling ungated -> danger,
sect55 siblings P2-gated -> notice per B20/B23 bucket; forced
RNT entries x17 unmarked), notice_texts {55: "without
Kai-alchemy or Kai-surge"} (B20 form entry warning, leg
ungated/unmarked). ALL OTHER VALUES HELD (directed none, MC
OFF inert, combat11/rnt60 expects, orphan [5, 60],
readability_focus [1, 225], mech allows []).

P5 (Dec 11): combat coded in enrich_p5 + rules.ink (see
decisions.log p5-*) -- 11 combats real, TODO 8 -> 0, qa_full
FULL PASS first time. NO qa_config values changed at P5 (all
P1-P4 locks held: combat11/rnt60 expects+lists, orphan [5, 60],
readability_focus [1, 225], danger {137: 294}, notice sect55,
mech allows [], rnt skips []; directed none + MC OFF inert
held for QA-GATE).

P6/QA-GATE (Dec 11): enrich_p6 coded AUDIT-ONLY (PATCHES empty,
no chunk or rules mutation; fail-loud census re-derived from
source XHTML + post-P5 chunks + rules.ink + ingest signals:
structure 551/BFS348+orphans, combat11 setters, RNT60 bands,
gated100 cond census (99 at Dec 11; sect133 gate added R2), bow spends, danger/notice, media42,
wizard tiers 0-6, signals 28; see decisions.log p6-*).
directed_test=directed_b27 in shared tools/qa/qa_fuzz.py
(static conditional reachability, Senior5 + Superior6 +
Sentinel7 + Defender8 + Guardian9 + SunKnight10 + SunLord11
presets modelled on the b27_rank_level VAR with
b27_is_sun_lord()==11 exact, census100 leg-identical to
enrich_p6 gated census, legal union 348 from sect1 + orphans
[5,60] entered directly = 350/350; see decisions.log
qa-directed); MC ENABLED with real N2000 probes (mc_expect
observed-good 11/11/evAllow0/all-else0, mc_allow_midlow
FAILMID10 = sects33/37/126/186/270/282/297/315/326/338 mids
<=5 with sect97 at 5.3 excluded, timeouts flipped True on
probe evidence tot_t=0, all other check flags held False,
helm 0/0; see decisions.log qa-mc-enable). Signal counts:
28-signal ingest sums locked in enrich_p6 + decisions.log
p6-signals (B26 final schema: counts live in the audit +
book.json signal_method_note, no qa_config signal key exists
in any book -- combat97/rnt60 headline counts in book.json
note). NO book chunk/rules change at P6; P1-P5 data values ALL
HELD (combat11/RNT60 + lists, orphan [5,60], readability
[1,225], danger {137:294} + notice {55:...} P4 locks unmoved,
mech allows []/[], rnt skips []/[]) -- only directed_test + MC
keys changed at QA-GATE. Enrich_p6 asserts the enabled finals
exact so the P5-stage holds never ship.
"""

QA = {
    "book": "27",  # book identity (scaffolded P0, finals locked P1+)
    "full_json": "book27_full.json",
    "orphan_allow": [5, 60],  # P1 FINAL: sects12/246 resolved by enrich_p1 puzzle diverts (sect226->12, sect137->246); sects5/60 print-documented unreachable superfluous (FN6/FN9) -- see header + decisions.log p1-graph
    # --- qa_full ---
    "combat_call_re": r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(",
    "capped_re": r"combat_capped\([^,]+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+,\s*(\d+)\)",  # P0 cloned generic combat_capped form (name + 5 numeric args; groups capture args 2/3/5)
    "label_digit_re": r"\b[Tt]urn to \d+|\b[Ss]ection \d+",
    "mech_kw_re": r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon|restor|regain",
    "mech_code_re": r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp|_threshold)?\(|require_meal|add_gold|add_meals_partial|add_special|offer_|take_|add_pack|add_weapon|lw_end|lw_cs|potion|laumspur|check_death|gold\s*>=|has_disc|b27_|special \?",
    "nodigit_scan": True,
    "healing_overlap_skip": [],
    "rnt_expect_21_divs": None,
    "rnt_skip_21": False,
    "rnt_mix_skip": [],
    "rnt_bespoke_skip": [],
    "readability_allow": [],
    "readability_fail": True,  # gate-on; focus [1,225] locked at P2 (splits coded)
    "readability_split_marker": "// P2: split long",
    "readability_focus": [1, 225],  # P2: split knots locked (B26 convention)
    "mech_untodoed_allow": [],  # P2: sect155 coded (+3 restore), P1 debt emptied
    "mech_nodigit_allow": [],  # P2 held []: sect155 coded, gate PASS
    "danger_choices": {137: 294},  # P4 locked: 1 leg/1 knot ungated incorrect-answer choice -> pure death sect294 (correct sibling ->246 code-ungated, B22 form; sect55->141 is notice-coded below, forced RNT entries x17 unmarked)
    "notice_texts": {55: "without Kai-alchemy or Kai-surge"},  # P4 locked: sect55 entry warning (B20 form; both live siblings ->182/235 P2-gated on Kai-alchemy/Kai-surge, death leg ->141 ungated/unmarked)
    "expected_combat_knots": 11,  # P1 locked: combat11 census (labelled p.combat sects, CS32-49/END20-42)
    "expected_combat_blocks": 11,  # P1 locked 11 (draft combat() calls 11/11, one block per knot)
    "expected_rnt_knots": 60,  # P1 locked: RNT60 census (22 draft rolls + 38 hand-rnt, overlap x0; bands coded from P2)
    "expected_combat_list": [33, 37, 97, 126, 186, 270, 282, 297, 315, 326, 338],  # P1 locked
    "expected_rnt_list": [14, 28, 30, 38, 40, 47, 51, 54, 56, 57, 63, 64, 69, 72, 74, 85, 92, 95, 98, 105, 107, 112, 116, 119, 132, 134, 151, 152, 158, 164, 168, 169, 177, 178, 183, 194, 196, 212, 219, 222, 224, 230, 237, 243, 244, 249, 251, 262, 266, 274, 275, 281, 287, 288, 289, 293, 301, 302, 324, 349],  # P1 locked
    # --- qa_fuzz ---
    "stitch_mode": "basic",
    "negation": False,
    "extra_divs_reachable": True,
    "rnt21_three_stage": False,
    "rnt_unit_loop_skip": [],
    "rnt_unit_283_detail": False,
    "directed_test": "directed_b27",  # QA-GATE: directed_b27 in qa_fuzz (static conditional reachability, Senior5 + Superior6 + Sentinel7 + Defender8 + Guardian9 + SunKnight10 + SunLord11 presets modelled on the b27_rank_level VAR with b27_is_sun_lord()==11 exact; census100 = enrich_p6 gated census)
    # --- qa_montecarlo (enabled at QA-GATE phase; inert placeholders at P0) ---
    "montecarlo_enabled": True,  # QA-GATE: enabled with real N2000 probes (below; B19-B26 policy, B27 evidence)
    "mc_expect": {"blocks": 11, "knots": 11, "evAllow": 0, "drain": 0, "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0, "thresh": 0},  # QA-GATE observed-good PARSE N2000 (11/11 plain combat() calls only, 0 variants; evAllow0 = allow_evade=0 at all 11; temp0 = 0 combat_temp callers (companion sects37/186/297 are combat_cs_mod=2 setters, not temp); winbranch0/thresh0 = sect37 win-rounds via plain combat + gated sect legs, 0 _win_branch/_threshold calls; Omaldro/Laumspur offer tunnels are -> tunnel -> lines the parser passes through, no stitch needed)
    "mc_allow_midlow": [33, 37, 126, 186, 270, 282, 297, 315, 326, 338],  # QA-GATE observed FAILMID10 at N2000 (mids: 33=0.1 37=0.1 126=0.1 186=0.1 270=0.1 282=0.1 297=0.7 315=3.7 326=0.1 338=0.1, all <=5; sect97 mid=5.3 excluded above threshold; harness mid CS15/END25 vs B27 creation ranges CS25-34/END30-39 Senior .. CS31-40/END42-51 Sun Lord + Kai Weapon +5 -- balance note only, per-sect reasons in decisions.log qa-mc-enable)
    "mc_check_timeouts_zero": True,  # QA-GATE FLIP True: probe PASS tot_t=0 at N2000 (no timeouts fail; all cells resolve win/dead <=50 rounds; B20-B26 precedent)
    "mc_check_evdead_zero": False,  # QA-GATE KEPT False: flip vacuous PASS (evAllow0, no evade sects, evDead dict empty; B19/B26 vacuous precedent)
    "mc_check_sword": False,  # QA-GATE KEPT False: flip vacuous PASS (dbl0/r1=0, SWORD sects0; B19-B26 vacuous precedent)
    "mc_dbl_rules_cond": False,  # QA-GATE KEPT False: opt-in string absent in B27 lean clone (rules has only ~ double_eloss = 0 reset; Sommerswerd occ0 rules/chunks), flip probe PARSE unchanged double0; B19-B26 precedent
    "mc_check_shield": False,  # QA-GATE KEPT False: census Shield-item grants=0 (shield occ = Shield-spell/prose x5 sects, no shield setters; no obtainable Shield item) and flip mean 0.9->0.9 (shieldMean FAIL) -> no flip per B18-B26 standard
    "mc_check_helm": False,  # QA-GATE KEPT False: census helm grants=0 (occ = Kai-name Helm suffix rules x1 + prose, no Silver Helm item/veteran grant) and flip (True,cs0 held) mean 0.9->0.9 (helmMean FAIL), no obtainable item -> no flip per B19-B26 standard
    "mc_helm_cs": 0,  # QA-GATE HELD 0 (inert while check False; flip probed at held cs0, mean unchanged; B27 has no helm grant per p5-handoff)
    "mc_helm_end": 0,  # QA-GATE HELD 0 with mc_helm_cs (inert while check False)
    "mc_check_waist": False,  # QA-GATE KEPT False: census Waistcoat grants=0 (rules/chunks occ0); flip mean 0.9->1.1 raw-rise, no obtainable item -> no flip per B18-B26 standard
    # --- qa_p8 (Book-1-only; other books SKIP) ---
    "p8_enabled": False,
    "toolkit_path": ["../engine/toolkit.ink", "rules.ink"],
    "crt_path": "../engine/crt.ink",
}
