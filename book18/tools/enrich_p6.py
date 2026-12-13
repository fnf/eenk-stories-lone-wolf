#!/usr/bin/env python3
"""P6 final audit (audit-only invariants) for Book 18.

Audit-only pass (B16-P11 / B17-P6 pattern re-derived for B18 numbers;
B18 P6 = B16 P11 + QA-GATE): no markers emitted, no logic/divert
change. FAILS LOUD (exit 1) on any invariant break. PATCHES empty;
writes nothing.

Invariants checked (sect/stat numbers + code fragments only):
- Structure: 350 knots / 496 diverts (496 distinct) / 10 terminals;
  death9 pure (21/53/117/218/223/224/251/258/332, game_over only) +
  victory350 (-> END). Orphans raw [1] (qa orphan_allow [] held; no
  riddle diverts in B18); generated-vs-ingest extra edges none
  (ingest 497 edges incl. the sect344 footnote 344->98 dropped by
  draft); reverse ingest-only edges exactly {344:[98]} (footnote).
  Readability split markers // P2: split long x1 sects121/238/271,
  x2 sect270.
- TODO re-derivation: all initial TODO categories recount 0.
- Combat34 knots/34 blocks: plain28 / temp5 (39/253 JewelledMace+3,
  98/344 Somm+4 possession-conditional, 278 player-4) / capped1
  (sect303 one-round loss-record form); 0 surprise/rnt_trap/
  threshold/win_branch. Evaded set [50,63,336] (allow=1, ev0=4).
  Flag sects locked (psi_immune 9, kai_immune/psychic_double/
  somm_barred/twohand_gate/undead_double/kai_half setters 0).
- RNT33 partition silent30 + loud3 (128 even10/odd6, 325 even5/odd3,
  296 pick-as-loss 0=10); mods locked via roll_rnt presence x33 +
  loud shapes; skips mix [297] (R1 sect297 band fix), unit/bespoke [].
- END/gold/meals: fixed/first-branch END-loss fragments exact dict
  (46 occ incl. sect345 conditional 6-if-KaiScreen else 10, P6
  sweep fix in enrich_p2); restores +3 sects19/59/103 (actual-delta)
  + full sects51/98/210/346; forced meals x13 (14/43/83/85/92/110/
  161/174/191/229/241/244/260) require_meal x1ea + meal gains
  109(+12)/202(+2)/270(+2); gold pays fixed dict + confiscate-all
  sects236/290/335 (pay_gold(gold) x1ea) + shop339 buy/sell amount
  sequences at sign prices; Lune 4:1 conversions coded as GC amounts
  (no wallet).
- Danger1 exact {232:251} ungated-coded (P4 lock, must-not-move;
  sect232 live siblings gated at P5) + gated->death 0; notice {}
  0 (assert empty).
- Bow47 disjoint census (FIRE_SOURCE6/ERASE_TARGET7/DRAW196/
  RESULT5/TAKE6/SHOP339/FP21) + BOW1 x6 legs exact + entry erases
  x7 positions + GWM-Bow knot call sites 1 (sect297) + Silver Bow
  sync (0 silver-bow clears in knots, bow_held silver term live).
- Gates72 sect-leg census (71 same-line + sect323 tunnel price leg):
  disc-plain29 (single27 + dual2 sects40/313) / tier25 (Guardian4/
  SunKnight4/SunLord4/SunThane3/GrandThane9/below-SunThane1) /
  item6 (SilverSeal2/Platinum2/Talisman1/Oede-or-Matho1) / Somm3 /
  bow6 / price3 (gold>=5/2/4); rank-only0, END0, dual-OR = 1
  (sect23 Oede-or-Matho), fully-gated [].
- Loud census: Took prints 64/14 sids + Leave labels 56/13 + Left
  prints 70/10 (R1: owned-found + not-owned branches x2 per leg) +
  Fired 7/7 + Starved 13/13 + Restored 7/7 +
  Lost-any ('**Lost ') 75/46 (R1 survivor prints +29: generic 23 +
  heat 5 + sect345 variable; sect34 prints twice) + Lost{ 17/17 +
  You-pick 3/3.
- Consumes: Sun-crystal erase sect64 x1; Oede/Matho consume sect113
  x1ea (Oede first); confiscation wipes sects236/290/335; silver-bow
  clears 0 book-wide in knots (silver-bracers clears only in the
  sects317/331 deterministic lose-pool).
- WIZ: toolkit pack_cap default 8 + rules assignments =10 x2;
  New ranges roll+25/+30 x2ea (+20 pouch roll x3 incl Vet),
  Vet stepper bounds (30-39)/(40-49) floors/ceilings;
  guardian>=5/sun_knight>=6/sun_lord>=7/sun_thane>=8/
  grand_thane>=9 helper fns; retained all-10 form; arrows=6 =>
  quiver x2; tagazin reset x2 (clone VAR, 0 B18 setters);
  VAR census (84 declarations, 82 b18_, 39 b18_has_*);
  Laumspur offer tunnel x6 calls + drink +4 form; kika 0;
  Curing tick 316 knot calls (R1 wired, superseding p3-curing dormancy).
- Media34: IMAGE placements exact map derived at runtime from
  enrich_p4 LARGE_MAP + INSERT_MAP (20 ill + 14 small, disjoint) +
  31 distinct PNGs present nonempty in build/full + cover 480x800
  + 0 map/ac/crt/random IMAGE lines.
- MC/directed QA-GATE locks (final): montecarlo_enabled True,
  mc_expect exact (blocks34/knots34/evAllow3/capped1/temp5),
  mc_allow_midlow ALLOW34 exact (all 34 parsed sects harness-mid<=5),
  timeouts False (baseline tot_t=4725 nonzero at N2000, 50-round
  unresolved fights at extreme ratios; held False) / evdead False
  (flip fails by design on the 3 evade sects) / sword False +
  dbl_rules_cond False (vacuous: dbl0/r1=0, 0 double setters) /
  shield False / helm True cs2 (held False cs/end 0/0 per B17-initial
  standard at P6; flipped True cs2 at R1 on N2000+N10000 probe
  evidence: per-sect deltas >= -0.1 all sects, mean 0.1->0.2; shield/
  waist grants 0) / waist False, directed_test "b18_gm".
- Verdict support (generated side): sect232 danger cond-None locked
  with gated siblings; history x9 + healing-invocation x1 + END-band
  x2 edges cond-None (ruled open at P5); sect301 below-SunThane
  complement pair gated; GrandThane-gate targets sole-inbound;
  sect98 sole inbound the Somm-gated sect316 leg; Sommerswerd
  barred setters 0.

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
BOOK18 = HERE.parent
FULL = BOOK18 / "build" / "full"
CHUNKS = book_paths(BOOK18).chunks
RULES = BOOK18 / "rules.ink"
TOOLKIT = Path(__file__).resolve().parents[2] / "engine" / "toolkit.ink"
INGEST_GRAPH = BOOK18 / "ingest_output" / "link_graph.tsv"

# R: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P6:"

PATCHES = {}

DEATH_TERMS = [21, 53, 117, 218, 223, 224, 251, 258, 332]
TERMINALS = DEATH_TERMS + [350]
DANGER = {232: 251}
REVERSE_INGEST_ONLY = {344: [98]}

TODO_CATS = ["1-link-other", "immunity", "mech-gold", "mech-item",
             "mech-meal", "nav-mech", "hand-rnt", "temp-mods", "evade-deferred"]

COMBAT_ALL = [9, 26, 33, 39, 50, 52, 57, 58, 63, 73, 98, 107, 137, 144,
              155, 165, 167, 172, 178, 183, 192, 216, 239, 253, 269, 273,
              278, 303, 304, 306, 311, 314, 336, 344]
COMBAT_TEMP = [39, 98, 253, 278, 344]
COMBAT_CAPPED = [303]
COMBAT_PLAIN = sorted(set(COMBAT_ALL) - set(COMBAT_TEMP) - set(COMBAT_CAPPED))
COMBAT_EVADED = [50, 63, 336]
PSI_IMMUNE = [9, 73, 98, 144, 172, 216, 239, 304, 306]

RNT_ALL = [10, 16, 19, 22, 41, 65, 70, 72, 93, 101, 127, 128, 141, 143,
           153, 159, 160, 162, 163, 195, 207, 248, 252, 281, 291, 296, 297,
           322, 325, 328, 334, 341, 343]
RNT_LOUD = [128, 296, 325]

END_LOSSES = {13: [1], 14: [1], 27: [2], 29: [3], 34: [4, 3], 46: [3],
              52: [4], 76: [3], 87: [5], 88: [3], 95: [4], 106: [4],
              110: [1], 113: [6], 131: [3], 137: [12, 4], 151: [6],
              154: [3], 164: [3], 172: [3], 183: [2], 213: [3], 219: [3],
              225: [1], 233: [3], 236: [3], 242: [3], 253: [5], 254: [1],
              261: [5], 269: [3], 272: [6], 273: [3], 278: [4], 290: [3],
              298: [3], 302: [2], 305: [4], 310: [4], 312: [5], 318: [1],
              335: [3], 345: [6, 10]}

MEAL_KNOTS = [14, 43, 83, 85, 92, 110, 161, 174, 191, 229, 241, 244, 260]
MEAL_GAINS = {109: 12, 202: 2, 270: 2}
GOLD_PAYS = {28: [5], 42: [3], 97: [2], 103: [2], 234: [5], 317: [20],
             323: [4]}
GOLD_GAINS = {14: [3], 85: [3], 92: [5], 109: [65], 110: [3], 146: [10],
              174: [3], 188: [10], 199: [10], 202: [3], 260: [3],
              270: [2], 277: [12]}
SHOP_BUYS = [4, 6, 2, 2, 6, 2, 6, 1, 6, 6]
SHOP_SELLS = [2, 3, 1, 1, 3, 1, 3, 1, 3, 3]
CONFISCATE = [236, 290, 335]

BOW_FIRE_SRC = [80, 114, 156, 158, 285, 293]
BOW_ERASE = [178, 192, 243, 297, 334, 336, 341]
BOW_DRAW = [196]
BOW_RESULT = [76, 102, 173, 242, 265]
BOW_TAKE = [14, 85, 110, 174, 202, 260]
BOW_SHOP = [339]
BOW_FP = [4, 8, 16, 21, 28, 53, 65, 70, 78, 87, 99, 135, 209, 218, 238,
          271, 289, 290, 295, 298, 335]
BOW47 = sorted(BOW_FIRE_SRC + BOW_ERASE + BOW_DRAW + BOW_RESULT
               + BOW_TAKE + BOW_SHOP + BOW_FP)
BOW1_TERMS = "b18_bow_held() == 1 and b18_has_quiver == 1 and b18_arrows >= 1"
FIRE_LEGS_BOW1 = [(80, 196), (114, 192), (156, 341), (158, 178),
                  (285, 243), (293, 336)]


def _gm(d):
    return "b18_has_gm(%s) == 1" % d


GM_PLAIN_BY_DISC = {
    "KaiScreen": [(15, 221), (25, 221), (205, 39), (279, 39), (330, 221)],
    "Telegnosis": [(44, 252), (210, 61)],
    "AnimalMastery": [(116, 47), (125, 47), (220, 260), (298, 47)],
    "KaiAlchemy": [(122, 46), (132, 79), (186, 262), (189, 174),
                   (200, 129), (203, 274), (300, 306), (338, 2)],
    "KaiSurge": [(132, 254), (189, 110), (285, 225)],
    "MagiMagic": [(200, 37)],
    "GrandNexus": [(64, 321), (203, 71), (326, 148), (349, 325)],
}
DUAL_PLAIN_COND = {
    (40, 291): "b18_has_gm(GrandPathsmanship) == 1 and b18_has_gm(Telegnosis) == 1",
    (313, 169): "b18_has_gm(Deliverance) == 1 and b18_has_gm(GrandPathsmanship) == 1",
}
GUARDIAN_LEGS = [(142, 166), (145, 228), (250, 96), (300, 172)]
SUNKNIGHT_LEGS = [(206, 337), (232, 5), (289, 164), (345, 149)]
SUNLORD_LEGS = [(94, 203), (196, 297), (217, 66), (232, 264)]
SUNTHANE_LEGS = [(232, 227), (276, 54), (301, 273)]
GRANDTHANE_LEGS = [(69, 187), (108, 247), (181, 320), (211, 26),
                   (230, 322), (230, 281), (233, 247), (285, 82), (300, 9)]
COMPLEMENT_LEG = (301, 52)
TIER_COND = {}
for _leg, _disc in [((142, 166), "Assimilance"), ((145, 228), "GrandHuntmastery"),
                    ((250, 96), "KaiScreen"), ((300, 172), "Assimilance")]:
    TIER_COND[_leg] = "%s and b18_is_guardian() == 1" % _gm(_disc)
for _leg, _disc in [((206, 337), "Deliverance"), ((232, 5), "KaiAlchemy"),
                    ((289, 164), "Deliverance"), ((345, 149), "GrandNexus")]:
    TIER_COND[_leg] = "%s and b18_is_sun_knight() == 1" % _gm(_disc)
for _leg, _disc in [((94, 203), "GrandHuntmastery"), ((196, 297), "MagiMagic"),
                    ((217, 66), "Telegnosis"), ((232, 264), "Telegnosis")]:
    TIER_COND[_leg] = "%s and b18_is_sun_lord() == 1" % _gm(_disc)
for _leg, _disc in [((232, 227), "KaiAlchemy"), ((276, 54), "KaiAlchemy"),
                    ((301, 273), "KaiAlchemy")]:
    TIER_COND[_leg] = "%s and b18_is_sun_thane() == 1" % _gm(_disc)
for _leg, _disc in [((69, 187), "GrandNexus"), ((108, 247), "GrandNexus"),
                    ((181, 320), "Assimilance"), ((211, 26), "Telegnosis"),
                    ((230, 322), "MagiMagic"), ((230, 281), "KaiSurge"),
                    ((233, 247), "GrandNexus"), ((285, 82), "MagiMagic"),
                    ((300, 9), "MagiMagic")]:
    TIER_COND[_leg] = "%s and b18_is_grand_thane() == 1" % _gm(_disc)
TIER_COND[COMPLEMENT_LEG] = "b18_has_gm(KaiAlchemy) == 1 and b18_is_sun_thane() == 0"
SOMM_LEGS = [(120, 101), (300, 267), (316, 98)]
ITEM_COND = {
    (3, 283): "b18_has_silver_seal == 1",
    (193, 283): "b18_has_silver_seal == 1",
    (64, 208): "b18_has_platinum_amulet == 1",
    (287, 106): "b18_has_platinum_amulet == 1",
    (64, 18): "b18_has_talisman_of_ishir == 1",
    (23, 113): "b18_has_oede == 1 or b18_has_matho_potion == 1",
}
PRICE_COND = {
    (75, 234): "gold >= 5",
    (138, 103): "gold >= 2",
}
TUNNEL_LEG = (323, 74)
TUNNEL_COND = "gold >= 4"
EXPECTED_COND = {}
for _disc, _legs in GM_PLAIN_BY_DISC.items():
    for _leg in _legs:
        EXPECTED_COND[_leg] = _gm(_disc)
EXPECTED_COND.update(DUAL_PLAIN_COND)
EXPECTED_COND.update(TIER_COND)
for _leg in SOMM_LEGS:
    EXPECTED_COND[_leg] = "has_sommerswerd() == 1"
EXPECTED_COND.update(ITEM_COND)
EXPECTED_COND.update(PRICE_COND)
for _leg in FIRE_LEGS_BOW1:
    EXPECTED_COND[_leg] = BOW1_TERMS

HISTORY_LEGS = [(56, 284), (90, 348), (112, 348), (121, 204), (175, 292),
                (194, 348), (240, 279), (280, 147), (308, 348)]
HEALING_LEGS = [(219, 269)]
END_LEGS = [(30, 232), (30, 177)]
GT_TARGET_INBOUND = {9: [300], 82: [285], 187: [69], 320: [181],
                     247: [108, 233]}

LOUD_COUNTS = {"**Took": (64, [14, 85, 92, 109, 110, 118, 146, 174, 188,
                               199, 202, 260, 270, 277]),
               "**Left": (70, [14, 85, 109, 110, 118, 174, 188, 260, 270,
                               277]),
               "[Leave": (56, [14, 85, 109, 110, 118, 146, 174, 188, 199,
                               260, 270, 277, 339]),
               "**Fired": (7, [178, 192, 243, 297, 334, 336, 341]),
               "**Starved": (13, [14, 43, 83, 85, 92, 110, 161, 174, 191,
                                  229, 241, 244, 260]),
               "**Restored": (7, [19, 51, 59, 98, 103, 210, 346]),
               "**Lost ": (75, [13, 27, 29, 34, 46, 52, 76, 87, 88, 95, 106,
                                113, 128, 131, 137, 151, 154, 164, 172, 183,
                                213, 219, 225, 233, 236, 242, 253, 254, 261,
                                269, 272, 273, 278, 290, 296, 298, 302, 305,
                                310, 312, 317, 318, 325, 331, 335, 345]),
               "**Lost {": (4, [128, 296, 325, 345]),
               "Lost {": (17, [14, 43, 83, 85, 92, 110, 128, 161, 174, 191,
                               229, 241, 244, 260, 296, 325, 345]),
               "You pick": (3, [128, 296, 325])}

MC_EXPECT = {"blocks": 34, "knots": 34, "evAllow": 3, "drain": 0,
             "surprise": 0, "capped": 1, "r1": 0, "double": 0,
             "javek": 0, "ally": 0, "carry": 0, "temp": 5, "breath": 0,
             "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0,
             "cap2ev": 0, "winbranch": 0, "thresh": 0}
MC_ALLOW = list(COMBAT_ALL)

VAR_HAS_EXPECTED = sorted([
    "b18_has_blanket", "b18_has_boar_whip", "b18_has_bow", "b18_has_breastplate",
    "b18_has_coil_rope", "b18_has_crystal_tiara", "b18_has_dessi",
    "b18_has_flask_of_aquas", "b18_has_green_gem", "b18_has_hammer",
    "b18_has_helmet", "b18_has_helshezag", "b18_has_iron_key",
    "b18_has_jewelled_mace", "b18_has_kagonite", "b18_has_korlinium",
    "b18_has_lantern", "b18_has_map_palmyrion", "b18_has_matho_potion",
    "b18_has_military_pass", "b18_has_mirror", "b18_has_oede",
    "b18_has_onyx_key", "b18_has_platinum_amulet", "b18_has_power_spike",
    "b18_has_quiver", "b18_has_rope", "b18_has_sabito", "b18_has_silver_bow",
    "b18_has_silver_bracers", "b18_has_silver_seal", "b18_has_small_sack",
    "b18_has_spyglass", "b18_has_stone_bowl", "b18_has_sun_crystal",
    "b18_has_talisman_of_ishir", "b18_has_tinderbox", "b18_has_tobacco",
    "b18_has_vashna"])

RETAINED_ALL10 = ("(RetWeaponmastery, RetAnimalControl, RetCuring, "
                  "RetInvisibility, RetHuntmastery, RetPathsmanship, "
                  "RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)")


def sdivs(stripped):
    return [int(x) for x in re.findall(r"->\s*sect(\d+)", stripped)]


def gated_nav(sblob):
    """Same-line gated sect choice legs (B18 shape: 71 of 72 gated
    legs carry the divert on the choice line; the sect323 toll leg
    is a 3-line tunnel audited separately)."""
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
    """(w, h) from JPEG SOF marker via stdlib only, else None."""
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
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 18 first (then enrich_p1..p5)")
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
    spec = importlib.util.spec_from_file_location("b18_qa_config",
                                                  BOOK18 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    qacfg = qa.QA
    counts = todo_counts(FULL, CHUNKS)

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # Structure: 350 knots / 496 diverts (496 distinct) / 10 terminals.
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    div_total = sum(len(sdivs(v)) for v in sblob.values())
    chk(div_total == 496, f"sect diverts {div_total} (want 496)")
    edges = {(sid, t) for sid, v in sblob.items() for t in sdivs(v)}
    chk(len(edges) == 496, f"distinct sect edges {len(edges)} (want 496)")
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
    incoming = {}
    for sid, v in sblob.items():
        for tgt in sdivs(v):
            incoming.setdefault(tgt, set()).add(sid)
    orphans = sorted(set(tables) - set(incoming))
    chk(orphans == [1],
        f"orphans {orphans} (want [1] raw start only)")
    chk(qacfg.get("orphan_allow") == [],
        "qa orphan_allow drift (want [] held)")
    for _sid, _want in ((121, 1), (238, 1), (270, 2), (271, 1)):
        chk(tables.get(_sid, "").count("// P2: split long") == _want,
            f"sect{_sid} P2 split marker drift (want x{_want})")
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
        chk(sum(len(v) for v in raw.values()) == 497,
            "ingest edges !=497 (want 497 incl. sect344 footnote)")
        extra = {}
        for sid, v in sblob.items():
            ex = sorted(set(sdivs(v)) - raw.get(sid, set()))
            if ex:
                extra[sid] = ex
        chk(extra == {},
            f"diverts not in ingest graph {extra} (want none; no riddle diverts)")
        reverse = {}
        for sid, tgts in raw.items():
            miss = sorted(tgts - set(sdivs(sblob.get(sid, ""))))
            if miss:
                reverse[sid] = miss
        chk(reverse == REVERSE_INGEST_ONLY,
            f"ingest-only reverse edges {reverse} (want {REVERSE_INGEST_ONLY} footnote)")
    for cat in TODO_CATS:
        chk(counts.get(cat, 0) == 0, f"TODO {cat} remaining {counts.get(cat, 0)} (want 0)")
    chk(sum(counts.values()) == 0, f"TODO total {sum(counts.values())} (want 0)")

    # Combat34 partition + flag setter censuses.
    def find_all(pat):
        out = []
        for sid, v in sorted(sblob.items()):
            out.extend([sid] * len(re.findall(pat, v)))
        return out
    chk(find_all(r"->\s*combat\(") == COMBAT_PLAIN, "combat plain28 set drift")
    chk(find_all(r"->\s*combat_temp\(") == COMBAT_TEMP, "combat temp5 set drift")
    chk(find_all(r"->\s*combat_capped\(") == COMBAT_CAPPED, "combat capped1 set drift")
    chk(find_all(r"->\s*combat_win_branch\(|->\s*combat_threshold\(") == [],
        "win_branch/threshold combat found (want 0)")
    chk(find_all(r"combat_surprise\(|combat_rnt_trap\(") == [],
        "surprise/rnt_trap combat found (want 0)")
    chk('-> combat_capped("Lavas", 45, 45, 0, 0, 0, 1)' in sblob[303],
        "sect303 capped exact call drift (want Lavas 45/45 max_rounds1)")
    call_re = re.compile(r'->\s*(combat\w*)\(".*?",\s*([\w-]+)(?:,\s*([\w-]+))?(?:,\s*(\d+))?(?:,\s*(\d+))?(?:,\s*(\d+))?(?:,\s*([\w-]+))?(?:,\s*(-?\d+))?\)')
    evaded = []
    for sid, v in sorted(sblob.items()):
        for m in call_re.finditer(v):
            if m.group(4) == "1" and m.group(5) == "4":
                evaded.append(sid)
    chk(sorted(evaded) == COMBAT_EVADED, f"evaded set {sorted(evaded)} (want {COMBAT_EVADED} allow1/ev0=4)")
    for sid, frag in ((39, "{ b18_has_jewelled_mace == 1:\n    ~ delta39 = 3"),
                      (253, "{ b18_has_jewelled_mace == 1:\n    ~ delta253 = 3"),
                      (98, "{ has_sommerswerd() == 1:\n    ~ delta98 = 4"),
                      (344, "{ has_sommerswerd() == 1:\n    ~ delta344 = 4")):
        chk(frag in sblob[sid], f"sect{sid} temp delta guard drift ({frag[:40]}...)")
    chk('-> combat_temp("Eldenoran Ambushers", 38, 42, 0, 0, 0, -4, 99)' in sblob[278],
        "sect278 player-4 temp drift")
    for frag, want in (("b18_psi_immune = 1", PSI_IMMUNE),
                       ("b18_kai_immune = 1", []),
                       ("b18_psychic_double = 1", []),
                       ("b18_somm_barred = 1", []),
                       ("b18_twohand_gate = 1", []),
                       ("b18_undead_double = 1", []),
                       ("b18_kai_half = 1", []),
                       ("b18_force_unarmed = 1", []),
                       ("double_eloss = 1", [])):
        got = sorted(sid for sid, v in sblob.items() if frag in v)
        chk(got == want, f"setter census {frag}: {got} (want {want})")

    # RNT33: knot set + roll presence + loud shapes.
    rnt_got = sorted(sid for sid, v in sblob.items() if "roll_rnt()" in v
                     and "TODO" not in v and sid in RNT_ALL)
    chk(sorted(set(rnt_got)) == RNT_ALL, f"RNT knot set drift {sorted(set(rnt_got))}")
    for sid in RNT_ALL:
        chk("roll_rnt()" in sblob[sid], f"sect{sid} RNT roll missing")
    chk("~ temp loss128 = 6" in sblob[128] and "~ loss128 = 10" in sblob[128]
        and "pick128 == 8" in sblob[128],
        "sect128 loud even10/odd6 shape drift")
    chk("~ temp loss325 = 3" in sblob[325] and "~ loss325 = 5" in sblob[325]
        and "pick325 == 8" in sblob[325],
        "sect325 loud even5/odd3 shape drift")
    chk("{ pick296 == 0:" in sblob[296] and "~ pick296 = 10" in sblob[296]
        and "~ lw_end = lw_end - pick296" in sblob[296],
        "sect296 loud pick-as-loss shape drift")
    chk(qacfg.get("rnt_mix_skip") == [297]
        and qacfg.get("rnt_unit_loop_skip") == []
        and qacfg.get("rnt_bespoke_skip") == [],
        "rnt skips drift (want mix[297]/unit[]/bespoke[])")

    # END losses / restores / meals / gold exact fragments.
    got_losses = {}
    for sid, v in sblob.items():
        amts = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", v)]
        if amts:
            got_losses[sid] = amts
    # sect296 pick-as-loss is variable-form (not digit); digit dict is
    # everything else incl. sect345 conditional branches [6, 10].
    chk(got_losses == END_LOSSES,
        f"END-loss fragments drift (want {END_LOSSES}, got {got_losses})")
    chk("{ b18_has_gm(KaiScreen) == 1:" in sblob[345]
        and "~ lw_end = lw_end - 6" in sblob[345]
        and "{ b18_has_gm(KaiScreen) == 0:" in sblob[345]
        and "~ lw_end = lw_end - 10" in sblob[345],
        "sect345 conditional -6/-10 (KaiScreen) drift (P6 sweep fix)")
    for sid in (19, 59, 103):
        chk("~ lw_end = lw_end + 3" in sblob[sid] and "**Restored" in sblob[sid],
            f"sect{sid} restore+3 actual-delta drift")
    for sid in (51, 98, 210, 346):
        chk("lw_end = lw_end_max" in sblob[sid] and "**Restored" in sblob[sid],
            f"sect{sid} full-restore drift")
    for sid in MEAL_KNOTS:
        chk(sblob[sid].count("b18_require_meal") == 1,
            f"sect{sid} require_meal count drift (want x1)")
    chk(find_all(r"b18_require_meal") == MEAL_KNOTS, "require_meal knot set drift")
    for sid, n in sorted(MEAL_GAINS.items()):
        chk(f"add_meals_partial({n})" in sblob[sid],
            f"sect{sid} meal gain drift (want +{n})")
    for sid, amts in sorted(GOLD_PAYS.items()):
        got = [int(x) for x in re.findall(r"b18_pay_gold\((\d+)\)", sblob[sid])]
        chk(got == amts, f"sect{sid} fixed gold pays drift {got} (want {amts})")
    for sid, amts in sorted(GOLD_GAINS.items()):
        got = [int(x) for x in re.findall(r"add_gold\((\d+)\)", sblob[sid])]
        chk(got == amts, f"sect{sid} gold gains drift {got} (want {amts})")
    chk([int(x) for x in re.findall(r"b18_pay_gold\((\d+)\)", sblob[339])] == SHOP_BUYS,
        "sect339 shop buy amounts drift (want sign-price sequence)")
    chk([int(x) for x in re.findall(r"add_gold\((\d+)\)", sblob[339])] == SHOP_SELLS,
        "sect339 shop sell amounts drift (want sign-price sequence)")
    for sid in CONFISCATE:
        chk(sblob[sid].count("b18_pay_gold(gold)") == 1
            and "weapons = ()" in sblob[sid] and "pack = ()" in sblob[sid],
            f"sect{sid} confiscate-all shape drift")
    chk(blob.count("b18_pay_gold(gold)") == 3,
        "pay_gold(gold) calls !=3 (want confiscations only)")

    # Danger / notice.
    chk(qacfg.get("danger_choices") == DANGER, "qa danger_choices drift (want {232:251})")
    chk(qacfg.get("notice_texts") == {}, "qa notice_texts drift (want {})")
    gated = gated_nav(sblob)
    got_cond = {(s, t): c for s, t, c in gated}
    def cond_of(s, t):
        return got_cond.get((s, t))
    for sid, tgt in DANGER.items():
        line_ok = any(ln.strip().startswith("+ [") and f"-> sect{tgt}" in ln
                      and "(Danger!)" in ln for ln in sblob[sid].splitlines())
        chk(cond_of(sid, tgt) is None and line_ok,
            f"sect{sid} danger leg {tgt} drift (want ungated (Danger!) leg)")
    chk(cond_of(232, 5) == "b18_has_gm(KaiAlchemy) == 1 and b18_is_sun_knight() == 1"
        and cond_of(232, 227) == "b18_has_gm(KaiAlchemy) == 1 and b18_is_sun_thane() == 1"
        and cond_of(232, 264) == "b18_has_gm(Telegnosis) == 1 and b18_is_sun_lord() == 1",
        "sect232 live siblings drift (want KA+SK / KA+ST / TE+SL gated)")
    gated_death = [(s, t) for s, t, _c in gated if t in DEATH_TERMS]
    chk(gated_death == [], f"gated legs to pure-death terminals {gated_death} (want 0)")
    chk("(Notice" not in blob and "Notice!" not in blob,
        "notice label found in knots (want 0 coded)")

    # Bow47 census + BOW1 legs + erases.
    chk(len(BOW47) == 47 and len(set(BOW47)) == 47, "bow47 partition lists drift")
    for leg in FIRE_LEGS_BOW1:
        chk(cond_of(*leg) == BOW1_TERMS, f"BOW1 leg {leg} drift (want {BOW1_TERMS})")
    bow_gated = sorted((s, t) for s, t, c in gated if "b18_bow_held()" in c)
    chk(bow_gated == sorted(FIRE_LEGS_BOW1), f"BOW1 gated legs drift {bow_gated}")
    for sid in BOW_ERASE:
        chk(sblob[sid].count("b18_use_arrow") == 1,
            f"sect{sid} entry arrow erase !=1 (want x1)")
    for sid in (178, 192, 336):
        chk(sblob[sid].index("b18_use_arrow") < sblob[sid].index("-> combat("),
            f"sect{sid} erase-before-combat drift")
    chk(sblob[243].index("b18_use_arrow") < sblob[243].index("-> sect167"),
        "sect243 erase-before-divert drift")
    for sid in (297, 334, 341):
        chk(sblob[sid].index("b18_use_arrow") < sblob[sid].index("roll_rnt()"),
            f"sect{sid} erase-before-roll drift")
    for sid in BOW_DRAW + BOW_RESULT + BOW_TAKE + BOW_SHOP:
        chk("b18_use_arrow" not in sblob[sid],
            f"sect{sid} arrow erase found (want 0 outside ERASE targets)")
    chk(blob.count("b18_gwm_bow()") == 1 and "b18_gwm_bow()" in sblob[297],
        "GWM-Bow knot call sites drift (want x1 sect297 only)")
    chk(rules.count("[Bow (RNT +5)]") == 2 and rules.count("[Bow (RNT +3)]") == 0,
        "picker Bow RNT labels drift (want +5 x2, +3 x0)")

    # Gates72 census: exact conds + partition + fully-gated + open rulings.
    chk(len(BOW47) == 47 and len(gated) == 71 and len(EXPECTED_COND) == 71,
        f"gated same-line legs {len(gated)}/EXPECTED {len(EXPECTED_COND)} (want 71+1 tunnel)")
    chk(got_cond == EXPECTED_COND,
        "gated cond census drift (want exact EXPECTED_COND71 same-line)")
    _plain_n = sum(len(v) for v in GM_PLAIN_BY_DISC.values()) + len(DUAL_PLAIN_COND)
    chk(_plain_n == 29 and len(TIER_COND) == 25 and len(ITEM_COND) == 6
        and len(SOMM_LEGS) == 3 and len(FIRE_LEGS_BOW1) == 6
        and len(PRICE_COND) == 2,
        "gated class partition counts drift (want plain29/tier25/item6/somm3/bow6/price2+tunnel)")
    chk(len(GUARDIAN_LEGS) == 4 and len(SUNKNIGHT_LEGS) == 4
        and len(SUNLORD_LEGS) == 4 and len(SUNTHANE_LEGS) == 3
        and len(GRANDTHANE_LEGS) == 9 and COMPLEMENT_LEG in TIER_COND,
        "tier subcounts drift (want Guardian4/SK4/SL4/ST3/GT9/below1)")
    # sect323 tunnel price leg (the sole multi-line gated leg).
    _l323 = sblob[323].splitlines()
    _i323 = next(i for i, ln in enumerate(_l323) if "pay the gateman" in ln.lower())
    chk(_l323[_i323].strip().startswith("+ { gold >= 4 }")
        and "b18_pay_gold(4)" in "\n".join(_l323[_i323:_i323 + 3])
        and any("-> sect74" in ln for ln in _l323[_i323:_i323 + 4]),
        "sect323 tunnel price leg drift (want gold>=4 tunnel ->74 with pay4)")
    or_conds = [(s, t) for s, t, c in gated if " or " in c]
    chk(or_conds == [(23, 113)], f"dual-OR gated conds {or_conds} (want sect23 Oede-or-Matho only)")
    chk(not any("lw_end" in c for _s, _t, c in gated), "END-gated choice leg found (want 0)")
    chk(not any("b18_has_retained" in c for _s, _t, c in gated),
        "retained-gated choice leg found (want 0)")
    fully = []
    for sid, v in sblob.items():
        choices = [ln.strip() for ln in v.splitlines()
                   if ln.strip().startswith("+ ") ]
        nav = [c for c in choices if "-> sect" in c]
        if nav and all(re.match(r"\+\s*\{", c) for c in nav):
            fully.append(sid)
    chk(fully == [], f"fully-gated knots {fully} (want [])")
    for a, b in HISTORY_LEGS + HEALING_LEGS + END_LEGS:
        chk(cond_of(a, b) is None and (a, b) in edges,
            f"open-ruling leg {a}->{b} drift (want ungated edge)")
    chk(cond_of(301, 273) == TIER_COND[(301, 273)]
        and cond_of(301, 52) == TIER_COND[COMPLEMENT_LEG],
        "sect301 SunThane/below-SunThane complement pair drift")
    for tgt, want in GT_TARGET_INBOUND.items():
        chk(sorted(incoming.get(tgt, set())) == want,
            f"GrandThane target sect{tgt} inbound drift (want {want})")
    chk(incoming.get(98) == {316},
        "sect98 inbound drift (want sole Somm-gated sect316 leg)")

    # Loud census exact.
    for frag, (want_n, want_sids) in LOUD_COUNTS.items():
        got_n = sum(v.count(frag) for v in sblob.values())
        got_sids = sorted(sid for sid, v in sblob.items() if frag in v)
        chk(got_n == want_n and got_sids == want_sids,
            f"loud census {frag!r}: {got_n}/{got_sids} (want {want_n}/{want_sids})")

    # Consumes + silver retention in knots.
    chk(sblob[64].count("~ b18_has_sun_crystal = 0") == 1,
        "sect64 Sun-crystal erase drift (want x1)")
    chk(sblob[113].count("~ b18_has_oede = 0") == 1
        and sblob[113].count("~ b18_has_matho_potion = 0") == 1,
        "sect113 Oede/Matho consume drift (want x1ea, Oede first)")
    chk("b18_has_silver_bow = 0" not in blob,
        "silver-bow clear in knots found (want retention)")
    chk(sorted(sid for sid, v in sblob.items()
               if "b18_has_silver_bracers = 0" in v) == [317, 331],
        "silver-bracers clears drift (want lose-pool sects317/331 only)")

    # WIZ / rules census.
    chk("VAR pack_cap" in toolkit and "pack_cap = 10" in rules
        and rules.count("pack_cap = 10") == 2,
        "pack_cap drift (want toolkit VAR + rules =10 x2)")
    chk(rules.count("roll_rnt() + 25") == 2 and rules.count("roll_rnt() + 30") == 2,
        "New CS/END roll ranges drift (want +25/+30 x2ea)")
    chk(rules.count("roll_rnt() + 20") == 3, "Gold pouch roll forms drift (want x3)")
    chk(rules.count("~ lw_cs = 30") == 5 and rules.count("~ lw_cs = 39") == 4
        and rules.count("~ lw_end_max = 40") == 5
        and rules.count("~ lw_end_max = 49") == 4,
        "Vet stepper bounds drift (want CS30 x5/CS39 x4, END40 x5/END49 x4)")
    for fn_name, frag in (("b18_is_guardian", "LIST_COUNT(grand_master) >= 5"),
                          ("b18_is_sun_knight", "LIST_COUNT(grand_master) >= 6"),
                          ("b18_is_sun_lord", "LIST_COUNT(grand_master) >= 7"),
                          ("b18_is_sun_thane", "LIST_COUNT(grand_master) >= 8"),
                          ("b18_is_grand_thane", "LIST_COUNT(grand_master) >= 9")):
        _fn = rules[rules.index("=== function %s() ===" % fn_name):]
        chk(frag in _fn[:200], f"{fn_name} definition drift (want {frag})")
    chk("VAR retained = " + RETAINED_ALL10 in rules
        and rules.count(RETAINED_ALL10) == 2
        and "LIST Retained = " + RETAINED_ALL10[1:-1] in rules,
        "retained all-10 form drift (want LIST + VAR + wiz_reset assign)")
    arrows6 = [m.start() for m in re.finditer(r"~ b18_arrows = 6", rules)]
    chk(len(arrows6) == 2, "rules wizard arrows=6 grants !=2")
    for pos in arrows6:
        seg = rules[max(0, pos - 400):pos]
        chk("~ b18_has_quiver = 1" in seg,
            "rules arrows=6 grant without quiver set (want arrows=>quiver)")
    chk(rules.count("b18_tagazin_margin = 0") == 2,
        "tagazin_margin resets drift (want x2 clone VAR)")
    chk(rules.count("-> b18_offer_laumspur") == 6,
        "laumspur win-exit offer calls drift (want x6)")
    chk("lw_end = lw_end + 4" in rules, "laumspur drink +4 form drift")
    chk("b18_offer_laumspur" not in blob, "laumspur offer found in sect knots (want 0)")
    declared = re.findall(r"^VAR (\w+)", rules, re.M)
    chk(len(declared) == 84, f"rules VAR declarations {len(declared)} (want 84 anchored)")
    _b18v = sorted({v for v in declared if v.startswith("b18_")})
    chk(len(_b18v) == 82, f"b18_ VAR distinct {len(_b18v)} (want 82)")
    _has = sorted(v for v in declared if v.startswith("b18_has_"))
    chk(_has == VAR_HAS_EXPECTED, f"b18_has_* VARs drift (want exact 39 list)")
    chk("kika" not in rules.lower(), "kika VAR found in rules (want absent)")
    chk(blob.count("~ b18_curing_tick(0)") == 316
        and blob.count("end_section_healing(0)") == 316
        and blob.count("end_section_healing(1)") == 34,
        "curing/healing census drift (want tick316, heal0x316/heal1x34)")
    chk("b18_plane" not in rules
        and '-> combat_capped("Lavas", 45, 45, 0, 0, 0, 1)' in sblob[303],
        "sect303 capped/no-hook drift (want capped clone, no plane hook)")

    # Media34 derived at runtime from enrich_p4 maps (no blind retype).
    pspec = importlib.util.spec_from_file_location("b18_p4", HERE / "enrich_p4.py")
    p4 = importlib.util.module_from_spec(pspec)
    pspec.loader.exec_module(p4)
    want_img = {}
    for ill, sid in sorted(p4.LARGE_MAP.items()):
        want_img.setdefault(sid, []).append("ill%d.png" % ill)
    for sid, spec4 in sorted(p4.INSERT_MAP.items()):
        want_img.setdefault(sid, []).append(spec4[0])
    chk(len(p4.LARGE_MAP) == 20 and len(p4.INSERT_MAP) == 14
        and sum(len(v) for v in want_img.values()) == 34
        and sorted(set(p4.LARGE_MAP.values()) & set(p4.INSERT_MAP)) == [],
        "P4 map sizes drift (want LARGE20 + INSERT14, disjoint = 34)")
    img_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                img_hits.setdefault(sid, []).append(s.split(":", 1)[1].strip())
    chk({k: sorted(v) for k, v in img_hits.items()} == {k: sorted(v) for k, v in want_img.items()},
        "IMAGE placements drift (want 34 exact P4-derived map)")
    chk(sum(len(v) for v in img_hits.values()) == 34, "IMAGE placement total !=34")
    uniq_png = sorted({fn for v in img_hits.values() for fn in v})
    chk(len(uniq_png) == 31, f"distinct inline PNGs {len(uniq_png)} (want 31)")
    for fn in uniq_png:
        png = FULL / fn
        chk(png.exists() and png.stat().st_size > 0,
            f"inline PNG missing/empty in build/full: {fn}")
    cover = FULL / "cover.jpg"
    chk(cover.exists() and jpeg_dims(cover) == (480, 800)
        and cover.stat().st_size >= 50000,
        "cover.jpg drift (want present 480x800 >=50KB)")
    chk(not any(ln.strip().startswith("# IMAGE:")
                and any(k in ln.strip().split(":", 1)[1]
                        for k in ("map", "ac", "crt", "random"))
                for txt in tables.values() for ln in txt.splitlines()),
        "map/ac/crt/random IMAGE found (want 0 in sect knots)")

    # --- R5/tunnel-sweep: tunnel-return crash lock ----------------------
    # Section knots are entered by normal divert; a bare ->-> (tunnel
    # return) in a weave branch pops an empty frame stack and crashes
    # inkcpp_cl at runtime (B21 R2/B29 R5 class). Exit branches now
    # fall through their "-" gather. Legit tunnels live in rules.ink,
    # never in section chunks (book18 R5/tunnel-sweep).
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book18 lock)")

    # QA-GATE final locks: MC + directed + expects.
    chk(qacfg.get("expected_combat_knots") == 34
        and qacfg.get("expected_combat_blocks") == 34
        and qacfg.get("expected_rnt_knots") == 33,
        "qa expects drift (want 34/34/33)")
    chk(qacfg.get("montecarlo_enabled") is True, "MC enabled drift (want True)")
    chk(qacfg.get("mc_expect") == MC_EXPECT, "mc_expect drift (want exact P6 locks)")
    chk(qacfg.get("mc_allow_midlow") == MC_ALLOW, "mc_allow_midlow drift (want ALLOW34)")
    chk(qacfg.get("mc_check_timeouts_zero") is False
        and qacfg.get("mc_check_evdead_zero") is False
        and qacfg.get("mc_check_sword") is False
        and qacfg.get("mc_dbl_rules_cond") is False
        and qacfg.get("mc_check_shield") is False
        and qacfg.get("mc_check_helm") is True
        and qacfg.get("mc_check_waist") is False
        and qacfg.get("mc_helm_cs") == 2 and qacfg.get("mc_helm_end") == 0,
        "MC check flags drift (want helm True cs2 flipped at R1 on N2000+N10000 evidence, all other checks False held)")
    chk(qacfg.get("directed_test") == "b18_gm",
        "directed_test drift (want b18_gm)")

    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    print("p6: knots350 diverts496 distinct496 terminals10 death9 victory350 orphans[1] ingest497 footnote344->98")
    print("p6: combat plain28/temp5/capped1 = 34k/34b evaded3; RNT silent30 loud3 =33")
    print("p6: danger1 {232:251} ungated gated->death0; notice0 empty")
    print("p6: gates72 plain29/tier25(G4/SK4/SL4/ST3/GT9/below1) item6 somm3 bow6 price3; END0 retained0 or1 fully-gated[]")
    print("p6: bow47 partition6/7/1/5/6/1/21 legs6(BOW1) erases7x1; meals13+gains3 gold pays/gains/shop locked")
    print("p6: took64 leave56/left35 fired7 starved13 restored7 lost46 pick3")
    print("p6: wizard New roll+25/+30 Vet bounds(30-39)/(40-49) guardian>=5 sun_k>=6 sun_l>=7 sun_t>=8 grand_t>=9; media34/31distinct")
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
