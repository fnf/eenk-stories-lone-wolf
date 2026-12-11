#!/usr/bin/env python3
"""P4 danger/notice + media + bow-strict for Book 18 (idempotent).

One file, three sectioned passes (B16 split these across its P5/P6/P9;
B18 P5 is reserved for the formal discipline-gate audit, so the B16
danger/media/bow mechanisms are mirrored here in the B17 P4 order:
bow explicit ops, danger suffixes, media inserts, then combined
fail-loud audits).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers;
danger labels are regex-captured, never copied).

Danger/notice (B17 P4 code-state method, post-P3 generated graph):
- Terminals 10 verified: 9 pure death (game_over only, 0 sect diverts,
  0 choices) [21,53,117,218,223,224,251,258,332] + sect350 victory
  (-> END only).
- Danger 1 leg/1 knot at P4 stage: ungated choice -> pure death
  terminal, 232->251 (live siblings 5/227/264 code-ungated at P4;
  their source conditions are discipline+rank combinations owned by
  the P5 formal gate audit -- stage-local census per B17 sect64
  precedent, the P4 lock must not move at P5). The death leg is the
  source fallback for possessors of none of the named skills, so it
  stays open ungated-coded with the generic (Danger!) suffix;
  0 diverts changed (B17 P4 shape via lw_ops add_danger).
- Notice 0 coded (B13/B15/B16/B17 precedent: no candidate passes the
  single-item test, none invented). Sole candidate checked: sect232
  (every safe sibling code-ungated at P4 and discipline/rank-gated in
  source, never by a single item -> danger coded instead) + forced
  RNT branches below (0 choice legs each). No knot with choices lacks
  an ungated choice (all-choice-gated knots 0); notice_texts {} locked.
- Closure (full-graph scan): the 9 death terminals only, extra 0
  (no coded intermediate). 0 choice legs to non-terminal death-only
  knots, 0 all-choice-to-death knots, 0 self-loop/2-cycle traps,
  self-loops 0 (re-derived live at P4).
- Skips: gated-coded choice legs -> pure death 0 (24 gated legs total
  at P4 stage = 18 P2-kept + 6 bow-strict, none death-targeted;
  P5 gate audit brings the census to 72) [R3 correction: was 76] + forced
  non-choice RNT branches -> pure death 10 (10/258, 41/21, 65/53,
  93/21, 143/223, 159/21, 160/224, 162/117, 248/332, 343/218;
  combat-win forced branches to death 0) + forced branches ->
  victory 350 x2 (54/350, 134/350, non-choice) + victory single.

Media (B17 P4 method):
- 34 maintext <figure> placements = 20 large illN + 14 small + 0
  sect-png specials; 31 distinct inline PNGs. Large ills already via
  draft, verified 1:1 fail-loud (ill1-20 -> sect
  26/31/50/72/80/100/135/144/157/172/190/200/219/240/250/270/289/318/333/346;
  placement + PNG present + source byte-identity 20/20; calibration
  source-K == Ink prose-before-IMAGE 20/20). Source PNG inventory 70
  files vs B18-head B17 71: qurtstff.png IN (equipmnt Quarterstaff
  icon), bsword.png + small13.png OUT; frontmatter-only figures
  (action/crtable/map/random/discplnz/equipmnt/illN pages)
  display-only, not copied.
- Small: 14 placements/11 unique (small1 x2 49/282, small4 x2
  244/323, small12 x2 60/121, rest x1) inserted at figure position
  (para-count) + PNG copy to build/full. K == source maintext
  <p>-before-<figure> count (K1 x6, K2 x6, K3 x1 sect75, K4 x1
  sect323).
- illstrat.htm 34 sect hrefs (first 20 = large sects in ill order,
  next 14 = sorted small-placement sects) match the per-section
  figure scan exactly, mismatches 0 (fail-loud checked here).
- Cover: draft EPUB cover-fit 480x800 in build/full (EPUB cover
  600x800; cover_src cover.jpg fallback name only); packaging is NOT
  pipeline (shared tools/package_media.py --book 18 --check run at
  P4 as in B17 P4; the with-media build is deferred to P6 because
  build.py stays manual-only until the P5/P6 templates are
  re-derived; landed at P6, packaging coded + sidecars removed [R3 hygiene]).

Bow (B17 P4 method re-derived for B18 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 47 sects
  (maintext == full-text, diff 0), disjoint partition asserted:
  FIRE_SOURCE 6 [80,114,156,158,285,293] (source condition = have/
  possess Bow + wish to use it -> 196/192/341/178/243/336; B18 delta
  vs B17: P2 left these legs ungated Use-it, no P2 possession form
  to upgrade) + ERASE_TARGET 7 [178,192,243,297,334,336,341]
  (release knots narrate the loosed shot: direct targets
  178/192/243/336/341 plus the dragon-release pair 297/334 reached
  via the draw knot 196; entry erase 1 per equipmnt rule "must
  possess a Quiver and at least one Arrow; each time the Bow is
  used, erase an Arrow" -- B17 P4 entry-erase shape; sect-local
  erase sentences 0 at all seven targets, re-verified P4) + DRAW 1
  [196] (draw/aim knot, no release yet: sole 80 fire inbound,
  outbound to the 297/334 release pair; erase-free, the single
  spend is paid at the release knot actually entered, exactly 1 per
  traversal either way) + RESULT 5 [76,102,173,242,265] (RNT
  outcomes of 297/334; spend already paid at release entry) + TAKE
  6 [14,85,110,174,202,260] (saddle takes x5 + forced replacement
  kit 202; P2-coded offers/forced-set) + SHOP 1 [339] (P2 priced
  loop; plain Bow + per-Arrow txns, Silver Bow never sellable) +
  FP 21 [4,8,16,21,28,53,65,70,78,87,99,135,209,218,238,271,289,290,
  295,298,335] (enemy/other arrows x16, verb-bow x4, signpost-arrow
  x1). SPECIAL 0 (sects290/335 are FP enemy-arrow knots that also
  carry the P2 confiscations; see cross-check below).
- Fire legs gated BOW1 strict
  {b18_bow_held() == 1 and b18_has_quiver == 1 and b18_arrows >= 1}
  x6, generic [Use it.] labels relabelled [Fire your Bow.] x6, 0
  diverts changed; open fallback siblings kept ungated at all 6
  sources (80->122, 114->78, 156->142, 158->4, 293->63, 285->55
  Neither-Bow fallback). BOW3/BOW2 firing gates x0 (no >=2-arrow
  firing requirement sentence exists in B18; the >=2 string in shop
  sect339 is the P2 sell-2-for-1GC txn, not a firing gate). Discipline
  siblings stay open/code-ungated at P4 (sect285 Magi/KaiSurge legs
  are P5-deferred Grand Thane legs; sect196 Magi+SunLord-vs-fallback
  pair is a P5 gate-audit leg pair, its bow arithmetic untouched here
  beyond the release-entry erases).
- Entry erases 0-safe loud b18_use_arrow ("Fired 1 Arrow. Arrows:
  {n}.") x7: combat targets 178/192/336 before their combat calls,
  243 before the divert to sect167, RNT targets 341/297/334 before
  their rolls. DRAW/RESULT/FIRE_SOURCE/TAKE/SHOP/FP knots
  erase-free (no double-deduct). Inbound sets asserted: 196 [80],
  297 [196], 334 [196], 178 [158], 192 [114], 243 [285], 336 [293],
  341 [156], results 102/173/242 [297], 76/265 [334].
- GWM-Bow: 1 RNT modifier sect in B18 (delta vs B17 0): sect297
  Grand Weaponmastery (with Bow) +5 same-sentence scan x1/350,
  coded at P1 via b18_gwm_bow() with exactly 1 knot call site
  asserted here; picker labels [Bow (RNT +5)] x2 in rules.ink held.
  No bow-combat sects coded (release knots drop the Bow for the
  hand-to-hand combats that follow; plain P1 combat calls held).
- Silver Bow of Duadon: 0 in-sect mentions (phrase scan 0/350) ->
  no offer/swap helper added; P3 sync verified here with NO
  rules.ink change (b18_bow_held bow-or-silver term, weapons_total
  formulas x2 identical, VAR x1, quiver+arrows=6 wizard grants
  paired x2, 0 sect-knot Silver Bow choice lines). Silver-only
  shooters satisfy every BOW1 gate and spend via b18_use_arrow.
  Cross-checks asserted: P2 confiscations sects236/290/335 erase
  the plain Bow (b18_has_bow = 0) and keep Silver Bow/Quiver/Arrows
  under the magical-item clause (P2 LOUD ruling held, NOT recoded:
  no silver/quiver erase lines, no arrow spend at those knots, so a
  silver-only player keeps bow_held live through them); shop
  sect339 txns stay plain-Bow/arrow-only and erase-free. LOUD edge:
  shop Arrows can be bought without ever holding a Quiver, so the
  BOW1 quiver term (equipmnt must-possess-Quiver rule) can refuse a
  shop-only bow+arrows shooter; every fire source keeps its open
  fallback, so this is a route refusal, never a softlock.
- Danger leg 232 preserved ungated-by-bow; 0 bow-gated legs target
  a pure-death terminal. Rules.ink unchanged at P4 (helpers
  b18_use_arrow/b18_bow_held/b18_gwm_bow already present P1/P3).

Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Idempotent: bow explicit ops skip knots containing `// P4:`; danger pass
skips legs already carrying (Danger!); media insert pass skips knots
containing the IMAGE line. Fails loudly (exit 1) if any expected pattern
is missing or any census drifts. Stage-local note (B17 semantics): the
danger/all-gated censuses describe the P4-stage code state (pre-P5
gates); a rerun on post-P5 chunks would rightly drift -- rerun at the
P4 stage, as with B17.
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
BOOK18 = HERE.parent
FULL = BOOK18 / "build" / "full"
CHUNKS = book_paths(BOOK18).chunks
RULES = BOOK18 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# Bespoke danger map: sid -> pure-death divert target(s). 1 free-choice
# leg / 1 knot at P4 stage (ungated here; live siblings 5/227/264 are
# discipline+rank legs owned by the P5 audit - stage-local census, see
# docstring; gated/forced/RNT/combat/victory skips above; 0 notice
# legs, B13/B15/B16/B17 precedent).
DANGER_MAP = {232: 251}

# Pure death terminals (game_over only) + the single victory terminal.
DEATH_TERMS = [21, 53, 117, 218, 223, 224, 251, 258, 332]
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate): none in B18 (the
# full-graph closure is exactly the 9 death terminals; re-derived live).
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice RNT branches (10) to pure death terminals
# (skipped, unmarked); forced combat-win branches to death 0.
FORCED_DEATH = [(10, 258), (41, 21), (65, 53), (93, 21), (143, 223),
                (159, 21), (160, 224), (162, 117), (248, 332),
                (343, 218)]

# Notice legs (ungated pure-death choice, sole safe sibling gated by a
# single possession/item gate): none at P4 (sole candidate 232 has every
# safe sibling code-ungated at P4 and discipline/rank-gated in source,
# never single-item gated -> danger coded instead; B17 P4 shape).
NOTICE_MAP = {}

# ---------------------------------------------------------------- bow
BOW1 = "{b18_bow_held() == 1 and b18_has_quiver == 1 and b18_arrows >= 1}"

# Bow census (raw word-boundary scan = 47 sects; disjoint, union asserted).
BOW47 = [4, 8, 14, 16, 21, 28, 53, 65, 70, 76, 78, 80, 85, 87, 99, 102,
         110, 114, 135, 156, 158, 173, 174, 178, 192, 196, 202, 209, 218,
         238, 242, 243, 260, 265, 271, 285, 289, 290, 293, 295, 297, 298,
         334, 335, 336, 339, 341]
FIRE_SOURCE = [80, 114, 156, 158, 285, 293]
ERASE_TARGET = [178, 192, 243, 297, 334, 336, 341]
DRAW_SECTS = [196]
RESULT_SECTS = [76, 102, 173, 242, 265]
TAKE_SECTS = [14, 85, 110, 174, 202, 260]
SHOP_SECTS = [339]
FP_SECTS = [4, 8, 16, 21, 28, 53, 65, 70, 78, 87, 99, 135, 209, 218, 238,
            271, 289, 290, 295, 298, 335]

# Fire legs gated at P4: (source sid, target). 6x BOW1, BOW3/BOW2 x0.
FIRE_LEGS = [(80, 196), (114, 192), (156, 341), (158, 178), (285, 243),
             (293, 336)]

# Sole inbound sets for erase targets + draw knot + result knots.
EXPECTED_INBOUND = {196: [80], 297: [196], 334: [196], 178: [158],
                    192: [114], 243: [285], 336: [293], 341: [156],
                    102: [297], 173: [297], 242: [297], 76: [334],
                    265: [334]}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {80: 122, 114: 78, 156: 142, 158: 4, 285: 55, 293: 63}

# P2 confiscation knots (cross-check held, NOT recoded at P4): plain Bow
# erased as a Weapon, Silver Bow/Quiver/Arrows kept (P2 LOUD ruling).
CONFISCATION_SECTS = [236, 290, 335]

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 26, 2: 31, 3: 50, 4: 72, 5: 80, 6: 100, 7: 135, 8: 144,
    9: 157, 10: 172, 11: 190, 12: 200, 13: 219, 14: 240, 15: 250,
    16: 270, 17: 289, 18: 318, 19: 333, 20: 346,
}

# Insert figures: sid -> (file, fig_after Kth prose para, kind).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source maintext <p> count before the <figure> in sect*.htm
# (B16-calibrated method; B18-calibrated 20/20 on draft large ills).
# Small: 14 placements / 11 uniques (small1 x2 49/282, small4 x2
# 244/323, small12 x2 60/121, rest x1; small2/small13 absent in B18).
# Sect specials: 0 (census-verified, fail-loud scan below).
INSERT_MAP = {
    1: ("small7.png", 2, "small"),
    40: ("small8.png", 2, "small"),
    49: ("small1.png", 1, "small"),
    59: ("small11.png", 2, "small"),
    60: ("small12.png", 1, "small"),
    75: ("small6.png", 3, "small"),
    101: ("small5.png", 1, "small"),
    121: ("small12.png", 2, "small"),
    140: ("small3.png", 1, "small"),
    154: ("small10.png", 1, "small"),
    244: ("small4.png", 2, "small"),
    282: ("small1.png", 1, "small"),
    323: ("small4.png", 4, "small"),
    350: ("small9.png", 2, "small"),
}


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b18_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b18_arrows}.**\n"
            + "}\n")


P1_178_LINE = "// P1: verified plain (win->49)\n"
P1_192_LINE = "// P1: verified plain (win->282)\n"
P1_336_LINE = "// P1: verified plain evade4 (win->109 evade->182)\n"
P1_341_LINE = ('// P1: GrandPathsmanship+2 GrandHuntmastery+1 <=4->73 else->12 '
               '(boring silent)\n')
P1_297_LINE = ('// P1: GWM-with-Bow+5 GrandNexus+2 Telegnosis+1 <=7->242 '
               '<=9->173 else->102 (boring silent) [R1 fix: source band is '
               '8-9, was coded <=8]\n')
P1_334_LINE = "// P1: verified plain <=8->76 else->265 (boring silent)\n"


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Ungated Use-it Bow legs (P2 left them ungated) -> BOW1 strict
    # + Fire your Bow. label.
    fire_notes = {
        80: "gated from ungated Use-it to held+quiver+arrow; draw knot 196 discipline pair untouched (P5 audit)",
        114: "gated from ungated Use-it to held+quiver+arrow",
        156: "gated from ungated Use-it to held+quiver+arrow",
        158: "gated from ungated Use-it to held+quiver+arrow",
        285: "gated from ungated Use-it to held+quiver+arrow; Magi/KaiSurge discipline legs untouched (P5-deferred Grand Thane legs)",
        293: "gated from ungated Use-it to held+quiver+arrow",
    }
    for sid, tgt in FIRE_LEGS:
        old = "+ [Use it.] **Use it.** -> sect%d" % tgt
        new = ("// P4: Bow strict held+quiver+arrow (%s); fallback %d open\n"
               % (fire_notes[sid], FALLBACKS[sid])
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d" % (BOW1, tgt))
        add(sid, ("str", old, new))
    # Entry erases at the seven release knots (equipmnt
    # erase-1-per-Bow-use rule; B17 P4 entry-erase shape).
    add(178, ("str", P1_178_LINE,
              erase_block(178, "sole 158 fire inbound; before combat")
              + P1_178_LINE))
    add(192, ("str", P1_192_LINE,
              erase_block(192, "sole 114 fire inbound; before combat")
              + P1_192_LINE))
    add(336, ("str", P1_336_LINE,
              erase_block(336, "sole 293 fire inbound; before combat")
              + P1_336_LINE))
    add(243, ("str", "-> sect167\n",
              erase_block(243, "sole 285 fire inbound; before divert to sect167")
              + "-> sect167\n"))
    add(341, ("str", P1_341_LINE,
              erase_block(341, "sole 156 fire inbound; before RNT roll")
              + P1_341_LINE))
    add(297, ("str", P1_297_LINE,
              erase_block(297, "dragon release via draw knot 196 (Magi branch); before RNT roll")
              + P1_297_LINE))
    add(334, ("str", P1_334_LINE,
              erase_block(334, "dragon release via draw knot 196 (fallback branch); before RNT roll")
              + P1_334_LINE))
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
    cfg = json.loads((BOOK18 / "book.json").read_text(encoding="utf-8"))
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


def source_list_k(src_dir, sect, fname):
    """Count <ul>/<ol> blocks in maintext before <figure> referencing fname.

    Dec 11: shared draft emits each source list as ONE body line, while
    source_figure_k counts <p> only -- calibrate LARGE placement as
    prose units (paras + lists) on both sides or list-before-image
    sects (B18 sect270 ill16) read +1. INSERT_MAP smalls keep <p>-only K.
    """
    pth = src_dir / f"sect{sect}.htm"
    if not pth.exists():
        return 0
    txt = pth.read_text(encoding="utf-8", errors="replace")
    mt = txt.find("maintext")
    base = mt if mt >= 0 else 0
    for fm in re.finditer(r"<figure[^>]*>(.*?)</figure>", txt, re.S | re.I):
        if fname in fm.group(1):
            return len(re.findall(r"<(?:ul|ol)\b", txt[base:fm.start()], re.I))
    return 0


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
                              draft_hint="run draft.py --book 18 first (then enrich_p1, enrich_p2, enrich_p3)")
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
            if ln and ("b18_bow_held" in ln or "b18_has_quiver" in ln
                       or "b18_arrows" in ln):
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
    # Death-only closure: death terminals only (extra 0 in B18).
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
    expect_divs = {232: [5, 227, 264, 251]}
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
    census = (FIRE_SOURCE + ERASE_TARGET + DRAW_SECTS + RESULT_SECTS
              + TAKE_SECTS + SHOP_SECTS + FP_SECTS)
    if sorted(census) != BOW47 or len(census) != len(set(census)):
        errors.append("bow census partition != raw47 (bug)")
    for sid in BOW47:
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
        if ("b18_bow_held() == 1" not in ln or "b18_has_quiver == 1" not in ln
                or "b18_arrows >= 1" not in ln):
            errors.append(f"sect{sid} Bow strict gate missing on line (->sect{tgt})")
    # Firing-gate scan scoped to fire sources (shop sect339 sell-2 txn
    # and take-sect arrow counts legitimately use >=2 / counts).
    n3 = sum(tables.get(s, "").count("b18_arrows >= 3") for s in FIRE_SOURCE)
    n2 = sum(tables.get(s, "").count("b18_arrows >= 2") for s in FIRE_SOURCE)
    if n3 != 0 or n2 != 0:
        errors.append(f"bow firing gates want >=3 x0 and >=2 x0 (no >=2 source firing leg in B18), got >=3 x{n3} >=2 x{n2}")
    for sid, tgt in FIRE_LEGS:
        k = tables.get(sid, "")
        if "[Fire your Bow.]" not in k:
            errors.append(f"sect{sid} Fire verb label missing")
        if ("+ [Use it.] **Use it.** -> sect%d" % tgt) in k:
            errors.append(f"sect{sid} ungated Use-it leg remains (want full BOW1)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b18_bow_held" in ln or "b18_has_bow" in ln
              or "b18_has_quiver" in ln or "b18_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    for sid in ERASE_TARGET:
        k = tables.get(sid, "")
        if k.count("b18_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
    for sid in (FIRE_SOURCE + DRAW_SECTS + RESULT_SECTS + TAKE_SECTS
                + SHOP_SECTS + FP_SECTS):
        if "b18_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (non-release knot)")
    # P1 anchors retained at the six anchored release knots (p1
    # idempotence anchor; erase inserted immediately before them).
    for sid, line in [(178, P1_178_LINE.strip()), (192, P1_192_LINE.strip()),
                      (336, P1_336_LINE.strip()), (341, P1_341_LINE.strip()),
                      (297, P1_297_LINE.strip()), (334, P1_334_LINE.strip())]:
        if line not in tables.get(sid, ""):
            errors.append(f"sect{sid} P1 anchor line missing (p1 idempotence anchor)")
    # Confiscation cross-check (P2-coded, NOT recoded at P4): plain Bow
    # erased, Silver Bow/Quiver/Arrows kept, no arrow spend coded there.
    for sid in CONFISCATION_SECTS:
        k = tables.get(sid, "")
        if "~ b18_has_bow = 0" not in k:
            errors.append(f"sect{sid} confiscation plain-bow erase missing (P2 held)")
        if "b18_has_silver_bow = 0" in k or "b18_has_quiver = 0" in k or "b18_arrows = 0" in k:
            errors.append(f"sect{sid} confiscation wrongly erases Silver Bow/Quiver/Arrows (P2 keep ruling)")
        if "b18_use_arrow()" in k:
            errors.append(f"sect{sid} confiscation wrongly spends an arrow at P4")
    # Shop cross-check (P2-coded): plain-Bow/arrow txns only, erase-free.
    k339 = tables.get(339, "")
    if "+ { gold >= 6 and b18_bow_held() == 0" not in k339 or "+ { b18_has_bow == 1 } [Sell Bow" not in k339:
        errors.append("sect339 shop plain-Bow buy/sell lines missing (P2 held)")
    # Erase positions: combat targets before combat calls; 243 before
    # its divert; RNT targets before their rolls.
    for sid in (178, 192, 336):
        k = tables.get(sid, "")
        if not (0 <= k.find(f"fired{sid} =") < k.find("-> combat(")):
            errors.append(f"sect{sid} arrow erase not before combat call")
    k243 = tables.get(243, "")
    if not (0 <= k243.find("fired243 =") < k243.find("-> sect167")):
        errors.append("sect243 arrow erase not before divert to sect167")
    for sid in (341, 297, 334):
        k = tables.get(sid, "")
        if not (0 <= k.find(f"fired{sid} =") < k.find("~ temp roll = roll_rnt()")):
            errors.append(f"sect{sid} arrow erase not before RNT roll")
    # Exactly 1 GWM-Bow RNT sect in B18 (sect297, P1-coded +5).
    n_gwm_knots = sum(k.count("b18_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 1 or tables.get(297, "").count("b18_gwm_bow()") != 1:
        errors.append(f"GWM-Bow knot call sites want exactly 1 (sect297), got {n_gwm_knots}")
    # Draw/result divert chains preserved (no-divert rule).
    if "-> sect297" not in tables.get(196, "") or "-> sect334" not in tables.get(196, ""):
        errors.append("sect196 draw-knot diverts missing (no-divert rule)")
    for sid, tgt in [(102, 24), (173, 344), (242, 316), (76, 316), (265, 344)]:
        if ("-> sect%d" % tgt) not in tables.get(sid, ""):
            errors.append(f"sect{sid} result divert {tgt} missing (no-divert rule)")
    # Silver Bow sync (rules-side, P3; verified here, no rules change).
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b18_bow_held() ===")
    hb_end = rules.find("=== function b18_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b18_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b18_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b18_has_bow + b18_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b18_has_silver_bow = 0") != 1:
        errors.append("rules.ink b18_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2")
    if rules.count("~ b18_arrows = 6") != 2 or rules.count("~ b18_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (wizard invariant; shop edge LOUD in docstring)")
    if rules.count("function b18_gwm_bow") != 1:
        errors.append("rules.ink b18_gwm_bow helper want x1 (1 knot call site sect297)")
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
    if total_census != 34:
        errors.append(f"source census total want 34 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B18 census), got {sectpng}")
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
        if src_k is not None:
            src_k += source_list_k(src_dir, sid, f"ill{n}.png")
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
        errors.append(f"insert placements want 14 exact, mismatch sids={mism}: "
                      f"got { {s: ins_hits.get(s) for s in mism} } "
                      f"want { {s: want_ins.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in ins_hits.values())}")
    small_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "small"}
    sect_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "sect-special"}
    if len(small_uniq) != 11:
        errors.append(f"small unique want 11, got {len(small_uniq)}: {sorted(small_uniq)}")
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
    if len(all_hits) != 34 or len(set(all_hits)) != 31:
        errors.append(f"IMAGE inventory want 34 placements/31 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    print(f"p4: media insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/11")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/34 sects match={illstrat_ok}")
    print(f"p4: bow census47 fire-source={len(FIRE_SOURCE)} erase-target={len(ERASE_TARGET)} "
          f"draw={len(DRAW_SECTS)} result={len(RESULT_SECTS)} take={len(TAKE_SECTS)} "
          f"shop={len(SHOP_SECTS)} fp={len(FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} (BOW1=6 BOW3=0 BOW2=0) "
          f"loud spend prints new7")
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
