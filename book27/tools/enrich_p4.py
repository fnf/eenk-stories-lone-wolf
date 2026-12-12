#!/usr/bin/env python3
"""P4 danger/notice + bow-strict + media42 for Book 27 (idempotent).

One file, sectioned passes (B22/B23/B24/B25/B26 P4 method, re-derived
for B27 numbers from B27 source + post-P3 generated graph): rules
bow helpers, bow explicit ops (fire-leg gates + entry erases +
notice insert), danger suffix pass, small media inserts, then
combined fail-loud audits. Section numbers, stat numbers and Ink
code templates only. Match patterns avoid body prose (choice
lines + divert targets + markers; danger labels regex-captured).

Danger/notice (post-P3 generated graph, B20/B22/B23 tests):
- Terminals 14 verified: 13 pure death (game_over only, 0 choices,
  0 sect diverts) [8,19,50,123,141,142,160,163,191,279,294,308,336]
  + sect350 victory (-> END only, 0 choices, 0 sect diverts). No
  END-death and no paged-death terminal in B27 (source-wide
  lose-all scan x1 sect199 is a creature losing control, FP; the
  death-word signal sects are narrative mentions plus terminals).
- Choice legs into the death set x2 only: sect137->294 (incorrect/
  cannot-answer leg; correct-answer sibling ->246 code-ungated)
  passes the B22 danger test -> DANGER coded; sect55->141
  (possess-neither/choose-not leg; both live siblings ->182/235
  code-gated at P2 on Kai-alchemy/Kai-surge possession) fails the
  danger live-siblings-ungated test and falls to the B20/B23
  notice bucket (gated live siblings; a neither-discipline reader
  sees only the death leg) -> NOTICE coded, leg kept
  ungated/unmarked. Every other entry into the death set is a
  forced non-choice RNT branch x17 (28/19, 30/308, 38/142, 47/163,
  63/160, 98/8, 107/279, 119/308, 169/279, 178/8, 196/336, 219/123,
  222/8, 230/191, 244/50, 251/308, 289/8) -- skipped, unmarked.
  Forced branch to victory 350 x1 (150/350). Direct ->game_over
  choice legs 0. Death-only closure extra {} (closure == death
  set exactly). No factual win-rounds death leg in B27 (P1 census
  x0). All-choice-to-death knots {} at P4. All-choice-gated knots
  {72} at P4 (sect72 lose tunnel, leave leg gated on pool-empty,
  P2-coded; stage-local census).

Media (source placement scan AUTHORITATIVE):
- 42 maintext <figure> placements = 20 large illN + 22 small +
  0 sect-png specials; 32 distinct inline PNGs (20 ill +
  small1-12). Large ills already via draft, verified 1:1
  fail-loud (ill1-20 -> sect 11/22/40/64/86/97/109/130/149/170/
  187/200/211/225/239/261/268/297/302/335; placement + PNG
  present + source byte-identity 20/20; calibration source-K ==
  Ink prose-before-IMAGE 20/20).
- Small: 22 placements / 12 unique (small12 x5, small10 x4,
  small3/small6/small7 x2, small1/small2/small4/small5/small8/
  small9/small11 x1; all small1-12 present) inserted at figure
  position (para-count K == source maintext <p>-before-<figure>)
  + PNG copy to build/full; exact sect/file/K list is
  INSERT_MAP below (no sect carries two placements in B27).
  Source PNGs are .png in the XHTML dir (no conversion; B25/B26
  copy path mirrored). Source PNG inventory 72 files;
  frontmatter PNGs have 0 sect placements -> display-only, NOT
  copied and NOT packed.
- illstrat.htm: Primary 20 sect hrefs = large sects in ill
  order (exact, text labels exact). Secondary 12 sect hrefs in
  href order [2,3,14,51,68,80,81,118,143,150,194,197]: 10 hold
  first-occurrence placements, sect80 holds small12 (real, not
  first -- sect33 earlier), sect51 holds no figure at all.
  Placement scan wins; both errata are asserted fail-loud
  below (distinct first-occurrence sects are
  [2,3,14,33,68,81,98,118,143,150,194,197]).
- Cover: draft EPUB cover.jpg -> cover-fit 480x800 in
  build/full (no change at P4); packaging is NOT pipeline
  (shared package_media --check at P4 as in B24/B25/B26;
  with-media build stays P6).

Bow (B22/B23/B24/B25/B26 P4 method re-derived for B27 numbers;
implicit-spend ruling = B25/B26 precedent, strict gate + spend
on implied shots, logged in decisions.log p4-bow):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 44 sects
  maintext. Disjoint partition asserted: FIRE_SOURCE 6
  [32,223,239,271,245,304] (possess-Bow wish legs
  ->312/312/115/23/317/317, the P2-debt open legs) + DRAW 3
  [23,115,317] (draw/aim knots; release downstream, spend
  paid at the releases) + ERASE1_TARGET 7 [6,54,172,173,253,
  284,312] (release knots narrating the player's loosed arrow;
  54 is the GWM-Bow RNT release, spend before its roll) +
  HELD_NO_LOOSE 1 [221] (bow shouldered, spell cast instead --
  no arrow loosed, spend 0; B26 held-arrow class) + RESULT 2
  [29,326] (direct release outcomes; 326 is a combat-onset
  result of the sect54 shot, spend paid at 54) + DOWNSTREAM 1
  [187] (no-Bow fallback rangers' volley; spend-free) + LOOT 1
  [311] (P2-coded Bow take + 5 Arrows, held) + ERASE_HALF_HELD
  1 [131] (P2-coded half-Arrows erase, held) + FP 22 [1,10,13,
  40,43,47,56,77,79,105,144,163,176,189,200,209,213,225,226,
  264,269,348] (ship-bow/bow-as-verb prose, enemy/NPC/ranger
  arrows and bows, incoming arrows; no player shot fired).
  Downstream sects outside the raw scan [18,34,270] asserted
  spend-free. Shaft-word-only sects 8 outside the scan
  asserted spend/gate-free.
- Pure fire legs gated strict x6 relabelled [Fire your Bow.]
  x6: gate {b27_bow_held() == 1 and b27_has_quiver == 1 and
  b27_arrows >= 1} x6 (equipmnt rule: must possess a Quiver
  and at least one Arrow; each use erases an Arrow). All 6
  gated from ungated (P2 held every Bow leg open). No
  two-arrow shot exists in B27 (full-source scan: no player
  looses two arrows; sect253 volley counts four arrows total
  across the firing party including the player's one), so no
  BOW2 gate and no spend-2 helper (asserted x0). No
  confiscation mechanic for the Bow in B27 (0 b27_bow_confiscated
  setters in chunks+rules asserted). Open complements kept
  ungated at every fire source (32/223->164, 239->282,
  271->126, 245/304->187). Discipline siblings held as
  P2-coded (verified) at sects32/223/239/271 and at the draw
  knots sects23/115/317/34.
- Entry erases 0-safe loud b27_use_arrow ("Fired 1 Arrow.
  Arrows: {n}."; blocked else-print "Arrow not fired...")
  x7 at the release knots (54 before its RNT roll, 312 before
  its choices, 173/284/172/6/253 before their forward
  diverts). Helpers b27_bow_held/b27_use_arrow added to
  rules.ink at P4 (B27 rules carried only the
  b27_has_bow/b27_arrows/b27_has_quiver VARs from P2/P3).
  GWM-Bow RNT sect54 (P2-coded mod held; b27_gwm_bow() call
  sites 1). No Silver Bow in B27 (0 setters, 0 mentions
  asserted; weapons formula x2 without a silver term;
  [Bow (RNT +5)] x2; quiver+arrows=6 wizard grants paired
  x2). Arrow cap: equipmnt states the Quiver contains six
  Arrows (the creation record) and states no maximum -- no
  cap clamp coded (B26 precedent; sect311 +5 uncapped). Sect
  311 loot Arrows x5 carry NO Quiver auto-grant (P2 ruling
  held): the strict gate refuses firing without a held
  Quiver exactly as equipmnt prints. Quiver-loss arrows-clear
  semantics live in the P2 rules lose helper (held asserted);
  no B27 sect loses the Quiver (sect131 damages it, half the
  Arrows erased, Quiver retained -- P2-coded, held).
  Sect326 is a combat sect: its opening narrates the sect54
  arrow striking and ricocheting (spend paid at 54); no bow
  choice or spend exists at 326 -- P5 handoff recorded in
  decisions.log (pre-combat shot narrated upstream at sect54,
  combat args untouched).

Idempotent: bow/notice explicit ops skip knots containing
`// P4:`; rules helper pass skips when the helpers are already
present; danger pass skips legs already carrying (Danger!);
media insert pass skips placements whose IMAGE line is
present. Fails loudly (exit 1) if any expected pattern is
missing or any census drifts.
Stage-local note (B19-B26 semantics): the danger/all-gated
censuses describe the P4-stage code state (pre-P5 gates);
rerun at the P4 stage. TODO held at P4: immunity4 /
temp-mods3 / evade-deferred1 = 8 (P5-owned, asserted
exact-or-cleared per B24/B25/B26 P4 form; P4 adds/clears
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
BOOK27 = HERE.parent
FULL = BOOK27 / "build" / "full"
CHUNKS = book_paths(BOOK27).chunks
RULES = BOOK27 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# B27 danger map: 1 leg (sect137->294 incorrect/cannot-answer;
# correct sibling ->246 code-ungated, B22 sect2 form).
DANGER_MAP = {137: 294}


# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [8, 19, 50, 123, 141, 142, 160, 163, 191, 279, 294,
               308, 336]
# END-death terminals: none in B27 (no lose-all-ENDURANCE sect;
# source lose-all scan x1 sect199 is a creature FP).
END_DEATH_TERMS = []
# Paged-death terminals (Continue paging -> game_over): none.
PAGED_DEATH_TERMS = []
VICTORY_TERM = 350

# Death-only closure extra: none in B27 (closure == death set).
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice branches to death terminals (17): RNT bands.
FORCED_DEATH = [(28, 19), (30, 308), (38, 142), (47, 163), (63, 160),
                (98, 8), (107, 279), (119, 308), (169, 279), (178, 8),
                (196, 336), (219, 123), (222, 8), (230, 191), (244, 50),
                (251, 308), (289, 8)]
# Forced/non-choice branch to victory 350 x1 (skipped, unmarked).
FORCED_VICTORY = [(150, 350)]

# Factual leg into a death terminal: none in B27 (no win-rounds
# loss-declaration form exists; P1 census x0). Pinned empty.
FACTUAL_DEATH_LEGS = set()

# Notice legs (B20 form): sect55->141 only (both live siblings
# code-gated at P2 on Kai-alchemy/Kai-surge; neither-holder sees
# only the death leg). Warning print at entry, leg ungated/
# unmarked.
NOTICE_MAP = {55: 141}
NOTICE_TEXT = "without Kai-alchemy or Kai-surge"

# Gated-coded choice legs into death terminals: none in B27 at P4.
GATED_DEATH_HELD = set()

# Direct ->game_over choice legs: none exist in B27 (census 0).
DIRECT_GAMEOVER_CHOICES = []

# All-choice-to-death knots at P4 (stage-local, pinned): none
# in B27 (sect55 carries live siblings 182/235; sect137 ->246).
ALL_DEATH_CHOICE_KNOTS = []

# All-choice-gated knots at P4 (stage-local): sect72 only
# (lose-item tunnel; leave leg gated on pool-empty, P2-coded).
ALL_GATED_KNOTS = [72]
# Dual-stage (P5 recode): post-P5 sect37 carries both caller legs
# gated on b27_win_rounds (<=5 ->256 / >=6 ->105, neither a death
# terminal), so a standalone post-P5 rerun sees [37, 72]. The P4
# danger/notice locks ({137: 294} / notice sect55) are unaffected
# (B26 sect316 dual-stage form, applied at P5).
ALL_GATED_KNOTS_POSTP5 = [37, 72]

# ---------------------------------------------------------------- bow
# Strict gate (equipmnt quiver+arrow rule; no confiscated term
# in B27 -- no bow-confiscation mechanic exists, 0 setters
# asserted).
BOW_GATE = ("{b27_bow_held() == 1 and b27_has_quiver == 1 and "
            "b27_arrows >= 1}")

# Bow census (raw word-boundary scan = 44 sects; disjoint,
# union asserted). Shaft-only sects (no bow/arrow/quiver word)
# are FP outside this scan -- asserted spend/gate-free below.
BOW44 = [1, 6, 10, 13, 23, 29, 32, 40, 43, 47, 54, 56, 77, 79, 105,
         115, 131, 144, 163, 172, 173, 176, 187, 189, 200, 209,
         213, 221, 223, 225, 226, 239, 245, 253, 264, 269, 271,
         284, 304, 311, 312, 317, 326, 348]
FIRE_SOURCE = [32, 223, 239, 245, 271, 304]
DRAW_SECTS = [23, 115, 317]
ERASE1_TARGET = [6, 54, 172, 173, 253, 284, 312]
HELD_NO_LOOSE = [221]
RESULT_SECTS = [29, 326]
# Downstream of the draws/releases (outside the raw scan, plus
# the in-scan no-Bow fallback sect187): spend was paid at the
# release knots (or never fired), asserted spend-free below.
DOWNSTREAM_SECTS = [18, 34, 187, 270]
LOOT_SECTS = [311]
ERASE_HALF_HELD = [131]
FP_SECTS = [1, 10, 13, 40, 43, 47, 56, 77, 79, 105, 144, 163, 176,
            189, 200, 209, 213, 225, 226, 264, 269, 348]
# Shaft-word-only sects (no bow-word hit; no player arrow shot
# -- FP outside the bow scan).
SHAFT_FP_SECTS = [46, 64, 103, 122, 228, 248, 293, 323]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(32, 312), (223, 312), (239, 115), (271, 23),
             (245, 317), (304, 317)]

# Pre-P4 fire-leg lines (exact; all ungated at P2, held open
# for the P4 bow audit).
FIRE_OLD = {
    32: "+ [Use it.] **Use it.** -> sect312",
    223: "+ [Use it.] **Use it.** -> sect312",
    239: "+ [Use it.] **Use it.** -> sect115",
    271: "+ [Use it (3).] **Use it (3).** -> sect23",
    245: "+ [Use it.] **Use it.** -> sect317",
    304: "+ [Use it.] **Use it.** -> sect317",
}

# R2: bow-knot complements named in full (post-P2 forms).
BOW_COMP_OLD = {
    32: "Do not use your Bow or any of them.",
    223: "Do not use your Bow or any of them.",
    239: "Do not use your Bow, Magi-magic, Kai-alchemy or Elementalism.",
    271: "Do not use your Bow or any of them.",
    245: "Do not use your Bow.",
    304: "Do not use your Bow.",
}
BOW_COMP_NEW = {
    32: "Do not fire your Bow or use Kai-alchemy, Magi-magic, Elementalism or Kai-surge.",
    223: "Do not fire your Bow or use Kai-alchemy, Magi-magic, Elementalism or Kai-surge.",
    239: "Do not fire your Bow or use Magi-magic, Kai-alchemy or Elementalism.",
    271: "Do not fire your Bow or use Kai-alchemy or Magi-magic.",
    245: "Do not fire your Bow.",
    304: "Do not fire your Bow.",
}

# GWM-Bow RNT release knot in B27: sect54 (P2-coded mod reads
# b27_gwm_bow(); call sites 1, asserted held).
GWM_BOW_SECTS = [54]
P2_RNT_ANCHOR_54 = "// P2: RNT band coded (GWM-Bow+5)\n"

# Sole inbound sets for draw/release/result knots.
EXPECTED_INBOUND = {
    312: [32, 223], 115: [239], 23: [271], 317: [245, 304],
    54: [115], 173: [115], 172: [23], 284: [23], 6: [317],
    34: [317], 221: [34], 253: [34], 29: [54, 173], 326: [54],
    18: [36, 172, 199, 284, 330], 270: [6, 187, 221, 253],
    187: [245, 304],
}

# Release-knot erase-before tokens (position asserted in
# verify): RNT roll / first choice / exit divert.
ERASE_BEFORE = {
    54: "~ temp roll54 = roll_rnt()",
    312: "+ {b27_has_gm(KaiAlchemy) == 1} [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect151",
    173: "-> sect29", 284: "-> sect18", 172: "-> sect18",
    6: "-> sect270", 253: "-> sect270",
}

# Open complement sibling (target) kept ungated at every fire
# source.
FALLBACKS = {32: 164, 223: 164, 239: 282, 271: 126, 245: 187,
             304: 187}

# P2-gated discipline siblings held at fire sources and draw
# knots (verified token-exact in the chunk choice lines).
DISC_SIBLINGS_HELD = {
    32: [(151, "b27_has_gm(KaiAlchemy) == 1"),
         (53, "b27_has_gm(MagiMagic) == 1"),
         (124, "b27_has_gm(Elementalism) == 1"),
         (281, "b27_has_gm(KaiSurge) == 1")],
    223: [(151, "b27_has_gm(KaiAlchemy) == 1"),
          (53, "b27_has_gm(MagiMagic) == 1"),
          (124, "b27_has_gm(Elementalism) == 1"),
          (281, "b27_has_gm(KaiSurge) == 1")],
    239: [(92, "b27_has_gm(MagiMagic) == 1"),
          (69, "b27_has_gm(KaiAlchemy) == 1"),
          (267, "b27_has_gm(Elementalism) == 1")],
    271: [(199, "b27_has_gm(KaiAlchemy) == 1"),
          (330, "b27_has_gm(MagiMagic) == 1")],
    312: [(151, "b27_has_gm(KaiAlchemy) == 1"),
          (53, "b27_has_gm(MagiMagic) == 1"),
          (124, "b27_has_gm(Elementalism) == 1"),
          (281, "b27_has_gm(KaiSurge) == 1")],
    115: [(173, "b27_has_gm(MagiMagic) == 1 and b27_is_sun_lord() == 1")],
    23: [(284, "b27_has_gm(MagiMagic) == 1 and b27_is_sun_lord() == 1")],
    317: [(6, "b27_has_gm(MagiMagic) == 1 and b27_is_guardian() == 1")],
    34: [(221, "b27_has_gm(KaiAlchemy) == 1")],
}

# Loot arrow take held (P2-coded): sect311 +5 (no Quiver
# auto-grant -- strict gate still refuses firing without a
# held Quiver per equipmnt; logged ruling).
LOOT_AMOUNTS = {311: 5}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map,
# draft-verified 1:1 in the census calibration in verify).
LARGE_MAP = {
    1: 11, 2: 22, 3: 40, 4: 64, 5: 86, 6: 97, 7: 109, 8: 130,
    9: 149, 10: 170, 11: 187, 12: 200, 13: 211, 14: 225, 15: 239,
    16: 261, 17: 268, 18: 297, 19: 302, 20: 335,
}

# Insert figures: sid -> [(file, K, kind), ...] in K order;
# K = source maintext <p> count before the <figure>. 22 small
# placements / 12 distinct; no sect carries two placements.
INSERT_MAP = {
    2: [("small5.png", 1, "small")],
    3: [("small6.png", 3, "small")],
    14: [("small7.png", 1, "small")],
    33: [("small12.png", 1, "small")],
    68: [("small11.png", 1, "small")],
    80: [("small12.png", 1, "small")],
    81: [("small9.png", 2, "small")],
    98: [("small10.png", 1, "small")],
    118: [("small8.png", 3, "small")],
    143: [("small1.png", 2, "small")],
    150: [("small2.png", 1, "small")],
    178: [("small10.png", 2, "small")],
    194: [("small3.png", 1, "small")],
    197: [("small4.png", 1, "small")],
    202: [("small3.png", 1, "small")],
    206: [("small6.png", 2, "small")],
    222: [("small10.png", 2, "small")],
    242: [("small7.png", 2, "small")],
    289: [("small10.png", 1, "small")],
    311: [("small12.png", 1, "small")],
    318: [("small12.png", 1, "small")],
    326: [("small12.png", 2, "small")],
}

# illstrat secondary representatives VERIFIED against the
# placement scan: every listed sect below holds a real
# first-occurrence placement of its claimed file.
ILLSTRAT_REP = {2: ["small5.png"], 3: ["small6.png"],
                14: ["small7.png"], 68: ["small11.png"],
                81: ["small9.png"], 118: ["small8.png"],
                143: ["small1.png"], 150: ["small2.png"],
                194: ["small3.png"], 197: ["small4.png"]}

# illstrat errata (placement scan wins; asserted fail-loud):
# (1) secondary entry sect51 carries no <figure> placement at
#     all in source.
# (2) secondary entry sect80/small12 is a real placement but
#     NOT the first occurrence (small12 first occurs at
#     sect33); small10's first-occurrence sect98 is absent from
#     the secondary list, so the distinct first-occurrence
#     set is [2,3,14,33,68,81,98,118,143,150,194,197].
ILLSTRAT_ERRATUM_EMPTY = {51}
ILLSTRAT_ERRATUM_FIRST = {80: "small12.png"}

# Full illstrat href list in file order (20 primary + 12
# secondary claims).
ILLSTRAT_SECTS = [11, 22, 40, 64, 86, 97, 109, 130, 149, 170,
                  187, 200, 211, 225, 239, 261, 268, 297, 302,
                  335, 2, 3, 14, 51, 68, 80, 81, 118, 143, 150,
                  194, 197]

# Rules bow-helper block (inserted after b27_weapons_total;
# B27 carried VARs only at P3). No book prose.
BOW_HELPERS = (
    "// ---------- P4(B27): Bow firing helpers (equipmnt quiver+arrow\n"
    "// rule; strict gates/spends coded in enrich_p4) ----------\n"
    "=== function b27_bow_held() ===\n"
    "{ b27_has_bow == 1:\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n"
    "=== function b27_use_arrow() ===\n"
    "{ b27_bow_held() == 0:\n"
    "    ~ return 0\n"
    "}\n"
    "{ b27_arrows > 0:\n"
    "    ~ b27_arrows = b27_arrows - 1\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n")
WEAPONS_TOTAL_LINE = "~ return LIST_COUNT(weapons) + b27_has_bow\n"


def rules_pass(errors):
    """Insert P4 bow helpers into rules.ink once (idempotent)."""
    if not RULES.exists():
        errors.append("rules.ink missing (P4 helper pass)")
        return
    text = read_text(RULES)
    orig = text
    if "firing spends P4\n" in text:
        text = text.replace("firing spends P4\n",
                            "firing spends P4 (helpers below)\n")
    if "=== function b27_use_arrow() ===" not in text:
        _knot = text.find("=== function b27_weapons_total() ===")
        pos = text.find(WEAPONS_TOTAL_LINE, _knot) if _knot >= 0 else -1
        if pos < 0:
            errors.append("rules.ink: b27_weapons_total anchor "
                          "missing (P4 helper pass)")
        else:
            at = pos + len(WEAPONS_TOTAL_LINE)
            text = text[:at] + "\n" + BOW_HELPERS + text[at:]
    if text != orig:
        write_text(RULES, text)
        print("p4: rules bow helpers inserted/updated")


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b27_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b27_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow/Quiver/Arrows). Arrows: {b27_arrows}.**\n"
            + "}\n")


# Notice insert anchor at sect55 (entry warning before the
# gated siblings; 0 diverts changed; B20/B23 form).
OLD_55 = ("+ {b27_has_gm(KaiAlchemy) == 1} [Use Kai-alchemy.] **Use Kai-alchemy.** "
          "-> sect182")
NEW_55 = ("// P4: entry notice (Kai-alchemy or Kai-surge required, "
          "0 divert)\n"
          "**Warning: without Kai-alchemy or Kai-surge you die.**\n"
          + OLD_55)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess a Bow + wish to use it) -> strict
    # gate + Fire your Bow. label. All 6 gated from ungated
    # (P2 held every Bow leg open for the P4 audit).
    fire_notes = {
        32: ("gated from ungated possess-Bow wish leg to "
             "held+quiver+arrow; neither complement sect164 "
             "open; discipline legs sects151/53/124/281 "
             "P2-gated held"),
        223: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; neither complement sect164 "
              "open; discipline legs sects151/53/124/281 "
              "P2-gated held"),
        239: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; choose-not complement "
              "sect282 open; discipline legs sects92/69/267 "
              "P2-gated held"),
        271: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; neither complement sect126 "
              "open; discipline legs sects199/330 P2-gated "
              "held"),
        245: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; no-Bow complement sect187 "
              "open"),
        304: ("gated from ungated possess-Bow wish leg to "
              "held+quiver+arrow; no-Bow complement sect187 "
              "open"),
    }
    for sid, tgt in FIRE_LEGS:
        new = ("// P4: Bow strict held+quiver+arrow (%s)\n"
               % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (BOW_GATE, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
        add(sid, ("str", "[%s] **%s**" % (BOW_COMP_OLD[sid], BOW_COMP_OLD[sid]),
                  "[%s] **%s**" % (BOW_COMP_NEW[sid], BOW_COMP_NEW[sid])))
    # Entry erases at the release knots (one arrow per
    # narrative shot). The sect54 RNT release pays before the
    # roll (B22/B25/B26 form, P2 anchor retained); the sect312
    # release pays before its choices; the remaining releases
    # pay before their forward diverts. Draw knots (23/115/
    # 317) and the held no-loose knot (221) carry no spend.
    add(54, ("str", P2_RNT_ANCHOR_54,
             erase_block(54, "sole 115 else-branch inbound; "
                             "single-shot release before RNT "
                             "roll (GWM-Bow+5 mod held)")
             + P2_RNT_ANCHOR_54))
    _first312 = ("+ {b27_has_gm(KaiAlchemy) == 1} [Use Kai-alchemy.] "
                 "**Use Kai-alchemy.** -> sect151\n")
    add(312, ("str", _first312,
              erase_block(312, "32/223 fire inbound; release "
                               "narrated in-knot; before "
                               "discipline choices")
              + _first312))
    for _sid, _tgt, _note in (
            (173, 29, "sole 115 Magi+SunLord inbound; release "
                      "narrated in-knot"),
            (284, 18, "sole 23 Magi+SunLord inbound; release "
                      "narrated in-knot"),
            (172, 18, "sole 23 else inbound; release narrated "
                      "in-knot"),
            (6, 270, "sole 317 Magi+Guardian inbound; release "
                     "narrated in-knot (pre-combat volley, "
                     "combat args untouched)"),
            (253, 270, "sole 34 else inbound; volley incl. the "
                       "player's drawn arrow (four-arrow count "
                       "vs three at rangers-only sect187)")):
        _tok = "-> sect%d\n" % _tgt
        add(_sid, ("str", _tok,
                   erase_block(_sid, _note + "; before divert")
                   + _tok))
    # Notice insert at sect55 (B20 form; the death leg itself
    # stays ungated/unmarked).
    add(55, ("str", OLD_55, NEW_55))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B26 shape)."""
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
    cfg = json.loads((BOOK27 / "book.json").read_text(encoding="utf-8"))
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

    INSERT_MAP values are per-sect placement lists; inserts
    apply in descending-K order so earlier positions stay
    stable, and each placement skips independently when its
    IMAGE line is already present.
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
                if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=", "**")):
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
    # Phase A0: rules bow helpers (B27 carried VARs only).
    rules_pass(errors)
    # Phase A: explicit bow PATCHES (fire legs + entry erases
    # + notice insert).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 27 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (B27: 1 leg sect137->294).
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
    # Notice (B20 form): sect55->141 coded; siblings ->182/235
    # must stay P2-gated (this is what makes the leg notice,
    # not danger).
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
        for _sib, _tok in ((182, "b27_has_gm(KaiAlchemy) == 1"),
                           (235, "b27_has_gm(KaiSurge) == 1")):
            ln_sib = choice_line(tables.get(sid, ""), _sib)
            if _tok not in ln_sib:
                errors.append(f"sect{sid} notice sibling {_sib} want held gate '{_tok}' (P2 drift)")
    # Danger legs (sect137->294; generic loop).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b27_bow_held" in ln or "b27_has_quiver" in ln
                       or "b27_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    # Factual death legs: none exist in B27 (pinned empty; the
    # choice-leg census equality below is the lock).
    if FACTUAL_DEATH_LEGS:
        errors.append(f"factual death legs want empty in B27, got {sorted(FACTUAL_DEATH_LEGS)}")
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
    if got_gated_death != GATED_DEATH_HELD:
        errors.append(f"gated death-leg census drift: got {sorted(got_gated_death)} want {sorted(GATED_DEATH_HELD)}")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    if got_forced_victory != want_forced_victory:
        errors.append(f"forced victory-leg census drift: got {sorted(got_forced_victory)} want {sorted(want_forced_victory)}")
    # Direct ->game_over choice legs held (none in B27).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra {} in B27).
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
    # All-choice-to-death knots pinned at P4: none in B27.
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
    # All-choice-gated knots == {72} at P4 stage.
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
    expect_divs = {137: [246, 294], 55: [182, 235, 141],
                   150: [350],
                   32: [312, 151, 53, 124, 281, 164],
                   223: [312, 151, 53, 124, 281, 164],
                   239: [115, 92, 69, 267, 282],
                   271: [199, 330, 23, 126],
                   245: [317, 187], 304: [317, 187],
                   312: [151, 53, 124, 281, 164],
                   115: [173, 54], 23: [284, 172], 317: [6, 34],
                   34: [221, 253], 54: [326, 29], 173: [29],
                   284: [18], 172: [18], 6: [270], 221: [270],
                   253: [270], 187: [270], 29: [47], 326: [144],
                   18: [345, 302], 270: [277]}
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
    # Meal census cross-check (8 GH-exempt forced sects P2/P3-coded).
    for sid in (20, 27, 31, 128, 291, 314, 322, 327):
        if "b27_require_meal" not in tables.get(sid, ""):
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
    census = (FIRE_SOURCE + DRAW_SECTS + ERASE1_TARGET
              + HELD_NO_LOOSE + RESULT_SECTS + [187]
              + LOOT_SECTS + ERASE_HALF_HELD + FP_SECTS)
    if sorted(census) != BOW44 or len(census) != len(set(census)):
        errors.append("bow census partition != raw44 (bug)")
    for sid in BOW44:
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
        for need in ("b27_bow_held() == 1", "b27_has_quiver == 1",
                     "b27_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Ungated fire legs must be gone at their targets.
    for sid, tgt in FIRE_LEGS:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b27_bow_held" in ln or "b27_has_bow" in ln
              or "b27_has_quiver" in ln or "b27_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Discipline siblings held as P2-coded at fire sources and
    # draw knots (verified token-exact).
    for sid, sibs in sorted(DISC_SIBLINGS_HELD.items()):
        for tgt, token in sibs:
            ln = choice_line(tables.get(sid, ""), tgt)
            if token not in ln:
                errors.append(f"sect{sid} discipline sibling {tgt} want held gate '{token}' (P2 drift)")
    # Complements at draw knots kept open (else legs).
    for sid, tgt in ((115, 54), (23, 172), (317, 34), (34, 253),
                     (312, 164)):
        ln = choice_line(tables.get(sid, ""), tgt)
        if not ln:
            errors.append(f"sect{sid} draw complement divert {tgt} missing")
        elif ln.strip().startswith("+ {"):
            errors.append(f"sect{sid} draw complement leg {tgt} gated (want open)")
    # Held no-loose knot sect221 + draw knots spend-free
    # (221: bow shouldered, spell cast, arrow never loosed;
    # draws: release narrated downstream, spend paid there).
    for sid in HELD_NO_LOOSE + DRAW_SECTS:
        if "b27_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} draw/held knot spend want 0 (spend paid at release / never loosed)")
    # Result/downstream knots spend-free (spend paid at the
    # releases; sect326 shot was loosed at sect54).
    for sid in RESULT_SECTS + DOWNSTREAM_SECTS:
        if "b27_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} result/downstream knot spend want 0 (spend paid at release)")
    # No >=2 firing gates anywhere; no spend-2 helper call
    # anywhere (B27 has no two-arrow shot).
    n2 = sum(k.count("b27_arrows >= 2") for k in tables.values())
    n3 = sum(k.count("b27_arrows >= 3") for k in tables.values())
    if n2 != 0:
        errors.append(f"bow arrows>=2 want x0 in B27 (no two-arrow shot), got x{n2}")
    if n3 != 0:
        errors.append(f"bow arrows>=3 want x0 in B27, got x{n3}")
    if sum(k.count("b27_use_two_arrows") for k in tables.values()) != 0:
        errors.append("b27_use_two_arrows call sites want 0 in B27 (no two-arrow shot)")
    # Spend-1 targets: exactly 1 call each, loud prints, temp
    # name; global call-site census exactly the 7 targets.
    for sid in ERASE1_TARGET:
        k = tables.get(sid, "")
        if k.count("b27_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow/Quiver/Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    got_spend_sites = {sid: k.count("b27_use_arrow()")
                       for sid, k in tables.items() if "b27_use_arrow()" in k}
    if got_spend_sites != {sid: 1 for sid in ERASE1_TARGET}:
        errors.append(f"arrow spend-1 call sites want exactly {sorted(ERASE1_TARGET)} x1, got {sorted(got_spend_sites.items())}")
    # Erase positions: before the release token (RNT roll /
    # first choice / exit divert).
    for sid, tok in sorted(ERASE_BEFORE.items()):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find(tok)):
            errors.append(f"sect{sid} arrow erase not before '{tok}'")
    # P2 anchor retained after the erase block (RNT anchor at
    # sect54).
    if P2_RNT_ANCHOR_54.strip() not in tables.get(54, ""):
        errors.append("sect54 P2 RNT anchor line missing (p2 idempotence anchor)")
    # FP + shaft-only sects spend/gate-free.
    for sid in FP_SECTS + SHAFT_FP_SECTS:
        kk = tables.get(sid, "")
        if "b27_use_arrow()" in kk or "b27_bow_held" in kk:
            errors.append(f"sect{sid} FP knot bow-altered (want untouched)")
    # GWM-Bow RNT sect exactly 1 (P2 mod held exact).
    n_gwm = sum(k.count("b27_gwm_bow()") for k in tables.values())
    if n_gwm != 1:
        errors.append(f"GWM-Bow helper call sites want exactly 1 in B27, got {n_gwm}")
    for sid in GWM_BOW_SECTS:
        if tables.get(sid, "").count("{ b27_gwm_bow() == 1:") != 1:
            errors.append(f"sect{sid} GW-with-Bow mod want exactly 1 (P2 held)")
    # No bow-confiscation mechanic in B27: 0 setters in
    # generated chunks or rules (no confiscated term in any
    # fire gate asserted above).
    n_conf_set = sum(k.count("~ b27_bow_confiscated = 1")
                     for k in tables.values())
    if n_conf_set != 0:
        errors.append(f"confiscation setters want x0 in B27 chunks, got x{n_conf_set}")
    # Loot arrow take held (P2): sect311 +5 exactly 1, no
    # spend at the loot knot (no double-count with P4).
    for sid, amt in sorted(LOOT_AMOUNTS.items()):
        kk = tables.get(sid, "")
        if kk.count(f"~ b27_arrows = b27_arrows + {amt}") != 1:
            errors.append(f"sect{sid} loot arrow take want +{amt} x1 (P2 held)")
        if "b27_use_arrow()" in kk:
            errors.append(f"sect{sid} loot knot spend want 0 (P2 held)")
    # Half-Arrows erase held (P2): sect131 ceil-half, exactly
    # 1 each, no P4 spend call (no double-code); Quiver itself
    # retained there (half-loss only, no quiver-loss sect).
    k131 = tables.get(131, "")
    if k131.count("~ temp lost131 = (b27_arrows + 1) / 2") != 1:
        errors.append("sect131 P2 half-Arrows temp want x1 held")
    if k131.count("~ b27_arrows = b27_arrows - lost131") != 1:
        errors.append("sect131 P2 half-Arrows decrement want x1 held")
    if "b27_use_arrow()" in k131:
        errors.append("sect131 wrongly P4-spend-coded (double-code)")
    # Rules-side bow parity (P2/P3/P4; verified here).
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b27_bow_held() ===")
    hb_end = rules.find("=== function b27_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b27_has_bow == 1" not in hb:
        errors.append("rules.ink b27_bow_held bow term missing")
    if rules.count("function b27_bow_held") != 1:
        errors.append("rules.ink b27_bow_held helper want x1 (P4)")
    if rules.count("function b27_use_arrow") != 1:
        errors.append("rules.ink b27_use_arrow helper want x1 (P4)")
    if rules.count("function b27_use_two_arrows") != 0:
        errors.append("rules.ink b27_use_two_arrows helper want x0 (no two-arrow shot in B27)")
    if rules.count("~ return LIST_COUNT(weapons) + b27_has_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total formula want identical x2 (no silver term in B27)")
    if rules.count("silver_bow") != 0 or rules.count("Silver Bow") != 0:
        errors.append("rules.ink Silver Bow want 0 mentions (no Silver Bow in B27)")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 (New+Veteran GWM pickers, P3)")
    if rules.count("~ b27_arrows = 6") != 2 or rules.count("~ b27_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (New kit + Veteran quiver, P3)")
    if rules.count("function b27_gwm_bow") != 1:
        errors.append("rules.ink b27_gwm_bow helper want x1 (P2; 1 knot call site sect54)")
    if rules.count("~ b27_bow_confiscated = 1") != 0:
        errors.append("rules.ink b27_bow_confiscated setter want 0 (no bow-confiscation mechanic in B27)")
    if rules.count("VAR b27_has_bow = 0") != 1 or rules.count("VAR b27_arrows = 0") != 1 or rules.count("VAR b27_has_quiver = 0") != 1:
        errors.append("rules.ink bow VAR declarations want exactly 1 each (P2/P3)")
    # Quiver-loss arrows-clear semantics held in the P2 lose
    # helper (B26 R1 form; no B27 sect loses the Quiver).
    if rules.count("{ b27_has_quiver == 1:\n    ~ b27_has_quiver = 0\n    ~ b27_arrows = 0") != 1:
        errors.append("rules.ink quiver-loss arrows-clear block want x1 held (P2 lose helper)")
    # No arrow cap clamp in rules (equipmnt states no maximum).
    if "b27_arrows > 6" in rules or "b27_arrows = 6" in rules.replace("~ b27_arrows = 6", ""):
        errors.append("rules.ink unexpected arrow-cap clamp (want none; wizard grants x2 only)")
    n_bow_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_bow_choices += 1
    if n_bow_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_bow_choices}")
    # No bow-gated leg targets a death terminal.
    for _sid, tgt in FIRE_LEGS:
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
    if total_census != 42:
        errors.append(f"source census total want 42 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B27 census), got {sectpng}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + [2, 3, 14, 51, 68, 80, 81, 118, 143, 150,
                        194, 197])
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
    if ILLSTRAT_SECTS != want_illstrat:
        errors.append("ILLSTRAT_SECTS constant drift vs primary+secondary claim list (bug)")
    # Verified secondary reps: each listed sect holds a real
    # first-occurrence placement of its claimed file.
    _ins_k = {(sid, fn): k for sid, fn, k, _kind in INSERT_FLAT}
    for sid, fns in sorted(ILLSTRAT_REP.items()):
        for fn in fns:
            if (sid, _ins_k[(sid, fn)]) not in census_src.get(fn, []):
                errors.append(f"illstrat representative sect{sid}/{fn} not in source census")
    _first_sects = sorted({min(s for s, _k in v)
                           for fn, v in census_src.items()
                           if fn.startswith("small")})
    if _first_sects != [2, 3, 14, 33, 68, 81, 98, 118, 143, 150, 194, 197]:
        errors.append(f"small first-occurrence sects drift: got {_first_sects}")
    # Erratum 1 asserted: secondary sect51 carries no figure
    # placement at all in source.
    for _sid in sorted(ILLSTRAT_ERRATUM_EMPTY):
        _placed = [(fn, k) for fn, v in census_src.items()
                   for s, k in v if s == _sid]
        if _placed:
            errors.append(f"illstrat erratum-1 sect{_sid} now placed {_placed} (re-derive P4 erratum)")
    if ILLSTRAT_ERRATUM_EMPTY != {51}:
        errors.append(f"illstrat erratum-1 pin want {{51}}, got {ILLSTRAT_ERRATUM_EMPTY}")
    # Erratum 2 asserted: sect80/small12 is a real placement
    # but NOT the first occurrence (sect33 earlier); sect98/
    # small10 first occurrence is absent from the secondary
    # list.
    for sid, fn in sorted(ILLSTRAT_ERRATUM_FIRST.items()):
        if source_figure_k(src_dir, sid, fn) is None:
            errors.append(f"illstrat erratum-2 sect{sid}/{fn} now unplaced in source (re-derive P4 erratum)")
        _firsts = [s for s, _k in census_src.get(fn, [])]
        if not _firsts or min(_firsts) == sid:
            errors.append(f"illstrat erratum-2 sect{sid}/{fn} now first occurrence (re-derive P4 erratum)")
    if census_src.get("small12.png") != [(33, 1), (80, 1), (311, 1), (318, 1), (326, 2)]:
        errors.append(f"small12 actual placements want [(33,1),(80,1),(311,1),(318,1),(326,2)] (sect80 erratum), got {census_src.get('small12.png')}")
    if census_src.get("small10.png") != [(98, 1), (178, 2), (222, 2), (289, 1)]:
        errors.append(f"small10 actual placements want [(98,1),(178,2),(222,2),(289,1)], got {census_src.get('small10.png')}")
    if ILLSTRAT_ERRATUM_FIRST != {80: "small12.png"}:
        errors.append(f"illstrat erratum-2 pin want {{80: small12.png}}, got {ILLSTRAT_ERRATUM_FIRST}")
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
        errors.append(f"insert placements want 22 exact, mismatch sids={mism}: "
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
    if len(all_hits) != 42 or len(set(all_hits)) != 32:
        errors.append(f"IMAGE inventory want 42 placements/32 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    _missing = report_missing(PATCHES, seen, errors)
    if _missing:
        errors.append("p4: sections not in draft: %s" % (_missing,))
    print(f"p4: bow explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p4: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    print(f"p4: media insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/12")
    print(f"p4: media verify 42 placements intact (20 ill + 22 small inserts)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/32 sects match={illstrat_ok} (10 secondary reps verified + 2 errata asserted)")
    print(f"p4: bow census44 fire-source={len(FIRE_SOURCE)} "
          f"draw={len(DRAW_SECTS)} held={len(HELD_NO_LOOSE)} "
          f"erase1={len(ERASE1_TARGET)} result={len(RESULT_SECTS)} "
          f"loot={len(LOOT_SECTS)} erase-half-held={len(ERASE_HALF_HELD)} "
          f"fp={len(FP_SECTS)} shaft-fp={len(SHAFT_FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} "
          f"notice={len(NOTICE_MAP)} factual={len(FACTUAL_DEATH_LEGS)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B23/B24/B25/B26 P4 form): in-pipeline sees
    # the P5-deferred TODOs held; a rerun sees the same 8 (P4-owned
    # categories must be 0 either way).
    _deferred = {"immunity": 4, "temp-mods": 3, "evade-deferred": 1}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity4/temp-mods3/evade-deferred1, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
