#!/usr/bin/env python3
"""P11 review (audit-only invariants) for Book 16.

Audit-only pass (B15-P11 pattern re-derived for B16 numbers): no
markers emitted, no logic/divert change. FAILS LOUD (exit 1) on any
invariant break. PATCHES empty; writes nothing.

Invariants checked (section/stat numbers + code fragments only):
- Structure: 350 knots / 536 divert occurrences (520 distinct at R1; +12
  cannot-buy/refuse branch occurrences sects226/287, distinct unchanged
  edges) / 8 terminals; death7 pure (43/96/134/141/160/313/322,
  game_over only) + victory350 (-> END). Orphans raw [1] only
  (qa orphan_allow []); generated-vs-ingest extra edges exactly
  the 3 coded riddle legs {164:[6], 189:[10], 235:[110]}; reverse
  ingest-only edges 9 occ / 8 sids pre-existing (0 by P9/P10).
- TODO re-derivation: all initial TODO categories recount 0.
- Combat36 knots/37 blocks: plain18 knots, temp18 knots (sect345
  dual-block in both), win_branch1 sect14; 0 threshold/capped/
  surprise/rnt_trap. Flag sects locked (psi-immune 54/123/135/
  267/334, kai-immune 334, kai-half 97/132, deathstaff-active
  345); sect14 win_branch+evade shape; sect345 Deathstaff shape.
- RNT37 partition silent30 (auto10 + hand19 + parity285) + loud7
  (6 draft loud + sect330 arrow-loss); mod fragment families
  restricted to RNT knots (Assimilance/GH/GP/KaiSurge/gm-count/
  rank-formulas/KaiAlchemy+KaiScreen/RunicDisc/Somm-negative/
  Korlinium-guard/END-bands/GWM-Bow-fired/KaiAlchemy+SunKnight/
  parity); skips mix [2,74,285], unit [121,330], bespoke [].
- Danger1 exact {235:141} ungated-coded + sibling 110 open;
  gated->death 0; notice {} 0 (assert empty).
- Bow43 disjoint census (FIRE14/ERASE8/SPECIAL330/TAKE5 incl
  sect329-coded/RESULT5/FP10, signals bow == 43) + BOW1 x14 legs
  exact + BOW3/BOW2 x0 + entry erases 8x1 positions + fired-gated
  GWM-Bow x3 (120/198/301, +5, thresholds) + cap6/quiver takes
  TAKE5 incl sect329 + picker [Bow (RNT +5)] x2 / no RNT +3 +
  sect330 pick-spend held + Silver Bow sync (0 silver choice
  lines in knots, bow_held includes silver in rules).
- Gates86 same-line sect-leg census by disjoint priority classes
  (bow14 / wield1 / Somm7 / GM-tier20 / GM-plain35 / item9;
  END0/retained0/rank-only0), Guardian-bearing 8 / SunKnight-
  bearing 5 / SunLord-bearing 7 exact, dual-condition legs =
  tier20 (+ bow triple-condition legs 14), fully-gated [].
  P10-fix note: sect21->294 is coded in enrich_p10 (KaiAlchemy
  plain gate, label kept verbatim, siblings ->169/->108 open);
  the original P11 gates85/GM-plain34 + sect21-open lock is
  superseded (see decisions.log p10-fix-sect21/p11-fix).
- Meals24 partition (GH-hunt8 / forced-gains3 / list-takes4 /
  give122 / restore-only335 / FP7; signals meal == 24) + explicit
  restores actual-delta 8 [46,58,89,117,155,207,293,335] +
  Curing tick314 == healing(0) set (b16_curing_tick(0) form) +
  Laumspur/Alether/Wine 0-machinery + healing overlap [].
- Loud census: code Took prints 49/15 sids + named Leave labels 28 /
  named Left prints 25 (6 list sids; R3 exact names, 0 Leave-it) + Fired prints 8/8 + Starved-Lost
  prints 9/8 + Lost prints 41/39 + You-pick prints 7 + Paid
  prints 16/7 + weapon offers 11 (per-sid) + bow offers 3.
- Consumes/silver: knot clear census (Helshezag-destroyed x5,
  Vashna273, BlackToken316, Deathstaff350; silver/quiver
  clears 0ea, plain-Bow clears [109,308] (R1); sect82 LIST-only erase), sect329 takes
  guarded, Sack wiring (rules VAR/pack_used/lose-pool/reset).
- WIZ: toolkit pack_cap default 8 + rules assignments =10 x2
  with both-paths ordering (dispatcher + wiz_reset); quotas
  (New GM4/GWM2/kit4, Vet GM7/GWM5); New ranges roll+25/+30/+20
  x2ea; Vet stepper bounds (28-37)/(36-45) floors/ceilings;
  guardian>=5 / sun_knight>=6 / sun_lord>=7 helper fns; retained
  all-10 x2 forms; arrows=6 => quiver x2; reset census (all
  rules VARs assigned in reset segment, all b16_has_* cleared);
  Laumspur grants x2 + drink +4 form + offer tunnel at 3 combat
  win exits; Kika VAR absence (b16_kika 0).
- Media44: IMAGE placements exact map derived at runtime from
  enrich_p6 LARGE_MAP + INSERT_MAP (20 ill + 24 small) + 34
  distinct PNGs present nonempty in build/full + cover
  480x800 + 0 map/ac/crt/random IMAGE lines.
- MC/directed QA-GATE locks (final): montecarlo_enabled True,
  mc_expect exact, mc_allow_midlow ALLOW35 exact, timeouts True /
  evdead False / sword False / dbl False / shield False /
  helm False (helm cs/end 0/0 HELD: temp-flip mean fail, see
  decisions.log qa-gate-armour) / waist False, mc_dbl_rules_cond
  False, directed_test "b16_gm" (QA-GATE flips applied in
  qa_config; locks here).
- Verdict support (generated side): sect236 wielding cond +
  open sibling; sect93 GP-only cond; sect345 dual shape; sect60
  no-hook (no combat call, Plane phrase only at sect72 knot);
  kai-blast/ignited/scion/plane/kika strings 0 in rules; sect65
  legs open; sects21/153/349/271 plain conds; 13 rename labels
  exact + generic Use-it labels 0 book-wide.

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
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks
RULES = BOOK16 / "rules.ink"
TOOLKIT = Path(__file__).resolve().parents[2] / "engine" / "toolkit.ink"
INGEST_GRAPH = BOOK16 / "ingest_output" / "link_graph.tsv"
SIGNALS = BOOK16 / "ingest_output" / "signals.tsv"

# R: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P11:"

PATCHES = {}

DEATH_TERMS = [43, 96, 134, 141, 160, 313, 322]
TERMINALS = DEATH_TERMS + [350]
DANGER = {235: 141}
RIDDLE_EXTRA = {164: [6], 189: [10], 235: [110]}
# Dec 11: 60:[98] + 345:[77] dropped -- sect60->18dotd/sect98 and
# sect345->17tdoi/sect77 are cross-book hrefs, skipped by ingest guard.
REVERSE_INGEST_ONLY = {6: [164], 10: [189], 57: [94], 60: [72],
                       92: [94], 110: [235], 157: [94]}

TODO_CATS = ["1-link-other", "immunity", "mech-gold", "mech-item",
             "mech-meal", "nav-mech", "hand-rnt", "temp-mods"]

# Knot-level variant sets (sect345 is in BOTH plain and temp).
COMBAT_PLAIN = [52, 54, 97, 123, 130, 132, 135, 140, 152, 158, 180,
                216, 254, 267, 268, 304, 334, 345]
COMBAT_TEMP = [11, 36, 39, 48, 99, 103, 118, 142, 206, 208, 229, 232,
               257, 284, 305, 306, 336, 345]
COMBAT_WIN = [14]
COMBAT_ALL = [11, 14, 36, 39, 48, 52, 54, 97, 99, 103, 118, 123, 130,
              132, 135, 140, 142, 152, 158, 180, 206, 208, 216, 229,
              232, 254, 257, 267, 268, 284, 304, 305, 306, 334, 336, 345]
COMBAT_EVADED = [11, 14, 39, 52, 99, 158, 208, 268, 304, 334]
PSI_IMMUNE = [54, 123, 135, 267, 334]
KAI_IMMUNE = [334]
KAI_HALF = [97, 132]

RNT_ALL = [2, 7, 15, 23, 37, 38, 42, 64, 69, 74, 86, 120, 121, 131,
           143, 150, 162, 171, 177, 186, 196, 198, 237, 246, 263, 269,
           282, 285, 290, 296, 301, 316, 321, 330, 331, 337, 341]
RNT_AUTO = [37, 86, 177, 186, 196, 237, 282, 296, 337, 341]
RNT_AUTO_PLAIN = [37, 86, 177, 186, 196, 237, 282, 296, 337]
RNT_HAND = [2, 7, 15, 23, 42, 69, 74, 120, 143, 150, 162, 171, 198,
            246, 263, 269, 301, 316, 331]
RNT_PARITY = [285]
RNT_SILENT = sorted(RNT_AUTO + RNT_HAND + RNT_PARITY)
RNT_LOUD = [38, 64, 121, 131, 290, 321, 330]

MEAL_GH = [91, 112, 159, 207, 222, 248, 297, 347]
MEAL_GAINS = [33, 117, 155]
MEAL_LIST = [188, 247, 289, 293]
MEAL_GIVE = [122]
MEAL_RESTORE_ONLY = [335]
MEAL_FP = [8, 11, 84, 175, 208, 338, 339]
MEAL24 = sorted(MEAL_GH + MEAL_GAINS + MEAL_LIST + MEAL_GIVE
                + MEAL_RESTORE_ONLY + MEAL_FP)
RESTORED = [46, 58, 89, 117, 155, 207, 293, 335]

BOW_FIRE = [5, 29, 56, 88, 106, 136, 165, 167, 200, 241, 253, 259,
            338, 348]
BOW_ERASE = [109, 120, 183, 198, 227, 254, 301, 304]
BOW_SPECIAL = [330]
BOW_TAKE = [24, 188, 247, 289, 329]
BOW_RESULT = [48, 139, 251, 272, 328]
BOW_FP = [55, 82, 129, 180, 215, 236, 243, 255, 294, 323]
BOW43 = sorted(BOW_FIRE + BOW_ERASE + BOW_SPECIAL + BOW_TAKE
               + BOW_RESULT + BOW_FP)
BOW1_TERMS = "b16_bow_held() == 1 and b16_has_quiver == 1 and b16_arrows >= 1"
FIRE_LEGS_BOW1 = [(5, 330), (29, 109), (56, 120), (88, 227), (106, 254),
                  (136, 304), (165, 330), (167, 304), (200, 183),
                  (241, 304), (253, 330), (259, 301), (338, 198),
                  (348, 304)]
EXPECTED_INBOUND = {109: [29], 120: [56], 183: [200], 198: [338],
                    227: [88], 254: [106], 301: [259],
                    304: [136, 167, 241, 348]}
GWM_BOW_THRESH = {120: "{roll <= 6:", 198: "{roll <= 4:", 301: "{roll <= 6:"}

def _gm(d):
    return "b16_has_gm(%s) == 1" % d

GM_PLAIN_BY_DISC = {
    "AnimalMastery": [(8, 281), (338, 15), (339, 281)],
    "KaiScreen": [(16, 346), (242, 68), (245, 126), (265, 78)],
    "Telegnosis": [(17, 201), (146, 201), (173, 221), (227, 201)],
    "GrandPathsmanship": [(93, 243), (172, 102), (230, 302),
                          (249, 102), (317, 102)],
    "KaiAlchemy": [(21, 294), (79, 57), (136, 212), (149, 71), (153, 127),
                   (167, 212), (182, 170), (193, 57), (200, 40),
                   (240, 57), (241, 212), (252, 123), (314, 269),
                   (348, 212), (349, 86)],
    "MagiMagic": [(200, 288), (314, 107)],
    "KaiSurge": [(252, 267)],
    "Deliverance": [(271, 253)],
}
GUARDIAN_LEGS = [(83, 103), (83, 36), (128, 89), (297, 194),
                 (309, 112), (319, 104), (326, 111), (344, 283)]
SUNKNIGHT_LEGS = [(3, 31), (87, 249), (133, 262), (276, 31), (320, 214)]
SUNLORD_LEGS = [(30, 229), (60, 158), (111, 229), (153, 193),
                (205, 229), (283, 229), (349, 237)]
TIER_COND = {}
for _leg, _disc in [((83, 103), "Assimilance"), ((83, 36), "KaiScreen"),
                    ((128, 89), "AnimalMastery"), ((297, 194), "AnimalMastery"),
                    ((309, 112), "GrandHuntmastery"),
                    ((319, 104), "GrandHuntmastery"),
                    ((326, 111), "KaiScreen"), ((344, 283), "KaiScreen")]:
    TIER_COND[_leg] = "%s and b16_is_guardian() == 1" % _gm(_disc)
for _leg, _disc in [((3, 31), "GrandNexus"), ((87, 249), "AnimalMastery"),
                    ((133, 262), "Telegnosis"), ((276, 31), "GrandNexus"),
                    ((320, 214), "GrandNexus")]:
    TIER_COND[_leg] = "%s and b16_is_sun_knight() == 1" % _gm(_disc)
for _leg, _disc in [((30, 229), "KaiSurge"), ((60, 158), "GrandHuntmastery"),
                    ((111, 229), "KaiSurge"), ((153, 193), "Telegnosis"),
                    ((205, 229), "KaiSurge"), ((283, 229), "KaiSurge"),
                    ((349, 237), "GrandHuntmastery")]:
    TIER_COND[_leg] = "%s and b16_is_sun_lord() == 1" % _gm(_disc)
SOMM_LEGS = [(29, 135), (144, 118), (163, 176), (179, 58), (224, 166),
             (260, 321), (295, 166)]
ITEM_COND = {
    (29, 213): "b16_has_deathstaff == 1",
    (34, 94): "b16_has_helshezag == 1",
    (50, 273): "b16_has_vashna == 1",
    (178, 234): "b16_has_black_amulet == 1",
    (204, 20): "b16_has_vashna == 1",
    (204, 81): "b16_has_helshezag == 1",
    (218, 349): "b16_has_black_token == 1",
    (219, 255): "b16_has_runic_disc == 1",
    (243, 55): "b16_has_runic_disc == 1",
}
EXPECTED_COND = {}
for _disc, _legs in GM_PLAIN_BY_DISC.items():
    for _leg in _legs:
        EXPECTED_COND[_leg] = _gm(_disc)
EXPECTED_COND.update(TIER_COND)
for _leg in SOMM_LEGS:
    EXPECTED_COND[_leg] = "has_sommerswerd() == 1"
EXPECTED_COND.update(ITEM_COND)
for _leg in FIRE_LEGS_BOW1:
    EXPECTED_COND[_leg] = BOW1_TERMS
EXPECTED_COND[(236, 308)] = "b16_wielding_bow_or_qs() == 1"

RENAMES = [(17, 201, "Use Telegnosis."), (146, 201, "Use Telegnosis."),
           (149, 71, "Use Kai-alchemy."), (153, 127, "Use Kai-alchemy."),
           (200, 40, "Use Kai-alchemy."), (200, 288, "Use Magi-magic."),
           (227, 201, "Use Telegnosis."), (252, 123, "Use Kai-alchemy."),
           (252, 267, "Use Kai-surge."), (314, 269, "Use Kai-alchemy."),
           (314, 107, "Use Magi-magic."), (338, 15, "Use Animal Mastery."),
           (349, 86, "Use Kai-alchemy.")]

TAKE_SIDS = [24, 33, 57, 92, 94, 117, 155, 157, 188, 225, 226, 247, 289,
             293, 329]
LEAVE_SIDS = [24, 188, 247, 289, 293, 329]
LEAVE_NAMES = {24: ("Quiver", "Arrows"),
               188: ("Arrows", "Comb", "Pipe", "Spyglass", "Meals", "Blanket", "20 Gold Crowns"),
               247: ("80 Gold Crowns", "Meals", "Quiver", "Arrows", "Bottle of Wine", "Spyglass", "Ruby Ring"),
               289: ("Meals", "Quiver", "Arrows", "Tinderbox", "Rope", "Bottle of Wine"),
               293: ("Meals",),
               329: ("Quiver", "Arrows", "13 Gold Crowns", "Rope", "Sack")}
LEFT_NAMES = {24: ("Quiver", "Arrows"),
              188: ("Arrows", "Comb", "Pipe", "Spyglass", "Meals", "Blanket"),
              247: ("Meals", "Quiver", "Arrows", "Bottle of Wine", "Spyglass", "Ruby Ring"),
              289: ("Meals", "Quiver", "Arrows", "Tinderbox", "Rope", "Bottle of Wine"),
              293: ("Meals",),
              329: ("Quiver", "Arrows", "Rope", "Sack")}
WEAPON_OFFERS = {24: 5, 188: 3, 289: 1, 329: 2}
BOW_OFFER_SIDS = [24, 289, 329]
LOST_COUNTS = {4: 1, 19: 1, 21: 1, 26: 1, 28: 1, 38: 2, 44: 1, 64: 1,
               68: 1, 71: 1, 73: 1, 91: 1, 94: 1, 101: 1, 104: 1, 109: 2,
               121: 1, 125: 1, 131: 1, 138: 1, 151: 1, 159: 1, 169: 1,
               170: 1, 172: 1, 176: 1, 179: 1, 203: 1, 206: 1, 213: 1,
               264: 1, 266: 1, 270: 1, 271: 1, 299: 1, 305: 1, 310: 1,
               321: 1, 332: 1}
PAID_COUNTS = {21: 1, 62: 1, 64: 2, 169: 2, 226: 8, 287: 1, 332: 1}

MC_EXPECT = {"blocks": 37, "knots": 36, "evAllow": 9, "drain": 0,
             "surprise": 0, "capped": 0, "r1": 0, "double": 0,
             "javek": 0, "ally": 0, "carry": 0, "temp": 18, "breath": 0,
             "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0,
             "cap2ev": 0, "winbranch": 1, "thresh": 0}
MC_ALLOW = [11, 14, 36, 39, 48, 52, 54, 97, 99, 103, 118, 123, 130, 132,
            135, 140, 142, 152, 158, 206, 208, 216, 229, 232, 254, 257,
            267, 268, 284, 304, 305, 306, 334, 336, 345]

RETAINED_ALL10 = ("(RetWeaponmastery, RetAnimalControl, RetCuring, "
                  "RetInvisibility, RetHuntmastery, RetPathsmanship, "
                  "RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)")


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and f"-> sect{tgt}" in s:
            return s
    return ""


def sdivs(stripped):
    return [int(x) for x in re.findall(r"->\s*sect(\d+)", stripped)]


def gated_nav(sblob):
    """Same-line gated sect choice legs (B16 shape: every gated nav
    leg carries its divert on the choice line; multi-line take /
    sacrifice offers carry no sect divert on the line and are
    excluded by construction)."""
    out = []
    for sid, v in sorted(sblob.items()):
        for ln in v.splitlines():
            s = ln.strip()
            if not s.startswith("+ {"):
                continue
            m = re.search(r"->\s*sect(\d+)", s)
            if not m:
                continue
            cm = re.match(r"\+\s*\{\s*(.*)\}\s*\[", s)
            cond = " ".join(cm.group(1).split()) if cm else ""
            out.append((sid, int(m.group(1)), cond))
    return out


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
        if marker == 0xDA:
            break
        seglen = struct.unpack_from(">H", data, i + 2)[0]
        if seglen < 2:
            return None
        i += 2 + seglen
    return None


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
                              draft_hint="run draft.py --book 16 first")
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
    blob = "\n".join(sblob.values())
    spec = importlib.util.spec_from_file_location("b16_qa_config",
                                                  BOOK16 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    qacfg = qa.QA

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # Structure: 350 knots / 536 diverts (520 distinct) / 8 terminals. R1: +12 occurrences (sect226 x11 slate branches + sect287 cannot-pay), distinct edges unchanged.
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    div_total = sum(len(sdivs(v)) for v in sblob.values())
    chk(div_total == 536, f"sect diverts {div_total} (want 536 at R1)")
    edges = {(sid, t) for sid, v in sblob.items() for t in sdivs(v)}
    chk(len(edges) == 520, f"distinct sect edges {len(edges)} (want 520)")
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
    # Orphans raw [1] + divert preservation vs ingest graph.
    incoming = {}
    for sid, v in sblob.items():
        for tgt in sdivs(v):
            incoming.setdefault(tgt, set()).add(sid)
    orphans = sorted(set(tables) - set(incoming))
    chk(orphans == [1],
        f"orphans {orphans} (want [1] raw; title-fallback start excluded per qa logic)")
    chk(qacfg.get("orphan_allow") == [],
        "qa orphan_allow drift (want [])")
    chk(tables.get(105, "").count("// P2: split long") == 1,
        "sect105 P2 split marker drift (want x1)")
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
        reverse = {}
        for sid, tgts in raw.items():
            miss = sorted(tgts - set(sdivs(sblob.get(sid, ""))))
            if miss:
                reverse[sid] = miss
        chk(reverse == REVERSE_INGEST_ONLY,
            f"reverse ingest-only edges {reverse} (want {REVERSE_INGEST_ONLY}; "
            "pre-existing draft selection, 0 introduced by P9/P10/P11)")
    # TODO re-derivation: every initial category recounts 0.
    counts = todo_counts(FULL, CHUNKS)
    for cat in TODO_CATS:
        chk(counts.get(cat, 0) == 0, f"TODO({cat}) remaining {counts.get(cat, 0)} (want 0)")
    chk(not counts, f"TODO unexpected categories {sorted(counts)} (want none)")
    # Combat36 knots / 37 blocks exact variant partition + qa/MC exact.
    def variant(pat):
        return sorted(sid for sid, v in sblob.items() if re.search(pat, v))

    def variant_occ(pat):
        return sum(len(re.findall(pat, v)) for v in sblob.values())

    plain = variant(r"combat\(")
    temp = variant(r"combat_temp\(")
    winb = variant(r"combat_win_branch\(")
    chk(plain == COMBAT_PLAIN, f"combat plain knots {len(plain)} (want 18 exact incl sect345)")
    chk(temp == COMBAT_TEMP, f"combat temp knots {len(temp)} (want 18 exact incl sect345)")
    chk(winb == COMBAT_WIN, f"combat win_branch knots {winb} (want [14])")
    chk(variant_occ(r"combat\(") == 18 and variant_occ(r"combat_temp\(") == 18
        and variant_occ(r"combat_win_branch\(") == 1,
        "combat block occ drift (want plain18/temp18/win1 = 37 blocks)")
    chk(sblob.get(345, "").count("combat(") == 1
        and sblob.get(345, "").count("combat_temp(") == 1,
        "sect345 dual-block drift (want plain x1 + temp x1)")
    chk(variant(r"combat_threshold\(") == [] and variant(r"combat_capped\(") == []
        and variant(r"combat_surprise\(") == []
        and variant(r"combat_rnt_trap\(") == [],
        "combat threshold/capped/surprise/rnt_trap drift (want all 0)")
    comb_all = sorted(set(plain) | set(temp) | set(winb))
    chk(comb_all == COMBAT_ALL and len(comb_all) == 36,
        "combat union drift (want disjoint-except-345 36 knots)")
    chk(set(plain) & set(temp) == {345},
        "combat plain/temp overlap drift (want {345} only)")
    chk(variant(r'combat_result == "evaded"') == COMBAT_EVADED,
        "evaded-branch knots drift (want 10 exact incl sect14)")
    chk(find_ok(sblob, '~ b16_psi_immune = 1') == PSI_IMMUNE,
        "psi-immune flag sects drift (want [54,123,135,267,334])")
    chk(find_ok(sblob, '~ b16_kai_immune = 1') == KAI_IMMUNE,
        "kai-immune flag sects drift (want [334])")
    chk(find_ok(sblob, '~ b16_kai_half = 1') == KAI_HALF,
        "kai-half flag sects drift (want [97,132])")
    for sid in PSI_IMMUNE + KAI_HALF:
        k = sblob.get(sid, "")
        chk(k.count("~ b16_psi_immune = 1") + k.count("~ b16_kai_half = 1") == 1
            and k.find("b16_") >= 0 and k.find("b16_") < _combat_at(k),
            f"sect{sid} psychic flag not set before combat call (want pre-call x1)")
    k334 = sblob.get(334, "")
    chk(0 <= k334.find("~ b16_psi_immune = 1") < k334.find("~ b16_kai_immune = 1")
        < _combat_at(k334),
        "sect334 immune-flag sequence drift (want psi<kai<call)")
    # sect14 win_branch+evade extension shape + sect345 Deathstaff shape.
    k14 = sblob.get(14, "")
    chk('-> combat_win_branch("Vakovarian Brigand Captain", 33, 32, 0, 5, 1, 2) ->' in k14
        and k14.count("combat_win_branch(") == 1 and "combat(" not in k14
        and "combat_temp(" not in k14,
        "sect14 win_branch call shape drift (want single win_branch 33/32 evade2)")
    _ib = [_i for _i in (k14.find('combat_result == "evaded"'), k14.find("-> sect312"),
                         k14.find('combat_result == "win" and b16_win_rounds <= 5'),
                         k14.find("-> sect25"), k14.find("-> sect145"))]
    chk(all(v >= 0 for v in _ib) and _ib == sorted(_ib),
        "sect14 branch sequence drift (want evaded->312, win<=5->25, else->145)")
    k345 = sblob.get(345, "")
    chk(k345.count("~ b16_deathstaff_active = 1") == 1
        and 0 <= k345.find("~ b16_deathstaff_active = 1") < k345.find("combat_temp(")
        and 'combat_temp("Acolytes of Vashna", 40, 45, 0, 0, 0, delta345, 99)' in k345
        and "~ temp delta345 = 10" in k345 and k345.count("~ delta345 = 15") == 2
        and "+ { b16_has_deathstaff == 1 } [Use the Deathstaff.]" in k345
        and 'combat("Acolytes of Vashna", 40, 45, 0, 0, 0)' in k345
        and "-> sect26" in k345 and "-> sect324" in k345
        and rules.count("{ b16_deathstaff_active == 1:") == 1
        and "GWM_Quarterstaff" in rules and "GWM_Spear" in rules,
        "sect345 Deathstaff shape drift (want R1: possession-gated elected "
        "temp delta345 10/15fn17 suppressed, plain branch, win->26/324)")
    chk(qacfg.get("expected_combat_knots") == 36
        and qacfg.get("expected_combat_blocks") == 37
        and qacfg.get("expected_combat_list") == COMBAT_ALL,
        "qa_config combat expects drift (want 36/37 exact list)")
    chk(qacfg.get("montecarlo_enabled") is True, "MC disabled (want enabled)")
    chk(qacfg.get("mc_expect") == MC_EXPECT, "mc_expect changed (want P5 exact)")
    chk(qacfg.get("mc_allow_midlow") == MC_ALLOW, "mc ALLOW != MC_ALLOW exact35 (P5)")
    chk(qacfg.get("mc_check_timeouts_zero") is True
        and qacfg.get("mc_check_evdead_zero") is False
        and qacfg.get("mc_check_sword") is False
        and qacfg.get("mc_dbl_rules_cond") is False
        and qacfg.get("mc_check_shield") is False
        and qacfg.get("mc_check_helm") is False
        and qacfg.get("mc_helm_cs") == 0 and qacfg.get("mc_helm_end") == 0
        and qacfg.get("mc_check_waist") is False,
        "qa_config MC check flags drift (want timeouts True, helm False cs/end 0/0, "
        "rest False; QA-GATE final held per temp-flip experiments)")
    chk(qacfg.get("directed_test") == "b16_gm",
        "directed_test drift (want b16_gm QA-GATE)")
    chk(qacfg.get("readability_focus") == [105]
        and qacfg.get("mech_untodoed_allow") == []
        and qacfg.get("mech_nodigit_allow") == []
        and qacfg.get("healing_overlap_skip") == [],
        "qa_config keys drift (want focus[105], mech allows [], heal skip [])")
    # RNT37 exact partition: silent30 (auto10+hand19+parity285) + loud7.
    rnt = sorted(sid for sid, v in sblob.items() if "roll_rnt()" in v)
    chk(rnt == RNT_ALL, f"RNT knots {len(rnt)} (want 37 exact list)")
    chk(qacfg.get("expected_rnt_knots") == 37
        and qacfg.get("expected_rnt_list") == RNT_ALL,
        "qa_config RNT expects drift (want 37 exact list)")
    chk(qacfg.get("rnt_mix_skip") == [2, 74, 285],
        "rnt_mix_skip drift (want [2, 74, 285])")
    chk(qacfg.get("rnt_unit_loop_skip") == [121, 330],
        "rnt_unit_loop_skip drift (want [121, 330] loss-amount shapes)")
    chk(qacfg.get("rnt_bespoke_skip") == [],
        "rnt_bespoke_skip drift (want [])")
    silent = sorted(sid for sid in RNT_ALL if "// silent RNT" in tables.get(sid, ""))
    chk(silent == RNT_SILENT and len(silent) == 30,
        f"RNT silent set {len(silent)} (want 30 exact)")
    chk(sorted(set(RNT_ALL) - set(silent)) == RNT_LOUD,
        "RNT loud set drift (want [38,64,121,131,290,321,330] = 6 draft + 330)")
    chk(set(RNT_AUTO) <= set(silent) and set(RNT_HAND) <= set(silent)
        and len(RNT_AUTO) == 10 and len(RNT_HAND) == 19
        and sorted(set(RNT_AUTO) | set(RNT_HAND) | set(RNT_PARITY)) == RNT_SILENT,
        "RNT auto10/hand19/parity285 partition drift (want disjoint union silent30)")
    for sid in RNT_AUTO_PLAIN:
        chk("verified plain" in tables.get(sid, ""),
            f"sect{sid} auto-RNT verified-plain marker missing (want auto9 subset)")
    for sid in RNT_ALL:
        chk(sblob[sid].count("roll_rnt()") == 1, f"sect{sid} roll_rnt occ !=1")

    def rnt_find(frag):
        return sorted(sid for sid in RNT_ALL if frag in sblob[sid])

    # RNT mod fragment families restricted to RNT knots (exact sets).
    chk(rnt_find("{ b16_has_gm(Assimilance) == 1:") == [2, 74, 143, 150, 162, 171, 263, 316, 331],
        "Assimilance RNT set drift (want 9 exact at R1 incl 162/263 +1; amounts locked below)")
    for sid, amt in ((2, 3), (74, 3), (316, 3), (331, 3), (143, 2),
                     (150, 2), (171, 2), (162, 1), (263, 1)):
        chk(("~ roll = roll + %d" % amt) in sblob.get(sid, ""),
            f"sect{sid} Assimilance RNT amount drift (want +{amt})")
    chk(rnt_find("{ b16_has_gm(GrandHuntmastery) == 1:") == [7, 69],
        "GH plain RNT set drift (want [7, 69])")
    chk(rnt_find("{ b16_has_gm(GrandHuntmastery) == 1 and b16_is_guardian() == 1:") == [42],
        "GH+Guardian RNT set drift (want [42])")
    for sid in (7, 69):
        chk("~ roll = roll + 2" in sblob.get(sid, ""), f"sect{sid} GH RNT amount drift (want +2)")
    chk(rnt_find("{ b16_has_gm(GrandHuntmastery) == 1 and b16_has_gm(Assimilance) == 1:") == [7]
        and "~ roll = roll + 2" in sblob.get(7, ""),
        "sect7 GH+Assim conjunction RNT drift (want [7] another+2 at R1)")
    chk(rnt_find("{ b16_has_gm(GrandNexus) == 1:") == [74, 331]
        and "~ roll = roll + 3" in sblob.get(74, "")
        and "~ roll = roll + 2" in sblob.get(331, ""),
        "GrandNexus RNT set drift (want [74]+3/[331]+2 at R1)")
    chk(rnt_find("{ b16_has_gm(GrandPathsmanship) == 1:") == [171]
        and "~ roll = roll + 1" in sblob.get(171, "")
        and rnt_find("{ b16_has_gm(Telegnosis) == 1:") == [171]
        and rnt_find("{ gc171 > 4:") == [171]
        and "~ roll = roll + gc171 - 4" in sblob.get(171, ""),
        "sect171 GP/Telegnosis/rank RNT drift (want GP+1/Tele+1/gc171-4 at R1)")
    chk("~ roll = roll + 3" in sblob.get(42, ""), "sect42 GH+Guardian amount drift (want +3)")
    chk(rnt_find("{ b16_has_gm(GrandPathsmanship) == 1 and gc23 > 5:") == [23]
        and "~ roll = roll + gc23 - 5" in sblob.get(23, "")
        and rnt_find("{ b16_has_gm(GrandHuntmastery) == 1 and gc341 > 5:") == [341]
        and "~ roll = roll + gc341 - 5" in sblob.get(341, ""),
        "GP/GH rank-formula RNT sets drift (want 23 GP+gc-5, 341 GH+gc-5)")
    chk(rnt_find("{ gc15 > 4:") == [15] and "~ roll = roll + gc15 - 4" in sblob.get(15, "")
        and rnt_find("{ gc269 > 5:") == [269]
        and "~ roll = roll + gc269 - 5" in sblob.get(269, ""),
        "rank-formula RNT sets drift (want 15 gc-4 above Defender, 269 gc-5 above Guardian)")
    chk(rnt_find("{ b16_has_gm(KaiSurge) == 1:") == [162, 263]
        and all("~ roll = roll + 4" in sblob.get(s_, "") for s_ in (162, 263)),
        "KaiSurge RNT set drift (want [162,263] +4)")
    chk(rnt_find("{ b16_has_gm(KaiAlchemy) == 1:") == [74, 143, 150, 331],
        "KaiAlchemy plain RNT set drift (want [74,143,150,331] at R1; 246 is the SunKnight conjunction below)")
    chk("~ roll = roll + 2" in sblob.get(74, "")
        and "~ roll = roll + 1" in sblob.get(331, ""),
        "KaiAlchemy R1 amount drift (want sect74 +2, sect331 +1)")
    chk(rnt_find("{ b16_has_gm(KaiAlchemy) == 1 and b16_is_sun_knight() == 1:") == [246]
        and "~ roll = roll + 5" in sblob.get(246, ""),
        "KaiAlchemy+SunKnight RNT drift (want [246] +5)")
    chk(sorted(set(rnt_find("{ b16_has_gm(KaiAlchemy) == 1:"))
               & set(rnt_find("{ b16_has_gm(KaiScreen) == 1:"))) == [143, 150]
        and rnt_find("{ b16_has_gm(KaiScreen) == 1:") == [143, 150, 162, 263, 316]
        and all("~ roll = roll + 2" in sblob.get(s_, "") for s_ in (143, 150, 162, 263, 316)),
        "KaiAlchemy/KaiScreen cum RNT drift (want KA+KS [143,150], KS incl 162/263 at R1, +2ea)")
    chk(rnt_find("{ b16_has_runic_disc == 1:") == [143, 150]
        and all("~ roll = roll + 1" in sblob.get(s_, "") for s_ in (143, 150)),
        "RunicDisc RNT set drift (want [143,150] +1)")
    chk(rnt_find("{ has_sommerswerd() == 1:") == [143]
        and "~ roll = roll - 3" in sblob.get(143, "")
        and rnt_find("{ has_sommerswerd() == 1 and b16_has_korlinium == 0:") == [150]
        and "~ roll = roll - 3" in sblob.get(150, ""),
        "Somm-negative RNT drift (want 143 plain -3, 150 Korlinium-guarded -3)")
    chk(rnt_find("{ lw_end >= 18:") == [162, 263]
        and rnt_find("{ lw_end <= 17:") == [162, 263]
        and rnt_find("{ lw_end >= 14:") == [246]
        and rnt_find("{ lw_end <= 13:") == [246]
        and all("~ roll = roll + 1" in sblob.get(s_, "") for s_ in (162, 263))
        and "~ roll = roll + 2" in sblob.get(246, ""),
        "END-band RNT sets drift (want 162/263 >=18+1/<=17-1, 246 >=14+2/<=13-1)")
    chk(rnt_find("{ roll % 2 == 0:") == RNT_PARITY,
        "parity RNT set drift (want [285])")
    for sid_t, gc in ((143, "gc143"), (150, "gc150")):
        chk(("~ temp %s = b16_gm_count()" % gc) in sblob.get(sid_t, "")
            and ("{ %s > 5:" % gc) in sblob.get(sid_t, "")
            and ("~ roll = roll + %s - 5" % gc) in sblob.get(sid_t, ""),
            f"sect{sid_t} gm-count RNT mod missing (want {gc} rank-above-Guardian)")
    for sid in (120, 198, 301):
        k = sblob.get(sid, "")
        chk(("~ temp fired%d = b16_use_arrow()" % sid) in k
            and ("{ b16_gwm_bow() == 1 and fired%d == 1:" % sid) in k
            and "~ roll = roll + 5" in k
            and k.find("b16_use_arrow()") < k.find("roll_rnt()") < k.find("~ roll = roll + 5"),
            f"sect{sid} fired-gated GWM-Bow shape drift (want erase<roll<+5)")
    # Loud RNT shapes (fragments/order only).
    for sid in (38, 121, 131, 321):
        k = sblob.get(sid, "")
        seq = [k.find("~ temp pick%d = roll_rnt()" % sid),
               k.find("{ pick%d == 0:" % sid), k.find("~ pick%d = 10" % sid),
               k.find("**You pick {pick%d}.**" % sid),
               k.find("~ lw_end = lw_end - pick%d" % sid),
               k.find("~ check_death()"),
               k.find("**Lost {pick%d} END." % sid)]
        chk(all(v >= 0 for v in seq) and seq == sorted(seq),
            f"sect{sid} loud pick-loss shape drift (want roll<0=10<pick<deduct<guard<lost)")
    k64 = sblob.get(64, "")
    chk("~ temp pick64 = roll_rnt()" in k64 and "**You pick {pick64}.**" in k64
        and "{ gold >= pick64:" in k64 and "b16_pay_gold(pick64)" in k64
        and "b16_pay_gold(gold)" in k64,
        "sect64 loud gold-pick shape drift (want pick + pay/insufficient branches)")
    k290 = sblob.get(290, "")
    chk("~ temp pick290 = roll_rnt()" in k290 and "**You pick {pick290}.**" in k290
        and "~ temp paid290 = b16_pay_gold(gold)" in k290
        and "{ pick290 <= 3:" in k290 and "~ add_gold(2)" in k290
        and "{ pick290 >= 4 and pick290 <= 7:" in k290 and "~ add_gold(3)" in k290
        and "{ pick290 >= 8:" in k290 and "~ add_gold(5)" in k290,
        "sect290 pouch-set shape drift (want pay-all + 2/3/5 ranges)")
    k330 = sblob.get(330, "")
    chk("~ temp pick330 = roll_rnt()" in k330 and "{ pick330 == 0:" in k330
        and "{ pick330 >= b16_arrows:" in k330 and "~ b16_arrows = 0" in k330
        and "-> sect268" in k330 and "~ b16_arrows = b16_arrows - pick330" in k330
        and "-> sect167" in k330 and "b16_use_arrow()" not in k330,
        "sect330 arrow-pick shape drift (want pick-spend held, no entry erase)")
    # Danger1 exact + ungated-coded + sibling; notice empty.
    chk(qacfg.get("danger_choices") == DANGER,
        f"qa danger_choices drift (want {DANGER})")
    chk(qacfg.get("notice_texts") == {},
        "qa notice_texts drift (want {} empty, no notice knot)")
    cl141 = choice_line(tables.get(235, ""), 141)
    chk(cl141.startswith("+ [") and "(Danger!)" in cl141,
        "sect235 danger leg 141 not ungated-coded (want intact; verdict (m))")
    cl110 = choice_line(tables.get(235, ""), 110)
    chk(cl110.startswith("+ [Answer 110.]") and "-> sect110" in cl110,
        "sect235 sibling 110 drift (want open Answer-110 riddle leg; verdict (m))")
    # Gates86 census by disjoint priority classes + exact conditions.
    gated = gated_nav(sblob)
    gated_pairs = sorted((sid, tgt) for sid, tgt, _c in gated)
    cond_of = {(sid, tgt): cond for sid, tgt, cond in gated}
    chk(len(gated) == 86, f"gated sect legs {len(gated)} (want 86; "
                           "P10-fix coded sect21->294, supersedes P11 gates85 lock)")
    chk(cond_of == EXPECTED_COND,
        "gated leg condition map drift (want EXPECTED_COND exact 86)")
    chk(not [g for g in gated if g[1] in DEATH_TERMS],
        "gated legs -> pure-death terminals !=0 (want 0)")
    chk(not [g for g in gated if "b16_has_retained" in g[2]],
        "retained-gated choice legs !=0 (want 0)")
    chk(not [g for g in gated if "lw_end" in g[2]],
        "END-gated choice legs !=0 (want 0)")
    chk(not [g for g in gated if "b16_has_gm(" not in g[2]
           and "b16_has_" not in g[2] and "b16_bow_held" not in g[2]
           and "b16_wielding" not in g[2] and "has_sommerswerd" not in g[2]],
        "rank-only gated legs !=0 (want 0)")

    def gate_class(c):
        if BOW1_TERMS in c:
            return "bow"
        if "b16_wielding_bow_or_qs()" in c:
            return "wield"
        if "has_sommerswerd()" in c:
            return "somm"
        if "lw_end" in c:
            return "end"
        if "b16_has_retained" in c:
            return "retained"
        if "b16_has_gm(" in c:
            if any(k in c for k in ("b16_is_guardian", "b16_is_sun_knight",
                                    "b16_is_sun_lord")):
                return "gm-tier"
            return "gm-plain"
        return "item"

    from collections import Counter
    class_counts = Counter(gate_class(c) for _s, _t, c in gated)
    chk(class_counts.get("gm-plain", 0) == 35 and class_counts.get("gm-tier", 0) == 20
        and class_counts.get("somm", 0) == 7 and class_counts.get("item", 0) == 9
        and class_counts.get("bow", 0) == 14 and class_counts.get("wield", 0) == 1
        and class_counts.get("end", 0) == 0 and class_counts.get("retained", 0) == 0,
        f"gate class counts {dict(class_counts)} (want plain35/tier20/somm7/item9/"
        "bow14/wield1/end0/retained0, disjoint priority bow>wield>somm>end>"
        "retained>gm-tier>gm-plain>item)")
    chk(sorted((s_, t_) for s_, t_, c in gated if "b16_is_guardian()" in c)
        == sorted(GUARDIAN_LEGS),
        "Guardian-bearing gated legs drift (want 8 exact)")
    chk(sorted((s_, t_) for s_, t_, c in gated if "b16_is_sun_knight()" in c)
        == sorted(SUNKNIGHT_LEGS),
        "SunKnight-bearing gated legs drift (want 5 exact)")
    chk(sorted((s_, t_) for s_, t_, c in gated if "b16_is_sun_lord()" in c)
        == sorted(SUNLORD_LEGS),
        "SunLord-bearing gated legs drift (want 7 exact)")
    dual = sorted((s_, t_) for s_, t_, c in gated
                  if gate_class(c) == "gm-tier" and " and " in c)
    chk(dual == sorted(TIER_COND),
        "dual-condition (discipline+tier) legs drift (want tier20 exact)")
    chk(sorted((s_, t_) for s_, t_, c in gated if gate_class(c) == "bow")
        == sorted(FIRE_LEGS_BOW1),
        "bow triple-condition legs drift (want BOW1 x14 exact)")
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "-> sect" in ln.strip()]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    chk(gated_only == [], f"fully-gated {gated_only} (want [] in B16)")
    # Sect21 P10-fix lock: KaiAlchemy visibility gate, siblings open.
    chk(cond_of.get((21, 294)) == "b16_has_gm(KaiAlchemy) == 1"
        and choice_line(tables.get(21, ""), 294).startswith(
            "+ {b16_has_gm(KaiAlchemy) == 1} [Kai-alchemy.]")
        and choice_line(tables.get(21, ""), 169).startswith("+ [")
        and choice_line(tables.get(21, ""), 108).startswith("+ ["),
        "sect21->294 gate drift (want KaiAlchemy plain gate x1, label "
        "verbatim, siblings ->169/->108 open; P10-fix supersedes the "
        "original P11 sect21-open lock)")
    # Verdict-support gate locks (generated side of (a)(b)(g)(j)).
    chk(cond_of.get((93, 243)) == "b16_has_gm(GrandPathsmanship) == 1"
        and choice_line(tables.get(93, ""), 184).startswith("+ [")
        and "b16_scion" not in rules,
        "sect93 GP-only gate drift (want GP x1, sibling open, no scion term; verdict (b))")
    chk(cond_of.get((236, 308)) == "b16_wielding_bow_or_qs() == 1"
        and choice_line(tables.get(236, ""), 131).startswith("+ [")
        and "b16_use_arrow()" not in sblob.get(236, ""),
        "sect236 wielding gate drift (want wielding x1 ->308, sibling open, no spend; verdict (a))")
    chk(choice_line(tables.get(65, ""), 263).startswith("+ [")
        and choice_line(tables.get(65, ""), 83).startswith("+ [")
        and sorted(incoming.get(65, set())) == [324],
        "sect65 legs drift (want both open ungated, inbound [324]; verdict (g))")
    chk(cond_of.get((153, 127)) == "b16_has_gm(KaiAlchemy) == 1"
        and cond_of.get((349, 86)) == "b16_has_gm(KaiAlchemy) == 1"
        and cond_of.get((271, 253)) == "b16_has_gm(Deliverance) == 1",
        "plain-KA/Deliverance legs drift (want 153/349 KA plain, 271 Deliverance; verdict (j))")
    # Bow43 disjoint census + signals re-derivation + fire legs + erases.
    parts = [set(BOW_FIRE), set(BOW_ERASE), set(BOW_SPECIAL), set(BOW_TAKE),
             set(BOW_RESULT), set(BOW_FP)]
    chk(sum(len(p) for p in parts) == 43
        and set().union(*parts) == set(BOW43) and len(set(BOW43)) == 43,
        "bow43 constants not disjoint union (want 14+8+1+5+5+10)")
    sig_bow = []
    sig_meal = []
    if not SIGNALS.exists():
        errors.append("ingest signals.tsv missing (run ingest first)")
    else:
        with SIGNALS.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                try:
                    if int(row["bow"]) > 0:
                        sig_bow.append(int(row["id"]))
                    if int(row["meal"]) > 0:
                        sig_meal.append(int(row["id"]))
                except (KeyError, ValueError):
                    continue
        chk(sig_bow == BOW43, f"signals bow {len(sig_bow)} (want 43 exact census)")
        chk(sig_meal == MEAL24, f"signals meal {len(sig_meal)} (want 24 exact census)")
    for sid in FIRE_LEGS_BOW1:
        chk(cond_of.get(sid) == BOW1_TERMS,
            f"sect{sid[0]}->{sid[1]} BOW1 condition drift (want exact BOW1)")
    chk(not [c for _s, _t, c in gated if "b16_arrows >= 3" in c or "b16_arrows >= 2" in c],
        "BOW3/BOW2 gated legs found (want 0/0)")
    for sid in BOW_ERASE:
        chk(sblob.get(sid, "").count("b16_use_arrow()") == 1,
            f"sect{sid} arrow erase count drift (want 1)")
    chk(find_ok(sblob, "b16_use_arrow()") == BOW_ERASE
        and sum(v.count("b16_use_arrow()") for v in sblob.values()) == 8,
        "arrow erases drift (want 8 targets x1, nowhere else incl sect330/329)")
    for tgt, srcs in sorted(EXPECTED_INBOUND.items()):
        chk(sorted(incoming.get(tgt, set())) == srcs,
            f"inbound{tgt} {sorted(incoming.get(tgt, []))} (want {srcs})")
    for sid, thresh in sorted(GWM_BOW_THRESH.items()):
        chk(thresh in sblob.get(sid, ""),
            f"sect{sid} GWM-Bow threshold drift (want {thresh})")
    chk(find_ok(sblob, "6 - b16_arrows") == BOW_TAKE,
        "cap6 arrows coding drift (want TAKE5 incl sect329)")
    chk(find_ok(sblob, "b16_arrows < 6") == BOW_TAKE,
        "b16_arrows<6 take gates drift (want TAKE5)")
    chk("10 - b16_arrows" not in blob and "b16_arrows < 10" not in blob,
        "cap10 arrow remnant found (want cap6 only)")
    for sid in BOW_TAKE:
        k = sblob.get(sid, "")
        idx = k.find("+ { b16_arrows < 6 }")
        seg = k[idx:idx + 600] if idx >= 0 else ""
        nxt = seg.find("\n+ ", 1)
        if nxt >= 0:
            seg = seg[:nxt]
        chk(idx >= 0 and "~ b16_has_quiver = 1" in seg,
            f"sect{sid} arrows take does not pair quiver grant (want arrows=>quiver)")
    chk(rules.count("[Bow (RNT +5)]") == 2 and "[Bow (RNT +3)]" not in rules,
        "rules Bow picker labels drift (want RNT +5 x2, RNT +3 x0)")
    chk(find_ok(sblob, "Silver Bow") == [] and find_ok(sblob, "silver_bow") == []
        and "b16_has_silver_bow == 1" in rules[rules.find("=== function b16_bow_held() ==="):rules.find("=== function b16_use_arrow() ===")],
        "Silver Bow sync drift (want 0 silver choice lines in knots, bow_held includes silver)")
    # Meals24 classes + restores + Curing314 + 0-machinery locks.
    mparts = [set(MEAL_GH), set(MEAL_GAINS), set(MEAL_LIST), set(MEAL_GIVE),
              set(MEAL_RESTORE_ONLY), set(MEAL_FP)]
    chk(sum(len(p) for p in mparts) == 24
        and set().union(*mparts) == set(MEAL24),
        "meal24 constants not disjoint union (want 8+3+4+1+1+7; R1: 293 optional gather in lists)")
    chk(find_ok(sblob, "b16_require_meal()") == MEAL_GH,
        "meal GH-forced knots drift (want 8 exact)")
    for sid in MEAL_GH:
        want = 2 if sid == 112 else 1
        chk(sblob[sid].count("b16_require_meal()") == want,
            f"sect{sid} require_meal count drift (want {want})")
    chk(find_ok(sblob, "b16_require_meal_ghgn") == []
        and "b16_require_meal_ghgn" not in rules
        and "b16_require_meal_plain" not in rules,
        "meal plain/ghgn variant invented (want absent; census 0)")
    chk(find_ok(sblob, "add_meals_partial(1)") == [33]
        and find_ok(sblob, "add_meals_partial(2)") == [117, 155, 293]
        and find_ok(sblob, "add_meals_partial(3)") == [188, 247, 289]
        and "[Take up to 2 Meals.]" in sblob.get(293, ""),
        "meal gain/take amounts drift (want gains 33x1/117,155x2, lists x3, 293 optional x2 Take/Leave at R1)")
    chk("~ meals = meals - 1" in sblob.get(122, "")
        and "{ meals > 0:" in sblob.get(122, "")
        and sblob.get(122, "").count("~ meals = meals - 1") == 1,
        "sect122 give-food deduction drift (want guarded x1)")
    chk(all("b16_require_meal" not in sblob.get(s_, "")
            and "add_meals_partial" not in sblob.get(s_, "") for s_ in MEAL_FP),
        "meal FP7 knot carries meal-txn code (want no-txn)")
    chk(find_ok(sblob, "**Restored ") == RESTORED,
        "explicit restore prints drift (want [46,58,89,117,155,207,293,335] exact)")
    for _sid in RESTORED:
        frag = ("Restored {lw_end_max - r16%d} ENDURANCE to original level." % _sid
                if _sid in (46, 335) else "Restored {lw_end - r16%d} END." % _sid)
        chk(frag in sblob.get(_sid, ""),
            f"sect{_sid} restore print drift (want actual-delta fragment)")
    chk(rules.count("=== function b16_require_meal() ===") == 1,
        "rules require_meal fn definition drift (want x1)")
    tick = find_ok(sblob, "b16_curing_tick(0)")
    heal0 = find_ok(sblob, "end_section_healing(0)")
    heal1 = find_ok(sblob, "end_section_healing(1)")
    chk(len(tick) == 314 and all(sblob[s].count("b16_curing_tick(0)") == 1 for s in tick)
        and tick == heal0,
        "Curing ticks drift (want 314x1 == heal0 set, b16_curing_tick(0) form)")
    chk(heal1 == sorted(set(COMBAT_ALL) - {14}) and len(heal1) == 35,
        "healing(1) set drift (want combat36 minus sect14 win_branch = 35)")
    chk(not (set(heal0) & set(heal1)) and not (set(tick) & set(COMBAT_ALL)),
        "healing overlap / Curing-on-combat drift (want heal0-heal1 disjoint [], "
        "tick-combat disjoint)")
    chk(find_ok(sblob, "laumspur") == [] and find_ok(sblob, "Alether") == []
        and find_ok(sblob, "alether") == [],
        "Laumspur/Alether knot machinery found (want 0-offer sects book-wide)")
    chk(find_ok(sblob, "b16_has_wine") == [247, 289]
        and all(sblob[s].count("~ b16_has_wine = 1") == 1 for s in (247, 289)),
        "Wine toggle drift (want pack-toggle only at takes 247/289, no drink machinery)")
    chk(rules.count("=== function drink_b16_laumspur() ===") == 1
        and rules.count("=== b16_offer_laumspur ===") == 1
        and rules.count("-> b16_offer_laumspur ->") == 3
        and rules.count("~ add_laumspur(1)") == 2
        and rules.count("~ laumspur = laumspur - 1") == 1
        and "~ lw_end = lw_end + 4" in rules,
        "Laumspur WIZ wiring drift (want drink def x1, offer def x1, tunnel "
        "invoked at 3 combat-clone win exits, grants x2, +4 form)")
    # Loud census (code-line prefix forms; both bare and {""}-prefixed
    # so the check holds pre- and post-fix_bold_cond).
    def code_lines(v, prefix):
        return sum(1 for ln in v.splitlines()
                   if ln.strip().startswith(prefix)
                   or ln.strip().startswith('{""}' + prefix))

    def code_count(prefix):
        return {sid: code_lines(v, prefix) for sid, v in sblob.items()
                if code_lines(v, prefix) > 0}

    took = code_count("**Took ")
    chk(sum(took.values()) == 49 and sorted(took) == TAKE_SIDS,
        f"code Took loud prints {sum(took.values())}/{sorted(took)} (want 49/15 sids; R1 +7 sect226 furs)")
    chk(all(sblob[s].count(f"[Leave the {n}.]") == 1
            for s in LEAVE_SIDS for n in LEAVE_NAMES[s])
        and "[Leave it.]" not in blob,
        "Leave-named label census drift (want 28 exact names/6 sids, 0 Leave-it; R3 named companions)")
    chk(all(sblob[s].count(f"**Left the {n}.**") == 1
            for s in LEAVE_SIDS for n in LEFT_NAMES[s])
        and "**Left it.**" not in blob,
        "Left-named print census drift (want 25 exact names/6 sids, 0 Left-it; R3 named companions)")
    chk(code_count("**Fired 1 Arrow.") == {s: 1 for s in BOW_ERASE},
        "Fired-1-arrow prints drift (want 8/8 erase targets)")
    chk(code_count("**Starved. Lost ") == {s: (2 if s == 112 else 1) for s in MEAL_GH},
        "Starved-Lost prints drift (want 9/8 GH sids, sect112 x2)")
    chk(code_count("**Lost ") == LOST_COUNTS,
        "Lost prints drift (R1 exact dict: survivor prints x28 + sect21 item + sect109 bow)")
    chk(code_count("**You pick {pick") == {s: 1 for s in RNT_LOUD},
        "You-pick loud prints drift (want 7 loud RNT sids)")
    chk(code_count("**Paid ") == PAID_COUNTS,
        "Paid prints drift (want 16/7 sids exact dict; R1 +sect21, sect226 x8)")
    chk(blob.count("b16_offer_weapon(") == 11,
        "weapon offer calls drift (want 11 total)")
    for sid, cnt in sorted(WEAPON_OFFERS.items()):
        chk(sblob.get(sid, "").count("b16_offer_weapon(") == cnt,
            f"sect{sid} weapon offers drift (want {cnt})")
    chk(blob.count("b16_offer_bow") == 3
        and find_ok(sblob, "b16_offer_bow") == BOW_OFFER_SIDS,
        "bow offer calls drift (want 3 total / [24,289,329])")
    # Consumes preserved + silver retention (verdict (l) generated side).
    for sid in (57, 92, 94, 157, 225):
        chk(sblob.get(sid, "").count("~ b16_has_helshezag = 0") == 1
            and sblob.get(sid, "").count("~ b16_has_deathstaff = 1") == 1,
            f"sect{sid} Helshezag-destroyed/Deathstaff-take drift (want x1ea guarded)")
    chk(sblob.get(273, "").count("~ b16_has_vashna = 0") == 1
        and sblob.get(316, "").count("~ b16_has_black_token = 0") == 1
        and sblob.get(350, "").count("~ b16_has_deathstaff = 0") == 1
        and sblob.get(82, "").count("~ weapons = ()") == 1,
        "named erase clears drift (want Vashna273/BlackToken316/Deathstaff350/82-LIST x1ea)")
    clear_re = re.compile(r"~ b16_has_\w+ = 0")
    clears = {sid: len(clear_re.findall(v)) for sid, v in sblob.items()
              if clear_re.findall(v)}
    chk(clears == {57: 1, 92: 1, 94: 1, 109: 1, 157: 1, 225: 1, 273: 1, 308: 1, 316: 1, 350: 1},
        f"knot toggle-clear census drift {clears} (want 10 x1ea incl R1 plain-Bow 109/308, no others)")
    chk(all(find_ok(sblob, f) == [] for f in
            ("b16_has_silver_bow = 0", "b16_has_silver_bracers = 0",
             "b16_has_jewelled_mace = 0", "b16_has_kagonite = 0",
             "b16_has_quiver = 0"))
        and find_ok(sblob, "b16_has_bow = 0") == [109, 308]
        and "silver-retention ruling" in rules,
        "silver/quiver clear in a section knot (want 0ea; plain-Bow R1 exceptions [109,308] only)")
    k329 = sblob.get(329, "")
    chk(k329.count("b16_offer_bow") == 1
        and k329.count("~ b16_has_quiver = 1") == 2
        and k329.count("b16_offer_weapon(Dagger)") == 1
        and k329.count("b16_offer_weapon(Sword)") == 1
        and k329.count("add_gold(13)") == 1
        and k329.count("~ b16_has_rope = 1") == 1
        and k329.count("~ b16_has_sack = 1") == 1
        and "b16_use_arrow()" not in k329
        and "-> sect163" in k329
        and "{ has_backpack == 1 and pack_used() < pack_cap and b16_has_sack == 0 }" in k329
        and "{ b16_arrows < 6 }" in k329,
        "sect329 take census drift (want coded takes incl Sack, cap6, guarded; verdict (h)(i))")
    _pack_seg = rules[rules.find("=== function pack_used() ==="):packs_end(rules)]
    chk(find_ok(sblob, "b16_has_sack") == [329]
        and rules.count("VAR b16_has_sack = 0") == 1
        and "+ b16_has_sack" in _pack_seg
        and rules.count("b16_has_sack == 1") == 1
        and "~ b16_has_sack = 0" in rules[rules.find("=== function b16_reset_gear() ==="):rules.find("=== function b16_wiz_reset() ===")],
        "Sack wiring drift (want sect329 only in knots; VAR/pack_used/lose-pool/reset x1ea in rules; verdict (i))")
    # Verdict (n): rename labels exact + no generic Use-it remains.
    for sid, tgt, lab in RENAMES:
        kk = sblob.get(sid, "")
        cl = choice_line(tables.get(sid, ""), tgt)
        chk("[%s] **%s**" % (lab, lab) in cl,
            f"sect{sid}->{tgt} renamed label drift (want [{lab}], verdict (n))")
    chk("[Use it" not in blob,
        "generic Use-it label remains (want 0 book-wide, verdict (n))")
    # Verdicts (d)(e)(f): no-hook strings absent.
    chk("b16_kai_blast" not in rules and "b16_ignited" not in rules
        and "b16_scion" not in rules and "b16_plane" not in rules
        and "b16_kika" not in rules and "b16_kika" not in blob,
        "invented SunLord/Scion/Plane/Kika state found in rules/knots "
        "(want 0 strings; verdicts (b)(d)(e)(f))")
    chk("combat(" not in sblob.get(60, "") and "combat_temp(" not in sblob.get(60, "")
        and "combat_win_branch(" not in sblob.get(60, "")
        and find_ok(sblob, "Plane of Darkness") == [72],
        "sect60 Somm-plane hook drift (want no combat call at 60, phrase knot [72] only; verdict (d))")
    # pack_cap: toolkit default 8 + rules sets 10 (x2) before offers.
    chk(len(re.findall(r"VAR pack_cap = 8", toolkit)) == 1 and toolkit,
        "toolkit VAR pack_cap = 8 !=1 (want default 8)")
    chk(len(re.findall(r"^VAR pack_cap", rules, re.M)) == 0,
        "rules VAR pack_cap found (want assignments only)")
    chk(len(re.findall(r"~ pack_cap = 10", rules)) == 2,
        "rules ~ pack_cap = 10 assignments !=2 (want x2)")
    _disp = rules[rules.index("=== new_character ==="):rules.index("=== choose_path ===")]
    chk(0 <= _disp.find("~ pack_cap = 10") < _disp.find("-> choose_path"),
        "dispatcher pack_cap=10 not before choose_path (want path start)")
    _reset = rules[rules.index("=== function b16_wiz_reset() ==="):]
    chk("~ pack_cap = 10" in _reset[:200],
        "wiz_reset pack_cap=10 not at reset head (want before any offer)")
    _vet = rules[rules.index("=== veteran_character ==="):rules.index("- (vet_cs)")]
    chk("~ b16_wiz_reset()" in _vet[:80]
        and 0 <= _vet.find("~ b16_wiz_reset()") < _vet.find("-> vet_cs"),
        "veteran_character does not wiz_reset before offers (want reset first)")
    _new = rules[rules.index("=== new_character_new ==="):]
    _new_head = _new[:_new.index("- (stats_stage)")]
    chk("~ b16_wiz_reset()" in _new_head
        and 0 <= _new_head.find("~ b16_wiz_reset()") < _new_head.find("-> stats_stage"),
        "new_character_new does not wiz_reset before offers (want reset first)")
    # Wizard quota guards + bounds: exact regex machine counts in rules.
    for pat, want in ((r"LIST_COUNT\(grand_master\) >= 4", 1),
                      (r"LIST_COUNT\(grand_master\) >= 5", 1),
                      (r"LIST_COUNT\(grand_master\) >= 6", 1),
                      (r"LIST_COUNT\(grand_master\) >= 7", 2),
                      (r"LIST_COUNT\(b16_gwm\) >= 2", 1),
                      (r"LIST_COUNT\(b16_gwm\) >= 5", 1),
                      (r"kit_picks >= 4", 1),
                      (r"4 - kit_picks", 1),
                      (r"4 - LIST_COUNT\(grand_master\)", 1),
                      (r"7 - LIST_COUNT\(grand_master\)", 1),
                      (r"2 - LIST_COUNT\(b16_gwm\)", 1),
                      (r"5 - LIST_COUNT\(b16_gwm\)", 1)):
        chk(len(re.findall(pat, rules)) == want,
            f"rules quota regex {pat} != {want}")
    chk(rules.count("~ lw_cs = roll_rnt() + 25") == 2
        and rules.count("~ lw_end_max = roll_rnt() + 30") == 2
        and rules.count("~ gold = roll_rnt() + 20") == 2,
        "New wizard stat ranges drift (want CS+25/END+30/Gold+20 x2ea = "
        "ranges 25-34/30-39/20-29, initial + reroll assign-over)")
    chk(rules.count("(28-37)") == 1 and rules.count("(36-45)") == 1,
        "Veteran bounds prints drift (want (28-37)/(36-45) x1 each)")
    chk(len(re.findall(r"~ lw_cs = 28", rules)) == 5
        and len(re.findall(r"~ lw_cs = 37", rules)) == 4
        and len(re.findall(r"~ lw_end_max = 36", rules)) == 5
        and len(re.findall(r"~ lw_end_max = 45", rules)) == 4
        and len(re.findall(r"lw_cs < 28", rules)) == 4
        and len(re.findall(r"lw_cs > 37", rules)) == 4
        and len(re.findall(r"lw_end_max < 36", rules)) == 4
        and len(re.findall(r"lw_end_max > 45", rules)) == 4,
        "Veteran stepper floors/ceilings/bounds drift (want 28x5/37x4/36x5/45x4, guards x4ea)")
    for fn_name, frag in (("b16_is_guardian", "LIST_COUNT(grand_master) >= 5"),
                          ("b16_is_sun_knight", "LIST_COUNT(grand_master) >= 6"),
                          ("b16_is_sun_lord", "LIST_COUNT(grand_master) >= 7")):
        _fn = rules[rules.index("=== function %s() ===" % fn_name):]
        chk(frag in _fn[:200], f"{fn_name} definition drift (want {frag})")
    chk(rules.count("VAR retained = " + RETAINED_ALL10) == 1
        and rules.count("~ retained = " + RETAINED_ALL10) == 1,
        "retained all-10 list drift (want VAR x1 in header + wiz_reset assign x1)")
    arrows6 = [m.start() for m in re.finditer(r"~ b16_arrows = 6", rules)]
    chk(len(arrows6) == 2, "rules wizard arrows=6 grants !=2")
    for pos in arrows6:
        seg = rules[max(0, pos - 60):pos]
        chk("~ b16_has_quiver = 1" in seg,
            "rules arrows=6 grant without quiver set (want arrows=>quiver)")
    # Reset census: every rules VAR assigned in reset segment; every
    # b16_has_* toggle cleared there.
    _r1 = rules.index("=== function b16_reset_gear() ===")
    _r2 = rules.index("=== function b16_wiz_reset() ===")
    _r3 = rules.find("\n=== ", _r2 + 10)
    _seg = rules[_r1:_r3]
    _assigned = set(re.findall(r"~\s*(?!temp\s)(\w+)\s*[+\-]?=", _seg))
    _declared = re.findall(r"^VAR (\w+)", rules, re.M)
    _missing = [v for v in _declared if v not in _assigned]
    chk(_missing == [],
        f"wiz_reset census drift (rules VARs unassigned in reset segment: {_missing})")
    chk(len(_declared) == 64,
        f"rules VAR declarations {len(_declared)} (want 64 = WIZ55 + Sack + 7 furs + Scroll at R1)")
    _has = [v for v in _declared if v.startswith("b16_has_")]
    chk(len(_has) == 31 and all(("~ %s = 0" % v) in _seg for v in _has),
        "b16_has_* reset clears drift (want all 31 x1ea in reset segment)")
    # Media44: map derived at runtime from enrich_p6 (no blind retype).
    pspec = importlib.util.spec_from_file_location("b16_p6", HERE / "enrich_p6.py")
    p6 = importlib.util.module_from_spec(pspec)
    pspec.loader.exec_module(p6)
    want_img = {}
    for ill, sid in sorted(p6.LARGE_MAP.items()):
        want_img[sid] = ["ill%d.png" % ill]
    for sid, spec6 in sorted(p6.INSERT_MAP.items()):
        want_img[sid] = [spec6[0]]
    chk(len(p6.LARGE_MAP) == 20 and len(p6.INSERT_MAP) == 24
        and len(want_img) == 44,
        "P6 map sizes drift (want LARGE20 + INSERT24 disjoint = 44)")
    img_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                img_hits.setdefault(sid, []).append(s.split(":", 1)[1].strip())
    chk(img_hits == want_img, "IMAGE placements drift (want 44 exact P6-derived map)")
    chk(sum(len(v) for v in img_hits.values()) == 44,
        "IMAGE placement total !=44")
    uniq_png = sorted({fn for v in img_hits.values() for fn in v})
    chk(len(uniq_png) == 34, f"distinct inline PNGs {len(uniq_png)} (want 34)")
    for fn in uniq_png:
        png = FULL / fn
        chk(png.exists() and png.stat().st_size > 0,
            f"inline PNG missing/empty in build/full: {fn}")
    cover = FULL / "cover.jpg"
    chk(cover.exists() and jpeg_dims(cover) == (480, 800)
        and cover.stat().st_size >= 50000,
        "cover.jpg drift (want present 480x800)")
    chk(not any(ln.strip().startswith("# IMAGE:")
                and any(k in ln.strip().split(":", 1)[1]
                        for k in ("map", "ac", "crt", "random"))
                for txt in tables.values() for ln in txt.splitlines()),
        "map/ac/crt/random IMAGE found (want 0 in sect knots)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p11: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    print("p11: knots350 diverts536 distinct520 terminals8 death7 victory350 orphans[1] riddle-extra3 reverse9")
    print("p11: combat plain18k/temp18k(incl345) win1 = 36k/37b; RNT silent30(auto10+hand19+parity285) loud7 =37")
    print("p11: danger1 {235:141} ungated gated->death0; notice0 empty")
    print("p11: gates86 plain35/tier20(Guard8/SK5/SL7) Somm7 item9 bow14 wield1; END0 retained0 rankonly0 fully-gated[] (P10-fix sect21 coded)")
    print("p11: bow43 partition14/8/1/5/5/10 legs14(BOW1) erases8x1 cap6; meals24(8+3+4+1+1+7) restores8 curing314 heal1-35")
    print("p11: took49/15 leave28labels/25left fired8 starved9 lost41 pick7 paid16 weapon-offers11 bow-offers3")
    print("p11: wizard quotas New GM4/GWM2/kit4 Vet GM7/GWM5 ranges25-34/30-39/20-29 bounds(28-37)/(36-45) guardian>=5 sun_k>=6 sun_l>=7; media44/34distinct")
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


def find_ok(sblob, frag):
    return sorted(sid for sid, v in sblob.items() if frag in v)


def _combat_at(k):
    idxs = [k.find(p) for p in ("combat_temp(", "combat_win_branch(", "combat(")]
    idxs = [i for i in idxs if i >= 0]
    return min(idxs) if idxs else len(k)


def packs_end(rules):
    return rules.find("\n=== ", rules.find("=== function pack_used() ===") + 10)


if __name__ == "__main__":
    sys.exit(main())
