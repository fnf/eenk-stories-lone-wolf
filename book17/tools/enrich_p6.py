#!/usr/bin/env python3
"""P6 final audit (audit-only invariants) for Book 17.

Audit-only pass (B16-P11 pattern re-derived for B17 numbers; B17 P6 =
B16 P11 + QA-GATE): no markers emitted, no logic/divert change.
FAILS LOUD (exit 1) on any invariant break. PATCHES empty; writes
nothing.

Invariants checked (sect/stat numbers + code fragments only):
- Structure: 350 knots / 537 diverts (537 distinct) / 17 terminals;
  death16 pure (5/55/65/72/99/134/173/178/212/215/238/257/269/316/319/
  328, game_over only) + victory350 (-> END). Orphans raw [1,239]
  (qa orphan_allow [239], sect239 fn15 no-path held); generated-
  vs-ingest extra edges exactly the 3 coded riddle legs
  {69:[10], 213:[20], 322:[100]}; reverse ingest-only edges
  10 occ / 8 sids pre-existing draft selection (0 introduced
  P4/P5/P6). Sect1 // P2: split long marker x1.
- TODO re-derivation: all initial TODO categories recount 0.
- Combat52 knots/52 blocks: plain41 / temp6 (21/42/50/67/132/137) /
  win_branch2 (53 cap2, 230 cap1) / threshold3 (45/216/341, stop
  END<=25); 0 capped/surprise/rnt_trap. Flag sects locked
  (psi_immune 30, kai_immune 5 subset, psychic_double 31/279,
  kai_half setters 0, somm_barred 23/50/77(cond)/239/242/275, twohand_gate
  67/137, undead_double 214 only); evaded set [21,35,89,110,130,145,
  264,275,278,281,310]; sect45 eend = 60 - b17_tagazin_margin form.
- RNT32 partition silent29 + loud3 (75 pick END-loss doubled unless
  Deliverance, 123 pick margin, 131 pick END-loss); mods locked via
  roll_rnt presence x32 + loud shapes; skips mix [56,206],
  unit [], bespoke [].
- END/gold/meals: fixed END-loss fragments exact dict (41 occ);
  restores sect16 (+3 actual-delta) + sect155 (full); forced meals
  x3 [270,298,314] require_meal x1ea; gold real txn sect63 only
  (pay_gold(gold) x1, Lost print).
- Danger1 exact {90:215} ungated-coded; sect64->238 Somm-gated at R1
  (supersedes P6 judgment (a) verdict KEEP, decisions.log p6-sect64)
  + siblings open (125 ungated; 113/296 gated at 90);
  gated->death exact [(64,238)] R1; notice {} 0 (assert empty).
- Bow24 disjoint census (FIRE9/ERASE_TARGET3/RESULT261/FP11, TAKE0/
  SPECIAL0) + BOW1 x9 legs exact + entry erases x3 positions
  (244/281/287) + GWM-Bow knot call sites 0 + Silver Bow sync
  (0 silver clears in knots, bow_held silver term in rules).
- Gates82 same-line sect-leg census by disjoint priority classes (R1: +sect64 Somm)
  (bow9 / Somm10 / GM-tier21 incl rank-only1 + complements2 /
  GM-plain33 incl OR-leg / item9; END0/retained0), Guardian-bearing
  3 / SunKnight 2 / SunLord 8+1 / SunThane 5+1 exact, dual-OR = 1
  (sect180 KaiAlchemy-or-GrandNexus), fully-gated [].
- Loud census: Took prints 12/6 sids + Leave labels 17/9 + Left
  prints 11/5 + Fired 3/3 + Starved 3/3 + Restored 2/2 + Lost-any 45/45
  (41 fixed R3 survivor prints + 3 dynamic + sect171 erase) + Lost{ 6/6
  + You-pick 4/4.
- Consumes: named erases (Sabito13, Rope285, Onyx103/192) x1ea;
  sect171 erase-all shape; silver clears 0ea book-wide in knots.
- WIZ: toolkit pack_cap default 8 + rules assignments =10 x2;
  New ranges roll+25/+30 x2ea (+20 pouch roll x3 incl Vet),
  Vet stepper bounds (29-38)/(38-47) floors/ceilings;
  guardian>=5/sun_knight>=6/sun_lord>=7/sun_thane>=8 helper fns;
  retained all-10 form; arrows=6 => quiver x2; tagazin reset x2;
  VAR census (63 distinct declarations, 61 b17_, 22 b17_has_*; R1 +b17_spike_dagger);
  Laumspur offer tunnel x5 calls (4 win + threshold break-off R1) + drink +4 form; kika 0.
- Media44: IMAGE placements exact map derived at runtime from
  enrich_p4 LARGE_MAP + INSERT_MAP (20 ill + 24 small) + 33
  distinct PNGs present nonempty in build/full + cover 480x800
  + 0 map/ac/crt/random IMAGE lines.
- MC/directed QA-GATE locks (final): montecarlo_enabled True,
  mc_expect exact (blocks51/knots51: sect45 eend-margin expression
  invisible to harness call_re, thresh2 of 3 parsed),
  mc_allow_midlow ALLOW50 exact, timeouts True / evdead False /
  sword True + dbl_rules_cond True (R2 flip: double=2 sects110/167 probe
  PASS N2000+N10000 no negative lines, B13 precedent; decisions.log
  r2-mc-sword) / shield False / helm True cs2 (R1 flip; shield/waist grants 0) /
  waist False, directed_test "b17_gm" (mc_dbl_rules_cond True at R2, above).
- Verdict support (generated side): sect64 danger Somm-gated locked (R1);
  sect90 danger open + Somm/PowerSpike siblings gated; sect254 +
  sect300 complement pairs gated with third legs open; history x5 +
  mind x5 edges cond-None; two-handed/Somm-bar setter censuses;
  sect303 no-hook (0 combat calls, no plane frag in rules);
  Sun Thane entry-gate call sites = sects136/161/196/253/300/332.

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
BOOK17 = HERE.parent
FULL = BOOK17 / "build" / "full"
CHUNKS = book_paths(BOOK17).chunks
RULES = BOOK17 / "rules.ink"
TOOLKIT = Path(__file__).resolve().parents[2] / "engine" / "toolkit.ink"
INGEST_GRAPH = BOOK17 / "ingest_output" / "link_graph.tsv"

# R: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P6:"

PATCHES = {}

DEATH_TERMS = [5, 55, 65, 72, 99, 134, 173, 178, 212, 215, 238, 257,
               269, 316, 319, 328]
TERMINALS = DEATH_TERMS + [350]
DANGER = {90: 215}  # R1: sect64->238 gated at P5
RIDDLE_EXTRA = {69: [10], 213: [20], 322: [100]}
# Dec 11: 303:[98] dropped -- sect303 href is cross-book (../../lw/18dotd/
# sect98.htm), now skipped by ingest local_sect_id guard (was basename FP).
REVERSE_INGEST_ONLY = {10: [69], 20: [213], 23: [339], 50: [339],
                       100: [322], 239: [23, 242, 339], 242: [339]}

TODO_CATS = ["1-link-other", "immunity", "mech-gold", "mech-item",
             "mech-meal", "nav-mech", "hand-rnt", "temp-mods"]

COMBAT_ALL = [21, 23, 27, 31, 35, 38, 42, 43, 45, 50, 53, 67, 74, 77,
              81, 89, 96, 110, 111, 121, 125, 130, 132, 137, 142, 145,
              154, 167, 210, 214, 216, 230, 237, 239, 242, 243, 260,
              264, 275, 277, 278, 279, 281, 285, 287, 288, 308, 310,
              336, 337, 341, 347]
COMBAT_TEMP = [21, 42, 50, 67, 132, 137]
COMBAT_WIN = [53, 230]
COMBAT_THRESH = [45, 216, 341]
COMBAT_PLAIN = sorted(set(COMBAT_ALL) - set(COMBAT_TEMP)
                      - set(COMBAT_WIN) - set(COMBAT_THRESH))
COMBAT_EVADED = [21, 35, 89, 110, 130, 145, 264, 275, 278, 281, 310]
PSI_IMMUNE = [35, 42, 43, 45, 53, 77, 96, 111, 121, 125, 130, 132,
              142, 145, 154, 167, 214, 216, 230, 237, 260, 264, 277,
              278, 281, 287, 288, 308, 310, 341]
KAI_IMMUNE = [35, 130, 167, 264, 281]
PSYCHIC_DOUBLE = [31, 279]
SOMM_BARRED = [23, 50, 77, 239, 242, 275]  # R3: +77 conditional (spike-fight only)

RNT_ALL = [3, 18, 19, 36, 51, 56, 60, 62, 75, 86, 113, 123, 124, 131,
           148, 175, 176, 182, 185, 188, 189, 197, 201, 206, 218, 246,
           268, 274, 296, 301, 323, 344]
RNT_LOUD = [75, 123, 131]

END_LOSSES = {4: [2], 8: [10], 11: [2], 24: [8], 25: [10], 44: [3],
              46: [2], 47: [3], 49: [3], 50: [4], 52: [10], 66: [6],
              74: [2], 87: [2], 93: [1], 112: [2], 126: [3], 132: [3],
              136: [3], 143: [4], 144: [4], 158: [2], 184: [5],
              187: [4], 203: [2], 211: [10], 231: [5], 232: [5],
              234: [1], 245: [5], 255: [2], 265: [10], 276: [1],
              280: [1], 281: [2], 291: [2], 297: [5], 325: [2],
              326: [2], 331: [3], 342: [2]}

MEAL_KNOTS = [270, 298, 314]

BOW_FIRE = [6, 8, 24, 52, 103, 120, 265, 283, 330]
BOW_ERASE = [244, 281, 287]
BOW_RESULT = [261]
BOW_FP = [1, 51, 73, 129, 134, 177, 189, 195, 236, 240, 329]
BOW24 = sorted(BOW_FIRE + BOW_ERASE + BOW_RESULT + BOW_FP)
BOW1_TERMS = "b17_bow_held() == 1 and b17_has_quiver == 1 and b17_arrows >= 1"
FIRE_LEGS_BOW1 = [(6, 287), (8, 287), (24, 244), (52, 287), (103, 287),
                  (120, 287), (265, 287), (283, 244), (330, 281)]
EXPECTED_INBOUND = {281: [330],
                    287: [6, 8, 52, 103, 120, 265]}


def _gm(d):
    return "b17_has_gm(%s) == 1" % d


GM_PLAIN_BY_DISC = {
    "KaiAlchemy": [(20, 136), (32, 136), (59, 176), (117, 61),
                   (139, 217), (143, 136), (170, 121), (171, 112),
                   (192, 136), (203, 136)],
    "Assimilance": [(37, 208), (58, 208), (163, 208), (205, 347),
                    (227, 347), (247, 208)],
    "KaiSurge": [(8, 96), (52, 96), (265, 96)],
    "Telegnosis": [(54, 262), (141, 286), (249, 333)],
    "MagiMagic": [(139, 81), (170, 92), (171, 46)],
    "KaiScreen": [(9, 325), (122, 325)],
    "GrandPathsmanship": [(95, 229), (266, 202)],
    "AnimalMastery": [(59, 337)],
    "GrandNexus": [(71, 175)],
    "GrandHuntmastery": [(105, 272)],
}
OR_LEG = (180, 86)
OR_COND = "b17_has_gm(KaiAlchemy) == 1 or b17_has_gm(GrandNexus) == 1"
GUARDIAN_LEGS = [(2, 279), (26, 267), (330, 234)]
SUNKNIGHT_LEGS = [(241, 53), (272, 230)]
SUNLORD_LEGS = [(59, 15), (106, 313), (117, 39), (152, 9), (165, 9),
                (196, 326), (254, 123), (343, 9)]
SUNTHANE_LEGS = [(161, 133), (196, 29), (253, 312), (300, 223),
                 (332, 155)]
RANK_ONLY_LEG = (136, 273)
COMPLEMENT_LEGS = [(254, 216), (300, 131)]
TIER_COND = {}
for _leg, _disc in [((2, 279), "KaiSurge"), ((26, 267), "KaiScreen"),
                    ((330, 234), "KaiSurge")]:
    TIER_COND[_leg] = "%s and b17_is_guardian() == 1" % _gm(_disc)
for _leg, _disc in [((241, 53), "KaiAlchemy"), ((272, 230), "KaiAlchemy")]:
    TIER_COND[_leg] = "%s and b17_is_sun_knight() == 1" % _gm(_disc)
for _leg, _disc in [((59, 15), "Telegnosis"),
                    ((106, 313), "GrandHuntmastery"),
                    ((117, 39), "GrandHuntmastery"),
                    ((152, 9), "GrandHuntmastery"),
                    ((165, 9), "GrandHuntmastery"),
                    ((196, 326), "Telegnosis"),
                    ((254, 123), "KaiSurge"),
                    ((343, 9), "GrandHuntmastery")]:
    TIER_COND[_leg] = "%s and b17_is_sun_lord() == 1" % _gm(_disc)
for _leg, _disc in [((161, 133), "KaiAlchemy"),
                    ((196, 29), "KaiAlchemy"),
                    ((253, 312), "GrandHuntmastery"),
                    ((300, 223), "KaiScreen"),
                    ((332, 155), "Deliverance")]:
    TIER_COND[_leg] = "%s and b17_is_sun_thane() == 1" % _gm(_disc)
TIER_COND[(254, 216)] = "b17_has_gm(KaiSurge) == 1 and b17_is_sun_lord() == 0"
TIER_COND[(300, 131)] = "b17_has_gm(KaiScreen) == 1 and b17_is_sun_thane() == 0"
TIER_COND[RANK_ONLY_LEG] = "b17_is_sun_thane() == 1"
SOMM_LEGS = [(28, 219), (40, 164), (57, 339), (64, 238), (78, 346), (90, 113),
             (115, 160), (221, 167), (261, 160), (294, 341)]
ITEM_COND = {
    (1, 166): "b17_has_platinum_amulet == 1",
    (15, 323): "b17_has_rope == 1",
    (90, 296): "b17_has_power_spike == 1",
    (98, 349): "b17_has_green_gem == 1",
    (180, 307): "b17_has_onyx_key == 1",
    (199, 192): "b17_has_onyx_key == 1",
    (225, 246): "b17_has_rope == 1",
    (309, 13): "b17_has_sabito == 1",
    (339, 101): "b17_has_korlinium == 1",
}
EXPECTED_COND = {}
for _disc, _legs in GM_PLAIN_BY_DISC.items():
    for _leg in _legs:
        EXPECTED_COND[_leg] = _gm(_disc)
EXPECTED_COND[OR_LEG] = OR_COND
EXPECTED_COND.update(TIER_COND)
for _leg in SOMM_LEGS:
    EXPECTED_COND[_leg] = "has_sommerswerd() == 1"
EXPECTED_COND.update(ITEM_COND)
for _leg in FIRE_LEGS_BOW1:
    EXPECTED_COND[_leg] = BOW1_TERMS

HISTORY_LEGS = [(22, 305), (149, 311), (150, 205), (160, 311),
                (349, 311)]
MIND_LEGS = [(174, 336), (222, 336), (258, 336), (262, 336),
             (306, 336)]

LOUD_COUNTS = {"**Took": (12, [22, 58, 73, 88, 152, 204]),
               "**Left": (11, [58, 73, 88, 152, 204]),
               "[Leave": (17, [58, 63, 73, 88, 152, 156, 204, 207, 219]),
               "**Fired": (3, [244, 281, 287]),
               "**Starved": (3, [270, 298, 314]),
               "**Restored": (2, [16, 155]),
               "**Lost ": (45, [4, 8, 11, 24, 25, 44, 46, 47, 49, 50, 52, 63, 66, 74, 75, 87, 93, 112, 126, 131, 132, 136, 143, 144, 158, 171, 184, 187, 203, 211, 231, 232, 234, 245, 255, 265, 276, 280, 281, 291, 297, 325, 326, 331, 342]),  # R3: +41 fixed survivor prints; sect171 erase print counted
               "**Lost {": (3, [63, 75, 131]),
               "Lost {": (6, [63, 75, 131, 270, 298, 314]),
               "You pick": (4, [75, 123, 128, 131])}

MC_EXPECT = {"blocks": 51, "knots": 51, "evAllow": 11, "drain": 0,
             "surprise": 0, "capped": 0, "r1": 0, "double": 2,
             "javek": 0, "ally": 0, "carry": 0, "temp": 6, "breath": 0,
             "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0,
             "cap2ev": 0, "winbranch": 2, "thresh": 2}
MC_ALLOW = [21, 23, 27, 31, 35, 38, 42, 43, 50, 53, 67, 74, 77, 81, 89,
            96, 110, 111, 121, 125, 130, 132, 137, 142, 145, 154, 167,
            210, 214, 216, 230, 237, 239, 242, 243, 260, 264, 275, 277,
            278, 281, 285, 287, 288, 308, 310, 336, 337, 341, 347]

RETAINED_ALL10 = ("(RetWeaponmastery, RetAnimalControl, RetCuring, "
                  "RetInvisibility, RetHuntmastery, RetPathsmanship, "
                  "RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)")


def sdivs(stripped):
    return [int(x) for x in re.findall(r"->\s*sect(\d+)", stripped)]


def gated_nav(sblob):
    """Same-line gated sect choice legs (B17 shape: every gated nav
    leg carries its divert on the choice line; multi-line take offers
    carry no sect divert on the line and are excluded)."""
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
                              draft_hint="run draft.py --book 17 first (then enrich_p1..p5)")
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
    spec = importlib.util.spec_from_file_location("b17_qa_config",
                                                  BOOK17 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    qacfg = qa.QA
    counts = todo_counts(FULL, CHUNKS)

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # Structure: 350 knots / 537 diverts (537 distinct) / 17 terminals.
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    div_total = sum(len(sdivs(v)) for v in sblob.values())
    chk(div_total == 537, f"sect diverts {div_total} (want 537)")
    edges = {(sid, t) for sid, v in sblob.items() for t in sdivs(v)}
    chk(len(edges) == 537, f"distinct sect edges {len(edges)} (want 537)")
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
    chk(orphans == [1, 239],
        f"orphans {orphans} (want [1,239] raw; 239 fn15 no-path + start)")
    chk(qacfg.get("orphan_allow") == [239],
        "qa orphan_allow drift (want [239])")
    chk(tables.get(1, "").count("// P2: split long") == 1,
        "sect1 P2 split marker drift (want x1)")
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
            f"ingest-only reverse edges {reverse} (want {REVERSE_INGEST_ONLY})")
    for cat in TODO_CATS:
        chk(counts.get(cat, 0) == 0, f"TODO {cat} remaining {counts.get(cat, 0)} (want 0)")
    chk(sum(counts.values()) == 0, f"TODO total {sum(counts.values())} (want 0)")

    # Combat52 partition + flag setter censuses.
    def find_all(pat):
        out = []
        for sid, v in sorted(sblob.items()):
            out.extend([sid] * len(re.findall(pat, v)))
        return out
    chk(find_all(r"->\s*combat\(") == COMBAT_PLAIN, "combat plain41 set drift")
    chk(find_all(r"->\s*combat_temp\(") == COMBAT_TEMP, "combat temp6 set drift")
    chk(find_all(r"->\s*combat_win_branch\(") == COMBAT_WIN, "combat win_branch2 set drift")
    chk(find_all(r"->\s*combat_threshold\(") == COMBAT_THRESH, "combat threshold3 set drift")
    chk(find_all(r"combat_capped\(|combat_surprise\(|combat_rnt_trap\(") == [],
        "capped/surprise/rnt_trap combat found (want 0)")
    call_re = re.compile(r'->\s*(combat\w*)\(".*?",\s*([\w-]+)(?:,\s*([0-9]+(?:\s*-\s*b17_tagazin_margin)?|[\w-]+))?(?:,\s*(\d+))?(?:,\s*(\d+))?(?:,\s*(\d+))?(?:,\s*([\w-]+))?(?:,\s*(-?\d+))?(?:,\s*(\d+))?\)')
    evaded = []
    win_caps = {}
    for sid, v in sorted(sblob.items()):
        for m in call_re.finditer(v):
            if m.group(1) == "combat_win_branch":
                win_caps[sid] = m.group(5)
            elif m.group(4) == "1":
                evaded.append(sid)
    chk(sorted(evaded) == COMBAT_EVADED, f"evaded set {sorted(evaded)} (want {COMBAT_EVADED})")
    chk(win_caps == {53: "2", 230: "1"}, f"win_branch caps {win_caps} (want 53:2/230:1)")
    chk("60 - b17_tagazin_margin" in sblob[45] and sblob[45].count("b17_tagazin_margin") >= 1,
        "sect45 eend-margin expression drift")
    chk("b17_tagazin_margin = pick123" in sblob[123], "sect123 margin set drift")
    chk(sblob[123].index("**You pick {pick123}.**") < sblob[123].index("~ pick123 = pick123 * 2"),
        "sect123 R2 raw-pick-print-before-double drift")
    for sid in COMBAT_THRESH:
        chk(bool(re.search(r"combat_threshold\([^)]*,\s*25\)", sblob[sid])),
            f"sect{sid} threshold25 drift")
    for sid, frag in ((42, ", -5, 99)"), (132, ", -5, 99)"),
                      (50, ", -8, 99)"), (21, ", -4, 99)")):
        chk(frag in sblob[sid], f"sect{sid} temp frag drift ({frag})")
    chk("delta67" in sblob[67] and "delta137" in sblob[137],
        "sects67/137 SunLord temp delta vars drift")
    for frag, want in (("b17_psi_immune = 1", PSI_IMMUNE),
                       ("b17_kai_immune = 1", KAI_IMMUNE),
                       ("b17_psychic_double = 1", PSYCHIC_DOUBLE),
                       ("b17_somm_barred = 1", SOMM_BARRED),
                       ("b17_twohand_gate = 1", [67, 137]),
                       ("b17_undead_double = 1", [214]),
                       ("double_eloss = 1", [110, 167])):
        got = sorted(sid for sid, v in sblob.items() if frag in v)
        chk(got == want, f"setter census {frag}: {got} (want {want})")
    chk(find_all(r"b17_kai_half = 1") == [], "kai_half setters found (want 0)")
    chk("b17_force_unarmed = 1" not in blob, "force_unarmed setter found (want 0; rounds-form coded)")

    # RNT32: knot set + roll presence + loud shapes.
    rnt_got = sorted(sid for sid, v in sblob.items() if "roll_rnt()" in v
                     and "TODO" not in v and sid in RNT_ALL)
    chk(sorted(set(rnt_got)) == RNT_ALL, f"RNT knot set drift {sorted(set(rnt_got))}")
    for sid in RNT_ALL:
        chk("roll_rnt()" in sblob[sid], f"sect{sid} RNT roll missing")
    chk("pick75" in sblob[75] and "b17_has_gm(Deliverance) == 0" in sblob[75],
        "sect75 loud doubled-unless-Deliverance shape drift")
    chk("b17_lose_one_weapon" in sblob[75]
        and sblob[75].index("**You pick {pick75}.**") < sblob[75].index("~ pick75 = pick75 * 2"),
        "sect75 R1 weapon-loss tunnel / pick-print-before-double drift")
    chk("~ b17_spike_dagger = 1" in sblob[77] and "~ b17_undead_foe = 1" in sblob[77]
        and "~ b17_somm_barred = 1" in sblob[77]
        and rules.count("b17_spike_dagger == 1") == 4,
        "sect77 R1 spike-dagger / undead-foe + R3 spike-fight somm-bar drift (readers x4 incl has_1h parity)")
    chk(rules.count("~ lw_end = lw_end - kai_loss") == 4,
        "kai-surge cost deduction drift (want x4 clones deduct kai_loss, R1 sect96)")
    chk(blob.count("~ b17_curing_tick(0)") == 298,
        "curing ticks drift (want 298 healing(0) knots, R1)")
    chk(rules.count("b17_force_unarmed == 0 and b17_wm_has_melee() == 1 and eloss") == 4,
        "Dessi melee-held guard drift (want x4 readers, R1 force-unarmed + R2 wm_has_melee)")
    chk(rules.count("b17_undead_double == 0 and double_eloss == 0") == 4,
        "Dessi no-stack guard drift (want x4 readers, R3 double_eloss guard completing P2 single-double ruling)")
    chk("pick131" in sblob[131], "sect131 loud pick shape drift")
    chk(qacfg.get("rnt_mix_skip") == [56, 206]
        and qacfg.get("rnt_unit_loop_skip") == []
        and qacfg.get("rnt_bespoke_skip") == [],
        "rnt skips drift (want mix[56,206]/unit[]/bespoke[])")

    # END losses / restores / meals / gold exact fragments.
    got_losses = {}
    for sid, v in sblob.items():
        amts = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", v)]
        if amts:
            got_losses[sid] = amts
    chk(got_losses == END_LOSSES,
        f"END-loss fragments drift (want {END_LOSSES}, got {got_losses})")
    chk("lw_end = lw_end + 3" in sblob[16] and "**Restored" in sblob[16],
        "sect16 restore+3 actual-delta drift")
    chk("lw_end = lw_end_max" in sblob[155] and "original level" in sblob[155],
        "sect155 full-restore drift")
    for sid in MEAL_KNOTS:
        chk(sblob[sid].count("b17_require_meal") == 1,
            f"sect{sid} require_meal count drift (want x1)")
    chk(find_all(r"b17_require_meal") == MEAL_KNOTS, "require_meal knot set drift")
    chk(sblob[63].count("b17_pay_gold(gold)") == 1 and "Lost {paid63} Gold Crowns" in sblob[63],
        "sect63 gold erase-all shape drift")
    chk(blob.count("b17_pay_gold") == 1, "pay_gold calls !=1 (want sect63 only)")

    # Danger / notice.
    chk(qacfg.get("danger_choices") == DANGER, "qa danger_choices drift (want {90:215} R1)")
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
    chk(cond_of(64, 125) is None, "sect64 sibling ->125 not open (want ungated)")
    chk(cond_of(90, 113) == "has_sommerswerd() == 1"
        and cond_of(90, 296) == "b17_has_power_spike == 1",
        "sect90 siblings drift (want Somm/PowerSpike gated, danger leg open)")
    gated_death = [(s, t) for s, t, _c in gated if t in DEATH_TERMS]
    chk(gated_death == [(64, 238)], f"gated legs to pure-death terminals {gated_death} (want exact R1 [(64,238)])")
    chk("(Notice" not in blob and "Notice!" not in blob,
        "notice label found in knots (want 0 coded)")

    # Bow24 census + BOW1 legs + erases.
    chk(len(BOW24) == 24 and len(set(BOW24)) == 24, "bow24 partition lists drift")
    for leg in FIRE_LEGS_BOW1:
        chk(cond_of(*leg) == BOW1_TERMS, f"BOW1 leg {leg} drift (want {BOW1_TERMS})")
    bow_gated = sorted((s, t) for s, t, c in gated if "b17_bow_held()" in c)
    chk(bow_gated == sorted(FIRE_LEGS_BOW1), f"BOW1 gated legs drift {bow_gated}")
    for sid in BOW_ERASE:
        chk(sblob[sid].count("b17_use_arrow") == 1,
            f"sect{sid} entry arrow erase !=1 (want x1)")
    chk("-> sect261" in sblob[244] and sblob[244].index("b17_use_arrow") < sblob[244].index("-> sect261"),
        "sect244 erase-before-divert drift")
    for sid in (281, 287):
        chk(sblob[sid].index("b17_use_arrow") < min(
            i for i in (sblob[sid].find("combat("), sblob[sid].find("combat_temp(")) if i >= 0),
            f"sect{sid} erase-before-combat drift")
    gin = {}
    for s, t, _c in gated:
        gin.setdefault(t, []).append(s)
    for tgt, want in EXPECTED_INBOUND.items():
        chk(sorted(gin.get(tgt, [])) == want,
            f"BOW1 inbound {tgt} drift (want {want})")
    chk(incoming.get(261) == {244},
        "sect261 result inbound drift (want bare 244 only)")
    chk("b17_gwm_bow" not in blob, "GWM-Bow knot call site found (want 0 in B17)")
    chk(rules.count("[Bow (RNT +5)]") == 2 and rules.count("[Bow (RNT +3)]") == 0,
        "picker Bow RNT labels drift (want +5 x2, +3 x0)")

    # Gates82 census: exact conds + partition + fully-gated + open rulings (R1 +sect64).
    chk(len(gated) == 82, f"gated legs {len(gated)} (want 82)")
    chk(got_cond == EXPECTED_COND and len(EXPECTED_COND) == 82,
        "gated cond census drift (want exact EXPECTED_COND82)")
    tier_all = GUARDIAN_LEGS + SUNKNIGHT_LEGS + SUNLORD_LEGS + SUNTHANE_LEGS
    chk("(136, 273)" not in str(tier_all) and RANK_ONLY_LEG in EXPECTED_COND,
        "tier list drift (rank-only leg must stay separate)")
    or_conds = [(s, t) for s, t, c in gated if " or " in c]
    chk(or_conds == [OR_LEG], f"dual-OR gated conds {or_conds} (want sect180 only)")
    chk(not any("lw_end" in c for _s, _t, c in gated), "END-gated choice leg found (want 0)")
    chk(not any("b17_has_retained" in c for _s, _t, c in gated),
        "retained-gated choice leg found (want 0)")
    fully = []
    for sid, v in sblob.items():
        choices = [ln.strip() for ln in v.splitlines()
                   if ln.strip().startswith("+ ") ]
        nav = [c for c in choices if "-> sect" in c]
        if nav and all(re.match(r"\+\s*\{", c) for c in nav):
            fully.append(sid)
    chk(fully == [], f"fully-gated knots {fully} (want [])")
    for a, b in HISTORY_LEGS + MIND_LEGS:
        chk(cond_of(a, b) is None and (a, b) in edges,
            f"open-ruling leg {a}->{b} drift (want ungated edge)")
    chk(cond_of(254, 216) == TIER_COND[(254, 216)]
        and cond_of(254, 123) == TIER_COND[(254, 123)],
        "sect254 complement pair drift")
    chk(cond_of(300, 131) == TIER_COND[(300, 131)]
        and cond_of(300, 223) == TIER_COND[(300, 223)],
        "sect300 complement pair drift")

    # Loud census exact.
    for frag, (want_n, want_sids) in LOUD_COUNTS.items():
        got_n = sum(v.count(frag) for v in sblob.values())
        got_sids = sorted(sid for sid, v in sblob.items() if frag in v)
        chk(got_n == want_n and got_sids == want_sids,
            f"loud census {frag!r}: {got_n}/{got_sids} (want {want_n}/{want_sids})")

    # Consumes + silver retention in knots.
    for sid, frag in ((13, "b17_has_sabito = 0"), (285, "b17_has_rope = 0"),
                      (103, "b17_has_onyx_key = 0"), (192, "b17_has_onyx_key = 0")):
        chk(sblob[sid].count(frag) == 1, f"sect{sid} consume erase drift ({frag})")
    chk("weapons = ()" in sblob[171] and "pack = ()" in sblob[171]
        and "temp sp171 = b17_has_onyx_key + b17_has_green_gem + b17_has_power_spike + b17_has_korlinium + b17_has_dessi + b17_has_quiver" in sblob[171]
        and "**No Backpack items, Special Items or Quiver to lose (Platinum Amulet kept).**" in sblob[171],
        "sect171 erase-all shape drift (R1 sp171 honest prints + R2 quiver count/print)")
    chk("b17_has_silver_bow = 0" not in blob and "b17_has_silver_bracers = 0" not in blob,
        "silver toggle clear in knots found (want retention)")

    # WIZ / rules census.
    chk("VAR pack_cap" in toolkit and "pack_cap = 10" in rules
        and rules.count("pack_cap = 10") == 2,
        "pack_cap drift (want toolkit VAR + rules =10 x2)")
    chk(rules.count("roll_rnt() + 25") == 2 and rules.count("roll_rnt() + 30") == 2,
        "New CS/END roll ranges drift (want +25/+30 x2ea)")
    chk(rules.count("roll_rnt() + 20") == 3, "Gold pouch roll forms drift (want x3)")
    chk(rules.count("~ lw_cs = 29") == 5 and rules.count("~ lw_cs = 38") == 4
        and rules.count("~ lw_end_max = 38") == 5 and rules.count("~ lw_end_max = 47") == 4,
        "Vet stepper bounds drift (want CS29 x5/CS38 x4, END38 x5/END47 x4)")
    for fn_name, frag in (("b17_is_guardian", "LIST_COUNT(grand_master) >= 5"),
                          ("b17_is_sun_knight", "LIST_COUNT(grand_master) >= 6"),
                          ("b17_is_sun_lord", "LIST_COUNT(grand_master) >= 7"),
                          ("b17_is_sun_thane", "LIST_COUNT(grand_master) >= 8")):
        _fn = rules[rules.index("=== function %s() ===" % fn_name):]
        chk(frag in _fn[:200], f"{fn_name} definition drift (want {frag})")
    chk("VAR retained = " + RETAINED_ALL10 in rules
        and rules.count(RETAINED_ALL10) == 2
        and "LIST Retained = " + RETAINED_ALL10[1:-1] in rules,
        "retained all-10 form drift (want LIST + VAR + wiz_reset assign)")
    arrows6 = [m.start() for m in re.finditer(r"~ b17_arrows = 6", rules)]
    chk(len(arrows6) == 2, "rules wizard arrows=6 grants !=2")
    for pos in arrows6:
        seg = rules[max(0, pos - 400):pos]
        chk("~ b17_has_quiver = 1" in seg,
            "rules arrows=6 grant without quiver set (want arrows=>quiver)")
    chk(rules.count("b17_tagazin_margin = 0") == 2,
        "tagazin_margin resets drift (want x2)")
    chk(rules.count("-> b17_offer_laumspur") == 5,
        "laumspur win-exit offer calls drift (want x5: 4 Victory + threshold break-off, R1)")
    chk("lw_end = lw_end + 4" in rules, "laumspur drink +4 form drift")
    declared = re.findall(r"^VAR (\w+)", rules, re.M)
    chk(len(declared) == 63, f"rules VAR declarations {len(declared)} (want 63 anchored, R1 +spike_dagger)")
    _b17v = sorted({v for v in declared if v.startswith("b17_")})
    chk(len(_b17v) == 61, f"b17_ VAR distinct {len(_b17v)} (want 61)")
    _has = [v for v in declared if v.startswith("b17_has_")]
    chk(len(_has) == 22, f"b17_has_* VARs {len(_has)} (want 22)")
    chk("kika" not in rules.lower(), "kika VAR found in rules (want absent)")
    chk("b17_plane" not in rules and "combat(" not in sblob[303]
        and "combat_temp(" not in sblob[303],
        "sect303 Somm-Plane hook drift (want no-hook final)")

    # Media44 derived at runtime from enrich_p4 maps (no blind retype).
    pspec = importlib.util.spec_from_file_location("b17_p4", HERE / "enrich_p4.py")
    p4 = importlib.util.module_from_spec(pspec)
    pspec.loader.exec_module(p4)
    want_img = {}
    for ill, sid in sorted(p4.LARGE_MAP.items()):
        want_img.setdefault(sid, []).append("ill%d.png" % ill)
    for sid, spec4 in sorted(p4.INSERT_MAP.items()):
        want_img.setdefault(sid, []).append(spec4[0])
    chk(len(p4.LARGE_MAP) == 20 and len(p4.INSERT_MAP) == 24
        and sum(len(v) for v in want_img.values()) == 44
        and sorted(set(p4.LARGE_MAP.values()) & set(p4.INSERT_MAP)) == [181],
        "P4 map sizes drift (want LARGE20 + INSERT24, overlap sect181 only = 44)")
    img_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                img_hits.setdefault(sid, []).append(s.split(":", 1)[1].strip())
    chk({k: sorted(v) for k, v in img_hits.items()} == {k: sorted(v) for k, v in want_img.items()}, "IMAGE placements drift (want 44 exact P4-derived map, per-sid order-free: sect181 small-before-ill)")
    chk(sum(len(v) for v in img_hits.values()) == 44, "IMAGE placement total !=44")
    uniq_png = sorted({fn for v in img_hits.values() for fn in v})
    chk(len(uniq_png) == 33, f"distinct inline PNGs {len(uniq_png)} (want 33)")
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

    # QA-GATE final locks: MC + directed + expects.
    chk(qacfg.get("expected_combat_knots") == 52
        and qacfg.get("expected_combat_blocks") == 52
        and qacfg.get("expected_rnt_knots") == 32,
        "qa expects drift (want 52/52/32)")
    chk(qacfg.get("montecarlo_enabled") is True, "MC enabled drift (want True)")
    chk(qacfg.get("mc_expect") == MC_EXPECT, "mc_expect drift (want exact P6 locks)")
    chk(qacfg.get("mc_allow_midlow") == MC_ALLOW, "mc_allow_midlow drift (want ALLOW50)")
    chk(qacfg.get("mc_check_timeouts_zero") is True
        and qacfg.get("mc_check_evdead_zero") is False
        and qacfg.get("mc_check_sword") is True
        and qacfg.get("mc_dbl_rules_cond") is True
        and qacfg.get("mc_check_shield") is False
        and qacfg.get("mc_check_helm") is True
        and qacfg.get("mc_check_waist") is False
        and qacfg.get("mc_helm_cs") == 2 and qacfg.get("mc_helm_end") == 0,
        "MC check flags drift (want timeouts True, helm True cs2/end0 R1 flip, sword/dbl True R2 flip, others False)")
    chk(qacfg.get("directed_test") == "b17_gm",
        "directed_test drift (want b17_gm)")

    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    print("p6: knots350 diverts537 distinct537 terminals17 death16 victory350 orphans[1,239] riddle-extra3 reverse10")
    print("p6: combat plain41/temp6/win2/thresh3 = 52k/52b; RNT silent29 loud3 =32")
    print("p6: danger1 {90:215} ungated + sect64 gated->238 R1; notice0 empty")
    print("p6: gates82 plain33/tier21(Guard3/SK2/SL8/ST5+rank1+comp2) Somm10 item9 bow9; END0 retained0 or1 fully-gated[]")
    print("p6: bow24 partition9/3/1/11 legs9(BOW1) erases3x1; meals3 restores2 gold63-only")
    print("p6: took12 leave17/left11 fired3 starved3 restored2 lost6 pick4 (R1 sect58)")
    print("p6: wizard New roll+25/+30 Vet bounds(29-38)/(38-47) guardian>=5 sun_k>=6 sun_l>=7 sun_t>=8; media44/33distinct")
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
