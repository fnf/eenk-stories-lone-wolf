#!/usr/bin/env python3
"""P4 danger/notice + media + bow-strict for Book 20 (idempotent).

One file, three sectioned passes (B19 P4 method re-derived for B20
numbers): bow explicit ops, danger suffixes (+1 notice insert), media
inserts, then combined fail-loud audits.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers;
danger labels are regex-captured, never copied).

Danger/notice (B19 P4 code-state method, post-P3 generated graph):
- Terminals 19 verified: 17 pure death (game_over only, 0 sect diverts,
  0 choices) [25,55,56,96,126,128,136,171,172,189,209,231,241,262,289,
  325,346] + sect13 paged death (game_over + P2 Continue paging only,
  0 sect diverts) + sect350 victory (-> END only).
- Danger 25 legs/15 knots at P4 stage (ungated choice -> death
  terminal): secret-name wrong guesses sects5/71->171,56 + sects
  15/39/44/83/153/319/328->96,289 (x2 legs each) + ring-trap pickups
  sects28/249->128 + nest choices sects70/77->209 + sect105->13,126
  (paged13 + pure126) + sect276->325 (choose-not leg). Live siblings
  all code-ungated at P4 (correct names 105/311, refuse 20, search
  213, hide 185, amulet 139, disciplines 281/48 P5-owned) -> danger
  coded with the generic (Danger!) suffix.
- Notice 1 coded (B14 sect239/B11 sect234 pattern, first B20 notice):
  sect239->172 (ungated incorrect leg to pure death; sole live
  sibling Answer10 gated by the single Kunae Ring possession, P2) ->
  entry warning print, leg kept ungated/unmarked, notice_texts
  {239: "without the Kunae Ring"} locked. Direct game_over choice
  legs sects297/338 (->game_over, safe sibling gated on 3 items)
  skipped (no sect target; multi-item gate fails the notice test).
- Closure (full-graph scan): the 18 death terminals (17 pure + paged
  13) only, extra 0 (no coded intermediate). 0 choice legs to
  non-terminal death-only knots, 0 all-choice-to-death knots,
  0 self-loop/2-cycle traps into the death set. All-choice-gated
  knots 2 at P4 (sects186 END-partition + 261 edged-partition,
  exhaustive P2 pairs; B19 P4 stage had 0 -- B20 delta logged).
- Skips: gated-coded choice legs -> pure death 0 (P2/P3 gates + P4
  bow legs below, none death-targeted) + forced non-choice RNT
  branches to pure death x11 (6/346, 9/241, 37/262, 57/189, 66/25,
  133/262, 161/136, 166/231, 264/25, 317/25, 333/55) + forced
  branches to victory 350 x2 (52/350, 108/350, non-choice) + victory
  single. END-loss census cross-checked in audits (P2 deterministic
  losses sects24-3/138-4/167-4/181-2/212-2/236-2/245-2/304-1 +
  sect244-4 coded as lw_end decrements; meals sects88/95/158/196/204
  via b20_require_meal; combat/RNT expectations QA-locked at P1).

Media (B19 P4 method):
- 47 maintext <figure> placements = 20 large illN + 27 small + 0
  sect-png specials; 32 distinct inline PNGs. Large ills already via
  draft, verified 1:1 fail-loud (ill1-20 -> sect
  4/32/46/64/74/94/111/127/170/179/188/200/211/218/243/272/280/290/
  301/318; placement + PNG present + source byte-identity 20/20;
  calibration source-K == Ink prose-before-IMAGE 20/20). Source PNG
  inventory 71 files; qurtstff.png present but frontmatter-only
  (equipmnt Quarterstaff kit icon) with 0 sect placements ->
  display-only, NOT copied and NOT packed (no IMAGE warrant; B19
  frontmatter precedent -- logged deviation for parent/QA-GATE).
- Small: 27 placements/12 unique (small4 x7, small9 x5, small1 x4,
  small10/small11 x2, rest x1; all small1-12 present) inserted at
  figure position (para-count) + PNG copy to build/full.
  K == source maintext <p>-before-<figure> count.
- illstrat.htm: Primary 20 sect hrefs = large sects in ill order
  (exact); Secondary 12 sect hrefs = one representative placement
  per distinct small file (2/small9, 6/small1, 23/small10, 50/small6,
  60/small12, 84/small4, 104/small11, 139/small5, 155/small3,
  270/small7, 311/small2, 314/small8), each verified against the
  per-section figure scan (32 hrefs = 32 distinct images; the index
  is representative, not per-placement -- B20 delta vs B19's 41).
- Cover: draft EPUB cover-fit 480x800 in build/full (EPUB cover;
  cover_src cover.jpg fallback name only); packaging is NOT pipeline
  (shared tools/package_media.py --book 20 --check run at P4 as in
  B19 P4; the with-media build is deferred to P6).

Bow (B19 P4 method re-derived for B20 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver/shaft/shafts scan:
  21 sects maintext == full-text (diff 0; ingest bow signal 20 =
  same set minus sect100 mineshaft FP), disjoint partition asserted:
  FIRE_SOURCE 3 [142,200,321] (source condition = possess/have Bow
  + wish to use it -> 317/336/51) + COMBO_SOURCE 1 [283] (ordered
  rank/rope/bow chain -> 271; bow term upgraded possession->strict
  at P4 per parent flag, rank/rope negatives P2-held; full combo
  audit stays P5) + GATE_TOOL 1 [190] (Arrow-possession tool gate
  ->244; no Bow involved) + ERASE_TARGET 5 [51,244,271,317,336]
  (release knots: 51/271/317 loose before their RNT rolls, 336
  explicit erase-this-Arrow sentence, 244 explicit erase-from-
  Quiver tool spend; entry erase per equipmnt rule "must possess
  a Quiver and at least one Arrow; each time the Bow is used,
  erase an Arrow" -- B19 entry-erase shape; sect271 narrates TWO
  loosed arrows before its RNT -> spend-2, B19 sect136 shape) +
  RESULT 4 [175,203,222,291] (RNT outcomes of 51/271; 175/203 spend
  paid at release, 222/291 own-text spends coded at R6) + TAKE 1 [260] (armoury Bow offer + capped Arrows(6)
  take, P2-coded) + FP 6 [13,100,126,216,250,314] (enemy arrows
  x3 [13,126,314] + mineshaft/dark-shaft words x1 [100] + hub
  complement prose x1 [216] + verb-bow x1 [250]). SPECIAL 0; SHOP 0.
- Pure fire legs gated strict x3, generic labels relabelled
  [Fire your Bow.] x3, 0 diverts changed: BOW1 strict
  {b20_bow_held() == 1 and b20_has_quiver == 1 and b20_arrows >= 1}
  x3 (142->317, 200->336, 321->51); combo bow leg BOW2-term strict
  {.. and b20_bow_held() == 1 and b20_has_quiver == 1 and
  b20_arrows >= 2} x1 (283->271; two-arrow narrative at 271).
  BOW3 x0. Open fallbacks kept ungated (142->9, 200->26, 321->287,
  283->30 neither-leg). Sect190 arrow gate held possession-form
  {b20_arrows > 0} (source = possess an Arrow; tool use, no bow/
  quiver term -- strict per source already; spend coded at 244).
  Discipline siblings stay open/code-ungated at P4 (sect216
  Kai-alchemy leg ->283 + sect336 GrandNexus/MagiMagic/KaiAlchemy
  legs are P5 audit legs).
- Entry erases 0-safe loud b20_use_arrow ("Fired 1 Arrow. Arrows:
  {n}.") x3 targets (51 before RNT roll, 317 before RNT roll, 336
  before its choices) + double-spend ("Fired 2 Arrows...") x1
  target 271 (two calls, before RNT roll) + bow-independent tool
  spend at 244 (direct decrement, "Used 1 Arrow. Arrows: {n}.",
  before the -4 END loss; b20_use_arrow requires a held bow and
  must not gate the slot spend). Inbound asserted: 317 [142],
  336 [200], 51 [321], 271 [283], 244 [190], 283 [216], results
  175/203 [51], 222/291 [271]. FIRE_SOURCE/COMBO_SOURCE/GATE_TOOL/
  RESULT 175/203/TAKE/FP knots erase-free (no double-deduct);
  RESULT 222/291 carry their own-text spends (R6).
- GWM-Bow: 2 RNT modifier sects in B20: sects51/271 Grand
  Weaponmastery (with Bow) +5 same-sentence scan x2/350, coded at
  P1 via b20_gwm_bow() with exactly 2 knot call sites asserted here
  (sects51/271 are also P4 release-erase knots); picker labels
  [Bow (RNT +5)] in rules.ink held. No bow-combat sects coded
  (release knots drop the Bow for the follow-on scenes).
- Silver Bow of Duadon: 0 in-sect mentions (phrase scan 0/350) ->
  no offer/swap helper added; P3 sync verified here with NO
  rules.ink change (b20_bow_held bow-or-silver term, weapons_total
  formulas x2 identical, VAR x1, quiver+arrows=6 wizard grants
  paired x2, 0 sect-knot Silver Bow choice lines). Silver-only
  shooters satisfy every BOW1/BOW2 gate and spend via
  b20_use_arrow. R6: sect260 Arrows take now records the Quiver
  if not held (enrich_p2, B18 form), closing this LOUD edge; the
  wizard Bow-without-Quiver warnings are thereby accurate.
- Danger legs preserved ungated-by-bow; 0 bow-gated legs target a
  death terminal. Rules.ink unchanged at P4 (helpers
  b20_use_arrow/b20_bow_held/b20_gwm_bow already present P1/P3).

Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Idempotent: bow/notice explicit ops skip knots containing `// P4:`;
danger pass skips legs already carrying (Danger!); media insert
pass skips knots containing the IMAGE line. Fails loudly (exit 1)
if any expected pattern is missing or any census drifts. Stage-
local note (B19 semantics): the danger/all-gated/combo censuses
describe the P4-stage code state (pre-P5 gates); a rerun on
post-P5 chunks would rightly drift -- rerun at the P4 stage, as
with B19. TODO held at P4: immunity19 / temp-mods14 = 33
(P5-owned, asserted exact).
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
BOOK20 = HERE.parent
FULL = BOOK20 / "build" / "full"
CHUNKS = book_paths(BOOK20).chunks
RULES = BOOK20 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# Bespoke danger map: sid -> pure/paged death divert target(s).
# 25 legs/15 knots (secret-name wrong guesses + ring traps + nest
# choices + puzzle-style incorrect legs; live siblings code-ungated
# at P4; gated/forced/direct-game_over skips in docstring; notice
# sect239 excluded here, coded separately).
DANGER_MAP = {
    5: [171, 56],
    15: [96, 289],
    28: 128,
    39: [96, 289],
    44: [96, 289],
    70: 209,
    71: [171, 56],
    77: 209,
    83: [96, 289],
    105: [13, 126],
    153: [96, 289],
    249: 128,
    276: 325,
    319: [96, 289],
    328: [96, 289],
}

# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [25, 55, 56, 96, 126, 128, 136, 171, 172, 189, 209, 231,
               241, 262, 289, 325, 346]
# Paged death terminal (game_over + P2 Continue choices only).
PAGED_DEATH_TERMS = [13]
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate): none in B20.
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice RNT branches (11) to death terminals (skipped,
# unmarked); forced branches to victory 350 x2 (skipped, unmarked).
FORCED_DEATH = [(6, 346), (9, 241), (37, 262), (57, 189), (66, 25),
                (133, 262), (161, 136), (166, 231), (264, 25),
                (317, 25), (333, 55)]
FORCED_VICTORY = [(52, 350), (108, 350)]

# Notice legs (ungated death choice, sole live sibling gated by a
# single possession/item gate): sect239->172 (Kunae Ring gate on the
# Answer10 sibling, P2). Entry warning coded as explicit patch.
NOTICE_MAP = {239: 172}
NOTICE_TEXT = "without the Kunae Ring"

# Direct ->game_over choice legs (skipped: no sect target; safe
# siblings gated on 3 items, not single-item notice test).
DIRECT_GAMEOVER_CHOICES = [(143, "game_over"), (257, "game_over"),
                           (297, "game_over"), (338, "game_over")]

# All-choice-gated knots at P4 (exhaustive P2 partition pairs).
ALL_GATED_KNOTS = [186, 261]

# ---------------------------------------------------------------- bow
BOW1 = "{b20_bow_held() == 1 and b20_has_quiver == 1 and b20_arrows >= 1}"
BOW2 = "{b20_bow_held() == 1 and b20_has_quiver == 1 and b20_arrows >= 2}"

# Bow census (raw word-boundary scan incl. shaft = 21 sects;
# disjoint, union asserted).
BOW21 = [13, 51, 100, 126, 142, 175, 190, 200, 203, 216, 222, 244, 250,
         260, 271, 283, 291, 314, 317, 321, 336]
FIRE_SOURCE = [142, 200, 321]
COMBO_SOURCE = [283]
GATE_TOOL = [190]
ERASE_TARGET = [51, 244, 271, 317, 336]
RESULT_SECTS = [175, 203, 222, 291]
TAKE_SECTS = [260]
SHOP_SECTS = []
FP_SECTS = [13, 100, 126, 216, 250, 314]

# Pure fire legs gated at P4: (source sid, target, strict form).
FIRE_LEGS = [(142, 317, BOW1), (200, 336, BOW1), (321, 51, BOW1)]

# Combo bow leg: strict bow term at P4 (283->271, BOW2 arrows>=2;
# rank/rope negatives P2-held; full combo audit P5).
COMBO_BOW_LEG = (283, 271)

# Sole inbound sets for erase targets + result knots.
EXPECTED_INBOUND = {317: [142], 336: [200], 51: [321], 271: [283],
                    244: [190], 283: [216], 175: [51], 203: [51],
                    222: [271], 291: [271]}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {142: 9, 200: 26, 321: 287, 283: 30}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 4, 2: 32, 3: 46, 4: 64, 5: 74, 6: 94, 7: 111, 8: 127,
    9: 170, 10: 179, 11: 188, 12: 200, 13: 211, 14: 218, 15: 243,
    16: 272, 17: 280, 18: 290, 19: 301, 20: 318,
}

# Insert figures: sid -> (file, fig_after Kth prose para, kind).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source maintext <p> count before the <figure> in sect*.htm
# (B19-calibrated method; B20-calibrated on draft large ills 20/20).
# Small: 27 placements / 12 uniques (small4 x7, small9 x5, small1 x4,
# small10/small11 x2, rest x1; all small1-12 present).
# Sect specials: 0 (census-verified, fail-loud scan below).
INSERT_MAP = {
    2: ("small9.png", 1, "small"),
    6: ("small1.png", 2, "small"),
    23: ("small10.png", 4, "small"),
    33: ("small4.png", 1, "small"),
    50: ("small6.png", 2, "small"),
    60: ("small12.png", 1, "small"),
    68: ("small1.png", 1, "small"),
    73: ("small9.png", 2, "small"),
    81: ("small1.png", 2, "small"),
    84: ("small4.png", 1, "small"),
    86: ("small4.png", 1, "small"),
    90: ("small4.png", 2, "small"),
    98: ("small10.png", 1, "small"),
    104: ("small11.png", 1, "small"),
    124: ("small4.png", 1, "small"),
    139: ("small5.png", 1, "small"),
    150: ("small4.png", 2, "small"),
    155: ("small3.png", 1, "small"),
    198: ("small11.png", 1, "small"),
    217: ("small9.png", 1, "small"),
    232: ("small4.png", 2, "small"),
    237: ("small1.png", 1, "small"),
    251: ("small9.png", 1, "small"),
    270: ("small7.png", 1, "small"),
    298: ("small9.png", 1, "small"),
    311: ("small2.png", 1, "small"),
    314: ("small8.png", 2, "small"),
}

# illstrat secondary representatives: sect -> small file (12 distinct).
ILLSTRAT_REP = {2: "small9.png", 6: "small1.png", 23: "small10.png",
                50: "small6.png", 60: "small12.png", 84: "small4.png",
                104: "small11.png", 139: "small5.png", 155: "small3.png",
                270: "small7.png", 311: "small2.png", 314: "small8.png"}


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b20_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b20_arrows}.**\n"
            + "}\n")


def erase2_block(sid, note):
    # B19 sect136 double-spend shape: two calls, both/partial prints.
    return ("// P4: arrow erase entry (%s; 0-safe, 2 arrows)\n" % note
            + "~ temp fired%da = b20_use_arrow()\n" % sid
            + "~ temp fired%db = b20_use_arrow()\n" % sid
            + "{ fired%da == 1 and fired%db == 1:\n" % (sid, sid)
            + "    **Fired 2 Arrows. Arrows: {b20_arrows}.**\n"
            + "}\n"
            + "{ fired%da + fired%db == 1:\n" % (sid, sid)
            + "    **Fired 1 Arrow. Arrows: {b20_arrows}.**\n"
            + "}\n")


def tool_spend_block(note):
    # Sect244 slot tool-use: bow-independent direct decrement
    # (b20_use_arrow requires a held bow; source consumes the Arrow
    # as a key regardless of Bow possession).
    return ("// P4: arrow spend entry (%s; 0-safe)\n" % note
            + "~ temp fired244 = 0\n"
            + "{ b20_arrows > 0:\n"
            + "    ~ b20_arrows = b20_arrows - 1\n"
            + "    ~ fired244 = 1\n"
            + "}\n"
            + "{ fired244 == 1:\n"
            + "    **Used 1 Arrow. Arrows: {b20_arrows}.**\n"
            + "}\n")


def eraseall_block(sid, note):
    # R6 sect291: third Arrow grazes, then all remaining Arrows fired.
    return ("// P4: arrow erase entry (%s; 0-safe, all remaining)\n" % note
            + "~ temp pre%d = b20_arrows\n" % sid
            + "~ b20_arrows = 0\n"
            + "{ pre%d > 0:\n" % sid
            + "    **Used all remaining Arrows. Arrows: {b20_arrows}.**\n"
            + "}\n")


P1_51_LINE = ("// P1: GWM-with-Bow+5 <=7->175 else->203 "
              "(boring silent)\n")
P1_271_LINE = ("// P1: GWM-with-Bow+5 <=7->291 else->222 "
               "(boring silent)\n")
P1_317_LINE = ("// P1: Assimilance+3 GrandHuntmastery+2 END<=10-1 "
               "<=6->25 else->95 (boring silent)\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess/have Bow + wish to use it) -> strict BOW1
    # + Fire your Bow. label.
    fire_notes = {
        142: ("gated from ungated Use-it to held+quiver+arrow; "
              "fallback sect9 open"),
        200: ("gated from ungated Use-it to held+quiver+arrow; "
              "fallback sect26 open"),
        321: ("gated from ungated Use-it to held+quiver+arrow; "
              "fallback sect287 open"),
    }
    fire_old = {
        142: "+ [Use it.] **Use it.** -> sect317",
        200: "+ [Use it.] **Use it.** -> sect336",
        321: "+ [Use it.] **Use it.** -> sect51",
    }
    for sid, tgt, form in FIRE_LEGS:
        new = ("// P4: Bow strict held+quiver+arrow (%s); fallback %d open\n"
               % (fire_notes[sid], FALLBACKS[sid])
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (form, tgt))
        add(sid, ("str", fire_old[sid], new))
    # Combo bow leg sect283: upgrade bow possession term to strict
    # BOW2 (quiver + >=2 arrows for the two-arrow narrative at 271);
    # P2 rank/rope negatives and label held (full combo audit P5).
    old283 = ("+ {b20_is_grand_crown() == 0 and b20_has_rope == 0 and "
              "not (pack ? Rope) and b20_bow_held() == 1} "
              "[But you do possess a Bow.] **But you do possess a Bow.** "
              "-> sect271")
    new283 = ("// P4: Bow strict term upgraded to held+quiver+2arrows "
              "(%s; rank/rope negatives P2-held, fallback sect30 open)\n"
              "+ {b20_is_grand_crown() == 0 and b20_has_rope == 0 and "
              "not (pack ? Rope) and b20_bow_held() == 1 and "
              "b20_has_quiver == 1 and b20_arrows >= 2} "
              "[But you do possess a Bow.] **But you do possess a Bow.** "
              "-> sect271" % "two-arrow narrative spend-2 at sect271")
    add(283, ("str", old283, new283))
    # Entry erases at the release knots before their RNT rolls.
    add(51, ("str", P1_51_LINE,
             erase_block(51, "sole 321 pure-fire inbound; before RNT roll")
             + P1_51_LINE))
    add(271, ("str", P1_271_LINE,
              erase2_block(271, "sole 283 combo inbound; two-arrow narrative; before RNT roll")
              + P1_271_LINE))
    add(317, ("str", P1_317_LINE,
              erase_block(317, "sole 142 pure-fire inbound; before RNT roll")
              + P1_317_LINE))
    add(336, ("str", "+ {b20_has_gm(GrandNexus) == 1",
              erase_block(336, "sole 200 pure-fire inbound; explicit erase sentence; before choices")
              + "+ {b20_has_gm(GrandNexus) == 1"))
    add(244, ("str", "~ lw_end = lw_end - 4\n",
              tool_spend_block("sole 190 arrow-gate inbound; explicit erase-from-Quiver sentence; before END loss")
              + "~ lw_end = lw_end - 4\n"))
    # R6: result-sect own-text spends (sect271 RNT outcomes): sect222
    # releases a third Arrow; sect291 third Arrow + all remaining fired.
    add(222, ("str", "You choose the exact moment to release your Arrow",
              erase_block(222, "sole 271 result inbound (RNT>=8 branch); third-Arrow narrative; before choices")
              + "You choose the exact moment to release your Arrow"))
    add(291, ("str", "Your third Arrow only grazes",
              eraseall_block(291, "sole 271 result inbound (RNT<=7 branch); third Arrow + all remaining fired; before choices")
              + "Your third Arrow only grazes"))
    # Notice insert sect239 (entry warning; 0 diverts changed).
    old239 = ("+ {b20_has_kunae_ring == 1} [Answer 10.] "
              "**Answer 10.** -> sect10")
    new239 = ("// P4: entry notice (Kunae Ring required, 0 divert)\n"
              "**Warning: without the Kunae Ring you die.**\n" + old239)
    add(239, ("str", old239, new239))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B19 shape)."""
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
    """Materials subdir holding sect*.htm + PNGs (B19 P4 pattern)."""
    cfg = json.loads((BOOK20 / "book.json").read_text(encoding="utf-8"))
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
    # Phase A: explicit bow/notice PATCHES (fire legs + combo term +
    # entry erases + sect239 notice insert).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 20 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes.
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

    death_set = set(DEATH_TERMS) | set(PAGED_DEATH_TERMS)

    # ---- danger/notice verify -------------------------------------------
    for sid, tgt in NOTICE_MAP.items():
        if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables.get(sid, "")):
            errors.append(f"sect{sid} notice leg ->sect{tgt} wrongly danger-marked")
        if NOTICE_TEXT not in tables.get(sid, ""):
            errors.append(f"sect{sid} notice warning text missing")
        if "// P4: entry notice" not in tables.get(sid, ""):
            errors.append(f"sect{sid} notice marker missing")
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b20_bow_held" in ln or "b20_has_quiver" in ln
                       or "b20_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    for sid in DEATH_TERMS:
        k = tables.get(sid, "")
        if (not re.search(r"->\s*game_over", k)
                or re.search(r"->\s*sect\d+", k)
                or re.search(r"(?m)^\s*\+ ", k)):
            errors.append(f"sect{sid} pure-death terminal structure changed")
    for sid in PAGED_DEATH_TERMS:
        k = tables.get(sid, "")
        ch = [ln.strip() for ln in k.splitlines()
              if ln.strip().startswith("+") and "->" in ln]
        if (not re.search(r"->\s*game_over", k)
                or re.search(r"->\s*sect\d+", k)
                or len(ch) != 1 or "Continue" not in ch[0]):
            errors.append(f"sect{sid} paged-death terminal structure changed (want game_over + Continue only)")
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
    # Direct ->game_over choice legs held (297/338 only).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra 0 in B20).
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
    # All-choice-gated knots == exhaustive partition pairs (want {186,261}).
    got_all_gated = []
    for sid, k in sorted(tables.items()):
        ch = [ln.strip() for ln in k.splitlines()
              if ln.strip().startswith("+") and "->" in ln]
        if ch and all(c.startswith("+ {") or c.startswith("+{") for c in ch):
            got_all_gated.append(sid)
    # Stage-tolerant (R1 hygiene, B19 pattern): in-pipeline P4 stage
    # sees exhaustive pairs [186,261]; a standalone rerun on final
    # chunks sees the P5-grown set [21,59,186,261]. Both exact.
    if got_all_gated not in (ALL_GATED_KNOTS, [21, 59, 186, 261]):
        errors.append(f"all-choice-gated knots want {ALL_GATED_KNOTS} (stage) or [21, 59, 186, 261] (final), got {got_all_gated} (census drift)")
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
    expect_divs = {5: [171, 105, 56], 15: [96, 311, 289], 28: [128, 20],
                   39: [96, 311, 289], 44: [96, 311, 289], 70: [213, 209],
                   71: [171, 105, 56], 77: [209, 185], 83: [96, 311, 289],
                   105: [13, 139, 126], 153: [96, 311, 289],
                   239: [10, 172], 249: [128, 20], 276: [281, 48, 325],
                   319: [96, 311, 289], 328: [96, 311, 289]}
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
    # END-loss census cross-check (P2 deterministic losses + meals held).
    loss_want = {24: 3, 138: 4, 167: 4, 181: 2, 212: 2, 236: 2, 245: 2,
                 304: 1, 244: 4}
    for sid, n in sorted(loss_want.items()):
        if f"lw_end = lw_end - {n}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} coded deterministic loss -{n} missing (P2 drift)")
    for sid in (88, 95, 158, 196, 204):
        if "b20_require_meal" not in tables.get(sid, ""):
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
    census = (FIRE_SOURCE + COMBO_SOURCE + GATE_TOOL + ERASE_TARGET
              + RESULT_SECTS + TAKE_SECTS + SHOP_SECTS + FP_SECTS)
    if sorted(census) != BOW21 or len(census) != len(set(census)):
        errors.append("bow census partition != raw21 (bug)")
    for sid in BOW21:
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
        if ("b20_bow_held() == 1" not in ln or "b20_has_quiver == 1" not in ln):
            errors.append(f"sect{sid} Bow strict gate missing on line (->sect{tgt})")
        if "b20_arrows >= 1" not in ln:
            errors.append(f"sect{sid} BOW1 arrows>=1 missing (->sect{tgt})")
        if "b20_arrows >= 2" in ln:
            errors.append(f"sect{sid} BOW1 leg wrongly arrows>=2 (->sect{tgt})")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Combo bow leg strict BOW2 term (283->271).
    ln283 = choice_line(tables.get(283, ""), 271)
    if not ln283:
        errors.append("sect283 combo divert 271 missing (no-divert rule)")
    else:
        if ("b20_bow_held() == 1" not in ln283 or "b20_has_quiver == 1" not in ln283
                or "b20_arrows >= 2" not in ln283):
            errors.append("sect283 combo leg missing strict BOW2 bow term (->sect271)")
        if "b20_is_grand_crown() == 0" not in ln283 or "b20_has_rope == 0" not in ln283:
            errors.append("sect283 combo leg rank/rope negatives lost (P2 drift)")
    # Firing-gate scan scoped to fire/combo sources: >=3 x0 everywhere;
    # >=2 only on the sect283 combo leg.
    n3 = sum(tables.get(s, "").count("b20_arrows >= 3") for s in FIRE_SOURCE + COMBO_SOURCE)
    n2 = sum(tables.get(s, "").count("b20_arrows >= 2") for s in FIRE_SOURCE + COMBO_SOURCE)
    if n3 != 0 or n2 != 1:
        errors.append(f"bow firing gates want >=3 x0 and >=2 x1 (283 combo leg), got >=3 x{n3} >=2 x{n2}")
    # Ungated Use-it legs must be gone at pure fire targets.
    for sid, tgt, _form in FIRE_LEGS:
        k = tables.get(sid, "")
        if ("+ [Use it.] **Use it.** -> sect%d" % tgt) in k:
            errors.append(f"sect{sid} ungated Use-it leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b20_bow_held" in ln or "b20_has_bow" in ln
              or "b20_has_quiver" in ln or "b20_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Sect283 sibling legs held (GC 246 gated, rope 111 gated).
    ln246 = choice_line(tables.get(283, ""), 246)
    ln111 = choice_line(tables.get(283, ""), 111)
    if "b20_is_grand_crown() == 1" not in ln246:
        errors.append("sect283 Grand Crown leg lost (P2 drift)")
    if "b20_has_rope == 1" not in ln111:
        errors.append("sect283 Rope leg lost (P2 drift)")
    # Sect190 arrow gate held possession-form (tool use; spend at 244).
    ln190 = choice_line(tables.get(190, ""), 244)
    if "{b20_arrows > 0}" not in ln190:
        errors.append("sect190 arrow gate drift (want possession-form held; spend at sect244)")
    # Sect260 TAKE held (Bow offer + capped Arrows take, P2-coded).
    k260 = tables.get(260, "")
    if "b20_offer_bow" not in k260 or "Take up to 6 Arrows" not in k260 or "~ b20_has_quiver = 1" not in k260:
        errors.append("sect260 armoury Bow/Arrows takes lost (P2 drift; R6 quiver grant)")
    # Spend-1 targets: exactly 1 call, loud print, temp name.
    for sid in (51, 317, 336):
        k = tables.get(sid, "")
        if k.count("b20_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
    # Spend-2 target 271 (two-arrow narrative): exactly 2 calls.
    k271 = tables.get(271, "")
    if (k271.count("b20_use_arrow()") != 2 or "fired271a =" not in k271
            or "fired271b =" not in k271 or "Fired 2 Arrows. Arrows:" not in k271
            or "Fired 1 Arrow. Arrows:" not in k271):
        errors.append("sect271 arrow erase want 2x fired271a/b 0-safe loud (spend 2)")
    # Tool spend target 244 (bow-independent direct decrement).
    k244 = tables.get(244, "")
    if ("b20_use_arrow()" in k244 or k244.count("~ b20_arrows = b20_arrows - 1") != 1
            or "Used 1 Arrow. Arrows:" not in k244 or "fired244 =" not in k244):
        errors.append("sect244 arrow spend want bow-independent 1x direct decrement loud")
    for sid in (FIRE_SOURCE + COMBO_SOURCE + GATE_TOOL + [175, 203]
                + TAKE_SECTS + FP_SECTS):
        if "b20_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (non-release knot)")
        if sid != 244 and "fired244" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected tool-spend temp (non-release knot)")
    # R6 result spends: sect222 third-Arrow erase-1, sect291 erase-all.
    k222 = tables.get(222, "")
    if k222.count("b20_use_arrow()") != 1 or "fired222 =" not in k222 or "Fired 1 Arrow. Arrows:" not in k222:
        errors.append("sect222 arrow erase want 1x fired222 0-safe loud (R6 third Arrow)")
    k291 = tables.get(291, "")
    if ("b20_use_arrow()" in k291 or k291.count("~ b20_arrows = 0") != 1
            or "pre291 =" not in k291 or "Used all remaining Arrows. Arrows:" not in k291):
        errors.append("sect291 arrow erase want erase-all snapshot loud (R6)")
    if not (0 <= k222.find("fired222 =") < k222.find("+ [")):
        errors.append("sect222 arrow erase not before choices")
    if not (0 <= k291.find("pre291 =") < k291.find("+ [")):
        errors.append("sect291 arrow erase not before choices")
    # Erase positions: before RNT rolls / choices / END loss.
    for sid, anchor in [(51, P1_51_LINE), (271, P1_271_LINE), (317, P1_317_LINE)]:
        k = tables.get(sid, "")
        pos = k.find(f"fired{sid} =") if sid != 271 else k.find("fired271a =")
        if not (0 <= pos < k.find("~ temp roll = roll_rnt()")):
            errors.append(f"sect{sid} arrow erase not before RNT roll")
        if anchor.strip() not in k:
            errors.append(f"sect{sid} P1 anchor line missing (p1 idempotence anchor)")
    k336 = tables.get(336, "")
    if not (0 <= k336.find("fired336 =") < k336.find("+ {b20_has_gm(GrandNexus)")):
        errors.append("sect336 arrow erase not before choices")
    if not (0 <= k244.find("fired244 =") < k244.find("~ lw_end = lw_end - 4")):
        errors.append("sect244 arrow spend not before END loss")
    # Exactly 2 GWM-Bow RNT sects in B20 (sects51/271, P1-coded +5).
    n_gwm_knots = sum(k.count("b20_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 2 or tables.get(51, "").count("b20_gwm_bow()") != 1 \
            or tables.get(271, "").count("b20_gwm_bow()") != 1:
        errors.append(f"GWM-Bow knot call sites want exactly 2 (sects51/271), got {n_gwm_knots}")
    # Result diverts preserved (no-divert rule).
    for sid, tgt in [(175, 137), (175, 293), (203, 210), (222, 177),
                     (291, 177)]:
        if ("-> sect%d" % tgt) not in tables.get(sid, ""):
            errors.append(f"sect{sid} result divert {tgt} missing (no-divert rule)")
    # Silver Bow sync (rules-side, P3; verified here, no rules change).
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b20_bow_held() ===")
    hb_end = rules.find("=== function b20_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b20_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b20_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b20_has_bow + b20_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b20_has_silver_bow = 0") != 1:
        errors.append("rules.ink b20_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 occurrences (2 picker lines)")
    if rules.count("~ b20_arrows = 6") != 2 or rules.count("~ b20_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (wizard invariant; sect260 quiver grant is chunk-side R6)")
    if rules.count("function b20_gwm_bow") != 1:
        errors.append("rules.ink b20_gwm_bow helper want x1 (2 knot call sites sects51/271)")
    n_silver_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_silver_choices += 1
    if n_silver_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_silver_choices}")
    # No bow-gated leg targets a death terminal.
    for sid, tgt, _form in FIRE_LEGS:
        if tgt in death_set:
            errors.append(f"sect{sid} bow-gated leg targets death sect{tgt} (P5 conflict)")
    if COMBO_BOW_LEG[1] in death_set:
        errors.append("sect283 bow-gated leg targets death terminal (P5 conflict)")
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
    if total_census != 47:
        errors.append(f"source census total want 47 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B20 census), got {sectpng}")
    if "qurtstff.png" in census_src:
        errors.append("qurtstff.png unexpectedly has sect placements (census drift)")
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
        errors.append(f"insert placements want 27 exact, mismatch sids={mism}: "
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
    if len(all_hits) != 47 or len(set(all_hits)) != 32:
        errors.append(f"IMAGE inventory want 47 placements/32 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/32 sects match={illstrat_ok}")
    print(f"p4: bow census21 fire-source={len(FIRE_SOURCE)} combo-source={len(COMBO_SOURCE)} "
          f"gate-tool={len(GATE_TOOL)} erase-target={len(ERASE_TARGET)} result={len(RESULT_SECTS)} take={len(TAKE_SECTS)} "
          f"shop={len(SHOP_SECTS)} fp={len(FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} (BOW1=3 BOW2combo=1 BOW3=0) "
          f"notice={len(NOTICE_MAP)} danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    want_todo = {"immunity": 19, "temp-mods": 14}
    # Stage-tolerant (R1 hygiene): in-pipeline sees the P5-deferred
    # TODOs held; standalone-on-final sees {} (P5 cleared them).
    if dict(sorted(counts.items())) not in (want_todo, {}):
        errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want {want_todo} stage or {{}} final)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
