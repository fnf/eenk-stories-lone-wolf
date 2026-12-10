#!/usr/bin/env python3
"""P4 danger/notice + media + bow-strict for Book 17 (idempotent).

One file, three sectioned passes (B16 split these across its P5/P6/P9;
B17 P5 is reserved for the formal discipline-gate audit, so the B16
danger/media/bow mechanisms are mirrored here in B16 order: bow explicit
ops, danger suffixes, media inserts, then combined fail-loud audits).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers;
danger labels are regex-captured, never copied).

Danger/notice (B16 P5 code-state method, post-P3 generated graph):
- Terminals 17 verified: 16 pure death (game_over only, 0 sect diverts,
  0 choices) [5,55,65,72,99,134,173,178,212,215,238,257,269,316,319,328]
  + sect350 victory (-> END only).
- Danger 2 legs/2 knots at P4 stage: ungated choice -> pure death
  terminal, 64->238 (live sibling 125 ungated) + 90->215 (live siblings
  113/296 ungated). Declined-ungated legs get the generic (Danger!)
  suffix; R1: sect64 leg is gated on the Sommerswerd at P5 (source
  possession-conditional; P4 keeps it in DANGER_MAP because P4 runs
  pre-gate and its death-leg census is stage-local), leaving sect90
  as the sole ungated-coded danger leg in the final build.
  0 diverts changed (B16 P5 shape via lw_ops add_danger).
- Notice 0 coded (B13/B15/B16 precedent: no candidate passes the
  single-item test, none invented). Candidates checked: 64 + 90 above
  (every safe sibling code-ungated -> danger coded instead) + forced
  branches below (0 choice legs each). No knot with choices lacks an
  ungated choice (all-choice-gated knots 0); notice_texts {} locked.
- Closure (full-graph scan): death set + 1 coded intermediate, sect167
  (combat knot whose sole sect exit is the win divert ->173 pure-death
  terminal; no choices, not a danger leg). 0 choice legs to
  non-terminal death-only knots other than sect167's forced combat win,
  0 all-choice-to-death knots, 0 self-loop/2-cycle traps, self-loops 0
  (re-derived live at P4; sect167 logged as the DEATH_CLOSURE_EXTRA).
- Skips: gated-coded choice legs -> pure death 0 (34 gated legs total
  post-P3, none death-targeted; P5-owned gate audit) + forced
  non-choice branches -> pure death 23 (RNT 18: 3/72, 19/65, 36/316,
  56/99, 60/319, 62/316, 113/178, 175/328, 182/212, 185/257, 188/134,
  197/99, 206/99, 218/257, 246/5, 296/55, 301/257, 344/269; combat-win
  5: 35/173, 96/238, 167/173, 281/173, 287/238) + forced branches ->
  victory 350 x2 (119/350, 172/350, non-choice) + victory single.

Media (B16 P6 method):
- 44 maintext <figure> placements = 20 large illN + 24 small + 0
  sect-png specials; 33 distinct inline PNGs. Large ills already via
  draft, verified 1:1 fail-loud (ill1-20 -> sect
  14/24/45/67/77/89/121/140/153/165/181/195/207/229/243/264/300/310/340/347;
  placement + PNG present + source byte-identity 20/20; calibration
  source-K == Ink prose-before-IMAGE 20/20). Source PNG inventory 71
  files vs B16 72: bsword.png IN (equipmnt Broadsword icon), qurtstff.png
  + small14.png OUT; frontmatter-only figures (action/crtable/map/
  random/discplnz/equipmnt/illN pages) display-only, not copied.
- Small: 24 placements/13 unique (small1-13; small10 x5 20/32/143/192/203,
  small2 x3 22/48/295, small12 x3 56/197/206, small3/small11/small7 x2,
  rest x1) inserted at figure position (para-count) + PNG copy to
  build/full. K == source maintext <p>-before-<figure> count
  (K1 x18, K2 x5, K3 x1). Sect181 carries both small5 (K1) and ill11 (K2).
- illstrat.htm 44 sect hrefs (first 20 = large sects in ill order,
  next 24 = sorted small-placement sects) match the per-section figure
  scan exactly, mismatches 0 (fail-loud checked here).
- Cover: draft EPUB cover-fit 480x800 in build/full (cover_src
  cover.jpg fallback name only); packaging is NOT pipeline (shared
  tools/package_media.py --book 17, B16 P6 invocation shape; expected
  35 ENKM entries = 33 inline + cover + thumbnail).

Bow (B16 P9 method re-derived for B17 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 24 sects
  (maintext == full-text, diff 0), disjoint partition asserted:
  FIRE_SOURCE 9 [6,8,24,52,103,120,265,283,330] (P2-coded possession-form
  Bow legs, source condition = possess Bow + wish to use it) +
  ERASE_TARGET 3 [244,281,287] (inbound target knots narrate the shot:
  draw/fire an Arrow, shaft misses/shatters; entry erase 1 per
  equipmnt rule "must possess a Quiver and at least one Arrow; each
  time the Bow is used, erase an Arrow" -- B16 P9 entry-erase shape,
  cf. B16 sects254/304 narrative-only targets and B14 sect227
  generic-equipmnt-spend ruling; sect-local erase sentences 0 at all
  three targets, re-verified P4) + RESULT 1 [261] (sole 244 inbound;
  narrative reference back to the 244 shot, spend paid at 244 entry) +
  FP 11 [1,51,73,129,134,177,189,195,236,240,329] (ship-bow x9,
  formal-bow x1, enemy fire-tipped arrows x1). TAKE 0 (0 bow/arrow/
  quiver take sects, P2 census held), SPECIAL 0.
- The P2 FP no-spend notes at sects281/287 are SUPERSEDED at P4 for the
  arrow spend only (P2 marker lines retained with a superseded note,
  p2 rerun stays skipped; combat coding kept): the targets narrate a
  player Bow shot reached only via the possession-form fire legs, so
  the generic equipmnt erase-per-use rule imposes the spend exactly
  as at the B16/B14 narrative-only erase targets.
- Fire legs upgraded P2 bow_held-only -> BOW1 strict
  {b17_bow_held() == 1 and b17_has_quiver == 1 and b17_arrows >= 1}
  x9, generic [Use it.] labels relabelled [Fire your Bow.] x9, 0
  diverts changed; open fallback siblings kept ungated at all 9
  sources (6/8/52/103/120/265 ->64, 24/283 ->115, 330 ->60).
  BOW3/BOW2 x0 (number-near-arrow scan over all 24 bow sects: 0 hits;
  no >=2-arrow requirement sentence exists in B17).
- Entry erases 0-safe loud b17_use_arrow ("Fired 1 Arrow. Arrows: {n}.")
  x3: 281/287 before their combat calls, 244 before the divert to
  sect261. RESULT/FP/FIRE_SOURCE knots erase-free (no double-deduct).
  Inbound sets asserted: 287 [6,8,52,103,120,265], 244 [24,283],
  281 [330], 261 [244].
- GWM-Bow: 0 RNT modifier sects (Grand Weaponmastery+Bow same-sentence
  scan 0/350; RNT sects 51/189 bow hits are ship-bow FP; b17_gwm_bow()
  helper parity with 0 knot call sites; picker labels [Bow (RNT +5)]
  x2 in rules.ink held). No bow-combat sects coded (targets drop the
  Bow for hand-to-hand combat in narrative; plain P1 combat calls held).
- Silver Bow of Duadon: 0 in-sect mentions (phrase scan 0/350,
  silver+bow adjacent scan 0; gamerulz carry-over token frontmatter
  only) -> no offer/swap helper added; P3 sync verified here with NO
  rules.ink change (b17_bow_held bow-or-silver term, weapons_total
  formulas x2 identical, VAR x1, quiver+arrows=6 wizard grants paired
  x2, 0 sect-knot Silver Bow choice lines). Silver-only shooters
  satisfy every BOW1 gate and spend via b17_use_arrow.
- Danger legs 64/90 preserved ungated-by-bow; 0 bow-gated legs target
  a pure-death terminal. Discipline legs beside bow legs stay open
  (B17 P5 formal gate audit). Rules.ink unchanged at P4 (helpers
  b17_use_arrow/b17_bow_held already present from P1/P3, B16 P9 shape).

Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Idempotent: bow explicit ops skip knots containing `// P4:`; danger pass
skips legs already carrying (Danger!); media insert pass skips knots
containing the IMAGE line. Fails loudly (exit 1) if any expected pattern
is missing or any census drifts.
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
BOOK17 = HERE.parent
FULL = BOOK17 / "build" / "full"
CHUNKS = book_paths(BOOK17).chunks
RULES = BOOK17 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# Bespoke danger map: sid -> pure-death divert target(s). 2 free-choice
# legs / 2 knots at P4 stage (ungated here; sect64 gated at P5/R1 in the
# final build - stage-local census, see docstring; gated/forced/RNT/
# combat/victory skips above; 0 notice legs, B13/B15/B16 precedent).
DANGER_MAP = {64: 238, 90: 215}

# Pure death terminals (game_over only) + the single victory terminal.
DEATH_TERMS = [5, 55, 65, 72, 99, 134, 173, 178, 212, 215, 238, 257,
               269, 316, 319, 328]
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate): sect167 combat knot,
# sole sect exit ->173, no choices (forced combat-win branch below).
DEATH_CLOSURE_EXTRA = {167}

# Forced/non-choice RNT branches (18) + combat-win branches (5) to pure
# death terminals (skipped, unmarked).
FORCED_DEATH = [(3, 72), (19, 65), (36, 316), (56, 99), (60, 319),
                (62, 316), (113, 178), (175, 328), (182, 212),
                (185, 257), (188, 134), (197, 99), (206, 99),
                (218, 257), (246, 5), (296, 55), (301, 257),
                (344, 269),
                (35, 173), (96, 238), (167, 173), (281, 173),
                (287, 238)]

# Notice legs (ungated pure-death choice, sole safe sibling gated by a
# single possession/item gate): none at P4 (candidates 64/90 have every
# safe sibling code-ungated -> danger coded instead; B16 P5 shape).
NOTICE_MAP = {}

# ---------------------------------------------------------------- bow
BOW1 = "{b17_bow_held() == 1 and b17_has_quiver == 1 and b17_arrows >= 1}"

# Bow census (raw word-boundary scan = 24 sects; disjoint, union asserted).
BOW24 = [1, 6, 8, 24, 51, 52, 73, 103, 120, 129, 134, 177, 189, 195,
         236, 240, 244, 261, 265, 281, 283, 287, 329, 330]
FIRE_SOURCE = [6, 8, 24, 52, 103, 120, 265, 283, 330]
ERASE_TARGET = [244, 281, 287]
RESULT_SECTS = [261]
FP_SECTS = [1, 51, 73, 129, 134, 177, 189, 195, 236, 240, 329]

# Fire legs gated at P4: (source sid, target). 9x BOW1, BOW3/BOW2 x0.
FIRE_LEGS = [(6, 287), (8, 287), (52, 287), (103, 287), (120, 287),
             (265, 287), (24, 244), (283, 244), (330, 281)]

# Sole/gated inbound sets for erase targets + result knot.
EXPECTED_INBOUND = {287: [6, 8, 52, 103, 120, 265], 244: [24, 283],
                    281: [330], 261: [244]}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {6: 64, 8: 64, 52: 64, 103: 64, 120: 64, 265: 64,
             24: 115, 283: 115, 330: 60}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 14, 2: 24, 3: 45, 4: 67, 5: 77, 6: 89, 7: 121, 8: 140,
    9: 153, 10: 165, 11: 181, 12: 195, 13: 207, 14: 229, 15: 243,
    16: 264, 17: 300, 18: 310, 19: 340, 20: 347,
}

# Insert figures: sid -> (file, fig_after Kth prose para, kind).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source maintext <p> count before the <figure> in sect*.htm
# (B16-calibrated method; B17-calibrated 20/20 on draft large ills).
# Small: 24 placements / 13 uniques (small1-13; small10 x5
# 20/32/143/192/203, small2 x3 22/48/295, small12 x3 56/197/206,
# small3 x2 7/94, small11 x2 107/202, small7 x2 289/338, rest x1).
# Sect specials: 0 (census-verified, fail-loud scan below).
INSERT_MAP = {
    7: ("small3.png", 3, "small"),
    20: ("small10.png", 1, "small"),
    22: ("small2.png", 1, "small"),
    32: ("small10.png", 1, "small"),
    48: ("small2.png", 1, "small"),
    56: ("small12.png", 1, "small"),
    69: ("small13.png", 2, "small"),
    94: ("small3.png", 2, "small"),
    106: ("small6.png", 1, "small"),
    107: ("small11.png", 1, "small"),
    141: ("small4.png", 2, "small"),
    143: ("small10.png", 2, "small"),
    150: ("small9.png", 1, "small"),
    180: ("small8.png", 1, "small"),
    181: ("small5.png", 1, "small"),
    192: ("small10.png", 1, "small"),
    197: ("small12.png", 1, "small"),
    202: ("small11.png", 1, "small"),
    203: ("small10.png", 2, "small"),
    206: ("small12.png", 1, "small"),
    214: ("small1.png", 1, "small"),
    289: ("small7.png", 1, "small"),
    295: ("small2.png", 1, "small"),
    338: ("small7.png", 1, "small"),
}


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b17_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b17_arrows}.**\n"
            + "}\n")


P1_281_LINE = ("// P1: immune MB+Psi+Kai-surge (Kai-blast excepted by omission) "
               "evade4->41; win+Sommerswerd->173 win-without->293 "
               "(evade-form draft; pre-2 arrow-bolt loss kept as drafted; R2 immune_mb=1)\n")
P2_281_LINE = ("// P2: FP no txn (combat coded P1 (Arrow fired/shattered in narrative "
               "with no erase instruction, no arrow spend coded); Somm-win routing coded P1)")
P1_287_LINE = ("// P1: immune except Kai-surge/Kai-blast; Somm-used->238 precedence "
               "over rounds (win<=6->32 else->213)\n")
P2_287_LINE = ("// P2: FP no txn (combat coded P1 (Arrow fired/shattered in narrative "
               "with no erase instruction, no arrow spend coded); Somm/win-rounds routing coded P1)")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # P2 possession-form Bow legs -> BOW1 strict + Fire your Bow. label.
    fire_notes = {
        6: "upgraded from P2 bow_held possession gate to held+quiver+arrow",
        8: "upgraded from P2 bow_held possession gate to held+quiver+arrow; KaiSurge sibling leg untouched (P5 audit)",
        52: "upgraded from P2 bow_held possession gate to held+quiver+arrow; KaiSurge sibling leg untouched (P5 audit)",
        103: "upgraded from P2 bow_held possession gate to held+quiver+arrow",
        120: "upgraded from P2 bow_held possession gate to held+quiver+arrow",
        265: "upgraded from P2 bow_held possession gate to held+quiver+arrow; KaiSurge sibling leg untouched (P5 audit)",
        24: "upgraded from P2 bow_held possession gate to held+quiver+arrow; evade sibling kept open",
        283: "upgraded from P2 bow_held possession gate to held+quiver+arrow; evade sibling kept open",
        330: "upgraded from P2 bow_held possession gate to held+quiver+arrow; discipline sibling untouched (P5 audit)",
    }
    for sid, tgt in FIRE_LEGS:
        old = "+ {b17_bow_held() == 1} [Use it.] **Use it.** -> sect%d" % tgt
        new = ("// P4: Bow strict held+quiver+arrow (%s); fallback %d open\n"
               % (fire_notes[sid], FALLBACKS[sid])
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d" % (BOW1, tgt))
        add(sid, ("str", old, new))
    # Entry erases at the three shot-narrative targets (equipmnt
    # erase-1-per-Bow-use rule; B16 P9 entry-erase shape).
    add(281, ("str", P1_281_LINE,
              erase_block(281, "sole 330 fire inbound; before combat")
              + P1_281_LINE))
    add(281, ("str", P2_281_LINE,
              P2_281_LINE + " [superseded at P4: entry arrow erase coded below; combat code kept]"))
    add(287, ("str", P1_287_LINE,
              erase_block(287, "sole 6/8/52/103/120/265 fire inbound; before combat")
              + P1_287_LINE))
    add(287, ("str", P2_287_LINE,
              P2_287_LINE + " [superseded at P4: entry arrow erase coded below; combat code kept]"))
    add(244, ("str", "-> sect261\n",
              erase_block(244, "sole 24/283 fire inbound; before divert to sect261")
              + "-> sect261\n"))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B16 P5 shape)."""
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
    """Materials subdir holding sect*.htm + PNGs (B16 P6 pattern)."""
    cfg = json.loads((BOOK17 / "book.json").read_text(encoding="utf-8"))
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
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 17 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (0 explicit notice ops; NOTICE_MAP empty).
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: media inserts (small figures + PNG copies).
    s_patched, s_skipped, copied = insert_pass(errors)
    # Phase D: verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]

    # ---- danger/notice verify -------------------------------------------
    for sid, tgt in NOTICE_MAP.items():
        if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables.get(sid, "")):
            errors.append(f"sect{sid} notice leg ->sect{tgt} wrongly danger-marked")
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            # Danger legs stay ungated and bow-free (B16 P5/P9 lock).
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b17_bow_held" in ln or "b17_has_quiver" in ln
                       or "b17_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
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
        if sid in DEATH_TERMS or sid == VICTORY_TERM:
            continue
        if not _sect_divs(k):
            errors.append(f"sect{sid} unexpected no-divert knot (terminal census drift)")
    want_choice = {(sid, t) for sid, tr in DANGER_MAP.items()
                   for t in (tr if isinstance(tr, list) else [tr])}
    want_choice |= set(NOTICE_MAP.items())
    want_forced = set(FORCED_DEATH)
    got_choice, got_forced = set(), set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("//"):
                continue
            for m in re.finditer(r"->\s*sect(\d+)", s):
                t = int(m.group(1))
                if t not in DEATH_TERMS:
                    continue
                if s.startswith("+ "):
                    got_choice.add((sid, t))
                    if re.match(r"\+\s*\{", s):
                        errors.append(f"sect{sid} gated choice leg ->sect{t} (census drift, P5-owned)")
                else:
                    got_forced.add((sid, t))
    if got_choice != want_choice:
        errors.append(f"death choice-leg census drift: got {sorted(got_choice)} want {sorted(want_choice)}")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    # Death-only closure: death terminals + sect167 coded intermediate.
    death_set = set(DEATH_TERMS)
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
    # No knot with choices lacks an ungated choice (notice scan; want 0).
    for sid, k in sorted(tables.items()):
        ch = [ln.strip() for ln in k.splitlines()
              if ln.strip().startswith("+") and "->" in ln]
        if ch and all(c.startswith("+ {") or c.startswith("+{") for c in ch):
            errors.append(f"sect{sid} all-choice-gated knot (notice census drift)")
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
    expect_divs = {64: [238, 125], 90: [113, 296, 215]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
    for sid in DANGER_MAP:
        txt = tables.get(sid, "")
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m and len(m.group(1)) > 85:
                    errors.append(f"sect{sid} label exceeds 85 (len {len(m.group(1))})")
    # Readability verify (P2 split kept, no new splits, no over-long).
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
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):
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
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):
                    continue
                chars += len(s) + 1
            wrapped = chars / 60.0
        if wrapped > 40:
            long_knots.append((sid, round(wrapped, 1)))
    if long_knots:
        errors.append(f"readability over-long (want none P4): {long_knots[:10]}")

    # ---- bow verify ------------------------------------------------------
    census = FIRE_SOURCE + ERASE_TARGET + RESULT_SECTS + FP_SECTS
    if sorted(census) != BOW24 or len(census) != len(set(census)):
        errors.append("bow census partition != raw24 (bug)")
    for sid in BOW24:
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
        if ("b17_bow_held() == 1" not in ln or "b17_has_quiver == 1" not in ln
                or "b17_arrows >= 1" not in ln):
            errors.append(f"sect{sid} Bow strict gate missing on line (->sect{tgt})")
    n3 = sum(tables.get(s, "").count("b17_arrows >= 3") for s in BOW24)
    n2 = sum(tables.get(s, "").count("b17_arrows >= 2") for s in BOW24)
    if n3 != 0 or n2 != 0:
        errors.append(f"bow gates want >=3 x0 and >=2 x0 (no >=2 source leg in B17), got >=3 x{n3} >=2 x{n2}")
    for sid, tgt in FIRE_LEGS:
        k = tables.get(sid, "")
        if "[Fire your Bow.]" not in k:
            errors.append(f"sect{sid} Fire verb label missing")
        if "{b17_bow_held() == 1} [Use it.]" in k:
            errors.append(f"sect{sid} P2 bow-only Use-it leg remains (want full BOW1)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b17_bow_held" in ln or "b17_has_bow" in ln
              or "b17_has_quiver" in ln or "b17_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    for sid in ERASE_TARGET:
        k = tables.get(sid, "")
        if k.count("b17_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
    for sid in FIRE_SOURCE + RESULT_SECTS + FP_SECTS:
        if "b17_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (fire/result/FP knot)")
    # Sect281/287 P2 FP markers retained (superseded note, p2 anchor kept).
    for sid in (281, 287):
        k = tables.get(sid, "")
        if "// P2: FP no txn (combat coded P1 (Arrow fired/shattered in narrative" not in k:
            errors.append(f"sect{sid} P2 FP marker missing (p2 idempotence anchor)")
        if "[superseded at P4: entry arrow erase coded below; combat code kept]" not in k:
            errors.append(f"sect{sid} P4 superseded note missing on P2 marker")
    # Erase positions: 281/287 before combat calls; 244 before divert.
    for sid in (281, 287):
        k = tables.get(sid, "")
        if not (0 <= k.find(f"fired{sid} =") < k.find("-> combat(")):
            errors.append(f"sect{sid} arrow erase not before combat call")
    k244 = tables.get(244, "")
    if not (0 <= k244.find("fired244 =") < k244.find("-> sect261")):
        errors.append("sect244 arrow erase not before divert to sect261")
    # 0 GWM-Bow RNT sects in B17 (helper parity, 0 knot call sites).
    n_gwm_knots = sum(k.count("b17_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 0:
        errors.append(f"GWM-Bow knot call sites want 0 (0 RNT sects), got {n_gwm_knots}")
    # Result-knot divert preserved.
    if "-> sect160" not in tables.get(261, "") or "-> sect43" not in tables.get(261, ""):
        errors.append("sect261 diverts missing (no-divert rule)")
    # Silver Bow sync (rules-side, P3; verified here, no rules change).
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b17_bow_held() ===")
    hb_end = rules.find("=== function b17_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b17_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b17_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b17_has_bow + b17_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b17_has_silver_bow = 0") != 1:
        errors.append("rules.ink b17_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2")
    if rules.count("~ b17_arrows = 6") != 2 or rules.count("~ b17_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (invariant arrows>=1 => quiver)")
    if rules.count("function b17_gwm_bow") != 1:
        errors.append("rules.ink b17_gwm_bow helper want x1 (parity, 0 knot call sites)")
    n_silver_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_silver_choices += 1
    if n_silver_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_silver_choices}")
    # No bow-gated leg targets a pure-death terminal.
    for sid, tgt in FIRE_LEGS:
        if tgt in DEATH_TERMS:
            errors.append(f"sect{sid} bow-gated leg targets pure-death sect{tgt} (P5 conflict)")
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
        errors.append(f"sect-png specials want 0 (B17 census), got {sectpng}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + sorted(INSERT_MAP))
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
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
    if len(small_uniq) != 13:
        errors.append(f"small unique want 13, got {len(small_uniq)}: {sorted(small_uniq)}")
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
    if len(all_hits) != 44 or len(set(all_hits)) != 33:
        errors.append(f"IMAGE inventory want 44 placements/33 distinct, got {len(all_hits)}/{len(set(all_hits))}")
    for pref in ("map", "ac", "crt", "random"):
        badn = sum(1 for fn in all_hits if fn.startswith(pref))
        if badn != 0:
            errors.append(f"frontmatter IMAGE prefix {pref} want 0 (skipped v1), got {badn}")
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
    print(f"p4: media insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/13")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/44 sects match={illstrat_ok}")
    print(f"p4: bow census24 fire-source={len(FIRE_SOURCE)} erase-target={len(ERASE_TARGET)} "
          f"result={len(RESULT_SECTS)} fp={len(FP_SECTS)} take=0 special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} (BOW1=9 BOW3=0 BOW2=0) "
          f"loud spend prints new3 (sects281/287 P2 FP notes superseded)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if sum(counts.values()) != 0:
        errors.append(f"P4 TODO remaining {sum(counts.values())} (want 0, P2/P3 held)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
