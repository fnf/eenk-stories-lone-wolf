#!/usr/bin/env python3
"""P6 final audit for Book 26 (idempotent, AUDIT-ONLY).

Re-derived for B26 (Dec 11; see decisions.log p6-*). Pattern follows
book25/tools/enrich_p6.py (B25 P6-stage form, before its R1-R3
additions), with every sect number/stat/cond re-censused from the
B26 source XHTML, the post-P5 generated chunks and rules.ink.
PATCHES is EMPTY: P6 coded NO chunk or rules change (B25 P6
precedent). If a future audit finds a genuine live defect it must
fail loud here for a parent ruling, never silently patch in P6.
Everything FAILS LOUD (exit 1) on any invariant break, including
the qa_config FINAL locks (QA-GATE): directed_b26 + MC-on asserts
replaced the P6-stage ones in the same small documented edit
(B25 pattern), and sect166 moved rnt_bespoke_skip [166] ->
rnt_mix_skip [166] (B24 mix-skip form; qa_fuzz honours mix_skip
first, its bespoke branch is book03-hardcoded -- see qa_config
header QA-GATE). The sect166 band frag-locks below stay unmoved
(GH+2 mod + bands 239/317/291 still asserted here).

Census families locked (each number re-derived Dec 11 from source
maintext and/or post-P5 chunks+rules; source scan wins on conflict):

- Structure: 350 sect knots / 582 sect diverts occ+distinct (P1
  census reconfirmed post-enrich: gated legs add no diverts and
  the sect316 win-rounds recode reuses the pre-existing leg);
  no-edge terminals [104,149,249,271,329,350]; BFS 350/350;
  indegree-0 [1]; orphan_allow [] (no B26 puzzle diverts exist).
  Source re-scan: p.combat46 stats, RNT68 pick+random sets,
  maintext graph 582 edges/BFS/terminals, footnote sects [25,318],
  media38 figure placements.
- Combat46 tuples exact (name/CS/END/allow/evade_rounds/immune_mb;
  post-P5 immune_mb=1 includes the F3 six whose draft arg was 0):
  immunity F1 Mindblast-only x11 [8,24,26,31,57,91,143,183,226,
  244,298] (arg only) + F3 immune-to-all x6 [33,50,113,282,328,340]
  (b26_kai_immune setter + arg 1); FP sects54/147 no combat, no
  setter; cannot-evade x5 [89,93,156,179,234] allow=0; evade-anytime
  Tomb [27,299] allow=1/rounds=0; evade-after-3 sect136 allow=1/3;
  evaded branches exactly [27,136,299]; invuln-first-2 x2 [146,215]
  (b26_ignore_eloss_rounds=2); ally sect109 combat_cs_mod=+5;
  Tomb no-psychic x2 [27,299] (b26_no_psychic, arg stays 0);
  win-rounds x13 partitions (<=3/>=4 x9 ->65/189, <=4/>=5 x4
  [127,163,292]->82/236 + sect316->255/271); Kai named deltas
  Magnara +3 [50,282,340 + sect299 ruling] / Raumas +1 [33];
  Illuminatus standing underground reader (setter sect318 only,
  chunk kai_weapon compares 0); alt-weapon max-term reader +
  Sunderer/Andarin setters; vest reader (b26_bonus_vest wired in
  b26_effective_cs, worn setter sect330); GWM helpers x1ea;
  lean-clone inert setters 0 in chunks (eloss_half/force_unarmed/
  ignore_rounds/psychic_double/unarmed_rounds/survive/lloss_* /
  allbutkai/cs_mod_value), combat_temp callers 0.
- RNT68: roll_rnt census == list; band conds+divs exact x68
  (incl. sect44 picked-number loss form conds=[] ->336, parity
  sects48/158/262 single-dest, bespoke sect166 <=6/<=9 with GH+2
  reaching the top band); every mod-assignment line exact per sect
  (incl. rank mods 184/268 roll+(rank-7) guard rank>7, END mods
  sect15 END>=20 -1 / sect38 END<=20 -1 + END>=30 +1, GH sect166
  +2, Assimilance sect155 unconditional +2, GWM-Bow sects164/259
  +5 guarded b26_gwm_bow()+has_bow, either-or sect265 +1).
- END losses/restores: digit-loss dict exact (50 sects/53 occ =
  46 plain (33 draft FP incl. survived-if 125/199/239/317 + 13
  combat-adjacent P2-coded before their combat calls) + parity
  48/158/262 x2ea + sect74 Curing -2); digit restores {} in sects
  (restores are capped-temp form sects63 +3/190 +5/315 +5);
  Laumspur dose sect73 +2 potions, Ashexa dose setters sects77/206
  =2, rules drink helpers with 0 chunk callers (offer tunnel in
  rules only); meals x4 GH-exempt [37,290,315,332] starve -3,
  no _forced variant anywhere, gains sects73/144 (+2 partial);
  GC sect pays/gains 0 (creation pouch only; rules gold helpers
  have 0 sect callers).
- Danger {}/notice {} unmoved: 0 (Danger!) suffixes; death
  inbound forced RNT x4 (28/149, 36/104, 193/249, 265/329) +
  sect316->271 win-rounds-gated outcome leg only + 60->350 forced;
  terminals are choice-free (death game_over x1ea, 350 -> END).
- Gated sect legs x121 cond dict exact (generated chunks,
  B25 GATED_COND method; qa_full's GATED_CHOICE INFO metric is a
  knot census with b6_-era tokens and is NOT this leg count):
  plain56/outcome26/bow9/sunknight8/guardian6/defender4/item4/
  superior3/portal3(270 Telegnosis + 53/260 Bronze Disc)/
  rankband_lt9 1 (sect153)/kaiweapon_magnara 1 (sect118);
  classifier deterministic (precedence in classify()); gated->
  terminal legs == [(316,271)] only; fully-gated knots == the 13
  win-rounds sects; tunnel-loop choice conds locked separately
  x16 sects; portal/P5 complements stay open.
- Bow: strict pure gates x5 (>=1) + BOW2 sect222 (>=2) + compound
  tightened x3 [32,228,251]; held compound sect243 exact (no
  spend); spends b26_use_arrow x7 sects + b26_use_two_arrows
  sect146 (8 spend calls); spend-before-roll sects164/259,
  spend-before-setter-before-call sect146; no confiscated term.
- Loud census exact per family (Took/Leave/Fired/Starved/Ate/
  Hunted/Lost/Restored/Gained/Discarded/Recorded/Picked/not-fired;
  Paid/Used/Placed 0 in B26).
- Rules/VAR: ^VAR census 92 total / 90 b26_* / 16 b26_has_*
  (disciplines read via b26_has_gm LIST -- no b26_has_<disc>
  mirror VARs exist, count asserted via the exact has_ set);
  6-path wizard quotas disc 5..10 / GWM 1..6 / rank_level 5..10 /
  completions 0..5 x1ea; CS RNT+25 / END RNT+30 x2ea, pouch
  RNT+20 x3; pack_cap=10 x2, arrows=6 x2; kit labels present in
  new_character_new (Lute absent); veteran slice has no kit
  repick; imp flags-only x16 vars assignments x3ea + 0 sect
  readers; reset union (reset_gear+wiz_reset+sync span) covers
  every anchored declared VAR; clear_combat_flags frags;
  effective_cs readers (vest/alt-max/named/underground/cs_mod);
  Back-chain x27 targets in order; chunk rank/quota setters 0.
- Healing/Curing: healing(0)=304 / healing(1)=46 disjoint;
  b26_curing_tick(0) x304, exactly one per healing(0) knot.
- Media38: ill20 placements 1:1 (enrich_p4 LARGE_MAP) + small18
  inserts (INSERT_MAP, sect35 two placements); IMAGE lines
  38 occ / 32 distinct; all 32 PNGs present nonempty in build/full;
  cover 480x800; source figure census matches chunk Counter.
- Labels: every sect-choice label <=85 chars + digit-free
  (section-number regex; button-sequence digit labels sects90/281
  are content, locked exception), plus an all-'+'-lines label scan.
  P6 runs before fix_bold_cond in the pipeline; fix only prefixes
  indented ** lines with {""} and never touches choice labels, so
  the scan passes identically pre- and post-fix (standalone rerun
  after fix_bold_cond stays green, dual-stage like p1..p5).
- Pool completeness: pack toggles x8 counted in pack_used and
  present in lose_one + lose_last pools + choice tunnels
  sects41/103/165; dose-set branches in both pools; Bag revert
  ~ pack_cap = pack_cap - 5 x2 rules (pools) + x3 chunks
  (tunnels); special_count counted set x7 toggles + Kai Weapon (R1);
  lose_one_special pool x5 with the two DOCUMENTED P2 exclusions
  (Sun-crystal itself -- sole caller sect1 runs before its setter;
  worn Korlinium Vest -- worn armour never in discard pool), frag-
  locked from the rules comment; weapon pool 9 hand branches + Bow last (R1).
- qa_config FINAL locks (QA-GATE): expects 46/46/68 + lists,
  orphan [], danger/notice {}, mech []/[], readability [1,109,197],
  rnt skips [166]/[]/[] (sect166 top band mod-reachable only via
  GH+2; mix_skip form honoured by both qa tools first/either),
  directed "directed_b26", MC on (mc_expect exact
  46/46/evAllow3/rest0, mc_allow_midlow FAILMID46, timeouts True,
  all other check flags False, helm 0/0).

Idempotent: PATCHES={} (audit-only), standalone rerun stable.
"""
import importlib.util
import json
import os
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths, strip_ink_comment
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK26 = HERE.parent
FULL = BOOK26 / "build" / "full"
CHUNKS = book_paths(BOOK26).chunks
RULES = BOOK26 / "rules.ink"

MARKER = "// P6:"
PATCHES = {}

NOEDGE_TERMS = [104, 149, 249, 271, 329, 350]
DEATH_TERMS = [104, 149, 249, 271, 329]
F1_IMMUNE = [8, 24, 26, 31, 57, 91, 143, 183, 226, 244, 298]
F3_IMMUNE = [33, 50, 113, 282, 328, 340]
FP_IMMUNE = [54, 147]
CANNOT_EVADE = [89, 93, 156, 179, 234]
EVADE_ANYTIME = [27, 299]
EVADE_AFTER = {136: 3}
INVULN2 = [146, 215]
TOMB_NOPSYCHIC = [27, 299]
WINROUNDS = {25: 3, 45: 3, 111: 3, 119: 3, 196: 3, 208: 3, 293: 3,
             342: 3, 348: 3, 127: 4, 163: 4, 292: 4, 316: 4}
WIN_FAST = {25: 65, 45: 65, 111: 65, 119: 65, 196: 65, 208: 65,
            293: 65, 342: 65, 348: 65, 127: 82, 163: 82, 292: 82, 316: 255}
WIN_SLOW = {25: 189, 45: 189, 111: 189, 119: 189, 196: 189, 208: 189,
            293: 189, 342: 189, 348: 189, 127: 236, 163: 236, 292: 236,
            316: 271}
MAGNARA_SECTS = [50, 282, 299, 340]
RAUMAS_SECTS = [33]
MEAL_GH = [37, 290, 315, 332]
CAPPED_RESTORES = {63: 3, 190: 5, 315: 5}
PACK_TOGGLES8 = ["b26_has_tinderbox", "b26_has_vinegar",
                 "b26_has_phosphor_bomb", "b26_has_copper_key",
                 "b26_has_rope", "b26_has_flute", "b26_has_bor_brew",
                 "b26_has_bag_of_holding"]
SPECIAL_COUNTED7 = {"b26_has_quiver", "b26_has_sun_crystal",
                    "b26_has_bronze_disc", "b26_has_korlinium_vest",
                    "b26_has_sunderer", "b26_has_andarin_warhammer",
                    "b26_has_bloodstone"}
SPECIAL_POOL5 = {"b26_has_bronze_disc", "b26_has_bloodstone",
                 "b26_has_andarin_warhammer", "b26_has_sunderer",
                 "b26_has_quiver"}
BOW_PURE = [(22, 256), (154, 211), (161, 102), (212, 19), (273, 304)]
BOW2_LEG = (222, 146)
BOW_COMPOUND = [(32, 259), (228, 164), (251, 164)]
BOW_HELD243 = (243, 337)
BOW_SPEND1 = [19, 102, 164, 211, 256, 259, 304]
BACK_TARGETS = ["choose_path", "vet_completions", "vet_cs", "vet_end",
                "vet_gold", "vet_gold", "vet_disc_review",
                "vet_disc_review", "vet_disc_review", "vet_kai_review",
                "vet_weapons", "vet_bow", "vet_quiver", "vet_pack_rope",
                "vet_pack_flute", "vet_pack_laumspur", "vet_meals",
                "choose_path", "stats_stage", "name_stage", "stats_stage",
                "stats_stage", "review", "review", "review", "review",
                "review"]
COMBAT_TUPLES = {8: ('Shom’zaa Horde (in battle-frenzy)', 47, 45, 0, 0, 1),
 24: ('Shom’zaa', 56, 50, 0, 0, 1),
 25: ('Shom’zaa Agarashi', 40, 30, 0, 0, 0),
 26: ('Giant Steamspider', 48, 45, 0, 0, 1),
 27: ('Tomb of Andarin', 50, 50, 1, 0, 0),
 31: ('Shom’zaa Horde (in battle-frenzy)', 47, 45, 0, 0, 1),
 33: ('Antah Wasps', 40, 30, 0, 0, 1),
 40: ('Shom’zaa Agarashi', 44, 44, 0, 0, 0),
 45: ('Shom’zaa Agarashi', 40, 32, 0, 0, 0),
 47: ('Shom’zaa Agarashi Lancers', 44, 40, 0, 0, 0),
 50: ('Rock Golem', 40, 70, 0, 0, 1),
 57: ('Shom’zaa Horde (in battle-frenzy)', 47, 45, 0, 0, 1),
 89: ('Shom’zaa Agarashi & Commander', 50, 55, 0, 0, 0),
 91: ('Shom’zaa', 56, 50, 0, 0, 1),
 93: ('Shom’zaa Agarashi & Commander', 50, 55, 0, 0, 0),
 108: ('Shom’zaa minions', 38, 42, 0, 0, 0),
 109: ('Shom’zaa Agarashi', 42, 44, 0, 0, 0),
 111: ('Shom’zaa Agarashi', 40, 30, 0, 0, 0),
 113: ('Shom’zaa Agarashi Lancers (in battle-frenzy)', 48, 40, 0, 0, 1),
 119: ('Shom’zaa Agarashi', 40, 32, 0, 0, 0),
 127: ('Shom’zaa Agarashi (with spears)', 45, 40, 0, 0, 0),
 128: ('Shom’zaa Agarashi Lancers', 44, 40, 0, 0, 0),
 136: ('Shom’zaa Agarashi Lancer', 44, 30, 1, 3, 0),
 143: ('Shom’zaa Horde (in battle-frenzy)', 47, 45, 0, 0, 1),
 146: ('Shom’zaa minions', 33, 38, 0, 0, 0),
 156: ('Shom’zaa Agarashi & Commander', 50, 55, 0, 0, 0),
 163: ('Shom’zaa Agarashi (with spears)', 40, 40, 0, 0, 0),
 179: ('Shom’zaa Agarashi & Commander', 50, 55, 0, 0, 0),
 183: ('Shom’zaa Horde (in battle-frenzy)', 47, 45, 0, 0, 1),
 196: ('Shom’zaa Agarashi', 40, 30, 0, 0, 0),
 208: ('Shom’zaa Agarashi', 40, 32, 0, 0, 0),
 215: ('Shom’zaa minions', 33, 38, 0, 0, 0),
 226: ('Shom’zaa Horde (in battle-frenzy)', 47, 45, 0, 0, 1),
 234: ('Shom’zaa Agarashi & Commander', 50, 55, 0, 0, 0),
 244: ('Shom’zaa Horde (in battle-frenzy)', 47, 45, 0, 0, 1),
 282: ('Rock Golem', 40, 65, 0, 0, 1),
 292: ('Shom’zaa Agarashi (with spears)', 42, 40, 0, 0, 0),
 293: ('Shom’zaa Agarashi', 40, 30, 0, 0, 0),
 298: ('Giant Steamspider', 48, 45, 0, 0, 1),
 299: ('Tomb of Andarin', 50, 50, 1, 0, 0),
 302: ('Shom’zaa Agarashi', 44, 44, 0, 0, 0),
 316: ('Shom’zaa Agarashi (with Drodarin battle-axes)', 44, 32, 0, 0, 0),
 328: ('Shom’zaa Agarashi (assault group)', 48, 42, 0, 0, 1),
 340: ('Rock Golem', 40, 65, 0, 0, 1),
 342: ('Shom’zaa Agarashi', 40, 30, 0, 0, 0),
 348: ('Shom’zaa Agarashi', 40, 32, 0, 0, 0)}
RNT_ALL = [6,
 7,
 9,
 12,
 13,
 14,
 15,
 19,
 20,
 23,
 28,
 29,
 36,
 38,
 43,
 44,
 48,
 55,
 71,
 79,
 81,
 99,
 105,
 106,
 112,
 121,
 129,
 155,
 158,
 159,
 164,
 166,
 169,
 178,
 180,
 184,
 187,
 188,
 192,
 193,
 219,
 223,
 227,
 253,
 259,
 261,
 262,
 265,
 268,
 269,
 272,
 274,
 276,
 278,
 280,
 285,
 287,
 300,
 301,
 309,
 310,
 318,
 322,
 325,
 331,
 337,
 338,
 347]
RNT_BANDS = {6: ([('<=', '6')], [97, 75]),
 7: ([('<=', '6'), ('<=', '8')], [44, 262, 30]),
 9: ([('<=', '4')], [186, 302]),
 12: ([('<=', '6')], [177, 228]),
 13: ([('<=', '4'), ('<=', '7')], [239, 317, 291]),
 14: ([('<=', '2')], [80, 181]),
 15: ([('<=', '4')], [266, 113]),
 19: ([('<=', '6'), ('<=', '8')], [44, 262, 30]),
 20: ([('<=', '4')], [93, 343]),
 23: ([('<=', '3')], [289, 175]),
 28: ([('<=', '1'), ('<=', '7')], [149, 70, 98]),
 29: ([('<=', '5')], [94, 297]),
 36: ([('<=', '1'), ('<=', '7')], [104, 168, 185]),
 38: ([('<=', '7')], [331, 121]),
 43: ([('<=', '4')], [8, 226]),
 44: ([], [336]),
 48: ([('==', '1'), ('==', '3'), ('==', '5'), ('==', '7'), ('==', '9')], [220]),
 55: ([('<=', '4')], [92, 122]),
 71: ([('<=', '4')], [334, 251]),
 79: ([('<=', '5'), ('<=', '8')], [44, 262, 30]),
 81: ([('<=', '3')], [56, 111]),
 99: ([('<=', '1'), ('<=', '3')], [44, 262, 30]),
 105: ([('<=', '5')], [289, 175]),
 106: ([('<=', '6'), ('<=', '8')], [44, 262, 30]),
 112: ([('<=', '4')], [103, 11]),
 121: ([('<=', '3'), ('<=', '6')], [114, 3, 232]),
 129: ([('<=', '3'), ('<=', '7')], [333, 296, 124]),
 155: ([('<=', '3')], [47, 162]),
 158: ([('==', '1'), ('==', '3'), ('==', '5'), ('==', '7'), ('==', '9')], [319]),
 159: ([('<=', '3'), ('<=', '6')], [44, 262, 30]),
 164: ([('<=', '7')], [25, 237]),
 166: ([('<=', '6'), ('<=', '9')], [239, 317, 291]),
 169: ([('<=', '4')], [92, 122]),
 178: ([('<=', '4')], [116, 22]),
 180: ([('<=', '3')], [275, 191]),
 184: ([('<=', '7')], [348, 39]),
 187: ([('<=', '2')], [298, 152]),
 188: ([('<=', '3')], [234, 306]),
 192: ([('<=', '5')], [125, 311]),
 193: ([('<=', '4')], [249, 48]),
 219: ([('<=', '4')], [151, 126]),
 223: ([('<=', '4')], [13, 141]),
 227: ([('<=', '5')], [59, 288]),
 253: ([('<=', '5')], [267, 313]),
 259: ([('<=', '6')], [119, 18]),
 261: ([('<=', '3')], [80, 181]),
 262: ([('==', '1'), ('==', '3'), ('==', '5'), ('==', '7'), ('==', '9')], [336]),
 265: ([('<=', '2'), ('<=', '6')], [329, 172, 49]),
 268: ([('<=', '8')], [196, 142]),
 269: ([('<=', '2')], [31, 143]),
 272: ([('<=', '4')], [24, 91]),
 274: ([('<=', '5')], [89, 156]),
 276: ([('<=', '6')], [47, 248]),
 278: ([('<=', '2')], [208, 88]),
 280: ([('<=', '3'), ('<=', '7')], [333, 296, 124]),
 285: ([('<=', '4')], [103, 11]),
 287: ([('<=', '3')], [183, 57]),
 300: ([('<=', '3')], [136, 225]),
 301: ([('<=', '4')], [80, 181]),
 309: ([('<=', '3')], [186, 62]),
 310: ([('<=', '4')], [252, 107]),
 318: ([('<=', '3'), ('<=', '7')], [286, 120, 85]),
 322: ([('<=', '3'), ('<=', '6')], [114, 3, 232]),
 325: ([('<=', '4'), ('<=', '7')], [44, 262, 30]),
 331: ([('<=', '4')], [24, 91]),
 337: ([('<=', '4')], [289, 175]),
 338: ([('<=', '3'), ('<=', '7')], [199, 171, 137]),
 347: ([('<=', '6')], [186, 62])}
RNT_MODS = {6: ['roll6 = roll6 + 2', 'roll6 = roll6 + 1'],
 7: ['roll7 = roll7 + 2', 'roll7 = roll7 + 1'],
 9: [],
 12: ['roll12 = roll12 + 2', 'roll12 = roll12 + 1'],
 13: [],
 14: [],
 15: ['roll = roll - 1'],
 19: ['roll19 = roll19 + 2', 'roll19 = roll19 + 1'],
 20: ['roll20 = roll20 + 2'],
 23: ['roll23 = roll23 + 2'],
 28: [],
 29: ['roll29 = roll29 + 1', 'roll29 = roll29 + 2'],
 36: ['roll36 = roll36 + 3', 'roll36 = roll36 + 2', 'roll36 = roll36 + 1'],
 38: ['roll = roll - 1', 'roll = roll + 1'],
 43: ['roll43 = roll43 + 2', 'roll43 = roll43 - 1'],
 44: [],
 48: [],
 55: ['roll55 = roll55 + 1'],
 71: ['roll71 = roll71 + 2', 'roll71 = roll71 + 1'],
 79: ['roll79 = roll79 + 2', 'roll79 = roll79 + 1'],
 81: [],
 99: ['roll99 = roll99 + 2', 'roll99 = roll99 + 1'],
 105: ['roll105 = roll105 + 2'],
 106: ['roll106 = roll106 + 2', 'roll106 = roll106 + 1'],
 112: [],
 121: [],
 129: ['roll129 = roll129 + 2', 'roll129 = roll129 - 2'],
 155: ['roll155 = roll155 + 2'],
 158: [],
 159: ['roll159 = roll159 + 2', 'roll159 = roll159 + 1'],
 164: ['roll164 = roll164 + 5'],
 166: ['roll166 = roll166 + 2'],
 169: ['roll169 = roll169 + 1'],
 178: [],
 180: ['roll180 = roll180 + 1', 'roll180 = roll180 + 2'],
 184: ['roll184 = roll184 + (b26_rank_level - 7)'],
 187: [],
 188: ['roll188 = roll188 + 3', 'roll188 = roll188 + 1'],
 192: ['roll192 = roll192 + 3'],
 193: ['roll193 = roll193 + 1', 'roll193 = roll193 - 2'],
 219: ['roll219 = roll219 + 3', 'roll219 = roll219 + 1'],
 223: ['roll223 = roll223 + 2', 'roll223 = roll223 - 2'],
 227: ['roll227 = roll227 + 4'],
 253: ['roll253 = roll253 + 3'],
 259: ['roll259 = roll259 + 5'],
 261: [],
 262: [],
 265: ['roll265 = roll265 + 1'],
 268: ['roll268 = roll268 + (b26_rank_level - 7)'],
 269: ['roll269 = roll269 + 3', 'roll269 = roll269 + 1'],
 272: [],
 274: ['roll274 = roll274 + 2', 'roll274 = roll274 - 1'],
 276: ['roll276 = roll276 + 2'],
 278: [],
 280: ['roll280 = roll280 + 2', 'roll280 = roll280 - 2'],
 285: [],
 287: ['roll287 = roll287 + 2'],
 300: [],
 301: [],
 309: ['roll309 = roll309 + 2'],
 310: [],
 318: ['roll318 = roll318 + 2'],
 322: [],
 325: ['roll325 = roll325 + 2', 'roll325 = roll325 + 1'],
 331: [],
 337: ['roll337 = roll337 + 2'],
 338: ['roll338 = roll338 + 1', 'roll338 = roll338 - 2'],
 347: ['roll347 = roll347 + 2']}
END_LOSSES = {3: [4],
 8: [3],
 24: [3],
 25: [3],
 31: [2],
 46: [3],
 48: [2, 3],
 49: [4],
 54: [2],
 59: [4],
 69: [3],
 70: [3],
 74: [2],
 80: [6],
 85: [1],
 89: [4],
 91: [1],
 92: [3],
 93: [3],
 94: [5],
 97: [4],
 98: [3],
 107: [1],
 111: [3],
 114: [2],
 120: [3],
 122: [1],
 125: [8],
 151: [4],
 158: [1, 2],
 171: [2],
 172: [8],
 181: [3],
 183: [2],
 196: [3],
 199: [4],
 234: [4],
 236: [2],
 239: [8],
 252: [3],
 262: [4, 2],
 275: [4],
 286: [5],
 293: [4],
 296: [1],
 305: [4],
 311: [2],
 317: [3],
 333: [3],
 342: [3]}
GATED_COND_ITEMS = [
    (11, 34, 'b26_has_gm(KaiAlchemy) == 1 and b26_is_sun_knight() == 1'),
    (11, 229, 'b26_has_gm(Elementalism) == 1'),
    (16, 54, 'b26_has_gm(Deliverance) == 1'),
    (17, 76, 'b26_has_gm(KaiAlchemy) == 1'),
    (22, 72, 'b26_has_gm(MagiMagic) == 1'),
    (22, 256, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1'),
    (22, 335, 'b26_has_gm(KaiAlchemy) == 1'),
    (25, 65, 'b26_win_rounds <= 3'),
    (25, 189, 'b26_win_rounds >= 4'),
    (30, 223, 'b26_has_gm(GrandPathsmanship) == 1'),
    (32, 184, 'b26_has_gm(KaiAlchemy) == 1'),
    (32, 259, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1 and b26_has_gm(MagiMagic) == 1 and b26_is_guardian() == 1'),
    (32, 278, 'b26_has_gm(Elementalism) == 1'),
    (35, 157, 'b26_has_gm(Telegnosis) == 1'),
    (42, 182, 'b26_has_gm(GrandNexus) == 1'),
    (45, 65, 'b26_win_rounds <= 3'),
    (45, 189, 'b26_win_rounds >= 4'),
    (51, 23, 'b26_has_tinderbox == 1'),
    (52, 20, 'b26_has_gm(Elementalism) == 1'),
    (52, 61, 'b26_has_gm(KaiAlchemy) == 1'),
    (52, 188, 'b26_has_gm(MagiMagic) == 1'),
    (53, 21, 'b26_has_bronze_disc == 1'),
    (63, 101, 'b26_has_gm(KaiAlchemy) == 1'),
    (68, 138, 'b26_has_gm(Deliverance) == 1 and b26_is_defender() == 1'),
    (69, 326, 'b26_has_gm(Elementalism) == 1 and b26_is_superior() == 1'),
    (83, 155, 'b26_has_gm(Assimilance) == 1 and b26_is_guardian() == 1'),
    (83, 276, 'b26_has_gm(Elementalism) == 1 and b26_is_defender() == 1'),
    (94, 76, 'b26_has_gm(KaiAlchemy) == 1'),
    (95, 187, 'b26_has_vinegar == 1'),
    (100, 10, 'b26_has_gm(Elementalism) == 1'),
    (100, 96, 'b26_has_gm(KaiAlchemy) == 1'),
    (100, 176, 'b26_has_gm(KaiSurge) == 1'),
    (103, 34, 'b26_has_gm(KaiAlchemy) == 1 and b26_is_sun_knight() == 1'),
    (103, 229, 'b26_has_gm(Elementalism) == 1'),
    (111, 65, 'b26_win_rounds <= 3'),
    (111, 189, 'b26_win_rounds >= 4'),
    (116, 269, 'b26_has_gm(MagiMagic) == 1'),
    (116, 287, 'b26_has_gm(Elementalism) == 1'),
    (116, 303, 'b26_has_gm(KaiAlchemy) == 1'),
    (118, 299, 'b26_kai_weapon == "Magnara"'),
    (118, 341, 'b26_has_gm(KaiAlchemy) == 1 and b26_is_sun_knight() == 1'),
    (119, 65, 'b26_win_rounds <= 3'),
    (119, 189, 'b26_win_rounds >= 4'),
    (127, 82, 'b26_win_rounds <= 4'),
    (127, 236, 'b26_win_rounds >= 5'),
    (134, 344, 'b26_has_gm(KaiAlchemy) == 1 and b26_is_sun_knight() == 1'),
    (145, 169, 'b26_has_gm(AnimalMastery) == 1'),
    (153, 115, 'b26_has_gm(Assimilance) == 1 and b26_is_guardian() == 1'),
    (153, 309, 'b26_has_gm(Assimilance) == 1 and b26_rank_level < 9'),
    (154, 195, 'b26_has_gm(MagiMagic) == 1'),
    (154, 211, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1'),
    (154, 310, 'b26_has_gm(KaiAlchemy) == 1'),
    (161, 102, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1'),
    (161, 233, 'b26_has_gm(MagiMagic) == 1'),
    (161, 339, 'b26_has_gm(KaiAlchemy) == 1'),
    (163, 82, 'b26_win_rounds <= 4'),
    (163, 236, 'b26_win_rounds >= 5'),
    (168, 207, 'b26_has_gm(KaiAlchemy) == 1'),
    (168, 346, 'b26_has_gm(MagiMagic) == 1'),
    (170, 218, 'b26_has_gm(Telegnosis) == 1 and b26_is_sun_knight() == 1'),
    (177, 32, 'b26_has_gm(KaiScreen) == 1'),
    (182, 326, 'b26_has_gm(Elementalism) == 1 and b26_is_superior() == 1'),
    (189, 6, 'b26_has_gm(Elementalism) == 1'),
    (189, 219, 'b26_has_gm(MagiMagic) == 1'),
    (189, 284, 'b26_has_gm(KaiAlchemy) == 1'),
    (194, 295, 'b26_has_gm(Bardsmanship) == 1 and b26_is_sun_knight() == 1'),
    (196, 65, 'b26_win_rounds <= 3'),
    (196, 189, 'b26_win_rounds >= 4'),
    (204, 147, 'b26_has_gm(GrandNexus) == 1'),
    (206, 77, 'b26_is_defender() == 1'),
    (208, 65, 'b26_win_rounds <= 3'),
    (208, 189, 'b26_win_rounds >= 4'),
    (209, 133, 'b26_has_gm(Bardsmanship) == 1'),
    (209, 224, 'b26_has_gm(KaiScreen) == 1'),
    (212, 7, 'b26_has_gm(KaiAlchemy) == 1'),
    (212, 19, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1'),
    (212, 106, 'b26_has_gm(MagiMagic) == 1'),
    (221, 327, 'b26_has_gm(GrandNexus) == 1 and b26_is_sun_knight() == 1'),
    (222, 146, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 2'),
    (222, 215, 'b26_has_gm(KaiAlchemy) == 1'),
    (228, 81, 'b26_has_gm(Elementalism) == 1'),
    (228, 164, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1 and b26_has_gm(MagiMagic) == 1 and b26_is_guardian() == 1'),
    (228, 268, 'b26_has_gm(KaiAlchemy) == 1'),
    (230, 64, 'b26_has_gm(KaiAlchemy) == 1'),
    (242, 87, 'b26_has_gm(MagiMagic) == 1'),
    (242, 264, 'b26_has_gm(KaiAlchemy) == 1'),
    (243, 337, 'b26_has_bow == 1 and b26_has_gm(MagiMagic) == 1 and b26_is_guardian() == 1'),
    (247, 140, 'b26_has_gm(GrandPathsmanship) == 1'),
    (250, 84, 'b26_has_phosphor_bomb == 1'),
    (250, 216, 'b26_has_gm(Assimilance) == 1 and b26_is_guardian() == 1'),
    (251, 81, 'b26_has_gm(Elementalism) == 1'),
    (251, 164, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1 and b26_has_gm(MagiMagic) == 1 and b26_is_guardian() == 1'),
    (251, 268, 'b26_has_gm(KaiAlchemy) == 1'),
    (258, 201, 'b26_has_gm(GrandPathsmanship) == 1 and b26_is_sun_knight() == 1'),
    (260, 21, 'b26_has_bronze_disc == 1'),
    (266, 169, 'b26_has_gm(AnimalMastery) == 1'),
    (267, 5, 'b26_has_gm(KaiScreen) == 1 and b26_is_guardian() == 1'),
    (270, 53, 'b26_has_gm(Telegnosis) == 1'),
    (273, 148, 'b26_has_gm(MagiMagic) == 1'),
    (273, 203, 'b26_has_gm(KaiAlchemy) == 1'),
    (273, 304, 'b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1'),
    (277, 66, 'b26_has_gm(Assimilance) == 1 and b26_is_superior() == 1'),
    (289, 78, 'b26_has_gm(KaiSurge) == 1 and b26_is_guardian() == 1'),
    (290, 206, 'b26_has_gm(Herbmastery) == 1'),
    (292, 82, 'b26_win_rounds <= 4'),
    (292, 236, 'b26_win_rounds >= 5'),
    (293, 65, 'b26_win_rounds <= 3'),
    (293, 189, 'b26_win_rounds >= 4'),
    (295, 145, 'b26_has_flute == 1'),
    (297, 76, 'b26_has_gm(KaiAlchemy) == 1'),
    (311, 223, 'b26_has_gm(GrandPathsmanship) == 1'),
    (316, 255, 'b26_win_rounds <= 4'),
    (316, 271, 'b26_win_rounds >= 5'),
    (319, 138, 'b26_has_gm(Deliverance) == 1 and b26_is_defender() == 1'),
    (334, 32, 'b26_has_gm(KaiScreen) == 1'),
    (336, 223, 'b26_has_gm(GrandPathsmanship) == 1'),
    (342, 65, 'b26_win_rounds <= 3'),
    (342, 189, 'b26_win_rounds >= 4'),
    (344, 227, 'b26_has_gm(GrandNexus) == 1'),
    (348, 65, 'b26_win_rounds <= 3'),
    (348, 189, 'b26_win_rounds >= 4'),
]
TUNNEL_CC = {37: ['weapons ? Sword == 0 and b26_weapons_total() < 2', 'b26_took37_arrows == 0'],
 41: ['b26_has_tinderbox == 1',
      'b26_has_vinegar == 1',
      'b26_has_phosphor_bomb == 1',
      'b26_has_copper_key == 1',
      'b26_has_rope == 1',
      'b26_has_flute == 1',
      'b26_has_bor_brew == 1',
      'b26_has_bag_of_holding == 1',
      'b26_laumspur_potions > 0',
      'b26_ashexa_doses > 0',
      'LIST_COUNT(pack) > 0',
      'meals > 0',
      'b26_has_losable_pack_item() == 0'],
 73: ['b26_took73_meals == 0 and pack_used() < pack_cap',
      'has_backpack == 1 and pack_used() < pack_cap and b26_has_vinegar == 0',
      'b26_took73_laumspur == 0 and (b26_laumspur_potions > 0 or pack_used() < pack_cap)'],
 77: ['b26_ashexa_doses == 0 and pack_used() < pack_cap'],
 103: ['b26_has_tinderbox == 1',
       'b26_has_vinegar == 1',
       'b26_has_phosphor_bomb == 1',
       'b26_has_copper_key == 1',
       'b26_has_rope == 1',
       'b26_has_flute == 1',
       'b26_has_bor_brew == 1',
       'b26_has_bag_of_holding == 1',
       'b26_laumspur_potions > 0',
       'b26_ashexa_doses > 0',
       'LIST_COUNT(pack) > 0',
       'meals > 0',
       'b26_has_losable_pack_item() == 0',
       'b26_has_gm(Elementalism) == 1',
       'b26_has_gm(KaiAlchemy) == 1 and b26_is_sun_knight() == 1'],
 110: ['b26_has_andarin_warhammer == 0'],
 144: ['has_backpack == 1 and pack_used() < pack_cap and b26_has_copper_key == 0',
       'weapons ? Sword == 0 and b26_weapons_total() < 2',
       'weapons ? Axe == 0 and b26_weapons_total() < 2',
       'weapons ? Spear == 0 and b26_weapons_total() < 2',
       'weapons ? Dagger == 0 and b26_weapons_total() < 2',
       'b26_has_bow == 0 and b26_weapons_total() < 2',
       'b26_took144_arrows == 0',
       'b26_took144_meals == 0 and pack_used() < pack_cap'],
 165: ['b26_has_tinderbox == 1',
       'b26_has_vinegar == 1',
       'b26_has_phosphor_bomb == 1',
       'b26_has_copper_key == 1',
       'b26_has_rope == 1',
       'b26_has_flute == 1',
       'b26_has_bor_brew == 1',
       'b26_has_bag_of_holding == 1',
       'b26_laumspur_potions > 0',
       'b26_ashexa_doses > 0',
       'LIST_COUNT(pack) > 0',
       'meals > 0'],
 167: ['has_backpack == 1 and pack_used() < pack_cap and b26_has_tinderbox == 0',
       'weapons ? Sword == 0 and b26_weapons_total() < 2',
       'weapons ? Axe == 0 and b26_weapons_total() < 2',
       'weapons ? Dagger == 0 and b26_weapons_total() < 2',
       'b26_has_bow == 0 and b26_weapons_total() < 2',
       'b26_took167_arrows == 0'],
 206: ['b26_ashexa_doses == 0 and pack_used() < pack_cap', 'b26_is_defender() == 1'],
 217: ['has_backpack == 1 and pack_used() < pack_cap and b26_has_bor_brew == 0'],
 238: ['b26_has_quiver == 0',
       'weapons ? Warhammer == 0 and b26_weapons_total() < 2',
       'weapons ? Quarterstaff == 0 and b26_weapons_total() < 2',
       'weapons ? Spear == 0 and b26_weapons_total() < 2',
       'weapons ? Axe == 0 and b26_weapons_total() < 2',
       'b26_has_bow == 0 and b26_weapons_total() < 2',
       'b26_took238_arrows == 0'],
 330: ['b26_has_korlinium_vest == 0',
       'has_backpack == 1 and pack_used() < pack_cap and b26_has_bag_of_holding == 0',
       'b26_has_sunderer == 0'],
 332: ['weapons ? Sword == 0 and b26_weapons_total() < 2', 'b26_took332_arrows == 0'],
 341: ['b26_has_andarin_warhammer == 0'],
 345: ['has_backpack == 1 and pack_used() < pack_cap and b26_has_phosphor_bomb == 0']}

GATED_COND = {(s, t): c for s, t, c in GATED_COND_ITEMS}
# Deterministic classifier precedence (first match wins):
# bow_held > win_rounds > sun_knight > guardian > defender >
# superior > rank<9 band > Magnara kai-weapon > portal (270
# Telegnosis leg or Bronze Disc) > plain GM > item residue.
CLASS_LEGS = {
    "bow": [(22, 256), (32, 259), (154, 211), (161, 102), (212, 19),
            (222, 146), (228, 164), (251, 164), (273, 304)],
    "outcome": sorted((s, t) for s in WINROUNDS
                      for t in (WIN_FAST[s], WIN_SLOW[s])),
    "sunknight": [(11, 34), (103, 34), (118, 341), (134, 344),
                  (170, 218), (194, 295), (221, 327), (258, 201)],
    "guardian": [(83, 155), (153, 115), (243, 337), (250, 216),
                 (267, 5), (289, 78)],
    "defender": [(68, 138), (83, 276), (206, 77), (319, 138)],
    "superior": [(69, 326), (182, 326), (277, 66)],
    "rankband_lt9": [(153, 309)],
    "kaiweapon_magnara": [(118, 299)],
    "portal": [(53, 21), (260, 21), (270, 53)],
    "item": [(51, 23), (95, 187), (250, 84), (295, 145)],
}
CLASS_COUNTS = {"plain": 56, "bow": 9, "outcome": 26, "sunknight": 8,
                "guardian": 6, "defender": 4, "item": 4,
                "superior": 3, "portal": 3, "rankband_lt9": 1,
                "kaiweapon_magnara": 1}
LOUD_EXPECT = {r"\*\*Took": (38, 11), r"\*\*Leave": (8, 7),
               r"\*\*Fired": (9, 8), r"\*\*Starved": (4, 4),
               r"\*\*Ate": (4, 4), r"\*\*Hunted": (4, 4),
               r"\*\*Lost": (65, 24), r"\*\*Paid": (0, 0),
               r"\*\*Used": (0, 0), r"\*\*Placed": (0, 0),
               r"\*\*Restored": (3, 3), r"\*\*Gained": (2, 2),
               r"\*\*Discarded": (1, 1), r"\*\*Recorded": (3, 3),
               r"\*\*Picked": (2, 2), r"not fired": (8, 8)}


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _source_dir():
    """Resolve B26 source XHTML dir via book.json (P1 method)."""
    try:
        cfg = json.loads(read_text(str(BOOK26 / "book.json")))
        materials = Path(os.environ.get("LONEWOLF_MATERIALS")
                         or BOOK26.parent / "Materials")
        src = materials / cfg["materials_dir"] / cfg["source_subdir"]
    except Exception:
        return None
    return src if src.is_dir() else None


def _strip_tags(html):
    html = html.replace("&nbsp;", " ")
    html = re.sub(r"<[^>]+>", " ", html)
    return re.sub(r"\s+", " ", html).strip()


def _maintext_html(src, sid):
    txt = read_text(str(src / f"sect{sid}.htm"))
    m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
    if not m:
        return ""
    start = m.end()
    ends = []
    for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                r"<footer>"):
        mm = re.search(pat, txt[start:], re.I)
        if mm:
            ends.append(start + mm.start())
    return txt[start:min(ends) if ends else len(txt)]


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 26 first (then enrich_p1..p5)")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    sblob = {sid: "\n".join(strip_ink_comment(ln) for ln in k.splitlines())
             for sid, k in tables.items()}
    rules = read_text(RULES) if RULES.exists() else ""
    rules_clean = "\n".join(strip_ink_comment(ln)
                            for ln in rules.splitlines())
    blob = "\n".join(sblob.values())
    raw_blob = "\n".join(tables.values())
    qa = _load_mod("b26_qa_config", BOOK26 / "qa_config.py")
    qacfg = qa.QA
    counts = todo_counts(FULL, CHUNKS)

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    DIVERT_RE = re.compile(r"->\s*sect(\d+)")

    def divs_of(sid):
        return [int(m.group(1)) for m in DIVERT_RE.finditer(sblob[sid])]

    def call_pos(sid):
        m = re.search(r"->\s*combat\w*\(", sblob[sid])
        return m.start() if m else -1

    def setter_census(frag):
        return sorted(s for s in tables if frag in sblob[s])

    def setter_ok(sid, frag):
        return (sblob[sid].count(frag) >= 1
                and 0 <= sblob[sid].find(frag) < call_pos(sid))

    # --- Source re-derivation (source scan wins) --------------------------
    src = _source_dir()
    chk(src is not None, "source XHTML dir missing (re-derivation needs Materials)")
    if src is not None:
        scombat = {}
        for path in src.glob("sect*.htm"):
            m = re.search(r"sect(\d+)\.htm$", path.name, re.I)
            if not m:
                continue
            sid0 = int(m.group(1))
            txt0 = read_text(str(path))
            for bm in re.finditer(r'<p class="combat"[^>]*>(.*?)</p>',
                                  txt0, re.S | re.I):
                plain = _strip_tags(bm.group(1))
                cs = re.search(r"COMBAT\s*SKILL[^0-9]*(\d+)", plain, re.I)
                en = re.search(r"ENDURANCE[^0-9]*(\d+)", plain, re.I)
                if cs and en:
                    scombat[sid0] = (int(cs.group(1)), int(en.group(1)))
        want_stats = {s: (v[1], v[2]) for s, v in COMBAT_TUPLES.items()}
        chk(scombat == want_stats,
            "source p.combat46 stats drift vs chunk tuples")
        rnt_pick, rnt_random, sedges = set(), set(), []
        smedia = {}
        for sid0 in range(1, 351):
            mt = _maintext_html(src, sid0)
            low = _strip_tags(mt).lower()
            if "pick a number" in low or "random number" in low:
                rnt_pick.add(sid0)
            if re.search(r"random\.htm", mt, re.I):
                rnt_random.add(sid0)
            tgts = [int(x) for x in re.findall(
                r'href="[^"]*sect(\d+)\.htm', mt, re.I)]
            sedges.extend((sid0, t) for t in tgts)
            # One placement per <figure> block (small figures repeat the
            # filename in the wrapping <a href> -- the img src is the
            # placement, P4 figure method).
            for fm0 in re.finditer(r"<figure[^>]*>(.*?)</figure>", mt,
                                   re.S | re.I):
                for fn0 in re.findall(
                        r'<img[^>]+src="[^"]*(ill\d+|small\d+)\.png"',
                        fm0.group(1), re.I):
                    smedia[fn0.lower() + ".png"] = \
                        smedia.get(fn0.lower() + ".png", 0) + 1
        chk(sorted(rnt_pick) == RNT_ALL, "source RNT pick-a-number set drift")
        chk(sorted(rnt_random) == RNT_ALL, "source RNT random.htm set drift")
        chk(len(sedges) == 582, f"source maintext edges {len(sedges)} (want 582)")
        sins = {t for _s, t in sedges}
        chk(sorted(set(range(1, 351)) - sins) == [1],
            "source indegree-0 drift (want [1])")
        souts = {s for s, _t in sedges}
        chk(sorted(set(range(1, 351)) - souts) == NOEDGE_TERMS,
            "source terminals drift")
        chk(not [t for _s, t in sedges if not 1 <= t <= 350],
            "source unresolved targets present")
        chk(not [(s, t) for s, t in sedges if s == t], "source self-loops")
        sadj = {}
        for s0, t0 in sedges:
            sadj.setdefault(s0, []).append(t0)
        sseen, sstack = {1}, [1]
        while sstack:
            u = sstack.pop()
            for v in sadj.get(u, []):
                if v not in sseen:
                    sseen.add(v)
                    sstack.append(v)
        chk(len(sseen) == 350, f"source BFS {len(sseen)}/350 (want 350)")
        fn_sects = []
        for sid0 in range(1, 351):
            txt0 = read_text(str(src / f"sect{sid0}.htm"))
            fm = re.search(r'<section id="footnotes"[^>]*>(.*?)</section>',
                           txt0, re.S | re.I)
            if fm and _strip_tags(fm.group(1)):
                fn_sects.append(sid0)
        chk(fn_sects == [25, 318], f"source footnote sects {fn_sects} (want [25,318])")
    else:
        smedia = {}

    # --- Structure (generated chunks) -------------------------------------
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    pairs = [(s, int(m.group(1))) for s in tables
             for m in DIVERT_RE.finditer(sblob[s])]
    chk(len(pairs) == 582 and len(set(pairs)) == 582,
        f"diverts occ/distinct {len(pairs)}/{len(set(pairs))} (want 582/582)")
    inbound = {t for _s, t in pairs}
    chk(sorted(set(tables) - inbound) == [1], "orphans raw != [1]")
    noedge = sorted(s for s in tables if not divs_of(s))
    chk(noedge == NOEDGE_TERMS, f"no-edge terminals {noedge} (want {NOEDGE_TERMS})")
    cadj = {s: divs_of(s) for s in tables}
    cseen, cstack = {1}, [1]
    while cstack:
        u = cstack.pop()
        for v in cadj.get(u, []):
            if v not in cseen:
                cseen.add(v)
                cstack.append(v)
    chk(len(cseen) == 350, f"chunk BFS {len(cseen)}/350 (want 350)")
    for sid in qacfg["readability_focus"]:
        chk(tables[sid].count("// P2: split long") >= 1,
            f"sect{sid} P2 split marker missing")
    chk(sum(counts.values()) == 0, f"TODO total {dict(counts)} (want 0)")
    # Marker form only: four historical P2 FP comments legitimately
    # contain the word TODO in prose ("immunity TODO above stays
    # P5-owned", consumed at P5); qa_full/todo_counts gate on the
    # // TODO( marker, already asserted 0 above.
    chk("// TODO(" not in raw_blob,
        "raw chunk text contains a // TODO( marker (want 0)")
    chk("TODO" not in rules, "rules.ink contains TODO (want 0)")
    for s in DEATH_TERMS:
        chk("game_over" in sblob[s] and not divs_of(s)
            and not any(ln.strip().startswith("+")
                        for ln in sblob[s].splitlines()),
            f"sect{s} death-terminal form drift (want choice-free game_over)")
    chk("-> END" in sblob[350] and not divs_of(350)
        and not any(ln.strip().startswith("+")
                    for ln in sblob[350].splitlines()),
        "sect350 victory-terminal form drift (want choice-free -> END)")

    # --- Combat46 + setters ----------------------------------------------
    chk(sorted(COMBAT_TUPLES) == qacfg["expected_combat_list"],
        "combat tuple census drift vs qa_config list")
    for sid, (name, cs, en, allow, evr, immune) in sorted(COMBAT_TUPLES.items()):
        chk(f'-> combat("{name}", {cs}, {en}, {allow}, {evr}, {immune})' in sblob[sid],
            f"sect{sid} combat tuple drift ({name} {cs}/{en} allow={allow} ev={evr} immune={immune})")
    chk(blob.count("-> combat(") == 46, "plain combat() caller count != 46")
    for variant in ("combat_temp(", "combat_capped(", "combat_win_branch(",
                    "combat_rnt_trap(", "combat_surprise(", "combat_threshold("):
        chk(variant not in blob, f"{variant} caller present (want 0: lean clone)")
    for sid, (_n, _cs, _en, allow, evr, _im) in sorted(COMBAT_TUPLES.items()):
        if sid in EVADE_AFTER:
            want = (1, EVADE_AFTER[sid])
        elif sid in EVADE_ANYTIME:
            want = (1, 0)
        else:
            want = (0, 0)
        chk((allow, evr) == want, f"sect{sid} evade tuple drift (want {want})")
    for sid in CANNOT_EVADE:
        chk(COMBAT_TUPLES[sid][3] == 0, f"sect{sid} cannot-evade allow drift")
    chk(setter_census('combat_result == "evaded"') == [27, 136, 299],
        "evaded-branch census drift (want anytime Tomb x2 + sect136)")
    chk(sblob[136].count('combat_result == "evaded"') == 1,
        "sect136 evaded branch != 1x")
    immune_sids = sorted(s for s in COMBAT_TUPLES if COMBAT_TUPLES[s][5] == 1)
    chk(immune_sids == sorted(F1_IMMUNE + F3_IMMUNE),
        f"immune_mb=1 census drift {immune_sids} (want F1 x11 + F3 x6 = 17)")
    for sid in F3_IMMUNE:
        chk(sblob[sid].count("~ b26_kai_immune = 1") == 1
            and setter_ok(sid, "~ b26_kai_immune = 1"),
            f"sect{sid} kai_immune setter drift (F3)")
    chk(setter_census("~ b26_kai_immune = 1") == F3_IMMUNE,
        "kai_immune census drift (want F3 x6)")
    for sid in F1_IMMUNE:
        chk("~ b26_kai_immune = 1" not in sblob[sid],
            f"sect{sid} kai_immune setter present (want 0: F1 arg-only)")
    for sid in FP_IMMUNE:
        chk("-> combat(" not in sblob[sid]
            and "~ b26_kai_immune = 1" not in sblob[sid],
            f"sect{sid} FP immunity drift (want no combat, no setter)")
    chk(setter_census("~ b26_no_psychic = 1") == TOMB_NOPSYCHIC,
        "no_psychic census drift (want Tomb x2)")
    for sid in TOMB_NOPSYCHIC:
        chk(setter_ok(sid, "~ b26_no_psychic = 1")
            and COMBAT_TUPLES[sid][5] == 0,
            f"sect{sid} no_psychic setter/arg drift (setter before call, immune_mb=0)")
    got_ign = {}
    for sid in tables:
        vs = [int(x) for x in re.findall(
            r"b26_ignore_eloss_rounds\s*=\s*(\d+)", sblob[sid])]
        if vs:
            got_ign[sid] = vs
    chk(got_ign == {146: [2], 215: [2]},
        f"ignore_eloss_rounds census drift {got_ign} (want invuln-first-2 x2)")
    for sid in INVULN2:
        chk(setter_ok(sid, "~ b26_ignore_eloss_rounds = 2"),
            f"sect{sid} ignore_eloss setter not before call")
    got_csmod = {}
    for sid in tables:
        vs = [int(x) for x in re.findall(
            r"b26_combat_cs_mod\s*=\s*(-?\d+)", sblob[sid])]
        if vs:
            got_csmod[sid] = vs
    chk(got_csmod == {109: [5]}, f"combat_cs_mod census drift {got_csmod} (want ally sect109 +5)")
    chk(setter_ok(109, "~ b26_combat_cs_mod = 5"), "sect109 cs_mod setter not before call")
    for frag in ("~ b26_eloss_half = 1", "~ b26_force_unarmed = 1",
                 "~ b26_ignore_rounds =", "~ b26_psychic_double = 1",
                 "~ b26_unarmed_rounds =", "~ b26_survive_rounds =",
                 "~ b26_lloss_reduce =", "~ b26_lloss_double_rounds =",
                 "~ b26_allbutkai_immune = 1", "b26_cs_mod_value"):
        chk(setter_census(frag) == [], f"inert setter {frag} present (want 0: lean clone)")
    got_deltas = {}
    for sid in tables:
        vs = [int(x) for x in re.findall(
            r"b26_kai_named_delta\s*=\s*(-?\d+)", sblob[sid])]
        if vs:
            got_deltas[sid] = [int(x) for x in vs]
    chk(got_deltas == {33: [1], 50: [3], 282: [3], 299: [3], 340: [3]},
        f"kai_named_delta census drift {got_deltas}")
    chk(setter_census('{ b26_kai_weapon == "Magnara":') == MAGNARA_SECTS,
        "Magnara block census drift (want x4 incl sect299 ruling)")
    chk(setter_census('{ b26_kai_weapon == "Raumas":') == RAUMAS_SECTS,
        "Raumas block census drift (want sect33)")
    for sid in MAGNARA_SECTS:
        chk(setter_ok(sid, "~ b26_kai_named_delta = 3"),
            f"sect{sid} Magnara +3 setter not before call")
    chk(setter_ok(33, "~ b26_kai_named_delta = 1"), "sect33 Raumas +1 setter not before call")
    _capped = rules_clean.find("~ capped_foe_end = 0")
    _entry = rules_clean[_capped:rules_clean.find("~ temp foe_end = eend")] if _capped >= 0 else ""
    chk("~ b26_kai_surge = 0" in _entry
        and "{ b26_has_gm(KaiSurge) == 1:" in _entry
        and _entry.find("~ b26_kai_surge = 0") < _entry.find("{ b26_has_gm(KaiSurge) == 1:")
        and "b26_kai_named_delta = 0" not in _entry,
        "combat entry surge-reset / named-delta sect-setter drift (R3)")
    for wname in ("Spawnsmite", "Alema", "Sunstrike", "Kaistar",
                  "Valiance", "Ulnarias", "Firefall", "Illuminatus"):
        chk(blob.count('b26_kai_weapon == "%s"' % wname) == 0,
            f"{wname} chunk trigger present (want 0: rules reader/wizard only)")
    chk(setter_census("~ b26_underground = 1") == [318]
        and sblob[318].count("~ b26_underground = 1") == 1,
        "underground setter census drift (want sect318 only)")
    for sid, n in sorted(WINROUNDS.items()):
        chk(f"b26_win_rounds <= {n}" in sblob[sid]
            and f"b26_win_rounds >= {n + 1}" in sblob[sid]
            and divs_of(sid) == [WIN_FAST[sid], WIN_SLOW[sid]],
            f"sect{sid} win-rounds partition drift (want <={n}->{WIN_FAST[sid]} / >={n + 1}->{WIN_SLOW[sid]})")
    chk(divs_of(316) == [255, 271], "sect316 win-rounds routing drift")

    # --- RNT68 ---------------------------------------------------------------
    roll_sects = sorted(s for s in tables if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL and roll_sects == qacfg["expected_rnt_list"],
        "roll_rnt census drift (want RNT68 == expected_rnt_list)")
    for sid, (conds, divs) in sorted(RNT_BANDS.items()):
        got_conds = re.findall(
            r"(?:roll|pick|tot)\d*\s*(<=|>=|>|<|==)\s*(\d+)", sblob[sid])
        chk(got_conds == conds and divs_of(sid) == divs,
            f"sect{sid} RNT band drift conds={got_conds} divs={divs_of(sid)} (want {conds} {divs})")
    for sid, mods in sorted(RNT_MODS.items()):
        got_mods = []
        for ln in sblob[sid].splitlines():
            m = re.match(r"\s*~ ((?:roll|pick|tot)\d*\s*=\s*(?:roll|pick|tot)\d*\s*(?:[+-].*))$",
                         ln)
            if m:
                got_mods.append(m.group(1))
        chk(got_mods == mods, f"sect{sid} RNT mod lines drift {got_mods} (want {mods})")
    for sid in (184, 268):
        chk(f"~ roll{sid} = roll{sid} + (b26_rank_level - 7)" in sblob[sid]
            and "{ b26_rank_level > 7:" in sblob[sid],
            f"sect{sid} rank-mod drift (roll + (rank_level - 7), guard rank>7)")
    chk("{ lw_end >= 20:" in sblob[15] and "~ roll = roll - 1" in sblob[15],
        "sect15 END-mod drift (END>=20 -1)")
    chk("{ lw_end <= 20:" in sblob[38] and "{ lw_end >= 30:" in sblob[38]
        and "~ roll = roll - 1" in sblob[38] and "~ roll = roll + 1" in sblob[38],
        "sect38 END-mod drift (END<=20 -1 / END>=30 +1)")
    chk("{ b26_has_gm(GrandHuntmastery) == 1:" in sblob[166]
        and "~ roll166 = roll166 + 2" in sblob[166],
        "sect166 GH-mod drift (+2 reaches the <=9 top band)")
    chk(sblob[155].count("~ roll155 = roll155 + 2") == 1,
        "sect155 Assimilance unconditional +2 drift")
    for sid in (164, 259):
        chk(f"~ roll{sid} = roll{sid} + 5" in sblob[sid]
            and "{ b26_gwm_bow() == 1 and b26_has_bow == 1:" in sblob[sid],
            f"sect{sid} GWM-Bow +5 mod drift")
    chk("{ b26_has_gm(Elementalism) == 1 or b26_has_gm(GrandHuntmastery) == 1:" in sblob[265]
        and "~ roll265 = roll265 + 1" in sblob[265],
        "sect265 either-or +1 mod drift (single, no stacking)")
    for sid in (48, 158, 262):
        chk("(roll == 1 or roll == 3 or roll == 5 or roll == 7 or roll == 9)" in sblob[sid],
            f"sect{sid} parity band drift (single continuation)")
    chk("~ temp loss44 = roll" in sblob[44] and "{ loss44 == 0:" in sblob[44]
        and "~ loss44 = 10" in sblob[44]
        and "~ lw_end = lw_end - loss44" in sblob[44] and divs_of(44) == [336],
        "sect44 picked-number loss drift (0=10, ->336)")

    # --- END losses / restores / meals / Gold / potions ----------------------
    got_losses = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(
            r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", sblob[sid])]
        if ll:
            got_losses[sid] = ll
    chk(got_losses == END_LOSSES,
        f"digit END-loss dict drift (got {len(got_losses)} sids/"
        f"{sum(len(v) for v in got_losses.values())} occ, want 50/53)")
    chk(got_losses.get(74) == [2], "sect74 Curing -2 loss drift")
    chk(sblob[74].count("~ b26_curing_tick(0)") == 1
        and 0 <= sblob[74].find("lw_end = lw_end - 2") < sblob[74].find("~ b26_curing_tick(0)"),
        "sect74 Curing tick not after -2 cost (R3 cost-then-tick drift)")
    chk("{ crystal_ok == 1:" in sblob[1]
        and 0 <= sblob[1].find("~ temp crystal_ok = 0") < sblob[1].find("~ b26_has_sun_crystal = 1"),
        "sect1 Sun-crystal record guard drift (R3)")
    chk(tables[109].count("// P2: split long") == 1 and "- (cont1090)" in tables[109],
        "sect109 readability split drift (R3)")
    chk(rules.count("// R3: cap revert only") == 1
        and raw_blob.count("// R3: cap revert only") == 3,
        "Bag-loss over-capacity ruling comment drift (R3)")
    for sid in (125, 199, 239, 317):
        chk(sid in got_losses and "check_death()" in sblob[sid],
            f"sect{sid} survived-if loss route drift (want coded loss+check_death)")
    for sid in (8, 24, 25, 31, 89, 91, 93, 111, 183, 196, 234, 293, 342):
        lp = sblob[sid].find("lw_end = lw_end -")
        chk(0 <= lp < call_pos(sid),
            f"sect{sid} combat-adjacent loss not before combat call")
    got_restores = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(
            r"lw_end\s*=\s*lw_end\s*\+\s*(\d+)", sblob[sid])]
        if ll:
            got_restores[sid] = ll
    chk(got_restores == {}, f"digit END-restore dict drift {got_restores} (want {{}})")
    for sid, n in sorted(CAPPED_RESTORES.items()):
        chk(f"~ temp rh{sid} = lw_end + {n}" in sblob[sid]
            and f"~ rh{sid} = lw_end_max" in sblob[sid],
            f"sect{sid} capped restore +{n} drift")
    chk(setter_census("~ lw_end = lw_end_max") == [],
        "restore-to-original sect census drift (want [])")
    chk(sblob[315].find("rh315") < sblob[315].find("b26_require_meal()"),
        "sect315 restore-before-meal order drift (source prose order)")
    for sid in MEAL_GH:
        chk(sblob[sid].count("= b26_require_meal()") == 1,
            f"sect{sid} forced-meal call != 1x")
        chk("**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" in sblob[sid],
            f"sect{sid} hunted loud print drift")
        chk("**Ate 1 Meal." in sblob[sid], f"sect{sid} ate loud print drift")
        chk("**Starved" in sblob[sid], f"sect{sid} starved loud print drift")
        chk("b26_require_meal_forced" not in sblob[sid],
            f"sect{sid} forced-variant present (want GH-exempt form only)")
    chk("b26_require_meal_forced" not in blob
        and "b26_require_meal_forced" not in rules_clean,
        "require_meal_forced present anywhere (want 0: no no-exemption meal in B26)")
    for sid in (73, 144):
        chk(sblob[sid].count("add_meals_partial(2)") == 1,
            f"sect{sid} meal gain +2 drift")
    chk(sblob[73].count("~ b26_laumspur_potions = b26_laumspur_potions + 2") == 1,
        "sect73 Laumspur gain +2 doses drift")
    for sid in (77, 206):
        chk(sblob[sid].count("~ b26_ashexa_doses = 2") == 1,
            f"sect{sid} Ashexa dose setter drift (want =2)")
    for fnname in ("b26_drink_laumspur_potion", "b26_drink_ashexa_with_laumspur",
                   "b26_drink_ashexa"):
        chk(rules_clean.count("function %s()" % fnname) == 1,
            f"rules drink helper {fnname} def drift (want x1)")
        chk(fnname not in blob, f"chunk caller for {fnname} present (want 0)")
    chk(rules_clean.count("-> b26_offer_laumspur ->") == 1
        and "=== b26_offer_laumspur ===" in rules_clean,
        "rules offer-laumspur tunnel drift (want knot + x1 divert)")
    _offer = rules_clean[rules_clean.find("=== b26_offer_laumspur ==="):rules_clean.find("=== combat(")]
    chk(_offer.count("b26_drink_ashexa_with_laumspur()") == 1
        and _offer.count("b26_drink_ashexa()") == 1
        and _offer.count("b26_drink_laumspur_potion()") == 1
        and "[Drink Ashexa with Laumspur.]" in _offer
        and "[Drink Ashexa.]" in _offer
        and "[Keep potions.]" in _offer,
        "offer tunnel Ashexa wiring drift (want with/alone/keep choices x1ea, R1)")
    for pat in ("b26_gain_gold(", "b26_pay_gold(", "add_gold("):
        chk(pat not in blob, f"sect GC caller {pat} present (want 0: creation pouch only)")
    chk(rules_clean.count("function b26_gain_gold(n)") == 1
        and rules_clean.count("function b26_pay_gold(n)") == 1,
        "rules gold helper defs drift (want x1ea, 0 sect callers)")

    # --- Danger / notice / gated121 -------------------------------------------
    CG = re.compile(r"\+\s*\{([^}]*)\}\s*\[([^\]]*)\].*?->\s*sect(\d+)")
    CC = re.compile(r"\+\s*\{([^}]*)\}\s*\[([^\]]*)\]")
    UC = re.compile(r"^\+\s*\[([^\]]*)\].*?->\s*sect(\d+)")
    got_cond, all_choices, labels, gated_legs = {}, {}, [], []
    for sid, k in tables.items():
        all_choices[sid] = []
        pending = None
        for ln in k.splitlines():
            line = strip_ink_comment(ln)
            m = CG.search(line)
            if m:
                got_cond[(sid, int(m.group(3)))] = m.group(1).strip()
                gated_legs.append(((sid, int(m.group(3))), m.group(1).strip()))
                all_choices[sid].append((m.group(1).strip(), int(m.group(3))))
                labels.append(m.group(2))
                pending = None
                continue
            cm = CC.search(line)
            if cm:
                pending = (cm.group(1), 0, cm.group(2))
                continue
            if re.fullmatch(r"-(\s*\(.*\))?\s*", line.strip()):
                # R5/tunnel-sweep (book26): gather ends the weave, so a
                # pending trailing "->" expectation expires here (formerly
                # cleared by the exit branch's bare ->-> line, now removed
                # in p2 templates so branches fall through their gather).
                # A sect divert after the gather is plain continuation,
                # not a gated leg of the last choice (sect41 lose-exit ->
                # sect190 was misread as a gated leg without this reset).
                pending = None
                continue
            if pending is not None:
                pending = (pending[0], pending[1] + 1, pending[2])
                dm = DIVERT_RE.search(line)
                if dm and pending[1] <= 3:
                    got_cond[(sid, int(dm.group(1)))] = pending[0].strip()
                    gated_legs.append(((sid, int(dm.group(1))), pending[0].strip()))
                    all_choices[sid].append((pending[0].strip(), int(dm.group(1))))
                    labels.append(pending[2])
                    pending = None
                    continue
                if pending[1] > 3:
                    pending = None
                continue
            um = UC.search(line.strip()) if line.strip().startswith("+") else None
            if um:
                all_choices[sid].append((None, int(um.group(2))))
                labels.append(um.group(1))
    chk(len(GATED_COND) == 121, "GATED_COND table != 121 (internal census bug)")
    chk(got_cond == GATED_COND, "generated gated121 cond dict drift vs GATED_COND")
    chk(len(gated_legs) == 121 and len({k for k, _c in gated_legs}) == 121,
        "gated121 census duplicate (sect,target) legs (want 121 unique keys, R1)")

    def classify(leg, cond):
        if "b26_bow_held()" in cond:
            return "bow"
        if "b26_win_rounds" in cond:
            return "outcome"
        if "b26_is_sun_knight()" in cond:
            return "sunknight"
        if "b26_is_guardian()" in cond:
            return "guardian"
        if "b26_is_defender()" in cond:
            return "defender"
        if "b26_is_superior()" in cond:
            return "superior"
        if "b26_rank_level < 9" in cond:
            return "rankband_lt9"
        if 'b26_kai_weapon == "Magnara"' in cond:
            return "kaiweapon_magnara"
        if leg == (270, 53) or "b26_has_bronze_disc" in cond:
            return "portal"
        if "b26_has_gm(" in cond:
            return "plain"
        return "item"

    cls = {}
    for leg, cond in got_cond.items():
        cls.setdefault(classify(leg, cond), []).append(leg)
    chk({k: len(v) for k, v in cls.items()} == CLASS_COUNTS,
        f"gated category census drift {{k: len(v) for k, v in cls.items()}} (want {CLASS_COUNTS})")
    for cname, legs in sorted(CLASS_LEGS.items()):
        chk(sorted(cls.get(cname, [])) == sorted(legs),
            f"{cname} leg census drift (want {sorted(legs)})")
    plain_want = set(GATED_COND) - {leg for legs in CLASS_LEGS.values()
                                    for leg in legs}
    chk(sorted(cls.get("plain", [])) == sorted(plain_want) and len(plain_want) == 56,
        "plain leg census drift (want x56 residual)")
    gated_terms = sorted(leg for leg in got_cond if leg[1] in NOEDGE_TERMS)
    chk(gated_terms == [(316, 271)],
        f"gated legs into terminals {gated_terms} (want [(316,271)] outcome only)")
    fully_gated = sorted(s for s, ch in all_choices.items()
                         if ch and all(c is not None for c, _t in ch))
    chk(fully_gated == sorted(WINROUNDS),
        f"fully-gated knots {fully_gated} (want win-rounds x13)")
    chk(blob.count("(Danger!)") == 0, "danger suffix census drift (want 0)")
    for s0, t0 in ((28, 149), (36, 104), (193, 249), (265, 329), (60, 350)):
        chk(any(ln.strip() == f"-> sect{t0}" for ln in sblob[s0].splitlines()),
            f"sect{s0}->{t0} forced branch drift (want bare forced divert)")
    inv = {}
    for s0, t0 in pairs:
        inv.setdefault(t0, []).append(s0)
    chk(inv.get(104) == [36] and inv.get(149) == [28] and inv.get(249) == [193]
        and inv.get(329) == [265] and inv.get(271) == [316]
        and inv.get(350) == [60],
        "terminal inbound census drift (want forced x4 + 60/350 + gated 316/271)")
    for sid, want in sorted(TUNNEL_CC.items()):
        got_t = []
        for ln in sblob[sid].splitlines():
            mm = CC.search(ln)
            if mm:
                got_t.append(mm.group(1).strip())
        chk(got_t == want, f"sect{sid} tunnel/all CC conds drift (want {want})")
    for _s, _t in ((270, 260), (53, 281), (260, 90), (118, 2)):
        chk(any(c is None and t == _t for c, t in all_choices[_s]),
            f"sect{_s} complement leg gated (want open ->{_t})")
    chk(all(any(c is None for c, _t in all_choices[s])
            for s in tables
            if s not in WINROUNDS and any(c is not None for c, _t in all_choices[s])),
        "a non-win-rounds gated knot has no open complement leg (want >=1 open ea)")

    # --- P5 gate lock (enrich_p5 LEGS) -----------------------------------------
    _p5mod = _load_mod("b26_enrich_p5", HERE / "enrich_p5.py")
    chk(len(_p5mod.LEGS) == 1, "enrich_p5 LEGS != 1 (internal census bug)")
    for _sid, _old, _gate in _p5mod.LEGS:
        _dest = int(re.search(r"-> sect(\d+)", _old).group(1))
        chk(got_cond.get((_sid, _dest)) == _gate,
            f"sect{_sid} P5 gate cond drift for ->{_dest} (want {_gate!r})")
        _lab = re.search(r"\[([^\]]*)\]", _old).group(1)
        if _lab == "Use it.":
            _lab = "Use your Kai Weapon Magnara."  # R1 P5 rename (sect118)
        chk(f"[{_lab}]" in sblob.get(_sid, ""),
            f"sect{_sid} P5 label missing {_lab!r}")

    # --- Bow ----------------------------------------------------------------------
    chk(setter_census("b26_use_arrow()") == BOW_SPEND1,
        "b26_use_arrow caller census drift (want spend-1 x7)")
    chk(all(sblob[s].count("b26_use_arrow()") == 1 for s in BOW_SPEND1),
        "b26_use_arrow per-sect count drift (want x1ea)")
    chk(setter_census("b26_use_two_arrows()") == [146]
        and sblob[146].count("b26_use_two_arrows()") == 1,
        "b26_use_two_arrows census drift (want sect146 x1)")
    chk(setter_census("b26_bow_held()") == [22, 32, 154, 161, 212, 222, 228, 251, 273],
        "bow-gate sect census drift (want x9: 5 pure + BOW2 + 3 compound)")
    bow_gate1 = "b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 1"
    for leg in BOW_PURE:
        chk(got_cond.get(leg) == bow_gate1, f"pure bow gate {leg} drift")
    chk(got_cond.get(BOW2_LEG) == bow_gate1.replace(">= 1", ">= 2"),
        "sect222 BOW2 gate drift (want arrows >= 2)")
    for leg in BOW_COMPOUND:
        chk(got_cond.get(leg) == bow_gate1 + " and b26_has_gm(MagiMagic) == 1 and b26_is_guardian() == 1",
            f"compound bow gate {leg} drift (strict + Magi + Guardian)")
    chk(got_cond.get(BOW_HELD243)
        == "b26_has_bow == 1 and b26_has_gm(MagiMagic) == 1 and b26_is_guardian() == 1",
        "sect243 held-compound gate drift")
    chk("b26_use_arrow" not in sblob[243] and "b26_use_arrow" not in sblob[337],
        "sect243/337 held-arrow spend present (want 0: no shot loosed)")
    for sid in (164, 259):
        chk(0 <= sblob[sid].find("b26_use_arrow()") < sblob[sid].find("roll_rnt()"),
            f"sect{sid} spend-before-roll order drift")
    chk(0 <= sblob[146].find("b26_use_two_arrows()")
        < sblob[146].find("~ b26_ignore_eloss_rounds = 2")
        < call_pos(146),
        "sect146 spend<setter<call order drift")
    chk("**Fired 2 Arrows." in sblob[146]
        and "only 1 held; second shot unfired" in sblob[146],
        "sect146 two-arrow loud variants drift")
    chk("gear_confiscated" not in blob and "gear_confiscated" not in rules_clean,
        "gear-confiscated term present (want 0: no confiscation in B26)")

    # --- Loud census ----------------------------------------------------------------
    for pat, (occ, nsids) in LOUD_EXPECT.items():
        got_occ = sum(len(re.findall(pat, sblob[s])) for s in tables)
        got_sids = sum(1 for s in tables if re.search(pat, sblob[s]))
        chk((got_occ, got_sids) == (occ, nsids),
            f"loud census {pat} {got_occ}/{got_sids} (want {occ}/{nsids})")

    # --- Rules: wizard / VAR / reset ------------------------------------------------
    chk(any(ln.startswith("LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship") for ln in rules.splitlines()),
        "GrandMaster LIST order drift (16 tokens)")
    chk(any(ln.startswith("LIST B26GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow") for ln in rules.splitlines()),
        "B26GWM LIST drift (10 tokens)")
    for c in range(6):
        chk(len(re.findall(r"~ b26_disc_quota = %d(?!\d)" % (5 + c), rules_clean)) == 1,
            f"disc_quota={5+c} setter drift (want x1, completions={c})")
        chk(len(re.findall(r"~ b26_gwm_quota = %d(?!\d)" % (1 + c), rules_clean)) == 1,
            f"gwm_quota={1+c} setter drift (want x1)")
        chk(len(re.findall(r"~ b26_rank_level = %d(?!\d)" % (5 + c), rules_clean)) == 1,
            f"rank_level={5+c} setter drift (want x1)")
        chk(len(re.findall(r"~ b26_wiz_completions = %d(?!\d)" % c, rules_clean)) == 1,
            f"wiz_completions={c} setter drift (want x1)")
    chk(len(re.findall(r"~ b26_disc_quota = 11(?!\d)", rules_clean)) == 0
        and len(re.findall(r"~ b26_rank_level = 11(?!\d)", rules_clean)) == 0,
        "quota/rank overshoot present (want max disc10/rank10)")
    for frag, want in [("roll_rnt() + 25", 2), ("roll_rnt() + 30", 2),
                       ("roll_rnt() + 20", 3), ("~ pack_cap = 10", 2),
                       ("~ b26_arrows = 6", 2), ("kit_picks >= 5", 1),
                       ("choose 5 items, only two of which may be Weapons", 1)]:
        chk(rules_clean.count(frag) == want,
            f"rules fragment {frag!r} count {rules_clean.count(frag)} (want {want})")
    _vet = rules_clean[rules_clean.find("=== veteran_character ==="):rules_clean.find("=== new_character_new ===")]
    chk("kit_picks" not in _vet and "armoury_pick" not in _vet and "kai_gen" not in _vet,
        "veteran slice contains kit repick/generate (want none)")
    chk("~ veteran_mode = 1" in _vet
        and len(re.findall(r"~ b26_rank_level = 10(?!\d)", _vet)) == 1,
        "veteran Sun Knight entry drift (mode + rank10 x1)")
    _new_slice = rules_clean[rules_clean.find("=== new_character_new ==="):]
    for lab in ["[Axe (Weapons)]", "[Sword (Weapons)]", "[Quiver",
                "[Flute (Backpack)]", "[Dagger (Weapons)]", "[Bow (Weapons)]",
                "[2 Meals", "[Rope (Backpack)]", "[Laumspur",
                "[Broadsword (Weapons)]"]:
        chk(lab in _new_slice, f"kit label {lab!r} missing in new_character_new")
    chk("[Lute" not in _new_slice and "~ b26_has_lute = 1" not in rules_clean,
        "Lute kit residue present (want 0: equipmnt Flute IN, Lute OUT)")
    chk(rules_clean.count("~ b26_has_flute = 1") == 2,
        "flute kit setter drift (want x2: new + vet pack pages)")
    chk(re.findall(r"\[Back[^\]]*\][^\n]*->\s*(\w+)", rules_clean) == BACK_TARGETS,
        "wizard Back-chain targets drift (want x27 in order)")
    nvar = len(re.findall(r"^VAR ", rules, re.M))
    nb26 = len(re.findall(r"^VAR b26_", rules, re.M))
    nb26has = len(re.findall(r"^VAR b26_has_", rules, re.M))
    chk((nvar, nb26, nb26has) == (92, 90, 16),
        f"VAR census {nvar}/{nb26}/{nb26has} (want 92/90/16)")
    _has_set = set(re.findall(r"^VAR (b26_has_\w+)", rules, re.M))
    chk(_has_set == {"b26_has_bow", "b26_has_quiver"} | set(PACK_TOGGLES8)
        | {"b26_has_sun_crystal", "b26_has_bronze_disc",
           "b26_has_korlinium_vest", "b26_has_sunderer",
           "b26_has_andarin_warhammer", "b26_has_bloodstone"},
        f"b26_has_* VAR set drift {_has_set} (want bow/quiver+pack8+special6; no disc mirrors)")
    _p3mod = _load_mod("b26_enrich_p3", HERE / "enrich_p3.py")
    chk(len(_p3mod.IMP_VARS) == 16
        and all(rules_clean.count("~ %s =" % v) == 3 for v in _p3mod.IMP_VARS),
        "imp_* flags-only sync census drift (want x16 vars, assignments x3ea)")
    chk(all(v not in blob for v in _p3mod.IMP_VARS),
        "imp flag reader present in chunks (want 0 sect readers)")
    _rg = rules_clean[rules_clean.find("=== function b26_reset_gear()"):rules_clean.find("=== function b26_wiz_weapons_total()")]
    _declared = sorted(set(re.findall(
        r"^VAR (b26_\w+|grand_master|retained)\b", rules, re.M)))
    chk(len(_declared) == 92, f"anchored VAR declared unique {len(_declared)} (want 92)")
    for v in _declared:
        chk(("~ %s =" % v) in _rg, f"VAR {v} not reset in reset_gear+wiz_reset+sync union")
    def _fn_slice(fname, src=None):
        src = rules_clean if src is None else src
        _i = src.find("=== function %s" % fname)
        _j = src.find("\n===", _i + 10) if _i >= 0 else -1
        return src[_i:_j] if _i >= 0 else ""
    _clr = _fn_slice("b26_clear_combat_flags()")
    for frag in ("~ b26_kai_immune = 0", "~ b26_no_psychic = 0",
                 "~ b26_kai_named_delta = 0", "~ b26_combat_cs_mod = 0",
                 "~ b26_ignore_eloss_rounds = 0", "~ b26_kai_surge = 0",
                 "~ b26_kai_bonus = 8", "~ b26_kai_cost = 1"):
        chk(frag in _clr, f"clear_combat_flags missing {frag}")
    chk("~ b26_win_rounds = 0" not in _clr and "~ b26_underground = 0" not in _clr,
        "clear_combat_flags clears standing win_rounds/underground (want neither)")
    _eff = _fn_slice("b26_effective_cs(immune_mb)")
    for frag in ("~ cs = cs + b26_bonus_vest()",
                 "~ cs = cs + b26_combat_cs_mod",
                 "5 + b26_kai_named_delta",
                 'b26_kai_weapon == "Illuminatus" and b26_underground == 1',
                 "~ kai_term = kai_term + 2", "alt_term > kai_term",
                 "~ cs = cs + alt_term", "~ cs = cs + kai_term"):
        chk(_eff.count(frag) == 1, f"effective_cs frag {frag!r} count {_eff.count(frag)} (want x1)")
    for fnname in ("b26_gwm_bow()", "b26_gwm_with_kai_type()",
                   "b26_bonus_weaponmastery()",
                   "b26_gwm_has_melee()", "b26_bonus_alt_weapon()",
                   "b26_bonus_vest()", "b26_bow_held()",
                   "b26_use_arrow()", "b26_use_two_arrows()"):
        chk(rules_clean.count("function " + fnname) == 1,
            f"rules helper {fnname} def drift (want x1)")
    _alt = _fn_slice("b26_bonus_alt_weapon()")
    chk("b26_has_sunderer == 1" in _alt and "b26_has_andarin_warhammer == 1" in _alt,
        "alt-weapon reader drift (want Sunderer + Andarin Warhammer)")
    _meal_fn = _fn_slice("b26_require_meal()")
    chk("{ lw_dead == 1:" in _meal_fn and "~ b26_last_starve = 3" in _meal_fn
        and "~ meals = meals - 1" in _meal_fn,
        "require_meal helper frags drift (dead guard/starve3/eat1)")
    chk(rules_clean.count("~ gold = 50") == 2
        and rules_clean.count("{ gold > 50:") == 2
        and rules_clean.count("{ gold < 0:") == 2,
        "GC cap50/floor0 helper frags drift (gain+pay x2ea)")
    # R2 locks (parent-verified): psychic numeric frags, Deliverance,
    # GWM/alt return-5 slices, Bone Sword GWM legs, Ashexa rank guard,
    # dead-helper absence, pouch VAR absence, completions shrink
    # guards, Bag-revert/reset order, p4 bow-helper body, R2 labels.
    chk(rules_clean.count("~ base = 4") == 2 and rules_clean.count("~ base = 2") == 1,
        "psychic bonus base frags drift (want 4x2/2x1)")
    chk(rules_clean.count("{ lw_end > 6:") == 1 and rules_clean.count("~ psi_loss = 2") == 1,
        "surge END>6 gate / Psi-surge cost-2 frags drift")
    chk(rules_clean.count("lw_end <= 8") == 1,
        "Deliverance END<=8 threshold frag drift")
    chk(_fn_slice("b26_bonus_weaponmastery()").count("~ return 5") == 1,
        "GWM bonus return-5 frag drift")
    chk(_alt.count("~ return 5") == 2,
        "alt-weapon return-5 frags drift (want x2)")
    _gwm = _fn_slice("b26_gwm_has_melee()")
    chk(_gwm.count("{ weapons ? BoneSword and b26_gwm ? GWM_") == 2,
        "Bone Sword GWM legs missing (want Sword+ShortSword x2, R2)")
    chk("b26_is_defender() == 0" in _fn_slice("b26_drink_ashexa()"),
        "drink_ashexa rank guard missing (R2)")
    chk("function b26_lose_one_pack_item" not in rules_clean
        and "function b26_wm_has_melee" not in rules_clean
        and "function b26_rank()" not in rules_clean
        and "b26_pouch_rolled" not in rules_clean and "b26_pouch_rolled" not in blob,
        "R2-removed dead helper/VAR present (lose_one/wm_has_melee/rank/pouch)")
    chk(rules_clean.count("{ LIST_COUNT(grand_master) > b26_disc_quota:") == 5
        and rules_clean.count("{ LIST_COUNT(b26_gwm) > b26_gwm_quota:") == 5,
        "completions shrink guards drift (want x5ea, R2)")
    chk("~ pack_cap = pack_cap - 5" in _fn_slice("b26_reset_gear()"),
        "reset_gear Bag cap revert missing (R2)")
    _wz = _fn_slice("b26_wiz_reset()")
    chk(0 < _wz.find("~ b26_reset_gear()") < _wz.find("~ pack_cap = 10"),
        "wiz_reset pack_cap preset must follow reset_gear call (R2 order)")
    chk(not any("//" in _ln for _ln in rules.splitlines()
                if _ln.lstrip().startswith("~ return")),
        "rules return line carries // comment (truncation risk, R2)")
    _p4mod = _load_mod("b26_enrich_p4", HERE / "enrich_p4.py")
    chk(_p4mod.BOW_HELPERS.strip() in rules,
        "p4 BOW_HELPERS body drift vs rules.ink (insert-once, R2 lock)")
    for _lab in ("Yet to attain the required level of Kai Mastery.",
                 "Yet to attain this level of Kai Mastery.",
                 "Yet to attain this level of Kai Grand Mastery.",
                 "Decide not to use any of them.",
                 "And have reached the rank of Kai Grand Guardian",
                 "If your possess Bardsmanship",
                 "Use this ability (2).",
                 "Take 1 Arrows."):
        chk(_lab not in blob, f"R2-renamed label still present: {_lab!r}")
    chk("~ b26_rank_level" not in blob and "~ b26_disc_quota" not in blob
        and "~ b26_gwm_quota" not in blob,
        "chunk wizard-state setter present (want 0: rules wizard owns it)")
    chk("b26_kai_weapon_asterisk" not in blob
        and "b26_kai_weapon_asterisk" not in rules_clean
        and "b26_visited_duadon" not in blob,
        "asterisk/duadon lifecycle present (want 0 in B26)")

    # --- Pool completeness ---------------------------------------------------------
    _pu_lines = [ln for ln in _fn_slice("pack_used()").splitlines()
                 if "return LIST_COUNT(pack)" in ln]
    chk(bool(_pu_lines) and "//" not in _pu_lines[0],
        "pack_used return line carries a // comment (Ink truncation risk)")
    _pack_vars = set(re.findall(r"\b(b26_has_\w+)\b", _pu_lines[0])) if _pu_lines else set()
    chk(_pack_vars == set(PACK_TOGGLES8),
        f"pack_used toggle census drift {_pack_vars} (want pack8)")
    chk("b26_laumspur_potion_slots()" in _pu_lines[0]
        and "b26_ashexa_slots()" in _pu_lines[0],
        "pack_used dose-slot terms missing (want laumspur+ashexa slots)")
    for _fn in ("b26_lose_last_pack_item()",):
        _pool = set(re.findall(r"\{ (b26_has_\w+) == 1:", _fn_slice(_fn)))
        chk(_pool == set(PACK_TOGGLES8),
            f"{_fn} pool drift {_pool} (want all pack8)")
        chk(all(fr in _fn_slice(_fn) for fr in
                ("b26_laumspur_potions > 0", "b26_ashexa_doses > 0",
                 "remove_one_pack_item()", "meals > 0")),
            f"{_fn} dose/generic branches missing")
    _losable = _fn_slice("b26_has_losable_pack_item()")
    for _t in PACK_TOGGLES8:
        chk("{ %s == 1:" % _t in _losable,
            f"has_losable_pack_item missing {_t} branch")
    for _sid in (41, 103, 165):
        chk(all(("{ %s == 1 }" % _t) in sblob[_sid] for _t in PACK_TOGGLES8),
            f"sect{_sid} choice-erase tunnel incomplete (want all pack8 choices)")
    chk(rules_clean.count("~ pack_cap = pack_cap - 5") == 2,
        "Bag revert in rules pools drift (want x2: lose_last + reset_gear, R2)")
    chk(setter_census("~ pack_cap = pack_cap - 5") == [41, 103, 165],
        "Bag revert in choice tunnels drift (want sects41/103/165)")
    chk(sblob[330].count("~ pack_cap = pack_cap + 5") == 1,
        "sect330 Bag take +5 pack_cap drift")
    _sp_counted = set(re.findall(r"\{ (b26_has_\w+) == 1:",
                                 _fn_slice("b26_special_count()")))
    chk(_sp_counted == SPECIAL_COUNTED7
        and '{ b26_kai_weapon != "":' in _fn_slice("b26_special_count()"),
        f"special_count counted set drift {_sp_counted} (want x7 toggles + Kai Weapon, R1)")
    _sp_pool = set(re.findall(r"\{ (b26_has_\w+) == 1:",
                              _fn_slice("b26_lose_one_special()")))
    chk(_sp_pool == SPECIAL_POOL5,
        f"lose_one_special pool drift {_sp_pool} (want x5)")
    chk(_sp_counted - _sp_pool == {"b26_has_sun_crystal", "b26_has_korlinium_vest"},
        "special pool exceptions drift (want exactly Sun-crystal + worn Vest)")
    chk("Excludes the Sun-crystal itself and the worn" in rules,
        "special-pool exclusion comment missing in rules (P2 documented ruling)")
    chk(blob.count("b26_lose_one_special()") == 1 and setter_census("b26_lose_one_special()") == [1],
        "lose_one_special caller census drift (want sect1 discard-if-max only)")
    chk(0 <= sblob[1].find("b26_lose_one_special()") < sblob[1].find("~ b26_has_sun_crystal = 1"),
        "sect1 discard-before-Sun-crystal-set order drift")
    _w_slice = _fn_slice("b26_lose_one_weapon()")
    chk(_w_slice.count("weapons ?") == 9
        and _w_slice.count("{ b26_has_bow == 1:") == 1
        and "~ b26_has_bow = 0" in _w_slice
        and '~ b26_lost_item = "Bow"' in _w_slice,
        "weapon pool drift (want 9 hand branches + Bow last, R1)")
    chk(_fn_slice("b26_lose_one_special()").count("~ b26_arrows = 0") == 1,
        "lose_one_special Quiver arrows-clear drift (want x1, R1 B24/B25 parity)")
    chk(sblob[330].count("~ b26_has_korlinium_vest = 1") == 1
        and sblob[330].count("~ b26_vest_worn = 1") == 1,
        "sect330 vest setters drift (want has=1 + worn=1)")
    _vest = _fn_slice("b26_bonus_vest()")
    chk("{ b26_vest_worn == 1:" in _vest and "~ return 2" in _vest,
        "bonus_vest reader drift (want worn -> +2)")

    # --- Curing wired (P3) ------------------------------------------------------------
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in tables)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in tables)
    ntick = blob.count("~ b26_curing_tick(0)")
    chk((h0, h1, ntick) == (304, 46, 304),
        f"healing/curing census {h0}/{h1}/{ntick} (want 304/46/304)")
    for sid in tables:
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b26_curing_tick(0)") == want,
            f"sect{sid} curing tick count drift")
    chk(rules_clean.count("function b26_curing_tick(fought)") == 1
        and "b26_curing_used >= 10" in rules_clean,
        "curing tick helper/cap drift (want def x1, cap 10)")

    # --- Media38 -------------------------------------------------------------------------
    p4mod = _load_mod("b26_enrich_p4", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20
        and sum(len(v) for v in p4mod.INSERT_MAP.values()) == 18
        and len(p4mod.INSERT_MAP) == 17,
        "media map census drift (want 20 ill + 18 small placements/17 sects = 38)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 38 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 38/32)")
    chk(set(img_lines) == ({"ill%d.png" % i for i in range(1, 21)}
                           | {"small%d.png" % i for i in range(1, 13)}),
        "IMAGE set != ill1..20+small1..12 (frontmatter PNG leaked in / inline missing)")
    for n_ill, s_id in sorted(p4mod.LARGE_MAP.items()):
        chk(sblob[s_id].count(f"# IMAGE: ill{n_ill}.png") == 1,
            f"ill{n_ill} placement drift (want sect{s_id} x1)")
    for s_id, lst in sorted(p4mod.INSERT_MAP.items()):
        for fn0, _k, _kind in lst:
            chk(sblob[s_id].count(f"# IMAGE: {fn0}") == 1,
                f"{fn0} placement drift (want sect{s_id} x1)")
    from collections import Counter as _Counter
    chk(_Counter(img_lines) == _Counter(smedia) if smedia else len(img_lines) == 38,
        "chunk IMAGE counter drift vs source figure census")
    for png in sorted(set(img_lines)):
        fp = FULL / png
        chk(fp.exists() and fp.stat().st_size > 0,
            f"media file {png} missing/empty in build/full")
    cov = FULL / "cover.jpg"
    chk(cov.exists() and cov.stat().st_size > 0, "cover.jpg missing in build/full")
    if cov.exists():
        with open(cov, "rb") as fh:
            head8 = fh.read(24)
        is_png = head8[:8] == b"\x89PNG\r\n\x1a\n"
        if is_png and len(head8) >= 24:
            dims = struct.unpack(">II", head8[16:24])
        elif head8[:2] == b"\xff\xd8":
            data = cov.read_bytes()
            dims, i = None, 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    break
                mk = data[i + 1]
                if mk in (0xC0, 0xC2):
                    dims = (struct.unpack(">H", data[i + 5:i + 7])[0],
                            struct.unpack(">H", data[i + 7:i + 9])[0])
                    break
                ln = struct.unpack(">H", data[i + 2:i + 4])[0]
                i += 2 + ln
            if dims is not None:
                dims = (dims[1], dims[0])
        else:
            dims = None
        chk(dims == (480, 800), f"cover dims {dims} (want 480x800)")

    # --- Labels (dual-stage: fix_bold_cond never touches choice labels) ----------
    for lab in labels:
        chk(len(lab) <= 85, f"sect-choice label >85 chars ({len(lab)}): {lab[:60]!r}")
    chk(not any(re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", x) for x in labels),
        "digit-leak sect-choice label present")
    for _badlab in ("Use it.", "Use it (2).", "Use it (3).", "Do not.",
                    "Choose not to use them.", "Choose not to use any of them.",
                    "Choose not to.", "Attack this creature.",
                    "Attempt to evade it.", "Leave them.",
                    "Use your ability.", "Use this ability.",
                    "Use your Discipline."):
        chk(_badlab not in labels, f"R1 generic label {_badlab!r} present in sect labels")
    chk(not any(x.startswith("Do not possess") for x in labels),
        "R1 possess-complement label present in sect labels")
    chk(labels.count("Attack the creature.") == 6
        and labels.count("Attempt to evade the creature.") == 4
        and blob.count("[Take nothing more and leave.]") == 6,
        "R1 renamed-label census drift (want attack6/evade4/leave6)")
    _all_long, _all_digit = [], []
    for sid, k in tables.items():
        for ln in k.splitlines():
            stripped = strip_ink_comment(ln).strip()
            if not stripped.startswith("+"):
                continue
            bm = re.search(r"\[([^\]]*)\]", stripped)
            if not bm:
                continue
            lab0 = bm.group(1).strip()
            if len(lab0) > 85:
                _all_long.append(sid)
            if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", lab0):
                _all_digit.append(sid)
    chk(not _all_long, f"all-choice label >85 chars at sects {sorted(set(_all_long))}")
    chk(not _all_digit, f"all-choice digit-leak label at sects {sorted(set(_all_digit))}")

    # --- R5/tunnel-sweep: tunnel-return crash lock ---------------------------
    # Section knots are entered by normal divert; a bare tunnel-return
    # in a weave branch pops an empty frame stack and crashes inkcpp_cl
    # at runtime (B21 R2 / B29 R5 class). Legit tunnels live in
    # rules.ink/engine, never in chunks. Audit-only (PATCHES stays {}).
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book26 crash lock)")

    # --- qa_config FINAL locks (QA-GATE) --------------------------------------
    chk(qacfg["expected_combat_knots"] == 46 and qacfg["expected_combat_blocks"] == 46
        and qacfg["expected_rnt_knots"] == 68, "qa expects drift (want 46/46/68)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES)
        and qacfg["expected_rnt_list"] == RNT_ALL, "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want []: BFS 350/350)")
    chk(qacfg["danger_choices"] == {}, "danger_choices drift (want {} P4/P5 lock unmoved)")
    chk(qacfg["notice_texts"] == {}, "notice_texts drift (want {} P4 lock unmoved)")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [1, 109, 197], "readability_focus drift (want [1,109,197])")
    chk(qacfg["rnt_mix_skip"] == [166] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [],
        "rnt skips drift (want [166]/[]/[]: sect166 top band GH+2 mod-only; mix_skip honoured first by qa_fuzz, bespoke branch book03-hardcoded)")
    chk(qacfg["directed_test"] == "directed_b26", "directed_test drift (want directed_b26)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 46, "knots": 46, "evAllow": 3, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0,
                               "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0,
                               "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 0}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == [8, 24, 25, 26, 27, 31, 33, 40, 45, 47, 50, 57, 89, 91,
                                    93, 108, 109, 111, 113, 119, 127, 128, 136, 143, 146, 156,
                                    163, 179, 183, 196, 208, 215, 226, 234, 244, 282, 292, 293,
                                    298, 299, 302, 316, 328, 340, 342, 348],
        "mc_allow_midlow drift (want FAILMID46 measured N2000)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")

    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: audit checks={gen} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS audit-only final locks (gated121/combat46/RNT68/VAR92/media38)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
