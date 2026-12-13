#!/usr/bin/env python3
"""P6 final audit for Book 27 (idempotent, AUDIT-ONLY).

Re-derived for B27 (Dec 11; see decisions.log p6-*). Pattern follows
book26/tools/enrich_p6.py at HEAD (QA-GATE final form), with every
sect number/stat/cond re-censused from the B27 source XHTML, the
post-P5 generated chunks, rules.ink and ingest signals.
PATCHES is EMPTY: P6 coded NO chunk or rules change (B26 P6
precedent). If a future audit finds a genuine live defect it must
fail loud here for a parent ruling, never silently patch in P6.
Everything FAILS LOUD (exit 1) on any invariant break, including
the qa_config FINAL locks (QA-GATE): directed_b27 + MC-on asserts
are the shipped finals (B26 pattern, no unshipped P6-stage holds).

Census families locked (each number re-derived Dec 11; source scan
wins on conflict):

- Structure: 350 sect knots / 551 sect diverts (parser occ);
  BFS-from-1 348/350, unreachable exactly [5, 60], indegree-0
  [1, 5, 60]; terminals 14 (13 death game_over + sect350 ->END);
  orphan_allow [5, 60] with FN6/FN9 unreachable-superfluous
  reasons recorded in decisions.log p1-graph (asserted present).
- Combat11 tuples exact (name/CS/END/immune-final; F1 x3
  [97, 126, 315] immune_mb=1 draft-kept + F3 sect338
  kai_immune setter + immune_mb 0->1 making final x4);
  evade 0/0 at all 11 (sect347 legs pre-combat, ungated);
  companion cs_mod=2 sects37/186/297; named deltas Ulnarias+4
  [97, 315] / Raumas+1 [126] / Valiance+3 [270]; Magnara gate
  sect106 only; claw setters {46:2, 122:1, 248:1, 323:2};
  Omaldro offer tunnel x11 before calls; 0 combat_* variants,
  0 combat_temp callers; win-rounds sect37 <=5 ->256 / >=6 ->105.
- RNT60: roll_rnt() census == expected list, x1 call per sect,
  band divert targets in order exact per sect (RNTDIVS) + band
  upper limits exact (RNT_BANDS); every mod guard/delta exact
  (RNT_MODS, bare sects x0 mod lines); GWM-Bow sect54 +5 (spend
  before roll); parity sects64/293 full even-set frags (R1).
- Gated legs x100 / 60 sects (92 P2 + 6 P4 bow-fire + 2 P5
  win-rounds) cond-class census exact: plain68 / bow6 /
  outcome2 / sunlord5 / guardian3 / sentinel2 / defender1 /
  superior1 / kaiweapon_magnara1 / gold7 / item4, GM token
  occ exact, classifier precedence shared with directed_b27;
  gated->death-terminal legs 0.
- R3 locks: lose_second per-unit walks (Meals/generic pack),
  Poghlam full-END loud branch sects5/175, R1 label lock
  unbracketed-form fix (was vacuous against extracted labels).
- Bow: strict gate {b27_bow_held() == 1 and b27_has_quiver == 1
  and b27_arrows >= 1} x6 fire legs; spends b27_use_arrow()
  x7 releases [6, 54, 172, 173, 253, 284, 312]; draw sects
  [23, 115, 317] + held sect221 spend-free; no >=2 gate.
- Danger {137: 294} + notice {55: ...} P4 locks present
  (sect137 (Danger!) ->294, sect55 entry warning x1);
  meals x8 require_meal; healing(0)=339 / healing(1)=11
  disjoint, curing tick x339 one per healing(0) knot (sects82/102
  tick after -1 cost, R1); starve-3 / robe+toll pays / sects
  155+3,161-5,31-2 frags; sect72 pool incl Flute (R1).
- Media42: ill20 LARGE_MAP 1:1 + small22 INSERT_MAP placements
  (p4 module maps); IMAGE lines 42 occ / 32 distinct;
  all 32 PNGs present nonempty in build/full; cover 480x800.
- Wizard tiers: completions 0-6 -> disc quota 5-11 / GWM quota
  1-7 / rank_level 5-11 tilde assigns x1ea in rules; rank
  helpers >=6/7/8/9 + ==11 Sun Lord (==10 prints x4; dead
  sun_knight/b27_rank helpers absent, R1); Back-chain x27 in
  order (R1); VAR defaults; 0 wizard-state setters in chunks.
- Signals: 28-signal ingest column sums exact (SIGNALS28,
  header order == book.json signals); combat signal 97 vs
  labelled blocks 11, rnt signal == RNT60 list.
- Labels: every '+'-line choice label in chunks <=85 chars +
  digit-free (section-number regex); R1 sweep locks (Use-it /
  bare Do-not / possess / Nor-a-Bow residue x0, Use-X census
  17/12/8/7/2/1/2, explicit Bow complements x3).
- TODO 0 in chunks (todo_counts + raw // TODO( scan).
- qa_config FINAL locks (QA-GATE): expects 11/11/60 + lists,
  orphan [5, 60], danger {137: 294}, notice {55: ...},
  mech []/[], readability [1, 225], rnt skips []/[]/[],
  directed "directed_b27", MC on (mc_expect exact
  11/11/evAllow0/all-else0, mc_allow_midlow FAILMID10,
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
BOOK27 = HERE.parent
FULL = BOOK27 / "build" / "full"
CHUNKS = book_paths(BOOK27).chunks
RULES = BOOK27 / "rules.ink"

MARKER = "// P6:"
PATCHES = {}

COMBAT_TUPLES = {
    33: ("Bhanarian Guards", 37, 40, 0),
    37: ("Bhanarian Roughriders", 38, 41, 0),
    97: ("Sligza", 49, 20, 1),
    126: ("Bavazanur Leader (Winged Agarashi)", 42, 40, 1),
    186: ("Parade Ground Guards", 36, 39, 0),
    270: ("Xanon Leader", 46, 42, 0),
    282: ("Bhanarian Guards & Gunners", 40, 40, 0),
    297: ("Bhanarian Bridge Guards", 32, 30, 0),
    315: ("Sligza", 49, 22, 1),
    326: ("Bhanarian Guards", 37, 40, 0),
    338: ("Captain Gildas (Psychically possessed)", 48, 40, 1),
}
F1 = [97, 126, 315]
F3 = [338]
COMPANION = [37, 186, 297]
NAMED_DELTA = {97: 4, 126: 1, 270: 3, 315: 4}
CLAW_PENALTY = {46: 2, 122: 1, 248: 1, 323: 2}
MEAL_GH = [20, 27, 31, 128, 291, 314, 322, 327]
DEATH_TERMS = [8, 19, 50, 123, 141, 142, 160, 163, 191, 279, 294, 308, 336]
TERMINALS = DEATH_TERMS + [350]
RNT_ALL = [14, 28, 30, 38, 40, 47, 51, 54, 56, 57, 63, 64, 69, 72, 74, 85,
           92, 95, 98, 105, 107, 112, 116, 119, 132, 134, 151, 152, 158,
           164, 168, 169, 177, 178, 183, 194, 196, 212, 219, 222, 224, 230,
           237, 243, 244, 249, 251, 262, 266, 274, 275, 281, 287, 288, 289,
           293, 301, 302, 324, 349]
RNTDIVS = {14: [202, 194], 28: [19, 162], 30: [308, 278, 147],
  38: [142, 198, 44], 40: [213, 176], 47: [77, 209, 163], 51: [259, 216],
  54: [326, 29], 56: [161, 210], 57: [22, 196], 63: [160, 31, 322],
  64: [323, 248], 69: [33, 61], 72: [327, 128], 74: [271, 167],
  85: [293, 64], 92: [33, 61], 95: [207, 331], 98: [8, 211],
  105: [189, 348], 107: [279, 307, 190], 112: [271, 167],
  116: [262, 288], 119: [308, 278, 147], 132: [145, 193], 134: [165, 66],
  151: [337, 101], 152: [52, 131], 158: [195, 39, 275], 164: [25, 208],
  168: [202, 194], 169: [279, 307, 190], 177: [202, 194], 178: [8, 211],
  183: [342, 21], 194: [42, 90], 196: [336, 102, 82], 212: [202, 194],
  219: [123, 254, 300, 192], 222: [8, 211], 224: [315, 276],
  230: [191, 93, 7], 237: [252, 26, 129], 243: [106, 67],
  244: [50, 265, 292], 249: [52, 131], 251: [308, 278, 147],
  262: [195, 39, 275], 266: [88, 185], 274: [186, 121], 275: [293, 64],
  281: [337, 101], 287: [202, 194], 288: [195, 39, 275], 289: [8, 211],
  293: [46, 122], 301: [165, 66], 302: [238, 30], 324: [177, 249],
  349: [234, 99]}
# R1 locks (audit A re-derived coded-vs-source exact): per-sect band
# upper limits in coded order + every roll-mod guard/delta frag.
# Parity sects64/293 carry no <= bands (even-set frag locked in main).
RNT_BANDS = {14: [4], 28: [3], 30: [1, 6], 38: [1, 5], 40: [3],
  47: [3, 8], 51: [5], 54: [4], 56: [5], 57: [4], 63: [2, 7],
  69: [4], 72: [4], 74: [2], 85: [4], 92: [4], 95: [4], 98: [1],
  105: [5], 107: [2, 8], 112: [4], 116: [3], 119: [2, 7], 132: [4],
  134: [3], 151: [4], 152: [4], 158: [3, 6], 164: [6], 168: [4],
  169: [2, 8], 177: [4], 178: [2], 183: [4], 194: [1], 196: [0, 4],
  212: [4], 219: [0, 3, 7], 222: [2], 224: [6], 230: [3, 7],
  237: [3, 6], 243: [4], 244: [1, 5], 249: [4], 251: [3, 8],
  262: [4, 7], 266: [3], 274: [7], 275: [4], 281: [4], 287: [4],
  288: [3, 6], 289: [4], 301: [4], 302: [5], 324: [3], 349: [3]}
RNT_MODS = {28: ['{ b27_has_gm(GrandPathsmanship) == 1:', '~ roll28 = roll28 + 1', '{ b27_has_gm(Telegnosis) == 1:', '~ roll28 = roll28 + 2'],
  30: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll30 = roll30 + 1'],
  38: ['{ b27_has_gm(AnimalMastery) == 1:', '~ roll38 = roll38 + 2'],
  51: ['{ b27_rank_level > 6:', '~ roll = roll + (b27_rank_level - 6)'],
  54: ['{ b27_gwm_bow() == 1:', '~ roll54 = roll54 + 5'],
  56: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll56 = roll56 + 1', '{ lw_end < 16:', '~ roll56 = roll56 - 2', '{ b27_rank_level > 7:', '~ roll56 = roll56 + (b27_rank_level - 7)'],
  63: ['{ b27_has_gm(AnimalMastery) == 1:', '~ roll63 = roll63 + 1', '{ lw_end >= 20:', '~ roll63 = roll63 + 1', '{ lw_end <= 10:', '~ roll63 = roll63 - 1'],
  69: ['{ b27_rank_level > 7:', '~ roll69 = roll69 + (b27_rank_level - 7)'],
  92: ['{ b27_rank_level > 7:', '~ roll92 = roll92 + (b27_rank_level - 7)'],
  95: ['{ b27_has_gm(Assimilance) == 1:', '~ roll95 = roll95 + 3'],
  98: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll98 = roll98 + 1'],
  105: ['{ b27_has_gm(Assimilance) == 1:', '~ roll105 = roll105 + 2', '{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll105 = roll105 + 1'],
  107: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll107 = roll107 + 1'],
  116: ['{ b27_has_gm(Assimilance) == 1:', '~ roll116 = roll116 + 2', '{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll116 = roll116 + 1'],
  119: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll119 = roll119 + 1'],
  132: ['{ b27_has_gm(Assimilance) == 1:', '~ roll132 = roll132 + 1'],
  134: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll134 = roll134 + 1'],
  151: ['{ b27_has_gm(KaiScreen) == 1:', '~ roll151 = roll151 + 3', '{ lw_end <= 15:', '~ roll151 = roll151 - 2'],
  164: ['{ b27_has_gm(KaiScreen) == 1:', '~ roll164 = roll164 + 3'],
  169: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll169 = roll169 + 1'],
  178: ['{ b27_has_gm(Assimilance) == 1:', '~ roll178 = roll178 + 3', '{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll178 = roll178 + 1'],
  194: ['{ b27_has_gm(AnimalMastery) == 1:', '~ roll194 = roll194 + 2'],
  196: ['{ b27_has_gm(Assimilance) == 1:', '~ roll196 = roll196 + 2'],
  219: ['{ b27_has_gm(Assimilance) == 1:', '~ roll219 = roll219 + 2'],
  222: ['{ b27_has_gm(Assimilance) == 1:', '~ roll222 = roll222 + 3', '{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll222 = roll222 + 1'],
  224: ['{ b27_rank_level > 9:', '~ roll224 = roll224 + (b27_rank_level - 9)'],
  230: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll230 = roll230 + 1'],
  237: ['{ lw_end >= 25:', '~ roll237 = roll237 + 1', '{ lw_end <= 15:', '~ roll237 = roll237 - 1'],
  243: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll243 = roll243 + 2'],
  244: ['{ b27_has_gm(Assimilance) == 1:', '~ roll244 = roll244 + 1'],
  251: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll251 = roll251 + 1'],
  266: ['{ b27_rank_level > 7:', '~ roll = roll + (b27_rank_level - 7)'],
  274: ['{ b27_has_gm(GrandPathsmanship) == 1:', '~ roll274 = roll274 + 1', '{ b27_has_gm(Assimilance) == 1:', '~ roll274 = roll274 + 2'],
  281: ['{ b27_has_gm(KaiScreen) == 1:', '~ roll281 = roll281 + 3', '{ lw_end <= 15:', '~ roll281 = roll281 - 2'],
  289: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll289 = roll289 + 1'],
  301: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll301 = roll301 + 1'],
  302: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll302 = roll302 + 1'],
  349: ['{ b27_has_gm(GrandHuntmastery) == 1:', '~ roll349 = roll349 + 2', '{ b27_has_gm(Assimilance) == 1:', '~ roll349 = roll349 + 1']}
BACK_TARGETS = ["choose_path", "vet_completions", "vet_cs", "vet_end",
  "vet_gold", "vet_gold", "vet_disc_review", "vet_disc_review",
  "vet_disc_review", "vet_kai_review", "vet_weapons", "vet_bow",
  "vet_quiver", "vet_pack_rope", "vet_pack_flute", "vet_pack_laumspur",
  "vet_meals", "choose_path", "stats_stage", "name_stage",
  "stats_stage", "stats_stage", "review", "review", "review",
  "review", "review"]
PLAIN_LEGS = [(4, 158), (11, 98), (11, 178), (11, 222), (26, 65), (26, 263),
  (32, 53), (32, 124), (32, 151), (32, 281), (34, 221), (41, 180),
  (41, 214), (41, 319), (53, 151), (53, 281), (55, 182), (55, 235),
  (59, 257), (60, 247), (100, 224), (103, 205), (124, 53), (124, 151),
  (124, 281), (130, 70), (136, 171), (143, 329), (146, 237), (154, 51),
  (154, 135), (154, 266), (170, 32), (179, 27), (197, 120), (200, 75),
  (200, 148), (200, 233), (201, 332), (213, 10), (217, 247), (223, 53),
  (223, 124), (223, 151), (223, 281), (228, 305), (238, 119), (239, 69),
  (239, 92), (239, 267), (252, 65), (252, 263), (268, 340), (271, 199),
  (271, 330), (273, 153), (273, 215), (298, 98), (298, 178), (298, 222),
  (303, 257), (312, 53), (312, 124), (312, 151), (312, 281), (313, 65),
  (313, 263), (334, 318)]
BOW_LEGS = [(32, 312), (223, 312), (239, 115), (245, 317), (271, 23),
            (304, 317)]
OUTCOME_LEGS = [(37, 105), (37, 256)]
SUNLORD_LEGS = [(22, 229), (23, 284), (115, 173), (290, 229), (318, 49)]
GUARDIAN_LEGS = [(22, 111), (290, 111), (317, 6)]
SENTINEL_LEGS = [(240, 183), (272, 113)]
DEFENDER_LEGS = [(261, 333)]
SUPERIOR_LEGS = [(261, 17)]
MAGNARA_LEGS = [(106, 325)]
GOLD_LEGS = [(2, 218), (159, 133), (159, 241), (133, 280), (181, 286), (258, 286),
             (343, 286)]
ITEM_LEGS = [(86, 166), (117, 175), (207, 87), (207, 320)]
GATED_GROUPS = {"plain": PLAIN_LEGS, "bow": BOW_LEGS,
                "outcome": OUTCOME_LEGS, "sunlord": SUNLORD_LEGS,
                "guardian": GUARDIAN_LEGS, "sentinel": SENTINEL_LEGS,
                "defender": DEFENDER_LEGS, "superior": SUPERIOR_LEGS,
                "kaiweapon_magnara": MAGNARA_LEGS, "gold": GOLD_LEGS,
                "item": ITEM_LEGS}
EXP_OCC = {"AnimalMastery": 4, "Assimilance": 4, "Astrology": 3,
           "Bardsmanship": 1, "Deliverance": 2, "Elementalism": 10,
           "GrandHuntmastery": 2, "GrandNexus": 3, "GrandPathsmanship": 3,
           "Herbmastery": 4, "KaiAlchemy": 20, "KaiScreen": 1,
           "KaiSurge": 9, "MagiMagic": 15, "Telegnosis": 1}
BOW_GATE = ("b27_bow_held() == 1 and b27_has_quiver == 1 and "
            "b27_arrows >= 1")
COND_LOCK = {
    (32, 312): BOW_GATE, (223, 312): BOW_GATE, (239, 115): BOW_GATE,
    (245, 317): BOW_GATE, (271, 23): BOW_GATE, (304, 317): BOW_GATE,
    (106, 325): 'b27_kai_weapon == "Magnara"',
    (37, 256): "b27_win_rounds <= 5", (37, 105): "b27_win_rounds >= 6",
    (2, 218): "gold >= 15", (181, 286): "gold >= 12",
    (258, 286): "gold >= 12", (343, 286): "gold >= 16",
    (159, 133): "gold >= 2", (159, 241): "gold >= 2", (133, 280): "gold >= 2",
    (22, 229): "b27_has_gm(Herbmastery) == 1 and b27_is_sun_lord() == 1",
    (318, 49): "b27_has_gm(GrandHuntmastery) == 1 and b27_is_sun_lord() == 1",
    (317, 6): "b27_has_gm(MagiMagic) == 1 and b27_is_guardian() == 1",
    (261, 17): "b27_has_gm(Assimilance) == 1 and b27_is_superior() == 1",
    (261, 333): "b27_has_gm(Elementalism) == 1 and b27_is_defender() == 1",
    (130, 70): "b27_has_gm(AnimalMastery) == 1 or b27_has_eye_of_lhaz == 1",
    (268, 340): "b27_has_gm(Telegnosis) == 1 or b27_has_gm(GrandPathsmanship) == 1",
    (86, 166): "b27_has_red_key == 1",
}
BOW_SPEND_SECTS = [6, 54, 172, 173, 253, 284, 312]
SIGNALS28 = {"combat": 97, "dis_grand_weaponmastery": 1,
  "dis_animal_mastery": 9, "dis_deliverance": 2, "dis_assimilance": 15,
  "dis_grand_huntmastery": 30, "dis_grand_pathsmanship": 9,
  "dis_kai_surge": 12, "dis_kai_screen": 4, "dis_grand_nexus": 6,
  "dis_telegnosis": 2, "dis_magi_magic": 15, "dis_kai_alchemy": 20,
  "dis_curing": 5, "dis_invisibility": 4, "dis_psi_surge": 0,
  "dis_psi_screen": 1, "dis_divination": 2, "rnt": 60, "meal": 14,
  "gold": 15, "item": 82, "evade": 20, "death": 16, "sommerswerd": 0,
  "bow": 44, "shield": 5, "laumspur": 2}
TIERS = [(c, 5 + c, 1 + c, 5 + c) for c in range(7)]  # completions/disc/gwm/rank


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _source_dir():
    cfg = json.loads((BOOK27 / "book.json").read_text(encoding="utf-8"))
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
    for sid in range(1, 351):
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


def _classify(leg, c):
    # Shared precedence with directed_b27 (first match wins).
    if "b27_bow_held()" in c:
        return "bow"
    if "b27_win_rounds" in c:
        return "outcome"
    if "b27_is_sun_lord()" in c:
        return "sunlord"
    if "b27_is_guardian()" in c:
        return "guardian"
    if "b27_is_sentinel()" in c:
        return "sentinel"
    if "b27_is_defender()" in c:
        return "defender"
    if "b27_is_superior()" in c:
        return "superior"
    if 'b27_kai_weapon == "Magnara"' in c:
        return "kaiweapon_magnara"
    if c.startswith("gold >="):
        return "gold"
    if "b27_has_gm(" in c:
        return "plain"
    return "item"


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 27 first (then enrich_p1..p5)")
    if res is None:
        return 1
    patched, skipped = res

    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    sblob = {sid: "\n".join(strip_ink_comment(ln) for ln in txt.splitlines())
             for sid, txt in tables.items()}
    blob = "\n".join(sblob[s] for s in sorted(sblob))
    rules = read_text(RULES)
    rules_clean = "\n".join(strip_ink_comment(ln) for ln in rules.splitlines())
    qacfg = _load_mod("b27_qa_config_p6", BOOK27 / "qa_config.py").QA

    gen = [0]

    def chk(cond, msg):
        gen[0] += 1
        if not cond:
            errors.append(msg)

    def sects_with(frag):
        return sorted(s for s in sblob if frag in sblob[s])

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
    chk(len(tables) == 350 and sorted(tables) == list(range(1, 351)),
        f"knot census {len(tables)} (want 350 sects 1..350)")
    occ_edges = sum(len(v) for v in edges.values())
    chk(occ_edges == 551, f"sect divert occ {occ_edges} (want 551)")
    seen, stack = {1}, [1]
    while stack:
        cur = stack.pop()
        for tgt, _c in edges.get(cur, []):
            if tgt not in seen:
                seen.add(tgt)
                stack.append(tgt)
    chk(len(seen) == 348 and sorted(set(tables) - seen) == [5, 60],
        f"BFS-from-1 {len(seen)} unreach {sorted(set(tables) - seen)} (want 348/[5,60])")
    indeg0 = sorted(s for s in tables
                    if all(s != t for v in edges.values() for t, _c in v))
    chk(indeg0 == [1, 5, 60], f"indegree-0 {indeg0} (want [1,5,60])")
    chk(sorted(s for s in tables if not edges.get(s)) == TERMINALS,
        "terminal census drift (want 13 deaths + 350)")
    for t in DEATH_TERMS:
        chk("game_over" in sblob[t] and not edges.get(t),
            f"sect{t} death-terminal form drift")
    chk(not edges.get(350) and "-> END" in sblob[350],
        "sect350 victory form drift (want -> END only, no sect edges)")
    chk(tables[1].count("// P2: split long") == 1
        and tables[225].count("// P2: split long") == 1,
        "readability split markers drift (want sects1/225 x1ea)")

    # --- Source cross-checks ----------------------------------------------
    src = _source_dir()
    want_stats = {s: (v[1], v[2]) for s, v in COMBAT_TUPLES.items()}
    got_stats = _source_combat_stats(src)
    chk(got_stats == want_stats,
        f"source combat CS/END census drift got {sorted(got_stats.items())} "
        f"want {sorted(want_stats.items())}")
    pick = sorted(s for s in range(1, 351)
                  if "pick a number" in _maintext(src, s).lower()
                  or "random number" in _maintext(src, s).lower())
    chk(pick == RNT_ALL, f"source RNT pick-set drift {pick} (want RNT60)")

    # --- Combat11 ------------------------------------------------------------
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
    chk(got_calls == COMBAT_TUPLES and len(got_calls) == 11,
        f"combat tuple census drift {sorted(got_calls)} (want combat11 exact)")
    chk(not variant_calls, f"combat_* variant calls present {variant_calls} (want 0)")
    chk(sorted(s for s in got_calls if got_calls[s][3] == 1) == [97, 126, 315, 338],
        "immune_mb==1 final census drift (want F1 x3 + F3 sect338)")
    chk(sects_with("~ b27_kai_immune = 1") == F3,
        "kai_immune setter census drift (want sect338 only)")
    chk(sects_with("-> b27_offer_omaldro ->") == sorted(COMBAT_TUPLES),
        "Omaldro offer tunnel census drift (want x11 combat sects)")
    _csmods = {}
    for s in sorted(sblob):
        vs = re.findall(r"b27_combat_cs_mod = (-?\d+)", sblob[s])
        if vs:
            _csmods[s] = [int(x) for x in vs]
    chk(_csmods == {37: [2], 186: [2], 297: [2]},
        f"companion cs_mod census drift {_csmods} (want x3 +2)")
    _deltas = {}
    for s in sorted(sblob):
        vs = re.findall(r"b27_kai_named_delta\s*=\s*(-?\d+)", sblob[s])
        if vs:
            _deltas[s] = [int(x) for x in vs]
    chk(_deltas == {97: [4], 126: [1], 270: [3], 315: [4]},
        f"named-delta census drift {_deltas}")
    chk(sects_with('b27_kai_weapon == "Ulnarias"') == [97, 315]
        and sects_with('b27_kai_weapon == "Raumas"') == [126]
        and sects_with('b27_kai_weapon == "Valiance"') == [270]
        and sects_with('b27_kai_weapon == "Magnara"') == [106],
        "kai_weapon compare census drift (want Ulnarias97/315 Raumas126 Valiance270 Magnara106)")
    chk(all(not sects_with('b27_kai_weapon == "%s"' % w)
            for w in ("Sunstrike", "Kaistar", "Spawnsmite", "Alema",
                      "Firefall", "Illuminatus")),
        "other-seven Kai Weapon compares present (want 0)")
    _claw = {}
    for s in sorted(sblob):
        vs = re.findall(r"b27_claw_kai_penalty = (\d+)", sblob[s])
        if vs:
            _claw[s] = [int(v) for v in vs]
    chk(_claw == {k: [v] for k, v in CLAW_PENALTY.items()},
        f"claw setter census drift {_claw} (want full value lists x1ea)")
    chk("combat_temp(" not in blob, "combat_temp callers present (want 0)")
    chk(not any(s == 347 for s, _c, _t in gated)
        and "-> sect139" in sblob[347] and "-> sect306" in sblob[347],
        "sect347 evade-deferred legs drift (want ungated ->139/306, no combat)")
    chk(rules_clean.count("=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===") == 1
        and rules_clean.count("=== function b27_clear_combat_flags() ===") == 1
        and rules_clean.count("=== function b27_effective_cs(immune_mb) ===") == 1
        and rules_clean.count("=== b27_offer_omaldro ===") == 1
        and rules_clean.count("=== b27_offer_laumspur ===") == 1
        and "~ kai_term = 5 + b27_kai_named_delta - b27_claw_kai_penalty" in rules_clean,
        "rules combat clone frag drift (want combat/clear/effective_cs/offers x1ea + claw term)")
    _entry = rules_clean[rules_clean.index("=== combat(name"):rules_clean.index("~ temp foe_end")]
    chk("~ b27_kai_surge = 0" in _entry and "~ b27_kai_named_delta = 0" not in _entry
        and "~ b27_combat_cs_mod = 0" not in _entry and "~ b27_omaldro_active = 0" not in _entry,
        "combat entry-window drift (want surge reset only; named/cs_mod/omaldro NOT entry-reset)")
    chk(rules_clean.count("{ b27_kai_immune == 1:") == 2
        and "{ b27_has_gm(KaiSurge) == 1 and immune_mb == 0:" in rules_clean,
        "immune reader frags drift (want F3 kai_immune x2 + F1 kai-surge clause)")
    chk(rules_clean.count("~ b27_drink_klorva()") == 1
        and rules_clean.count("b27_laumspur_potions <= 0 and b27_klorva_doses <= 0") == 2
        and "[Drink Klorva.]" in rules_clean,
        "Klorva offer drift (want caller x1 + combined guard x2 + choice, R1)")
    # --- R2 locks: gold clamps, potion amounts, Omaldro/CS, walks, wizard ---
    def _fnseg(_hdr):
        _i = rules_clean.index("=== function " + _hdr)
        _j = rules_clean.find("\n=== ", _i + 10)
        return rules_clean[_i:_j if _j > 0 else len(rules_clean)]
    chk(rules_clean.count("{ gold > 50:") == 2
        and rules_clean.count("~ gold = 50") == 2
        and rules_clean.count("{ gold < 0:") == 2,
        "gold clamp drift (want cap50 x2 + floor0 x2 in gain/pay, R2)")
    chk(_fnseg("b27_drink_laumspur_potion").count("lw_end + 4") == 1
        and _fnseg("b27_drink_klorva").count("lw_end + 6") == 1,
        "potion heal drift (want Laumspur +4 / Klorva +6 x1ea, R2)")
    _ecs = _fnseg("b27_effective_cs")
    chk(_ecs.count("~ cs = cs + 2") == 1
        and _ecs.count("{ b27_omaldro_active == 1:") == 1,
        "Omaldro reader drift (want active +2 x1ea in effective_cs, R2)")
    _ccf = _fnseg("b27_clear_combat_flags")
    chk(_ccf.count("~ b27_kai_bonus = 8") == 1
        and _ccf.count("~ b27_kai_cost = 1") == 1,
        "kai bonus/cost clear drift (want bonus8/cost1 x1ea in clear-flags, R2)")
    chk(all(rules_clean.count("=== function %s() ===" % _h) == 1
            for _h in ("b27_laumspur_potion_slots", "b27_klorva_slots",
                       "b27_omaldro_slots")),
        "dose slot helper drift (want x1ea hand-owned P2 helpers, R2)")
    chk(rules_clean.count("{ LIST_COUNT(grand_master) > b27_disc_quota:") == 6
        and rules_clean.count("{ LIST_COUNT(b27_gwm) > b27_gwm_quota:") == 6
        and rules_clean.count("~ b27_sync_new_discs()") == 13,
        "completions-shrink guard drift (want over-quota tests x6/x6 + sync x13, R2)")
    _wz = _fnseg("b27_wiz_reset")
    chk(_wz.index("b27_reset_gear()") < _wz.index("~ pack_cap = 10")
        and rules_clean.count("~ pack_cap = 10") == 2,
        "wiz_reset order drift (want reset_gear before pack_cap=10; sites x2, R2)")
    def _walk_order(_seg, _names):
        _pos = [_seg.index('~ b27_lost_item = "%s"' % _n) for _n in _names]
        return _pos == sorted(_pos)
    chk(_walk_order(_fnseg("b27_lose_last_pack_item"),
                    ["Omaldro", "Klorva", "Potions of Laumspur", "Flute",
                     "Rope", "Poghlam", "Red Key", "Backpack Item", "Meal"]),
        "lose_last walk order drift (want exact reverse of pack_used, R2)")
    chk(_walk_order(_fnseg("b27_lose_second_pack_item"),
                    ["Red Key", "Poghlam", "Rope", "Flute",
                     "Potions of Laumspur", "Klorva", "Omaldro",
                     "Backpack Item", "Meal"]),
        "lose_second precedence drift (want documented fixed precedence, R2)")
    _ls2 = _fnseg("b27_lose_second_pack_item")
    chk(_ls2.count("~ pos27 = pos27 + meals") == 1
        and _ls2.count("~ pos27 = pos27 + LIST_COUNT(pack)") == 1,
        "lose_second unit-walk drift (want Meals/generic counted per unit, R3)")
    chk(sblob[76].count("[Take Poghlam.]") == 1
        and sblob[76].count("[Take Red Key.]") == 1
        and sblob[205].count("[Pick the Klorva leaves (1 dose).]") == 1
        and sblob[305].count("[Pick the Omaldro berries (1 dose).]") == 1,
        "take/dose tunnel drift (want sects76/205/305 legs x1ea, R2)")
    _fullink = read_text(FULL / "book27_full.ink")
    chk(all(_fullink.count("INCLUDE %s" % _inc) == 1 for _inc in
            ("../../../engine/crt.ink", "../../../engine/toolkit.ink",
             "../../rules.ink", "sections_001_120.ink",
             "sections_121_240.ink", "sections_241_350.ink")),
        "full.ink INCLUDE drift (want engine x2 + rules + chunks x1ea, R2)")

    # --- RNT60 -----------------------------------------------------------------
    roll_sects = sorted(s for s in sblob if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL, f"roll_rnt census drift {roll_sects} (want RNT60)")
    for sid in RNT_ALL:
        chk(sblob[sid].count("roll_rnt()") == 1,
            f"sect{sid} roll_rnt() call count drift (want x1)")
        chk([int(x) for x in DIV.findall(sblob[sid])] == RNTDIVS[sid],
            f"sect{sid} RNT band diverts drift (want {RNTDIVS[sid]})")
    chk("~ roll = roll + (b27_rank_level - 6)" in sblob[51]
        and "b27_rank_level > 6" in sblob[51],
        "sect51 rank-mod drift (want +(rank-6) guard >6)")
    chk("~ roll = roll + (b27_rank_level - 7)" in sblob[266]
        and "b27_rank_level > 7" in sblob[266],
        "sect266 rank-mod drift (want +(rank-7) guard >7)")
    chk("~ roll54 = roll54 + 5" in sblob[54] and "b27_gwm_bow() == 1" in sblob[54],
        "sect54 GWM-Bow +5 mod drift")
    chk(sblob[64].count("- (roll64 == 0 or roll64 == 2 or roll64 == 4 or roll64 == 6 or roll64 == 8):") == 1
        and sblob[293].count("- (roll293 == 0 or roll293 == 2 or roll293 == 4 or roll293 == 6 or roll293 == 8):") == 1,
        "parity even-set frag drift (want full even set x1ea; targets locked by RNTDIVS)")
    for sid, want_bands in sorted(RNT_BANDS.items()):
        chk([int(x) for x in re.findall(r"roll\d*\s*<=\s*(\d+)", sblob[sid])] == want_bands,
            f"sect{sid} RNT band boundaries drift (want {want_bands})")
    chk(not re.findall(r"roll\d*\s*<=\s*\d+", sblob[64])
        and not re.findall(r"roll\d*\s*<=\s*\d+", sblob[293]),
        "parity sects64/293 band present (want 0: even-set form)")
    for sid, frags in sorted(RNT_MODS.items()):
        chk(all(f in sblob[sid] for f in frags),
            f"sect{sid} RNT mod frags drift (want {frags})")
    for sid in RNT_ALL:
        if sid not in RNT_MODS:
            chk(not re.findall(r"(?m)^\s*~ roll\d*\s*=\s*roll\d*\s*[+-]", sblob[sid]),
                f"sect{sid} bare RNT mod line present (want 0)")

    # --- Gated100 ------------------------------------------------------------------
    cond_of = {}
    for s, c, t in gated:
        cond_of.setdefault((s, t), []).append(c)
    chk(len(gated) == 100 and len(set(s for s, _c, _t in gated)) == 60,
        f"gated census {len(gated)} legs/{len(set(s for s, _c, _t in gated))} sects (want 100/60)")
    for gname, glegs in sorted(GATED_GROUPS.items()):
        got = sorted((s, t) for s, c, t in gated if _classify((s, t), c) == gname)
        chk(got == sorted(glegs),
            f"gated class {gname} drift got {got} want {sorted(glegs)}")
    _occ = {}
    for _s, c, _t in gated:
        for tok in re.findall(r"b27_has_gm\((\w+)\)", c):
            _occ[tok] = _occ.get(tok, 0) + 1
    chk(_occ == EXP_OCC, f"GM token occ drift {_occ} (want {EXP_OCC})")
    for leg, cwant in sorted(COND_LOCK.items()):
        chk(cond_of.get(leg) == [cwant],
            f"gated cond lock {leg} drift {cond_of.get(leg)} (want {cwant!r})")
    chk(not any(t in DEATH_TERMS for _s, _c, t in gated),
        "gated->death-terminal leg present (want 0)")

    # --- Bow ----------------------------------------------------------------------
    chk(sects_with("b27_use_arrow()") == BOW_SPEND_SECTS,
        f"bow spend census drift {sects_with('b27_use_arrow()')} (want {BOW_SPEND_SECTS})")
    chk(all(sblob[s].count("b27_use_arrow()") == 1 for s in BOW_SPEND_SECTS),
        "bow spend count drift (want x1 per release sect)")
    chk(0 <= sblob[54].find("b27_use_arrow()") < sblob[54].find("roll_rnt()"),
        "sect54 spend-before-roll order drift")
    chk(all("b27_use_arrow()" not in sblob[s] for s in (23, 115, 317, 221)),
        "draw/held sect spend present (want 0 at 23/115/317/221)")
    chk("b27_arrows >= 2" not in blob, "BOW2 >=2 gate present (want 0 in B27)")
    chk(rules_clean.count("function b27_bow_held()") == 1
        and rules_clean.count("function b27_use_arrow()") == 1,
        "rules bow helper defs drift (want x1ea)")
    chk(rules_clean.count("~ b27_arrows = b27_arrows - 1") == 1,
        "bow spend decrement drift (want x1 in b27_use_arrow)")

    # --- Danger / notice / meals / healing -----------------------------------------
    chk(sects_with("(Danger!)") == [137] and "-> sect294" in sblob[137],
        "danger sect137 drift (want (Danger!) ->294 only)")
    chk(sects_with("without Kai-alchemy or Kai-surge") == [55]
        and sblob[55].count("without Kai-alchemy or Kai-surge") == 1,
        "notice sect55 drift (want warning text x1 only)")
    chk(sects_with("= b27_require_meal()") == MEAL_GH
        and all(sblob[s].count("= b27_require_meal()") == 1 for s in MEAL_GH),
        f"forced-meal census drift (want {MEAL_GH} x1ea)")
    chk("b27_require_meal_forced" not in blob and "b27_require_meal_forced" not in rules_clean,
        "require_meal_forced present (want 0: GH-exempt form only)")
    chk(sblob[2].count("b27_robe_price = 15") == 1
        and sblob[181].count("b27_robe_price = 12") == 1
        and sblob[258].count("b27_robe_price = 12") == 1
        and sblob[343].count("b27_robe_price = 16") == 1,
        "robe price setter drift (want 15/12/12/16 x1ea)")
    chk(sblob[133].count("b27_pay_gold(2)") == 1 and sblob[241].count("b27_pay_gold(2)") == 1
        and sblob[280].count("b27_pay_gold(2)") == 1 and sblob[316].count("b27_pay_gold(1)") == 1,
        "toll/fortune pay drift (want 2GC x3 + 1GC x1)")
    chk(sblob[45].count("b27_pay_gold(3)") == 1
        and sblob[83].count("b27_pay_gold(4)") == 1,
        "robe-trade pay drift (want sect45 pay3 / sect83 pay4 x1ea, R2)")
    chk(sblob[218].count("b27_pay_gold(b27_robe_price)") == 1
        and sblob[286].count("b27_pay_gold(b27_robe_price)") == 1,
        "robe full-price pay drift (want var pay x1ea sects218/286, R2)")
    chk(sblob[31].index("lw_end = lw_end - 2") < sblob[31].index("b27_require_meal()"),
        "sect31 order drift (want lose-2 before meal code, R2)")
    chk(sblob[52].count("No second Backpack item to lose.") == 1
        and "{ pos27 == 1:" not in rules_clean,
        "sect52 second-loss drift (want second-only print, no sole-item fallback, R2)")
    _meal_seg = rules_clean[rules_clean.index("=== function b27_require_meal()"):rules_clean.index("=== function b27_drink_laumspur_potion()")]
    chk(_meal_seg.count("b27_last_starve = 3") == 1 and "{ lw_end > 3:" in _meal_seg
        and _meal_seg.count("{ lw_dead == 1:") == 1
        and _meal_seg.count("b27_has_gm(GrandHuntmastery) == 1") == 1,
        "starve-3 drift in b27_require_meal (want last_starve=3 x1 + guard + dead/GH guards, R2)")
    chk("~ temp rh155 = lw_end + 3" in sblob[155] and "~ lw_end = lw_end - 5" in sblob[161]
        and "~ lw_end = lw_end - 2" in sblob[31],
        "sect155 restore +3 / sect161 loss -5 / sect31 extra -2 drift")
    chk(sblob[175].count("Drank Poghlam. No ENDURANCE restored.") == 1
        and sblob[5].count("Drank Poghlam. No ENDURANCE restored.") == 1
        and sblob[175].count("~ b27_has_poghlam = 0") == 1,
        "Poghlam full-END loud branch drift (want consumed-no-effect print sects5/175, R3)")
    chk(sblob[72].count("[Lose the Flute.]") == 1 and sblob[72].count("[Lose the ") == 7,
        "sect72 lose-pool drift (want Flute choice + 7 Lose-the choices, R1)")
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in sblob)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in sblob)
    ntick = blob.count("~ b27_curing_tick(0)")
    chk((h0, h1, ntick) == (339, 11, 339),
        f"healing/curing census {h0}/{h1}/{ntick} (want 339/11/339)")
    _h0s = {s for s in sblob if "~ end_section_healing(0)" in sblob[s]}
    _h1s = {s for s in sblob if "~ end_section_healing(1)" in sblob[s]}
    chk(not (_h0s & _h1s), "healing(0)/healing(1) overlap present (want disjoint)")
    for sid in sorted(sblob):
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b27_curing_tick(0)") == want,
            f"sect{sid} curing tick count drift")
    for sid in (82, 102):
        _b82 = sblob[sid]
        chk(_b82.find("~ b27_curing_tick(0)") > _b82.find("~ lw_end = lw_end - 1") >= 0,
            f"sect{sid} curing tick order drift (want tick AFTER -1 hurried-healing cost, R1)")

    # --- Media42 ----------------------------------------------------------------------
    p4mod = _load_mod("b27_enrich_p4_p6", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20
        and sum(len(v) for v in p4mod.INSERT_MAP.values()) == 22
        and len(p4mod.INSERT_MAP) == 22,
        "media map census drift (want 20 ill + 22 small placements/22 sects = 42)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 42 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 42/32)")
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
    for _c, _disc, _gwm, _rank in TIERS:
        chk(rules_clean.count(f"~ b27_wiz_completions = {_c}") == 1,
            f"wiz_completions={_c} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b27_disc_quota = {_disc}") == 1,
            f"disc_quota={_disc} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b27_gwm_quota = {_gwm}") == 1,
            f"gwm_quota={_gwm} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b27_rank_level = {_rank}") == 1,
            f"rank_level={_rank} tilde assign drift (want x1)")
    chk("VAR b27_rank_level = 5" in rules_clean
        and "VAR b27_wiz_completions = 0" in rules_clean
        and "VAR b27_disc_quota = 5" in rules_clean
        and "VAR b27_gwm_quota = 1" in rules_clean,
        "wizard VAR defaults drift")
    for frag, _want in (("{ b27_rank_level >= 6:", 1), ("{ b27_rank_level >= 7:", 1),
                        ("{ b27_rank_level >= 8:", 1), ("{ b27_rank_level >= 9:", 1),
                        ("{ b27_rank_level == 10:", 4), ("{ b27_rank_level == 11:", 1)):
        chk(rules_clean.count(frag) == _want,
            f"rank helper frag {frag!r} drift (want x{_want})")
    chk("function b27_is_sun_lord()" in rules_clean
        and "function b27_is_sun_knight()" not in rules_clean
        and "function b27_rank()" not in rules_clean,
        "sun helper defs drift (want sun_lord present; sun_knight/b27_rank dead helpers absent, R1)")
    chk("~ b27_rank_level" not in blob and "~ b27_disc_quota" not in blob
        and "~ b27_gwm_quota" not in blob,
        "chunk wizard-state setter present (want 0: rules wizard owns it)")
    chk(re.findall(r"\[Back[^\]]*\][^\n]*->\s*(\w+)", rules_clean) == BACK_TARGETS,
        "wizard Back-chain targets drift (want x27 in order, R1)")

    # --- Signals28 --------------------------------------------------------------------------
    sig_path = BOOK27 / "ingest_output" / "signals.tsv"
    chk(sig_path.exists(), "ingest signals.tsv missing (run ingest first)")
    if sig_path.exists():
        rows = list(csv.DictReader(read_text(str(sig_path)).splitlines(),
                                   delimiter="\t"))
        book_sig_names = [s["name"] for s in
                          json.loads((BOOK27 / "book.json").read_text(
                              encoding="utf-8"))["signals"]]
        chk(list(rows[0].keys())[1:] == book_sig_names,
            "signals.tsv header != book.json 28-signal order")
        for _name, _want in SIGNALS28.items():
            _got = sum(int(r[_name]) for r in rows)
            chk(_got == _want, f"signal {_name} sum {_got} (want {_want})")
        chk([int(r["id"]) for r in rows if r["rnt"] == "1"] == RNT_ALL,
            "ingest rnt signal list drift (want RNT60)")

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
    _choice_labs = []
    for sid in sorted(sblob):
        for ln in sblob[sid].splitlines():
            st = ln.strip()
            if st.startswith("+"):
                bm = re.search(r"\[([^\]]*)\]", st)
                if bm:
                    _choice_labs.append(bm.group(1).strip())
    chk(not any(l.startswith("Use it") for l in _choice_labs)
        and "Do not." not in _choice_labs
        and not any(l.startswith("Do not possess") for l in _choice_labs)
        and not any(l.startswith("Nor a Bow") for l in _choice_labs),
        "R1 label sweep residue present (want Use-it/Do-not./possess/Nor-a-Bow x0)")
    _use_counter = Counter(l for l in _choice_labs
                           if re.fullmatch(r"Use (Kai-alchemy|Magi-magic|Elementalism|Kai-surge|Assimilance|Bardsmanship|Grand Nexus)\.", l))
    chk(_use_counter == Counter({"Use Kai-alchemy.": 17, "Use Magi-magic.": 12,
                                  "Use Elementalism.": 8, "Use Kai-surge.": 7,
                                  "Use Assimilance.": 2, "Use Bardsmanship.": 1,
                                  "Use Grand Nexus.": 2}),
        f"Use-X label census drift {_use_counter} (want 17/12/8/7/2/1/2)")
    chk(_choice_labs.count("Do not use your Bow or any of them.") == 0
        and _choice_labs.count("Do not fire your Bow or use Kai-alchemy, Magi-magic, Elementalism or Kai-surge.") == 2
        and _choice_labs.count("Do not fire your Bow or use Magi-magic, Kai-alchemy or Elementalism.") == 1
        and _choice_labs.count("Do not fire your Bow or use Kai-alchemy or Magi-magic.") == 1
        and _choice_labs.count("Do not fire your Bow.") == 2,
        "bow complement drift (want named forms sects32/223 x2, 239, 271, 245/304 x2, R2)")
    chk(not any(l in _choice_labs for l in ("Choose not to use it.", "Choose not to use them.", "Choose not to use any of them.")),
        "pronoun complement residue present (want x0, R2)")
    _dupmany = []
    for sid in sorted(sblob):
        _labs = []
        for ln in sblob[sid].splitlines():
            _bm = re.search(r"\[([^\]]*)\]", ln) if ln.strip().startswith("+") else None
            if _bm:
                _labs.append(_bm.group(1).strip())
        if len(_labs) != len(set(_labs)):
            _dupmany.append((sid, "dup"))
        if len(_labs) > 8 and sid not in (72, 80, 311):
            _dupmany.append((sid, "many"))
    chk(not _dupmany, f"all-choice dup/many drift {_dupmany} (want dup x0, many only sects72/80/311 gated tunnels, R2)")

    # --- TODO 0 ----------------------------------------------------------------------------------
    tot = todo_counts(FULL, CHUNKS)
    chk(sum(tot.values()) == 0, f"TODO census {tot} (want 0)")
    raw_blob = "\n".join(tables[s] for s in sorted(tables))
    chk(raw_blob.count("// TODO(") == 0, "raw // TODO( marker present (want 0)")

    # --- Orphan reasons present --------------------------------------------------------------------
    decisions = read_text(BOOK27 / "decisions.log")
    chk("p1-graph" in decisions and "unreachable superfluous" in decisions
        and "FN6" in decisions and "FN9" in decisions,
        "orphan [5,60] reasons (FN6/FN9 unreachable-superfluous) missing from decisions.log")

    # R5/tunnel-sweep (book27): chunk tunnel-return crash lock. Section
    # knots are entered by normal divert; a bare tunnel-return in a weave
    # branch pops an empty frame stack and crashes inkcpp_cl (B21 R2 / B29
    # R5 class). Legit tunnels live in rules.ink/engine, never in chunks.
    # Audit-only (PATCHES stays {}).
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book27 crash lock)")

    # --- qa_config FINAL locks (QA-GATE) -------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 11 and qacfg["expected_combat_blocks"] == 11
        and qacfg["expected_rnt_knots"] == 60, "qa expects drift (want 11/11/60)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES)
        and qacfg["expected_rnt_list"] == RNT_ALL, "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [5, 60], "orphan_allow drift (want [5,60])")
    chk(qacfg["danger_choices"] == {137: 294}, "danger_choices drift (want {137:294})")
    chk(qacfg["notice_texts"] == {55: "without Kai-alchemy or Kai-surge"},
        "notice_texts drift (want sect55 lock)")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [1, 225], "readability_focus drift (want [1,225])")
    chk(qacfg["rnt_mix_skip"] == [] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [],
        "rnt skips drift (want []/[]/[])")
    chk(qacfg["directed_test"] == "directed_b27", "directed_test drift (want directed_b27)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 11, "knots": 11, "evAllow": 0, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 0,
                               "javek": 0, "ally": 0, "carry": 0, "temp": 0,
                               "breath": 0, "oneround": 0, "doubleUncond": 0,
                               "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 0}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == [33, 37, 126, 186, 270, 282, 297, 315, 326, 338],
        "mc_allow_midlow drift (want FAILMID10 measured N2000)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")

    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: audit checks={gen[0]} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS audit-only final locks (gated100/combat11/RNT60/media42/signals28/TODO0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
