#!/usr/bin/env python3
"""P4 danger + bow-strict + media44 for Book 22 (idempotent).

One file, sectioned passes (B21 P4 method + B20 small-insert method,
re-derived for B22 numbers from B22 source + post-P3 generated graph):
bow explicit ops, danger suffix pass, small media inserts, then
combined fail-loud audits. Section numbers, stat numbers and Ink code
templates only. Match patterns avoid body prose (choice lines +
divert targets + markers; danger labels are regex-captured).

Danger (B21 P4 code-state method, post-P3 generated graph):
- Terminals 10 verified: 9 pure death (game_over only, 0 choices,
  0 sect diverts) [9,27,44,158,162,236,303,316,321] + sect350
  victory (-> END only). No paged-death terminal in B22.
- Danger 5 legs/5 knots at P4 stage (ungated choice -> death
  terminal): sect2->303 + sect107->158 (incorrect/cannot-answer
  legs; correct-answer siblings ->80/120 code-ungated) + sect133
  ->236 (Do-not leg; Deliverance sibling ->46 code-ungated at P4,
  P5 audit) + sect163->316 (bribe leg; sibling ->136 open) +
  sect292->27 (halt leg; sibling ->129 open) -> danger coded with
  the generic (Danger!) suffix. Notice 0 coded: every danger knot
  fails the notice test (no live sibling is code-gated at P4).
  Direct ->game_over choice legs 0.
- Closure (full-graph scan): the 9 death terminals only, extra 0.
  0 all-choice-to-death knots, 0 self-loop/2-cycle traps into the
  death set. All-choice-gated knots 0 at P4.
- Skips: gated-coded choice legs -> death 0 + forced non-choice
  branches to death x4 (55/44, 63/162, 129/9, 248/321 -- RNT bands)
  + forced branch to victory 350 x1 (15/350).

Media (B20 P4 insert method, B22 census):
- 44 maintext <figure> placements = 20 large illN + 24 small + 0
  sect-png specials; 32 distinct inline PNGs (20 ill + small1-12).
  Large ills already via draft, verified 1:1 fail-loud (ill1-20 ->
  sect 15/35/43/51/74/102/111/126/154/174/189/217/225/243/259/282/
  291/299/306/340; placement + PNG present + source byte-identity
  20/20; calibration source-K == Ink prose-before-IMAGE 20/20).
- Small: 24 placements/12 unique (small1 x5, small10 x3, small4/
  small5/small6/small7/small11/small12 x2, small2/small3/small8/
  small9 x1; all small1-12 present) inserted at figure position
  (para-count K == source maintext <p>-before-<figure>) + PNG copy
  to build/full; exact sect/file/K list is INSERT_MAP below.
  Source PNG inventory 72 files; frontmatter PNGs (equipmnt/ac/
  discipline icons etc.) have 0 sect placements -> display-only,
  NOT copied and NOT packed (no IMAGE warrant).
- illstrat.htm: Primary 20 sect hrefs = large sects in ill order
  (exact); Secondary 12 sect hrefs = one representative placement
  per distinct small file (1/small1, 7/small5, 16/small4, 25/
  small11, 52/small6, 61/small3, 84/small8, 110/small2, 119/small7,
  170/small9, 188/small10, 236/small12), each verified against the
  per-section figure scan (32 hrefs = 32 distinct images).
- Cover: draft EPUB cover-fit 480x800 in build/full; packaging is
  NOT pipeline (shared package_media --check only, at P4 as in
  B21; with-media build deferred to P6).

Bow (B21 P4 method re-derived for B22 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver/shaft/shafts scan:
  46 sects maintext == full-text (diff 0), disjoint partition
  asserted: FIRE_SOURCE 9 [43,46,87,140,150,230,267,322,349]
  (possess a Bow + wish to use it -> 274/343/343/247/233/165/306/
  274/74) + ERASE_TARGET 7 [74,165,233,247,274,306,343] (release
  knots narrating the player's loosed arrow(s); 274 also carries
  the P2-coded GWM-Bow RNT +5 mod -- spend paid at release, before
  the roll, no double-count; 247 looses TWO arrows, spend-2 coded
  at P2 and held here) + RESULT 2 [106,317] (RNT outcomes of the
  274 release; spend paid at 274, reload results fire no second
  arrow; 106 also carries the P2 Bow-cleaved delete) + SHOP 1 [156]
  (Bow/6-Arrows buys in Nobles, P2-coded, held) + TAKE 1 [152]
  (armoury Bow take, P2-coded, held) + CONFISC_RETURN 1 [308]
  (sect20 total-confiscation restore, P2-coded, held) + FP 25
  (enemy arrows/bows, ship-bow/bow-rail prose, sect219 shoulder-
  Bow stance with no shot fired).
- Pure fire legs gated strict x9, generic labels relabelled
  [Fire your Bow.] x9, 0 diverts changed: BOW gate
  {b22_bow_held() == 1 and b22_has_quiver == 1 and b22_arrows >= 1}
  x9 (equipmnt rule "must possess a Quiver and at least one Arrow;
  each use erases an Arrow"). No confiscated term (B22 delta vs
  B21): B22 confiscation is the P2 flag-only asterisk model
  (gear/all/weapons flags; bow VARs are never deleted there and
  the B21-clone b22_bow_confiscated VAR is never set), and no
  fire source is graph-reachable while any of those flags is set
  (return sects intervene) -- asserted below; the sect106 cleaved-
  Bow delete still fails the gate closed via b22_has_bow=0.
  Sects150/267 upgraded here from their P2 possession-only
  {b22_bow_held() == 1} gates to the strict form. >=3 forms x0;
  >=2 x2 (R1: sect140 BOW2 firing gate -- dest sect247 looses TWO
  arrows, B19/B20 two-arrow precedent -- plus the held sect247
  spend-2 block; at arrows==1 the sect140 leg is now hidden and the
  open fallback ->60 remains, instead of a spend-0 "No Arrows" lie).
  Open fallbacks kept ungated (43/322->245, 46/87->255,
  140->60, 150->105, 230->181, 267->276, 349->224).
  Discipline siblings stay as coded at P4 (sect230 MagiMagic/
  KaiAlchemy legs code-open = P5 audit; sect267 KaiAlchemy/
  Elementalism legs P2-gated, held).
- Entry erases 0-safe loud b22_use_arrow ("Fired 1 Arrow.
  Arrows: {n}."; blocked else-print "Arrow not fired...") x6 new
  at the release knots (274 before its RNT roll, 343/165/306
  before their diverts, 233/74 before their combat calls -- bow
  spend only, combat names/stats/args untouched, P5-owned) +
  sect247 spend-2 P2-held guarded decrement (asserted, not
  re-coded, no double-spend). Inbound asserted: 274[43,322]
  343[46,87] 247[140] 233[150] 165[230] 306[267] 74[349]
  106[274] 317[274]. GWM-Bow knot call sites exactly 1 (sect274,
  P2-coded, held). Silver Bow inert parity (0 grants in rules;
  VAR x1; bow_held silver term present; weapons_total/wiz_total
  identical formula x2; [Bow (RNT +5)] picker labels x2 New+
  Veteran builders; quiver+arrows=6 wizard grants paired x2).
  Shop sect156 arrow buy records the Quiver if not held (P2,
  B21-R1 form), so the equipmnt quiver term never refuses a
  bow+arrows shooter who bought arrows; asserted below.
- Sect222 B21-clone finding: the clone expected a sect222 bow-
  RESULT divert ->274 (B21 sect222 narrates a missed arrow).
  B22 sect222 is the Citadel Gaolers combat (no bow-word hit, no
  274 divert) -> the clone op/assert is dropped, not coded; the
  B22 result pair is 106/317 from sect274. Asserted below.

Idempotent: bow explicit ops skip knots containing `// P4:`;
danger pass skips legs already carrying (Danger!); media insert
pass skips knots containing the IMAGE line. Fails loudly (exit 1)
if any expected pattern is missing or any census drifts. Stage-
local note (B19/B20/B21 semantics): the danger/all-gated censuses
describe the P4-stage code state (pre-P5 gates); rerun at the P4
stage. TODO held at P4: immunity7 / temp-mods6 = 13 (P5-owned,
asserted exact-or-cleared per B22 P3 form).
"""
import filecmp
import json
import os
import re
import shutil
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re)

HERE = Path(__file__).resolve().parent
BOOK22 = HERE.parent
FULL = BOOK22 / "build" / "full"
CHUNKS = book_paths(BOOK22).chunks
RULES = BOOK22 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# Bespoke danger map: sid -> death divert target(s).
# 5 legs/5 knots (incorrect-answer legs sects2/107, Do-not sect133,
# bribe sect163, halt sect292; live siblings code-ungated at P4 --
# fails the notice single-gated-sibling test, passes danger).
DANGER_MAP = {2: 303, 107: 158, 133: 236, 163: 316, 292: 27}

# Live sibling divert(s) per danger knot (kept code-open at P4;
# sect133's Deliverance sibling is the P5 audit leg).
DANGER_SIBLINGS = {2: [80], 107: [120], 133: [46], 163: [136],
                   292: [129]}

# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [9, 27, 44, 158, 162, 236, 303, 316, 321]
# Paged death terminals: none in B22 (asserted empty).
PAGED_DEATH_TERMS = []
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate): none in B22.
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice RNT branches (4) to death terminals (skipped,
# unmarked); forced branch to victory 350 x1 (skipped, unmarked).
FORCED_DEATH = [(55, 44), (63, 162), (129, 9), (248, 321)]
FORCED_VICTORY = [(15, 350)]

# Notice legs: none coded (all 5 danger knots checked and skipped
# -> danger; no sibling is code-gated at P4).
NOTICE_MAP = {}
NOTICE_TEXT = ""

# Direct ->game_over choice legs: none exist in B22 (census 0).
DIRECT_GAMEOVER_CHOICES = []

# All-choice-gated knots at P4: none (every fire source keeps an
# open fallback; danger knots keep ungated siblings).
ALL_GATED_KNOTS = []

# ---------------------------------------------------------------- bow
# Strict gate (equipmnt quiver+arrow rule; no confiscated term in
# B22 -- see docstring).
BOW_GATE = ("{b22_bow_held() == 1 and b22_has_quiver == 1 and "
            "b22_arrows >= 1}")
BOW2_GATE = ("{b22_bow_held() == 1 and b22_has_quiver == 1 and "
             "b22_arrows >= 2}")

# Bow census (raw word-boundary scan incl. shaft = 46 sects;
# disjoint, union asserted).
BOW46 = [9, 26, 27, 43, 44, 46, 62, 63, 74, 85, 87, 106, 134, 140,
         145, 150, 152, 155, 156, 162, 165, 183, 188, 193, 219, 230,
         233, 239, 240, 246, 247, 256, 267, 274, 276, 287, 295, 297,
         306, 308, 311, 317, 322, 336, 343, 349]
FIRE_SOURCE = [43, 46, 87, 140, 150, 230, 267, 322, 349]
ERASE_TARGET = [74, 165, 233, 247, 274, 306, 343]
ERASE_NEW = [74, 165, 233, 274, 306, 343]
RESULT_SECTS = [106, 317]
SHOP_SECTS = [156]
TAKE_SECTS = [152]
CONFISC_SECTS = [308]
FP_SECTS = [9, 26, 27, 44, 62, 63, 85, 134, 145, 155, 162, 183, 188,
            193, 219, 239, 240, 246, 256, 276, 287, 295, 297, 311, 336]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(43, 274), (46, 343), (87, 343), (140, 247), (150, 233),
             (230, 165), (267, 306), (322, 274), (349, 74)]

# Pre-P4 fire-leg lines (exact; sects150/267 carry the P2
# possession-only gate, the rest are ungated).
FIRE_OLD = {
    43: "+ [Use it.] **Use it.** -> sect274",
    46: ("+ [Use it to return fire at the sniper in the tree.] "
         "**Use it to return fire at the sniper in the tree.** "
         "-> sect343"),
    87: ("+ [Use it to return fire at the sniper in the tree.] "
         "**Use it to return fire at the sniper in the tree.** "
         "-> sect343"),
    140: "+ [Use it.] **Use it.** -> sect247",
    150: "+ {b22_bow_held() == 1} [Use it.] **Use it.** -> sect233",
    230: "+ [Use it.] **Use it.** -> sect165",
    267: "+ {b22_bow_held() == 1} [Use it.] **Use it.** -> sect306",
    322: "+ [Use it.] **Use it.** -> sect274",
    349: "+ [Use it.] **Use it.** -> sect74",
}

# P2-coded GWM-Bow RNT release knot (sole GWM-Bow sect in B22).
GWM_BOW_SECTS = [274]

# Sole inbound sets for release / result knots.
EXPECTED_INBOUND = {
    274: [43, 322], 343: [46, 87], 247: [140], 233: [150],
    165: [230], 306: [267], 74: [349], 106: [274], 317: [274],
}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {43: 245, 46: 255, 87: 255, 140: 60, 150: 105,
             230: 181, 267: 276, 322: 245, 349: 224}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 15, 2: 35, 3: 43, 4: 51, 5: 74, 6: 102, 7: 111, 8: 126,
    9: 154, 10: 174, 11: 189, 12: 217, 13: 225, 14: 243, 15: 259,
    16: 282, 17: 291, 18: 299, 19: 306, 20: 340,
}

# Insert figures: sid -> (file, K, kind); K = source maintext <p>
# count before the <figure>. 24 small placements / 12 distinct.
INSERT_MAP = {
    1: ("small1.png", 1, "small"),
    7: ("small5.png", 2, "small"),
    16: ("small4.png", 1, "small"),
    22: ("small5.png", 1, "small"),
    25: ("small11.png", 2, "small"),
    52: ("small6.png", 3, "small"),
    61: ("small3.png", 1, "small"),
    84: ("small8.png", 1, "small"),
    110: ("small2.png", 1, "small"),
    119: ("small7.png", 5, "small"),
    147: ("small11.png", 2, "small"),
    152: ("small6.png", 2, "small"),
    163: ("small1.png", 1, "small"),
    167: ("small1.png", 1, "small"),
    170: ("small9.png", 2, "small"),
    171: ("small7.png", 2, "small"),
    172: ("small1.png", 1, "small"),
    188: ("small10.png", 1, "small"),
    195: ("small4.png", 2, "small"),
    214: ("small1.png", 2, "small"),
    236: ("small12.png", 1, "small"),
    255: ("small12.png", 1, "small"),
    287: ("small10.png", 2, "small"),
    295: ("small10.png", 2, "small"),
}

# illstrat secondary representatives: sect -> small file (12 distinct,
# in illstrat href order = sorted sect order).
ILLSTRAT_REP = {1: "small1.png", 7: "small5.png", 16: "small4.png",
                25: "small11.png", 52: "small6.png", 61: "small3.png",
                84: "small8.png", 110: "small2.png", 119: "small7.png",
                170: "small9.png", 188: "small10.png",
                236: "small12.png"}


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b22_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b22_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow/Quiver/Arrows). Arrows: {b22_arrows}.**\n"
            + "}\n")


# P2 anchor line at the GWM-Bow RNT release knot (idempotence anchor,
# asserted retained post-P4).
P2_ANCHOR_274 = ("// P2: RNT band coded (Grand Weaponmastery with "
                 "Bow +5)\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess a Bow + wish to use it) -> strict gate
    # + Fire your Bow. label. Sects150/267 upgraded from the P2
    # possession-only gate; the rest gated from ungated.
    fire_notes = {
        43: ("gated from ungated Use-it to held+quiver+arrow; "
             "fallback sect245 open"),
        46: ("gated from ungated Use-it to held+quiver+arrow; "
             "fallback sect255 open"),
        87: ("gated from ungated Use-it to held+quiver+arrow; "
             "fallback sect255 open"),
        140: ("gated from ungated Use-it to held+quiver+arrow; "
              "R1: BOW2 held+quiver+2arrows (dest sect247 looses two "
              "arrows); fallback sect60 open"),
        150: ("upgraded from P2 possession-only bow_held gate to "
              "held+quiver+arrow; fallback sect105 open"),
        230: ("gated from ungated Use-it to held+quiver+arrow; "
              "fallback sect181 open; skill legs sects47/313 open "
              "(P5 audit)"),
        267: ("upgraded from P2 possession-only bow_held gate to "
              "held+quiver+arrow; fallback sect276 open; skill "
              "legs sects240/62 P2-gated held"),
        322: ("gated from ungated Use-it to held+quiver+arrow; "
              "fallback sect245 open"),
        349: ("gated from ungated Use-it to held+quiver+arrow; "
              "fallback sect224 open"),
    }
    for sid, tgt in FIRE_LEGS:
        gate = BOW2_GATE if sid == 140 else BOW_GATE
        new = ("// P4: Bow strict held+quiver+arrow (%s)\n"
               % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (gate, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
    # Entry erases at the release knots (before RNT roll / divert /
    # combat call). One arrow per narrative shot except sect247
    # (two arrows, P2-coded spend-2 held here, no new erase).
    add(274, ("str", P2_ANCHOR_274,
              erase_block(274, "43/322 fire inbound; GWM-Bow RNT "
                               "release; before RNT roll")
              + P2_ANCHOR_274))
    add(343, ("str", "-> sect51\n",
              erase_block(343, "46/87 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect51\n"))
    add(165, ("str", "-> sect219\n",
              erase_block(165, "sole 230 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect219\n"))
    add(306, ("str", "-> sect85\n",
              erase_block(306, "sole 267 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect85\n"))
    add(233, ("str", "-> combat(\"Looters\", 34, 29, 0, 0, 0) ->\n",
              erase_block(233, "sole 150 fire inbound; single-shot "
                               "narrative; before combat call "
                               "(bow spend only, combat args held)")
              + "-> combat(\"Looters\", 34, 29, 0, 0, 0) ->\n"))
    add(74, ("str", "-> combat(\"Tzoog\", 48, 32, 0, 0, 1) ->\n",
             erase_block(74, "sole 349 fire inbound; single-shot "
                             "narrative; before combat call "
                             "(bow spend only, combat args held)")
             + "-> combat(\"Tzoog\", 48, 32, 0, 0, 1) ->\n"))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B21 shape)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, tgt_raw in sorted(DANGER_MAP.items()):
            tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
            if sid not in knots:
                continue
            knot = knots[sid]
            _all = True
            for _t in tgts:
                if not re.search(r"\+.*\(Danger!\).*-> sect%d" % _t, knot):
                    _all = False
                    break
            if _all:
                skipped.append(sid)
                continue
            ok = True
            for tgt in tgts:
                if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, knot):
                    continue
                pat = danger_choice_re(tgt, indented=True)
                m = pat.search(knot)
                if not m:
                    errors.append(f"sect{sid} missing choice ->sect{tgt}")
                    ok = False
                    break
                prefix, lab1 = m.group(1), m.group(2)
                new_label = add_danger(lab1)
                if len(new_label) > 85:
                    errors.append(f"sect{sid} danger label exceeds 85")
                    ok = False
                    break
                marker_line = f"// P4: danger suffix (->sect{tgt} death)\n"
                old_line = m.group(0)
                new_line = danger_choice_line(prefix, new_label, tgt)
                knot = knot.replace(old_line, marker_line + new_line, 1)
            if not ok:
                continue
            knots[sid] = knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def _sect_divs(knot):
    divs = []
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("//"):
            continue
        divs += [int(m.group(1)) for m in re.finditer(r"->\s*sect(\d+)", s)]
    return divs


# ---------------------------------------------------------------- media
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
        seglen = struct.unpack_from(">H", data, i + 2)[0]
        if seglen < 2:
            return None
        i += 2 + seglen
    return None


def source_dir():
    """Materials subdir holding sect*.htm + PNGs (B20 P4 pattern)."""
    cfg = json.loads((BOOK22 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def source_figure_k(src_dir, sect, fname):
    """K = maintext <p> count before <figure> referencing fname (None if absent)."""
    p = src_dir / f"sect{sect}.htm"
    if not p.exists():
        return None
    txt = p.read_text(encoding="utf-8", errors="replace")
    mt = txt.find("maintext")
    base = mt if mt >= 0 else 0
    for fm in re.finditer(r"<figure[^>]*>(.*?)</figure>", txt, re.S | re.I):
        if fname in fm.group(1):
            return len(re.findall(r"<p\b", txt[base:fm.start()], re.I))
    return None


def source_census(src_dir):
    """{file: [(sect, K)]} over all sect*.htm figures (prose-free)."""
    census = {}
    sect_files = []
    for q in src_dir.glob("sect*.htm"):
        m = re.fullmatch(r"sect(\d+)\.htm", q.name)
        if m:
            sect_files.append((int(m.group(1)), q))
    for sid, p in sorted(sect_files):
        txt = p.read_text(encoding="utf-8", errors="replace")
        mt = txt.find("maintext")
        base = mt if mt >= 0 else 0
        for fm in re.finditer(r"<figure[^>]*>(.*?)</figure>", txt, re.S | re.I):
            k = len(re.findall(r"<p\b", txt[base:fm.start()], re.I))
            for src in re.findall(r"<img[^>]+src=[\"']([^\"']+)[\"']",
                                  fm.group(1), re.I):
                fn = src.replace("\\", "/").rsplit("/", 1)[-1]
                census.setdefault(fn, []).append((sid, k))
    return census


def illstrat_sects(src_dir):
    """Ordered sect numbers linked from illstrat.htm ([] if index absent)."""
    p = src_dir / "illstrat.htm"
    if not p.exists():
        return []
    txt = p.read_text(encoding="utf-8", errors="replace")
    return [int(x) for x in re.findall(r"href=[\"']sect(\d+)\.htm[\"']", txt, re.I)]


def insert_pass(errors):
    """Insert small IMAGE at figure position (para-count) + copy PNGs."""
    src_dir = source_dir()
    uniq = sorted({fn for fn, _k, _kind in INSERT_MAP.values()})
    copied, missing = [], []
    for name in uniq:
        src = src_dir / name
        dst = FULL / name
        if not src.exists():
            alt = HERE.parents[1] / "Materials" / name
            if alt.exists():
                src = alt
            else:
                missing.append(name)
                continue
        try:
            if not dst.exists() or not filecmp.cmp(src, dst, shallow=False):
                shutil.copy2(src, dst)
            copied.append(name)
        except Exception as e:
            errors.append(f"insert copy {name} failed: {e}")
    if missing:
        errors.append(f"insert PNGs missing in {src_dir}: {missing}")

    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, (ins_file, k, kind) in sorted(INSERT_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if f"# IMAGE: {ins_file}" in knot:
                skipped.append(sid)
                continue
            lines = knot.splitlines(keepends=True)
            prose_idx = []
            for idx, ln in enumerate(lines):
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):
                    continue
                prose_idx.append(idx)
            if len(prose_idx) < k:
                errors.append(f"sect{sid} {kind} insert want {k} prose, got {len(prose_idx)}")
                continue
            insert_at = prose_idx[k - 1] + 1
            marker_line = f"// P4: {kind} illustration {ins_file} (figure position, reuse)\n"
            image_line = f"# IMAGE: {ins_file}\n"
            lines.insert(insert_at, marker_line + image_line)
            knots[sid] = "".join(lines)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped, copied


def prose_before_image(knot, fname):
    """Count non-code prose lines before the `fname` IMAGE line (None if absent)."""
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


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        if ("-> sect%d" % tgt) in ln and ln.strip().startswith("+"):
            return ln
    return ""


def main():
    errors = []
    # Phase A: explicit bow PATCHES (fire legs + entry erases).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 22 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes.
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: media inserts (small figures + PNG copies).
    s_patched, s_skipped, copied = insert_pass(errors)
    # Phase D: verifications (re-read after passes; media ill verify-only).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]

    death_set = set(DEATH_TERMS) | set(PAGED_DEATH_TERMS)

    # ---- danger/notice verify -------------------------------------------
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b22_bow_held" in ln or "b22_has_quiver" in ln
                       or "b22_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    # Notice: none coded in B22; every danger knot's live sibling(s)
    # must stay code-open (sect133's is the P5 audit leg), which is
    # why each leg is danger, not notice.
    for sid, sibs in sorted(DANGER_SIBLINGS.items()):
        for sib in sibs:
            ln = choice_line(tables.get(sid, ""), sib)
            if not ln:
                errors.append(f"sect{sid} sibling divert {sib} missing")
            elif ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} sibling {sib} gated (want code-open at P4; P5 audit)")
    for sid in DEATH_TERMS:
        k = tables.get(sid, "")
        if (not re.search(r"->\s*game_over", k)
                or re.search(r"->\s*sect\d+", k)
                or re.search(r"(?m)^\s*\+ ", k)):
            errors.append(f"sect{sid} pure-death terminal structure changed")
    k350 = tables.get(VICTORY_TERM, "")
    if (not re.search(r"->\s*END\b", k350)
            or re.search(r"->\s*game_over", k350)
            or re.search(r"->\s*sect\d+", k350)
            or re.search(r"(?m)^\s*\+ ", k350)):
        errors.append("sect350 victory terminal structure changed")
    for sid, k in tables.items():
        if sid in death_set or sid == VICTORY_TERM:
            continue
        if not _sect_divs(k):
            errors.append(f"sect{sid} unexpected no-divert knot (terminal census drift)")
    want_choice = {(sid, t) for sid, tr in DANGER_MAP.items()
                   for t in (tr if isinstance(tr, list) else [tr])}
    want_choice |= set(NOTICE_MAP.items())
    want_forced = set(FORCED_DEATH)
    want_forced_victory = set(FORCED_VICTORY)
    got_choice, got_forced, got_forced_victory = set(), set(), set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("//"):
                continue
            for m in re.finditer(r"->\s*sect(\d+)", s):
                t = int(m.group(1))
                if t in death_set:
                    if s.startswith("+ "):
                        got_choice.add((sid, t))
                        if re.match(r"\+\s*\{", s):
                            errors.append(f"sect{sid} gated choice leg ->sect{t} (census drift, P5-owned)")
                    else:
                        got_forced.add((sid, t))
                elif t == VICTORY_TERM and not s.startswith("+"):
                    got_forced_victory.add((sid, t))
    if got_choice != want_choice:
        errors.append(f"death choice-leg census drift: got {sorted(got_choice)} want {sorted(want_choice)}")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    if got_forced_victory != want_forced_victory:
        errors.append(f"forced victory-leg census drift: got {sorted(got_forced_victory)} want {sorted(want_forced_victory)}")
    # Direct ->game_over choice legs held (none in B22).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra 0 in B22).
    closure = set(death_set)
    changed = True
    while changed:
        changed = False
        for sid, k in tables.items():
            if sid in closure or sid == VICTORY_TERM:
                continue
            divs = _sect_divs(k)
            if divs and all(d in closure for d in divs):
                closure.add(sid)
                changed = True
    if closure != death_set | DEATH_CLOSURE_EXTRA:
        errors.append(f"death-only closure drift: got {sorted(closure)} want {sorted(death_set | DEATH_CLOSURE_EXTRA)}")
    for sid, k in tables.items():
        if sid in death_set or sid == VICTORY_TERM:
            continue
        ch_tgts = []
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ "):
                ch_tgts += [int(m.group(1)) for m in re.finditer(r"->\s*sect(\d+)", s)]
        if ch_tgts and all(t in death_set for t in ch_tgts):
            errors.append(f"sect{sid} all-choice-to-death knot (census drift)")
    # All-choice-gated knots == none at P4 stage.
    got_all_gated = []
    for sid, k in sorted(tables.items()):
        ch = [ln.strip() for ln in k.splitlines()
              if ln.strip().startswith("+") and "->" in ln]
        if ch and all(c.startswith("+ {") or c.startswith("+{") for c in ch):
            got_all_gated.append(sid)
    if got_all_gated != ALL_GATED_KNOTS:
        errors.append(f"all-choice-gated knots want {ALL_GATED_KNOTS} (P4 stage), got {got_all_gated} (census drift)")
    div_map = {sid: set(_sect_divs(k)) for sid, k in tables.items()}
    for sid, divs in div_map.items():
        if sid in death_set or sid == VICTORY_TERM:
            continue
        if divs and all(d in death_set or d == sid for d in divs) and sid in divs:
            errors.append(f"sect{sid} self-loop into death set (census drift)")
        for t in divs:
            if t in div_map and sid in div_map[t] and t != sid:
                both = divs | div_map[t]
                if both and all(d in death_set or d in (sid, t) for d in both):
                    errors.append(f"sect{sid}/sect{t} 2-cycle into death set (census drift)")
    expect_divs = {2: [80, 303], 107: [120, 158], 133: [46, 236],
                   163: [316, 136], 292: [129, 27],
                   43: [274, 245], 322: [274, 245]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
    for sid in list(DANGER_MAP) + list(NOTICE_MAP):
        txt = tables.get(sid, "")
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m and len(m.group(1)) > 85:
                    errors.append(f"sect{sid} label exceeds 85 (len {len(m.group(1))})")
    # Meal census cross-check (P2-coded, P3 print upgrades held).
    for sid in (4, 38, 93, 101, 102, 171, 205, 244):
        if "b22_require_meal" not in tables.get(sid, ""):
            errors.append(f"sect{sid} meal transaction missing (P2/P3 drift)")
    # Readability verify (P2 splits kept, no new splits, no over-long).
    long_knots = []
    for sid, txt in tables.items():
        lines = txt.splitlines()
        has_split = ('// P2: split long' in txt)
        if has_split:
            pages = []
            cur = 0
            for ln in lines:
                s = ln.strip()
                if s.startswith('+ [Continue'):
                    pages.append(cur)
                    cur = 0
                    continue
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '=', '**')):
                    continue
                cur += len(s) + 1
            pages.append(cur)
            chars = max(pages) if pages else 0
            wrapped = chars / 60.0
        else:
            chars = 0
            for ln in lines:
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '=', '**')):
                    continue
                chars += len(s) + 1
            wrapped = chars / 60.0
        if wrapped > 40:
            long_knots.append((sid, round(wrapped, 1)))
    if long_knots:
        errors.append(f"readability over-long (want none P4): {long_knots[:10]}")

    # ---- bow verify ------------------------------------------------------
    census = (FIRE_SOURCE + ERASE_TARGET + RESULT_SECTS + SHOP_SECTS
              + TAKE_SECTS + CONFISC_SECTS + FP_SECTS)
    if sorted(census) != BOW46 or len(census) != len(set(census)):
        errors.append("bow census partition != raw46 (bug)")
    for sid in BOW46:
        if sid not in tables:
            errors.append(f"sect{sid} bow-census knot missing")
    inbound = {}
    for sid, k in tables.items():
        for m in re.finditer(r"-> sect(\d+)", k):
            inbound.setdefault(int(m.group(1)), set()).add(sid)
    for tgt, want in sorted(EXPECTED_INBOUND.items()):
        if sorted(inbound.get(tgt, ())) != want:
            errors.append(f"sect{tgt} inbound want {want}, got {sorted(inbound.get(tgt, ())) }")
    for sid, tgt in FIRE_LEGS:
        ln = choice_line(tables.get(sid, ""), tgt)
        if not ln:
            errors.append(f"sect{sid} fire divert {tgt} missing (no-divert rule)")
            continue
        need_arrows = "b22_arrows >= 2" if sid == 140 else "b22_arrows >= 1"  # R1: sect140 BOW2 (dest sect247 spend-2)
        for need in ("b22_bow_held() == 1", "b22_has_quiver == 1",
                     need_arrows):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if ("b22_arrows >= 3" in ln
                or (sid != 140 and "b22_arrows >= 2" in ln)):
            errors.append(f"sect{sid} strict gate wrongly arrows>=2/3 (->sect{tgt})")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Ungated/possession-only fire legs must be gone at pure fire targets.
    for sid, tgt in FIRE_LEGS:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b22_bow_held" in ln or "b22_has_bow" in ln
              or "b22_has_quiver" in ln or "b22_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Discipline siblings held as coded at P4: sect230 skill legs
    # code-open (P5 audit), sect267 skill legs P2-gated held.
    for tgt in (47, 313):
        ln = choice_line(tables.get(230, ""), tgt)
        if not ln:
            errors.append(f"sect230 divert {tgt} missing (no-divert rule)")
        elif ln.strip().startswith("+ {"):
            errors.append(f"sect230 skill leg {tgt} gated (want code-open at P4; P5 audit)")
    ln240 = choice_line(tables.get(267, ""), 240)
    ln62 = choice_line(tables.get(267, ""), 62)
    if "KaiAlchemy" not in ln240:
        errors.append("sect267 KaiAlchemy leg 240 lost (P2 drift)")
    if "b22_has_elementalism == 1" not in ln62:
        errors.append("sect267 Elementalism leg 62 lost (P2 drift)")
    # No >=3 firing gates anywhere; >=2 = sect140 BOW2 gate (R1) + held sect247 block.
    n2 = sum(k.count("b22_arrows >= 2") for k in tables.values())
    n3 = sum(k.count("b22_arrows >= 3") for k in tables.values())
    if n2 != 2 or tables.get(247, "").count("b22_arrows >= 2") != 1 or tables.get(140, "").count("b22_arrows >= 2") != 1:
        errors.append(f"bow arrows>=2 want exactly x2 (sect140 BOW2 gate + sect247 held block), got x{n2}")
    if n3 != 0:
        errors.append(f"bow arrows>=3 want x0, got x{n3}")
    # Spend-1 targets (new): exactly 1 call, loud prints, temp name.
    for sid in ERASE_NEW:
        k = tables.get(sid, "")
        if k.count("b22_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow/Quiver/Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    # Spend-2 target sect247: P2-coded guarded decrement held (the
    # two-arrow narrative looses exactly 2; >=2 gate + direct -2).
    k247 = tables.get(247, "")
    if (k247.count("~ b22_arrows = b22_arrows - 2") != 1
            or "Arrows spent: 2. Arrows:" not in k247
            or "{ b22_arrows >= 2:" not in k247
            or "b22_use_arrow()" in k247):
        errors.append("sect247 spend-2 want P2-held guarded decrement x1 (no double-spend recode)")
    for sid in (FIRE_SOURCE + RESULT_SECTS + SHOP_SECTS + TAKE_SECTS
                + CONFISC_SECTS + FP_SECTS):
        if "b22_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (non-release knot)")
    # Erase positions: before RNT roll / divert / combat call.
    k274 = tables.get(274, "")
    if not (0 <= k274.find("fired274 =") < k274.find("~ temp roll274 = roll_rnt()")):
        errors.append("sect274 arrow erase not before RNT roll")
    if P2_ANCHOR_274.strip() not in k274:
        errors.append("sect274 P2 anchor line missing (p2 idempotence anchor)")
    for sid, marker in ((343, "-> sect51"), (165, "-> sect219"),
                        (306, "-> sect85")):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find(marker)):
            errors.append(f"sect{sid} arrow erase not before divert {marker}")
    for sid in (233, 74):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find("-> combat(")):
            errors.append(f"sect{sid} arrow erase not before combat call")
    # Exactly 1 GWM-Bow RNT sect in B22 (P2-coded +5 at sect274;
    # the release spend above is paid before the modded roll).
    n_gwm_knots = sum(k.count("b22_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 1:
        errors.append(f"GWM-Bow knot call sites want exactly 1, got {n_gwm_knots}")
    if tables.get(274, "").count("b22_gwm_bow()") != 1:
        errors.append("sect274 GWM-Bow call want exactly 1 (P2 drift)")
    # Result diverts preserved (no-divert rule); sect222 clone finding.
    if "-> sect106" not in k274 or "-> sect317" not in k274:
        errors.append("sect274 result diverts 106/317 missing (no-divert rule)")
    if "~ b22_has_bow = 0" not in tables.get(106, ""):
        errors.append("sect106 Bow-cleaved delete lost (P2 drift)")
    for tgt in (75, 142):
        if f"-> sect{tgt}" not in tables.get(317, ""):
            errors.append(f"sect317 result divert {tgt} missing (no-divert rule)")
    k222 = tables.get(222, "")
    if ("-> sect274" in k222 or "b22_use_arrow" in k222
            or "-> combat(" not in k222 or "-> sect187" not in k222):
        errors.append("sect222 Gaolers combat shape drift (B22: combat ->187, no bow result ->274; B21-clone op dropped)")
    # Confiscation held (P2-coded flag model; bow VARs never deleted
    # by the flags, returns clear them). No fire source is reachable
    # while a flag is set (returns intervene) -- see docstring.
    if "~ b22_all_confiscated = 1" not in tables.get(20, ""):
        errors.append("sect20 total-confiscation set lost (P2 drift)")
    if ("{ b22_all_confiscated == 1:" not in tables.get(308, "")
            or "~ b22_all_confiscated = 0" not in tables.get(308, "")):
        errors.append("sect308 confiscation restore lost (P2 drift)")
    for sid in (52, 148, 210, 228, 345):
        if tables.get(sid, "").count("~ b22_gear_confiscated = 1") != 1:
            errors.append(f"sect{sid} gear-confiscation set want x1 (P2 drift)")
    for sid in (45, 81, 187, 234, 302):
        if tables.get(sid, "").count("~ b22_gear_confiscated = 0") != 1:
            errors.append(f"sect{sid} gear-confiscation return want x1 (P2 drift)")
    # Armoury Bow take + shop Bow/Arrows held (P2-coded sects152/156;
    # arrow buy records the Quiver if not held, B21-R1 form).
    if ("{ b22_has_bow == 0 and b22_weapons_total() < 2 }" not in tables.get(152, "")
            or "~ b22_has_bow = 1" not in tables.get(152, "")):
        errors.append("sect152 armoury Bow take lost (P2 drift)")
    if "~ b22_has_bow = 1" not in tables.get(156, ""):
        errors.append("sect156 buy-Bow take lost (P2 drift)")
    if "~ b22_arrows = 6" not in tables.get(156, ""):
        errors.append("sect156 buy-6-Arrows take lost (P2 drift)")
    _k156 = tables.get(156, "")
    if _k156.count("~ b22_has_quiver = 1") != 1 or _k156.count("{ b22_has_quiver == 0:") != 1:
        errors.append("sect156 arrow-buy Quiver grant want guarded x1 (P2, B21-R1 form)")
    # Silver Bow inert parity + wizard sync (rules-side, P3; verified
    # here, no rules change). Both New and Veteran builders grant bow
    # state, hence the x2 picker/quiver counts (P3 delta vs B21 x1).
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b22_bow_held() ===")
    hb_end = rules.find("=== function b22_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b22_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b22_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b22_has_bow + b22_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b22_has_silver_bow = 0") != 1:
        errors.append("rules.ink b22_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("~ b22_has_silver_bow = 1") != 0:
        errors.append("rules.ink Silver Bow grants want 0 (inert parity, neither wizard path)")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 (New+Veteran GWM pickers, P3)")
    if rules.count("~ b22_arrows = 6") != 2 or rules.count("~ b22_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (New kit + Veteran quiver, P3)")
    if rules.count("function b22_gwm_bow") != 1:
        errors.append("rules.ink b22_gwm_bow helper want x1 (1 knot call site)")
    if rules.count("~ b22_bow_confiscated = 1") != 0:
        errors.append("rules.ink b22_bow_confiscated setter want 0 (inert clone VAR in B22; flag model is gear/all/weapons)")
    n_silver_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_silver_choices += 1
    if n_silver_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_silver_choices}")
    # No bow-gated leg targets a death terminal.
    for _sid, tgt in FIRE_LEGS:
        if tgt in death_set:
            errors.append(f"sect{_sid} bow-gated leg targets death sect{tgt} (P5 conflict)")
    # Label audit for touched bow sids (<=85, no sect numbers, distinct).
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append(f"sect{sid} label has sect digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")

    # ---- media verify ----------------------------------------------------
    src_dir = source_dir()
    census_src = source_census(src_dir)
    want_census = {}
    for n, sid in sorted(LARGE_MAP.items()):
        want_census.setdefault(f"ill{n}.png", []).append(
            (sid, source_figure_k(src_dir, sid, f"ill{n}.png")))
    for sid, (fn, k, _kind) in sorted(INSERT_MAP.items()):
        want_census.setdefault(fn, []).append((sid, k))
    total_census = sum(len(v) for v in census_src.values())
    if census_src != want_census:
        mism = sorted(set(census_src) | set(want_census))
        mism = [fn for fn in mism if census_src.get(fn) != want_census.get(fn)]
        errors.append(f"source census mismatch for {mism}: "
                      f"got { {fn: census_src.get(fn) for fn in mism} } "
                      f"want { {fn: want_census.get(fn) for fn in mism} } "
                      f"total={total_census}")
    if total_census != 44:
        errors.append(f"source census total want 44 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B22 census), got {sectpng}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + sorted(ILLSTRAT_REP))
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
    # Secondary representatives cover each distinct small file once.
    rep_files = sorted(ILLSTRAT_REP.values())
    want_small_uniq = sorted({fn for fn, _k, kind in INSERT_MAP.values()
                              if kind == "small"})
    if rep_files != want_small_uniq:
        errors.append(f"illstrat secondary reps want {want_small_uniq}, got {rep_files}")
    for sid, fn in sorted(ILLSTRAT_REP.items()):
        if (sid, INSERT_MAP[sid][1]) not in census_src.get(fn, []):
            errors.append(f"illstrat representative sect{sid}/{fn} not in source census")
    ill_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: ill"):
                ill_hits.setdefault(s.split(":", 1)[1].strip(), []).append(sid)
    want_ill = {f"ill{n}.png": [sid] for n, sid in LARGE_MAP.items()}
    if ill_hits != want_ill:
        mism = sorted(n for n in set(ill_hits) | set(want_ill)
                      if ill_hits.get(n) != want_ill.get(n))
        errors.append(f"large ill 1:1 map mismatch for {mism}: "
                      f"got { {n: ill_hits.get(n) for n in mism} } "
                      f"want { {n: want_ill.get(n) for n in mism} }")
    for n in range(1, 21):
        png = FULL / f"ill{n}.png"
        if not png.exists() or png.stat().st_size == 0:
            errors.append(f"large ill PNG missing/empty in build/full: ill{n}.png")
        else:
            src_png = src_dir / f"ill{n}.png"
            if not src_png.exists():
                errors.append(f"large ill source PNG missing: ill{n}.png")
            elif not filecmp.cmp(src_png, png, shallow=False):
                errors.append(f"large ill PNG byte-identity mismatch: ill{n}.png")
    calib_ok = 0
    for n, sid in sorted(LARGE_MAP.items()):
        if sid not in tables:
            continue
        src_k = source_figure_k(src_dir, sid, f"ill{n}.png")
        got_k = prose_before_image(tables[sid], f"ill{n}.png")
        if src_k is None or got_k != src_k:
            errors.append(f"sect{sid} ill{n}.png calibration want srcK={src_k}, got {got_k}")
        else:
            calib_ok += 1
    for sid, (ins_file, k, _kind) in sorted(INSERT_MAP.items()):
        src_k = source_figure_k(src_dir, sid, ins_file)
        if src_k != k:
            errors.append(f"sect{sid} {ins_file} source K want {k}, got {src_k}")
    ins_hits = {}
    for sid, txt in tables.items():
        hits = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small") or s.startswith("# IMAGE: sect"):
                hits.append(s.split(":", 1)[1].strip())
        if hits:
            ins_hits[sid] = hits
    want_ins = {sid: [fn] for sid, (fn, _k, _kind) in INSERT_MAP.items()}
    if ins_hits != want_ins:
        mism = sorted(set(ins_hits) | set(want_ins))
        mism = [sid for sid in mism if ins_hits.get(sid) != want_ins.get(sid)]
        errors.append(f"insert placements want 24 exact, mismatch sids={mism}: "
                      f"got { {s: ins_hits.get(s) for s in mism} } "
                      f"want { {s: want_ins.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in ins_hits.values())}")
    small_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "small"}
    sect_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "sect-special"}
    if len(small_uniq) != 12:
        errors.append(f"small unique want 12, got {len(small_uniq)}: {sorted(small_uniq)}")
    if len(sect_uniq) != 0:
        errors.append(f"sect-special unique want 0, got {len(sect_uniq)}: {sorted(sect_uniq)}")
    for sid, (fn, k, _kind) in sorted(INSERT_MAP.items()):
        if sid not in tables:
            continue
        got_k = prose_before_image(tables[sid], fn)
        if got_k != k:
            errors.append(f"sect{sid} {fn} position want after prose {k}, got {got_k}")
        png = FULL / fn
        if not png.exists() or png.stat().st_size == 0:
            errors.append(f"insert PNG missing/empty in build/full: {fn}")
        elif not filecmp.cmp(src_dir / fn, png, shallow=False):
            if (src_dir / fn).exists():
                errors.append(f"insert PNG byte-identity mismatch: {fn}")
    all_hits = []
    for txt in tables.values():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                all_hits.append(s.split(":", 1)[1].strip())
    if len(all_hits) != 44 or len(set(all_hits)) != 32:
        errors.append(f"IMAGE inventory want 44 placements/32 distinct, got {len(all_hits)}/{len(set(all_hits))}")
    for pref in ("map", "ac", "crt", "random", "qurtstff"):
        badn = sum(1 for fn in all_hits if fn.startswith(pref))
        if badn != 0:
            errors.append(f"frontmatter IMAGE prefix {pref} want 0 (skipped/frontmatter-only), got {badn}")
    cover = FULL / "cover.jpg"
    if not cover.exists():
        errors.append("cover.jpg missing in build/full (want draft EPUB 480x800)")
    elif jpeg_dims(cover) != (480, 800):
        errors.append(f"cover.jpg dims want 480x800, got {jpeg_dims(cover)} {cover.stat().st_size}B (want draft cover-fit with Pillow)")
    elif cover.stat().st_size < 50000:
        errors.append(f"cover.jpg too small {cover.stat().st_size}B (want ~100KB+ 480x800)")

    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p4: bow explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p4: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    print(f"p4: media insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/12")
    print(f"p4: media verify 44 placements intact (20 ill + 24 small inserts)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/32 sects match={illstrat_ok}")
    print(f"p4: bow census46 fire-source={len(FIRE_SOURCE)} "
          f"erase-target={len(ERASE_TARGET)} result={len(RESULT_SECTS)} shop={len(SHOP_SECTS)} "
          f"take={len(TAKE_SECTS)} confisc-return={len(CONFISC_SECTS)} fp={len(FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} notice={len(NOTICE_MAP)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B22 P3 form): in-pipeline sees the P5-deferred
    # TODOs held; a rerun sees the same 13 (P4-owned categories must
    # be 0 either way; bow TODOs do not exist in B22 P3 baseline).
    _deferred = {"immunity": 7, "temp-mods": 6}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity7/temp-mods6, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
