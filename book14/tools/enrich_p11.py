#!/usr/bin/env python3
"""P11 review (audit-only invariants) for Book 14.

Audit-only pass (B13-P11 pattern re-derived): no markers emitted, no
logic/divert change. FAILS LOUD (exit 1) on any invariant break.

Invariants checked (section/stat numbers + code fragments only):
- Structure: 350 knots / 543 sect diverts (stripped) / 14 terminals;
  death13 pure (game_over only, 0 sect diverts/choices) + victory350
  (-> END).
- Orphan raw=[1] only (generated-graph zero-incoming); divert
  preservation vs ingest link graph except the 4 documented P2 riddle
  legs (127->3, 181->20, 220->8, 319->3).
- TODO re-derivation: all initial TODO categories recount 0.
- Combat41 exact variant partition (plain33/temp3/win5/threshold0)
  + qa_config expects/MC exact; RNT48 exact partition (auto5/hand37
  silent42 + loud5 + loud-choice1 sect284) + gated-mod fragment sets
  (GHM+Guardian+3/G+1/Bow+5/Rope/END/pre-3/triple75/parity) + skips.
- Danger2 exact (85->153, 328->15 ungated-coded) + gated->death 0;
  notice239 exact post-P11-ruling (3-item OR incl. Statuette of
  Slutar; warning substring names all three items).
- Bow53 disjoint census (FIRE14/ERASE9/TAKE1/RESULT16/FP13, signals
  bow == 53) + BOW1 16 fire legs exact + cap6/no-cap10 +
  quiver-before-arrows take + picker [Bow (RNT +5)] x2.
- Gates87 nav-leg census (GM54 incl. fn13 + bow-pure14 + END6 +
  Somm5 + possession8, disjoint priority classes; per-discipline
  occ56; election6 flag legs; Guardian-bearing13) + fully-gated
  knots == [11, 69, 108, 150].
- Meals20 census (GH6 + dual86 + eat-note2 + FP11) + Curing tick309
  xor heal-post41 (disjoint, union 350; heal-post == combat41).
- Takes loud 42 prints/18 sids + Leave nets 41/18 sids + weapon
  offers 6 (20x3/140/230x2) + Fired-arrow prints 9 + fn13 spend;
  P10 consumes preserved (223/306/gold/silver/plain-Bow losses).
- WIZ: toolkit pack_cap default 8 + rules assignments =10 x2 with
  both-paths ordering (dispatcher + wiz_reset); quota guards
  (New GM4/GWM2/kit5, Vet GM5/GWM3, bounds 26-35/32-41 strings).
- Media: 38 IMAGE placements exact map (20 ill + 14 small + 4
  sect-special) + 36 distinct PNGs present in build/full + cover.
- MC: montecarlo_enabled True, mc_expect/mc_allow exact32,
  directed_test "b14_gm" (QA-GATE directed_b14 presets).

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
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks
RULES = BOOK14 / "rules.ink"
TOOLKIT = Path(__file__).resolve().parents[2] / "engine" / "toolkit.ink"
INGEST_GRAPH = BOOK14 / "ingest_output" / "link_graph.tsv"
SIGNALS = BOOK14 / "ingest_output" / "signals.tsv"

# R: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P11:"

PATCHES = {}

DEATH_TERMS = [15, 16, 71, 137, 153, 161, 187, 216, 253, 275, 289, 311, 341]
TERMINALS = DEATH_TERMS + [350]
DANGER = {85: 153, 328: 15}
DANGER_SIBS = {85: (324, 74), 328: (134, 241)}
NOTICE239_TEXT = ("without the Dagger of Vashna or Helshezag, "
                  "or the Statuette of Slutar")
NOTICE239_COND = ("(b14_has_statuette_slutar == 1 or b14_has_vashna == 1 "
                  "or b14_has_helshezag == 1)")

TODO_CATS = ["1-link-other", "immunity", "mech-gold", "mech-item",
             "mech-meal", "nav-mech", "hand-rnt", "temp-mods"]

COMBAT_PLAIN = [5, 14, 39, 58, 72, 89, 92, 102, 122, 126, 128, 129, 132,
                151, 162, 169, 197, 205, 206, 210, 211, 219, 221, 229,
                279, 280, 281, 288, 292, 299, 303, 318, 330]
COMBAT_TEMP = [62, 182, 263]
COMBAT_WIN = [118, 135, 195, 286, 334]
COMBAT_ALL = sorted(COMBAT_PLAIN + COMBAT_TEMP + COMBAT_WIN)

RNT_ALL = [19, 26, 35, 36, 43, 49, 53, 67, 68, 73, 74, 75, 95, 97, 99,
           115, 136, 144, 147, 164, 168, 170, 177, 189, 212, 222, 227,
           232, 238, 245, 248, 252, 254, 268, 269, 274, 277, 283, 284,
           287, 291, 295, 312, 329, 332, 335, 338, 345]
RNT_AUTO = [147, 245, 248, 268, 291]
RNT_LOUD = [43, 49, 68, 115, 254]
RNT_LOUDCHOICE = [284]

MEAL_GH = [7, 115, 190, 278, 298, 304]
MEAL_DUAL = [86]
MEAL_EATNOTE = [114, 230]
MEAL_FP = [38, 64, 124, 138, 142, 201, 250, 261, 273, 285, 343]
MEAL20 = sorted(MEAL_GH + MEAL_DUAL + MEAL_EATNOTE + MEAL_FP)

BOW53 = [1, 2, 11, 17, 20, 23, 34, 36, 46, 50, 62, 71, 73, 84, 91, 94,
         99, 102, 106, 111, 125, 131, 135, 139, 143, 146, 147, 158, 159,
         199, 203, 215, 221, 226, 227, 231, 236, 243, 245, 248, 251, 258,
         269, 275, 283, 293, 305, 316, 320, 334, 335, 345, 346]
BOW_FIRE = [11, 23, 46, 50, 106, 111, 139, 146, 215, 226, 243, 258, 293, 320]
BOW_ERASE = [62, 73, 99, 159, 199, 227, 245, 335, 345]
BOW_TAKE = [20]
BOW_RESULT = [17, 34, 91, 94, 102, 125, 131, 135, 143, 158, 221, 231, 251,
              305, 334, 346]
BOW_FP = [1, 2, 36, 71, 84, 147, 203, 236, 248, 269, 275, 283, 316]
BOW1_TERMS = "b14_bow_held() == 1 and b14_has_quiver == 1 and b14_arrows >= 1"
FIRE_LEGS = [(11, 73), (11, 227), (23, 245), (46, 11), (46, 345), (50, 245),
             (106, 62), (111, 159), (139, 243), (146, 335), (215, 99),
             (226, 199), (243, 52), (258, 243), (293, 46), (320, 245)]
ERASE_COUNTS = {62: 1, 73: 1, 99: 1, 159: 1, 199: 1, 227: 1, 245: 1,
                335: 1, 345: 1}
EXPECTED_INBOUND = {62: [106], 73: [11], 99: [215], 159: [111],
                    199: [226], 227: [11], 245: [23, 50, 320],
                    335: [146], 345: [46], 46: [293], 11: [46],
                    243: [139, 258]}

GM_BY_DISC = {
    "AnimalMastery": [(10, 90), (156, 233), (213, 90), (244, 96), (315, 180)],
    "Assimilance": [(85, 324), (273, 19)],
    "Deliverance": [(32, 225)],
    "GrandHuntmastery": [(107, 22), (203, 2), (250, 107), (266, 22)],
    "GrandNexus": [(17, 333), (87, 139), (91, 333), (125, 333), (173, 333),
                   (193, 139), (231, 333), (251, 333), (305, 333), (313, 37)],
    "GrandPathsmanship": [(124, 237), (228, 93), (267, 294)],
    "KaiAlchemy": [(23, 69), (31, 326), (50, 69), (60, 339), (70, 314),
                   (85, 74), (131, 69), (226, 81), (243, 346), (255, 179),
                   (301, 165), (304, 18), (325, 5), (328, 134)],
    "KaiScreen": [(240, 184), (270, 174), (290, 21), (349, 84)],
    "KaiSurge": [(70, 314), (325, 132)],
    "MagiMagic": [(11, 227), (50, 108), (131, 108), (226, 307), (243, 52),
                  (255, 234), (320, 108), (325, 280)],
    "Telegnosis": [(18, 274), (228, 93), (304, 274)],
}
GM_PER_DISC = {"AnimalMastery": 5, "Assimilance": 2, "Deliverance": 1,
               "GrandHuntmastery": 4, "GrandNexus": 10,
               "GrandPathsmanship": 3, "KaiAlchemy": 14, "KaiScreen": 4,
               "KaiSurge": 2, "MagiMagic": 8, "Telegnosis": 3}
LANTERN_COND = ("(b14_has_lantern == 1 or (b14_has_torch == 1 "
                "and b14_has_tinderbox == 1))")
POSSESSION_COND = {
    (12, 330): ("(b14_has_vashna == 1 or b14_has_jewelled_mace == 1 "
                "or b14_has_helshezag == 1)"),
    (94, 223): LANTERN_COND,
    (130, 306): "b14_dose_oede > 0",
    (157, 336): "b14_has_statuette_zagarna == 1",
    (192, 223): LANTERN_COND,
    (204, 336): "b14_has_statuette_slutar == 1",
    (239, 61): NOTICE239_COND,
    (271, 141): "b14_has_brass_key == 1",
}
ELECTION_LEGS = [(23, 69), (50, 69), (50, 108), (131, 69), (131, 108),
                 (320, 108)]
GUARDIAN_LEGS = [(11, 227), (23, 69), (50, 69), (50, 108), (85, 324),
                 (107, 22), (131, 69), (131, 108), (203, 2), (243, 52),
                 (266, 22), (320, 108), (349, 84)]
RIDDLE_EXTRA = {127: [3], 181: [20], 220: [8], 319: [3]}

TAKE_SIDS = [13, 20, 25, 37, 40, 76, 110, 114, 119, 159, 176, 180, 230,
             246, 257, 276, 308, 326]
WEAPON_OFFERS = {20: 3, 140: 1, 230: 2}

MEDIA_MAP = {1: "small5.png", 14: "ill1.png", 22: "ill2.png",
             37: "ill3.png", 53: "ill4.png", 72: "ill5.png",
             82: "small4.png", 85: "small8.png", 88: "small6.png",
             89: "ill6.png", 127: "sect127.png", 142: "ill7.png",
             150: "ill8.png", 169: "ill9.png", 181: "sect181.png",
             193: "ill10.png", 200: "small7.png", 218: "ill11.png",
             220: "sect220.png", 224: "small9.png", 226: "ill12.png",
             227: "small10.png", 229: "ill13.png", 235: "small6.png",
             240: "small3.png", 248: "small11.png", 250: "small2.png",
             263: "ill14.png", 279: "small12.png", 281: "ill15.png",
             293: "ill16.png", 300: "ill17.png", 303: "small12.png",
             309: "small1.png", 318: "ill18.png", 319: "sect319.png",
             328: "ill19.png", 350: "ill20.png"}

MC_EXPECT = {"blocks": 41, "knots": 41, "evAllow": 1, "drain": 0,
             "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0,
             "ally": 0, "carry": 0, "temp": 3, "breath": 0, "oneround": 0,
             "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
             "winbranch": 5, "thresh": 0}
MC_ALLOW = [5, 14, 39, 58, 62, 72, 89, 92, 102, 122, 128, 129, 132, 169,
            182, 195, 197, 206, 210, 211, 219, 221, 229, 263, 279, 280,
            281, 288, 292, 299, 303, 318]


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and f"-> sect{tgt}" in s:
            return s
    return ""


def sdivs(stripped):
    return [int(x) for x in re.findall(r"->\s*sect(\d+)", stripped)]


def gated_nav(sblob):
    """Nav gated choice legs: same-line divert, or the multi-line
    shape (`+ {cond} [label]` / body assign+print / `-> sectN`) used
    only by election legs (cond carries an elected flag) and the
    fn13 leg (cond carries GM+BOW1). Take-offer choices (longer
    bodies, pack-availability conds) are excluded."""
    out = []
    for sid, v in sorted(sblob.items()):
        lines = v.splitlines()
        for i, ln in enumerate(lines):
            s = ln.strip()
            if not s.startswith("+ {"):
                continue
            m = re.search(r"->\s*sect(\d+)", s)
            if m:
                tgt = int(m.group(1))
            elif "elected" in s or BOW1_TERMS in s:
                tgt = None
                for j in range(i + 1, min(i + 5, len(lines))):
                    sj = lines[j].strip()
                    if sj.startswith("+"):
                        break
                    mj = re.search(r"->\s*sect(\d+)", sj)
                    if mj:
                        tgt = int(mj.group(1))
                        break
                if tgt is None:
                    continue
            else:
                continue
            cm = re.match(r"\+\s*\{\s*(.*)\}\s*\[", s)
            cond = " ".join(cm.group(1).split()) if cm else ""
            out.append((sid, tgt, cond))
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
                              draft_hint="run draft.py --book 14 first")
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
    spec = importlib.util.spec_from_file_location("b14_qa_config",
                                                  BOOK14 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    qacfg = qa.QA

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # Structure: 350 knots / 543 diverts / 14 terminals (13 death + 350).
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    div_total = sum(len(sdivs(v)) for v in sblob.values())
    chk(div_total == 543, f"sect diverts {div_total} (want 543)")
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
    # Combat41 exact variant partition + qa/MC exact.
    def variant(pat):
        return sorted(sid for sid, v in sblob.items() if re.search(pat, v))
    plain = variant(r"combat\(")
    temp = variant(r"combat_temp\(")
    winb = variant(r"combat_win_branch\(")
    thresh = variant(r"combat_threshold\(")
    capped = variant(r"combat_capped\(")
    surprise = variant(r"combat_surprise\(")
    rnttrap = variant(r"combat_rnt_trap\(")
    chk(plain == COMBAT_PLAIN, f"combat plain {len(plain)} (want 33 exact list)")
    chk(temp == COMBAT_TEMP, f"combat temp {len(temp)} (want 3 exact list)")
    chk(winb == COMBAT_WIN, f"combat win_branch {len(winb)} (want 5 exact list)")
    chk(thresh == [], f"combat threshold {thresh} (want 0)")
    chk(capped == [] and surprise == [] and rnttrap == [],
        "combat capped/surprise/rnt_trap drift (want 0/0/0)")
    comb_all = plain + temp + winb
    chk(sorted(comb_all) == COMBAT_ALL and len(set(comb_all)) == 41,
        "combat41 partition overlap/union drift (want disjoint 41)")
    chk(qacfg.get("expected_combat_knots") == 41
        and qacfg.get("expected_combat_blocks") == 41
        and qacfg.get("expected_combat_list") == COMBAT_ALL,
        "qa_config combat expects drift (want 41/41 exact list)")
    chk(qacfg.get("montecarlo_enabled") is True, "MC disabled (want enabled)")
    chk(qacfg.get("mc_expect") == MC_EXPECT, "mc_expect changed (want P5 exact)")
    chk(qacfg.get("mc_allow_midlow") == MC_ALLOW, "mc ALLOW != MC_ALLOW exact32 (P5)")
    chk(qacfg.get("directed_test") == "b14_gm",
        "directed_test drift (want b14_gm; QA-GATE presets)")
    # RNT48 exact partition: silent42 (auto5+hand37) + loud5 + loud-choice1.
    rnt = sorted(sid for sid, v in sblob.items() if "roll_rnt()" in v)
    chk(rnt == RNT_ALL, f"RNT knots {len(rnt)} (want 48 exact list)")
    chk(qacfg.get("expected_rnt_knots") == 48
        and qacfg.get("expected_rnt_list") == RNT_ALL,
        "qa_config RNT expects drift (want 48 exact list)")
    chk(qacfg.get("rnt_mix_skip") == [53, 177, 232, 335],
        "rnt_mix_skip drift (want [53,177,232,335] over-threshold+parity)")
    chk(qacfg.get("rnt_unit_loop_skip") == [284],
        "rnt_unit_loop_skip drift (want [284] loud-choice branches)")
    silent = sorted(sid for sid in RNT_ALL if "// silent RNT" in tables.get(sid, ""))
    chk(len(silent) == 42 and sorted(set(silent) | set(RNT_LOUD) | set(RNT_LOUDCHOICE)) == RNT_ALL
        and not (set(silent) & set(RNT_LOUD)) and not (set(silent) & set(RNT_LOUDCHOICE)),
        "RNT partition overlap/union drift (want silent42/loud5/choice1)")
    chk(sorted(set(silent) - set(RNT_AUTO)) == sorted(set(silent) - set(RNT_AUTO))
        and len(set(silent) - set(RNT_AUTO)) == 37
        and set(RNT_AUTO) <= set(silent),
        "RNT hand37/auto5 partition drift (want hand37 inside silent42)")
    for sid in RNT_AUTO:
        chk("verified plain" in tables.get(sid, ""),
            f"sect{sid} auto-RNT verified marker missing (want P1 auto5)")
    for sid in RNT_ALL:
        chk(sblob[sid].count("roll_rnt()") == 1, f"sect{sid} roll_rnt occ !=1")
    for sid in RNT_LOUD:
        chk("// silent RNT" not in tables.get(sid, "")
            and "**You pick {roll}.**" in sblob.get(sid, "")
            and "roll_rnt() + 1" not in sblob.get(sid, ""),
            f"sect{sid} loud-pick RNT missing (want loud5, no silent marker)")
    chk("~ temp roll = roll_rnt() + 1" in sblob.get(284, "")
        and "**You pick {roll}.**" in sblob.get(284, "")
        and "// silent RNT" not in tables.get(284, ""),
        "sect284 loud-choice RNT missing (want pick+1 printed, choice branches)")
    # RNT gated-mod fragment sets (global derived equality).
    def find(frag):
        return sorted(sid for sid, v in sblob.items() if frag in v)
    chk(find("{ b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1:") == [36, 95, 168, 283],
        "GHM+Guardian+3 RNT set drift (want [36,95,168,283])")
    chk(find("{ b14_is_guardian() == 1:") == [74],
        "Guardian+1 RNT set drift (want [74])")
    chk(find("{ b14_gwm_bow() == 1 and fired") == [73, 227, 335, 345],
        "GWM-Bow+5 RNT set drift (want [73,227,335,345])")
    chk(find("{ b14_has_rope == 1:") == [164, 277],
        "Rope+1 RNT set drift (want [164,277])")
    chk(find("{ lw_end >= 20:") == [136, 274] and find("{ lw_end < 10:") == [136]
        and find("{ lw_end >= 15:") == [212] and find("{ lw_end <= 19:") == [274],
        "END-gated RNT mod sets drift (want 136>=20/<10, 212>=15, 274>=20/<=19)")
    k283 = sblob.get(283, "")
    chk(0 <= k283.find("~ lw_end = lw_end - 3") < k283.find("roll_rnt()")
        and k283.find("~ lw_end = lw_end - 3") >= 0,
        "sect283 pre-pick -3 END missing (want before silent roll)")
    k75 = sblob.get(75, "")
    chk(all(f in k75 for f in ("~ roll = roll + 1", "~ roll = roll + 2",
                               "~ roll = roll + 3")),
        "sect75 triple-mod RNT missing (want GHM+1/GP+2/Teleg+3 stacked)")
    chk(find("roll % 2") == [177, 232],
        "parity RNT set drift (want [177,232])")
    # Danger2 exact + ungated + siblings present.
    chk(qacfg.get("danger_choices") == DANGER,
        f"qa danger_choices drift (want {DANGER})")
    for sid, tgt in sorted(DANGER.items()):
        cl = choice_line(tables.get(sid, ""), tgt)
        chk(cl.startswith("+ [") and "(Danger!)" in cl,
            f"sect{sid} danger leg {tgt} not ungated-coded (want intact)")
        for sib in DANGER_SIBS[sid]:
            chk(bool(choice_line(tables.get(sid, ""), sib)),
                f"sect{sid} danger sibling {sib} missing")
    # Notice239 exact post-P11 ruling (qa substring == generated warning).
    chk(qacfg.get("notice_texts") == {239: NOTICE239_TEXT},
        f"qa notice_texts drift (want {{239: {NOTICE239_TEXT}}})")
    k239 = tables.get(239, "")
    chk(NOTICE239_TEXT in k239, "sect239 entry warning substring missing (3-item)")
    chk("without the Dagger of Vashna or Helshezag" in k239,
        "sect239 warning old substring missing (P9 rerun parity retained)")
    cl239 = choice_line(k239, 137)
    chk(cl239.startswith("+ [") and "(Danger!)" not in cl239,
        "sect239 notice leg 137 gated/marked/missing (want ungated-coded)")
    # Gates87 census by disjoint priority classes + exact conditions.
    gated = gated_nav(sblob)
    gated_pairs = sorted((sid, tgt) for sid, tgt, _c in gated)
    cond_of = {(sid, tgt): cond for sid, tgt, cond in gated}
    chk(len(gated) == 87, f"gated nav legs {len(gated)} (want 87)")
    chk(not [g for g in gated if g[1] in DEATH_TERMS],
        "gated legs -> pure-death terminals !=0 (want 0)")
    chk(not [g for g in gated if "b14_has_retained" in g[2]],
        "retained-gated choice legs !=0 (want 0, census 0)")
    bow_g = sorted((s_, t_) for s_, t_, c in gated if BOW1_TERMS in c)
    gm_g = sorted((s_, t_) for s_, t_, c in gated if "b14_has_gm(" in c)
    end_g = sorted((s_, t_) for s_, t_, c in gated if "lw_end" in c)
    somm_g = sorted((s_, t_) for s_, t_, c in gated if "has_sommerswerd()" in c)
    bow_pure = sorted((s_, t_) for s_, t_, c in gated
                      if BOW1_TERMS in c and "b14_has_gm(" not in c)
    poss_g = sorted(set(gated_pairs) - set(gm_g) - set(bow_pure)
                    - set(end_g) - set(somm_g))
    chk(bow_g == sorted(FIRE_LEGS),
        f"BOW1 gated legs {len(bow_g)} (want 16 exact FIRE_LEGS)")
    chk(len(gm_g) == 54 and len(bow_pure) == 14 and len(end_g) == 6
        and len(somm_g) == 5 and len(poss_g) == 8,
        f"gate class counts GM{len(gm_g)}/bowpure{len(bow_pure)}/END{len(end_g)}"
        f"/Somm{len(somm_g)}/poss{len(poss_g)} (want 54/14/6/5/8)")
    chk(sorted(gm_g + bow_pure + end_g + somm_g + poss_g) == gated_pairs,
        "gated87 classes overlap/union drift (want disjoint 87)")
    chk(sorted((s_, t_) for s_, t_, c in gated if "b14_is_guardian()" in c)
        == sorted(GUARDIAN_LEGS),
        "Guardian-bearing gated legs drift (want 13 exact incl fn13)")
    chk(sorted((s_, t_) for s_, t_, c in gated if "elected" in c)
        == sorted(ELECTION_LEGS),
        "election gated legs drift (want 6 exact flag legs)")
    for sid, tgt in ELECTION_LEGS:
        c = cond_of.get((sid, tgt), "")
        flag = ("kai_alchemy" if (sid, tgt) in [(23, 69), (50, 69), (131, 69)]
                else "magi_magic")
        chk(("b14_elected_%s == 0" % flag) in c
            and ("~ b14_elected_%s = 1" % flag) in tables.get(sid, ""),
            f"sect{sid} election leg {tgt} flag guard/set missing")
    per_disc = {}
    by_disc = {}
    for _sid, _tgt, _c in gated:
        for _d in re.findall(r"b14_has_gm\((\w+)\)", _c):
            per_disc[_d] = per_disc.get(_d, 0) + 1
            by_disc.setdefault(_d, []).append((_sid, _tgt))
    chk(per_disc == GM_PER_DISC,
        f"GM per-discipline occ {per_disc} (want exact occ56/54 legs)")
    chk(by_disc == {d: sorted(v) for d, v in GM_BY_DISC.items()},
        "GM per-leg discipline sets drift (want GM_BY_DISC exact)")
    chk(all(cond_of.get(k) == v for k, v in POSSESSION_COND.items()),
        "possession gate conditions drift (want POSSESSION_COND exact incl 239)")
    chk(sorted((s_, t_) for s_, t_, _c in gated if "has_sommerswerd()" in _c)
        == [(30, 6), (45, 211), (48, 162), (174, 211), (247, 205)],
        "Sommerswerd gated legs drift (want 5 exact)")
    chk(sorted(end_g) == [(69, 120), (69, 320), (108, 23), (108, 296),
                          (150, 30), (150, 77)],
        "END split gated legs drift (want 69/108/150 pairs)")
    # Notice239 gate condition exact (post-P11 3-item OR).
    chk(cond_of.get((239, 61)) == NOTICE239_COND,
        "sect239 gate condition drift (want Slutar/Vashna/Helshezag OR)")
    chk("[The Statuette of Slutar, the Dagger of Vashna, or Helshezag.]"
        in k239, "sect239 gate label drift (want 3-item label)")
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "-> sect" in ln.strip()]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    chk(gated_only == [11, 69, 108, 150],
        f"fully-gated {gated_only} (want [11,69,108,150] only)")
    # Bow53 disjoint census + signals re-derivation + fire legs + erases.
    parts = [set(BOW_FIRE), set(BOW_ERASE), set(BOW_TAKE), set(BOW_RESULT),
             set(BOW_FP)]
    chk(sum(len(p) for p in parts) == 53
        and set().union(*parts) == set(BOW53) and len(set(BOW53)) == 53,
        "bow53 constants not disjoint union (want 14+9+1+16+13)")
    if not SIGNALS.exists():
        errors.append("ingest signals.tsv missing (run ingest first)")
    else:
        sig_bow = []
        sig_meal = []
        with SIGNALS.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                try:
                    if int(row["bow"]) > 0:
                        sig_bow.append(int(row["id"]))
                    if int(row["meal"]) > 0:
                        sig_meal.append(int(row["id"]))
                except (KeyError, ValueError):
                    continue
        chk(sig_bow == BOW53, f"signals bow {len(sig_bow)} (want 53 exact census)")
        chk(sig_meal == MEAL20, f"signals meal {len(sig_meal)} (want 20 exact census)")
    for fsid, ftgt in FIRE_LEGS:
        chk(BOW1_TERMS in cond_of.get((fsid, ftgt), ""),
            f"sect{fsid} fire leg {ftgt} BOW1 terms missing (want strict P9)")
    chk("b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1"
        in cond_of.get((11, 227), ""),
        "sect11->227 GM+Guardian conjunct missing")
    chk("b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1"
        in cond_of.get((243, 52), ""),
        "sect243 fn13 GM+Guardian conjunct missing")
    for sid, cnt in sorted(ERASE_COUNTS.items()):
        chk(sblob.get(sid, "").count("b14_use_arrow()") == cnt,
            f"sect{sid} arrow erase count drift (want {cnt})")
    chk(sum(v.count("b14_use_arrow()") for v in sblob.values()) == 9,
        "arrow erases total !=9 shots/9 knots")
    chk(sblob.get(243, "").count("~ b14_arrows = b14_arrows - 1") == 1
        and "**Used 1 Arrow (Flameshaft)." in sblob.get(243, ""),
        "sect243 fn13 body spend drift (want exactly 1x)")
    for tgt, srcs in sorted(EXPECTED_INBOUND.items()):
        chk(sorted(incoming.get(tgt, set())) == srcs,
            f"inbound{tgt} {sorted(incoming.get(tgt, []))} (want {srcs})")
    cap6 = sorted(sid for sid, v in sblob.items() if "6 - b14_arrows" in v)
    chk(cap6 == BOW_TAKE, f"cap6 arrows coding {cap6} (want [20])")
    chk("10 - b14_arrows" not in blob and "b14_arrows < 10" not in blob,
        "cap10 arrow remnant found (want cap6 only)")
    k20 = sblob.get(20, "")
    chk(k20.find("~ b14_has_quiver = 1") >= 0
        and k20.find("~ b14_has_quiver = 1") < k20.find("**Took {sp20} Arrows."),
        "sect20 arrows=>quiver order drift (want quiver grant first)")
    chk(rules.count("[Bow (RNT +5)]") == 2 and "[Bow (RNT +3)]" not in rules,
        "rules Bow picker labels drift (want RNT +5 x2)")
    # --- R1 review locks (Dec 09): sect218/236 losses, sect128 abort,
    # survivor Lost prints, sect20 arrows gate, fired-gated Bow+5,
    # Vet Torch wizard accounting, discipline-named labels.
    chk("~ lw_end = lw_end - 2\n" in sblob.get(218, "") and "**Lost 2 ENDURANCE." in sblob.get(218, ""),
        "sect218 R1 -2 loss+print missing")
    k236 = sblob.get(236, "")
    chk(0 <= k236.find("~ lw_end = lw_end - 3") < k236.find("+ [Stop here"),
        "sect236 R1 -3 loss before choices missing")
    for _sid, _n in ((18, 1), (28, 2), (32, 4), (33, 8), (41, 6), (45, 5), (51, 2), (103, 8), (110, 3), (113, 2), (117, 4), (154, 5), (178, 7), (179, 2), (191, 4), (198, 2), (241, 3), (247, 4), (258, 5), (265, 4), (317, 4), (322, 15), (323, 1), (342, 3), (348, 1), (55, 5), (186, 3), (209, 5), (297, 5)):
        chk(("**Lost %d ENDURANCE." % _n) in sblob.get(_sid, ""),
            f"sect{_sid} R1 survivor Lost print missing")
    chk("~ b14_abort_below12 = 1" in sblob.get(128, "")
        and "b14_abort_below12 == 1 and lw_end < 12 and lw_dead == 0" in rules
        and "~ b14_abort_below12 = 0" in rules,
        "sect128 R1 abort flag/block/clear missing")
    for _sid in (73, 227, 335, 345):
        chk(("b14_gwm_bow() == 1 and fired%d == 1" % _sid) in sblob.get(_sid, ""),
            f"sect{_sid} R1 fired-gated Bow+5 missing")
    chk("{ b14_arrows < 6 }" in k20, "sect20 R1 arrows gate (quiver-free take) missing")
    chk("+ { has_backpack == 1 and (b14_has_torch == 1 or pack_used() + 1 <= pack_cap) } [Yes Torch]" in rules
        and rules.count("pack_used() + b14_has_torch") >= 3,
        "R1 Vet Torch wizard pack accounting missing")
    chk("[Lantern, or Torch and Tinderbox.]" in sblob.get(94, "")
        and "[Lantern, or Torch and Tinderbox.]" in sblob.get(192, ""),
        "sect94/192 R1 Lantern label missing")
    chk(blob.count("[Use Kai-alchemy as Guardian (once).]") == 3 and blob.count("[Use Magi-magic as Guardian (once).]") == 3
        and "Use the Discipline." not in blob,
        "R1 election labels drift")
    for _sid, _lab in ((18, "Use Telegnosis."), (85, "Use Kai-alchemy."), (226, "Use Kai-alchemy."), (226, "Use Magi-magic."), (255, "Use Kai-alchemy."), (255, "Use Magi-magic."), (304, "Use Kai-alchemy."), (304, "Use Telegnosis."), (325, "Use Kai-alchemy."), (325, "Use Magi-magic."), (325, "Use Kai-surge."), (328, "Use Kai-alchemy.")):
        chk(("[%s]" % _lab) in sblob.get(_sid, ""), f"sect{_sid} R1 label {_lab} missing")
    # R2 locks (pick-as-END-loss x6, sect110 order, sect230 gold choice,
    # rank-honest election/fn13 labels, Vet pack keep-gates, psi-immune
    # guards, wizard pack-count displays).
    for _sid in (43, 49, 68, 115, 254, 284):
        chk("~ lw_end = lw_end - roll" in sblob.get(_sid, "")
            and "**Lost {roll} END." in sblob.get(_sid, ""),
            f"sect{_sid} R2 pick-as-END-loss deduction missing")
    k110 = sblob.get(110, "")
    chk(0 <= k110.find("~ lw_end = lw_end - 3") < k110.find("[Take Statuette of Zagarna.]")
        and k110.count("~ lw_end = lw_end - 3") == 1,
        "sect110 R2 loss-before-take order missing")
    chk("[Take 8 Gold Crowns (80 Kika).]" in sblob.get(230, ""),
        "sect230 R2 Kika gold take choice missing")
    chk("[Use Flameshaft as Magi-magic Guardian.]" in sblob.get(243, ""),
        "sect243 R2 Flameshaft rank-honest label missing")
    chk("b14_has_rope == 1 or pack_used() + 1 <= pack_cap" in rules
        and "laumspur > 0 or pack_used() + 1 <= pack_cap" in rules
        and "b14_has_torch == 1 or pack_used() + 1 <= pack_cap" in rules
        and "b14_dose_oede == 1 or pack_used() + b14_has_torch + 1 <= pack_cap" in rules,
        "R2 Vet pack-chain keep-gates missing")
    chk("b14_has_gm(KaiSurge) == 1 and immune_mb == 0 and b14_kai_immune == 0 and b14_psi_immune == 0" in rules
        and "base == 0 and immune_mb == 0 and b14_kai_immune == 0 and b14_psi_immune == 0" in rules,
        "R2 psychic psi-immune guards missing")
    chk("Pack {pack_now_review}/10" in rules and "Pack {pack_now_finish}/10" in rules
        and "Pack {pack_now_new}/10" in rules and "Pack {pack}," not in rules,
        "R2 wizard pack-count displays missing")
    # --- R3 review locks (Dec 09): exact conditions/amounts/orders for
    # R1/R2 fixes, MC check-flag rulings, Vet bow warning + abort reset,
    # leg-tied labels, mod amounts, segment-exact Vet pack accounting.
    chk(qacfg.get("mc_check_sword") is False and qacfg.get("mc_dbl_rules_cond") is False
        and qacfg.get("mc_check_shield") is False and qacfg.get("mc_check_waist") is False
        and qacfg.get("mc_check_helm") is True and qacfg.get("mc_helm_cs") == 2
        and qacfg.get("mc_helm_end") == 0 and qacfg.get("mc_check_timeouts_zero") is True
        and qacfg.get("mc_check_evdead_zero") is False,
        "qa_config MC check-flag rulings drift (QA-GATE exact values)")
    chk(qacfg.get("mech_untodoed_allow") == [],
        "mech_untodoed_allow drift (want [] post-R2 pick-loss coding, R3)")
    for _sid in (43, 68, 115, 254):
        _k = sblob.get(_sid, "")
        _seq = [_k.find(x) for x in ("~ temp roll = roll_rnt() - 1", "~ roll = 0",
                "~ lw_end = lw_end - roll", "~ check_death()", "**Lost {roll} END.")]
        chk(all(x >= 0 for x in _seq) and _seq == sorted(_seq)
            and "{ roll < 0:" in _k and "{ roll > 0:" in _k,
            "sect%d R3 pick-loss clamp/sequence drift" % _sid)
    _k49 = sblob.get(49, "")
    _seq = [_k49.find(x) for x in ("~ temp roll = roll_rnt() + 3",
            "~ lw_end = lw_end - roll", "~ check_death()", "**Lost {roll} END.")]
    chk(all(x >= 0 for x in _seq) and _seq == sorted(_seq),
        "sect49 R3 pick-loss +3 sequence drift")
    _k284 = sblob.get(284, "")
    _seq = [_k284.find(x) for x in ("~ temp roll = roll_rnt() + 1",
            "~ lw_end = lw_end - roll", "~ check_death()", "**Lost {roll} END.")]
    chk(all(x >= 0 for x in _seq) and _seq == sorted(_seq),
        "sect284 R3 pick-loss +1 sequence drift")
    _k115 = sblob.get(115, "")
    chk(0 <= _k115.find("b14_require_meal()") < _k115.find("~ lw_end = lw_end - roll"),
        "sect115 R3 pick-loss after meal structure missing")
    for _sid in (55, 209, 297):
        chk("{ b14_has_gm(GrandNexus) == 0:" in sblob.get(_sid, ""),
            "sect%d R3 GrandNexus exemption missing" % _sid)
    chk("{ b14_has_gm(KaiScreen) == 0:" in sblob.get(186, ""),
        "sect186 R3 KaiScreen exemption missing")
    def _loss_seq(_k, _loss, _amt):
        _idx = [_k.find(x) for x in (_loss, "~ check_death()",
                "**Lost %d ENDURANCE." % _amt)]
        return all(x >= 0 for x in _idx) and _idx == sorted(_idx)
    _k218 = sblob.get(218, "")
    chk(_loss_seq(_k218, "~ lw_end = lw_end - 2", 2)
        and _k218.find("**Lost 2 ENDURANCE.") < _k218.find("-> sect57"),
        "sect218 R3 loss sequence/order drift")
    _k236b = sblob.get(236, "")
    chk(_loss_seq(_k236b, "~ lw_end = lw_end - 3", 3)
        and _k236b.find("**Lost 3 ENDURANCE.") < _k236b.find("+ [Stop here"),
        "sect236 R3 loss sequence/order drift")
    _k110b = sblob.get(110, "")
    chk(_loss_seq(_k110b, "~ lw_end = lw_end - 3", 3)
        and _k110b.find("**Lost 3 ENDURANCE.") < _k110b.find("[Take Statuette of Zagarna.]"),
        "sect110 R3 loss sequence/order drift")
    _ai = rules.find("{ b14_abort_below12 == 1 and lw_end < 12 and lw_dead == 0:")
    _aslice = rules[_ai:_ai + 400] if _ai >= 0 else ""
    _deliv = rules.find("~ lw_end = lw_end + 20")
    _win = rules.find('~ combat_result = "win"', _ai) if _ai >= 0 else -1
    chk(0 <= _deliv < _ai < _win and "~ b14_clear_combat_flags()" in _aslice
        and "-> sect105" in _aslice
        and _aslice.find("~ b14_clear_combat_flags()") < _aslice.find("-> sect105"),
        "sect128 R3 abort block (Deliverance<abort<win, clear+105) drift")
    _k128 = sblob.get(128, "")
    chk(0 <= _k128.find("~ b14_abort_below12 = 1") < _k128.find("combat("),
        "sect128 R3 knot flag-before-combat drift")
    _wseg = rules[rules.index("=== function b14_wiz_reset() ==="):]
    _wseg = _wseg[:_wseg.index("~ b14_reset_gear()")]
    chk("~ b14_abort_below12 = 0" in _wseg, "R3 wiz_reset abort clear missing")
    for _sid in (73, 227, 335, 345):
        chk("~ roll = roll + 5" in sblob.get(_sid, ""),
            "sect%d R3 Bow+5 amount drift" % _sid)
    for _sid in (36, 95, 168, 283):
        chk("~ roll = roll + 3" in sblob.get(_sid, ""),
            "sect%d R3 GHM+Guardian+3 amount drift" % _sid)
    chk("~ roll = roll + 1" in sblob.get(74, ""),
        "sect74 R3 Guardian+1 amount drift")
    for _sid in (164, 277):
        chk("~ roll = roll + 1" in sblob.get(_sid, ""),
            "sect%d R3 Rope+1 amount drift" % _sid)
    chk("~ roll = roll + 2" in sblob.get(136, "") and "~ roll = roll - 2" in sblob.get(136, ""),
        "sect136 R3 END mod amounts drift")
    chk("~ roll = roll + 2" in sblob.get(212, ""),
        "sect212 R3 END mod amount drift")
    chk("~ roll = roll + 1" in sblob.get(274, "") and "~ roll = roll - 1" in sblob.get(274, ""),
        "sect274 R3 END mod amounts drift")
    _vseg = rules[rules.index("- (vet_pack_rope)"):rules.index("- (vet_review)")]
    for _line in (
        "+ { has_backpack == 1 and (b14_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->",
        "+ { has_backpack == 1 and (laumspur > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->",
        "+ { has_backpack == 1 and (b14_has_torch == 1 or pack_used() + 1 <= pack_cap) } [Yes Torch] **Yes Torch** ->",
        "+ { has_backpack == 1 and (b14_dose_oede == 1 or pack_used() + b14_has_torch + 1 <= pack_cap) } [Yes Oede] **Yes Oede** ->"):
        chk(_line in _vseg, "R3 Vet pack keep-gate line drift: %s" % _line[:44])
    chk("{ laumspur == 0:" in _vseg, "R3 Vet Laumspur double-dose guard missing")
    _mseg = _vseg[_vseg.index("- (vet_meals)"):]
    chk(_mseg.count("{ pack_used() + b14_has_torch > pack_cap:") == 5,
        "R3 Vet meals clamp sites !=5 in vet_meals segment")
    chk("~ temp pack_now_review = pack_used() + b14_has_torch" in rules
        and "~ temp pack_now_finish = pack_used() + b14_has_torch" in rules
        and "~ temp pack_now_new = pack_used()" in rules,
        "R3 wizard pack-temp assignments drift")
    chk(rules.count("{ b14_bow_held() == 1 and b14_arrows == 0:") == 2,
        "R3 bow-without-arrows warnings !=2 (New+Vet)")
    _rseg = rules[rules.index("- (vet_review)"):rules.index("- (vet_finish)")]
    chk("Warning: Bow without Quiver/Arrows" in _rseg
        and "Warning: no melee Weapons" in _rseg,
        "R3 vet_review warnings missing")
    def _leg_label_ok(_sid, _tgt, _lab):
        _lines = tables.get(_sid, "").splitlines()
        for _i, _ln in enumerate(_lines):
            if _ln.strip().startswith("+") and ("[%s]" % _lab) in _ln:
                return ("-> sect%d" % _tgt) in "\n".join(_lines[_i:_i + 4])
        return False
    for _sid, _tgt, _lab in (
        (23, 69, "Use Kai-alchemy as Guardian (once)."),
        (50, 69, "Use Kai-alchemy as Guardian (once)."),
        (131, 69, "Use Kai-alchemy as Guardian (once)."),
        (50, 108, "Use Magi-magic as Guardian (once)."),
        (131, 108, "Use Magi-magic as Guardian (once)."),
        (320, 108, "Use Magi-magic as Guardian (once)."),
        (18, 274, "Use Telegnosis."),
        (226, 81, "Use Kai-alchemy."), (226, 307, "Use Magi-magic."),
        (255, 179, "Use Kai-alchemy."), (255, 234, "Use Magi-magic."),
        (325, 5, "Use Kai-alchemy."), (325, 280, "Use Magi-magic."),
        (325, 132, "Use Kai-surge."), (328, 134, "Use Kai-alchemy."),
        (85, 74, "Use Kai-alchemy."),
        (304, 18, "Use Kai-alchemy."), (304, 274, "Use Telegnosis."),
        (94, 223, "Lantern, or Torch and Tinderbox."),
        (192, 223, "Lantern, or Torch and Tinderbox."),
        (243, 52, "Use Flameshaft as Magi-magic Guardian."),
        (11, 73, "Fire your Bow.")):
        chk(_leg_label_ok(_sid, _tgt, _lab),
            "sect%d->%d R3 leg-tied label missing: %s" % (_sid, _tgt, _lab))
    # Meals20 classes + Curing309 xor Laumspur-post41.
    meals = sorted(sid for sid, v in sblob.items() if "b14_require_meal()" in v)
    chk(meals == MEAL_GH, f"meal GH knots {meals} (want 6 exact)")
    chk(find("b14_require_meal_ghgn()") == MEAL_DUAL,
        "meal dual-exempt knot drift (want [86])")
    chk(find("add_meals_partial(2)") == MEAL_EATNOTE,
        "meal eat-note set drift (want [114,230])")
    chk(all("b14_require_meal" not in sblob.get(s, "") for s in MEAL_FP),
        "meal FP11 knot carries require_meal code (want no-txn)")
    chk(rules.count("=== function b14_require_meal() ===") == 1
        and rules.count("=== function b14_require_meal_ghgn() ===") == 1,
        "rules require_meal fn definitions drift (want plain1+ghgn1)")
    tick = sorted(sid for sid, v in sblob.items() if "b14_curing_tick(0)" in v)
    post = sorted(sid for sid, v in sblob.items()
                  if "offer_b14_laumspur" in v)
    chk(len(tick) == 309 and sum(sblob[s].count("b14_curing_tick(0)") for s in tick) == 309,
        f"Curing ticks {len(tick)} knots (want 309x1)")
    chk(len(post) == 41, f"Laumspur heal-post {len(post)} (want 41)")
    chk(post == COMBAT_ALL, "heal-post set != combat41 set (want exact)")
    chk(not (set(tick) & set(post)) and sorted(set(tick) | set(post)) == list(range(1, 351)),
        "Curing/heal-post not xor union 350 (want disjoint cover)")
    # Takes loud + nets + offers; Fired prints.
    chk(blob.count("**Took ") == 42,
        f"Took loud prints {blob.count('**Took ')} (want 42, R1 sect20 quiver print +1)")
    took_sids = sorted(sid for sid, v in sblob.items() if "**Took " in v)
    chk(took_sids == TAKE_SIDS, f"took sids {took_sids} (want 18 exact)")
    chk(blob.count("[Leave it.]") == 41,
        f"Leave nets {blob.count('[Leave it.]')} (want 41)")
    leave_sids = sorted(sid for sid, v in sblob.items() if "[Leave it.]" in v)
    chk(leave_sids == TAKE_SIDS, f"leave sids {leave_sids} (want 18 exact)")
    chk(blob.count("b14_offer_weapon(") == 6,
        "weapon offer calls drift (want 6 total)")
    for sid, cnt in sorted(WEAPON_OFFERS.items()):
        chk(sblob.get(sid, "").count("b14_offer_weapon(") == cnt,
            f"sect{sid} weapon offers drift (want {cnt})")
    chk(blob.count("**Fired 1 Arrow.") == 9,
        f"Fired-arrow loud prints {blob.count('**Fired 1 Arrow.')} (want 9)")
    # P10 consumes preserved.
    k223 = tables.get(223, "")
    chk("~ b14_has_lantern = 0" in k223 and "~ b14_has_torch = 0" in k223
        and "~ b14_has_tinderbox = 0" not in k223,
        "sect223 Lantern-else-Torch erase drift (Tinderbox retained)")
    chk("~ b14_dose_oede = b14_dose_oede - 1" in tables.get(306, ""),
        "sect306 Oede consume missing")
    chk("b14_has_brass_key = 0" not in tables.get(141, ""),
        "sect141 Brass Key erase invented")
    chk("b14_has_statuette_zagarna = 0" not in tables.get(336, "")
        and "b14_has_statuette_slutar = 0" not in tables.get(336, ""),
        "sect336 statuette erase invented")
    for sid in (9, 165, 342):
        chk("~ gold = 0" in tables.get(sid, "")
            and "b14_lose_one_pack_item()" in tables.get(sid, ""),
            f"sect{sid} gold-erase/lose-one missing")
    chk("b14_lose_one_pack_item()" in tables.get(112, ""),
        "sect112 lose-one missing")
    chk(not any("b14_has_silver_bow = 0" in k for k in tables.values()),
        "silver Bow clear found in a section knot (want plain-Bow-only 102/199)")
    for sid in (102, 199):
        k = tables.get(sid, "")
        chk("~ b14_has_bow = 0" in k and ("had%d =" % sid) in k
            and "b14_has_quiver = 0" not in k,
            f"sect{sid} plain-Bow had-guarded loss / quiver-retained drift")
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
    _reset = rules[rules.index("=== function b14_wiz_reset() ==="):]
    chk("~ pack_cap = 10" in _reset[:200],
        "wiz_reset pack_cap=10 not at reset head (want before any offer)")
    _vet = rules[rules.index("=== veteran_character ==="):rules.index("- (vet_cs)")]
    chk("~ b14_wiz_reset()" in _vet[:80]
        and 0 <= _vet.find("~ b14_wiz_reset()") < _vet.find("-> vet_cs"),
        "veteran_character does not wiz_reset before offers (want reset first)")
    _new = rules[rules.index("=== new_character_new ==="):]
    _new_head = _new[:_new.index("- (stats_stage)")]
    chk("~ b14_wiz_reset()" in _new_head
        and 0 <= _new_head.find("~ b14_wiz_reset()") < _new_head.find("-> stats_stage"),
        "new_character_new does not wiz_reset before offers (want reset first)")
    # Wizard quota guards + bounds: exact regex machine counts in rules.
    for pat, want in ((r"LIST_COUNT\(grand_master\) >= 4", 1),
                      (r"LIST_COUNT\(grand_master\) >= 5", 2),
                      (r"LIST_COUNT\(b14_gwm\) >= 2", 1),
                      (r"LIST_COUNT\(b14_gwm\) >= 3", 1),
                      (r"kit_picks >= 5", 1),
                      (r"5 - kit_picks", 1),
                      (r"4 - LIST_COUNT\(grand_master\)", 1),
                      (r"5 - LIST_COUNT\(grand_master\)", 1),
                      (r"2 - LIST_COUNT\(b14_gwm\)", 1),
                      (r"3 - LIST_COUNT\(b14_gwm\)", 1)):
        chk(len(re.findall(pat, rules)) == want,
            f"rules quota regex {pat} != {want}")
    chk(rules.count("(26-35)") == 1 and rules.count("(32-41)") == 1,
        "Veteran bounds prints drift (want (26-35)/(32-41) x1 each)")
    chk(len(re.findall(r"~ lw_cs = 26", rules)) == 5
        and len(re.findall(r"~ lw_end_max = 32", rules)) == 5,
        "Veteran stepper floor assignments drift (want lw_cs=26 x5, endmax=32 x5)")
    _gfn = rules[rules.index("=== function b14_is_guardian() ==="):]
    chk("LIST_COUNT(grand_master) >= 5" in _gfn[:200],
        "b14_is_guardian count>=5 definition drift")
    arrows6 = [m.start() for m in re.finditer(r"~ b14_arrows = 6", rules)]
    chk(len(arrows6) == 2, "rules wizard arrows=6 grants !=2")
    for pos in arrows6:
        seg = rules[max(0, pos - 60):pos]
        chk("~ b14_has_quiver = 1" in seg,
            "rules arrows=6 grant without quiver set (want arrows=>quiver)")
    # Media: 38 placements exact map + 36 distinct PNGs + cover.
    img_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                img_hits.setdefault(sid, []).append(s.split(":", 1)[1].strip())
    want_img = {sid: [fn] for sid, fn in MEDIA_MAP.items()}
    chk(img_hits == want_img, "IMAGE placements drift (want 38 exact map)")
    chk(sum(len(v) for v in img_hits.values()) == 38,
        "IMAGE placement total !=38")
    uniq_png = sorted({fn for v in img_hits.values() for fn in v})
    chk(len(uniq_png) == 36, f"distinct inline PNGs {len(uniq_png)} (want 36)")
    for fn in uniq_png:
        png = FULL / fn
        chk(png.exists() and png.stat().st_size > 0,
            f"inline PNG missing/empty in build/full: {fn}")
    cover = FULL / "cover.jpg"
    chk(cover.exists() and jpeg_dims(cover) == (480, 800)
        and cover.stat().st_size >= 50000,
        "cover.jpg drift (want present 480x800)")
    chk(not any(ln.strip().startswith("# IMAGE: map")
                for txt in tables.values() for ln in txt.splitlines()),
        "map IMAGE found (want 0 skipped v1)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p11: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    print("p11: knots350 diverts543 terminals14 death13 victory350 orphans[1] riddle-extra4")
    print("p11: combat plain33 temp3 win5 thresh0 capped0 =41; RNT silent42(auto5+hand37) loud5 loudchoice1 =48")
    print("p11: danger2 ungated gated->death0; notice239 3-item gate+warning exact")
    print(f"p11: gates87 GM54(bow-conj2+elect6+fn13) bowpure14 END6 Somm5 possession8; "
          f"per-disc-occ56; fully-gated[11,69,108,150]; retained-gated0")
    print("p11: bow53 partition14/9/1/16/13 legs16 shots9+fn13 cap6; meals20(6+1+2+11) curing309 healpost41 xor350")
    print("p11: took42prints/18sids leave41/18sids weapon-offers6 fired9; pack_cap toolkit8 rules10x2")
    print("p11: wizard quotas New4/2/5 Vet5/3 bounds(26-35)/(32-41) guardian>=5; media38/36distinct cover480x800")
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
