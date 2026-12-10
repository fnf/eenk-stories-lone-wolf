#!/usr/bin/env python3
"""P4 danger/notice + media + bow-strict for Book 19 (idempotent).

One file, three sectioned passes (B16 split these across its P5/P6/P9;
B19 P5 is reserved for the formal discipline-gate audit, so the B16
danger/media/bow mechanisms are mirrored here in the B17/B18 P4 order:
bow explicit ops, danger suffixes, media inserts, then combined
fail-loud audits).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers;
danger labels are regex-captured, never copied).

Danger/notice (B17/B18 P4 code-state method, post-P3 generated graph):
- Terminals 10 verified: 9 pure death (game_over only, 0 sect diverts,
  0 choices) [89,93,158,221,222,242,269,301,303] + sect350 victory
  (-> END only).
- Danger 5 legs/5 knots at P4 stage (ungated choice -> pure death
  terminal): 18->242 + 177->269 + 252->303 (numbered-puzzle
  incorrect/cannot legs; B16 sect235 precedent -- kept ungated-coded
  with the generic (Danger!) suffix) + 75->221 + 340->221 (identical
  post-combat loss-report legs; B15 sect209 factual-leg precedent --
  declinable-coded, 0 diverts changed, B18 P4 shape via lw_ops
  add_danger). Live siblings all code-ungated at P4 (Answer legs
  23/130/60; Inflict-equal-or-greater legs 163 x2). (R1 supersession:
  sects75/340 coded combat_capped at P1 -- their 221 legs are now
  forced loss branches, danger census drops to 3 legs below.)
- Notice 0 coded (B13/B15/B16/B17/B18 precedent: no candidate passes
  the single-item test, none invented). Candidates checked: the 5
  danger knots above (every live sibling code-ungated at P4, never
  gated by a single item) + forced RNT branches below (0 choice legs
  each). No knot with choices lacks an ungated choice (all-choice-
  gated knots 0 at P4 stage); notice_texts {} locked.
- Closure (full-graph scan): the 9 death terminals only, extra 0
  (no coded intermediate). 0 choice legs to non-terminal death-only
  knots, 0 all-choice-to-death knots, 0 self-loop/2-cycle traps into
  the death set, self-loops 0 (re-derived live at P4).
- Skips: gated-coded choice legs -> pure death 0 (19 gated divert
  legs pre-P4, all P2-coded + 8 P4 bow-strict legs below = 27 at P4
  stage, none death-targeted; P5 gate audit owns the rest) + forced
  non-choice RNT branches -> pure death 5 (48/158, 79/301, 120/222,
  156/93, 226/89; combat-win forced branches to death 0) + forced
  combat-win branches -> victory 350 x5 (3/350, 111/350, 123/350,
  162/350, 201/350, non-choice) + victory single.

Media (B17/B18 P4 method):
- 41 maintext <figure> placements = 20 large illN + 21 small + 0
  sect-png specials; 34 distinct inline PNGs. Large ills already via
  draft, verified 1:1 fail-loud (ill1-20 -> sect
  27/34/44/74/80/109/116/128/162/193/207/213/238/240/276/280/310/324/
  331/343; placement + PNG present + source byte-identity 20/20;
  calibration source-K == Ink prose-before-IMAGE 20/20). Source PNG
  inventory 72 files vs B18 70: bsword.png + small13.png + small14.png
  IN, qurtstff.png OUT; frontmatter-only figures
  (action/crtable/map/random/discplnz/equipmnt/illN pages)
  display-only, not copied.
- Small: 21 placements/14 unique (small1 x3 28/173/256, small7 x3
  215/285/297, small9/small10/small8 x2 each, rest x1) inserted at
  figure position (para-count) + PNG copy to build/full. K == source
  maintext <p>-before-<figure> count (K1 x13, K2 x7, K3 x1 sect252).
- illstrat.htm 41 sect hrefs (first 20 = large sects in ill order,
  next 21 = sorted small-placement sects) match the per-section
  figure scan exactly, mismatches 0 (fail-loud checked here).
- Cover: draft EPUB cover-fit 480x800 in build/full (EPUB cover
  600x800; cover_src cover.jpg fallback name only); packaging is NOT
  pipeline (shared tools/package_media.py --book 19 --check run at
  P4 as in B17/B18 P4; the with-media build is deferred to P6 because
  build.py stays manual-only until the P5/P6 templates are
  re-derived; landed at P6).

Bow (B17/B18 P4 method re-derived for B19 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 57 sects
  (maintext == full-text, diff 0), disjoint partition asserted:
  FIRE_SOURCE 8 [9,17,51,68,70,134,172,309] (source condition =
  possess/have Bow + wish to use it -> 106 x3 / 196 x2 / 136 x2 /
  87 x1; 3 repeated hub templates: 9/17/172 identical choice sets,
  51/68 identical, 70/309 identical) + COMBO_SOURCE 6
  [6,62,220,257,312,338] (Bow+discipline+rank choice legs -> 209 x2 /
  138 x4; discipline+rank components are P5 formal-audit legs -- bow
  arithmetic at their targets coded here arrival-based, B18 sect297/
  sect334 shape; combo legs themselves stay code-open at P4) +
  ERASE_TARGET 6 [87,106,136,138,196,209] (release knots narrate the
  loosed player shot: pure targets 87/106/136/196 + combo targets
  138/209; entry erase per equipmnt rule \"must possess a Quiver
  and at least one Arrow; each time the Bow is used, erase an
  Arrow\" -- B17/B18 entry-erase shape; sect136 delta: source
  looses TWO arrows with an explicit reduce-by-2 sentence x1, all
  other targets sect-local erase sentences 0, re-verified P4) +
  RESULT 3 [44,299,322] (RNT outcomes of release knot 87; spend
  already paid at 87 entry) + TAKE 2 [90,149] (sect90 capped
  2-Arrow take + sect149 armoury Arrows(6)/Quiver takes; P2-coded)
  + FP 32 [8,11,15,19,36,47,54,82,83,86,94,97,105,108,126,133,152,
  179,180,197,219,231,236,238,253,255,266,272,277,300,317,320]
  (enemy/other arrows x23 incl. enemy-bow knots 83/179/219/231/277
  + verb-bow x4 [238,255,272,300] + arrow-word scenery/hub-prose
  x5). SPECIAL 0; SHOP 0 (B19 has 0 gold transactions per p2-gold;
  sect339 is a meal knot, no buy/sell bow lines -- B18 shop339
  cross-check has no B19 analogue).
- Pure fire legs gated strict x8, generic labels relabelled
  [Fire your Bow.] x8, 0 diverts changed: BOW1 strict (R3: BOW2 x2 labelled [Fire your Bow (2 Arrows).])
  {b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1}
  x6 (9->106, 17->106, 172->106, 51->196, 68->196, 134->87) + BOW2
  strict {b19_bow_held() == 1 and b19_has_quiver == 1 and
  b19_arrows >= 2} x2 (70->136, 309->136; two-arrow source sentence
  at target 136); BOW3 x0. Open fallback siblings kept ungated at
  all 8 pure sources (9/17/172->20, 51/68->114, 70/309->82,
  134->127). Discipline siblings stay open/code-ungated at P4
  (sect9 Magi/KaiAlchemy legs P2-gated at sect9 only, open at
  17/172; sect51/68 Grand Crown leg 43 + sect70/309 KaiAlchemy/
  Magi legs 277/219 are P5 audit legs); combo legs (->138/->209)
  stay open at P4 (P5 formal audit owns the full
  bow+discipline+rank conditions).
- Entry erases 0-safe loud b19_use_arrow (\"Fired 1 Arrow. Arrows:
  {n}.\") x5 targets + double-spend (\"Fired 2 Arrows...\") x1
  target 136 (two calls, B15 sect180 shape): 87 before its RNT
  roll, 106/196/138/209 before their diverts, 136 (spend 2) before
  its divert. Inbound sets asserted: 106 [9,17,172], 196 [51,68],
  136 [70,309], 87 [134], 138 [62,220,257,338], 209 [6,312],
  results 44/299/322 [87]. FIRE_SOURCE/COMBO_SOURCE/RESULT/TAKE/FP
  knots erase-free (no double-deduct).
- GWM-Bow: 1 RNT modifier sect in B19: sect87 Grand
  Weaponmastery (with Bow) +5 same-sentence scan x1/350, coded at
  P1 via b19_gwm_bow() with exactly 1 knot call site asserted here
  (sect87 is also a P4 release-erase knot); picker labels
  [Bow (RNT +5)] in rules.ink held. No bow-combat sects coded
  (release knots drop the Bow for the follow-on scenes; plain P1
  calls held).
- Silver Bow of Duadon: 0 in-sect mentions (phrase scan 0/350) ->
  no offer/swap helper added; P3 sync verified here with NO
  rules.ink change (b19_bow_held bow-or-silver term, weapons_total
  formulas x2 identical, VAR x1, quiver+arrows=6 wizard grants
  paired x2, 0 sect-knot Silver Bow choice lines). Silver-only
  shooters satisfy every BOW1/BOW2 gate and spend via
  b19_use_arrow. Cross-checks asserted: NO B19 confiscation knots
  (B18 sects236/290/335 shape has no analogue; p2-gold) -- the sole
  plain-Bow erase bookwide is the sect154 P2 wielded-weapon proxy
  (Bow first, NOT recoded at P4: destruction, not firing; no arrow
  spend there, arrows/quiver retained, Silver Bow survives the
  proxy as it is not a LIST weapon -- no double-consumption with
  P4 firing spends). LOUD edge: sect90 Arrows can be taken without
  ever holding a Quiver, so the BOW1/BOW2 quiver term (equipmnt
  must-possess-Quiver rule) can refuse a bow+arrows-no-quiver
  shooter; every pure fire source keeps its open fallback, so this
  is a route refusal, never a softlock.
- Danger legs preserved ungated-by-bow; 0 bow-gated legs target a
  pure-death terminal. Rules.ink unchanged at P4 (helpers
  b19_use_arrow/b19_bow_held/b19_gwm_bow already present P1/P3).

Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Idempotent: bow explicit ops skip knots containing `// P4:`; danger pass
skips legs already carrying (Danger!); media insert pass skips knots
containing the IMAGE line. Fails loudly (exit 1) if any expected pattern
is missing or any census drifts. Stage-local note (B17/B18 semantics):
the danger/all-gated/combo-open censuses describe the P4-stage code
state (pre-P5 gates); a rerun on post-P5 chunks would rightly drift --
rerun at the P4 stage, as with B17/B18. TODO held at P4: immunity16 /
temp-mods2 / evade-rounds1 = 19 (P5-owned, asserted exact).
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
BOOK19 = HERE.parent
FULL = BOOK19 / "build" / "full"
CHUNKS = book_paths(BOOK19).chunks
RULES = BOOK19 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# Bespoke danger map: sid -> pure-death divert target(s). 3 legs/3 knots
# (puzzle-incorrect x3 B16 sect235 shape; live siblings code-ungated at
# P4; gated/forced/RNT/combat/victory skips in docstring; 0 notice legs,
# B13/B15/B16/B17/B18 precedent). R1: sects75/340 post-combat legs left
# the map (combat_capped forced branches at P1, now in FORCED_DEATH).
DANGER_MAP = {18: 242, 177: 269, 252: 303}

# Pure death terminals (game_over only) + the single victory terminal.
DEATH_TERMS = [89, 93, 158, 221, 222, 242, 269, 301, 303]
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate): none in B19 (the
# full-graph closure is exactly the 9 death terminals; re-derived live).
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice RNT branches (5) to pure death terminals
# (skipped, unmarked) + R1 capped loss branches sects75/340->221
# (skipped, unmarked); forced combat-win branches to victory 350 x5
# (skipped, unmarked); combat-win to death 0.
FORCED_DEATH = [(48, 158), (75, 221), (79, 301), (120, 222), (156, 93), (226, 89), (340, 221)]
FORCED_VICTORY = [(3, 350), (111, 350), (123, 350), (162, 350), (201, 350)]

# Notice legs (ungated pure-death choice, sole safe sibling gated by a
# single possession/item gate): none at P4 (all 3 final danger knots
# have code-ungated live siblings -> danger coded; R1: sects75/340
# became capped forced branches, P4-stage census was 5).
NOTICE_MAP = {}

# ---------------------------------------------------------------- bow
BOW1 = "{b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1}"
BOW2 = "{b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 2}"

# Bow census (raw word-boundary scan = 57 sects; disjoint, union asserted).
BOW57 = [6, 8, 9, 11, 15, 17, 19, 36, 44, 47, 51, 54, 62, 68, 70, 82, 83,
         86, 87, 90, 94, 97, 105, 106, 108, 126, 133, 134, 136, 138, 149,
         152, 172, 179, 180, 196, 197, 209, 219, 220, 231, 236, 238, 253,
         255, 257, 266, 272, 277, 299, 300, 309, 312, 317, 320, 322, 338]
FIRE_SOURCE = [9, 17, 51, 68, 70, 134, 172, 309]
COMBO_SOURCE = [6, 62, 220, 257, 312, 338]
ERASE_TARGET = [87, 106, 136, 138, 196, 209]
RESULT_SECTS = [44, 299, 322]
TAKE_SECTS = [90, 149]
SHOP_SECTS = []
FP_SECTS = [8, 11, 15, 19, 36, 47, 54, 82, 83, 86, 94, 97, 105, 108, 126,
            133, 152, 179, 180, 197, 219, 231, 236, 238, 253, 255, 266,
            272, 277, 300, 317, 320]

# Pure fire legs gated at P4: (source sid, target, strict form).
# BOW1 x6 + BOW2 x2 (two-arrow source sentence at target 136), BOW3 x0.
FIRE_LEGS = [(9, 106, BOW1), (17, 106, BOW1), (172, 106, BOW1),
             (51, 196, BOW1), (68, 196, BOW1), (134, 87, BOW1),
             (70, 136, BOW2), (309, 136, BOW2)]

# Combo bow+discipline+rank legs: code-open at P4 (P5 formal audit).
COMBO_LEGS = [(6, 209), (312, 209), (62, 138), (220, 138), (257, 138),
              (338, 138)]

# Sole inbound sets for erase targets + result knots.
EXPECTED_INBOUND = {106: [9, 17, 172], 196: [51, 68], 136: [70, 309],
                    87: [134], 138: [62, 220, 257, 338],
                    209: [6, 312], 322: [87], 44: [87], 299: [87]}

# Open fallback sibling (target) kept ungated at every pure fire source.
FALLBACKS = {9: 20, 17: 20, 172: 20, 51: 114, 68: 114, 70: 82, 309: 82,
             134: 127}

# Sole plain-Bow erase bookwide (sect154 P2 wielded proxy, NOT recoded).
PROXY_SECT = 154

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 27, 2: 34, 3: 44, 4: 74, 5: 80, 6: 109, 7: 116, 8: 128,
    9: 162, 10: 193, 11: 207, 12: 213, 13: 238, 14: 240, 15: 276,
    16: 280, 17: 310, 18: 324, 19: 331, 20: 343,
}

# Insert figures: sid -> (file, fig_after Kth prose para, kind).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source maintext <p> count before the <figure> in sect*.htm
# (B16-calibrated method; B19-calibrated on draft large ills in audit).
# Small: 21 placements / 14 uniques (small1 x3 28/173/256, small7 x3
# 215/285/297, small8/small9/small10 x2, rest x1; all small1-14 present).
# Sect specials: 0 (census-verified, fail-loud scan below).
INSERT_MAP = {
    21: ("small10.png", 1, "small"),
    28: ("small1.png", 2, "small"),
    31: ("small9.png", 1, "small"),
    46: ("small11.png", 1, "small"),
    50: ("small12.png", 2, "small"),
    112: ("small14.png", 1, "small"),
    120: ("small8.png", 2, "small"),
    140: ("small9.png", 2, "small"),
    173: ("small1.png", 1, "small"),
    177: ("small3.png", 2, "small"),
    215: ("small7.png", 2, "small"),
    230: ("small2.png", 1, "small"),
    239: ("small6.png", 2, "small"),
    252: ("small4.png", 3, "small"),
    256: ("small1.png", 1, "small"),
    285: ("small7.png", 1, "small"),
    297: ("small7.png", 1, "small"),
    304: ("small13.png", 1, "small"),
    312: ("small10.png", 1, "small"),
    334: ("small5.png", 1, "small"),
    344: ("small8.png", 1, "small"),
}


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b19_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b19_arrows}.**\n"
            + "}\n")


def erase2_block(sid, note):
    # B15 sect180 double-spend shape: two calls, both/partial prints.
    return ("// P4: arrow erase entry (%s; 0-safe, 2 arrows)\n" % note
            + "~ temp fired%da = b19_use_arrow()\n" % sid
            + "~ temp fired%db = b19_use_arrow()\n" % sid
            + "{ fired%da == 1 and fired%db == 1:\n" % (sid, sid)
            + "    **Fired 2 Arrows. Arrows: {b19_arrows}.**\n"
            + "}\n"
            + "{ fired%da + fired%db == 1:\n" % (sid, sid)
            + "    **Fired 1 Arrow. Arrows: {b19_arrows}.**\n"
            + "}\n")


P1_87_LINE = ("// P1: GWM-with-Bow+5 <=4->322 <=9->44 else->299 "
              "(boring silent)\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess/have Bow + wish to use it) -> strict form
    # + Fire your Bow. label. BOW1 x6, BOW2 x2 (target 136 looses two
    # arrows per its source sentence).
    fire_notes = {
        9: ("gated from ungated Use-it to held+quiver+arrow; Magi/"
            "KaiAlchemy siblings P2-gated here, open at 17/172 (P5)"),
        17: ("gated from ungated Use-it to held+quiver+arrow; "
             "Magi/KaiAlchemy discipline siblings untouched (P5 audit)"),
        172: ("gated from ungated Use-it to held+quiver+arrow; "
              "Magi/KaiAlchemy discipline siblings untouched (P5 audit)"),
        51: ("gated from ungated Use-it to held+quiver+arrow; "
             "Grand Crown discipline leg 43 untouched (P5 audit)"),
        68: ("gated from ungated Use-it to held+quiver+arrow; "
             "Grand Crown discipline leg 43 untouched (P5 audit)"),
        134: ("gated from ungated Use-it to held+quiver+arrow; "
              "KaiAlchemy leg 14 P2-gated"),
        70: ("gated from ungated Use-it to held+quiver+2 arrows "
             "(source looses two arrows at 136); KaiAlchemy/Magi "
             "siblings 277/219 untouched (P5 audit)"),
        309: ("gated from ungated Use-it to held+quiver+2 arrows "
              "(source looses two arrows at 136); KaiAlchemy/Magi "
              "siblings 277/219 untouched (P5 audit)"),
    }
    fire_old = {}
    for sid in (9, 17, 172):
        fire_old[sid] = "+ [Use it.] **Use it.** -> sect106"
    for sid in (51, 68):
        fire_old[sid] = "+ [Use it.] **Use it.** -> sect196"
    fire_old[134] = "+ [Use it.] **Use it.** -> sect87"
    fire_old[70] = "+ [Use it (3).] **Use it (3).** -> sect136"
    fire_old[309] = "+ [Use it (3).] **Use it (3).** -> sect136"
    for sid, tgt, form in FIRE_LEGS:
        strict = "held+quiver+arrow" if form == BOW1 else "held+quiver+2arrows"
        # R3: BOW2 legs spend 2 Arrows at sect136 -- name the cost.
        blabel = ("Fire your Bow (2 Arrows)." if form == BOW2
                  else "Fire your Bow.")
        new = ("// P4: Bow strict %s (%s); fallback %d open\n"
               % (strict, fire_notes[sid], FALLBACKS[sid])
               + "+ %s [%s] **%s** -> sect%d"
               % (form, blabel, blabel, tgt))
        add(sid, ("str", fire_old[sid], new))
    # Entry erases at the six release knots (equipmnt erase-per-use
    # rule; B17/B18 entry-erase shape, arrival-based at combo targets
    # per B18 sect297/sect334 precedent).
    add(87, ("str", P1_87_LINE,
             erase_block(87, "sole 134 pure-fire inbound; before RNT roll")
             + P1_87_LINE))
    add(106, ("str", "-> sect207\n",
              erase_block(106, "pure-fire inbound 9/17/172; before divert to sect207")
              + "-> sect207\n"))
    add(136, ("str", "-> sect202\n",
              erase2_block(136, "pure-fire inbound 70/309; two-arrow source sentence; before divert to sect202")
              + "-> sect202\n"))
    add(138, ("str", "-> sect204\n",
              erase_block(138, "combo inbound 62/220/257/338 (P5-gated legs); before divert to sect204")
              + "-> sect204\n"))
    add(196, ("str", "-> sect90\n",
              erase_block(196, "pure-fire inbound 51/68; before divert to sect90")
              + "-> sect90\n"))
    add(209, ("str", "-> sect21\n",
              erase_block(209, "combo inbound 6/312 (P5-gated legs); before divert to sect21")
              + "-> sect21\n"))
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
    cfg = json.loads((BOOK19 / "book.json").read_text(encoding="utf-8"))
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
    # Phase A: explicit bow PATCHES (pure fire legs + entry erases).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 19 first (then enrich_p1, enrich_p2, enrich_p3)")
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
            if ln and ("b19_bow_held" in ln or "b19_has_quiver" in ln
                       or "b19_arrows" in ln):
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
    want_forced_victory = set(FORCED_VICTORY)
    got_choice, got_forced, got_forced_victory = set(), set(), set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("//"):
                continue
            for m in re.finditer(r"->\s*sect(\d+)", s):
                t = int(m.group(1))
                if t in DEATH_TERMS:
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
    # Death-only closure: death terminals only (extra 0 in B19).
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
    expect_divs = {18: [23, 242], 177: [130, 269], 252: [60, 303],
                   75: [163, 221], 340: [163, 221]}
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
    census = (FIRE_SOURCE + COMBO_SOURCE + ERASE_TARGET + RESULT_SECTS
              + TAKE_SECTS + SHOP_SECTS + FP_SECTS)
    if sorted(census) != BOW57 or len(census) != len(set(census)):
        errors.append("bow census partition != raw57 (bug)")
    for sid in BOW57:
        if sid not in tables:
            errors.append(f"sect{sid} bow-census knot missing")
    inbound = {}
    for sid, k in tables.items():
        for m in re.finditer(r"-> sect(\d+)", k):
            inbound.setdefault(int(m.group(1)), set()).add(sid)
    for tgt, want in sorted(EXPECTED_INBOUND.items()):
        if sorted(inbound.get(tgt, ())) != want:
            errors.append(f"sect{tgt} inbound want {want}, got {sorted(inbound.get(tgt, ())) }")
    for sid, tgt, form in FIRE_LEGS:
        ln = choice_line(tables.get(sid, ""), tgt)
        if not ln:
            errors.append(f"sect{sid} fire divert {tgt} missing (no-divert rule)")
            continue
        if ("b19_bow_held() == 1" not in ln or "b19_has_quiver == 1" not in ln):
            errors.append(f"sect{sid} Bow strict gate missing on line (->sect{tgt})")
        if form == BOW1 and "b19_arrows >= 1" not in ln:
            errors.append(f"sect{sid} BOW1 arrows>=1 missing (->sect{tgt})")
        if form == BOW1 and "b19_arrows >= 2" in ln:
            errors.append(f"sect{sid} BOW1 leg wrongly arrows>=2 (->sect{tgt})")
        if form == BOW2 and "b19_arrows >= 2" not in ln:
            errors.append(f"sect{sid} BOW2 arrows>=2 missing (->sect{tgt})")
        k = tables.get(sid, "")
        want_label = ("[Fire your Bow (2 Arrows).]" if form == BOW2
                      else "[Fire your Bow.]")
        if want_label not in k:
            errors.append(f"sect{sid} Fire verb label missing "
                          f"(want {want_label}; R3 BOW2 names 2-Arrows cost)")
    # Firing-gate scan scoped to pure fire sources: >=3 x0 everywhere;
    # >=2 only on the two BOW2 legs (70/309 -> 136).
    n3 = sum(tables.get(s, "").count("b19_arrows >= 3") for s in FIRE_SOURCE)
    n2 = sum(tables.get(s, "").count("b19_arrows >= 2") for s in FIRE_SOURCE)
    if n3 != 0 or n2 != 2:
        errors.append(f"bow firing gates want >=3 x0 and >=2 x2 (70/309 BOW2 legs), got >=3 x{n3} >=2 x{n2}")
    # Ungated Use-it legs must be gone at pure fire targets.
    for sid, tgt, _form in FIRE_LEGS:
        k = tables.get(sid, "")
        if ("+ [Use it.] **Use it.** -> sect%d" % tgt) in k:
            errors.append(f"sect{sid} ungated Use-it leg remains (want strict form)")
        if ("+ [Use it (3).] **Use it (3).** -> sect%d" % tgt) in k:
            errors.append(f"sect{sid} ungated Use-it (3). leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b19_bow_held" in ln or "b19_has_bow" in ln
              or "b19_has_quiver" in ln or "b19_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Combo legs stay code-open at P4 (full condition is P5 audit scope).
    for sid, tgt in COMBO_LEGS:
        ln = choice_line(tables.get(sid, ""), tgt)
        if not ln:
            errors.append(f"sect{sid} combo divert {tgt} missing (no-divert rule)")
        elif ("b19_bow_held" in ln or "b19_has_quiver" in ln
              or "b19_arrows" in ln):
            errors.append(f"sect{sid} combo leg {tgt} bow-gated at P4 (want open, P5 audit)")
    # Spend-1 targets: exactly 1 call, loud print, temp name.
    for sid in (87, 106, 138, 196, 209):
        k = tables.get(sid, "")
        if k.count("b19_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
    # Spend-2 target 136 (two-arrow source sentence): exactly 2 calls.
    k136 = tables.get(136, "")
    if (k136.count("b19_use_arrow()") != 2 or "fired136a =" not in k136
            or "fired136b =" not in k136 or "Fired 2 Arrows. Arrows:" not in k136
            or "Fired 1 Arrow. Arrows:" not in k136):
        errors.append("sect136 arrow erase want 2x fired136a/b 0-safe loud (spend 2)")
    for sid in (FIRE_SOURCE + COMBO_SOURCE + RESULT_SECTS + TAKE_SECTS
                + FP_SECTS):
        if "b19_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (non-release knot)")
    # P1 anchor retained at the anchored release knot (p1 idempotence anchor).
    if P1_87_LINE.strip() not in tables.get(87, ""):
        errors.append("sect87 P1 anchor line missing (p1 idempotence anchor)")
    # Sect154 wielded proxy cross-check (P2-coded, NOT recoded at P4):
    # Bow-class-first destruction held (plain Bow, then Silver Bow),
    # Armory LIST incl. BoneSword, no firing spend, no quiver/arrow erase.
    k154 = tables.get(PROXY_SECT, "")
    if "~ b19_has_bow = 0" not in k154 or "**Bow destroyed.**" not in k154.replace('""', ""):
        errors.append("sect154 wielded-proxy Bow-first destroy missing (P2 held)")
    if "b19_use_arrow()" in k154:
        errors.append("sect154 wielded proxy wrongly spends an arrow at P4 (destruction, not firing)")
    if "~ b19_has_silver_bow = 0" not in k154 or "**Silver Bow destroyed.**" not in k154.replace('""', ""):
        errors.append("sect154 wielded-proxy Silver Bow destroy missing (R2 pool fix)")
    if "weapons ? BoneSword" not in k154 or "**BoneSword destroyed." not in k154.replace('""', ""):
        errors.append("sect154 wielded-proxy BoneSword destroy missing (R2 pool fix)")
    if "b19_has_quiver = 0" in k154 or "b19_arrows = 0" in k154:
        errors.append("sect154 wrongly erases Quiver/Arrows (P2 keep ruling)")
    n_bow_erase = sum(k.count("~ b19_has_bow = 0") for k in tables.values())
    if n_bow_erase != 1:
        errors.append(f"plain-Bow erase sites bookwide want exactly 1 (sect154 proxy), got {n_bow_erase}")
    # Shop cross-check: B19 has none (0 gold transactions; sect339 is a
    # forced-meal knot with no bow buy/sell lines and no arrow spend).
    k339 = tables.get(339, "")
    if "b19_use_arrow()" in k339 or "Sell Bow" in k339 or "Buy Bow" in k339:
        errors.append("sect339 wrongly carries shop bow txns/spend (B19 shop census 0)")
    # Erase positions: 87 before its RNT roll; plain targets before diverts.
    k87 = tables.get(87, "")
    if not (0 <= k87.find("fired87 =") < k87.find("~ temp roll = roll_rnt()")):
        errors.append("sect87 arrow erase not before RNT roll")
    for sid, tgt in [(106, 207), (136, 202), (138, 204), (196, 90), (209, 21)]:
        k = tables.get(sid, "")
        anchor = f"fired{sid} =" if sid != 136 else "fired136a ="
        if not (0 <= k.find(anchor) < k.find("-> sect%d" % tgt)):
            errors.append(f"sect{sid} arrow erase not before divert to sect{tgt}")
    # Exactly 1 GWM-Bow RNT sect in B19 (sect87, P1-coded +5).
    n_gwm_knots = sum(k.count("b19_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 1 or tables.get(87, "").count("b19_gwm_bow()") != 1:
        errors.append(f"GWM-Bow knot call sites want exactly 1 (sect87), got {n_gwm_knots}")
    # Result diverts preserved (no-divert rule).
    for sid, tgt in [(44, 5), (299, 5), (322, 5)]:
        if ("-> sect%d" % tgt) not in tables.get(sid, ""):
            errors.append(f"sect{sid} result divert {tgt} missing (no-divert rule)")
    # Silver Bow sync (rules-side, P3; verified here, no rules change).
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b19_bow_held() ===")
    hb_end = rules.find("=== function b19_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b19_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b19_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b19_has_bow + b19_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b19_has_silver_bow = 0") != 1:
        errors.append("rules.ink b19_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 occurrences (2 picker lines)")
    if rules.count("~ b19_arrows = 6") != 2 or rules.count("~ b19_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (wizard invariant; sect90 no-quiver edge LOUD in docstring)")
    if rules.count("function b19_gwm_bow") != 1:
        errors.append("rules.ink b19_gwm_bow helper want x1 (1 knot call site sect87)")
    n_silver_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_silver_choices += 1
    if n_silver_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_silver_choices}")
    # No bow-gated leg targets a pure-death terminal.
    for sid, tgt, _form in FIRE_LEGS:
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
    if total_census != 41:
        errors.append(f"source census total want 41 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B19 census), got {sectpng}")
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
        errors.append(f"insert placements want 21 exact, mismatch sids={mism}: "
                      f"got { {s: ins_hits.get(s) for s in mism} } "
                      f"want { {s: want_ins.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in ins_hits.values())}")
    small_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "small"}
    sect_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "sect-special"}
    if len(small_uniq) != 14:
        errors.append(f"small unique want 14, got {len(small_uniq)}: {sorted(small_uniq)}")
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
    if len(all_hits) != 41 or len(set(all_hits)) != 34:
        errors.append(f"IMAGE inventory want 41 placements/34 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    print(f"p4: media insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/14")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/41 sects match={illstrat_ok}")
    print(f"p4: bow census57 fire-source={len(FIRE_SOURCE)} combo-source={len(COMBO_SOURCE)} "
          f"erase-target={len(ERASE_TARGET)} result={len(RESULT_SECTS)} take={len(TAKE_SECTS)} "
          f"shop={len(SHOP_SECTS)} fp={len(FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} (BOW1=6 BOW2=2 BOW3=0) "
          f"combo legs deferred P5={len(COMBO_LEGS)} loud spend prints new7arrowEvents")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    want_todo = {"immunity": 16, "temp-mods": 2, "evade-rounds": 1}
    if dict(sorted(counts.items())) != want_todo:
        errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want {want_todo}, P5-deferred held)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
