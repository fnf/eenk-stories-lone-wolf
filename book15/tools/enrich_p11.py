#!/usr/bin/env python3
"""P11 review (audit-only invariants) for Book 15.

Audit-only pass (B14-P11 pattern re-derived for B15 numbers): no
markers emitted, no logic/divert change. FAILS LOUD (exit 1) on any
invariant break. PATCHES empty; writes nothing.

Invariants checked (section/stat numbers + code fragments only):
- Structure: 350 knots / 497 sect diverts (stripped) / 7 terminals;
  death6 pure (game_over only, 0 sect diverts/choices) + victory350
  (-> END).
- Orphans raw [1, 72, 194] only (generated-graph zero-incoming;
  72/194 footnote-declared unreachable, orphan_allow [72, 194]);
  divert preservation vs ingest link graph except the 2 coded P2
  riddle legs (89->40, 221->5).
- TODO re-derivation: all initial TODO categories recount 0.
- Combat34 exact variant partition (plain27/temp5/win_branch2/
  threshold0/capped0/surprise0/rnt_trap0/evade0) + qa_config
  expects/MC exact; RNT35 exact partition (silent34 = auto10 +
  hand24, loud1 sect147) + gated-mod fragment sets restricted to
  RNT knots (GH/GP/Animal/Assimilance/KaiSurge/GWM-Bow/GWM-SK/
  Guardian/SunKnight/Rope/weapon-class/END/gm-count/parity) +
  skips [105]/[147] exact in qa_config.
- Danger2 exact (209->181, 291->334 ungated-coded) + gated->death
  0; notice {} 0 (assert empty).
- Bow56 disjoint census (FIRE10/ERASE9/TAKE9/RESULT3/FP25, signals
  bow == 56) + BOW1 x11 legs + BOW3 x2 legs (47/343->180 inbound, R1
  total-3 chain) exact + erases 9x1 + hub180 entry x2 (R1) +
  fired270 fragment + cap6/no-cap10 + quiver-paired
  arrow takes + picker [Bow (RNT +5)] x2 / no RNT +3; sect76 plain
  (no gwm_bow fragment).
- Gates67 same-line sect-leg census (GM44 legs/47 occ + bow13 +
  rank-only1 + Somm1 + END1 + possession7 (R2 +OedeSabito292), disjoint priority
  classes; per-discipline occ exact; Guardian-bearing choice
  legs 7; SunKnight-bearing choice legs 9 incl. sect158 mid
  complement) + fully-gated knots == [180] only (inbound 47/343);
  retained-gated 0.
- END leg: sect209 pair (safe >=16 gated on ->301 only, danger
  <=15 leg ungated-coded; pair not exactly-one-visible).
- Somm: exactly 1 choice leg (42->271) with exact fragment;
  possession legs exact condition strings (Rope/GreenKey x2/
  Signet/Meal/SilverRod + GH plain sect304 in GM census).
- Meals23 census (GH10 + companion68 + gate187 + immediate2 +
  takes4 + wipe156 + FP4; signals meal == 23) + explicit
  restores [33, 173, 188, 236] + Curing tick316 xor Laumspur
  post34 (disjoint, union 350; ticks == heal0 set, post == heal1
  set == combat34).
- Loud census: code Took prints 52/13 sids + Leave nets 43/13
  sids + Fired prints 9/9 sids + weapon offers 18 (per-sid) +
  bow offers 8; consumes preserved (sect156 wipe, sect203 pack
  x2 + special x2 + plain-Bow-only clear x1, silver/quiver
  clears 0 in section knots, P9 erases, Alether slot-free,
  Laumspur dose decrement).
- WIZ: toolkit pack_cap default 8 + rules assignments =10 x2
  with both-paths ordering (dispatcher + wiz_reset); quota
  guards (New GM>=4/GWM>=2/kit>=5, Vet GM>=6/GWM>=4, bounds
  (27-36)/(34-43) strings, stepper floors/ceilings);
  guardian>=5 / sun_knight>=6 fn bodies; retained all-10 list;
  arrows=6 grants paired quiver x2.
- Media44: IMAGE placements exact map derived at runtime from
  enrich_p6 LARGE_MAP + INSERT_MAP (20 ill + 24 small) + 34
  distinct PNGs present nonempty in build/full + cover
  480x800 + 0 map/ac/crt/random IMAGE lines.
- MC/directed QA-GATE locks: montecarlo_enabled True, mc_expect exact,
  mc_allow_midlow ALLOW34 exact, check flags timeouts True /
  evdead False / sword False / dbl False / shield False /
  helm True (+helm cs2/end0) / waist False, directed_test
  "b15_gm" (QA-GATE flips applied in qa_config; locks here).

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
BOOK15 = HERE.parent
FULL = BOOK15 / "build" / "full"
CHUNKS = book_paths(BOOK15).chunks
RULES = BOOK15 / "rules.ink"
TOOLKIT = Path(__file__).resolve().parents[2] / "engine" / "toolkit.ink"
INGEST_GRAPH = BOOK15 / "ingest_output" / "link_graph.tsv"
SIGNALS = BOOK15 / "ingest_output" / "signals.tsv"

# R: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P11:"

PATCHES = {}

DEATH_TERMS = [82, 128, 181, 210, 288, 334]
TERMINALS = DEATH_TERMS + [350]
DANGER = {209: 181, 291: 334}
DANGER_SIBS = {209: (301,), 291: (167,)}
RIDDLE_EXTRA = {89: [40], 221: [5]}

TODO_CATS = ["1-link-other", "immunity", "mech-gold", "mech-item",
             "mech-meal", "nav-mech", "hand-rnt", "temp-mods"]

COMBAT_PLAIN = [7, 32, 54, 57, 75, 111, 113, 116, 121, 122, 154, 179,
                198, 206, 218, 228, 232, 248, 250, 268, 272, 281, 283,
                285, 297, 318, 326]
COMBAT_TEMP = [6, 244, 249, 305, 335]
COMBAT_WIN = [44, 254]
COMBAT_ALL = sorted(COMBAT_PLAIN + COMBAT_TEMP + COMBAT_WIN)

RNT_ALL = [31, 35, 50, 56, 59, 63, 66, 70, 71, 76, 81, 84, 86, 93, 102,
           105, 115, 131, 142, 147, 160, 163, 178, 188, 193, 207, 208,
           224, 238, 253, 270, 289, 317, 336, 345]
RNT_AUTO = [56, 59, 71, 76, 84, 93, 115, 131, 142, 188]
RNT_HAND = [31, 35, 50, 63, 66, 70, 81, 86, 102, 105, 160, 163, 178, 193,
            207, 208, 224, 238, 253, 270, 289, 317, 336, 345]
RNT_LOUD = [147]
RNT_VERIFIED_PLAIN = [56, 71, 76, 84, 93, 115, 131, 142, 188]

MEAL_GH = [38, 72, 144, 148, 185, 189, 216, 277, 303, 349]
MEAL_COMPANION = [68]
MEAL_GATE = [187]
MEAL_IMMEDIATE = [173, 188]
MEAL_TAKES = [12, 46, 96, 311]
MEAL_WIPE = [156]
MEAL_FP = [88, 107, 129, 282]
MEAL23 = sorted(MEAL_GH + MEAL_COMPANION + MEAL_GATE + MEAL_IMMEDIATE
                + MEAL_TAKES + MEAL_WIPE + MEAL_FP)
RESTORED = [33, 173, 188, 236]

BOW_FIRE = [20, 47, 69, 101, 118, 147, 180, 182, 280, 343]
BOW_ERASE = [38, 76, 111, 170, 228, 241, 270, 278, 321]
BOW_TAKE = [10, 12, 23, 46, 213, 247, 299, 311, 344]
BOW_RESULT = [183, 201, 258]
BOW_FP = [17, 29, 31, 36, 77, 81, 84, 86, 93, 108, 123, 140, 141, 158,
          169, 199, 203, 226, 262, 269, 276, 287, 323, 345, 348]
BOW56 = sorted(BOW_FIRE + BOW_ERASE + BOW_TAKE + BOW_RESULT + BOW_FP)
BOW1_TERMS = "b15_bow_held() == 1 and b15_has_quiver == 1 and b15_arrows >= 1"
BOW3_TERMS = "b15_bow_held() == 1 and b15_has_quiver == 1 and b15_arrows >= 3"
FIRE_LEGS_BOW1 = [(20, 76), (69, 278), (101, 241), (118, 270),
                 (147, 241), (182, 241), (180, 38), (180, 228),
                 (180, 111), (241, 321), (280, 170)]
FIRE_LEGS_BOW3 = [(47, 180), (343, 180)]  # R1: inbound total-3 chain legs
ERASE_COUNTS = {38: 1, 76: 1, 111: 1, 170: 1, 228: 1, 241: 1, 270: 1,
                278: 1, 321: 1, 180: 2}  # R1: hub entry spends 2
EXPECTED_INBOUND = {38: [180], 76: [20], 111: [180], 170: [280],
                    228: [180], 241: [101, 147, 182], 270: [118],
                    278: [69], 321: [241], 180: [47, 343]}

GM_BY_DISC = {
    "AnimalMastery": [(78, 102), (107, 129), (173, 227), (217, 331),
                      (262, 168), (320, 227)],
    "Assimilance": [(100, 223), (159, 19)],
    "GrandHuntmastery": [(15, 214), (40, 196), (191, 214), (304, 196),
                         (321, 214)],
    "GrandNexus": [(239, 109), (274, 265)],
    "GrandPathsmanship": [(11, 240), (15, 214), (80, 202), (175, 240),
                          (191, 214), (192, 55), (261, 48), (300, 173),
                          (321, 214), (333, 240)],
    "KaiAlchemy": [(14, 308), (18, 256), (22, 332), (30, 340),
                   (85, 136), (158, 17), (158, 86), (217, 152),
                   (233, 340), (235, 104), (242, 339), (274, 338),
                   (290, 207), (291, 167), (295, 232), (347, 256)],
    "KaiSurge": [(22, 312), (217, 9), (279, 190)],
    "MagiMagic": [(94, 110), (139, 110), (274, 143)],
}
GM_PER_DISC = {"AnimalMastery": 6, "Assimilance": 2,
               "GrandHuntmastery": 5, "GrandNexus": 2,
               "GrandPathsmanship": 10, "KaiAlchemy": 16,
               "KaiSurge": 3, "MagiMagic": 3}
POSSESSION_COND = {
    (37, 211): "b15_has_rope == 1",
    (109, 304): "b15_has_green_key == 1",
    (212, 304): "b15_has_green_key == 1",
    (204, 169): "b15_has_signet_ring == 1",
    (187, 68): "meals > 0",
    (220, 27): "b15_has_silver_rod == 1",
    (292, 212): "b15_has_oede_sabito == 1",
}
GUARDIAN_LEGS = [(22, 312), (107, 129), (159, 19), (173, 227),
                 (223, 127), (279, 190), (320, 227)]
SUNKNIGHT_LEGS = [(11, 240), (18, 256), (158, 17), (158, 86),
                  (175, 240), (192, 55), (291, 167), (333, 240),
                  (347, 256)]

TAKE_SIDS = [10, 12, 23, 33, 46, 96, 213, 247, 299, 306, 311, 323, 344]
WEAPON_OFFERS = {10: 2, 12: 2, 23: 3, 96: 1, 213: 2, 247: 2, 299: 2,
                 311: 2, 344: 2}
BOW_OFFER_SIDS = [10, 12, 46, 213, 247, 299, 311, 344]

MC_EXPECT = {"blocks": 34, "knots": 34, "evAllow": 0, "drain": 0,
             "surprise": 0, "capped": 0, "r1": 0, "double": 0,
             "javek": 0, "ally": 0, "carry": 0, "temp": 5, "breath": 0,
             "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0,
             "cap2ev": 0, "winbranch": 2, "thresh": 0}
MC_ALLOW = [6, 7, 32, 44, 54, 57, 75, 111, 113, 116, 121, 122, 154, 179,
            198, 206, 218, 228, 232, 244, 248, 249, 250, 254, 268, 272,
            281, 283, 285, 297, 305, 318, 326, 335]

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
    """Same-line gated sect choice legs (B15 shape: every gated nav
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
                              draft_hint="run draft.py --book 15 first")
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
    spec = importlib.util.spec_from_file_location("b15_qa_config",
                                                  BOOK15 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    qacfg = qa.QA

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # Structure: 350 knots / 497 diverts / 7 terminals (6 death + 350).
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    div_total = sum(len(sdivs(v)) for v in sblob.values())
    chk(div_total == 497, f"sect diverts {div_total} (want 497)")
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
    # Orphans raw [1,72,194] + divert preservation vs ingest graph.
    incoming = {}
    for sid, v in sblob.items():
        for tgt in sdivs(v):
            incoming.setdefault(tgt, set()).add(sid)
    orphans = sorted(set(tables) - set(incoming))
    chk(orphans == [1, 72, 194],
        f"orphans {orphans} (want [1, 72, 194] raw; 72/194 by design)")
    chk(qacfg.get("orphan_allow") == [72, 194],
        "qa orphan_allow drift (want [72, 194])")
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
    # Combat34 exact variant partition + qa/MC exact.
    def variant(pat):
        return sorted(sid for sid, v in sblob.items() if re.search(pat, v))
    plain = variant(r"combat\(")
    temp = variant(r"combat_temp\(")
    winb = variant(r"combat_win_branch\(")
    thresh = variant(r"combat_threshold\(")
    capped = variant(r"combat_capped\(")
    surprise = variant(r"combat_surprise\(")
    rnttrap = variant(r"combat_rnt_trap\(")
    chk(plain == COMBAT_PLAIN, f"combat plain {len(plain)} (want 27 exact list)")
    chk(temp == COMBAT_TEMP, f"combat temp {len(temp)} (want 5 exact list)")
    chk(winb == COMBAT_WIN, f"combat win_branch {len(winb)} (want 2 exact list)")
    chk(thresh == [], f"combat threshold {thresh} (want 0)")
    chk(capped == [] and surprise == [] and rnttrap == [],
        "combat capped/surprise/rnt_trap drift (want 0/0/0)")
    chk(variant(r"\bevade\b") == [], "evade code found in knots (want 0)")
    comb_all = plain + temp + winb
    chk(sorted(comb_all) == COMBAT_ALL and len(set(comb_all)) == 34,
        "combat34 partition overlap/union drift (want disjoint 34)")
    chk(qacfg.get("expected_combat_knots") == 34
        and qacfg.get("expected_combat_blocks") == 34
        and qacfg.get("expected_combat_list") == COMBAT_ALL,
        "qa_config combat expects drift (want 34/34 exact list)")
    chk(qacfg.get("montecarlo_enabled") is True, "MC disabled (want enabled)")
    chk(qacfg.get("mc_expect") == MC_EXPECT, "mc_expect changed (want P5 exact)")
    chk(qacfg.get("mc_allow_midlow") == MC_ALLOW, "mc ALLOW != MC_ALLOW exact34 (P5)")
    chk(qacfg.get("mc_check_timeouts_zero") is True
        and qacfg.get("mc_check_evdead_zero") is False
        and qacfg.get("mc_check_sword") is False
        and qacfg.get("mc_dbl_rules_cond") is False
        and qacfg.get("mc_check_shield") is False
        and qacfg.get("mc_check_helm") is True
        and qacfg.get("mc_helm_cs") == 2 and qacfg.get("mc_helm_end") == 0
        and qacfg.get("mc_check_waist") is False,
        "qa_config MC check flags drift (want timeouts True, helm True cs2/end0, rest False; QA-GATE)")
    chk(qacfg.get("directed_test") == "b15_gm",
        "directed_test drift (want b15_gm QA-GATE)")
    chk(qacfg.get("readability_focus") == [25, 140]
        and qacfg.get("mech_untodoed_allow") == []
        and qacfg.get("mech_nodigit_allow") == []
        and qacfg.get("healing_overlap_skip") == [],
        "qa_config keys drift (want focus[25,140], mech allows [], heal skip [], R1 lock)")
    # RNT35 exact partition: silent34 (auto10+hand24) + loud1 sect147.
    rnt = sorted(sid for sid, v in sblob.items() if "roll_rnt()" in v)
    chk(rnt == RNT_ALL, f"RNT knots {len(rnt)} (want 35 exact list)")
    chk(qacfg.get("expected_rnt_knots") == 35
        and qacfg.get("expected_rnt_list") == RNT_ALL,
        "qa_config RNT expects drift (want 35 exact list)")
    chk(qacfg.get("rnt_mix_skip") == [105],
        "rnt_mix_skip drift (want [105] parity)")
    chk(qacfg.get("rnt_unit_loop_skip") == [147],
        "rnt_unit_loop_skip drift (want [147] loud pick-loss)")
    silent = sorted(sid for sid in RNT_ALL if "// silent RNT" in tables.get(sid, ""))
    chk(len(silent) == 34 and sorted(set(silent) | set(RNT_LOUD)) == RNT_ALL
        and not (set(silent) & set(RNT_LOUD)),
        "RNT partition overlap/union drift (want silent34/loud1)")
    chk(sorted(set(silent) - set(RNT_AUTO)) == RNT_HAND
        and set(RNT_AUTO) <= set(silent) and len(RNT_HAND) == 24,
        "RNT hand24/auto10 partition drift (want hand24 inside silent34)")
    for sid in RNT_VERIFIED_PLAIN:
        chk("verified plain" in tables.get(sid, ""),
            f"sect{sid} auto-RNT verified-plain marker missing (want P1 auto subset)")
    chk("SunKnight+2" in tables.get(59, ""),
        "sect59 auto-RNT SunKnight marker missing (want P1/WIZ auto10 member)")
    for sid in RNT_ALL:
        chk(sblob[sid].count("roll_rnt()") == 1, f"sect{sid} roll_rnt occ !=1")
    k147 = sblob.get(147, "")
    chk("// silent RNT" not in tables.get(147, "")
        and "~ temp pick147 = roll_rnt()" in k147
        and "{ pick147 == 0:" in k147 and "~ pick147 = 10" in k147
        and "**You pick {pick147}.**" in k147
        and "~ lw_end = lw_end - pick147" in k147,
        "sect147 loud pick-loss RNT missing (want pick/0=10/loss exact)")
    _i147 = [k147.find(x) for x in ("~ temp pick147 = roll_rnt()", "~ pick147 = 10",
                                    "**You pick {pick147}.**", "~ lw_end = lw_end - pick147",
                                    "~ check_death()", "**Lost {pick147} END.")]
    chk(all(v >= 0 for v in _i147) and _i147 == sorted(_i147),
        "sect147 exact sequence drift (want roll<0=10<pick-print<deduct<guard<loss-print, R1)")

    def find(frag, subset=None):
        pool = subset if subset is not None else sorted(sblob)
        return sorted(sid for sid in pool if frag in sblob[sid])

    def rnt_find(frag):
        return find(frag, RNT_ALL)

    # RNT gated-mod fragment sets restricted to RNT knots (global
    # sets would also catch combat-temp delta fragments sects249/305).
    chk(rnt_find("{ b15_has_gm(GrandHuntmastery) == 1:") == [35, 160, 178, 193, 224, 253, 336, 345],
        "GH plain RNT set drift (want 8 exact)")
    chk(rnt_find("{ b15_has_gm(GrandHuntmastery) == 1 and b15_is_guardian() == 1:") == [66, 317],
        "GH+Guardian RNT set drift (want [66, 317])")
    chk(rnt_find("{ b15_has_gm(GrandPathsmanship) == 1:") == [70, 81, 208],
        "GP plain RNT set drift (want [70, 81, 208])")
    chk(rnt_find("{ b15_has_gm(AnimalMastery) == 1:") == [31],
        "AnimalMastery RNT set drift (want [31])")
    chk(rnt_find("{ b15_has_gm(Assimilance) == 1:") == [50, 317],
        "Assimilance RNT set drift (want [50, 317])")
    chk(rnt_find("{ b15_has_gm(KaiSurge) == 1:") == [163],
        "KaiSurge RNT set drift (want [163])")
    chk(rnt_find("{ b15_has_gm(GrandWeaponmastery) == 1 and b15_is_sun_knight() == 1:") == [289],
        "GWM+SunKnight RNT set drift (want [289])")
    chk(rnt_find("{ b15_is_sun_knight() == 1:") == [59],
        "SunKnight plain RNT set drift (want [59])")
    chk(rnt_find("{ b15_is_guardian() == 1:") == [31, 193, 224],
        "Guardian plain RNT set drift (want [31, 193, 224])")
    chk(rnt_find("{ b15_gwm_bow() == 1 and fired270 == 1:") == [270],
        "GWM-Bow+5 RNT set drift (want [270])")
    chk(rnt_find("{ b15_has_rope == 1:") == [193],
        "Rope RNT set drift (want [193])")
    chk(rnt_find("~ roll = roll + b15_weapon_class_mod()") == [238],
        "weapon-class RNT set drift (want [238])")
    chk(rnt_find("{ lw_end >= 12:") == [63] and rnt_find("{ lw_end >= 20:") == [86, 207],
        "END-threshold RNT mod sets drift (want 63>=12, 86/207>=20)")
    chk(rnt_find("roll % 2 == 0") == [105],
        "parity RNT set drift (want [105])")
    chk("~ temp gc102 = b15_gm_count()" in sblob.get(102, "")
        and "{ gc102 > 2:" in sblob.get(102, "")
        and "~ roll = roll + gc102 - 2" in sblob.get(102, ""),
        "sect102 gm-count RNT mod missing")
    for sid, amt in ((35, 3), (160, 3), (178, 1), (193, 2), (224, 2),
                     (253, 3), (336, 3), (345, 2)):
        chk(("~ roll = roll + %d" % amt) in sblob.get(sid, ""),
            f"sect{sid} GH RNT amount drift (want +{amt})")
    for sid, amt in ((66, 2), (317, 1)):
        chk(("~ roll = roll + %d" % amt) in sblob.get(sid, ""),
            f"sect{sid} GH+Guardian RNT amount drift (want +{amt})")
    for sid, amt in ((70, 2), (81, 2), (208, 3), (31, 3), (50, 3),
                     (317, 2), (163, 4), (59, 2), (289, 3), (270, 5),
                     (63, 2), (86, 2), (207, 1)):
        chk(("~ roll = roll + %d" % amt) in sblob.get(sid, ""),
            f"sect{sid} RNT mod amount drift (want +{amt})")
    for sid in (31, 193, 224):
        chk("~ roll = roll + 1" in sblob.get(sid, ""),
            f"sect{sid} Guardian/Rope +1 RNT amount missing")
    k160 = sblob.get(160, "")
    chk(0 <= k160.find("~ lw_end = lw_end - 3") < k160.find("roll_rnt()"),
        "sect160 pre-pick -3 END missing (want before roll)")
    chk("b15_gwm_bow" not in sblob.get(76, "") and sblob.get(76, "").count("roll_rnt()") == 1,
        "sect76 bow mod drift (want plain RNT, no gwm_bow fragment)")
    # Danger2 exact + ungated-coded + siblings present; notice empty.
    chk(qacfg.get("danger_choices") == DANGER,
        f"qa danger_choices drift (want {DANGER})")
    chk(qacfg.get("notice_texts") == {},
        "qa notice_texts drift (want {} empty, no notice knot)")
    for sid, tgt in sorted(DANGER.items()):
        cl = choice_line(tables.get(sid, ""), tgt)
        chk(cl.startswith("+ [") and "(Danger!)" in cl,
            f"sect{sid} danger leg {tgt} not ungated-coded (want intact)")
        for sib in DANGER_SIBS[sid]:
            chk(bool(choice_line(tables.get(sid, ""), sib)),
                f"sect{sid} danger sibling {sib} missing")
    # Gates67 census by disjoint priority classes + exact conditions.
    gated = gated_nav(sblob)
    gated_pairs = sorted((sid, tgt) for sid, tgt, _c in gated)
    cond_of = {(sid, tgt): cond for sid, tgt, cond in gated}
    chk(len(gated) == 67, f"gated sect legs {len(gated)} (want 67)")
    chk(not [g for g in gated if g[1] in DEATH_TERMS],
        "gated legs -> pure-death terminals !=0 (want 0)")
    chk(not [g for g in gated if "b15_has_retained" in g[2]],
        "retained-gated choice legs !=0 (want 0, census 0)")
    gm_g = sorted((s_, t_) for s_, t_, c in gated if "b15_has_gm(" in c)
    bow_g = sorted((s_, t_) for s_, t_, c in gated
                   if BOW1_TERMS in c or BOW3_TERMS in c)
    rank_g = sorted((s_, t_) for s_, t_, c in gated
                    if c == "b15_is_guardian() == 1")
    somm_g = sorted((s_, t_) for s_, t_, c in gated
                    if "has_sommerswerd()" in c)
    end_g = sorted((s_, t_) for s_, t_, c in gated if "lw_end" in c)
    poss_g = sorted(set(gated_pairs) - set(gm_g) - set(bow_g)
                    - set(rank_g) - set(somm_g) - set(end_g))
    chk(len(gm_g) == 44 and len(bow_g) == 13 and len(rank_g) == 1
        and len(somm_g) == 1 and len(end_g) == 1 and len(poss_g) == 7,
        f"gate class counts GM{len(gm_g)}/bow{len(bow_g)}/rank{len(rank_g)}"
        f"/Somm{len(somm_g)}/END{len(end_g)}/poss{len(poss_g)} (want 44/13/1/1/1/7)")
    chk(sorted(gm_g + bow_g + rank_g + somm_g + end_g + poss_g) == gated_pairs,
        "gated67 classes overlap/union drift (want disjoint 67)")
    chk(sorted(bow_g) == sorted(FIRE_LEGS_BOW1 + FIRE_LEGS_BOW3),
        "bow gated legs drift (want BOW1x11 + BOW3x2 exact, R1)")
    for sid, tgt in FIRE_LEGS_BOW1:
        chk(cond_of.get((sid, tgt)) == BOW1_TERMS,
            f"sect{sid}->{tgt} BOW1 condition drift (want exact BOW1)")
    for _leg in FIRE_LEGS_BOW3:
        chk(cond_of.get(_leg) == BOW3_TERMS,
            f"sect{_leg[0]}->{_leg[1]} BOW3 condition drift (want exact BOW3 inbound, R1)")
    chk(cond_of.get((180, 111)) == BOW1_TERMS,
        "sect180->111 condition drift (want BOW1 post-spend, R1)")
    chk(rank_g == [(223, 127)] and cond_of.get((223, 127)) == "b15_is_guardian() == 1",
        "rank-only Guardian leg drift (want (223,127) guardian>=5 fn)")
    chk(somm_g == [(42, 271)] and cond_of.get((42, 271)) == "has_sommerswerd() == 1",
        "Sommerswerd gated leg drift (want [(42,271)] exact fragment)")
    chk(sorted((s_, t_) for s_, t_, c in gated if "has_sommerswerd()" in c) == [(42, 271)],
        "Sommerswerd-bearing choice legs drift (want exactly 1)")
    chk(end_g == [(209, 301)] and cond_of.get((209, 301)) == "lw_end >= 16",
        "END gated leg drift (want [(209,301)] lw_end>=16)")
    chk(find("lw_end >= 16") == [209] and sblob.get(209, "").count("lw_end >= 16") == 1,
        "lw_end>=16 occurrences drift (want exactly on sect209->301 leg)")
    cl181 = choice_line(tables.get(209, ""), 181)
    chk(cl181.startswith("+ [") and "(Danger!)" in cl181,
        "sect209 danger leg 181 gated/marked/missing (want ungated-coded; pair not exactly-one-visible)")
    chk(sorted(poss_g) == sorted(POSSESSION_COND),
        "possession-gated leg set drift (want Rope/Greenx2/Signet/Meal/SilverRod/OedeSabito292 R2)")
    chk(all(cond_of.get(k) == v for k, v in POSSESSION_COND.items()),
        "possession gate conditions drift (want POSSESSION_COND exact)")
    chk(cond_of.get((304, 196)) == "b15_has_gm(GrandHuntmastery) == 1",
        "sect304 GH plain-discipline condition drift")
    chk(sorted((s_, t_) for s_, t_, c in gated if "b15_is_guardian()" in c)
        == sorted(GUARDIAN_LEGS),
        "Guardian-bearing gated choice legs drift (want 7 exact incl rank-only 223)")
    chk(sorted((s_, t_) for s_, t_, c in gated if "b15_is_sun_knight()" in c)
        == sorted(SUNKNIGHT_LEGS),
        "SunKnight-bearing gated choice legs drift (want 9 exact incl 158 mid complement)")
    chk(cond_of.get((158, 86)) == "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 0",
        "sect158 mid-leg complement condition drift (want KA and not SunKnight)")
    chk(cond_of.get((158, 17)) == "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 1",
        "sect158 main-leg SK condition drift (want KA and SunKnight)")
    for sid, tgt in [(15, 214), (191, 214), (321, 214)]:
        chk(cond_of.get((sid, tgt))
            == "(b15_has_gm(GrandHuntmastery) == 1 or b15_has_gm(GrandPathsmanship) == 1)",
            f"sect{sid} dual GH/GP OR condition drift (want OR, neither dropped)")
    per_disc = {}
    by_disc = {}
    for _sid, _tgt, _c in gated:
        for _d in re.findall(r"b15_has_gm\((\w+)\)", _c):
            per_disc[_d] = per_disc.get(_d, 0) + 1
            by_disc.setdefault(_d, []).append((_sid, _tgt))
    chk(per_disc == GM_PER_DISC and sum(per_disc.values()) == 47,
        f"GM per-discipline occ {per_disc} (want exact occ47/44 legs)")
    chk(by_disc == {d: sorted(v) for d, v in GM_BY_DISC.items()},
        "GM per-leg discipline sets drift (want GM_BY_DISC exact)")
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "-> sect" in ln.strip()]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    chk(gated_only == [180],
        f"fully-gated {gated_only} (want [180] only)")
    chk(sorted(incoming.get(180, set())) == [47, 343],
        "sect180 inbound drift (want [47, 343])")
    # Bow56 disjoint census + signals re-derivation + fire legs + erases.
    parts = [set(BOW_FIRE), set(BOW_ERASE), set(BOW_TAKE), set(BOW_RESULT),
             set(BOW_FP)]
    chk(sum(len(p) for p in parts) == 56
        and set().union(*parts) == set(BOW56) and len(set(BOW56)) == 56,
        "bow56 constants not disjoint union (want 10+9+9+3+25)")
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
        chk(sig_bow == BOW56, f"signals bow {len(sig_bow)} (want 56 exact census)")
        chk(sig_meal == MEAL23, f"signals meal {len(sig_meal)} (want 23 exact census)")
    for sid, cnt in sorted(ERASE_COUNTS.items()):
        chk(sblob.get(sid, "").count("b15_use_arrow()") == cnt,
            f"sect{sid} arrow erase count drift (want {cnt})")
    chk(sum(v.count("b15_use_arrow()") for v in sblob.values()) == 11,
        "arrow erases total !=11 (9 targets x1 + hub180 entry x2, R1)")
    chk(find("{ b15_gwm_bow() == 1 and fired270 == 1:") == [270]
        and "~ roll = roll + 5" in sblob.get(270, ""),
        "sect270 fired-gated GWM-Bow fragment drift (want fired270 only)")
    for tgt, srcs in sorted(EXPECTED_INBOUND.items()):
        chk(sorted(incoming.get(tgt, set())) == srcs,
            f"inbound{tgt} {sorted(incoming.get(tgt, []))} (want {srcs})")
    cap6 = find("6 - b15_arrows")
    chk(cap6 == BOW_TAKE, f"cap6 arrows coding {cap6} (want TAKE9)")
    chk(find("b15_arrows < 6") == BOW_TAKE,
        "b15_arrows<6 take gates drift (want TAKE9)")
    chk("10 - b15_arrows" not in blob and "b15_arrows < 10" not in blob,
        "cap10 arrow remnant found (want cap6 only)")
    for sid in BOW_TAKE:
        k = sblob.get(sid, "")
        idx = k.find("+ { b15_arrows < 6 }")
        seg = k[idx:idx + 600] if idx >= 0 else ""
        nxt = seg.find("\n+ ", 1)
        if nxt >= 0:
            seg = seg[:nxt]
        chk(idx >= 0 and "~ b15_has_quiver = 1" in seg,
            f"sect{sid} arrows take does not pair quiver grant (want arrows=>quiver)")
    chk(rules.count("[Bow (RNT +5)]") == 2 and "[Bow (RNT +3)]" not in rules,
        "rules Bow picker labels drift (want RNT +5 x2, RNT +3 x0)")
    # Meals23 classes + Curing316 xor Laumspur-post34.
    mparts = [set(MEAL_GH), set(MEAL_COMPANION), set(MEAL_GATE),
              set(MEAL_IMMEDIATE), set(MEAL_TAKES), set(MEAL_WIPE),
              set(MEAL_FP)]
    chk(sum(len(p) for p in mparts) == 23
        and set().union(*mparts) == set(MEAL23),
        "meal23 constants not disjoint union (want 10+1+1+2+4+1+4)")
    chk(find("b15_require_meal()") == MEAL_GH,
        "meal GH-forced knots drift (want 10 exact)")
    for sid in MEAL_GH:
        chk(sblob[sid].count("b15_require_meal()") == 1,
            f"sect{sid} require_meal count !=1")
    chk(find("b15_require_meal_ghgn") == [] and "b15_require_meal_ghgn" not in rules
        and "b15_require_meal_plain" not in rules,
        "meal plain/ghgn variant invented (want absent; census 0)")
    chk("~ meals = meals - 1" in sblob.get(68, "") and "~ meals > 0" not in sblob.get(68, ""),
        "sect68 companion Meal deduction missing (want gated deduction)")
    chk(find("add_meals_partial(1)") == [12, 311]
        and find("add_meals_partial(2)") == [46, 96],
        "meal take amounts drift (want 12/311 x1, 46/96 x2)")
    chk(all("b15_require_meal" not in sblob.get(s, "") for s in MEAL_FP),
        "meal FP4 knot carries require_meal code (want no-txn)")
    chk(find("**Restored ") == RESTORED,
        "explicit restore prints drift (want [33, 173, 188, 236] exact)")
    for _sid in RESTORED:
        chk("Restored {lw_end - r15%d} END." % _sid in sblob.get(_sid, ""),
            f"sect{_sid} restore print drift (want actual-delta fragment, R1 lock)")
    chk(rules.count("=== function b15_require_meal() ===") == 1,
        "rules require_meal fn definition drift (want x1)")
    tick = find("b15_curing_tick(0)")
    post = find("offer_b15_laumspur")
    heal0 = find("end_section_healing(0)")
    heal1 = find("end_section_healing(1)")
    chk(len(tick) == 316 and sum(sblob[s].count("b15_curing_tick(0)") for s in tick) == 316
        and tick == heal0,
        "Curing ticks drift (want 316x1 == heal0 set)")
    chk(len(post) == 34 and post == heal1 and post == COMBAT_ALL,
        "Laumspur heal-post drift (want 34 == heal1 == combat34)")
    chk(find("offer_b15_alether") == [s for s in COMBAT_ALL if s != 244],
        "Alether pre-combat offers drift (want combat34 minus sect244, R1 no-potions-prior)")
    chk(not (set(tick) & set(post)) and sorted(set(tick) | set(post)) == list(range(1, 351)),
        "Curing/heal-post not xor union 350 (want disjoint cover 316+34)")
    # Loud census (code-template prints only; prose collisions excluded
    # by code-line prefix forms for Took, see below).
    # Both code forms counted (pipeline runs P11 before fix_bold_cond,
    # so bare-line prints are not yet {""}-prefixed; prose "+ [Took ..."
    # choice lines match neither form and are excluded).
    def _took_lines(v):
        return sum(1 for ln in v.splitlines()
                   if ln.strip().startswith("**Took ")
                   or ln.strip().startswith('{""}**Took '))
    took_code = sum(_took_lines(v) for v in sblob.values())
    took_sids = sorted(sid for sid, v in sblob.items() if _took_lines(v) > 0)
    chk(took_code == 52, f"code Took loud prints {took_code} (want 52)")
    chk(took_sids == TAKE_SIDS, f"code Took sids {took_sids} (want 13 exact)")
    chk(blob.count("[Leave it.]") == 43 and blob.count("**Left it.**") == 43,
        "Leave nets drift (want 43/43)")
    leave_sids = sorted(sid for sid, v in sblob.items() if "[Leave it.]" in v)
    chk(leave_sids == TAKE_SIDS, f"leave sids {leave_sids} (want 13 exact)")
    chk(blob.count("b15_offer_weapon(") == 18,
        "weapon offer calls drift (want 18 total)")
    for sid, cnt in sorted(WEAPON_OFFERS.items()):
        chk(sblob.get(sid, "").count("b15_offer_weapon(") == cnt,
            f"sect{sid} weapon offers drift (want {cnt})")
    chk(blob.count("b15_offer_bow") == 8
        and sorted(sid for sid, v in sblob.items() if "b15_offer_bow" in v) == BOW_OFFER_SIDS,
        "bow offer calls drift (want 8 total / 8 sids)")
    chk(blob.count("**Fired 1 Arrow.") == 10,
        f"Fired-1-arrow loud prints {blob.count('**Fired 1 Arrow.')} (want 10: 9 targets + hub180 partial-case guard, R1)")
    chk(find("**Fired 1 Arrow.") == sorted(BOW_ERASE + [180]),
        "Fired-1-arrow sids drift (want ERASE9 + hub180, R1)")
    chk(blob.count("**Fired 2 Arrows.") == 1 and find("**Fired 2 Arrows.") == [180],
        "hub180 Fired-2-Arrows print drift (want x1 at sect180, R1)")
    # R1: survivor Lost prints for draft-coded fixed losses (deduct<guard<print).
    for _sid, _n in {13: 4, 29: 6, 49: 2, 58: 1, 132: 4, 133: 3, 153: 3,
                     167: 4, 176: 5, 186: 2, 194: 4, 199: 1, 209: 8, 226: 3,
                     229: 5, 237: 3, 246: 3, 269: 6, 337: 2}.items():
        _k = sblob.get(_sid, "")
        _seq = [_k.find("~ lw_end = lw_end - %d" % _n), _k.find("~ check_death()"),
                _k.find("**Lost %d ENDURANCE." % _n)]
        chk(all(v >= 0 for v in _seq) and _seq == sorted(_seq),
            f"sect{_sid} survivor Lost sequence drift (want deduct<guard<print, R1)")
    _k134 = sblob.get(134, "")
    _seq134 = [_k134.find("{ b15_has_gm(KaiScreen) == 0:"), _k134.find("~ lw_end = lw_end - 5"),
               _k134.find("~ check_death()"), _k134.find("**Lost 5 ENDURANCE.")]
    chk(all(v >= 0 for v in _seq134) and _seq134 == sorted(_seq134),
        "sect134 conditional Kai-screen loss sequence drift (want cond<deduct<guard<print, R1)")
    chk(len(re.findall(r"\*\*Lost \d+ ENDURANCE\.", blob)) == 28,
        "Lost-N-ENDURANCE prints drift (want 28: 8 pre-R1 + 19 sweep + sect134, R1)")
    # R1: named-discipline Use labels (no generic Use-it label remains).
    for _sid, _tgt, _lab, _disc in ((22, 332, "Use Kai-alchemy.", "KaiAlchemy"),
                                    (217, 331, "Use Animal Mastery.", "AnimalMastery"),
                                    (217, 9, "Use Kai-surge.", "KaiSurge"),
                                    (217, 152, "Use Kai-alchemy.", "KaiAlchemy"),
                                    (242, 339, "Use Kai-alchemy.", "KaiAlchemy"),
                                    (274, 143, "Use Magi-magic.", "MagiMagic"),
                                    (274, 338, "Use Kai-alchemy.", "KaiAlchemy"),
                                    (274, 265, "Use Grand Nexus.", "GrandNexus")):
        _cl = choice_line(tables.get(_sid, ""), _tgt)
        chk(f"[{_lab}] **{_lab}**" in _cl and f"b15_has_gm({_disc}) == 1" in _cl,
            f"sect{_sid}->{_tgt} named Use label drift (want [{_lab}] + {_disc} cond, R1)")
    chk("[Use it" not in blob, "generic Use-it label remains (want 0 book-wide, R1)")
    chk(blob.count("**You pick {pick147}.**") == 1,
        "loud pick prints drift (want 1 at sect147)")
    # R2 wired sects81/86/345; R3 adds sect93 (enemy bolts aimed at you and
    # Prarg; raw0 score1 rescues death-branch 291) + sect115 (musket shot,
    # normal-missile class per amulet etc.), superseding R2 sect93 exclusion.
    chk(find("~ roll = roll + b15_missile_rnt_bonus()") == [81, 86, 93, 115, 345],
        "Jadin missile bonus sids drift (want [81,86,93,115,345] R3)")
    chk(all(sblob.get(s_, "").count("~ roll = roll + b15_missile_rnt_bonus()") == 1 for s_ in (81, 86, 93, 115, 345)),
        "Jadin missile bonus count drift (want x1 each, R3)")
    # R2: sect59 Guardian branch (latent count==5; SunKnight +2 non-cumulative first).
    _k59 = sblob.get(59, "")
    _i59 = [_k59.find("{ b15_is_sun_knight() == 1:"), _k59.find("~ roll = roll + 2"),
            _k59.find("{ b15_is_guardian() == 1 and b15_is_sun_knight() == 0:"), _k59.find("~ roll = roll + 1")]
    chk(all(v >= 0 for v in _i59) and _i59 == sorted(_i59),
        "sect59 Guardian branch sequence drift (want SK<+2<Guardian<+1, R2)")
    # R2: sect292 Oede/Sabito gate + sect212 consume.
    chk(cond_of.get((292, 212)) == "b15_has_oede_sabito == 1",
        "sect292 Oede/Sabito gate drift (want dose==1, R2)")
    _k212 = sblob.get(212, "")
    _i212 = [_k212.find("~ end_section_healing(0)"), _k212.find("{ b15_has_oede_sabito == 1:"),
             _k212.find("~ b15_has_oede_sabito = 0"), _k212.find("**Used 1 dose of Oede/Sabito.")]
    chk(all(v >= 0 for v in _i212) and _i212 == sorted(_i212) and _k212.count("~ b15_has_oede_sabito = 0") == 1,
        "sect212 dose consume sequence drift (want heal<guard<clear<print x1, R2)")
    chk(find("b15_has_oede_sabito") == [212, 292],
        "Oede/Sabito section refs drift (want gate 292 + consume 212 only, R2)")
    # R2: sect156 wipe prints guarded on actual amounts (no zero-loss line).
    _k156 = sblob.get(156, "")
    chk(_k156.count("{ mealsbefore156 > 0:") == 1 and _k156.count("{ laumbefore156 > 0:") == 1
        and "**Lost {mealsbefore156} Meals. Lost {laumbefore156} Laumspur doses.**" not in _k156,
        "sect156 guarded wipe prints drift (want Meals/Laumspur guards x1ea, R2)")
    # R2: rules dose wiring + wizard displays + reset census.
    chk(rules.count("VAR b15_has_oede_sabito = 0") == 1
        and rules.count("~ b15_has_oede_sabito = 0") == 3
        and rules.count("-> vet_pack_oede") == 3 and rules.count("- (vet_pack_oede)") == 1,
        "Oede/Sabito rules wiring drift (want VAR x1, clears reset+lose+wizard-No x3, Vet step divert x3, R2)")
    chk(rules.count("Pack {pack_now_arm}/10") == 1 and rules.count("Map/Backpack are not kit picks") == 1,
        "wizard R2 armoury display drift (want pack_used header, R2)")
    _r1 = rules.index("=== function b15_reset_gear() ===")
    _r2 = rules.index("=== function b15_wiz_reset() ===")
    _r3 = rules.find("\n=== ", _r2 + 10)
    _seg = rules[_r1:_r3]
    _assigned = set(re.findall(r"~\s*(?!temp\s)(\w+)\s*[+\-]?=", _seg))
    _declared = re.findall(r"^VAR (\w+)", rules, re.M)
    _missing = [v for v in _declared if v not in _assigned]
    chk(_missing == [],
        f"wiz_reset census drift (rules VARs unassigned in reset segment: {_missing}, R2)")
    # R3: honest negation labels (enrich_p2 _LABEL_R3; conditions/diverts
    # unchanged, legs stay open): rank-only truncations gone book-wide,
    # full-disjunction + named bare-Do-not labels x1 each, sect223 remains
    # the sole honest rank-only Yet-to label.
    chk(find("[Yet to reach this level of Kai rank.]") == []
        and find("[Yet to reach this level of Kai Mastery.]") == []
        and find("[Yet to achieve this rank.]") == []
        and find("[Yet to reach this rank (Danger!).]") == [],
        "rank-only truncated negation labels remain (want 0 book-wide, R3)")
    chk(all(sblob.get(_s, "").count("[%s] **%s**" % (_l, _l)) == 1 for _s, _l in (
        (107, "Do not possess Animal Mastery or have yet to reach this level of Kai rank."),
        (159, "Do not possess Assimilance or have yet to achieve this rank."),
        (173, "Do not possess Animal Mastery or have yet to reach this level of Kai Mastery."),
        (175, "Do not possess Grand Pathsmanship or have yet to reach this level of Kai rank."),
        (192, "Do not possess Grand Pathsmanship or have yet to reach this level of Kai Mastery."),
        (279, "Do not possess Kai-surge or have yet to reach this level of Kai rank."),
        (291, "Do not possess Kai-alchemy or have yet to reach this rank (Danger!)."),
        (320, "Do not possess Animal Mastery or have yet to reach this level of Kai Mastery."),
        (333, "Do not possess Grand Pathsmanship or have yet to reach this level of Kai rank."),
        (347, "Do not possess Kai-alchemy or have yet to reach this level of Kai Mastery."))),
        "full-disjunction negation label drift (want x1 each named, R3)")
    chk(find("[Do not.]") == [],
        "bare Do-not labels remain (want 0 book-wide, R3)")
    chk(all(sblob.get(_s, "").count("[%s] **%s**" % (_l, _l)) == 1 for _s, _l in (
        (37, "Do not possess a Rope."), (39, "Do not ask."),
        (94, "Do not possess Magi-magic."), (109, "Do not possess a Green Key."),
        (139, "Do not possess Magi-magic."), (187, "Do not possess a Meal."),
        (212, "Do not possess a Green Key."))),
        "named bare-Do-not label drift (want x1 each, R3)")
    chk(find("level of Kai Grand.]") == []
        and sblob.get(22, "").count("[Neither of these skills or yet to reach the required level of Kai Grand Mastership.]") == 1,
        "sect22 truncated Mastership label drift (want full word, R3)")
    chk(find("[Yet to reach this level of Kai Grand Mastership.]") == [223],
        "sect223 honest rank-only label drift (want [223] only, R3)")
    # Consumes preserved (P10 audit invariants).
    chk(find("~ meals = 0") == [156] and find("~ laumspur = 0") == [156]
        and find("b15_has_alether = 0") == [156],
        "sect156 wipe fragments drift (want Meals/Laumspur/Alether only at 156)")
    chk("{ endbefore156 > 15:" in sblob.get(156, "")
        and "**END reduced to 15 (END: {lw_end}).**" in sblob.get(156, ""),
        "sect156 END-reduced print drift (want conditional on actual reduction, R1)")
    k203 = sblob.get(203, "")
    chk(k203.count("b15_lose_one_pack_item()") == 2
        and k203.count("b15_lose_one_special_item()") == 2,
        "sect203 pack/sacrifice loss calls drift (want pack x2 + special x2)")
    chk("[Continue with nothing to sacrifice.]" in k203
        and "{ b15_has_any_special() == 0 and b15_has_bow == 0 }" in k203,
        "sect203 nothing-leg label/cond drift (want honest label, R1)")
    _i203 = [k203.find("temp lost203s = b15_lose_one_special_item()"),
             k203.find("{ lost203s == 1:"), k203.find("**Lost {b15_lost_item} (Special).**")]
    chk(all(v >= 0 for v in _i203) and _i203 == sorted(_i203),
        "sect203 Special print guard sequence drift (want call<guard<print, R1)")
    chk(find("b15_has_silver_bow = 0") == [] and find("b15_has_quiver = 0") == [],
        "silver/quiver clear found in a section knot (want 0/0)")
    chk(k203.count("~ b15_has_bow = 0") == 1 and "+ { b15_has_bow == 1 }" in k203
        and find("~ b15_has_bow = 0") == [203],
        "sect203 plain-Bow-only clear drift (want x1, only plain flag, sect203 only)")
    chk(rules.count("~ laumspur = laumspur - 1") == 1
        and rules.count("~ meals = meals - 1") == 3
        and "~ meals = meals - 1" in sblob.get(68, ""),
        "rules/sect68 meal+Laumspur decrements drift (want laumspur x1, meals x3 in rules incl R1 pack-loss meal branch)")
    chk(rules.count('b15_lost_item = "Meal"') == 1,
        "R1 pack-loss Meal branch drift (want x1 in b15_lose_one_pack_item)")
    aseg = rules[rules.find("=== offer_b15_alether ==="):]
    aseg = aseg[:aseg.find("\n===", 10)] if "\n===" in aseg[10:] else aseg
    chk(0 <= aseg.find("~ b15_has_alether = 0") < aseg.find("~ b15_alether_pending = 1"),
        "Alether slot-free clear drift (want clear before pending in offer tunnel)")
    chk(find("b15_dose_floroa = 0") == []
        and "b15_has_rope = 0" not in sblob.get(211, "")
        and "b15_has_green_key = 0" not in sblob.get(304, ""),
        "kept-item erase invented (Floroa dose/Rope211/GreenKey304 must stay)")
    chk(not any(re.search(r"~\s*(temp\s+\w+\s*=\s*)?gold\s*=", v)
                or "add_gold" in v for v in sblob.values()),
        "gold transaction in a section knot (want 0)")
    hb = rules[rules.find("=== function b15_bow_held() ==="):rules.find("=== function b15_use_arrow() ===")]
    chk("b15_has_silver_bow == 1" in hb and "P10: silver-retention ruling" in rules,
        "rules silver-bow held term / ruling comment drift (P9/P10)")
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
    _reset = rules[rules.index("=== function b15_wiz_reset() ==="):]
    chk("~ pack_cap = 10" in _reset[:200],
        "wiz_reset pack_cap=10 not at reset head (want before any offer)")
    chk(rules.count("~ b15_ignore_first_lloss = 0") == 2
        and "~ b15_ignore_first_lloss = 0" in _reset,
        "wiz_reset ignore_first_lloss clear drift (want combat-exit + wiz_reset x2, R1)")
    _vet = rules[rules.index("=== veteran_character ==="):rules.index("- (vet_cs)")]
    chk("~ b15_wiz_reset()" in _vet[:80]
        and 0 <= _vet.find("~ b15_wiz_reset()") < _vet.find("-> vet_cs"),
        "veteran_character does not wiz_reset before offers (want reset first)")
    _new = rules[rules.index("=== new_character_new ==="):]
    _new_head = _new[:_new.index("- (stats_stage)")]
    chk("~ b15_wiz_reset()" in _new_head
        and 0 <= _new_head.find("~ b15_wiz_reset()") < _new_head.find("-> stats_stage"),
        "new_character_new does not wiz_reset before offers (want reset first)")
    # Wizard quota guards + bounds: exact regex machine counts in rules.
    for pat, want in ((r"LIST_COUNT\(grand_master\) >= 4", 1),
                      (r"LIST_COUNT\(grand_master\) >= 5", 1),
                      (r"LIST_COUNT\(grand_master\) >= 6", 2),
                      (r"LIST_COUNT\(b15_gwm\) >= 2", 1),
                      (r"LIST_COUNT\(b15_gwm\) >= 4", 1),
                      (r"kit_picks >= 5", 1),
                      (r"5 - kit_picks", 1),
                      (r"4 - LIST_COUNT\(grand_master\)", 1),
                      (r"6 - LIST_COUNT\(grand_master\)", 1),
                      (r"2 - LIST_COUNT\(b15_gwm\)", 1),
                      (r"4 - LIST_COUNT\(b15_gwm\)", 1)):
        chk(len(re.findall(pat, rules)) == want,
            f"rules quota regex {pat} != {want}")
    chk(rules.count("(27-36)") == 1 and rules.count("(34-43)") == 1,
        "Veteran bounds prints drift (want (27-36)/(34-43) x1 each)")
    chk(len(re.findall(r"~ lw_cs = 27", rules)) == 5
        and len(re.findall(r"~ lw_cs = 36", rules)) == 4
        and len(re.findall(r"~ lw_end_max = 34", rules)) == 5
        and len(re.findall(r"~ lw_end_max = 43", rules)) == 4
        and len(re.findall(r"lw_cs < 27", rules)) == 4
        and len(re.findall(r"lw_cs > 36", rules)) == 4
        and len(re.findall(r"lw_end_max < 34", rules)) == 4
        and len(re.findall(r"lw_end_max > 43", rules)) == 4,
        "Veteran stepper floors/ceilings/bounds drift (want 27x5/36x4/34x5/43x4, guards x4ea)")
    _gfn = rules[rules.index("=== function b15_is_guardian() ==="):]
    chk("LIST_COUNT(grand_master) >= 5" in _gfn[:200],
        "b15_is_guardian count>=5 definition drift")
    _sfn = rules[rules.index("=== function b15_is_sun_knight() ==="):]
    chk("LIST_COUNT(grand_master) >= 6" in _sfn[:200],
        "b15_is_sun_knight count>=6 definition drift")
    chk(rules.count("VAR retained = " + RETAINED_ALL10) == 1
        and rules.count("~ retained = " + RETAINED_ALL10) == 1,
        "retained all-10 list drift (want VAR x1 in header + wiz_reset assign x1)")
    arrows6 = [m.start() for m in re.finditer(r"~ b15_arrows = 6", rules)]
    chk(len(arrows6) == 2, "rules wizard arrows=6 grants !=2")
    for pos in arrows6:
        seg = rules[max(0, pos - 60):pos]
        chk("~ b15_has_quiver = 1" in seg,
            "rules arrows=6 grant without quiver set (want arrows=>quiver)")
    # Media44: map derived at runtime from enrich_p6 (no blind retype).
    pspec = importlib.util.spec_from_file_location("b15_p6", HERE / "enrich_p6.py")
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
    print("p11: knots350 diverts497 terminals7 death6 victory350 orphans[1,72,194] riddle-extra2")
    print("p11: combat plain27 temp5 win2 thresh0 =34; RNT silent34(auto10+hand24) loud1 =35")
    print("p11: danger2 ungated gated->death0; notice0 empty")
    print("p11: gates67 GM44(occ47) bow13 rank1 Somm1 END1 possession7; Guardian7 SunKnight9; fully-gated[180]; retained-gated0")
    print("p11: bow56 partition10/9/9/3/25 legs13(BOW1x11+BOW3x2) shots11(9x1+hub180x2) cap6; meals23(10+1+1+2+4+1+4) curing316 healpost34 alether33 xor350")
    print("p11: took52prints/13sids leave43/13sids weapon-offers18 bow-offers8 fired10+hub2; lost28; pack_cap toolkit8 rules10x2")
    print("p11: wizard quotas New4/2/5 Vet6/4 bounds(27-36)/(34-43) guardian>=5 sun>=6; media44/34distinct cover480x800")
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
