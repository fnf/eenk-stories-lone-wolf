#!/usr/bin/env python3
"""P6 final audit for Book 28 (idempotent, AUDIT-ONLY).

Re-derived for B28 (Dec 12; see decisions.log p6-*). Pattern follows
book27/tools/enrich_p6.py (QA-GATE final form), with every
sect number/stat/cond re-censused from the B28 source XHTML, the
post-P5 generated chunks, rules.ink and ingest signals.
PATCHES is EMPTY: P6 coded NO chunk or rules change (B26/B27 P6
precedent). If a future audit finds a genuine live defect it must
fail loud here for a parent ruling, never silently patch in P6.
Everything FAILS LOUD (exit 1) on any invariant break, including
the qa_config FINAL locks (QA-GATE): directed_b28 + MC-on asserts
are the shipped finals (B27 pattern, no unshipped P6-stage holds).

Census families locked (each number re-derived Dec 12; source scan
wins on conflict):

- Structure: 300 sect knots / 448 sect diverts (parser occ);
  BFS-from-1 300/300, indegree-0 [1]; terminals
  [23, 93, 226, 271, 300] (4 death game_over + sect300 -> END);
  orphan_allow [] (no orphans, no puzzle legs).
- Combat27 tuples exact (name/CS/END, plain combat() x27,
  evade/immune args 0 x27); temp setters x12 digits
  (add x10 + reduce sect39 -4 + conditional sect200 +3),
  onset spends x2 sects77/174, ignore-eloss {18:2, 243:1},
  kai-loss x3 sects106/172/225, named deltas {76:3, 200:3},
  FN foe blocks sects71/136/254; 0 combat_* variants,
  0 combat_temp callers, brace tunnel in rules only.
- RNT31: roll_rnt() census == expected list, x1 call per sect,
  band divert targets in order exact per sect (RNTDIVS) + band
  upper limits exact (RNT_BANDS); every mod guard/delta exact
  (RNT_MODS, silent27/loud4 sect lists, loop-skip 234 shape);
  partition-exact boring bands x27, loud sects218/221/275/234.
- Gated legs x82 / 47 sects (73 P2 + 7 P4 bow-fire + 2 retained
  sect27 legs; P5 outcome legs x0) cond-class census exact:
  plain50 / bow7 / sunthane2 / sunlord2 / sunknight3 /
  guardian6 / sentinel1 / defender3 / superior1 /
  rank_ceiling1 / retained2 / gold0 / item4, GM token
  occ exact, classifier precedence shared with directed_b28;
  gated->death-terminal legs: sect100->294 only (live sibling
  checkpoint discipline gate, notice-bucket census in p4-danger).
- Bow: strict gate {b28_bow_held() == 1 and b28_has_quiver == 1
  and b28_arrows >= 1} x7 fire legs (x6 pure + sect103 compound);
  generic spends b28_use_arrow() x5 sites [73,77,174,186,276]
  (x3 P4 releases + x2 P5 onset); Atonement spends x2 [6,65] +
  restores x2 [79,162]; draw sect261 spend-free; no >=2 gate.
- Danger {} census-empty (no (Danger!) leg) + notice {168}
  P4 locks present (sect168 entry warning x1 ->23 ungated);
  meals x6 require_meal; healing(0)=273 / healing(1)=27
  disjoint, curing tick x273 one per healing(0) knot
  (+ R1 tick-after-heal-cost x5 sects29/98/210/241/285);
  gold gains/pays/conversions/sect124 shop prices/shop loop/
  sect192 trade/half-loss sect8 frags.
- Media36: ill20 LARGE_MAP 1:1 + small16 INSERT_MAP placements
  (p4 module maps); IMAGE lines 36 occ / 32 distinct;
  all 32 PNGs present nonempty in build/full; cover 480x800.
- Wizard tiers: completions 0-7 -> disc quota 5-12 / GWM quota
  1-8 / rank_level 5-12 / CSmin 25+c / CSmax 34+c / ENDmin
  30+2c / ENDmax 39+2c tilde assigns x1ea in rules; rank
  helpers >=6/7/8/9/10/11/12; Back-chain x27 in order;
  VAR defaults; 0 wizard-state setters in chunks.
- Signals: 28-signal ingest column sums exact (SIGNALS28,
  header order == book.json signals); combat signal 82 vs
  labelled blocks 27, rnt signal == RNT31 list.
- R2 locks: Curing tick full-END guard order, offer-tunnel
  full-END guards x2, kai-type reader name guard, elliptical
  complement labels absent x0 + named complements x16.
- R3 locks: wizard completions-lower disc/GWM shrink clears
  (guards/clears/sync x7ea + undo writes x84/x56 in the
  vet_completions gather segment), dose-slot helpers x2
  (1-if-held else 0 form, sect87/kit pack accounting).
- R4 locks: FN foe setters assign-form (sects71/136/254), trade192
  swap gains gated lost==1 + quiver-arrows loud print, sect274
  labels named (tomb robbers), fresh name_stage gated Keep,
  learn-slot guards, wiz_reset lw presets, arrow not-fired print
  text x5 (audit index() drift now fails clean via find()).
- TODO 0 in chunks (todo_counts + raw // TODO( scan).
- qa_config FINAL locks (QA-GATE): expects 27/27/31 + lists,
  orphan [], danger {}, notice {168: ...},
  mech []/[], readability [], rnt skips []/[]/[234],
  directed "directed_b28", MC on (mc_expect exact
  27/27/evAllow0/all-else0, mc_allow_midlow FAILMID27,
  timeouts True, all other check flags False, helm 0/0).

Dual-stage note: P6 runs before fix_bold_cond in the pipeline;
fix only prefixes indented ** lines with {""} and never touches
choice labels, combat calls or IMAGE lines, so the scan passes
identically pre- and post-fix (standalone rerun stays green).

Idempotent: PATCHES={} (audit-only), standalone rerun stable.
"""
import csv
import html
import importlib.util
import json
import os
import re
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths, strip_ink_comment
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK28 = HERE.parent
FULL = BOOK28 / "build" / "full"
CHUNKS = book_paths(BOOK28).chunks
RULES = BOOK28 / "rules.ink"

MARKER = "// P6:"
PATCHES = {}
assert PATCHES == {}, "P6 must stay audit-only (PATCHES empty)"

COMBAT_TUPLES = {
    17: ("Nahba Worm", 45, 40, 0),
    18: ("Chagarashi", 42, 38, 0),
    39: ("Bhanarian Signalman", 30, 32, 0),
    50: ("Imperial Guard Captain", 46, 42, 0),
    54: ("Bhanarian Assault Troops", 47, 42, 0),
    63: ("Bhanarian Cavalry Command", 48, 50, 0),
    71: ("Tomb Robbers (with Kai Weapon)", 52, 48, 0),
    72: ("Chagarashi", 44, 40, 0),
    76: ("Yansi Trapdoor (magically sealed)", 50, 25, 0),
    77: ("Bhanarian Cavalry Command", 48, 50, 0),
    82: ("Krakalla", 50, 48, 0),
    106: ("Krakalla", 50, 48, 0),
    115: ("Chagarashi", 44, 40, 0),
    135: ("Chagarashi Leader", 42, 38, 0),
    136: ("Tomb Robbers (with Kai Weapon)", 48, 48, 0),
    143: ("Bhanarian Cavalry Command", 50, 50, 0),
    148: ("Javaian Bandit", 28, 28, 0),
    172: ("Tomb Robber", 30, 35, 0),
    174: ("Chagarashi", 44, 40, 0),
    179: ("Bhanarian Cavalry Command", 48, 50, 0),
    200: ("Brumalghasts", 57, 50, 0),
    224: ("Chagarashi", 44, 40, 0),
    225: ("Tomb Robber", 30, 35, 0),
    243: ("Chagarashi", 42, 38, 0),
    254: ("Tomb Robbers (with Kai Weapon)", 44, 48, 0),
    262: ("Nahba Worm", 45, 40, 0),
    292: ("Krakalla", 50, 48, 0),
}
TEMP_MODS = {39: -4, 63: 3, 72: 1, 77: 3, 82: 1, 106: 1, 115: 1,
             143: 3, 174: 1, 179: 3, 200: 3, 224: 1}
IGNORE_ELOSS = {18: 2, 243: 1}
KAI_LOSS = [106, 172, 225]
NAMED_DELTA = {76: 3, 200: 3}
FN_SECTS = [71, 136, 254]
ONSET_SPEND = [77, 174]
MEAL_GH = [7, 9, 89, 97, 154, 295]
DEATH_TERMS = [23, 93, 226, 271]
TERMINALS = DEATH_TERMS + [300]
RNT_ALL = [10, 11, 20, 30, 35, 49, 61, 65, 73, 86, 91, 118, 133, 146,
           149, 151, 164, 170, 181, 216, 218, 221, 222, 227, 234, 238,
           250, 252, 268, 275, 277]
RNT_SILENT = [10, 11, 20, 30, 35, 49, 61, 65, 73, 86, 91, 118, 133, 146,
              149, 151, 164, 170, 181, 216, 222, 227, 238, 250, 252, 268, 277]
RNT_LOUD = [218, 221, 234, 275]
RNTDIVS = {10: [228, 43], 11: [288, 30], 20: [217, 64, 163],
  30: [180, 98], 35: [228, 43], 49: [288, 30], 61: [271, 131, 291],
  65: [79, 238, 273], 73: [17, 26], 86: [253, 96], 91: [48, 258],
  118: [288, 30], 133: [226, 21, 218], 146: [68, 181],
  149: [206, 57], 151: [288, 30], 164: [271, 131, 291],
  170: [55, 285], 181: [75, 169, 35], 216: [228, 43], 218: [281],
  221: [287], 222: [82, 106], 227: [194, 88], 234: [268, 124],
  238: [93, 162], 250: [177, 158, 70, 232], 252: [288, 30],
  268: [217, 64, 163], 275: [151], 277: [201, 29]}
RNT_BANDS = {10: [4], 11: [4], 20: [3, 6], 30: [4], 35: [4], 49: [4],
  61: [3, 8], 65: [4, 8], 73: [6], 86: [4], 91: [4], 118: [4],
  133: [3, 6], 146: [4], 149: [4], 151: [4], 164: [3, 8], 170: [6],
  181: [4, 7], 216: [4], 222: [4], 227: [4], 238: [3],
  250: [2, 5, 7], 252: [4], 268: [3, 6], 277: [5]}
RNT_MODS = {30: ['{ b28_has_gm(GrandNexus) == 1:', '~ roll30 = roll30 + 3'],
  61: ['{ lw_end >= 25:', '~ roll61 = roll61 + 2', '{ lw_end <= 15:', '~ roll61 = roll61 - 2'],
  65: ['{ b28_gwm_bow() == 1:', '~ roll65 = roll65 + 5'],
  73: ['{ b28_gwm_bow() == 1:', '~ roll73 = roll73 + 5'],
  91: ['{ b28_has_gm(GrandHuntmastery) == 1:', '~ roll91 = roll91 + 3'],
  146: ['{ b28_has_gm(KaiSurge) == 1:', '~ roll146 = roll146 + 1'],
  164: ['{ lw_end >= 25:', '~ roll164 = roll164 + 2', '{ lw_end <= 15:', '~ roll164 = roll164 - 2'],
  170: ['{ b28_has_gm(GrandHuntmastery) == 1:', '~ roll170 = roll170 + 2', '{ b28_has_gm(Assimilance) == 1:', '~ roll170 = roll170 + 1'],
  181: ['{ b28_has_gm(GrandHuntmastery) == 1:', '~ roll181 = roll181 + 2', '{ b28_has_gm(Assimilance) == 1:', '~ roll181 = roll181 + 1'],
  238: ['{ b28_has_gm(GrandHuntmastery) == 1:', '~ roll238 = roll238 + 2'],
  250: ['{ b28_has_gm(GrandHuntmastery) == 1:', '~ roll250 = roll250 + 1', '{ lw_end <= 15:', '~ roll250 = roll250 - 1'],
  277: ['{ b28_has_gm(GrandHuntmastery) == 1:', '~ roll277 = roll277 + 2', '{ b28_has_gm(Assimilance) == 1:', '~ roll277 = roll277 + 1']}
BACK_TARGETS = ["choose_path", "vet_completions", "vet_cs", "vet_end",
  "vet_gold", "vet_gold", "vet_disc_review", "vet_disc_review",
  "vet_disc_review", "vet_kai_review", "vet_weapons", "vet_bow",
  "vet_quiver", "vet_pack_rope", "vet_pack_flute", "vet_pack_laumspur",
  "vet_meals", "choose_path", "stats_stage", "name_stage",
  "stats_stage", "stats_stage", "review", "review", "review",
  "review", "review"]
PLAIN_LEGS = [(25, 80), (25, 231), (41, 246), (44, 156), (44, 142),
  (58, 289), (67, 220), (78, 32), (92, 22), (92, 215), (96, 246),
  (100, 294), (103, 63), (103, 179), (109, 141), (109, 132),
  (109, 219), (119, 246), (127, 152), (127, 230), (147, 33),
  (147, 212), (147, 188), (168, 221), (198, 80), (198, 231),
  (203, 246), (208, 46), (208, 269), (208, 191), (211, 31),
  (211, 299), (211, 175), (228, 193), (229, 245), (244, 220),
  (249, 214), (249, 52), (253, 203), (253, 41), (255, 272),
  (259, 248), (272, 115), (272, 72), (276, 214), (276, 52),
  (288, 156), (288, 142), (296, 152), (296, 230)]
BOW_LEGS = [(44, 73), (103, 77), (137, 65), (160, 261), (173, 65),
            (272, 174), (288, 73)]
SUNTHANE_LEGS = [(168, 56), (229, 159)]
SUNLORD_LEGS = [(155, 42), (261, 186)]
SUNKNIGHT_LEGS = [(36, 233), (95, 165), (248, 62)]
GUARDIAN_LEGS = [(38, 254), (38, 136), (209, 254), (209, 136),
                 (287, 254), (287, 136)]
SENTINEL_LEGS = [(16, 144)]
DEFENDER_LEGS = [(178, 15), (248, 126), (289, 85)]
SUPERIOR_LEGS = [(147, 242)]
RANK_CEILING_LEGS = [(36, 185)]
RETAINED_LEGS = [(27, 168), (27, 290)]
GOLD_LEGS = []
ITEM_LEGS = [(168, 102), (196, 297), (196, 120), (233, 213)]
GATED_GROUPS = {"plain": PLAIN_LEGS, "bow": BOW_LEGS,
                "sunthane": SUNTHANE_LEGS, "sunlord": SUNLORD_LEGS,
                "sunknight": SUNKNIGHT_LEGS, "guardian": GUARDIAN_LEGS,
                "sentinel": SENTINEL_LEGS, "defender": DEFENDER_LEGS,
                "superior": SUPERIOR_LEGS, "rank_ceiling": RANK_CEILING_LEGS,
                "retained": RETAINED_LEGS, "gold": GOLD_LEGS,
                "item": ITEM_LEGS}
EXP_OCC = {"Assimilance": 3, "Astrology": 3, "Deliverance": 2,
           "Elementalism": 3, "GrandNexus": 2, "GrandPathsmanship": 5,
           "GrandWeaponmastery": 1, "Herbmastery": 2, "KaiAlchemy": 23,
           "KaiScreen": 1, "KaiSurge": 9, "MagiMagic": 12,
           "Telegnosis": 1}
BOW_GATE = ("b28_bow_held() == 1 and b28_has_quiver == 1 and "
            "b28_arrows >= 1")
BOW_GATE_103 = ("b28_has_gm(MagiMagic) == 1 and " + BOW_GATE +
                " and b28_is_guardian() == 1")
COND_LOCK = {
    (16, 144): 'b28_has_gm(GrandWeaponmastery) == 1 and b28_is_sentinel() == 1',
    (25, 80): 'b28_has_gm(KaiAlchemy) == 1',
    (25, 231): 'b28_has_gm(KaiSurge) == 1',
    (27, 168): 'b28_has_retained(RetDivination)',
    (27, 290): 'b28_has_retained(RetDivination)',
    (36, 233): 'b28_has_gm(KaiAlchemy) == 1 and b28_is_sun_knight() == 1',
    (36, 185): 'b28_has_gm(KaiAlchemy) == 1 and b28_rank_level <= 9',
    (38, 254): 'b28_has_gm(KaiSurge) == 1 and b28_is_guardian() == 1',
    (38, 136): 'b28_has_gm(Assimilance) == 1 and b28_is_guardian() == 1',
    (41, 246): 'b28_has_gm(GrandPathsmanship) == 1',
    (44, 156): 'b28_has_gm(KaiAlchemy) == 1',
    (44, 142): 'b28_has_gm(MagiMagic) == 1',
    (44, 73): BOW_GATE,
    (58, 289): 'b28_has_gm(Astrology) == 1',
    (67, 220): 'b28_has_gm(KaiAlchemy) == 1',
    (78, 32): 'b28_has_gm(Herbmastery) == 1',
    (92, 22): 'b28_has_gm(KaiAlchemy) == 1',
    (92, 215): 'b28_has_gm(MagiMagic) == 1',
    (95, 165): 'b28_has_gm(KaiAlchemy) == 1 and b28_is_sun_knight() == 1',
    (96, 246): 'b28_has_gm(GrandPathsmanship) == 1',
    (100, 294): 'b28_has_gm(KaiScreen) == 1',
    (103, 63): 'b28_has_gm(Elementalism) == 1',
    (103, 179): 'b28_has_gm(KaiAlchemy) == 1',
    (103, 77): BOW_GATE_103,
    (109, 141): 'b28_has_gm(KaiAlchemy) == 1',
    (109, 132): 'b28_has_gm(MagiMagic) == 1',
    (109, 219): 'b28_has_gm(KaiSurge) == 1',
    (119, 246): 'b28_has_gm(GrandPathsmanship) == 1',
    (127, 152): 'b28_has_gm(KaiAlchemy) == 1',
    (127, 230): 'b28_has_gm(KaiSurge) == 1',
    (137, 65): BOW_GATE,
    (147, 33): 'b28_has_gm(KaiAlchemy) == 1',
    (147, 212): 'b28_has_gm(MagiMagic) == 1',
    (147, 188): 'b28_has_gm(KaiSurge) == 1',
    (147, 242): 'b28_has_gm(Elementalism) == 1 and b28_is_superior() == 1',
    (155, 42): 'b28_has_gm(Telegnosis) == 1 and b28_is_sun_lord() == 1',
    (160, 261): BOW_GATE,
    (168, 56): 'b28_has_gm(KaiAlchemy) == 1 and b28_is_sun_thane() == 1',
    (168, 221): 'b28_has_gm(GrandNexus) == 1',
    (168, 102): 'b28_has_sabito_root == 1',
    (173, 65): BOW_GATE,
    (178, 15): 'b28_has_gm(Deliverance) == 1 and b28_is_defender() == 1',
    (196, 297): 'b28_laumspur_potions > 0',
    (196, 120): 'b28_klorva_doses > 0',
    (198, 80): 'b28_has_gm(KaiAlchemy) == 1',
    (198, 231): 'b28_has_gm(KaiSurge) == 1',
    (203, 246): 'b28_has_gm(GrandPathsmanship) == 1',
    (208, 46): 'b28_has_gm(Herbmastery) == 1',
    (208, 269): 'b28_has_gm(GrandNexus) == 1',
    (208, 191): 'b28_has_gm(Deliverance) == 1',
    (209, 254): 'b28_has_gm(KaiSurge) == 1 and b28_is_guardian() == 1',
    (209, 136): 'b28_has_gm(Assimilance) == 1 and b28_is_guardian() == 1',
    (211, 31): 'b28_has_gm(Elementalism) == 1',
    (211, 299): 'b28_has_gm(KaiAlchemy) == 1',
    (211, 175): 'b28_has_gm(MagiMagic) == 1',
    (228, 193): 'b28_has_gm(KaiAlchemy) == 1',
    (229, 159): 'b28_has_gm(Astrology) == 1 and b28_is_sun_thane() == 1',
    (229, 245): 'b28_has_gm(KaiAlchemy) == 1',
    (233, 213): 'b28_has_kirusami == 1',
    (244, 220): 'b28_has_gm(KaiAlchemy) == 1',
    (248, 62): 'b28_is_sun_knight() == 1',
    (248, 126): 'b28_is_defender() == 1 and b28_has_xi_die == 1',
    (249, 214): 'b28_has_gm(KaiAlchemy) == 1',
    (249, 52): 'b28_has_gm(MagiMagic) == 1',
    (253, 203): 'b28_has_gm(KaiAlchemy) == 1',
    (253, 41): 'b28_has_gm(MagiMagic) == 1',
    (255, 272): 'b28_has_gm(GrandPathsmanship) == 1',
    (259, 248): 'b28_has_gm(Astrology) == 1',
    (261, 186): 'b28_has_gm(MagiMagic) == 1 and b28_is_sun_lord() == 1',
    (272, 115): 'b28_has_gm(KaiAlchemy) == 1',
    (272, 72): 'b28_has_gm(MagiMagic) == 1',
    (272, 174): BOW_GATE,
    (276, 214): 'b28_has_gm(KaiAlchemy) == 1',
    (276, 52): 'b28_has_gm(MagiMagic) == 1',
    (287, 254): 'b28_has_gm(KaiSurge) == 1 and b28_is_guardian() == 1',
    (287, 136): 'b28_has_gm(Assimilance) == 1 and b28_is_guardian() == 1',
    (288, 156): 'b28_has_gm(KaiAlchemy) == 1',
    (288, 142): 'b28_has_gm(MagiMagic) == 1',
    (288, 73): BOW_GATE,
    (289, 85): 'b28_is_defender() == 1',
    (296, 152): 'b28_has_gm(KaiAlchemy) == 1',
    (296, 230): 'b28_has_gm(KaiSurge) == 1',
}
BOW_ALL_SPEND = [73, 77, 174, 186, 276]
ATONEMENT_SPEND = [6, 65]
ATONEMENT_RETRIEVE = [79, 162]
SIGNALS28 = {"combat": 82, "dis_grand_weaponmastery": 4,
  "dis_animal_mastery": 0, "dis_deliverance": 6, "dis_assimilance": 6,
  "dis_grand_huntmastery": 12, "dis_grand_pathsmanship": 7,
  "dis_kai_surge": 10, "dis_kai_screen": 1, "dis_grand_nexus": 12,
  "dis_telegnosis": 2, "dis_magi_magic": 15, "dis_kai_alchemy": 25,
  "dis_curing": 2, "dis_invisibility": 0, "dis_psi_surge": 0,
  "dis_psi_screen": 1, "dis_divination": 0, "rnt": 31, "meal": 21,
  "gold": 3, "item": 61, "evade": 10, "death": 15, "sommerswerd": 0,
  "bow": 40, "shield": 7, "laumspur": 3}
TIERS = [(c, 5 + c, 1 + c, 5 + c, 25 + c, 34 + c, 30 + 2 * c, 39 + 2 * c)
         for c in range(8)]  # completions/disc/gwm/rank/csmin/csmax/endmin/endmax
MC_EXPECT = {"blocks": 27, "knots": 27, "evAllow": 0, "drain": 0,
             "surprise": 0, "capped": 0, "r1": 0, "double": 0,
             "javek": 0, "ally": 0, "carry": 0, "temp": 0,
             "breath": 0, "oneround": 0, "doubleUncond": 0,
             "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0,
             "thresh": 0}
MC_ALLOW = [17, 18, 39, 50, 54, 63, 71, 72, 76, 77, 82, 106, 115, 135,
            136, 143, 148, 172, 174, 179, 200, 224, 225, 243, 254, 262, 292]


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _source_dir():
    cfg = json.loads((BOOK28 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    mat = Path(mat_env) if mat_env else HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _maintext(src_dir, sid):
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        return ""
    s = p.read_text(encoding="utf-8", errors="ignore")
    i = s.find("maintext")
    seg = s[i:] if i >= 0 else s
    j = seg.find("Table of Contents")
    t = seg[:j] if j >= 0 else seg
    t = re.sub(r'<a href="sect(\d+)\.htm"[^>]*>(.*?)</a>', r"\2 [->\1]", t,
               flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def _source_combat_stats(src_dir):
    out = {}
    for sid in range(1, 301):
        p = src_dir / ("sect%d.htm" % sid)
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8", errors="ignore")
        for bm in re.finditer(r'<p class="combat"[^>]*>(.*?)</p>', s, flags=re.S):
            plain = re.sub(r"\s+", " ",
                           html.unescape(re.sub(r"<[^>]+>", " ", bm.group(1))))
            cs = re.search(r"COMBAT\s*SKILL[^0-9]*(\d+)", plain, re.I)
            en = re.search(r"ENDURANCE[^0-9]*(\d+)", plain, re.I)
            if cs and en:
                out[sid] = (int(cs.group(1)), int(en.group(1)))
    return out


def _classify(c):
    # Shared precedence with directed_b28 (first match wins).
    if "b28_bow_held()" in c:
        return "bow"
    if "b28_is_sun_thane()" in c:
        return "sunthane"
    if "b28_is_sun_lord()" in c:
        return "sunlord"
    if "b28_is_sun_knight()" in c:
        return "sunknight"
    if "b28_rank_level <= 9" in c:
        return "rank_ceiling"
    if "b28_is_guardian()" in c:
        return "guardian"
    if "b28_is_sentinel()" in c:
        return "sentinel"
    if "b28_is_defender()" in c:
        return "defender"
    if "b28_is_superior()" in c:
        return "superior"
    if "b28_has_retained(" in c:
        return "retained"
    if c.startswith("gold >="):
        return "gold"
    if "b28_has_gm(" in c:
        return "plain"
    return "item"


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 28 first (then enrich_p1..p5)")
    if res is None:
        return 1
    patched, skipped = res
    chk_patches = (PATCHES == {})
    if not chk_patches:
        errors.append("PATCHES non-empty (P6 must be audit-only)")

    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            if sid in tables:
                errors.append(f"duplicate knot sect{sid} (missing-section fail-loud)")
            tables[sid] = text[s:e]
    if sorted(tables) != list(range(1, 301)):
        errors.append(f"missing/extra sect knots {sorted(set(range(1, 301)) - set(tables))} "
                      f"{sorted(set(tables) - set(range(1, 301)))} (want 1..300)")
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    sblob = {sid: "\n".join(strip_ink_comment(ln) for ln in txt.splitlines())
             for sid, txt in tables.items()}
    blob = "\n".join(sblob[s] for s in sorted(sblob))
    rules = read_text(RULES)
    rules_clean = "\n".join(strip_ink_comment(ln) for ln in rules.splitlines())
    qacfg = _load_mod("b28_qa_config_p6", BOOK28 / "qa_config.py").QA

    gen = [0]

    def chk(cond, msg):
        gen[0] += 1
        if not cond:
            errors.append(msg)

    def sects_with(frag):
        return sorted(s for s in sblob if frag in sblob[s])

    chk(chk_patches, "PATCHES empty assert drift (want {})")

    # --- Edge / gated parser (census parser; >3-line pending drops) -----
    DIV = re.compile(r"->\s*sect(\d+)")
    edges, gated = {}, []
    for sid in sorted(sblob):
        edges[sid] = []
        pending = None
        for ln in sblob[sid].splitlines():
            m = re.search(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)", ln)
            if m:
                edges[sid].append((int(m.group(2)), m.group(1).strip()))
                gated.append((sid, m.group(1).strip(), int(m.group(2))))
                pending = None
                continue
            cm = re.search(r"\+\s*\{([^}]*)\}\s*\[", ln)
            if cm:
                pending = (cm.group(1), 0)
                continue
            if pending is not None:
                pending = (pending[0], pending[1] + 1)
                dm = DIV.search(ln)
                if dm and pending[1] <= 3:
                    edges[sid].append((int(dm.group(1)), pending[0].strip()))
                    gated.append((sid, pending[0].strip(), int(dm.group(1))))
                    pending = None
                    continue
                if pending[1] > 3:
                    pending = None
                continue
            for dm in DIV.finditer(ln):
                edges[sid].append((int(dm.group(1)), None))

    # --- Structure ---------------------------------------------------------
    chk(len(tables) == 300 and sorted(tables) == list(range(1, 301)),
        f"knot census {len(tables)} (want 300 sects 1..300)")
    occ_edges = sum(len(v) for v in edges.values())
    chk(occ_edges == 448, f"sect divert occ {occ_edges} (want 448)")
    seen, stack = {1}, [1]
    while stack:
        cur = stack.pop()
        for tgt, _c in edges.get(cur, []):
            if tgt not in seen:
                seen.add(tgt)
                stack.append(tgt)
    chk(len(seen) == 300 and sorted(set(tables) - seen) == [],
        f"BFS-from-1 {len(seen)} unreach {sorted(set(tables) - seen)} (want 300/[])")
    indeg0 = sorted(s for s in tables
                    if all(s != t for v in edges.values() for t, _c in v))
    chk(indeg0 == [1], f"indegree-0 {indeg0} (want [1])")
    chk(sorted(s for s in tables if not edges.get(s)) == TERMINALS,
        "terminal census drift (want [23,93,226,271,300])")
    for t in DEATH_TERMS:
        chk("game_over" in sblob[t] and not edges.get(t),
            f"sect{t} death-terminal form drift")
    chk(not edges.get(300) and "-> END" in sblob[300],
        "sect300 victory form drift (want -> END only, no sect edges)")
    # R2: was all(("..." or True)) always-True vacuous; exact exists.
    chk(all((FULL / f).exists() for f in CHUNKS), "chunk list present")
    _fullink = read_text(FULL / "book28_full.ink")
    chk(all(_fullink.count("INCLUDE %s" % _inc) == 1 for _inc in
            ("../../../engine/crt.ink", "../../../engine/toolkit.ink",
             "../../rules.ink", "sections_001_120.ink",
             "sections_121_240.ink", "sections_241_300.ink")),
        "full.ink INCLUDE drift (want engine x2 + rules + chunks x1ea)")

    # --- Source cross-checks ----------------------------------------------
    src = _source_dir()
    want_stats = {s: (v[1], v[2]) for s, v in COMBAT_TUPLES.items()}
    got_stats = _source_combat_stats(src)
    chk(got_stats == want_stats,
        f"source combat CS/END census drift got {sorted(got_stats.items())} "
        f"want {sorted(want_stats.items())}")
    pick = sorted(s for s in range(1, 301)
                  if "pick a number" in _maintext(src, s).lower()
                  or "random number" in _maintext(src, s).lower())
    chk(pick == RNT_ALL, f"source RNT pick-set drift {pick} (want RNT31)")

    # --- Combat27 ------------------------------------------------------------
    call_re = re.compile(r'->\s*(combat\w*)\("([^"]*)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\)')
    got_calls = {}
    variant_calls = []
    for sid in sorted(sblob):
        for m in call_re.finditer(sblob[sid]):
            if m.group(1) != "combat":
                variant_calls.append((sid, m.group(1)))
            got_calls[sid] = (m.group(2), int(m.group(3)), int(m.group(4)),
                              int(m.group(7)))
            chk((int(m.group(5)), int(m.group(6))) == (0, 0),
                f"sect{sid} evade args drift (want 0/0)")
            chk(int(m.group(7)) == 0,
                f"sect{sid} immune arg drift (want 0)")
    chk(got_calls == COMBAT_TUPLES and len(got_calls) == 27,
        f"combat tuple census drift {sorted(got_calls)} (want combat27 exact)")
    chk(not variant_calls, f"combat_* variant calls present {variant_calls} (want 0)")
    chk(not any(v[3] == 1 for v in got_calls.values()),
        "immune_mb==1 present (want 0: NO-FAMILY verdict)")
    _temp = {}
    for s in sorted(sblob):
        vs = re.findall(r"b28_combat_cs_mod\s*=\s*(-?\d+)", sblob[s])
        if vs:
            _temp[s] = [int(x) for x in vs]
    chk(_temp == {k: [v] for k, v in TEMP_MODS.items()},
        f"temp setter census drift {_temp} (want x12 digits exact)")
    chk("{ b28_has_gm(Elementalism) == 1 or b28_has_gm(GrandNexus) == 1:" in sblob[200]
        and "~ b28_combat_cs_mod = 3" in sblob[200],
        "sect200 conditional temp drift (want Elem/GNex +3 x1)")
    _ign = {}
    for s in sorted(sblob):
        vs = re.findall(r"b28_ignore_eloss_rounds\s*=\s*(\d+)", sblob[s])
        if vs:
            _ign[s] = [int(x) for x in vs]
    chk(_ign == {k: [v] for k, v in IGNORE_ELOSS.items()},
        f"ignore-eloss census drift {_ign} (want {{18:[2],243:[1]}})")
    _loss = {}
    for s in sorted(sblob):
        vs = re.findall(r"b28_kai_weapon_loss\s*=\s*(\d+)", sblob[s])
        if vs:
            _loss[s] = [int(x) for x in vs]
    chk(_loss == {k: [1] for k in KAI_LOSS},
        f"kai-loss census drift {_loss} (want sects106/172/225 x1ea)")
    _deltas = {}
    for s in sorted(sblob):
        vs = re.findall(r"b28_kai_named_delta\s*=\s*(-?\d+)", sblob[s])
        if vs:
            _deltas[s] = [int(x) for x in vs]
    chk(_deltas == {k: [v] for k, v in NAMED_DELTA.items()},
        f"named-delta census drift {_deltas} (want {{76:[3],200:[3]}})")
    chk(sects_with('b28_kai_weapon == "Magnara"') == [76]
        and sects_with('b28_kai_weapon == "Valiance"') == [71, 136, 200, 254]
        and sects_with('b28_kai_weapon == "Illuminatus"') == FN_SECTS
        and sects_with('b28_kai_weapon == "Kaistar"') == FN_SECTS,
        "kai_weapon compare census drift (Magnara76 / Valiance71,136,200,254 / Illum+Kais FN x3ea)")
    for sid in FN_SECTS:
        chk("~ b28_foe_cs_mod = 2" in sblob[sid]
            and "~ b28_foe_cs_mod = 3" in sblob[sid]
            and '{ b28_kai_weapon == "Valiance" and (b28_has_gm(KaiAlchemy) == 1 or b28_has_gm(MagiMagic) == 1):' in sblob[sid],
            f"sect{sid} FN foe block drift (want +2/+2/+3 conditional frags)")
    chk("combat_temp(" not in blob, "combat_temp callers present (want 0)")
    chk(all(f"~ temp fired{s} = b28_use_arrow()" in sblob[s] for s in ONSET_SPEND)
        and all(0 <= sblob[s].find("b28_use_arrow()") < sblob[s].find("-> combat(") for s in ONSET_SPEND),
        "onset spend order drift (want spends77/174 x1ea before calls)")
    chk(rules_clean.count("=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===") == 1
        and rules_clean.count("=== function b28_clear_combat_flags() ===") == 1
        and rules_clean.count("=== function b28_effective_cs(immune_mb) ===") == 1
        and rules_clean.count("=== b28_offer_potions ===") == 1
        and "=== b28_offer_laumspur ===" not in rules_clean,
        "rules combat clone frag drift (want combat/clear/effective_cs/offer_potions x1ea, no laumspur offer knot)")
    _ci = rules_clean.find("=== combat(name")
    _cj = rules_clean.find("~ temp foe_end", _ci) if _ci >= 0 else -1
    _entry = rules_clean[_ci:_cj if _cj >= 0 else _ci + 3000] if _ci >= 0 else ""
    chk("~ b28_kai_surge = 0" in _entry,
        "combat entry-window drift (want surge reset in entry)")
    chk(rules_clean.count("~ b28_drink_laumspur_potion()") == 1
        and rules_clean.count("~ b28_drink_klorva()") == 1
        and rules_clean.count("b28_has_kirusami") == 4
        and rules_clean.count("{ b28_has_kirusami == 1 and b28_kai_weapon_loss == 0:") == 1
        and rules_clean.count("{ b28_has_angsei == 1:") == 1,
        "drink/Kirusami/Angsei reader drift (want callers x1ea + Kirusami/Angsei readers)")
    def _fnseg(_hdr):
        _i = rules_clean.find("=== function " + _hdr)
        if _i < 0:
            return ""
        _j = rules_clean.find("\n=== ", _i + 10)
        return rules_clean[_i:_j if _j > 0 else len(rules_clean)]
    chk(_fnseg("b28_drink_laumspur_potion").count("lw_end + 4") == 1
        and _fnseg("b28_drink_klorva").count("lw_end + 6") == 1,
        "potion heal drift (want Laumspur +4 / Klorva +6 x1ea)")
    chk(rules_clean.count("{ gold > 50:") == 2
        and rules_clean.count("~ gold = 50") == 2
        and rules_clean.count("{ gold < 0:") == 2,
        "gold clamp drift (want cap50 x2 + floor0 x2 in gain/pay)")

    # --- RNT31 -----------------------------------------------------------------
    roll_sects = sorted(s for s in sblob if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL, f"roll_rnt census drift {roll_sects} (want RNT31)")
    chk(sorted(RNT_SILENT + RNT_LOUD) == RNT_ALL and len(RNT_SILENT) == 27 and len(RNT_LOUD) == 4,
        "silent27/loud4 partition drift (want 27+4=31 disjoint)")
    for sid in RNT_ALL:
        chk(sblob[sid].count("roll_rnt()") == 1,
            f"sect{sid} roll_rnt() call count drift (want x1)")
        chk([int(x) for x in DIV.findall(sblob[sid])] == RNTDIVS[sid],
            f"sect{sid} RNT band diverts drift (want {RNTDIVS[sid]})")
    for sid, want_bands in sorted(RNT_BANDS.items()):
        chk([int(x) for x in re.findall(r"roll\d*\s*<=\s*(\d+)", sblob[sid])] == want_bands,
            f"sect{sid} RNT band boundaries drift (want {want_bands})")
    for sid in RNT_LOUD:
        chk(not re.findall(r"roll\d*\s*<=\s*\d+", sblob[sid]),
            f"loud sect{sid} band present (want 0: picked-number form)")
    for sid, frags in sorted(RNT_MODS.items()):
        chk(all(f in sblob[sid] for f in frags),
            f"sect{sid} RNT mod frags drift (want {frags})")
    for sid in RNT_ALL:
        if sid not in RNT_MODS and sid not in RNT_LOUD:
            chk(not re.findall(r"(?m)^\s*~ roll\d*\s*=\s*roll\d*\s*[+-]", sblob[sid]),
                f"sect{sid} bare RNT mod line present (want 0)")
    chk("~ temp loss218 = 4" in sblob[218] or "~ loss218 = 2" in sblob[218],
        "sect218 loud parity drift")
    chk("~ temp win234 = roll234" in sblob[234]
        and "~ temp ren234 = win234 * 10" in sblob[234]
        and "~ temp gc234 = b28_gain_gold(win234)" in sblob[234]
        and "-> sect268" in sblob[234] and "-> sect124" in sblob[234],
        "sect234 loop-skip shape drift (want Ren x10 gain + choices ->268/124)")
    chk("{ b28_has_gm(Deliverance) == 0:" in sblob[275] and "~ loss275 = loss275 + 2" in sblob[275],
        "sect275 loud Deliverance drift")

    # --- Gated82 ------------------------------------------------------------------
    cond_of = {}
    for s, c, t in gated:
        cond_of.setdefault((s, t), []).append(c)
    chk(len(gated) == 82 and len(set(s for s, _c, _t in gated)) == 47,
        f"gated census {len(gated)} legs/{len(set(s for s, _c, _t in gated))} sects (want 82/47)")
    chk(sum(len(v) for v in GATED_GROUPS.values()) == 82,
        "gated groups partition drift (want sum 82)")
    for gname, glegs in sorted(GATED_GROUPS.items()):
        got = sorted((s, t) for s, c, t in gated if _classify(c) == gname)
        chk(got == sorted(glegs),
            f"gated class {gname} drift got {got} want {sorted(glegs)}")
    _occ = {}
    for _s, c, _t in gated:
        for tok in re.findall(r"b28_has_gm\((\w+)\)", c):
            _occ[tok] = _occ.get(tok, 0) + 1
    chk(_occ == EXP_OCC, f"GM token occ drift {_occ} (want {EXP_OCC})")
    for leg, cwant in sorted(COND_LOCK.items()):
        chk(cond_of.get(leg) == [cwant],
            f"gated cond lock {leg} drift {cond_of.get(leg)} (want {cwant!r})")
    _gated_death = [(s, t) for s, _c, t in gated if t in DEATH_TERMS]
    chk(_gated_death == [],
        f"gated->death-terminal census {_gated_death} (want []: sect100->294 gated leg targets non-terminal sect294, terminals are [23,93,226,271,300])")
    _fully = sorted(s for s in tables if edges.get(s) and all(c is not None for _t, c in edges[s]))
    chk(_fully == [27], f"fully-gated knots {_fully} (want [27] retained legs)")

    # --- Bow ----------------------------------------------------------------------
    chk(sorted((s, t) for s, _c, t in gated if _classify(_c) == "bow") == sorted(BOW_LEGS),
        "bow fire legs drift (want x7)")
    chk(sects_with("b28_use_arrow()") == BOW_ALL_SPEND,
        f"bow spend census drift {sects_with('b28_use_arrow()')} (want {BOW_ALL_SPEND})")
    chk(all(sblob[s].count("b28_use_arrow()") == 1 for s in BOW_ALL_SPEND),
        "bow spend count drift (want x1 per spend sect)")
    chk(all(sblob[s].count("b28_fire_atonement()") == 1 for s in ATONEMENT_SPEND)
        and sects_with("b28_fire_atonement()") == ATONEMENT_SPEND,
        "Atonement spend drift (want sects6/65 x1ea)")
    chk(sects_with("b28_has_arrow_of_atonement = 1") == ATONEMENT_RETRIEVE + [267],
        "Atonement restore/take drift (want restores79/162 + take267)")
    chk("b28_use_arrow()" not in sblob[261] and "b28_fire_atonement()" not in sblob[261],
        "draw sect261 spend present (want 0)")
    chk("b28_arrows >= 2" not in blob, "BOW >=2 gate present (want 0 in B28)")
    chk(rules_clean.count("function b28_bow_held()") == 1
        and rules_clean.count("function b28_use_arrow()") == 1
        and rules_clean.count("function b28_fire_atonement()") == 1
        and rules_clean.count("~ b28_arrows = b28_arrows - 1") == 1,
        "rules bow helper defs drift (want x1ea + decrement x1)")

    # --- Danger / notice / meals / gold / healing ----------------------------------
    chk(sects_with("(Danger!)") == [],
        "danger (Danger!) present (want 0: danger_contents census-empty)")
    chk(sects_with("without Kai-alchemy, Grand Nexus or Sabito Root") == [168]
        and sblob[168].count("without Kai-alchemy, Grand Nexus or Sabito Root") == 1
        and "-> sect23" in sblob[168],
        "notice sect168 drift (want warning x1 only, leg ->23 ungated)")
    chk(sects_with("= b28_require_meal()") == MEAL_GH
        and all(sblob[s].count("= b28_require_meal()") == 1 for s in MEAL_GH),
        f"forced-meal census drift (want {MEAL_GH} x1ea)")
    chk("b28_require_meal_forced" not in blob and "b28_require_meal_forced" not in rules_clean,
        "require_meal_forced present (want 0: GH-exempt form only)")
    _mi = rules_clean.find("=== function b28_require_meal()")
    _mj = rules_clean.find("=== function b28_drink_laumspur_potion()", _mi) if _mi >= 0 else -1
    _meal_seg = rules_clean[_mi:_mj] if _mi >= 0 and _mj > _mi else ""
    chk(_meal_seg.count("b28_last_starve = 3") == 1 and _meal_seg.count("{ lw_dead == 1:") == 1,
        "starve-3 drift in b28_require_meal (want last_starve=3 x1 + dead guard)")
    chk(sblob[124].count("- (shop124)") == 1
        and sblob[124].count("b28_pay_gold(1)") == 3
        and sblob[124].count("gold >= 1") == 3
        and sblob[124].count("-> shop124") == 3
        and "-> sect268" in sblob[124],
        "shop124 drift (want loop x1, pays 1GC x3, gates gold>=1 x3, leave ->268)")
    chk(sblob[192].count("- (trade192)") == 1
        and sblob[192].count("b28_pay_gold(4)") == 3
        and sblob[192].count("b28_pay_gold(10)") == 1
        and sblob[192].count("b28_lose_one_special()") == 1
        and "-> sect20" in sblob[192],
        "trade192 drift (want tunnel x1, pays 4GC x3 + 10GC x1, swap x1, leave ->20)")
    chk(sblob[8].count("~ temp pre8 = gold") == 1
        and sblob[8].count("~ gold = gold / 2") == 1,
        "half-loss sect8 drift (want snapshot + floor-half x1ea)")
    chk(sects_with("b28_gain_gold(") == [234] and sects_with("b28_pay_gold(") == [124, 192],
        "gold gain/pay sect census drift (want gain[234] pay[124,192])")
    chk(not any(c.startswith("gold >=") for _s, c, _t in gated),
        "gold-gated leg present (want 0: shop/trade gates are tunnel-internal, not sect legs)")
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in sblob)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in sblob)
    ntick = blob.count("~ b28_curing_tick(0)")
    chk((h0, h1, ntick) == (273, 27, 273),
        f"healing/curing census {h0}/{h1}/{ntick} (want 273/27/273)")
    _h0s = {s for s in sblob if "~ end_section_healing(0)" in sblob[s]}
    _h1s = {s for s in sblob if "~ end_section_healing(1)" in sblob[s]}
    chk(not (_h0s & _h1s), "healing(0)/healing(1) overlap present (want disjoint)")
    for sid in sorted(sblob):
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b28_curing_tick(0)") == want,
            f"sect{sid} curing tick count drift")

    # --- Media36 ----------------------------------------------------------------------
    p4mod = _load_mod("b28_enrich_p4_p6", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20
        and sum(len(v) for v in p4mod.INSERT_MAP.values()) == 16
        and len(p4mod.INSERT_MAP) == 16,
        "media map census drift (want 20 ill + 16 small placements/16 sects = 36)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 36 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 36/32)")
    chk(set(img_lines) == ({"ill%d.png" % i for i in range(1, 21)}
                           | {"small%d.png" % i for i in range(1, 13)}),
        "IMAGE set != ill1..20+small1..12")
    for n_ill, s_id in sorted(p4mod.LARGE_MAP.items()):
        chk(sblob[s_id].count(f"# IMAGE: ill{n_ill}.png") == 1,
            f"ill{n_ill} placement drift (want sect{s_id} x1)")
    for s_id, lst in sorted(p4mod.INSERT_MAP.items()):
        for fn0, _k, _kind in lst:
            chk(sblob[s_id].count(f"# IMAGE: {fn0}") == 1,
                f"{fn0} placement drift (want sect{s_id} x1)")
    _want_img = Counter()
    for _n, _s in p4mod.LARGE_MAP.items():
        _want_img[f"ill{_n}.png"] += 1
    for _lst in p4mod.INSERT_MAP.values():
        for _fn, _k, _kd in _lst:
            _want_img[_fn] += 1
    chk(Counter(img_lines) == _want_img, "chunk IMAGE counter drift vs p4 maps")
    for png in sorted(set(img_lines)):
        fp = FULL / png
        chk(fp.exists() and fp.stat().st_size > 0,
            f"media file {png} missing/empty in build/full")
    cov = FULL / "cover.jpg"
    chk(cov.exists() and cov.stat().st_size > 0, "cover.jpg missing in build/full")
    if cov.exists():
        data = cov.read_bytes()
        dims = None
        if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
            dims = struct.unpack(">II", data[16:24])
        elif data[:2] == b"\xff\xd8":
            i = 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    break
                mk = data[i + 1]
                if mk in (0xC0, 0xC2):
                    dims = (struct.unpack(">H", data[i + 5:i + 7])[0],
                            struct.unpack(">H", data[i + 7:i + 9])[0])
                    break
                i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
            if dims is not None:
                dims = (dims[1], dims[0])
        chk(dims == (480, 800), f"cover dims {dims} (want 480x800)")

    # --- Wizard tiers (rules) ------------------------------------------------------------
    for _c, _disc, _gwm, _rank, _csmin, _csmax, _endmin, _endmax in TIERS:
        chk(rules_clean.count(f"~ b28_wiz_completions = {_c}") == 1,
            f"wiz_completions={_c} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b28_disc_quota = {_disc}") == 1,
            f"disc_quota={_disc} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b28_gwm_quota = {_gwm}") == 1,
            f"gwm_quota={_gwm} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b28_rank_level = {_rank}") == 1,
            f"rank_level={_rank} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b28_cs_min = {_csmin}") == 1,
            f"cs_min={_csmin} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b28_cs_max = {_csmax}") == 1,
            f"cs_max={_csmax} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b28_end_min = {_endmin}") == 1,
            f"end_min={_endmin} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b28_end_max = {_endmax}") == 1,
            f"end_max={_endmax} tilde assign drift (want x1)")
    chk("VAR b28_rank_level = 5" in rules_clean
        and "VAR b28_wiz_completions = 0" in rules_clean
        and "VAR b28_disc_quota = 5" in rules_clean
        and "VAR b28_gwm_quota = 1" in rules_clean
        and "VAR b28_cs_min = 25" in rules_clean
        and "VAR b28_cs_max = 34" in rules_clean
        and "VAR b28_end_min = 30" in rules_clean,
        "wizard VAR defaults drift")
    for frag, _want in (("{ b28_rank_level >= 6:", 1), ("{ b28_rank_level >= 7:", 1),
                        ("{ b28_rank_level >= 8:", 1), ("{ b28_rank_level >= 9:", 1),
                        ("{ b28_rank_level >= 10:", 1), ("{ b28_rank_level >= 11:", 1),
                        ("{ b28_rank_level >= 12:", 5)):
        chk(rules_clean.count(frag) == _want,
            f"rank helper frag {frag!r} drift (want x{_want})")
    chk("function b28_is_sun_thane()" in rules_clean
        and "function b28_is_sun_lord()" in rules_clean
        and "function b28_rank()" not in rules_clean,
        "sun helper defs drift (want sun_thane+sun_lord present; b28_rank dead helper absent)")
    chk("~ b28_rank_level" not in blob and "~ b28_disc_quota" not in blob
        and "~ b28_gwm_quota" not in blob,
        "chunk wizard-state setter present (want 0: rules wizard owns it)")
    chk(re.findall(r"\[Back[^\]]*\][^\n]*->\s*(\w+)", rules_clean) == BACK_TARGETS,
        "wizard Back-chain targets drift (want x27 in order)")
    _vet_seg = ""
    if "- (vet_completions)" in rules_clean:
        _vet_i = rules_clean.index("- (vet_completions)")
        if "- (vet_cs)" in rules_clean[_vet_i:]:
            _vet_seg = rules_clean[_vet_i:rules_clean.index("- (vet_cs)", _vet_i)]
    chk(_vet_seg.count("LIST_COUNT(grand_master) > b28_disc_quota") == 7
        and _vet_seg.count("~ grand_master = ()") == 7
        and len(re.findall(r"~ b28_undo\d+ = \(\)", _vet_seg)) == 84,
        "wizard vet_completions disc shrink drift (want guard/clear x7 + undo writes x84)")
    chk(_vet_seg.count("LIST_COUNT(b28_gwm) > b28_gwm_quota") == 7
        and _vet_seg.count("~ b28_gwm = ()") == 7
        and len(re.findall(r"~ b28_gwm_undo\d+ = \(\)", _vet_seg)) == 56
        and _vet_seg.count("~ b28_sync_new_discs()") == 7,
        "wizard vet_completions GWM shrink+sync drift (want guard/clear/sync x7 + undo writes x56)")
    chk("{ b28_laumspur_potions > 0:" in _fnseg("b28_laumspur_slots()")
        and _fnseg("b28_laumspur_slots()").count("~ return 1") == 1
        and _fnseg("b28_laumspur_slots()").count("~ return 0") == 1,
        "laumspur dose-slot helper drift (want held-return-1 else 0)")
    chk("{ b28_klorva_doses > 0:" in _fnseg("b28_klorva_slots()")
        and _fnseg("b28_klorva_slots()").count("~ return 1") == 1
        and _fnseg("b28_klorva_slots()").count("~ return 0") == 1,
        "klorva dose-slot helper drift (want held-return-1 else 0)")

    # --- Signals28 --------------------------------------------------------------------------
    sig_path = BOOK28 / "ingest_output" / "signals.tsv"
    chk(sig_path.exists(), "ingest signals.tsv missing (run ingest first)")
    if sig_path.exists():
        rows = list(csv.DictReader(read_text(str(sig_path)).splitlines(),
                                   delimiter="\t"))
        book_sig_names = [s["name"] for s in
                          json.loads((BOOK28 / "book.json").read_text(
                              encoding="utf-8"))["signals"]]
        chk(list(rows[0].keys())[1:] == book_sig_names,
            "signals.tsv header != book.json 28-signal order")
        for _name, _want in SIGNALS28.items():
            _got = sum(int(r[_name]) for r in rows)
            chk(_got == _want, f"signal {_name} sum {_got} (want {_want})")
        chk([int(r["id"]) for r in rows if r["rnt"] == "1"] == RNT_ALL,
            "ingest rnt signal list drift (want RNT31)")

    # --- Labels -------------------------------------------------------------------------------
    _long, _digit = [], []
    for sid in sorted(sblob):
        for ln in sblob[sid].splitlines():
            st = ln.strip()
            if not st.startswith("+"):
                continue
            bm = re.search(r"\[([^\]]*)\]", st)
            if not bm:
                continue
            lab = bm.group(1).strip()
            if len(lab) > 85:
                _long.append(sid)
            if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", lab):
                _digit.append(sid)
    chk(not _long, f"choice label >85 chars at sects {sorted(set(_long))}")
    chk(not _digit, f"choice digit-leak label at sects {sorted(set(_digit))}")


    # --- R1 locks: heal-cost tick placement + label census + dead VAR ---
    for _sid, _amt in sorted({29: 1, 98: 3, 210: 1, 241: 2, 285: 1}.items()):
        _lines = [ln.strip() for ln in sblob[_sid].splitlines()]
        _cost = "~ lw_end = lw_end - %d" % _amt
        _ci = [i for i, ln in enumerate(_lines) if ln == _cost]
        chk(len(_ci) == 1 and _ci[0] + 1 < len(_lines)
            and _lines[_ci[0] + 1] == "~ b28_curing_tick(0)",
            f"sect{_sid} R1 heal-cost tick-after-cost drift (want tick at cost+1)")
        chk(f"[tick after heal-cost -{_amt}]" in tables[_sid]
            and tables[_sid].count("b28_curing_tick(0)") == 1,
            f"sect{_sid} R1 heal-cost tick marker drift")
    _lab_re = re.compile(r"^\+\s*(?:\{[^}]*\}\s*)?\[([^\]]*)\]")
    _all_lab = []
    for _sid in sorted(sblob):
        for ln in sblob[_sid].splitlines():
            _m = _lab_re.match(ln.strip())
            if _m:
                _all_lab.append(_m.group(1).strip())
    chk(not [l for l in _all_lab if re.fullmatch(r"Use it(?: \(\d+\))?\.", l)],
        "R1 label census: gated Use-it labels remain (want 0)")
    chk(_all_lab.count("Do not.") == 0, "R1 label census: bare Do-not labels remain (want 0)")
    chk(not [l for l in _all_lab if l.startswith("Do not possess ")],
        "R1 label census: Do-not-possess labels remain (want 0)")
    chk(not [l for l in _all_lab if re.fullmatch(r"(Choose|Decide) not to use (it|them|any of them|any)\.", l)],
        "R1 label census: pronoun choose-not labels remain (want 0)")
    _named_use = sum(_all_lab.count("Use %s." % _nm) for _nm in
                     ("Kai-alchemy", "Magi-magic", "Kai-surge", "Elementalism",
                      "Grand Nexus", "Herbmastery", "Deliverance", "Kirusami"))
    chk(_named_use == 40, f"R1 label census: named Use labels {_named_use} (want 40)")
    chk(_all_lab.count("Use Magi-magic and your Bow.") == 1
        and "Use Magi-magic and your Bow." in sblob[103],
        "R1 label census: sect103 compound bow label drift (want x1)")
    chk(_all_lab.count("Do not fire your Bow or use Kai-alchemy or Magi-magic.") == 3,
        "R1 label census: bow complements want x3 named")
    chk(_all_lab.count("Do not fire your Bow.") == 1,
        "R1 label census: sect160 bare complement want x1 named")
    chk("b28_win_rounds" not in rules and "b28_win_rounds" not in blob,
        "R1 dead VAR: b28_win_rounds must be absent rules+chunks (0 readers)")

    # --- R2 locks: boundary guards + kai-type guard + label round 2 ---
    def _slice(_a, _b):
        _i = rules.find(_a)
        _j = rules.find(_b, _i) if _i >= 0 else -1
        return rules[_i:_j] if _i >= 0 and _j > _i else ""
    _tick = _slice("function b28_curing_tick", "function b28_reset_gear")
    chk(0 <= _tick.find("{ lw_end >= lw_end_max:") < _tick.find("~ lw_end = lw_end + 1"),
        "R2 boundary: Curing tick full-END guard must precede increment")
    _offer = _slice("=== b28_offer_potions ===", "=== combat(")
    chk(_offer.count("{ lw_end >= lw_end_max:") == 2,
        "R2 boundary: offer tunnel full-END guards want entry+loop x2")
    _gwm = _slice("function b28_gwm_with_kai_type", "function b28_curing_tick")
    chk(_gwm.count('{ b28_kai_weapon == "":') == 1
        and _gwm.find('{ b28_kai_weapon == "":') < _gwm.find('{ b28_kai_weapon_type == "Axe"'),
        "R2 boundary: kai-type reader name guard x1 before type checks")
    chk(not any(_all_lab.count(_old) for _old in (
        "Yet to attain this level of Kai Mastery.",
        "Yet to attain the required level of Kai Mastery, or if you choose not to use any.",
        "Have not attained the required rank, or if you should choose not to use them.",
        "Have yet to attain the required rank, or if you choose not to use either of them.",
        "Nor the Backpack Item, or have yet to attain the required level of Kai Mastery.",
        "Neither of these potions.",
        "Do not meet either of the above requirements.",
        "I.e. if you reduce the trapdoor's ENDURANCE points to zero.")),
        "R2 label census: elliptical complement labels remain (want 0)")
    chk(sum(_all_lab.count(_new) for _new in (
        "Do not use Grand Weaponmastery, or have not reached Kai Grand Sentinel.",
        "Do not use Kai-alchemy, or have not attained the rank of Sun Knight.",
        "Do not use Telegnosis, or have not attained the rank of Sun Lord.",
        "Do not use Deliverance, or have not attained the rank of Kai Grand Defender.",
        "Do not use Magi-magic, or have not attained the rank of Sun Lord.",
        "Have not attained the rank of Kai Grand Defender.",
        "Use none of Elementalism, Kai-alchemy or Magi-magic.",
        "Use none of Kai-alchemy, Magi-magic, Kai-surge or Elementalism.",
        "Use neither Kai-surge nor Assimilance.",
        "Use neither Astrology at Sun Thane rank nor Kai-alchemy.",
        "Use none of Kai-alchemy at Sun Thane, Grand Nexus or Sabito Root.",
        "Take neither Laumspur nor the Potion of Klorva.",
        "Meet neither the Sun Knight nor the Kai Grand Defender with Xi-die requirement.",
        "If you reduce the trapdoor's ENDURANCE points to zero.")) == 16,
        "R2 label census: named complement labels want x16 occ")


    # --- TODO 0 ----------------------------------------------------------------------------------
    tot = todo_counts(FULL, CHUNKS)
    chk(sum(tot.values()) == 0, f"TODO census {tot} (want 0)")
    raw_blob = "\n".join(tables[s] for s in sorted(tables))
    chk(raw_blob.count("// TODO(") == 0, "raw // TODO( marker present (want 0)")

    # --- Decisions presence --------------------------------------------------------------------------
    decisions = read_text(BOOK28 / "decisions.log")
    for _tok in ("p1-graph", "p2-gates", "p4-danger", "p5-combat"):
        chk(_tok in decisions, f"decisions.log {_tok} record missing")

    # R5/tunnel-sweep (book28): chunk tunnel-return crash lock. Section
    # knots are entered by normal divert; a bare tunnel-return in a weave
    # branch pops an empty frame stack and crashes inkcpp_cl (B21 R2 / B29
    # R5 class). Legit tunnels live in rules.ink/engine, never in chunks.
    # Audit-only (PATCHES stays {}).
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book28 crash lock)")

    # --- qa_config FINAL locks (QA-GATE) -------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 27 and qacfg["expected_combat_blocks"] == 27
        and qacfg["expected_rnt_knots"] == 31, "qa expects drift (want 27/27/31)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES)
        and qacfg["expected_rnt_list"] == RNT_ALL, "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want [])")
    chk(qacfg["danger_choices"] == {}, "danger_choices drift (want {})")
    chk(qacfg["notice_texts"] == {168: "without Kai-alchemy, Grand Nexus or Sabito Root"},
        "notice_texts drift (want sect168 lock)")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [], "readability_focus drift (want [])")
    chk(qacfg["rnt_mix_skip"] == [] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [234],
        "rnt skips drift (want []/[]/[234])")
    chk(qacfg["directed_test"] == "directed_b28", "directed_test drift (want directed_b28)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == MC_EXPECT, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == MC_ALLOW,
        "mc_allow_midlow drift (want FAILMID27 measured N2000)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")


    # --- R4 locks: FN assign-form setters, trade192 swap guard + quiver
    # arrows print, sect274 named labels, fresh name keep, learn-slot
    # guard, wiz_reset lw presets, not-fired print text ---
    chk(sblob[192].count("{ lost192 == 1:") == 2
        and sblob[192].count("arrows_before192") == 3
        and "Lost {arrows_before192} Arrows with the Quiver. Arrows: 0." in sblob[192],
        "R4 trade192 swap drift (want lost==1 blocks x2 + arrows snapshot/print x3)")
    chk("Hide from the tomb robbers." in sblob[274]
        and "Confront the tomb robbers." in sblob[274]
        and "from them" not in sblob[274] and "Confront them" not in sblob[274],
        "R4 sect274 label drift (want tomb-robbers named x2, pronoun forms x0)")
    chk(rules_clean.count('+ { b28_kai_name != "" } [Keep this name]') == 1,
        "R4 name_stage keep drift (want gated Keep x1)")
    chk(rules_clean.count("{ n < 12:") == 1 and rules_clean.count("{ n < 8:") == 1,
        "R4 learn-slot guard drift (want { n < 12: + { n < 8: x1ea)")
    _wr = _fnseg("b28_wiz_reset")
    chk("~ lw_cs = 25" in _wr and "~ lw_end_max = 30" in _wr and "~ lw_end = 30" in _wr,
        "R4 wiz_reset lw preset drift (want lw_cs25/lw_end_max30/lw_end30 in reset)")
    chk(blob.count("Arrow not fired (no Bow or no Arrows). Arrows:") == 5
        and blob.count("Arrow not fired (no Bow/Quiver/Arrows). Arrows:") == 0,
        "R4 not-fired print drift (want new text x5, old text x0)")

    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)} PATCHES=0")
    print(f"p6: audit checks={gen[0]} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS audit-only final locks (gated82/combat27/RNT31/media36/signals28/TODO0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
