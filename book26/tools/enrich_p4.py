#!/usr/bin/env python3
"""P4 danger + bow-strict + media38 for Book 26 (idempotent).

One file, sectioned passes (B22/B23/B24/B25 P4 method, re-derived
for B26 numbers from B26 source + post-P3 generated graph): rules
bow helpers, bow explicit ops, danger suffix pass (empty B25-style
map, census-asserted; the one choice-shaped death leg is held
factual per the B26 sect316->271 factual form), small media inserts, then
combined fail-loud audits. Section numbers, stat numbers and Ink
code templates only. Match patterns avoid body prose (choice
lines + divert targets + markers; danger labels regex-captured).

Danger (post-P3 generated graph):
- Terminals 6 verified: 5 pure death (game_over only, 0 choices,
  0 sect diverts) [104,149,249,271,329] + sect350 victory
  (-> END only, 0 choices, 0 sect diverts). No END-death and no
  paged-death terminal in B26 (source-wide lose-all-ENDURANCE
  scan 0 hits; death-word signal sects 22 are narrative mentions
  plus terminals 149/329 themselves).
- Danger 0 legs / 0 knots coded at P4: choice legs into the
  death set = 1 only, sect316->271, held FACTUAL (win-rounds
  combat-outcome declaration, sibling ->255 live; B26 win-rounds
  form -- becomes gated forced routing on the recorded round
  count at P5 with the other B26 win-rounds sects, never danger).
  Every other entry into the death set is a forced non-choice
  branch x4 (28/149, 36/104, 193/249, 265/329 -- RNT bands) --
  skipped, unmarked. Forced branch to victory 350 x1 (60/350).
  Direct ->game_over choice legs 0. Death-only closure extra {}
  (closure == death set exactly). Fixed-loss survived-if sects
  125/199/239/317 verified forced (single forward divert each,
  death only via the lw_dead check, no choice leg to a terminal).
- Notice 0 coded: no ungated genuine death choice leg exists.
  notice_texts {} locked. All-choice-gated knots {41} at P4
  (sect41 lose-item tunnel, leave leg gated on pool-empty).

Media (source placement scan AUTHORITATIVE):
- 38 maintext <figure> placements = 20 large illN + 18 small +
  0 sect-png specials; 32 distinct inline PNGs (20 ill +
  small1-12). Large ills already via draft, verified 1:1
  fail-loud (ill1-20 -> sect 26/33/50/74/86/91/109/127/146/156/
  190/197/226/247/261/283/300/315/328/341; placement + PNG
  present + source byte-identity 20/20; calibration source-K ==
  Ink prose-before-IMAGE 20/20).
- Small: 18 placements / 12 unique (small1 x3, small5 x3,
  small2/small10 x2, small3/small4/small6/small7/small8/small9/
  small11/small12 x1; all small1-12 present) inserted at figure
  position (para-count K == source maintext <p>-before-<figure>)
  + PNG copy to build/full; exact sect/file/K list is
  INSERT_MAP below (sect35 carries two smalls: small8 K1 +
  small5 K3 -- multi-placement knot). Source PNGs are .png in
  the XHTML dir (no conversion; B25 copy path mirrored).
  Source PNG inventory 72 files; frontmatter PNGs have 0 sect
  placements -> display-only, NOT copied and NOT packed.
- illstrat.htm: Primary 20 sect hrefs = large sects in ill
  order (exact); the ill19 text label reads Section 333 while
  its href and the placement are sect328 (erratum 1, asserted).
  Secondary 12 sect hrefs in href order [1,11,35,51,67,131,
  209,217,230,290,318,350] each hold a real small placement,
  but as first-occurrence representatives the list errs once
  (erratum 2): sect131 is given for small5 although small5
  first occurs at sect35 (shared with small8, K1 vs K3), so
  the distinct first-occurrence set is 11 sects with sect131
  the extra 12th entry. Placement scan wins; both errata are
  asserted fail-loud below.
- Cover: draft EPUB cover.jpg -> cover-fit 480x800 in
  build/full (no change at P4); packaging is NOT pipeline
  (shared package_media --check at P4 as in B24/B25; with-media
  build stays P6).

Bow (B22/B23/B24/B25 P4 method re-derived for B26 numbers;
implicit-spend ruling = B25 precedent, strict gate + spend on
implied shots, logged in decisions.log p4-bow):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 54 sects
  maintext (== ingest bow-signal list). Disjoint partition
  asserted: FIRE_SOURCE 6 [22,154,161,212,222,273] (possess-Bow
  + wish-to-use legs ->256/211/102/19/146/304) + COMPOUND_SOURCE
  3 [32,228,251] (Bow+Magi-magic+Guardian-or-higher shot legs
  P2-coded ->259/164/164, dests narrate the loosed shaft) +
  COMPOUND_HELD 2 [243,337] (compound leg ->337 narrates NO
  shot: an Arrow is taken and held burning, never loosed, and
  no erase sentence exists -- held P2 compound, spend 0 per the
  P2 source-literal no-erase ruling) + ERASE1_TARGET 7
  [19,102,164,211,256,259,304] (release knots narrating the
  player's loosed arrow; 164/259 also carry the P2-coded
  GWM-with-Bow +5 RNT mods -- spend paid at release, before
  the roll, B22/B25 form) + ERASE2_TARGET 1 [146] (explicit
  fire-twice volley, erase-2 sentence, sole inbound 222;
  spend-2 before its combat call, combat args untouched) +
  RESULT 5 [17,18,25,119,237] (direct release outcomes; spend
  paid at the releases) + LOOT 5 [37,144,167,238,332] (arrow
  takes +1/+3/+3/+6/+1, P2-coded tunnels held) + ERASE_HELD_P2
  2 [165,235] (explicit erase-2 and all-Arrows-clear sentences,
  P2-coded, held; no double-code) + FP 23 [13,29,41,58,76,94,
  129,141,166,191,202,236,239,254,275,279,280,291,296,297,317,
  318,333] (enemy/incoming/trap arrows, arrow slits, sect41
  enemy-shaft damage tunnel P2-coded; no player shot fired).
  Shaft-word-only sects 10 outside the scan asserted
  spend/gate-free.
- Pure fire legs gated strict x6 relabelled [Fire your Bow.]
  x6: gate {b26_bow_held() == 1 and b26_has_quiver == 1 and
  b26_arrows >= 1} x5 (equipmnt rule: must possess a Quiver
  and at least one Arrow; each use erases an Arrow), BOW2 gate
  {b26_bow_held() == 1 and b26_has_quiver == 1 and
  b26_arrows >= 2} x1 at sect222 (dest sect146 looses two
  arrows per its explicit erase-2 sentence; B26 sect146 erase-2 form).
  All 6 gated from ungated (P2 held every Bow leg open).
  Compound shot legs x3 tightened from the P2
  Bow+Magi+Guardian compound to the same strict terms plus
  Magi-magic+Guardian (labels kept); sect243 compound held
  exact (no-shot class above). No second-shot leg exists in
  B26 (fire-twice wording is sect146 only, coded spend-2).
  No confiscated term: B26 has no confiscation mechanic
  (0 setters in chunks+rules asserted). Open fallbacks kept
  ungated at every fire/compound source (22->214, 154->50,
  161->29, 212->325, 222->108, 273->192, 32->45, 228/251->293,
  243->105). Discipline siblings held as P2-coded (verified)
  at sects22/32/154/161/212/222/228/251/273.
- Entry erases 0-safe loud b26_use_arrow ("Fired 1 Arrow.
  Arrows: {n}."; blocked else-print "Arrow not fired...") x7
  at the release knots (164/259/19 before their RNT rolls,
  102/211/256/304 before their forward diverts) + spend-2
  loud b26_use_two_arrows x1 at sect146 before its combat
  call. Helpers b26_bow_held/b26_use_arrow/b26_use_two_arrows
  added to rules.ink at P4 (B26 rules carried only the
  b26_has_bow/b26_arrows/b26_has_quiver VARs from P2/P3).
  GWM-Bow RNT sects 2 [164,259] (P2-coded inline mods held
  exact; b26_gwm_bow() call sites 2). No Silver Bow in B26
  (0 setters, 0 mentions asserted; weapons formula x2 without
  a silver term; [Bow (RNT +5)] x2; quiver+arrows=6 wizard
  grants paired x2). Loot sects37/144/167/238/332 arrow takes
  held (P2-coded +1/+3/+3/+6/+1 tunnels asserted at P4).
  Sect146 is a combat sect: gate + spend coded here, combat
  tuple/args untouched (P5 owns combat specials).

Idempotent: bow explicit ops skip knots containing `// P4:`;
rules helper pass skips when the helpers are already present;
danger pass is a no-op on the empty B26 map (the census is
asserted fail-loud in verify); media insert pass skips
placements whose IMAGE line is present. Fails loudly (exit 1)
if any expected pattern is missing or any census drifts.
Stage-local note (B19-B25 semantics): the danger/all-gated
censuses describe the P4-stage code state (pre-P5 gates);
rerun at the P4 stage. TODO held at P4: immunity19 /
evade-deferred7 / evade-rounds1 / temp-mods1 = 28 (P5-owned,
asserted exact-or-cleared per B24/B25 P4 form; P4 adds/clears
none).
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
BOOK26 = HERE.parent
FULL = BOOK26 / "build" / "full"
CHUNKS = book_paths(BOOK26).chunks
RULES = BOOK26 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# B26 danger map: EMPTY (0 genuine choice legs -- census in
# docstring). The sole choice-shaped leg into the death set,
# sect316->271, is FACTUAL (win-rounds declaration), held
# ungated/unmarked P5-owned per B26 sect316 form; the empty
# danger lock {} in qa_config is asserted fail-loud in verify.
DANGER_MAP = {}


# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [104, 149, 249, 271, 329]
# END-death terminals: none in B26 (no lose-all-ENDURANCE sect).
END_DEATH_TERMS = []
# Paged-death terminals (Continue paging -> game_over): none.
PAGED_DEATH_TERMS = []
VICTORY_TERM = 350

# Death-only closure extra: none in B26 (closure == death set).
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice branches to death terminals (4): RNT bands.
FORCED_DEATH = [(28, 149), (36, 104), (193, 249), (265, 329)]
# Forced/non-choice branch to victory 350 x1 (skipped, unmarked).
FORCED_VICTORY = [(60, 350)]

# Factual win-rounds declaration leg into a death terminal,
# P5-owned and NOT danger-coded at P4: sect316->271 (sibling
# ->255 live; becomes gated forced routing on win_rounds at
# P5 per B26 win-rounds form). Held asserted below.
FACTUAL_DEATH_LEGS = {(316, 271)}

# Fixed-loss survived-if sects (forced, verified): single
# forward divert each, death only via lw_dead -> game_over.
FIXED_LOSS_SECTS = {125: 336, 199: 349, 239: 279, 317: 279}

# Notice legs: none in B26 (no ungated genuine death leg).
NOTICE_MAP = {}
NOTICE_TEXT = ""

# Gated-coded choice legs into death terminals: none in B26 at P4.
# Dual-stage (P5 recode): post-P5 sect316->271 is win-rounds-gated
# forced routing ({b26_win_rounds >= 5}, a slow WIN -- factual leg,
# not a player death choice); danger {} lock unchanged.
GATED_DEATH_HELD = set()
GATED_DEATH_POSTP5 = {(316, 271)}

# Direct ->game_over choice legs: none exist in B26 (census 0).
DIRECT_GAMEOVER_CHOICES = []

# All-choice-to-death knots at P4 (stage-local, pinned): none
# in B26 (sect316 also carries the live factual sibling ->255).
ALL_DEATH_CHOICE_KNOTS = []

# All-choice-gated knots at P4 (stage-local): sect41 only
# (lose-item tunnel; leave leg gated on pool-empty, P2-coded).
# Dual-stage (P5 recode): post-P5 the 13 win-rounds sects also have
# every choice leg gated ({b26_win_rounds <= N} / {>= N+1}).
ALL_GATED_KNOTS = [41]
ALL_GATED_KNOTS_POSTP5 = [25, 41, 45, 111, 119, 127, 163, 196, 208, 292, 293, 316, 342, 348]

# ---------------------------------------------------------------- bow
# Strict gates (equipmnt quiver+arrow rule; no confiscated term
# in B26 -- no confiscation mechanic exists, 0 setters asserted).
BOW_GATE = ("{b26_bow_held() == 1 and b26_has_quiver == 1 and "
            "b26_arrows >= 1}")
# BOW2 gate x1 at sect222 (dest sect146 looses two arrows).
BOW2_GATE = ("{b26_bow_held() == 1 and b26_has_quiver == 1 and "
             "b26_arrows >= 2}")
# Tightened compound shot gate (strict terms + source compound).
COMPOUND_GATE = ("{b26_bow_held() == 1 and b26_has_quiver == 1 and "
                 "b26_arrows >= 1 and b26_has_gm(MagiMagic) == 1 and "
                 "b26_is_guardian() == 1}")

# Bow census (raw word-boundary scan = 54 sects; disjoint,
# union asserted). Shaft-only sects (no bow/arrow/quiver word)
# are FP outside this scan -- asserted spend/gate-free below.
BOW54 = [13, 17, 18, 19, 22, 25, 29, 32, 37, 41, 58, 76, 94, 102,
         119, 129, 141, 144, 146, 154, 161, 164, 165, 166, 167,
         191, 202, 211, 212, 222, 228, 235, 236, 237, 238, 239,
         243, 251, 254, 256, 259, 273, 275, 279, 280, 291, 296,
         297, 304, 317, 318, 332, 333, 337]
FIRE_SOURCE = [22, 154, 161, 212, 222, 273]
COMPOUND_SOURCE = [32, 228, 251]
COMPOUND_HELD = [243, 337]
ERASE1_TARGET = [19, 102, 164, 211, 256, 259, 304]
ERASE2_TARGET = [146]
RESULT_SECTS = [17, 18, 25, 119, 237]
# Downstream of the releases (outside the raw scan): spend was
# paid at the release knots, asserted spend-free below.
DOWNSTREAM_SECTS = [9, 30, 44, 65, 130, 159, 189, 244, 336, 340]
LOOT_SECTS = [37, 144, 167, 238, 332]
ERASE_HELD_P2 = [165, 235]
FP_SECTS = [13, 29, 41, 58, 76, 94, 129, 141, 166, 191, 202, 236,
            239, 254, 275, 279, 280, 291, 296, 297, 317, 318, 333]
# Shaft-word-only sects (no bow-word hit; no player arrow shot
# -- FP outside the bow scan).
SHAFT_FP_SECTS = [63, 109, 131, 174, 180, 201, 233, 242, 258, 339]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(22, 256), (154, 211), (161, 102), (212, 19),
             (222, 146), (273, 304)]
# Compound shot legs tightened at P4: (source sid, target).
COMPOUND_LEGS = [(32, 259), (228, 164), (251, 164)]

# Pre-P4 fire-leg lines (exact; all ungated at P2, held open
# for the P4 bow audit).
FIRE_OLD = {
    22: "+ [Use it.] **Use it.** -> sect256",
    154: "+ [Use it.] **Use it.** -> sect211",
    161: "+ [Use it.] **Use it.** -> sect102",
    212: "+ [Use it.] **Use it.** -> sect19",
    222: "+ [Use it.] **Use it.** -> sect146",
    273: "+ [Use it.] **Use it.** -> sect304",
}
# Pre-P4 compound lines (exact P2 forms).
COMPOUND_OLD = {
    32: ("+ {b26_has_bow == 1 and b26_has_gm(MagiMagic) == 1 and "
         "b26_is_guardian() == 1} [Fire your Bow with Magi-magic as a "
         "Kai Grand Guardian or higher.] **Fire your Bow with "
         "Magi-magic as a Kai Grand Guardian or higher.** -> sect259"),
    228: ("+ {b26_has_bow == 1 and b26_has_gm(MagiMagic) == 1 and "
          "b26_is_guardian() == 1} [Fire your Bow with Magi-magic as a "
          "Kai Grand Guardian or higher.] **Fire your Bow with "
          "Magi-magic as a Kai Grand Guardian or higher.** -> sect164"),
    251: ("+ {b26_has_bow == 1 and b26_has_gm(MagiMagic) == 1 and "
          "b26_is_guardian() == 1} [Fire your Bow with Magi-magic as a "
          "Kai Grand Guardian or higher.] **Fire your Bow with "
          "Magi-magic as a Kai Grand Guardian or higher.** -> sect164"),
}
COMPOUND_LABEL = ("[Fire your Bow with Magi-magic as a Kai Grand "
                  "Guardian or higher.] **Fire your Bow with Magi-magic "
                  "as a Kai Grand Guardian or higher.**")
# Held compound line at sect243 (no-shot class, exact P2 form).
COMPOUND_HELD_LINE = (
    "+ {b26_has_bow == 1 and b26_has_gm(MagiMagic) == 1 and "
    "b26_is_guardian() == 1} [Use Magi-magic with your Bow as a Kai "
    "Grand Guardian or higher.] **Use Magi-magic with your Bow as a "
    "Kai Grand Guardian or higher.** -> sect337")

# GWM-Bow RNT release knots in B26: sects164/259 (P2-coded mods
# read b26_gwm_bow(); call sites 2, asserted held).
GWM_BOW_SECTS = [164, 259]
P2_RNT_ANCHOR_164 = "// P2: RNT band coded (GWM-with-Bow+5)\n"
P2_RNT_ANCHOR_259 = "// P2: RNT band coded (GWM-with-Bow+5)\n"
P2_RNT_ANCHOR_19 = "// P2: RNT band coded (GH+2 Assim+1)\n"

# Sole inbound sets for release knots (+ result knots).
EXPECTED_INBOUND = {
    102: [161], 19: [212], 211: [154], 256: [22], 304: [273],
    146: [222], 259: [32], 164: [228, 251], 337: [243],
    17: [102, 233, 339], 237: [164], 25: [164], 119: [259],
    18: [259],
}

# Release-knot erase-before tokens (position asserted in
# verify): RNT roll / exit divert / combat call.
ERASE_BEFORE = {
    19: "~ temp roll19 = roll_rnt()",
    164: "~ temp roll164 = roll_rnt()",
    259: "~ temp roll259 = roll_rnt()",
    102: "-> sect17", 211: "-> sect340", 256: "-> sect244",
    304: "-> sect159", 146: "-> combat(",
}

# Open fallback sibling (target) kept ungated at every fire
# and compound source.
FALLBACKS = {22: 214, 154: 50, 161: 29, 212: 325, 222: 108,
             273: 192, 32: 45, 228: 293, 251: 293, 243: 105}

# P2-gated discipline siblings held at fire/compound sources
# (verified token-exact in the chunk choice lines).
DISC_SIBLINGS_HELD = {
    22: [(335, "b26_has_gm(KaiAlchemy) == 1"),
         (72, "b26_has_gm(MagiMagic) == 1")],
    154: [(310, "b26_has_gm(KaiAlchemy) == 1"),
          (195, "b26_has_gm(MagiMagic) == 1")],
    161: [(339, "b26_has_gm(KaiAlchemy) == 1"),
          (233, "b26_has_gm(MagiMagic) == 1")],
    212: [(7, "b26_has_gm(KaiAlchemy) == 1"),
          (106, "b26_has_gm(MagiMagic) == 1")],
    222: [(215, "b26_has_gm(KaiAlchemy) == 1")],
    273: [(203, "b26_has_gm(KaiAlchemy) == 1"),
          (148, "b26_has_gm(MagiMagic) == 1")],
    32: [(184, "b26_has_gm(KaiAlchemy) == 1"),
         (278, "b26_has_gm(Elementalism) == 1")],
    228: [(268, "b26_has_gm(KaiAlchemy) == 1"),
          (81, "b26_has_gm(Elementalism) == 1")],
    251: [(268, "b26_has_gm(KaiAlchemy) == 1"),
          (81, "b26_has_gm(Elementalism) == 1")],
}

# Loot arrow takes held (P2-coded): sid -> amount.
LOOT_AMOUNTS = {37: 1, 332: 1, 144: 3, 167: 3, 238: 6}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map,
# draft-verified 1:1 in the census calibration in verify).
LARGE_MAP = {
    1: 26, 2: 33, 3: 50, 4: 74, 5: 86, 6: 91, 7: 109, 8: 127,
    9: 146, 10: 156, 11: 190, 12: 197, 13: 226, 14: 247,
    15: 261, 16: 283, 17: 300, 18: 315, 19: 328, 20: 341,
}

# Insert figures: sid -> [(file, K, kind), ...] in K order;
# K = source maintext <p> count before the <figure>. 18 small
# placements / 12 distinct; sect35 carries two placements.
INSERT_MAP = {
    1: [("small1.png", 1, "small")],
    11: [("small10.png", 1, "small")],
    35: [("small8.png", 1, "small"), ("small5.png", 3, "small")],
    51: [("small3.png", 1, "small")],
    67: [("small2.png", 1, "small")],
    103: [("small10.png", 2, "small")],
    121: [("small1.png", 1, "small")],
    131: [("small5.png", 2, "small")],
    160: [("small5.png", 2, "small")],
    209: [("small6.png", 1, "small")],
    217: [("small9.png", 1, "small")],
    230: [("small12.png", 1, "small")],
    290: [("small4.png", 2, "small")],
    316: [("small2.png", 1, "small")],
    318: [("small7.png", 1, "small")],
    322: [("small1.png", 2, "small")],
    350: [("small11.png", 1, "small")],
}

# illstrat secondary representatives VERIFIED against the
# placement scan: every listed sect holds its claimed file(s).
ILLSTRAT_REP = {1: ["small1.png"], 11: ["small10.png"],
                35: ["small8.png", "small5.png"],
                51: ["small3.png"], 67: ["small2.png"],
                131: ["small5.png"], 209: ["small6.png"],
                217: ["small9.png"], 230: ["small12.png"],
                290: ["small4.png"], 318: ["small7.png"],
                350: ["small11.png"]}

# illstrat errata (placement scan wins; asserted fail-loud):
# (1) ill19 text label Section 333 vs href/placement sect328.
# (2) secondary first-representative for small5 given as
# sect131 although small5 first occurs at sect35 (shared with
# small8); distinct first-occurrence sects = 11, not the
# listed 12.
ILLSTRAT_ERRATUM_TEXT = {19: (328, 333)}
ILLSTRAT_ERRATUM_FIRST = {131: "small5.png"}

# Full illstrat href list in file order (20 primary + 12
# secondary claims).
ILLSTRAT_SECTS = [26, 33, 50, 74, 86, 91, 109, 127, 146, 156,
                  190, 197, 226, 247, 261, 283, 300, 315, 328,
                  341, 1, 11, 35, 51, 67, 131, 209, 217, 230,
                  290, 318, 350]

# Rules bow-helper block (inserted after b26_weapons_total;
# B26 carried VARs only at P3). No book prose.
BOW_HELPERS = (
    "// ---------- P4(B26): Bow firing helpers (equipmnt quiver+arrow\n"
    "// rule; strict gates/spends coded in enrich_p4) ----------\n"
    "=== function b26_bow_held() ===\n"
    "{ b26_has_bow == 1:\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n"
    "=== function b26_use_arrow() ===\n"
    "{ b26_bow_held() == 0:\n"
    "    ~ return 0\n"
    "}\n"
    "{ b26_arrows > 0:\n"
    "    ~ b26_arrows = b26_arrows - 1\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n"
    "=== function b26_use_two_arrows() ===\n"
    "{ b26_bow_held() == 0:\n"
    "    ~ return 0\n"
    "}\n"
    "{ b26_arrows >= 2:\n"
    "    ~ b26_arrows = b26_arrows - 2\n"
    "    ~ return 2\n"
    "}\n"
    "{ b26_arrows == 1:\n"
    "    ~ b26_arrows = b26_arrows - 1\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n")
WEAPONS_TOTAL_LINE = "~ return LIST_COUNT(weapons) + b26_has_bow\n"


def rules_pass(errors):
    """Insert P4 bow helpers into rules.ink once (idempotent)."""
    if not RULES.exists():
        errors.append("rules.ink missing (P4 helper pass)")
        return
    text = read_text(RULES)
    orig = text
    if "Bow firing gates/spends are P4;" in text:
        text = text.replace(
            "Bow firing gates/spends are P4;",
            "Bow firing gates/spends coded at P4 (enrich_p4);", 1)
    if "firing spends P4\n" in text:
        text = text.replace("firing spends P4\n",
                            "firing spends P4 (helpers below)\n")
    if "=== function b26_use_arrow() ===" not in text:
        pos = text.find(WEAPONS_TOTAL_LINE)
        if pos < 0:
            errors.append("rules.ink: b26_weapons_total anchor "
                          "missing (P4 helper pass)")
        else:
            at = pos + len(WEAPONS_TOTAL_LINE)
            text = text[:at] + "\n" + BOW_HELPERS + text[at:]
    if text != orig:
        write_text(RULES, text)
        print("p4: rules bow helpers inserted/updated")


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b26_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b26_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow/Quiver/Arrows). Arrows: {b26_arrows}.**\n"
            + "}\n")


def erase2_block(sid, note):
    return ("// P4: arrow erase-2 entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b26_use_two_arrows()\n" % sid
            + "{ fired%d == 2:\n" % sid
            + "    **Fired 2 Arrows. Arrows: {b26_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow (only 1 held; second shot unfired). Arrows: {b26_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrows not fired (no Bow/Quiver/Arrows). Arrows: {b26_arrows}.**\n"
            + "}\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess a Bow + wish to use it) -> strict
    # gate + Fire your Bow. label. All 6 gated from ungated
    # (P2 held every Bow leg open for the P4 audit). Sect222
    # takes the BOW2 gate (dest sect146 looses two arrows).
    fire_notes = {
        22: ("gated from ungated possess-Bow wish leg to "
             "held+quiver+arrow; neither fallback sect214 open; "
             "discipline legs sects335/72 P2-gated held"),
        154: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; neither fallback sect50 open; "
              "discipline legs sects310/195 P2-gated held"),
        161: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; choose-not fallback sect29 "
              "open; discipline legs sects339/233 P2-gated held"),
        212: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; neither fallback sect325 open; "
              "discipline legs sects7/106 P2-gated held"),
        222: ("gated from ungated possess-Bow wish leg to BOW2 "
              "held+quiver+2arrows (dest sect146 explicit "
              "fire-twice erase-2 volley); neither fallback "
              "sect108 open; discipline leg sect215 P2-gated held"),
        273: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; neither fallback sect192 open; "
              "discipline legs sects203/148 P2-gated held"),
    }
    for sid, tgt in FIRE_LEGS:
        gate = BOW2_GATE if sid == 222 else BOW_GATE
        new = ("// P4: Bow strict held+quiver+arrow (%s)\n"
               % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (gate, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
    # Compound shot legs (Bow+Magi+Guardian; dests narrate the
    # loosed shaft) -> tightened strict compound, label kept.
    for sid, tgt in COMPOUND_LEGS:
        new = ("// P4: Bow strict compound tightened "
               "(held+quiver+arrow plus Magi-magic+Grand "
               "Guardian-or-higher per source condition; dest "
               "narrates the loosed arrow, spend at release)\n"
               + "+ %s %s -> sect%d" % (COMPOUND_GATE,
                                         COMPOUND_LABEL, tgt))
        add(sid, ("str", COMPOUND_OLD[sid], new))
    # Entry erases at the release knots. One arrow per narrative
    # shot except sect146 (explicit two-arrow volley, spend-2).
    # RNT releases pay before the roll (B22/B25 form, P2 anchors
    # retained); divert releases pay before their diverts; the
    # sect146 combat release pays before its combat call (bow
    # spend only, combat name/stats/args untouched, P5-owned).
    add(19, ("str", P2_RNT_ANCHOR_19,
             erase_block(19, "sole 212 fire inbound; single-shot "
                             "narrative; before RNT roll")
             + P2_RNT_ANCHOR_19))
    add(164, ("str", P2_RNT_ANCHOR_164,
              erase_block(164, "228/251 compound inbound; "
                               "GWM-Bow RNT release; before RNT roll")
              + P2_RNT_ANCHOR_164))
    add(259, ("str", P2_RNT_ANCHOR_259,
              erase_block(259, "sole 32 compound inbound; "
                               "GWM-Bow RNT release; before RNT roll")
              + P2_RNT_ANCHOR_259))
    add(102, ("str", "-> sect17\n",
              erase_block(102, "sole 161 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect17\n"))
    add(211, ("str", "-> sect340\n",
              erase_block(211, "sole 154 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect340\n"))
    add(256, ("str", "-> sect244\n",
              erase_block(256, "sole 22 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect244\n"))
    add(304, ("str", "-> sect159\n",
              erase_block(304, "sole 273 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect159\n"))
    _combat146 = "-> combat(\"Shom\u2019zaa minions\", 33, 38, 0, 0, 0) ->\n"
    add(146, ("str", _combat146,
              erase2_block(146, "sole 222 BOW2 fire inbound; "
                                "explicit fire-twice volley; before "
                                "combat call (bow spend only, "
                                "combat args held)")
              + _combat146))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B22 shape).

    B26 DANGER_MAP = {} (0 genuine choice legs -- census in
    docstring; the sect316 factual leg is held in verify).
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
    cfg = json.loads((BOOK26 / "book.json").read_text(encoding="utf-8"))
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

    INSERT_MAP values are per-sect placement lists (B26: sect35
    carries two placements); inserts apply in descending-K
    order so earlier positions stay stable, and each placement
    skips independently when its IMAGE line is already present.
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
        if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=", "**")):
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
    # Phase A0: rules bow helpers (B26 carried VARs only).
    rules_pass(errors)
    # Phase A: explicit bow PATCHES (fire legs + compound
    # tightening + entry erases).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 26 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (B26: empty map, census-asserted).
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
    # Notice (B20 form): none coded in B26 (NOTICE_MAP empty).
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
    # Danger legs (B26: empty map -- 0 genuine choice legs).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b26_bow_held" in ln or "b26_has_quiver" in ln
                       or "b26_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    # Factual leg sect316->271: dual-stage (P5 recode). Pre-P5 it is
    # ungated/unmarked (win-rounds declaration held for P5); post-P5
    # both legs are win-rounds-gated forced routing
    # ({b26_win_rounds <= 4} ->255 / {b26_win_rounds >= 5} ->271) and
    # must stay unmarked (danger {} lock holds -- a slow WIN).
    for _sid, _tgt in sorted(FACTUAL_DEATH_LEGS):
        _ln = choice_line(tables.get(_sid, ""), _tgt)
        if not _ln:
            errors.append(f"sect{_sid} factual divert {_tgt} missing (no-divert rule)")
        elif _ln.strip().startswith("+ {") and "{b26_win_rounds >= 5}" not in _ln:
            errors.append(f"sect{_sid} factual leg {_tgt} gated non-P5-form (want held ungated or {{b26_win_rounds >= 5}})")
        if _ln and "(Danger!)" in _ln:
            errors.append(f"sect{_sid} factual leg {_tgt} wrongly danger-marked (P4/P5)")
        _sib = choice_line(tables.get(_sid, ""), 255)
        if not _sib:
            errors.append(f"sect{_sid} factual sibling 255 missing")
        elif _sib.strip().startswith("+ {") and "{b26_win_rounds <= 4}" not in _sib:
            errors.append(f"sect{_sid} factual sibling 255 gated non-P5-form (want ungated or {{b26_win_rounds <= 4}})")
    # Terminal forms: pure death game_over-only; victory END-only.
    for sid in DEATH_TERMS:
        k = tables.get(sid, "")
        if k.count("game_over") != 1 or _sect_divs(k) or choice_line(k, 0):
            errors.append(f"sect{sid} pure-death form drift (want game_over x1, 0 sect diverts, 0 choices)")
        if any(ln.strip().startswith("+") and "->" in ln for ln in k.splitlines()):
            errors.append(f"sect{sid} pure-death form drift (choice line present)")
    if tables.get(VICTORY_TERM, "").count("-> END") != 1 or _sect_divs(tables.get(VICTORY_TERM, "")):
        errors.append("sect350 victory form drift (want -> END x1, 0 sect diverts)")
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
    if got_gated_death not in (GATED_DEATH_HELD, GATED_DEATH_POSTP5):
        errors.append(f"gated death-leg census drift: got {sorted(got_gated_death)} want {sorted(GATED_DEATH_HELD)} (P4) or {sorted(GATED_DEATH_POSTP5)} (post-P5 win-rounds recode)")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    if got_forced_victory != want_forced_victory:
        errors.append(f"forced victory-leg census drift: got {sorted(got_forced_victory)} want {sorted(want_forced_victory)}")
    # Direct ->game_over choice legs held (none in B26).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra {} in B26).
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
    # All-choice-to-death knots pinned at P4: none in B26.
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
    # All-choice-gated knots == {41} at P4 stage (dual-stage: + the
    # 13 P5 win-rounds sects post-P5).
    got_all_gated = []
    for sid, k in sorted(tables.items()):
        ch = [ln.strip() for ln in k.splitlines()
              if ln.strip().startswith("+") and "->" in ln]
        if ch and all(c.startswith("+ {") or c.startswith("+{") for c in ch):
            got_all_gated.append(sid)
    if got_all_gated not in (ALL_GATED_KNOTS, ALL_GATED_KNOTS_POSTP5):
        errors.append(f"all-choice-gated knots want {ALL_GATED_KNOTS} (P4 stage) or {ALL_GATED_KNOTS_POSTP5} (post-P5), got {got_all_gated} (census drift)")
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
    # Fixed-loss survived-if sects held forced (single forward
    # divert, no choice leg, lw_dead guard retained).
    for sid, fwd in sorted(FIXED_LOSS_SECTS.items()):
        k = tables.get(sid, "")
        if _sect_divs(k) != [fwd]:
            errors.append(f"sect{sid} fixed-loss want single forward divert {fwd}, got {_sect_divs(k)}")
        if "~ check_death()" not in k or "-> game_over" not in k:
            errors.append(f"sect{sid} fixed-loss lw_dead guard missing (P2 drift)")
        if any(ln.strip().startswith("+") and "->" in ln for ln in k.splitlines()):
            errors.append(f"sect{sid} fixed-loss want forced/non-choice at P4")
    expect_divs = {316: [255, 271], 36: [104, 168, 185],
                   28: [149, 70, 98], 193: [249, 48],
                   265: [329, 172, 49], 60: [350],
                   125: [336], 199: [349], 239: [279], 317: [279],
                   22: [256, 335, 72, 214], 154: [211, 310, 195, 50],
                   161: [102, 339, 233, 29], 212: [19, 7, 106, 325],
                   222: [146, 215, 108], 273: [304, 203, 148, 192],
                   32: [259, 184, 278, 45],
                   228: [164, 268, 81, 293],
                   251: [164, 268, 81, 293], 243: [337, 105],
                   19: [44, 262, 30], 164: [25, 237],
                   259: [119, 18], 102: [17], 211: [340],
                   256: [244], 304: [159], 146: [9]}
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
    # Meal census cross-check (4 GH-exempt forced sects P2-coded).
    for sid in (37, 290, 315, 332):
        if "b26_require_meal" not in tables.get(sid, ""):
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
    census = (FIRE_SOURCE + COMPOUND_SOURCE + COMPOUND_HELD
              + ERASE1_TARGET + ERASE2_TARGET + RESULT_SECTS
              + LOOT_SECTS + ERASE_HELD_P2 + FP_SECTS)
    if sorted(census) != BOW54 or len(census) != len(set(census)):
        errors.append("bow census partition != raw54 (bug)")
    for sid in BOW54:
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
        for need in ("b26_bow_held() == 1", "b26_has_quiver == 1",
                     "b26_arrows >= 2" if sid == 222 else "b26_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if sid != 222 and "b26_arrows >= 2" in ln:
            errors.append(f"sect{sid} strict gate wrongly arrows>=2 (->sect{tgt}; only sect222 BOW2)")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Compound shot legs: tightened strict compound, label kept.
    for sid, tgt in COMPOUND_LEGS:
        ln = choice_line(tables.get(sid, ""), tgt)
        if not ln:
            errors.append(f"sect{sid} compound divert {tgt} missing (no-divert rule)")
            continue
        for need in ("b26_bow_held() == 1", "b26_has_quiver == 1",
                     "b26_arrows >= 1", "b26_has_gm(MagiMagic) == 1",
                     "b26_is_guardian() == 1"):
            if need not in ln:
                errors.append(f"sect{sid} compound strict gate term '{need}' missing on line (->sect{tgt})")
    # Held no-shot compound sect243 exact P2 form; sect337
    # spend-free (arrow held burning, never loosed; no erase
    # sentence in source -- P2 source-literal no-erase ruling).
    if COMPOUND_HELD_LINE not in tables.get(243, ""):
        errors.append("sect243 held compound line missing exact P2 form (no-shot class)")
    if "b26_bow_held" in tables.get(243, ""):
        errors.append("sect243 held compound wrongly tightened (no-shot class)")
    for sid in COMPOUND_HELD:
        if "b26_use_arrow()" in tables.get(sid, "") or "b26_use_two_arrows()" in tables.get(sid, ""):
            errors.append(f"sect{sid} no-shot held knot spend want 0")
    # Ungated fire/compound legs must be gone at their targets.
    for sid, tgt in FIRE_LEGS:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    for sid, tgt in COMPOUND_LEGS:
        if COMPOUND_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 compound leg remains (want tightened form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b26_bow_held" in ln or "b26_has_bow" in ln
              or "b26_has_quiver" in ln or "b26_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Discipline siblings held as P2-coded at fire/compound
    # sources (verified token-exact).
    for sid, sibs in sorted(DISC_SIBLINGS_HELD.items()):
        for tgt, token in sibs:
            ln = choice_line(tables.get(sid, ""), tgt)
            if token not in ln:
                errors.append(f"sect{sid} discipline sibling {tgt} want held gate '{token}' (P2 drift)")
    # Result/downstream knots spend-free (spend paid at the
    # releases; sect146 spend-2 covers its own combat call).
    for sid in RESULT_SECTS + DOWNSTREAM_SECTS:
        if "b26_use_arrow()" in tables.get(sid, "") or "b26_use_two_arrows()" in tables.get(sid, ""):
            errors.append(f"sect{sid} result/downstream knot spend want 0 (spend paid at release)")
    # No >=3 firing gates anywhere; >=2 only the sect222 BOW2
    # gate in chunks (sect146 spend-2 runs via the helper;
    # sect165 P2-held block uses a temp, not b26_arrows>=2).
    n2 = sum(k.count("b26_arrows >= 2") for k in tables.values())
    n3 = sum(k.count("b26_arrows >= 3") for k in tables.values())
    if n2 != 1 or tables.get(222, "").count("b26_arrows >= 2") != 1:
        errors.append(f"bow arrows>=2 want exactly x1 (sect222 BOW2 gate), got x{n2}")
    if n3 != 0:
        errors.append(f"bow arrows>=3 want x0 in B26, got x{n3}")
    # Spend-1 targets: exactly 1 call each, loud prints, temp
    # name; global call-site census exactly the 7 targets.
    for sid in ERASE1_TARGET:
        k = tables.get(sid, "")
        if k.count("b26_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow/Quiver/Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    got_spend_sites = {sid: k.count("b26_use_arrow()")
                       for sid, k in tables.items() if "b26_use_arrow()" in k}
    if got_spend_sites != {sid: 1 for sid in ERASE1_TARGET}:
        errors.append(f"arrow spend-1 call sites want exactly {sorted(ERASE1_TARGET)} x1, got {sorted(got_spend_sites.items())}")
    # Spend-2 target sect146: exactly 1 helper call, loud
    # prints, before the combat call; no direct decrement.
    k146 = tables.get(146, "")
    if (k146.count("b26_use_two_arrows()") != 1
            or "Fired 2 Arrows. Arrows:" not in k146
            or "fired146 =" not in k146
            or "b26_use_arrow()" in k146
            or "~ b26_arrows = b26_arrows - 2" in k146):
        errors.append("sect146 spend-2 want 1x fired146 loud helper (no direct decrement)")
    got_spend2_sites = {sid: k.count("b26_use_two_arrows()")
                        for sid, k in tables.items() if "b26_use_two_arrows()" in k}
    if got_spend2_sites != {146: 1}:
        errors.append(f"arrow spend-2 call sites want exactly {{146: 1}}, got {sorted(got_spend2_sites.items())}")
    # Direct spend-2 decrement in chunks: sect165 P2-held only.
    got_dec2 = {sid for sid, k in tables.items()
                if "~ b26_arrows = b26_arrows - 2" in k}
    if got_dec2 != {165}:
        errors.append(f"direct arrows-2 decrement want {{165}} P2-held only, got {sorted(got_dec2)}")
    # Erase-held P2 sects165/235: no P4 spend calls (no
    # double-code); sect165 erase-2 + sect235 clear held.
    for sid in ERASE_HELD_P2:
        kk = tables.get(sid, "")
        if "b26_use_arrow()" in kk or "b26_use_two_arrows()" in kk:
            errors.append(f"sect{sid} P2-held erase wrongly P4-spend-coded (double-code)")
    if tables.get(165, "").count("~ b26_arrows = b26_arrows - 2") != 1:
        errors.append("sect165 P2 erase-2 decrement want x1 held")
    if tables.get(235, "").count("~ b26_arrows = 0") != 1:
        errors.append("sect235 P2 all-Arrows clear want x1 held")
    # Erase positions: before the release token (RNT roll /
    # exit divert / combat call).
    for sid, tok in sorted(ERASE_BEFORE.items()):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find(tok)):
            errors.append(f"sect{sid} arrow erase not before '{tok}'")
    # P2 anchors retained after the erase blocks (RNT anchors
    # at sects19/164/259).
    for sid, anch in ((19, P2_RNT_ANCHOR_19), (164, P2_RNT_ANCHOR_164),
                      (259, P2_RNT_ANCHOR_259)):
        if anch.strip() not in tables.get(sid, ""):
            errors.append(f"sect{sid} P2 RNT anchor line missing (p2 idempotence anchor)")
    # FP + shaft-only sects spend/gate-free.
    for sid in FP_SECTS + SHAFT_FP_SECTS:
        kk = tables.get(sid, "")
        if "b26_use_arrow()" in kk or "b26_use_two_arrows()" in kk or "b26_bow_held" in kk:
            errors.append(f"sect{sid} FP knot bow-altered (want untouched)")
    # GWM-Bow RNT sects exactly 2 (P2 mods held exact).
    n_gwm = sum(k.count("b26_gwm_bow()") for k in tables.values())
    if n_gwm != 2:
        errors.append(f"GWM-Bow helper call sites want exactly 2 in B26, got {n_gwm}")
    for sid in GWM_BOW_SECTS:
        if tables.get(sid, "").count("b26_gwm_bow() == 1 and b26_has_bow == 1") != 1:
            errors.append(f"sect{sid} GW-with-Bow mod want exactly 1 (P2 held)")
    # No confiscation mechanic in B26: 0 confiscation setters
    # in generated chunks or rules (no confiscated term in any
    # fire gate asserted above).
    n_conf_set = sum(k.count("~ b26_bow_confiscated = 1")
                     for k in tables.values())
    if n_conf_set != 0:
        errors.append(f"confiscation setters want x0 in B26 chunks, got x{n_conf_set}")
    # Loot arrow takes held (P2): sects37/332 +1, sects144/167
    # +3, sect238 +6, exactly 1 each, no spend at loot knots.
    for sid, amt in sorted(LOOT_AMOUNTS.items()):
        kk = tables.get(sid, "")
        if kk.count(f"~ b26_arrows = b26_arrows + {amt}") != 1:
            errors.append(f"sect{sid} loot arrow take want +{amt} x1 (P2 held)")
        if "b26_use_arrow()" in kk or "b26_use_two_arrows()" in kk:
            errors.append(f"sect{sid} loot knot spend want 0 (P2 held)")
    # Rules-side bow parity (P2/P3/P4; verified here).
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b26_bow_held() ===")
    hb_end = rules.find("=== function b26_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b26_has_bow == 1" not in hb:
        errors.append("rules.ink b26_bow_held bow term missing")
    if rules.count("function b26_bow_held") != 1:
        errors.append("rules.ink b26_bow_held helper want x1 (P4)")
    if rules.count("function b26_use_arrow") != 1:
        errors.append("rules.ink b26_use_arrow helper want x1 (P4)")
    if rules.count("function b26_use_two_arrows") != 1:
        errors.append("rules.ink b26_use_two_arrows helper want x1 (P4)")
    if rules.count("~ return LIST_COUNT(weapons) + b26_has_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total formula want identical x2 (no silver term in B26)")
    if rules.count("silver_bow") != 0 or rules.count("Silver Bow") != 0:
        errors.append("rules.ink Silver Bow want 0 mentions (no Silver Bow in B26)")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 (New+Veteran GWM pickers, P3)")
    if rules.count("~ b26_arrows = 6") != 2 or rules.count("~ b26_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (New kit + Veteran quiver, P3)")
    if rules.count("function b26_gwm_bow") != 1:
        errors.append("rules.ink b26_gwm_bow helper want x1 (P2; 2 knot call sites sects164/259)")
    if rules.count("~ b26_bow_confiscated = 1") != 0:
        errors.append("rules.ink b26_bow_confiscated setter want 0 (no confiscation mechanic in B26)")
    if rules.count("VAR b26_has_bow = 0") != 1 or rules.count("VAR b26_arrows = 0") != 1 or rules.count("VAR b26_has_quiver = 0") != 1:
        errors.append("rules.ink bow VAR declarations want exactly 1 each (P2/P3)")
    n_bow_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_bow_choices += 1
    if n_bow_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_bow_choices}")
    # No bow-gated leg targets a death terminal (sect146 ->
    # combat -> sect9 is live; factual sect316 is not bow-gated).
    for _sid, tgt in FIRE_LEGS + COMPOUND_LEGS:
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
    if total_census != 38:
        errors.append(f"source census total want 38 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B26 census), got {sectpng}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + [1, 11, 35, 51, 67, 131, 209, 217, 230,
                        290, 318, 350])
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
    if ILLSTRAT_SECTS != want_illstrat:
        errors.append("ILLSTRAT_SECTS constant drift vs primary+secondary claim list (bug)")
    # Erratum 1 asserted: ill19 href -> sect328 while its text
    # label reads Section 333; placement is sect328.
    _ill_txt = (src_dir / "illstrat.htm").read_text(
        encoding="utf-8", errors="replace") if (src_dir / "illstrat.htm").exists() else ""
    if not re.search(r'href="sect328\.htm">Section 333<', _ill_txt):
        errors.append("illstrat ill19 erratum pin missing (want href sect328 / text Section 333)")
    if ILLSTRAT_ERRATUM_TEXT != {19: (328, 333)}:
        errors.append(f"illstrat erratum-1 pin want {{19: (328, 333)}}, got {ILLSTRAT_ERRATUM_TEXT}")
    if census_src.get("ill19.png") != [(328, 1)]:
        errors.append(f"ill19 actual placement want [(328,1)] (text-label erratum), got {census_src.get('ill19.png')}")
    # Verified secondary reps: each listed sect holds a real
    # placement of its claimed file(s).
    _ins_k = {(sid, fn): k for sid, fn, k, _kind in INSERT_FLAT}
    for sid, fns in sorted(ILLSTRAT_REP.items()):
        for fn in fns:
            if (sid, _ins_k[(sid, fn)]) not in census_src.get(fn, []):
                errors.append(f"illstrat representative sect{sid}/{fn} not in source census")
    _first_sects = sorted({min(s for s, _k in v)
                           for fn, v in census_src.items()
                           if fn.startswith("small")})
    if _first_sects != [1, 11, 35, 51, 67, 209, 217, 230, 290, 318, 350]:
        errors.append(f"small first-occurrence sects drift: got {_first_sects}")
    # Erratum 2 asserted: sect131/small5 is a real placement
    # but NOT the first occurrence (sect35, shared small8);
    # the secondary list carries it as the extra 12th entry.
    for sid, fn in sorted(ILLSTRAT_ERRATUM_FIRST.items()):
        if source_figure_k(src_dir, sid, fn) is None:
            errors.append(f"illstrat erratum-2 sect{sid}/{fn} now unplaced in source (re-derive P4 erratum)")
        _firsts = [s for s, _k in census_src.get(fn, [])]
        if not _firsts or min(_firsts) == sid:
            errors.append(f"illstrat erratum-2 sect{sid}/{fn} now first occurrence (re-derive P4 erratum)")
    if census_src.get("small5.png") != [(35, 3), (131, 2), (160, 2)]:
        errors.append(f"small5 actual placements want [(35,3),(131,2),(160,2)] (sect131 erratum), got {census_src.get('small5.png')}")
    if census_src.get("small8.png") != [(35, 1)]:
        errors.append(f"small8 actual placements want [(35,1)] (shared sect35 first), got {census_src.get('small8.png')}")
    if ILLSTRAT_ERRATUM_FIRST != {131: "small5.png"}:
        errors.append(f"illstrat erratum-2 pin want {{131: small5.png}}, got {ILLSTRAT_ERRATUM_FIRST}")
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
        errors.append(f"insert placements want 18 exact, mismatch sids={mism}: "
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
    if len(all_hits) != 38 or len(set(all_hits)) != 32:
        errors.append(f"IMAGE inventory want 38 placements/32 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    print(f"p4: media verify 38 placements intact (20 ill + 18 small inserts)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/32 sects match={illstrat_ok} (12 secondary reps verified + 2 errata asserted)")
    print(f"p4: bow census54 fire-source={len(FIRE_SOURCE)} "
          f"compound={len(COMPOUND_SOURCE)} held={len(COMPOUND_HELD)} "
          f"erase1={len(ERASE1_TARGET)} erase2={len(ERASE2_TARGET)} "
          f"result={len(RESULT_SECTS)} loot={len(LOOT_SECTS)} "
          f"erase-held-p2={len(ERASE_HELD_P2)} fp={len(FP_SECTS)} "
          f"shaft-fp={len(SHAFT_FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} compound tightened={len(COMPOUND_LEGS)} "
          f"notice={len(NOTICE_MAP)} factual={len(FACTUAL_DEATH_LEGS)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B23/B24/B25 P4 form): in-pipeline sees the
    # P5-deferred TODOs held; a rerun sees the same 28 (P4-owned
    # categories must be 0 either way).
    _deferred = {"immunity": 19, "evade-deferred": 7,
                 "evade-rounds": 1, "temp-mods": 1}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity19/evade-deferred7/evade-rounds1/temp-mods1, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
