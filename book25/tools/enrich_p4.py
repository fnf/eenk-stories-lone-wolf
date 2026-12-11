#!/usr/bin/env python3
"""P4 danger + bow-strict + media47 for Book 25 (idempotent).

One file, sectioned passes (B22/B23/B24 P4 method, re-derived for
B25 numbers from B25 source + post-P3 generated graph): bow
explicit ops, danger suffix pass (empty B25 map, census-asserted),
small media inserts, then combined fail-loud audits. Section
numbers, stat numbers and Ink code templates only. Match patterns
avoid body prose (choice lines + divert targets + markers; danger
labels are regex-captured).

Danger (B22/B23/B24 P4 code-state method, post-P3 generated
graph):
- Terminals 8 verified: 7 pure death (game_over only, 0 choices,
  0 sect diverts) [61,227,249,269,297,323,336] + sect350 victory
  (-> END only, 0 choices, 0 sect diverts). No END-death and no
  paged-death terminal in B25.
- Danger 0 legs / 0 knots coded at P4: the choice-leg census
  into the death set on the post-P3 graph finds none (gated or
  ungated; B24 method calibrated -- the same census on the B24
  post-P3 graph yields its coded sects46/116/243 -> {229,134}
  plus the P5 factual leg). Every B25 entry into the death set
  is a forced non-choice branch x9 (73/227, 134/323, 144/249,
  175/269, 235/336, 241/297, 273/297, 329/249, 346/61 -- RNT
  bands + sect175 single-exit forced knot) -- skipped,
  unmarked per B24 form. Forced branches to victory 350 x2
  (5/350, 50/350). Direct ->game_over choice legs 0. Death-only
  closure extra {175} (single-exit forced knot ->269; no choice
  leg enters the closure from outside).
- Notice 0 coded: no ungated death choice leg exists to pass or
  fail the notice test. notice_texts {} locked. All-choice-gated
  knots {51,153,181,185,296} at P4 (sect51 Kai-surge/screen
  partition + sect153 Kai Weapon asterisk partition (P2-coded)
  + sect181 hurl-item tunnel + sects185/296 forfeit tunnels).

Media (B22/B23/B24 P4 insert method, B25 census; source
placement scan AUTHORITATIVE):
- 47 maintext <figure> placements = 20 large illN + 27 small +
  0 sect-png specials; 32 distinct inline PNGs (20 ill +
  small1-12). Large ills already via draft, verified 1:1
  fail-loud (ill1-20 -> sect
  2/20/34/60/70/84/90/105/119/150/180/183/196/232/250/264/299/
  306/325/350; placement + PNG present + source byte-identity
  20/20; calibration source-K == Ink prose-before-IMAGE 20/20).
- Small: 27 placements / 12 unique (small4 x6, small12 x5,
  small10 x3, small1/small2/small9/small11 x2,
  small3/small5/small6/small7/small8 x1; all small1-12 present)
  inserted at figure position (para-count K == source maintext
  <p>-before-<figure>) + PNG copy to build/full; exact
  sect/file/K list is INSERT_MAP below (no multi-placement knot
  in B25). Source PNG inventory 72 files; frontmatter PNGs
  (equipmnt/discipline icons etc.) have 0 sect placements ->
  display-only, NOT copied and NOT packed (no IMAGE warrant).
- illstrat.htm: Primary 20 sect hrefs = large sects in ill
  order (exact); Secondary 12 sect hrefs in href order
  [9,11,30,33,51,74,91,109,120,126,130,330] = distinct
  first-occurrence sects of the 12 small files, exact except
  ONE erratum (B23 sect125/small2 precedent): the sect91 claim
  for small1 fails -- sect91 has no figure placement at all;
  actual small1 placements are sects141/200 (first occurrence
  sect141). Placement scan wins; asserted fail-loud below.
- Cover: draft EPUB cover.jpg -> cover-fit 480x800 in
  build/full (no change at P4); packaging is NOT pipeline
  (shared package_media --check / one full run at P4 as in
  B24; with-media build stays P6).

Bow (B22/B23/B24 P4 method re-derived for B25 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 48 sects
  maintext (B24 calibration: the same scan reproduces the B24
  raw34 list exactly, its shaft-only list exactly, and its
  possession-leg scan reproduces the B24 coded 5 fire legs).
  Disjoint partition asserted: FIRE_SOURCE 12
  [45,71,135,150,167,168,201,211,220,224,260,319] (possess-Bow
  + wish-to-use legs -> 99/277/99/274/272/17/161/268/198/207/
  248/207) + SECOND_SOURCE 1 [276] (another-Arrow conditioned
  second-shot leg ->98; first shot paid at the 161/198 RNT
  releases, second paid at sect98) + ERASE_TARGET 10
  [17,98,99,161,198,207,248,268,272,277] (release knots
  narrating the player's loosed arrow; 161/198/272 also carry
  the P2-coded GW-with-Bow +5 RNT mods -- spend paid at
  release, before the roll, B22 sect274 form; 17/277/268/207
  before their combat calls; 248 at entry before its
  discipline choices) + RESULT 10
  [56,65,92,112,158,214,274,280,284,317] (RNT outcomes of the
  releases (92/280 from 272; 158/276/317 from 161/198, 284 from
  158) + the sect248 deflection chain 214/65/112 ->56 + the
  interrupted sect274 fire dest (no arrow loosed, ally-spell
  deflection narrative, spend 0); spend paid at the release
  knots, results fire no second spend except the explicit
  sect276->98 second shot) + LOOT 4 [101,109,330,333] (arrow
  take tunnels, P2-coded, held) + FP 11
  [5,18,30,42,50,62,72,120,146,228,299] (crew bows sects5/50,
  arrow slits sects18/62/72/120/146/228/299, sect30 scenery
  item list (P2 FP-held), and the sect42 rod-to-Bow leg ->337
  (rod projectile, expends no Arrow; source condition is
  wish-only with no possess-Bow/Arrow sentence -- not an
  equipmnt Bow use-offer, held ungated with no spend at 337);
  no player shot fired, no gates/spends invented).
- Pure fire legs gated strict x12 + second-shot leg gated x1,
  generic labels relabelled [Fire your Bow.] x12, 0 diverts
  changed: gate {b25_bow_held() == 1 and b25_has_quiver == 1
  and b25_arrows >= 1} x13 (equipmnt rule: must possess a
  Quiver and at least one Arrow; each use erases an Arrow).
  All 12 gated from ungated at P4 (P2 held every Bow leg open
  for this audit); the sect276 leg keeps its specific
  [Fire another Arrow.] label (R1 rename of draft [Fire again.]). >=2 forms x0
  and >=3 forms x0: B25 has no simultaneous two-arrow sentence
  (the second shot is sequential via sect276, spend-1 at
  sect98), so no BOW2 gate (B22 sect140 precedent deliberately
  not applied). No confiscated term: B25 has no confiscation
  mechanic (0 setters in chunks+rules asserted). Open fallbacks
  kept ungated at every fire/second source (45/135->181,
  71->64, 150->236, 167->208, 168->119, 201->303, 211->343,
  220->16, 224/319->279, 260->145, 276->216). Discipline
  siblings held as P2-coded (verified) at sects45/71/135/150/
  167/220/224/260/319; sect168 discipline siblings ->31/311
  code-open at P4 = P5 audit-owned (asserted held-open).
- Entry erases 0-safe loud b25_use_arrow ("Fired 1 Arrow.
  Arrows: {n}."; blocked else-print "Arrow not fired...") x10
  at the release knots (161/198/272 before their RNT rolls,
  17/207/268/277 before their combat calls, 248 at entry
  before its choices, 99/98 before their diverts). No spend-2
  target exists in B25. GWM-Bow RNT sects 3 [161,198,272]
  (P2-coded inline GW-with-Bow +5 mods held exact;
  b25_gwm_bow() knot call sites 3 at R1 (sects161/198/272 mods read
  the proficiency helper; P2 inline GWM+Bow form replaced R1). Silver Bow inert parity (0 grants in
  rules; VAR x1; bow_held silver term present; weapons
  formula x2; [Bow (RNT +5)] x2; quiver+arrows=6 wizard
  grants paired x2). Loot sects101/109/330/333 arrow takes
  held (P2-coded +2/+3 tunnels asserted at P4).

Idempotent: bow explicit ops skip knots containing `// P4:`;
danger pass is a no-op on the empty B25 map (the census is
asserted fail-loud in verify); media insert pass skips
placements whose IMAGE line is present. Fails loudly (exit 1)
if any expected pattern is missing or any census drifts.
Stage-local note (B19-B24 semantics): the danger/all-gated
censuses describe the P4-stage code state (pre-P5 gates);
rerun at the P4 stage. TODO held at P4: immunity7 /
temp-mods5 / evade-rounds7 = 19 (P5-owned, asserted
exact-or-cleared per B24 P4 form; P4 adds/clears none).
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
BOOK25 = HERE.parent
FULL = BOOK25 / "build" / "full"
CHUNKS = book_paths(BOOK25).chunks
RULES = BOOK25 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# B25 danger map: EMPTY (0 legs / 0 knots). Census (docstring):
# no choice leg (gated or ungated) targets a death terminal on
# the post-P3 graph; all death entries are the 9 forced branches
# in FORCED_DEATH. Danger lock {} in qa_config (B23 danger {}
# precedent); the empty census is asserted fail-loud in verify.
DANGER_MAP = {}

# Live siblings per danger knot: none (no danger knots in B25).
DANGER_SIBLINGS = {}

# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [61, 227, 249, 269, 297, 323, 336]
# END-death terminals: none in B25 (no death-prose -> END knot).
END_DEATH_TERMS = []
# Paged-death terminals (Continue paging -> game_over): none.
PAGED_DEATH_TERMS = []
VICTORY_TERM = 350

# Death-only closure extra (coded knots whose every divert lands
# in the death set): single-exit forced knot 175 ->269 only.
DEATH_CLOSURE_EXTRA = {175}

# Forced/non-choice branches to death terminals (9): RNT bands
# x8 + single-exit forced knot 175 (counted in closure extra).
FORCED_DEATH = [(73, 227), (134, 323), (144, 249), (175, 269),
                (235, 336), (241, 297), (273, 297), (329, 249),
                (346, 61)]
# Forced/non-choice branches to victory 350 x2 (skipped, unmarked).
FORCED_VICTORY = [(5, 350), (50, 350)]

# Factual loss-report legs into a death terminal: none in B25
# (no single-round combat shape exists; census 0).
FACTUAL_DEATH_LEGS = set()

# Notice legs: none in B25 (no ungated death choice leg exists).
NOTICE_MAP = {}
NOTICE_TEXT = ""

# Gated-coded choice legs into death terminals: none in B25
# (gated or ungated, choice legs into the death set = 0).
GATED_DEATH_HELD = set()

# Direct ->game_over choice legs: none exist in B25 (census 0).
DIRECT_GAMEOVER_CHOICES = []

# All-choice-to-death knots at P4 (stage-local, pinned): none
# in B25 (no knot has every choice target in the death set).
ALL_DEATH_CHOICE_KNOTS = []

# All-choice-gated knots at P4 (stage-local): sects51/153
# (exhaustive partitions, P2-coded) + sect181 hurl tunnel +
# sects185/296 forfeit tunnels (P2-coded exhaustive).
ALL_GATED_KNOTS = [51, 153, 181, 185, 296]

# ---------------------------------------------------------------- bow
# Strict gate (equipmnt quiver+arrow rule; no confiscated term
# in B25 -- no confiscation mechanic exists, 0 setters asserted).
# No BOW2 gate: no simultaneous two-arrow sentence in B25
# (asserted via >=2 count x0 below; the sect276 second shot is
# sequential, spend-1 at sect98).
BOW_GATE = ("{b25_bow_held() == 1 and b25_has_quiver == 1 and "
            "b25_arrows >= 1}")

# Bow census (raw word-boundary scan = 48 sects; disjoint,
# union asserted). Shaft-only sects (no bow/arrow/quiver word)
# are FP outside this scan -- asserted spend/gate-free below.
BOW48 = [5, 17, 18, 30, 42, 45, 50, 56, 62, 65, 71, 72, 92, 98,
         99, 101, 109, 112, 120, 135, 146, 150, 158, 161, 167,
         168, 198, 201, 207, 211, 214, 220, 224, 228, 248, 260,
         268, 272, 274, 276, 277, 280, 284, 299, 317, 319, 330,
         333]
FIRE_SOURCE = [45, 71, 135, 150, 167, 168, 201, 211, 220, 224,
               260, 319]
SECOND_SOURCE = [276]
ERASE_TARGET = [17, 98, 99, 161, 198, 207, 248, 268, 272, 277]
ERASE_NEW = [17, 98, 99, 161, 198, 207, 248, 268, 272, 277]
RESULT_SECTS = [56, 65, 92, 112, 158, 214, 274, 280, 284, 317]
LOOT_SECTS = [101, 109, 330, 333]
FP_SECTS = [5, 18, 30, 42, 50, 62, 72, 120, 146, 228, 299]
# Shaft-word-only sects (no bow-word hit; no player arrow shot
# -- FP outside the bow scan).
SHAFT_FP_SECTS = [3, 13, 73, 80, 95, 100, 102, 126, 182, 231,
                  240, 298, 307, 320]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(45, 99), (71, 277), (135, 99), (150, 274),
             (167, 272), (168, 17), (201, 161), (211, 268),
             (220, 198), (224, 207), (260, 248), (319, 207)]
# Second-shot leg gated at P4 (another-Arrow condition;
# label kept specific): (source sid, target).
SECOND_LEG = (276, 98)

# Pre-P4 fire-leg lines (exact; all ungated at P2, held open
# for the P4 bow audit).
FIRE_OLD = {
    45: "+ [Use it (2).] **Use it (2).** -> sect99",
    71: "+ [Use it (3).] **Use it (3).** -> sect277",
    135: "+ [Use it (3).] **Use it (3).** -> sect99",
    150: "+ [Use it.] **Use it.** -> sect274",
    167: "+ [Use it.] **Use it.** -> sect272",
    168: "+ [Use it (3).] **Use it (3).** -> sect17",
    201: "+ [Use it.] **Use it.** -> sect161",
    211: "+ [Use it.] **Use it.** -> sect268",
    220: "+ [Use it.] **Use it.** -> sect198",
    224: "+ [Use it.] **Use it.** -> sect207",
    260: "+ [Use it.] **Use it.** -> sect248",
    319: "+ [Use it.] **Use it.** -> sect207",
}
SECOND_OLD = "+ [Fire again.] **Fire again.** -> sect98"

# GWM-Bow RNT release knots in B25: sects161/198/272 (R1: mods read
# b25_gwm_bow() proficiency helper + Bow held; call sites 3, asserted).
GWM_BOW_SECTS = [161, 198, 272]
P2_RNT_ANCHOR = "// P2: RNT band coded (GW-with-Bow+5)\n"
# P2 wish-to-use anchor at the sect248 release/choice knot
# (erase inserted before it, retained post-P4).
P2_ANCHOR_248 = ("// P2: wish-to-use gates coded below "
                 "(Kai-alchemy leg ->214 gated / Magi-magic "
                 "leg ->65 gated; choose-not ->112 kept open)\n")

# Sole inbound sets for release knots (+ result knots and the
# interrupted sect274 dest).
EXPECTED_INBOUND = {
    17: [168], 99: [45, 135], 161: [201], 198: [220],
    207: [224, 319], 248: [260], 268: [211], 272: [167],
    277: [71], 98: [276], 274: [150], 92: [272], 280: [272],
    158: [161, 198], 317: [161, 198], 276: [161, 198],
    284: [158], 56: [65, 112, 214], 65: [248], 112: [248],
    214: [248],
}

# Release-knot erase-before tokens (position asserted in
# verify): combat call / RNT roll / exit divert / first choice.
ERASE_BEFORE = {
    17: "-> combat(", 207: "-> combat(", 268: "-> combat(",
    277: "-> combat(",
    161: "~ temp roll161 = roll_rnt()",
    198: "~ temp roll198 = roll_rnt()",
    272: "~ temp roll272 = roll_rnt()",
    248: "+ {b25_has_gm(KaiAlchemy) == 1}",
    99: "-> sect89", 98: "-> sect180",
}

# Open fallback sibling (target) kept ungated at every fire
# and second-shot source.
FALLBACKS = {45: 181, 71: 64, 135: 181, 150: 236, 167: 208,
             168: 119, 201: 303, 211: 343, 220: 16, 224: 279,
             260: 145, 319: 279, 276: 216}

# P2-gated discipline siblings held at fire sources (verified
# token-exact in the chunk choice lines; sect168 siblings are
# code-open at P4 = P5 audit, asserted held-open below).
DISC_SIBLINGS_HELD = {
    45: [(331, "b25_has_elementalism == 1")],
    71: [(31, "b25_has_gm(KaiAlchemy) == 1"),
         (311, "b25_has_gm(MagiMagic) == 1")],
    135: [(331, "b25_has_elementalism == 1"),
          (349, "b25_has_gm(KaiAlchemy) == 1")],
    150: [(210, "b25_has_elementalism == 1"),
          (33, "b25_has_gm(KaiAlchemy) == 1"),
          (121, "b25_has_gm(MagiMagic) == 1")],
    167: [(245, "b25_has_gm(KaiAlchemy) == 1"),
          (69, "b25_has_gm(MagiMagic) == 1")],
    220: [(291, "b25_has_gm(KaiAlchemy) == 1"),
          (117, "b25_has_gm(MagiMagic) == 1")],
    224: [(324, "b25_has_gm(KaiAlchemy) == 1"),
          (190, "b25_has_gm(MagiMagic) == 1")],
    260: [(347, "b25_has_gm(MagiMagic) == 1"),
          (44, "b25_has_gm(KaiAlchemy) == 1")],
    319: [(324, "b25_has_gm(KaiAlchemy) == 1"),
          (190, "b25_has_gm(MagiMagic) == 1")],
}
DISC_SIBLINGS_OPEN_P5 = {168: [31, 311]}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map,
# draft-verified 1:1 in the census calibration in verify).
LARGE_MAP = {
    1: 2, 2: 20, 3: 34, 4: 60, 5: 70, 6: 84, 7: 90, 8: 105,
    9: 119, 10: 150, 11: 180, 12: 183, 13: 196, 14: 232,
    15: 250, 16: 264, 17: 299, 18: 306, 19: 325, 20: 350,
}

# Insert figures: sid -> [(file, K, kind), ...] in K order;
# K = source maintext <p> count before the <figure>. 27 small
# placements / 12 distinct; one placement per sect in B25.
INSERT_MAP = {
    9: [("small3.png", 1, "small")],
    11: [("small2.png", 1, "small")],
    30: [("small5.png", 2, "small")],
    33: [("small12.png", 1, "small")],
    51: [("small7.png", 1, "small")],
    74: [("small8.png", 1, "small")],
    109: [("small11.png", 4, "small")],
    120: [("small6.png", 2, "small")],
    121: [("small12.png", 1, "small")],
    122: [("small11.png", 1, "small")],
    126: [("small4.png", 1, "small")],
    130: [("small10.png", 1, "small")],
    141: [("small1.png", 1, "small")],
    160: [("small4.png", 2, "small")],
    200: [("small1.png", 2, "small")],
    204: [("small2.png", 1, "small")],
    210: [("small12.png", 1, "small")],
    227: [("small4.png", 1, "small")],
    234: [("small10.png", 1, "small")],
    236: [("small12.png", 1, "small")],
    262: [("small10.png", 1, "small")],
    274: [("small12.png", 1, "small")],
    315: [("small4.png", 2, "small")],
    320: [("small4.png", 1, "small")],
    323: [("small4.png", 1, "small")],
    330: [("small9.png", 1, "small")],
    333: [("small9.png", 1, "small")],
}

# illstrat secondary representatives VERIFIED against the
# placement scan: 11 of the 12 secondary sects are exactly
# the distinct first-occurrence sects of their small files
# (href order); the 12th (sect91/small1) is the erratum below.
ILLSTRAT_REP = {9: ["small3.png"], 11: ["small2.png"],
                30: ["small5.png"], 33: ["small12.png"],
                51: ["small7.png"], 74: ["small8.png"],
                109: ["small11.png"], 120: ["small6.png"],
                126: ["small4.png"], 130: ["small10.png"],
                330: ["small9.png"]}

# illstrat erratum: sect91 claimed as the small1 representative
# but sect91 has no figure placement at all (actual small1
# placements sects141/200). Placement scan wins (B23 precedent);
# asserted fail-loud below.
ILLSTRAT_ERRATUM = {91: "small1.png"}

# Full illstrat href list in file order (20 primary + 12
# secondary claims incl. the sect91 erratum).
ILLSTRAT_SECTS = [2, 20, 34, 60, 70, 84, 90, 105, 119, 150,
                  180, 183, 196, 232, 250, 264, 299, 306, 325,
                  350, 9, 11, 30, 33, 51, 74, 91, 109, 120,
                  126, 130, 330]

def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b25_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b25_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow/Quiver/Arrows). Arrows: {b25_arrows}.**\n"
            + "}\n")



def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess a Bow + wish to use it) -> strict
    # gate + Fire your Bow. label. All 12 gated from ungated
    # (P2 held every Bow leg open for the P4 audit). No BOW2
    # gate (no simultaneous two-arrow dest in B25).
    fire_notes = {
        45: ("gated from ungated possession leg to held+quiver+"
             "arrow; neither fallback sect181 open; "
             "Elementalism leg sect331 P2-gated held"),
        71: ("gated from ungated possession leg to held+quiver+"
             "arrow; neither fallback sect64 open; discipline "
             "legs sects31/311 P2-gated held"),
        135: ("gated from ungated possession leg to held+"
              "quiver+arrow; neither fallback sect181 open; "
              "discipline legs sects331/349 P2-gated held"),
        150: ("gated from ungated possession leg to held+"
              "quiver+arrow; interrupted dest sect274 narrates "
              "no loosed arrow (spend 0 there); choose-not "
              "fallback sect236 open; discipline legs "
              "sects210/33/121 P2-gated held"),
        167: ("gated from ungated possession leg to held+"
              "quiver+arrow; GWM-Bow RNT release sect272 "
              "(spend before roll); neither fallback sect208 "
              "open; discipline legs sects245/69 P2-gated held"),
        168: ("gated from ungated possession leg to held+"
              "quiver+arrow; neither fallback sect119 open; "
              "discipline legs sects31/311 code-open at P4 "
              "(P5 audit)"),
        201: ("gated from ungated possession leg to held+"
              "quiver+arrow; GWM-Bow RNT release sect161 "
              "(spend before roll); do-not fallback sect303 open"),
        211: ("gated from ungated possession leg to held+"
              "quiver+arrow; release sect268 before its combat "
              "call; do-not fallback sect343 open"),
        220: ("gated from ungated possession leg to held+"
              "quiver+arrow; GWM-Bow RNT release sect198 "
              "(spend before roll); neither fallback sect16 "
              "open; discipline legs sects291/117 P2-gated held"),
        224: ("gated from ungated possession leg to held+"
              "quiver+arrow; release sect207 before its combat "
              "call; neither fallback sect279 open; discipline "
              "legs sects324/190 P2-gated held"),
        260: ("gated from ungated possession leg to held+"
              "quiver+arrow; release sect248 at entry before "
              "its choices; neither fallback sect145 open; "
              "discipline legs sects347/44 P2-gated held"),
        319: ("gated from ungated possession leg to held+"
              "quiver+arrow; release sect207 before its combat "
              "call; choose-not fallback sect279 open; "
              "discipline legs sects324/190 P2-gated held"),
    }
    for sid, tgt in FIRE_LEGS:
        new = ("// P4: Bow strict held+quiver+arrow (%s)\n"
               % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (BOW_GATE, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
    # Second-shot leg (sect276 another-Arrow condition): strict
    # gate; R1 labels named ([Fire another Arrow.] gated /
    # [Do not fire another Arrow.] fallback, was draft [Fire again.] /
    # [Should choose not to fire ... again.]); first shot
    # paid at sects161/198, second paid at sect98.
    _s2, _t2 = SECOND_LEG
    add(_s2, ("str", SECOND_OLD,
              "// P4: Bow strict second-shot held+quiver+arrow "
              "(another-Arrow condition; first shot paid at "
              "sects161/198 releases, second spend at sect98; "
              "no-arrow fallback sect216 open)\n"
              + "+ %s [Fire another Arrow.] **Fire another Arrow.** -> sect%d"
              % (BOW_GATE, _t2)))
    add(_s2, ("str", "+ [Should choose not to fire at the Drakkar again.] **Should choose not to fire at the Drakkar again.** -> sect216",
              "+ [Do not fire another Arrow.] **Do not fire another Arrow.** -> sect216"))  # R1 label
    # Entry erases at the release knots. One arrow per narrative
    # shot; B25 has no spend-2 knot. RNT releases pay before
    # the roll (B22 sect274 form, P2 anchor retained); combat
    # releases pay before the combat call (bow spend only,
    # combat names/stats/args untouched, P5-owned); sect248
    # pays at entry before its discipline choices (P2 anchor
    # retained); divert releases pay before their diverts.
    add(161, ("str", P2_RNT_ANCHOR,
              erase_block(161, "sole 201 fire inbound; GWM-Bow "
                               "RNT release; before RNT roll")
              + P2_RNT_ANCHOR))
    add(198, ("str", P2_RNT_ANCHOR,
              erase_block(198, "sole 220 fire inbound; GWM-Bow "
                               "RNT release; before RNT roll")
              + P2_RNT_ANCHOR))
    add(272, ("str", P2_RNT_ANCHOR,
              erase_block(272, "sole 167 fire inbound; GWM-Bow "
                               "RNT release; before RNT roll")
              + P2_RNT_ANCHOR))
    add(17, ("str", "-> combat(\"Kraan (wounded)\", 32, 38, 0, 0, 0) ->\n",
             erase_block(17, "sole 168 fire inbound; single-shot "
                             "narrative; before combat call "
                             "(bow spend only, combat args held)")
             + "-> combat(\"Kraan (wounded)\", 32, 38, 0, 0, 0) ->\n"))
    add(277, ("str", "-> combat(\"Kraan (wounded)\", 32, 38, 0, 0, 0) ->\n",
              erase_block(277, "sole 71 fire inbound; single-shot "
                               "narrative; before combat call "
                               "(bow spend only, combat args held)")
              + "-> combat(\"Kraan (wounded)\", 32, 38, 0, 0, 0) ->\n"))
    add(268, ("str", "-> combat(\"Helkona Drakkar\", 25, 30, 0, 0, 0) ->\n",
              erase_block(268, "sole 211 fire inbound; single-shot "
                               "narrative; before combat call "
                               "(bow spend only, combat args held)")
              + "-> combat(\"Helkona Drakkar\", 25, 30, 0, 0, 0) ->\n"))
    add(207, ("str", "-> combat(\"Skryza (wounded)\", 46, 40, 1, 4, 0) ->\n",
              erase_block(207, "224/319 fire inbound; single-shot "
                               "narrative; before combat call "
                               "(bow spend only, combat args held)")
              + "-> combat(\"Skryza (wounded)\", 46, 40, 1, 4, 0) ->\n"))
    add(248, ("str", P2_ANCHOR_248,
              erase_block(248, "sole 260 fire inbound; single-shot "
                               "narrative; at entry before its "
                               "discipline choices")
              + P2_ANCHOR_248))
    add(99, ("str", "-> sect89\n",
             erase_block(99, "45/135 fire inbound; single-shot "
                             "narrative")
             + "-> sect89\n"))
    add(98, ("str", "-> sect180\n",
             erase_block(98, "sole 276 second-shot inbound; "
                             "single-shot narrative")
             + "-> sect180\n"))
    return patches

PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B22 shape).

    B25 DANGER_MAP = {} (0 legs -- census in docstring).
    """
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
    """Materials subdir holding sect*.htm + PNGs (B22 P4 pattern)."""
    cfg = json.loads((BOOK25 / "book.json").read_text(encoding="utf-8"))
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
    """Insert small IMAGEs at figure positions (para-count) + copy PNGs.

    INSERT_MAP values are per-sect placement lists (B25: one
    placement per sect); inserts apply in descending-K order so
    earlier positions stay stable, and each placement skips
    independently when its IMAGE line is already present.
    """
    src_dir = source_dir()
    uniq = sorted({fn for placements in INSERT_MAP.values()
                   for fn, _k, _kind in placements})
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
        for sid, placements in sorted(INSERT_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            todo = [(fn, k, kind) for fn, k, kind in placements
                    if f"# IMAGE: {fn}" not in knot]
            if not todo:
                skipped += [sid] * len(placements)
                continue
            if len(todo) < len(placements):
                skipped += [sid] * (len(placements) - len(todo))
            lines = knot.splitlines(keepends=True)
            prose_idx = []
            for idx, ln in enumerate(lines):
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):
                    continue
                prose_idx.append(idx)
            bad = False
            did_insert = False
            for ins_file, k, kind in sorted(todo, key=lambda x: -x[1]):
                if len(prose_idx) < k:
                    errors.append(f"sect{sid} {kind} insert want {k} prose, got {len(prose_idx)}")
                    bad = True
                    continue
                insert_at = prose_idx[k - 1] + 1
                marker_line = f"// P4: {kind} illustration {ins_file} (figure position, reuse)\n"
                image_line = f"# IMAGE: {ins_file}\n"
                lines.insert(insert_at, marker_line + image_line)
                patched.append(sid)
                did_insert = True
                # prose_idx stays valid: inserted lines are code
                # (// + #) lines, never counted as prose.
            if did_insert and not bad:
                knots[sid] = "".join(lines)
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
    # Phase A: explicit bow PATCHES (fire legs + second-shot
    # leg + entry erases).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 25 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (B25: empty map, census-asserted).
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

    death_set = (set(DEATH_TERMS) | set(END_DEATH_TERMS)
                 | set(PAGED_DEATH_TERMS))

    # ---- danger/notice verify ------------------------------------
    # Notice (B20 form): none coded in B25 (NOTICE_MAP empty;
    # loop kept for pattern parity).
    for sid, tgt in NOTICE_MAP.items():
        if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables.get(sid, "")):
            errors.append(f"sect{sid} notice leg ->sect{tgt} wrongly danger-marked")
        if NOTICE_TEXT not in tables.get(sid, ""):
            errors.append(f"sect{sid} notice warning text missing")
        if "// P4: entry notice" not in tables.get(sid, ""):
            errors.append(f"sect{sid} notice marker missing")
        ln_dead = choice_line(tables.get(sid, ""), tgt)
        if not ln_dead:
            errors.append(f"sect{sid} notice divert {tgt} missing")
        elif ln_dead.strip().startswith("+ {"):
            errors.append(f"sect{sid} notice leg {tgt} gated (want ungated-coded)")
        # Sole live sibling must stay single-item gated (this is
        # what makes a leg notice, not danger) -- B25: n/a.
        pass
    # Danger legs (B25: empty map -- 0 choice legs -> death terminals).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b25_bow_held" in ln or "b25_has_quiver" in ln
                       or "b25_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    # Forced single-exit knot sect175 held: ->269 forced (no
    # choice line), unmarked -- closure extra, not a danger leg.
    if "-> sect269" not in tables.get(175, ""):
        errors.append("sect175 forced divert 269 missing (no-divert rule)")
    if choice_line(tables.get(175, ""), 269):
        errors.append("sect175 leg 269 want forced/non-choice at P4 (closure extra)")
    if "(Danger!)" in tables.get(175, ""):
        errors.append("sect175 forced leg wrongly danger-marked")
    for sid in DEATH_TERMS:
        k = tables.get(sid, "")
        if (not re.search(r"->\s*game_over", k)
                or re.search(r"->\s*sect\d+", k)
                or re.search(r"(?m)^\s*\+ ", k)):
            errors.append(f"sect{sid} pure-death terminal structure changed")
    for sid in END_DEATH_TERMS:
        k = tables.get(sid, "")
        if (not re.search(r"->\s*END\b", k)
                or re.search(r"->\s*game_over", k)
                or re.search(r"->\s*sect\d+", k)
                or re.search(r"(?m)^\s*\+ ", k)):
            errors.append(f"sect{sid} END-death terminal structure changed")
    k350 = tables.get(VICTORY_TERM, "")
    _ch350 = [ln.strip() for ln in k350.splitlines()
              if ln.strip().startswith("+") and "->" in ln]
    if (not re.search(r"->\s*END\b", k350)
            or re.search(r"->\s*game_over", k350)
            or re.search(r"->\s*sect\d+", k350)
            or _ch350):
        errors.append("sect350 victory terminal structure changed (want END only, 0 choices, 0 sect diverts)")
    for sid, k in tables.items():
        if sid in death_set or sid == VICTORY_TERM:
            continue
        if not _sect_divs(k):
            errors.append(f"sect{sid} unexpected no-divert knot (terminal census drift)")
    want_choice = {(sid, t) for sid, tr in DANGER_MAP.items()
                   for t in (tr if isinstance(tr, list) else [tr])}
    want_choice |= set(NOTICE_MAP.items())
    want_choice |= set(GATED_DEATH_HELD)
    want_choice |= set(FACTUAL_DEATH_LEGS)
    want_forced = set(FORCED_DEATH)
    want_forced_victory = set(FORCED_VICTORY)
    got_choice, got_forced, got_forced_victory = set(), set(), set()
    got_gated_death = set()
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
                            got_gated_death.add((sid, t))
                    else:
                        got_forced.add((sid, t))
                elif t == VICTORY_TERM and not s.startswith("+"):
                    got_forced_victory.add((sid, t))
    if got_choice != want_choice:
        errors.append(f"death choice-leg census drift: got {sorted(got_choice)} want {sorted(want_choice)}")
    if got_gated_death != GATED_DEATH_HELD:
        errors.append(f"gated death-leg census drift: got {sorted(got_gated_death)} want {sorted(GATED_DEATH_HELD)} (B25 census: 0 gated death legs)")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    if got_forced_victory != want_forced_victory:
        errors.append(f"forced victory-leg census drift: got {sorted(got_forced_victory)} want {sorted(want_forced_victory)}")
    # Direct ->game_over choice legs held (none in B25).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra {175} in B25).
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
    # All-choice-to-death knots pinned at P4: none in B25
    # (no knot has every choice target in the death set).
    _all_death_choice = []
    for sid, k in tables.items():
        if sid in death_set or sid == VICTORY_TERM:
            continue
        ch_tgts = []
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ "):
                ch_tgts += [int(m.group(1)) for m in re.finditer(r"->\s*sect(\d+)", s)]
        if ch_tgts and all(t_ in death_set for t_ in ch_tgts):
            _all_death_choice.append(sid)
    if sorted(_all_death_choice) != ALL_DEATH_CHOICE_KNOTS:
        errors.append(f"all-choice-to-death knots want {ALL_DEATH_CHOICE_KNOTS} (P4 stage, pinned), got {sorted(_all_death_choice)}")
    # All-choice-gated knots == {51,153,181,185,296} at P4 stage.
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
    expect_divs = {175: [269], 276: [98, 216],
                   42: [134, 337, 257], 45: [331, 99, 181],
                   71: [31, 311, 277, 64],
                   135: [331, 349, 99, 181],
                   150: [274, 210, 33, 121, 236],
                   167: [272, 245, 69, 208],
                   168: [31, 311, 17, 119], 201: [161, 303],
                   211: [268, 343], 220: [198, 291, 117, 16],
                   224: [207, 324, 190, 279],
                   260: [248, 347, 44, 145],
                   319: [207, 324, 190, 279],
                   161: [276, 158, 317], 198: [276, 158, 317],
                   272: [92, 280], 248: [214, 65, 112],
                   274: [5]}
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
    # Meal census cross-check (7 sects P2-coded, P3 prints held;
    # GH-exempt sects83/95/154/240 + forced sects129/251/340).
    for sid in (83, 95, 154, 240, 129, 251, 340):
        if "b25_require_meal" not in tables.get(sid, ""):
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

    # ---- bow verify ------------------------------------------------
    census = (FIRE_SOURCE + SECOND_SOURCE + ERASE_TARGET
              + RESULT_SECTS + LOOT_SECTS + FP_SECTS)
    if sorted(census) != BOW48 or len(census) != len(set(census)):
        errors.append("bow census partition != raw48 (bug)")
    for sid in BOW48:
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
        for need in ("b25_bow_held() == 1", "b25_has_quiver == 1",
                     "b25_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if "b25_arrows >= 2" in ln or "b25_arrows >= 3" in ln:
            errors.append(f"sect{sid} strict gate wrongly arrows>=2/3 (->sect{tgt}; B25 has no simultaneous two-arrow sentence)")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Second-shot leg sect276->98: strict gate, label kept.
    _s2, _t2 = SECOND_LEG
    ln = choice_line(tables.get(_s2, ""), _t2)
    if not ln:
        errors.append(f"sect{_s2} second-shot divert {_t2} missing (no-divert rule)")
    else:
        for need in ("b25_bow_held() == 1", "b25_has_quiver == 1",
                     "b25_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{_s2} second-shot strict gate term '{need}' missing on line (->sect{_t2})")
        if "[Fire another Arrow.]" not in tables.get(_s2, ""):
            errors.append(f"sect{_s2} second-shot label missing (want [Fire another Arrow.] R1)")
    # Ungated fire/second legs must be gone at their targets.
    for sid, tgt in FIRE_LEGS:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    if SECOND_OLD in tables.get(_s2, ""):
        errors.append(f"sect{_s2} pre-P4 second-shot leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b25_bow_held" in ln or "b25_has_bow" in ln
              or "b25_has_quiver" in ln or "b25_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Discipline siblings held as P2-coded at the nine coded
    # fire sources; sect168 discipline siblings stay code-open
    # at P4 (P5 audit-owned).
    for sid, sibs in sorted(DISC_SIBLINGS_HELD.items()):
        for tgt, token in sibs:
            ln = choice_line(tables.get(sid, ""), tgt)
            if token not in ln:
                errors.append(f"sect{sid} discipline sibling {tgt} want held gate '{token}' (P2 drift)")
    for sid, tgts in sorted(DISC_SIBLINGS_OPEN_P5.items()):
        for tgt in tgts:
            ln = choice_line(tables.get(sid, ""), tgt)
            if not ln or ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} discipline sibling {tgt} want code-open at P4 (P5 audit)")
    # Result knots spend-free (spend paid at the releases);
    # the interrupted sect274 dest narrates no loosed arrow.
    for sid in RESULT_SECTS:
        if "b25_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} result knot spend want 0 (spend paid at release)")
    if "-> sect5" not in tables.get(274, ""):
        errors.append("sect274 interrupted dest divert ->5 missing (no-divert rule)")
    # Rod sect42 carried ungated/unspent (rod projectile, no
    # Arrow expended; wish-only source condition -- FP class).
    _ln42 = choice_line(tables.get(42, ""), 337)
    if not _ln42 or _ln42.strip().startswith("+ {"):
        errors.append("sect42 rod leg 337 want ungated at P4 (FP rod class)")
    if "b25_use_arrow()" in tables.get(337, ""):
        errors.append("sect337 rod release spend want 0 (rod expended, no Arrow)")
    # No >=2 / >=3 firing gates or spend-2 blocks anywhere in
    # B25 (no simultaneous two-arrow sentence; BOW2 deliberately
    # not applied -- the second shot is sequential via sect276).
    n2 = sum(k.count("b25_arrows >= 2") for k in tables.values())
    n3 = sum(k.count("b25_arrows >= 3") for k in tables.values())
    if n2 != 0:
        errors.append(f"bow arrows>=2 want x0 in B25 (no two-arrow sentence), got x{n2}")
    if n3 != 0:
        errors.append(f"bow arrows>=3 want x0, got x{n3}")
    if any("~ b25_arrows = b25_arrows - 2" in k for k in tables.values()):
        errors.append("bow spend-2 decrement want x0 in B25 (no two-arrow narrative)")
    # Spend-1 targets (new): exactly 1 call each, loud prints,
    # temp name; global call-site census exactly the 10 targets.
    for sid in ERASE_NEW:
        k = tables.get(sid, "")
        if k.count("b25_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow/Quiver/Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    got_spend_sites = {sid: k.count("b25_use_arrow()")
                       for sid, k in tables.items() if "b25_use_arrow()" in k}
    if got_spend_sites != {sid: 1 for sid in ERASE_NEW}:
        errors.append(f"arrow spend call sites want exactly {sorted(ERASE_NEW)} x1, got {sorted(got_spend_sites.items())}")
    # Erase positions: before the release token (RNT roll /
    # combat call / exit divert / first choice).
    for sid, tok in sorted(ERASE_BEFORE.items()):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find(tok)):
            errors.append(f"sect{sid} arrow erase not before '{tok}'")
    # P2 anchors retained after the erase blocks (sect248 wish
    # anchor + RNT anchors at sects161/198/272).
    for sid in GWM_BOW_SECTS:
        if P2_RNT_ANCHOR.strip() not in tables.get(sid, ""):
            errors.append(f"sect{sid} P2 RNT anchor line missing (p2 idempotence anchor)")
    if P2_ANCHOR_248.strip() not in tables.get(248, ""):
        errors.append("sect248 P2 wish anchor line missing (p2 idempotence anchor)")
    # Shaft-word FP sects spend/gate-free.
    for sid in SHAFT_FP_SECTS:
        kk = tables.get(sid, "")
        if "b25_use_arrow()" in kk or "b25_bow_held" in kk:
            errors.append(f"sect{sid} shaft-FP knot bow-altered (want untouched)")
    # GWM-Bow RNT sects exactly 3 (R1: mods read b25_gwm_bow()
    # proficiency helper + Bow held; P2 inline GWM-any+Bow form gone).
    n_gwm_knots = sum(k.count("b25_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 3:
        errors.append(f"GWM-Bow helper call sites want exactly 3 in B25 (R1), got {n_gwm_knots}")
    _gwm_inline = sorted(sid for sid, k in tables.items()
                         if "b25_gwm_bow() == 1 and b25_has_bow == 1" in k)
    if _gwm_inline != GWM_BOW_SECTS:
        errors.append(f"GW-with-Bow mod sects want {GWM_BOW_SECTS}, got {_gwm_inline}")
    for sid in GWM_BOW_SECTS:
        if tables.get(sid, "").count("b25_gwm_bow() == 1 and b25_has_bow == 1") != 1:
            errors.append(f"sect{sid} GW-with-Bow mod want exactly 1 (R1 drift)")
    if any("b25_has_gm(GrandWeaponmastery) == 1 and b25_has_bow == 1" in k for k in tables.values()):
        errors.append("P2 inline GWM-any+Bow mod residue (R1 replaced by b25_gwm_bow())")
    # No confiscation mechanic in B25: 0 confiscation setters
    # in generated chunks (clone flags inert parity at 0; no
    # confiscated term in any fire gate asserted above).
    n_conf_set = sum(k.count("~ b25_bow_confiscated = 1")
                     for k in tables.values())
    n_gear_set = sum(k.count("~ b25_gear_confiscated = 1")
                     for k in tables.values())
    if n_conf_set != 0 or n_gear_set != 0:
        errors.append(f"confiscation setters want x0 in B25 chunks, got bow x{n_conf_set} gear x{n_gear_set}")
    # Loot arrow takes held (P2): sects101/330 +2, sects109/333
    # +3, exactly 1 each, no spend at the loot knots.
    for sid, amt in ((101, 2), (330, 2), (109, 3), (333, 3)):
        kk = tables.get(sid, "")
        if kk.count(f"~ b25_arrows = b25_arrows + {amt}") != 1:
            errors.append(f"sect{sid} loot arrow take want +{amt} x1 (P2 held)")
        if "b25_use_arrow()" in kk:
            errors.append(f"sect{sid} loot knot spend want 0 (P2 held)")
    # Silver Bow inert parity + wizard sync (rules-side, P2/P3;
    # verified here, no rules change). Both New and Veteran
    # builders grant bow state, hence the x2 picker/quiver counts.
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b25_bow_held() ===")
    hb_end = rules.find("=== function b25_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b25_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b25_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b25_has_bow + b25_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b25_has_silver_bow = 0") != 1:
        errors.append("rules.ink b25_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("~ b25_has_silver_bow = 1") != 0:
        errors.append("rules.ink Silver Bow grants want 0 (inert parity, neither wizard path)")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 (New+Veteran GWM pickers, P3)")
    if rules.count("~ b25_arrows = 6") != 2 or rules.count("~ b25_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (New kit + Veteran quiver, P3)")
    if rules.count("function b25_gwm_bow") != 1:
        errors.append("rules.ink b25_gwm_bow helper want x1 (R1: 3 knot call sites sects161/198/272)")
    if rules.count("~ b25_bow_confiscated = 1") != 0:
        errors.append("rules.ink b25_bow_confiscated setter want 0 (inert clone VAR in B25; no confiscation mechanic)")
    n_silver_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_silver_choices += 1
    if n_silver_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_silver_choices}")
    # No bow-gated leg targets a death terminal.
    for _sid, tgt in FIRE_LEGS + [SECOND_LEG]:
        if tgt in death_set:
            errors.append(f"sect{_sid} bow-gated leg targets death sect{tgt} (P5 conflict)")
    # Label audit for touched bow sids (<=85, no sect numbers,
    # distinct).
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

    # ---- media verify ------------------------------------------------
    src_dir = source_dir()
    census_src = source_census(src_dir)
    want_census = {}
    for n, sid in sorted(LARGE_MAP.items()):
        want_census.setdefault(f"ill{n}.png", []).append(
            (sid, source_figure_k(src_dir, sid, f"ill{n}.png")))
    INSERT_FLAT = [(sid, fn, k, kind)
                   for sid, pls in sorted(INSERT_MAP.items())
                   for fn, k, kind in pls]
    for sid, fn, k, _kind in INSERT_FLAT:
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
        errors.append(f"sect-png specials want 0 (B25 census), got {sectpng}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + [9, 11, 30, 33, 51, 74, 91, 109, 120, 126, 130, 330])
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
    if ILLSTRAT_SECTS != want_illstrat:
        errors.append("ILLSTRAT_SECTS constant drift vs primary+secondary claim list (bug)")
    # Verified secondary reps: each listed sect holds a real
    # placement of its claimed file(s); the secondary sect set
    # equals the distinct first-occurrence sect set of the 12
    # small files except the one sect91 erratum (B23 form).
    _ins_k = {(sid, fn): k for sid, fn, k, _kind in INSERT_FLAT}
    for sid, fns in sorted(ILLSTRAT_REP.items()):
        for fn in fns:
            if (sid, _ins_k[(sid, fn)]) not in census_src.get(fn, []):
                errors.append(f"illstrat representative sect{sid}/{fn} not in source census")
    _first_sects = sorted({min(s for s, _k in v)
                           for fn, v in census_src.items()
                           if fn.startswith("small")})
    if _first_sects != [9, 11, 30, 33, 51, 74, 109, 120, 126, 130, 141, 330]:
        errors.append(f"small first-occurrence sects drift: got {_first_sects}")
    # Erratum asserted (B23 form): sect91/small1 claimed rep
    # must NOT be a real placement; actual small1 placements
    # are sects141/200 (placement scan wins over the index).
    for sid, fn in sorted(ILLSTRAT_ERRATUM.items()):
        if source_figure_k(src_dir, sid, fn) is not None:
            errors.append(f"illstrat erratum sect{sid}/{fn} now placed in source (re-derive P4 erratum)")
        if any(s == sid for _fn, v in census_src.items() for s, _k in v):
            errors.append(f"illstrat erratum sect{sid} now has a figure placement (re-derive P4 erratum)")
    if census_src.get("small1.png") != [(141, 1), (200, 2)]:
        errors.append(f"small1 actual placements want [(141,1),(200,2)] (sect91 erratum), got {census_src.get('small1.png')}")
    if ILLSTRAT_ERRATUM != {91: "small1.png"}:
        errors.append(f"illstrat erratum pin want {{91: small1.png}}, got {ILLSTRAT_ERRATUM}")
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
    for sid, ins_file, k, _kind in INSERT_FLAT:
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
    want_ins = {sid: [fn for fn, _k, _kind in pls]
                for sid, pls in INSERT_MAP.items()}
    if ins_hits != want_ins:
        mism = sorted(set(ins_hits) | set(want_ins))
        mism = [sid for sid in mism if ins_hits.get(sid) != want_ins.get(sid)]
        errors.append(f"insert placements want 27 exact, mismatch sids={mism}: "
                      f"got { {s: ins_hits.get(s) for s in mism} } "
                      f"want { {s: want_ins.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in ins_hits.values())}")
    small_uniq = {fn for _sid, fn, _k, kind in INSERT_FLAT if kind == "small"}
    sect_uniq = {fn for _sid, fn, _k, kind in INSERT_FLAT if kind == "sect-special"}
    if len(small_uniq) != 12:
        errors.append(f"small unique want 12, got {len(small_uniq)}: {sorted(small_uniq)}")
    if len(sect_uniq) != 0:
        errors.append(f"sect-special unique want 0, got {len(sect_uniq)}: {sorted(sect_uniq)}")
    for sid, fn, k, _kind in INSERT_FLAT:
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
    for fn in all_hits:
        if not re.fullmatch(r"(ill|small)\d+\.png", fn):
            errors.append(f"frontmatter/non-warrant IMAGE want 0 (skipped/frontmatter-only), got {fn}")
            break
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
    print(f"p4: media verify 47 placements intact (20 ill + 27 small inserts)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/32 sects match={illstrat_ok} (11 secondary reps verified + sect91 erratum asserted)")
    print(f"p4: bow census48 fire-source={len(FIRE_SOURCE)} "
          f"second={len(SECOND_SOURCE)} erase-target={len(ERASE_TARGET)} "
          f"result={len(RESULT_SECTS)} loot={len(LOOT_SECTS)} "
          f"fp={len(FP_SECTS)} shaft-fp={len(SHAFT_FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS) + 1} notice={len(NOTICE_MAP)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B23 P3 form): in-pipeline sees the P5-deferred
    # TODOs held; a rerun sees the same 19 (P4-owned categories must
    # be 0 either way; bow TODOs do not exist in B25 P3 baseline).
    _deferred = {"immunity": 7, "temp-mods": 5, "evade-rounds": 7}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity7/temp-mods5/evade-rounds7, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
