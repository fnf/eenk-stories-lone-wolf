#!/usr/bin/env python3
"""P11 review (audit-only invariants) for Book 13.

Audit-only pass (B12-P11 pattern re-derived): no markers emitted, no
logic/divert change. FAILS LOUD (exit 1) on any invariant break.

Invariants checked (section/stat numbers + code fragments only):
- Structure: 350 knots / 527 sect diverts / 10 terminals; death9 pure
  (game_over only, 0 sect diverts/choices) + victory350 (-> END).
- Orphan raw=[1] only (generated-graph zero-incoming); divert
  preservation vs ingest link graph except the 4 documented P2 riddle
  legs (48->146/26, 158->15, 227->15).
- TODO re-derivation: all 10 initial TODO categories recount 0.
- Combat51 exact variant partition (plain38/temp10/win1/threshold2) +
  qa_config expects/MC exact; RNT35 exact partition (auto8/hand26/
  cost-loud1 sect52).
- Danger3 exact (12/70/268->30 ungated-coded + open siblings) +
  gated->death-terminal legs 0.
- Bow42 disjoint census (fire10 knots/11 legs + erase9 + take3 +
  result7 + FP13, signals bow == 42) + cap6/no-cap10 +
  arrows=>quiver grants + picker [Bow (RNT +3)] x2.
- Gates78 census (GM56 + retained1 + possession10 + bow11, exact leg
  sets + GM per-discipline counts) + fully-gated knots == [187] only.
- Meals12 + Curing tick299 xor heal-post51 (disjoint, union 350).
- Takes loud 60 prints/25 sids (57 TAKES entries + R2 Took-Quiver x3; R1: +77/304
  worn grants; R3: sect66 Alether top-up print) + Leave nets 43/22 sids + offers21;
  loud fixed losses 34 (P9) + sect52 variable.
- pack_cap: toolkit VAR default 8 + rules assignments =10 x2.
- Wizard quota guards present (GM>=4 x4 / GWM>=2 x3 / kit>=5 x1,
  exact regex machine counts).
- Media: ill20 sect map exact + small22 placements position audits
  (13 unique) + build/full PNG/cover presence.
- MC ALLOW37 still valid (qa_config mc_expect/mc_allow exact +
  combat tallies above match).
- R3: exact gate conditions per leg (GM_BY_DISC sets + POSSESSION_COND +
  retained) so condition swaps cannot pass; MC_ALLOW exact list; heal-post
  win-guard x51; worn carried-clears + sect147 erase assignments; sect66
  Alether top-up; sect301 gated post-tunnel print; special-weapon
  equivalences at sect81/243/295; cs_now header snapshots x4; alether
  pending clear; Veteran no-melee warning at vet_review; LARGE_POS.

Idempotent: PATCHES empty (audit-only), rerun clean, writes nothing.
Fails loudly (exit 1) if any invariant missing.
"""
import csv
import importlib.util
import re
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths, strip_ink_comment
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks
RULES = BOOK13 / "rules.ink"
TOOLKIT = Path(__file__).resolve().parents[2] / "engine" / "toolkit.ink"
INGEST_GRAPH = BOOK13 / "ingest_output" / "link_graph.tsv"
SIGNALS = BOOK13 / "ingest_output" / "signals.tsv"

# R: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P11:"

PATCHES = {}

DEATH_TERMS = [30, 42, 46, 99, 134, 166, 232, 294, 321]
TERMINALS = DEATH_TERMS + [350]
DANGER = {12: 30, 70: 30, 268: 30}
DANGER_SIBS = {12: (162, 256), 70: (162,), 268: (162,)}

TODO_CATS = ["1-link-other", "evade-deferred", "evade-rounds", "hand-rnt",
             "immunity", "mech-gold", "mech-item", "mech-meal", "nav-mech",
             "temp-mods"]

COMBAT_PLAIN = [3, 11, 25, 27, 31, 45, 54, 55, 56, 74, 90, 107, 114, 120,
                125, 137, 144, 147, 149, 156, 157, 167, 185, 186, 202, 212,
                216, 225, 237, 258, 262, 263, 275, 283, 301, 302, 315, 345]
COMBAT_TEMP = [47, 86, 131, 221, 243, 272, 291, 295, 325, 339]
COMBAT_WIN = [100]
COMBAT_THRESH = [38, 80]
COMBAT_ALL = sorted(COMBAT_PLAIN + COMBAT_TEMP + COMBAT_WIN + COMBAT_THRESH)

RNT_ALL = [9, 14, 29, 36, 52, 59, 68, 78, 81, 82, 91, 104, 116, 124, 130,
           151, 161, 174, 176, 182, 220, 226, 241, 245, 248, 251, 270, 303,
           305, 307, 313, 319, 330, 331, 336]
RNT_AUTO = [36, 81, 116, 130, 161, 248, 330, 336]
RNT_COST = [52]
RNT_HAND = sorted(set(RNT_ALL) - set(RNT_AUTO) - set(RNT_COST))

MEALS12 = [76, 83, 87, 106, 133, 198, 209, 217, 246, 254, 332, 346]

BOW42 = [21, 29, 31, 39, 42, 43, 72, 96, 98, 99, 104, 132, 145, 147, 157,
         167, 172, 176, 184, 187, 190, 192, 210, 220, 221, 225, 227, 231,
         232, 235, 250, 260, 276, 278, 293, 297, 303, 305, 314, 317, 326,
         340]
BOW_FIRE = [72, 96, 132, 172, 184, 187, 190, 210, 276, 314]
BOW_ERASE = [31, 39, 43, 104, 157, 176, 221, 225, 303]
BOW_TAKE = [21, 227, 340]
BOW_RESULT = [99, 167, 232, 235, 250, 297, 317]
BOW_FP = [29, 42, 98, 145, 147, 192, 220, 231, 260, 278, 293, 305, 326]
BOW1 = "{b13_bow_held() == 1 and b13_has_quiver == 1 and b13_arrows >= 1}"
BOW2 = "{b13_bow_held() == 1 and b13_has_quiver == 1 and b13_arrows >= 2}"
FIRE_LEGS = [
    (72, 176, BOW1), (96, 225, BOW1), (132, 221, BOW1), (172, 176, BOW1),
    (184, 39, BOW1), (187, 31, BOW1), (187, 157, BOW1), (190, 104, BOW1),
    (210, 43, BOW2), (276, 187, BOW1), (314, 39, BOW1),
]
ERASE_COUNTS = {31: 1, 39: 1, 43: 2, 104: 1, 157: 1, 176: 1, 221: 1,
                225: 1, 303: 1}
EXPECTED_INBOUND = {31: [187], 39: [184, 314], 43: [210], 104: [190],
                    157: [187], 176: [72, 172], 187: [276], 221: [132],
                    225: [96], 303: [167]}

GM_LEGS = [(2, 97), (7, 257), (8, 154), (8, 207), (13, 88), (19, 339),
           (37, 76), (62, 209), (65, 80), (72, 264), (72, 334), (79, 67),
           (84, 7), (85, 342), (103, 226), (103, 307), (110, 55),
           (112, 195), (117, 44), (118, 249), (123, 51), (123, 215),
           (140, 56), (142, 324), (148, 80), (150, 91), (153, 124),
           (155, 19), (163, 194), (164, 67), (171, 257), (172, 264),
           (172, 334), (177, 137), (177, 345), (178, 67), (188, 203),
           (190, 144), (190, 185), (192, 326), (194, 80), (198, 67),
           (213, 107), (240, 173), (253, 58), (261, 330), (266, 211),
           (273, 339), (279, 190), (284, 49), (286, 44), (288, 324),
           (289, 107), (300, 236), (318, 151), (348, 107)]
GM_PER_DISC = {"AnimalMastery": 8, "Assimilance": 4, "Deliverance": 1,
               "GrandHuntmastery": 2, "GrandNexus": 7,
               "GrandPathsmanship": 5, "KaiAlchemy": 9, "KaiScreen": 8,
               "KaiSurge": 3, "MagiMagic": 5, "Telegnosis": 5}
POSSESSION_LEGS = [(16, 277), (95, 234), (95, 341), (119, 158),
                   (159, 322), (160, 292), (222, 61), (280, 126),
                   (290, 199), (347, 102)]
RETAINED_LEGS = [(206, 111)]
# R3: exact per-leg gate conditions (a condition swap between legs preserves
# pairs + per-discipline counts, so pairs/counts alone cannot lock these).
GM_BY_DISC = {
    "AnimalMastery": [(8, 207), (19, 339), (62, 209), (84, 7), (140, 56),
                      (150, 91), (273, 339), (318, 151)],
    "Assimilance": [(8, 154), (112, 195), (153, 124), (279, 190)],
    "Deliverance": [(37, 76)],
    "GrandHuntmastery": [(85, 342), (284, 49)],
    "GrandNexus": [(13, 88), (103, 226), (110, 55), (118, 249), (142, 324),
                   (188, 203), (288, 324)],
    "GrandPathsmanship": [(2, 97), (7, 257), (110, 55), (155, 19), (171, 257)],
    "KaiAlchemy": [(72, 264), (103, 307), (123, 215), (172, 264), (177, 137),
                   (190, 185), (192, 326), (253, 58), (261, 330)],
    "KaiScreen": [(117, 44), (163, 194), (213, 107), (266, 211), (286, 44),
                  (289, 107), (300, 236), (348, 107)],
    "KaiSurge": [(65, 80), (148, 80), (194, 80)],
    "MagiMagic": [(72, 334), (123, 51), (172, 334), (177, 345), (190, 144)],
    "Telegnosis": [(79, 67), (164, 67), (178, 67), (198, 67), (240, 173)],
}
ROBE_MASK_COND = ("(b13_has_cener_robe == 1 or b13_has_worn_robe == 1) and "
                  "(b13_has_cener_mask == 1 or b13_has_worn_mask == 1)")
ROBE_MASK_COND_160 = ("(b13_has_cener_mask == 1 or b13_has_worn_mask == 1) and "
                      "(b13_has_cener_robe == 1 or b13_has_worn_robe == 1)")
POSSESSION_COND = {
    (16, 277): "b13_has_baylon_fungi == 1",
    (95, 341): "b13_has_map_mogaruith == 1",
    (95, 234): "b13_has_gold_key == 1",
    (119, 158): ROBE_MASK_COND,
    (159, 322): "has_sommerswerd() == 1",
    (160, 292): ROBE_MASK_COND_160,
    (222, 61): "has_sommerswerd() == 1",
    (280, 126): ROBE_MASK_COND,
    (290, 199): "has_sommerswerd() == 1",
    (347, 102): "b13_has_copper_key == 1",
}
RETAINED_COND = {(206, 111): "b13_has_retained(RetDivination) == 1"}
MC_ALLOW = [11, 25, 27, 31, 38, 45, 47, 54, 56, 80, 86, 90, 100, 114, 120,
            125, 131, 147, 149, 156, 157, 167, 186, 202, 212, 216, 221, 237,
            243, 258, 262, 291, 295, 301, 302, 315, 325]
LARGE_POS = {11: 1, 32: 2, 50: 1, 57: 2, 85: 2, 120: 1, 125: 3, 131: 1, 150: 2,
             160: 3, 182: 1, 200: 1, 214: 2, 222: 1, 238: 1, 266: 3, 283: 3,
             295: 1, 325: 1, 345: 2}
SECT147_ASSIGNS = ["~ b13_has_baylon_fungi = 0", "~ pack = ()", "~ meals = 0",
                   "~ laumspur = 0", "~ healing_potion = 0",
                   "~ laumspur_potion = 0", "~ red_laumspur = 0",
                   "~ b13_has_cener_robe = 0", "~ b13_has_cener_mask = 0",
                   "~ b13_has_copper_key = 0", "~ b13_has_mirror = 0",
                   "~ b13_has_jar_berries = 0", "~ b13_has_tobacco = 0",
                   "~ b13_has_copper_bowl = 0", "~ b13_dose_alether = 0",
                   "~ b13_dose_gallowbrush = 0", "~ b13_dose_sabito = 0",
                   "~ b13_dose_laumwort = 0", "~ b13_dose_oede = 0"]
RIDDLE_EXTRA = {48: [26, 146], 158: [15], 227: [15]}

LOUD_ALL = {2: 1, 6: 3, 16: 2, 22: 4, 26: 2, 48: 2, 51: 6, 65: 12, 92: 5,
            111: 6, 136: 8, 145: 3, 152: 8, 159: 2, 180: 4, 191: 3,
            211: 3, 217: 5, 231: 5, 264: 2, 267: 2, 269: 5, 293: 2,
            298: 4, 299: 4, 316: 6, 329: 8, 343: 6, 344: 10,
            3: 2, 131: 6, 185: 2, 243: 4, 272: 5}

TAKES = [
    (77, "**Took and wore the Cener Robe and Cener Mask (worn, not Backpack).**"), (304, "**Took and wore the Cener Robe and Cener Mask (worn, not Backpack).**"),
    (4, "**Took Cener Robe (Backpack).**"), (4, "**Took Cener Mask (Backpack).**"),
    (4, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (18, "**Took Copper Key (Backpack).**"),
    (21, "**Took Quiver (Special).**"), (21, "**Took {sp21} Arrows. Arrows: {b13_arrows}.**"),
    (53, "**Took Cener Robe (Backpack).**"), (53, "**Took Cener Mask (Backpack).**"),
    (53, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (58, "**Took Jar of Black Berries (Backpack).**"),
    (60, "**Took Cener Robe (Backpack).**"), (60, "**Took Cener Mask (Backpack).**"),
    (60, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (66, "**Took 1 dose of Potion of Alether. Alether: {b13_dose_alether}.**"),
    (66, "**Took {got66} Meals. Meals: {meals}.**"),
    (121, "**Took Restrainer (Special).**"),
    (146, "**Took Map of Mogaruith (Special).**"),
    (227, "**Took {sp227} Arrows. Arrows: {b13_arrows}.**"),
    (227, "**Took {got227} Meals. Meals: {meals}.**"),
    (227, "**Took Mirror (Backpack).**"), (227, "**Took Rope (Backpack).**"),
    (235, "**Took Cener Robe (Backpack).**"), (235, "**Took Cener Mask (Backpack).**"),
    (235, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (239, "**Took {got239} Meals. Meals: {meals}.**"),
    (239, "**Took Copper Key (Backpack).**"),
    (250, "**Took Cener Robe (Backpack).**"), (250, "**Took Cener Mask (Backpack).**"),
    (250, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (253, "**Took Cener Robe (Backpack).**"),
    (253, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (253, "**Took Jar of Black Berries (Backpack).**"),
    (264, "**Took Cener Robe (Backpack).**"), (264, "**Took Cener Mask (Backpack).**"),
    (264, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (286, "**Took Copper Key (Backpack).**"),
    (287, "**Took Gold Key (Special).**"),
    (297, "**Took Restrainer (Special).**"),
    (317, "**Took Cener Robe (Backpack).**"), (317, "**Took Cener Mask (Backpack).**"),
    (317, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (319, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (319, "**Took Pouch of Tobacco (Backpack).**"),
    (319, "**Took Rope (Backpack).**"), (319, "**Took Copper Bowl (Backpack).**"),
    (334, "**Took Cener Robe (Backpack).**"), (334, "**Took Cener Mask (Backpack).**"),
    (334, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
    (340, "**Took {sp340} Arrows. Arrows: {b13_arrows}.**"),
    (340, "**Took {got340} Meals. Meals: {meals}.**"),
    (340, "**Took Mirror (Backpack).**"), (340, "**Took Rope (Backpack).**"),
    (349, "**Took Cener Robe (Backpack).**"), (349, "**Took Cener Mask (Backpack).**"),
    (349, "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**"),
]
TAKE_SIDS = [4, 18, 21, 53, 58, 60, 66, 77, 121, 146, 227, 235, 239, 250, 253,
             264, 286, 287, 297, 304, 317, 319, 334, 340, 349]
LEAVE_SIDS = [4, 18, 21, 53, 58, 60, 66, 121, 227, 235, 239, 250, 253, 264,
              286, 287, 297, 317, 319, 334, 340, 349]

LARGE_MAP = {1: 11, 2: 32, 3: 50, 4: 57, 5: 85, 6: 120, 7: 125, 8: 131,
             9: 150, 10: 160, 11: 182, 12: 200, 13: 214, 14: 222, 15: 238,
             16: 266, 17: 283, 18: 295, 19: 325, 20: 345}
SMALL_MAP = {48: ("small6.png", 1), 61: ("small11.png", 1),
             81: ("small9.png", 1), 98: ("small13.png", 3),
             103: ("small7.png", 3), 113: ("small2.png", 2),
             115: ("small3.png", 2), 158: ("small14.png", 3),
             199: ("small11.png", 1), 208: ("small10.png", 2),
             218: ("small2.png", 1), 226: ("small9.png", 1),
             227: ("small14.png", 6), 240: ("small5.png", 2),
             242: ("small4.png", 2), 265: ("small1.png", 2),
             285: ("small8.png", 2), 307: ("small9.png", 1),
             322: ("small11.png", 1), 340: ("small3.png", 4),
             341: ("small8.png", 3), 350: ("small2.png", 1)}

MC_EXPECT = {"blocks": 51, "knots": 51, "evAllow": 4, "drain": 0,
             "surprise": 0, "capped": 0, "r1": 0, "double": 1, "javek": 0,
             "ally": 0, "carry": 0, "temp": 10, "breath": 0, "oneround": 0,
             "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
             "winbranch": 1, "thresh": 2}


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and f"-> sect{tgt}" in s:
            return s
    return ""


def sdivs(stripped):
    return [int(x) for x in re.findall(r"->\s*sect(\d+)", stripped)]


def jpeg_dims(path):
    """(w, h) from JPEG SOF marker via stdlib only, else None (P6 parity)."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack_from(">HH", data, i + 5)
            return (w, h)
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seglen = struct.unpack_from(">H", data, i + 2)[0]
        if seglen < 2:
            return None
        i += 2 + seglen
    return None


def prose_before_image(knot, fname):
    """Count non-code prose lines before the `fname` IMAGE line (P6 parity)."""
    cnt = 0
    for ln in knot.splitlines():
        s = ln.strip()
        if s == f"# IMAGE: {fname}":
            return cnt
        if not s:
            continue
        if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):
            continue
        cnt += 1
    return None


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
                              draft_hint="run draft.py --book 13 first")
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
    toolkit = read_text(TOOLKIT) if TOOLKIT.exists() else ""
    blob = "".join(sblob.values())
    spec = importlib.util.spec_from_file_location("b13_qa_config",
                                                  BOOK13 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    qacfg = qa.QA

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # Structure: 350 knots / 527 diverts / 10 terminals (9 death + 350).
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    div_total = sum(len(sdivs(v)) for v in sblob.values())
    chk(div_total == 527, f"sect diverts {div_total} (want 527)")
    terminals = sorted(sid for sid, v in sblob.items() if not sdivs(v))
    chk(terminals == TERMINALS, f"terminals {terminals} (want {TERMINALS})")
    for sid in DEATH_TERMS:
        k = sblob.get(sid, "")
        chk(bool(re.search(r"->\s*game_over", k)) and not sdivs(k)
            and not [ln for ln in k.splitlines() if ln.strip().startswith("+")],
            f"sect{sid} death terminal not pure (want game_over only)")
    k350 = sblob.get(350, "")
    chk(bool(re.search(r"->\s*END\b", k350)) and not sdivs(k350)
        and "game_over" not in k350, "sect350 victory terminal drift (want -> END only)")
    # Orphan raw=[1] only + divert preservation vs ingest graph.
    incoming = {}
    for sid, v in sblob.items():
        for tgt in sdivs(v):
            incoming.setdefault(tgt, set()).add(sid)
    orphans = sorted(set(tables) - set(incoming))
    chk(orphans == [1], f"orphans {orphans} (want [1] raw only)")
    chk(qacfg.get("orphan_allow") == [], "qa orphan_allow != [] (want emptied P2)")
    if not INGEST_GRAPH.exists():
        errors.append("ingest link_graph.tsv missing (run ingest first)")
    else:
        raw = {}
        with INGEST_GRAPH.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                try:
                    raw.setdefault(int(row["from"]), set()).add(int(row["to"]))
                except (KeyError, ValueError):
                    continue
        extra = {}
        for sid, v in sblob.items():
            ex = sorted(set(sdivs(v)) - raw.get(sid, set()))
            if ex:
                extra[sid] = ex
        chk(extra == RIDDLE_EXTRA,
            f"diverts not in ingest graph {extra} (want riddle-only {RIDDLE_EXTRA})")
    # TODO re-derivation: every initial category recounts 0.
    counts = todo_counts(FULL, CHUNKS)
    for cat in TODO_CATS:
        chk(counts.get(cat, 0) == 0, f"TODO({cat}) remaining {counts.get(cat, 0)} (want 0)")
    chk(not counts, f"TODO unexpected categories {sorted(counts)} (want none)")
    # Combat51 exact variant partition + qa/MC exact.
    def variant(pat):
        return sorted(sid for sid, v in sblob.items() if re.search(pat, v))
    plain = variant(r"combat\(")
    temp = variant(r"combat_temp\(")
    winb = variant(r"combat_win_branch\(")
    thresh = variant(r"combat_threshold\(")
    capped = variant(r"combat_capped\(")
    chk(plain == COMBAT_PLAIN, f"combat plain {len(plain)} (want 38 exact list)")
    chk(temp == COMBAT_TEMP, f"combat temp {len(temp)} (want 10 exact list)")
    chk(winb == COMBAT_WIN, f"combat win_branch {len(winb)} (want 1 sect100)")
    chk(thresh == COMBAT_THRESH, f"combat threshold {len(thresh)} (want 2 sect38/80)")
    chk(capped == [], f"combat capped {capped} (want 0)")
    comb_all = plain + temp + winb + thresh
    chk(sorted(comb_all) == COMBAT_ALL and len(set(comb_all)) == 51,
        "combat51 partition overlap/union drift (want disjoint 51)")
    chk(qacfg.get("expected_combat_knots") == 51
        and qacfg.get("expected_combat_blocks") == 51
        and qacfg.get("expected_combat_list") == COMBAT_ALL,
        "qa_config combat expects drift (want 51/51 exact list)")
    chk(qacfg.get("montecarlo_enabled") is True, "MC disabled (want enabled)")
    chk(qacfg.get("mc_expect") == MC_EXPECT, "mc_expect changed (want P5 exact)")
    chk(qacfg.get("mc_allow_midlow") == MC_ALLOW, "mc ALLOW != MC_ALLOW exact37 (R3)")
    # RNT35 exact partition 8/26/1.
    rnt = sorted(sid for sid, v in sblob.items() if "roll_rnt()" in v)
    chk(rnt == RNT_ALL, f"RNT knots {len(rnt)} (want 35 exact list)")
    chk(qacfg.get("expected_rnt_knots") == 35
        and qacfg.get("expected_rnt_list") == RNT_ALL,
        "qa_config RNT expects drift (want 35 exact list)")
    chk(sorted(set(RNT_ALL) & set(RNT_AUTO)) == RNT_AUTO
        and len(RNT_HAND) == 26 and RNT_COST == [52],
        "RNT partition constants drift (want auto8/hand26/cost1)")
    for sid in RNT_ALL:
        chk(sblob[sid].count("roll_rnt()") == 1, f"sect{sid} roll_rnt occ !=1")
    for sid in RNT_AUTO + RNT_HAND:
        chk("// silent RNT" in tables.get(sid, ""),
            f"sect{sid} silent RNT marker missing (want 34 silent)")
    chk("~ temp roll = pick52 + 1" in sblob.get(52, "")
        and "**You pick {pick52} (+1).**" in sblob.get(52, "")
        and "**Lost {roll} END. (END:" in sblob.get(52, ""),
        "sect52 cost-loud RNT missing (want pick52+1 + Lost print, R2)")
    chk("// silent RNT" not in tables.get(52, ""), "sect52 silent marker drift (want cost-loud only)")
    # Danger3 exact + ungated + open siblings; gated->death 0 (gated set below).
    chk(qacfg.get("danger_choices") == DANGER,
        f"qa danger_choices drift (want {DANGER})")
    for sid, tgt in sorted(DANGER.items()):
        cl = choice_line(tables.get(sid, ""), tgt)
        chk(cl.startswith("+ [") and "(Danger!)" in cl,
            f"sect{sid} danger leg {tgt} not ungated-coded (want intact)")
        for sib in DANGER_SIBS[sid]:
            chk(choice_line(tables.get(sid, ""), sib).startswith("+ ["),
                f"sect{sid} danger sibling {sib} gated/missing (want open)")
    # Gates78 census by class + exact leg sets + fully-gated [187].
    gated = []
    for sid, v in sorted(sblob.items()):
        for ln in v.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                gated.append((sid, int(re.search(r"->\s*sect(\d+)", s).group(1)), s))
    gated_pairs = sorted((sid, tgt) for sid, tgt, _s in gated)
    chk(len(gated) == 78, f"gated legs {len(gated)} (want 78)")
    chk(not [g for g in gated if g[1] in DEATH_TERMS],
        "gated legs -> pure-death terminals !=0 (want 0)")
    bow_g = sorted((sid, tgt) for sid, tgt, s in gated if "b13_bow_held()" in s)
    gm_g = sorted((sid, tgt) for sid, tgt, s in gated if "b13_has_gm(" in s)
    ret_g = sorted((sid, tgt) for sid, tgt, s in gated
                   if "b13_has_retained(" in s)
    poss_g = sorted(set(gated_pairs) - set(bow_g) - set(gm_g) - set(ret_g))
    chk(bow_g == sorted((s_, t_) for s_, t_, _g in FIRE_LEGS),
        f"bow gated legs {len(bow_g)} (want 11 exact)")
    chk(gm_g == GM_LEGS, f"GM gated legs {len(gm_g)} (want 56 exact)")
    chk(ret_g == RETAINED_LEGS, f"retained gated legs {ret_g} (want {RETAINED_LEGS})")
    chk(poss_g == sorted(POSSESSION_LEGS),
        f"possession gated legs {len(poss_g)} (want 10 exact)")
    chk(sorted(bow_g + gm_g + ret_g + poss_g) == gated_pairs,
        "gated78 classes overlap/union drift (want disjoint 78)")
    per_disc = {}
    for _sid, _tgt, s in gated:
        for d in re.findall(r"b13_has_gm\((\w+)\)", s):
            per_disc[d] = per_disc.get(d, 0) + 1
    chk(per_disc == GM_PER_DISC,
        f"GM per-discipline counts {per_disc} (want exact occ57/56 legs)")
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "->" in ln]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    chk(gated_only == [187], f"fully-gated {gated_only} (want [187] only)")
    # Bow42 disjoint census + signals re-derivation + fire legs + erases.
    parts = [set(BOW_FIRE), set(BOW_ERASE), set(BOW_TAKE), set(BOW_RESULT),
             set(BOW_FP)]
    chk(sum(len(p) for p in parts) == 42
        and set().union(*parts) == set(BOW42) and len(set(BOW42)) == 42,
        "bow42 constants not disjoint union (want 10+9+3+7+13)")
    if not SIGNALS.exists():
        errors.append("ingest signals.tsv missing (run ingest first)")
    else:
        sig_bow = []
        with SIGNALS.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                try:
                    if int(row["bow"]) > 0:
                        sig_bow.append(int(row["id"]))
                except (KeyError, ValueError):
                    continue
        chk(sig_bow == BOW42, f"signals bow {len(sig_bow)} (want 42 exact census)")
    for fsid, ftgt, gate in FIRE_LEGS:
        chk(choice_line(tables.get(fsid, ""), ftgt).startswith("+ " + gate + " ["),
            f"sect{fsid} fire leg {ftgt} gate missing (want strict P9)")
    for sid, cnt in sorted(ERASE_COUNTS.items()):
        chk(sblob.get(sid, "").count("b13_use_arrow()") == cnt,
            f"sect{sid} arrow erase count drift (want {cnt})")
    chk(sum(v.count("b13_use_arrow()") for v in sblob.values()) == 10,
        "arrow erases total !=10 shots/9 knots")
    for tgt, srcs in sorted(EXPECTED_INBOUND.items()):
        chk(sorted(incoming.get(tgt, set())) == srcs,
            f"inbound{tgt} {sorted(incoming.get(tgt, []))} (want {srcs})")
    cap6 = sorted(sid for sid, v in sblob.items() if "6 - b13_arrows" in v)
    chk(cap6 == BOW_TAKE, f"cap6 arrows coding {cap6} (want [21, 227, 340])")
    chk("10 - b13_arrows" not in blob and "b13_arrows < 10" not in blob,
        "cap10 arrow remnant found (want cap6 only)")
    k21 = sblob.get(21, "")
    chk(k21.find("~ b13_has_quiver = 1") >= 0
        and k21.find("~ b13_has_quiver = 1") < k21.find("**Took {sp21} Arrows."),
        "sect21 arrows=>quiver order drift (want quiver grant first)")
    for sid in (227, 340):
        kk = sblob.get(sid, "")
        frag = "**Took {sp%d} Arrows." % sid
        chk(kk.count("~ b13_has_quiver = 1") == 1
            and 0 <= kk.find("~ b13_has_quiver = 1") < kk.find(frag),
            f"sect{sid} arrows=>quiver grant drift (want set inside arrows take)")
    chk(rules.count("[Bow (RNT +3)]") == 2 and "[Bow (RNT +5)]" not in rules,
        "rules Bow picker labels drift (want RNT +3 x2, P9)")
    # Meals12 + Curing299 xor heal-post51.
    meals = sorted(sid for sid, v in sblob.items() if "b13_require_meal()" in v)
    chk(meals == MEALS12, f"meal GH knots {meals} (want 12 exact)")
    chk(rules.count("=== function b13_require_meal") == 1,
        "rules b13_require_meal fn !=1")
    tick = sorted(sid for sid, v in sblob.items() if "b13_curing_tick(0)" in v)
    post = sorted(sid for sid, v in sblob.items()
                  if "offer_b13_laumspur" in v)
    chk(len(tick) == 299 and sum(sblob[s].count("b13_curing_tick(0)") for s in tick) == 299,
        f"Curing ticks {len(tick)} knots (want 299x1)")
    chk(len(post) == 51, f"heal-post {len(post)} (want 51)")
    chk(post == COMBAT_ALL, "heal-post set != combat51 set (want exact)")
    chk(not (set(tick) & set(post)) and sorted(set(tick) | set(post)) == list(range(1, 351)),
        "Curing/heal-post not xor union 350 (want disjoint cover)")
    # Takes loud + nets + offers; loud fixed losses.
    for sid, frag in TAKES:
        chk(frag in sblob.get(sid, ""), f"sect{sid} take loud missing ({frag})")
        chk(bool(sdivs(sblob.get(sid, ""))), f"sect{sid} divert missing (take knot)")
    chk(len(TAKES) == 57, "TAKES constants !=57 (want P2 census + R1 worn grants)")
    chk(blob.count("**Took ") == 60,
        f"Took loud prints {blob.count('**Took ')} (want 60 = 57 + R2 Took-Quiver x3)")
    took_sids = sorted(sid for sid, v in sblob.items() if "**Took " in v)
    chk(took_sids == TAKE_SIDS, f"took sids {took_sids} (want 25 exact R1)")
    chk(blob.count("[Leave it.]") == 43,
        f"Leave nets {blob.count('[Leave it.]')} (want 43)")
    leave_sids = sorted(sid for sid, v in sblob.items() if "[Leave it.]" in v)
    chk(leave_sids == LEAVE_SIDS, f"leave sids {leave_sids} (want 22 exact)")
    chk(blob.count("b13_offer_weapon(") == 21 and blob.count("b13_offer_bow") == 1
        and blob.count("b13_offer_potions") == 2,
        "offer tunnels drift (want weapon21 R1/bow1/potions2)")
    chk("**Already have Map of Mogaruith (Special).**" in sblob.get(146, ""),
        "sect146 forced Map already-have print missing")
    for sid, n in sorted(LOUD_ALL.items()):
        chk("**Lost %d END. (END:" % n in sblob.get(sid, ""),
            f"sect{sid} loud Lost {n} missing (want P9 34)")
    chk("**Lost {roll} END. (END:" in sblob.get(52, ""), "sect52 loud variable missing")
    # P10 consumes preserved (fungi + 157 discard + 297 retrieve + 221 loss).
    chk("~ b13_has_baylon_fungi = 0" in sblob.get(277, "")
        and "Used Baylon" in sblob.get(277, ""), "sect277 fungi consume missing")
    k157 = sblob.get(157, "")
    chk(0 <= k157.find("~ b13_has_bow = 0") < k157.find("-> combat("),
        "sect157 Bow discard not before combat")
    chk("~ b13_has_bow = 0" in sblob.get(221, "")
        and "b13_has_silver_bow = 0" not in blob,
        "sect221 normal-Bow loss / silver-clear drift (want normal only)")
    chk("~ b13_has_bow = 1" in sblob.get(297, "") and "Retrieved Bow." in sblob.get(297, ""),
        "sect297 Bow retrieve missing")
    # pack_cap: toolkit default 8 + rules sets 10 (x2 assignments).
    chk(len(re.findall(r"VAR pack_cap = 8", toolkit)) == 1 and toolkit,
        "toolkit VAR pack_cap = 8 !=1 (want default 8)")
    chk(len(re.findall(r"^VAR pack_cap", rules, re.M)) == 0,
        "rules VAR pack_cap found (want assignments only)")
    chk(len(re.findall(r"~ pack_cap = 10", rules)) == 2,
        "rules ~ pack_cap = 10 assignments !=2 (want x2)")
    # Wizard quota guards: exact regex machine counts in rules.
    for pat, want in ((r"LIST_COUNT\(grand_master\) >= 4", 4),
                      (r"LIST_COUNT\(b13_gwm\) >= 2", 3),
                      (r"kit_picks >= 5", 1),
                      (r"5 - kit_picks", 1),
                      (r"4 - LIST_COUNT\(grand_master\)", 2),
                      (r"2 - LIST_COUNT\(b13_gwm\)", 2)):
        chk(len(re.findall(pat, rules)) == want,
            f"rules quota regex {pat} != {want}")
    arrows6 = [m.start() for m in re.finditer(r"~ b13_arrows = 6", rules)]
    chk(len(arrows6) == 2, "rules wizard arrows=6 grants !=2")
    for pos in arrows6:
        seg = rules[max(0, pos - 60):pos]
        chk("~ b13_has_quiver = 1" in seg,
            "rules arrows=6 grant without quiver set (want arrows=>quiver)")
    # Media: ill20 map exact + small22 positions + build/full presence.
    ill_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: ill"):
                ill_hits.setdefault(s.split(":", 1)[1].strip(), []).append(sid)
    want_ill = {f"ill{n}.png": [sid] for n, sid in LARGE_MAP.items()}
    chk(ill_hits == want_ill, "large ill 1:1 map drift (want 20 exact)")
    for n in range(1, 21):
        png = FULL / f"ill{n}.png"
        chk(png.exists() and png.stat().st_size > 0,
            f"large ill PNG missing/empty in build/full: ill{n}.png")
    small_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small"):
                small_hits.setdefault(sid, []).append(
                    s.split(":", 1)[1].strip())
    want_small = {sid: [fn] for sid, (fn, _k) in SMALL_MAP.items()}
    chk(small_hits == want_small,
        "small placements drift (want 22 exact sids/files)")
    uniq_small = sorted({fn for v in small_hits.values() for fn in v})
    chk(len(uniq_small) == 13, f"small uniques {len(uniq_small)} (want 13)")
    for fn in uniq_small:
        png = FULL / fn
        chk(png.exists() and png.stat().st_size > 0,
            f"small PNG missing/empty in build/full: {fn}")
    for sid, (fn, k) in sorted(SMALL_MAP.items()):
        chk(prose_before_image(tables.get(sid, ""), fn) == k,
            f"sect{sid} small {fn} position want after prose {k}")
    chk(sum(kk.count("// P6: small illustration") for kk in tables.values()) == 22,
        "P6 small markers !=22")
    chk(not any(ln.strip().startswith("# IMAGE: map")
                for txt in tables.values() for ln in txt.splitlines()),
        "map IMAGE found (want 0 skipped v1)")
    cover = FULL / "cover.jpg"
    chk(cover.exists() and jpeg_dims(cover) == (480, 800)
        and cover.stat().st_size >= 50000,
        "cover.jpg drift (want present 480x800)")
    # R1/R2 regression assertions (added R2: behavior the pre-R2 audit did not lock).
    for _sid in (77, 304):
        chk("~ b13_has_worn_robe = 1" in tables.get(_sid, "")
            and "~ b13_has_worn_mask = 1" in tables.get(_sid, ""),
            f"sect{_sid} worn Robe/Mask grant missing (R1)")
    chk("~ b13_has_worn_robe = 1" in tables.get(292, "")
        and "~ b13_has_worn_mask = 1" in tables.get(292, ""),
        "sect292 carried->worn conversion missing (R1)")
    chk("~ b13_has_worn_robe = 0" in tables.get(220, "")
        and "~ b13_has_worn_mask = 0" in tables.get(220, ""),
        "sect220 worn clears missing (R1)")
    chk("b13_has_worn_robe = 0" not in tables.get(147, "")
        and "b13_has_worn_mask = 0" not in tables.get(147, ""),
        "sect147 must keep worn items (R1)")
    _tun = rules[rules.index("=== b13_offer_potions ==="):]
    chk("-> loop" in _tun[:_tun.index("Leave the potions")] and "jar13 == 0" in _tun,
        "potion tunnel loop/top-up missing (R1/R2)")
    chk("\n    ~ eff_delta = 0\n" in rules, "combat_temp timed reset missing (R1)")
    chk("auto == 1 and foe_end > threshold" in rules, "threshold auto fall-through missing (R1)")
    chk("LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0" in rules,
        "unarmed-mastery unconditional undo missing (R1)")
    chk(rules.count("Swapped Silver Bow of Duadon for") == 2,
        "Silver Bow swap legs !=2 (R1)")
    chk(rules.count("~ b13_alether_active = b13_alether_pending") == 4,
        "alether entry transfer !=4 combat fns (R2)")
    chk("=== offer_b13_doses_pre ===" in rules
        and rules.count("[Drink Alether.]") == 1
        and rules.count("[Drink Laumwort.]") == 2
        and rules.count("[Drink Oede.]") == 2
        and "cs + b13_bonus_alether()" in rules,
        "dose drink offers/bonus missing (R2)")
    chk(sum(k.count("-> offer_b13_doses_pre ->") for k in tables.values()) == 51,
        "pre-combat dose offer calls !=51 (R2)")
    chk("{ b13_arrows < 6 }" in tables.get(21, "")
        and "~ b13_has_quiver = 1" in tables.get(21, ""),
        "sect21 arrows cap-gate/quiver grant missing (R2)")
    chk("b13_last_starve = lw_end" in rules
        and "{b13_last_starve}" in tables.get(76, ""),
        "starve actual-delta var missing (R2)")
    chk("**You pick {pick52} (+1).**" in tables.get(52, ""),
        "sect52 raw-pick print missing (R2)")
    chk("[Have a Cener Robe and a Cener Mask.]" in tables.get(119, ""),
        "sect119 carried-or-worn label missing (R2)")
    chk(rules.count("**You fall! Foe -{eloss}.**") == 4
        and "Foe -{eloss}. Blow mortal!" not in rules,
        "manual-mode death wording drift (R2)")
    # R3 regression locks: exact gate conditions, win-guards, clears/erase
    # assignments, sect66/301 fixes, weapon specials, cs_now, pending clear,
    # Veteran warning placement, large-ill positions.
    cond_of = {}
    for _sid, _tgt, _s in gated:
        _m = re.search(r"\{\s*(.*?)\s*\}\s*\[", _s)
        cond_of[(_sid, _tgt)] = " ".join(_m.group(1).split()) if _m else ""
    _by_disc = {}
    for (_sid, _tgt), _c in sorted(cond_of.items()):
        for _d in re.findall(r"b13_has_gm\((\w+)\)", _c):
            _by_disc.setdefault(_d, []).append((_sid, _tgt))
    chk(_by_disc == {d: sorted(v) for d, v in GM_BY_DISC.items()},
        f"GM per-leg condition sets drift {_by_disc} (want GM_BY_DISC R3)")
    chk(all(cond_of.get(k) == v for k, v in POSSESSION_COND.items()),
        "possession gate conditions drift (want POSSESSION_COND exact R3)")
    chk(all(cond_of.get(k) == v for k, v in RETAINED_COND.items()),
        "retained gate condition drift (want RETAINED_COND exact R3)")
    _guard = '{combat_result == "win" and lw_dead == 0:'
    for _sid in COMBAT_ALL:
        _k = tables.get(_sid, "")
        chk(_guard in _k
            and _k.index(_guard) < _k.index("-> offer_b13_laumspur ->"),
            f"sect{_sid} heal-post win-guard missing (R3)")
    for _sid in (77, 304, 292):
        chk("~ b13_has_cener_robe = 0" in tables.get(_sid, "")
            and "~ b13_has_cener_mask = 0" in tables.get(_sid, ""),
            f"sect{_sid} carried Robe/Mask clears missing (R3)")
    chk(all(frag in tables.get(220, "") for frag in
            ("~ b13_has_cener_robe = 0", "~ b13_has_cener_mask = 0",
             "~ b13_has_worn_robe = 0", "~ b13_has_worn_mask = 0")),
        "sect220 carried+worn clears incomplete (R3)")
    for _a in SECT147_ASSIGNS:
        chk(_a in tables.get(147, ""), f"sect147 erase assign missing {_a} (R3)")
    chk("(b13_dose_alether > 0 or pack_used() < pack_cap)" in tables.get(66, "")
        and "~ b13_dose_alether = b13_dose_alether + 1" in tables.get(66, ""),
        "sect66 Alether top-up missing (R3)")
    _k301 = tables.get(301, "")
    _gate301 = "{ b13_has_gm(KaiSurge) == 1 and lw_end > 6:"
    chk(_gate301 in _k301
        and _k301.index("-> offer_b13_doses_pre ->") < _k301.index(_gate301)
        < _k301.index("-> combat(")
        and _k301.count("**Kai-surge +10 CS this combat.**") == 1,
        "sect301 gated post-tunnel print missing (R3)")
    chk("{ weapons ? Spear or weapons ? Broadsword or special ? MagicSpear"
        " or has_sommerswerd() == 1:" in sblob.get(81, ""),
        "sect81 special-weapon +2 missing (R3)")
    _wpn243 = ("{ weapons ? Broadsword or weapons ? Spear or weapons ?"
               " Quarterstaff or special ? MagicSpear or has_sommerswerd() == 1:")
    chk(_wpn243 in sblob.get(243, "") and _wpn243 in sblob.get(295, ""),
        "sect243/295 special-weapon -3 missing (R3)")
    chk(rules.count("~ temp cs_now = 0") == 4
        and rules.count("C{cs_now}") == 4
        and rules.count("~ cs_now = b13_effective_cs(immune_mb)\n") == 3
        and rules.count("~ cs_now = b13_effective_cs(immune_mb) + eff_delta") == 1,
        "cs_now header snapshots drift (R3)")
    chk(rules.count("~ b13_alether_pending = 0") == 6,
        "alether pending clears !=6 (transfer4+clear+reset, R3)")
    _vseg = rules[rules.index("- (vet_review)"):rules.index("- (vet_finish)")]
    chk("Warning: no melee Weapons" in _vseg
        and rules.count("Warning: no melee Weapons") == 2,
        "Veteran no-melee warning not at vet_review (R3)")
    _ill2sid = {sid: n for n, sid in LARGE_MAP.items()}
    for _sid, _k in sorted(LARGE_POS.items()):
        chk(prose_before_image(tables.get(_sid, ""), f"ill{_ill2sid[_sid]}.png") == _k,
            f"sect{_sid} large ill position drift (want prose {_k}, R3)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p11: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    print(f"p11: knots350 diverts527 terminals10 death9 victory350 orphans[1] riddle-extra4")
    print(f"p11: combat plain38 temp10 win1 thresh2 capped0 =51; RNT auto8 hand26 cost1 =35")
    print(f"p11: danger3 ungated gated->death0; gates GM56 retained1 possession10 bow11 =78 fully-gated[187]")
    print(f"p11: bow42 partition10/9/3/7/13 legs11 shots10 cap6; meals12 curing299 healpost51 xor350")
    print(f"p11: took60prints/25sids leave43/22sids offers21/1/2 loud34+52; pack_cap toolkit8 rules10x2")
    print(f"p11: R1/R2/R3 locks worn/loops/resets/dose-offers51/starve/pick52/label119/gate-conds/win-guards/cs_now (added R2/R3)")
    print(f"p11: wizard GM>=4x4 GWM>=2x3 kit>=5x1; media ill20 small22/13unique")
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
