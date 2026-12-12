#!/usr/bin/env python3
"""P4 danger/notice + bow-strict + media for Book 28 (idempotent).

One file, sectioned passes (B27 P4 method, re-derived for B28
numbers from B28 source + post-P3 generated graph): rules bow
helpers, bow explicit ops (fire-leg gates + release spends +
Atonement spend/restore + notice insert), danger suffix pass,
small media inserts, then combined fail-loud audits. Section
numbers, stat numbers and Ink code templates only.

Danger/notice (post-P3 generated graph a4):
- Terminals 5 verified: 4 pure death (game_over only, 0 choices,
  0 sect diverts) [23,93,226,271] + sect300 victory (-> END
  only, 0 choices, 0 sect diverts).
- Choice legs into the death set x1 only: sect168->23
  (nor/have-yet complement leg; all live siblings
  ->56/221/102 code-gated at P2) fails the danger
  live-siblings-ungated test and falls to the B20/B23 notice
  bucket (gated live siblings; a neither-holder sees only the
  death leg) -> NOTICE coded, leg kept ungated/unmarked.
  DANGER_MAP is therefore empty at P4 (census result, locked
  danger_choices {} in qa_config).
- Every other entry into the death set is a forced non-choice
  RNT branch x4 (61/271, 133/226, 164/271, 238/93) -- skipped,
  unmarked. Forced branches to victory 300 x2 (123/300,
  286/300). Direct ->game_over choice legs 0. Death-only
  closure extra {} (closure == death set exactly).
  All-choice-to-death knots {} at P4. All-choice-gated knots
  {27} at P4 (stage-local census; post-P5 dual-stage form is
  P5-owned amendment, B27 precedent).

Media (source placement scan AUTHORITATIVE):
- 36 maintext <figure> placements = 20 large illN + 16 small +
  0 sect-png specials; 32 distinct inline PNGs (20 ill +
  small1-12). Large ills already via draft, verified 1:1
  fail-loud (ill1-20 -> sect 3/18/40/54/78/82/100/122/130/148/
  168/179/189/200/229/237/252/262/278/296; placement + PNG
  present + source byte-identity 20/20; calibration source-K
  == Ink prose-before-IMAGE 20/20).
- Small: 16 placements / 12 unique (small3/small4/small8/
  small11 x2, small1/small2/small5/small6/small7/small9/
  small10/small12 x1; all small1-12 present) inserted at
  figure position (para-count K == source maintext <p>-before-
  <figure>, verifier-aligned prose counting with **-prefixed
  lines excluded) + PNG copy to build/full; exact sect/file/K
  list is INSERT_MAP below (sect122 carries 2 placements: the
  small4 insert at K1 plus the draft ill8 at K3).
  Source PNGs are .png in the XHTML dir (no conversion).
  Source PNG inventory 72 files; frontmatter PNGs have 0 sect
  placements -> display-only, NOT copied and NOT packed.
- illstrat.htm: Primary 20 sect hrefs = large sects in ill
  order (exact). Secondary 12 sect hrefs in href order
  [53,42,81,84,117,122,126,140,147,194,268,293]: 10 hold
  first-occurrence placements, sect53/small3 is a real
  placement but NOT first (sect20 earlier), sect117 holds no
  figure at all, small12 first-occurrence sect256 is absent
  from the secondary list (distinct first-occurrence sects
  [20,42,81,84,122,126,140,147,194,256,268,293]). Placement
  scan wins; all errata asserted fail-loud below.
- Cover: draft cover.jpg 480x800 in build/full (verified, no
  change at P4); packaging is NOT pipeline (P6).

Bow (B27 P4 method re-derived for B28 numbers; equipmnt rule
censused in _check_source below: Quiver + at least one Arrow
required, 1 Arrow erased per Bow use):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 40
  sects maintext. Disjoint partition asserted: FIRE_SOURCE 7
  [44,103,137,160,173,272,288] (possess-Bow wish legs
  ->73/77/65/261/65/174/73, the P2-debt open legs; P2 x10-leg
  count superseded by this leg-exact census x7) + DRAW 1 [261]
  (draw/wait/let-loose-ready knot; releases downstream at
  186/276, spend paid there) + ERASE1_TARGET 3 [73,186,276]
  (generic-Arrow release knots; 73 draw+let-fly RNT release
  pays before its roll, 186/276 bowstring releases after the
  sect261 draw) + ATONEMENT_SPEND 2 [6,65] (Arrow of
  Atonement release knots; 65 let-fly RNT release pays before
  its roll, 6 ungated forced release in FN6 judgement form)
  + ATONEMENT_RETRIEVE 2 [79,162] (wrench-free recovery knots
  downstream of the sect65 shot; token restored, no spend) +
  COMBAT_ONSET_DEFERRED 2 [77,174] (bow/arrow release narrated
  inside labelled combat sects, both temp-mods P5 sects --
  spend coded by P5 at the combat knots, P4 handoff) + RESULT
  4 [26,113,238,273] (release outcomes, spend paid upstream)
  + ARMOURY 1 [237] (P2 take tunnel incl Bow/Quiver/+6 Arrows
  held; sect237 CS-phrase verdict P5 handoff, see below) +
  SHOP 1 [124] (P2 buy-2-Arrows held) + TAKE_ATONEMENT 1 [267]
  (P2 record held) + FP 16 [22,24,29,55,59,93,129,140,184,
  189,201,215,277,280,281,285] (arrow-slit/weapon-as-verb,
  enemy/NPC/incoming arrows, NPC-held korlinium arrow at 189
  handed over at sect267; no player shot loosed).
- Pure fire legs gated strict x6 relabelled [Fire your Bow.]
  x6: gate {b28_bow_held() == 1 and b28_has_quiver == 1 and
  b28_arrows >= 1} x6 (equipmnt quiver+arrow rule). Compound
  leg sect103->77 gated with its full source compound
  {MagiMagic + bow_held + quiver + arrows>=1 + Guardian>=9}
  keeping its discipline label (source print carries all five
  terms; equipmnt supplies the quiver term). All 7 gated from
  ungated (P2 held every Bow leg open). No multi-arrow shot
  exists in B28 (no player looses x2+ arrows in any release
  knot; every release narrates a single Arrow), so no >=2
  gate and no spend-2 helper (asserted x0). No bow
  confiscation mechanic in B28 (0 setters asserted). Open
  complements kept ungated at every fire source (44/288->262,
  103->143, 137/173->208, 160->249, 272->224, draw knot
  261->276). Discipline siblings held as P2-coded (verified)
  at sects44/288/103/272/261/276.
- Generic spends: 0-safe loud b28_use_arrow (\"Fired 1 Arrow.
  Arrows: {n}.\"; blocked else-print) x3 at generic release
  knots (73 before its RNT roll, 276 before its choices, 186
  before its forward divert). Atonement spends: 0-safe loud
  b28_fire_atonement (clears the Special-Item token; loud
  fired/blocked prints, narrative proceeds either way -- the
  FN6 judgement form at ungated sect6) x2 at sects65 (before
  its RNT roll) / 6 (before its forward divert), with token
  restore x2 at the wrench-free retrieval knots sects79/162
  (before their forward diverts to sect6). Helpers
  b28_bow_held/b28_use_arrow/b28_fire_atonement added to
  rules.ink at P4 anchored in the b28_weapons_total knot
  (B28 rules carried only the b28_has_bow/b28_arrows/
  b28_has_quiver/b28_has_arrow_of_atonement VARs from P2/P3).
  GWM-Bow RNT mods sects65/73 (P2-coded, held; b28_gwm_bow()
  call sites 2, spend-before-roll at both).
- FN6 verdict: sect6 is a forced non-choice knot (no gate
  possible without inventing a branch; 0 diverts changed).
  Form coded = judgement spend above (token held -> fired
  loud + cleared; token absent -> blocked loud, narrative
  proceeds unchanged per the FN6 player-judgement options).
  FN6 category re-asserted in _check_source (digit tokens
  [6,6] label-only, weapon word x1, combat-skill/endurance/
  deduct/bonus words x0: weapon-condition, no numeric
  modifier, no numeric spend amount in the footnote).
- Sect237 verdict: the x2 combat-skill phrases are
  item-statements for the Kirusami (add 1, player CS) and the
  Angsei (deduct 2, enemy CS) -- digits {1,2} censused in
  _check_source. Neither phrase is a bow modifier and no
  bow-state coding is owed at sect237 beyond the P2 armoury
  tunnel (Bow/Quiver/+6 Arrows takes, held asserted). The
  {+1/-2} readers are combat-state readers owned by P5
  (recorded in decisions.log p4-fn6-237/p4-deferred with
  exact digits); NO combat reader coded at P4.
- Arrow cap: equipmnt states the Quiver contains six Arrows
  (the creation record) and states no maximum -- no cap
  clamp coded (B27 precedent; sect124 buys uncapped). Sect
  124 buy +2 and sect237 take +6 carry NO extra state beyond
  the P2 coding (held). Quiver-loss arrows-clear semantics
  live in the P2 rules lose helper (held asserted); no B28
  sect loses the Quiver.

Idempotent: bow/notice explicit ops skip knots containing
`// P4:`; rules helper pass skips when the helpers are already
present; danger pass skips legs already carrying (Danger!);
media insert pass skips placements whose IMAGE line is
present. Fails loudly (exit 1) if any expected pattern is
missing or any census drifts. Source census runs BEFORE any
mutation and aborts the pass on drift.
Stage-local note (B19-B27 semantics): the danger/all-gated
censuses describe the P4-stage code state (pre-P5 gates);
rerun at the P4 stage. TODO held at P4: temp-mods12
(P5-owned, asserted exact-or-cleared; P4 adds/clears none).
"""
import filecmp
import html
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
BOOK28 = HERE.parent
FULL = BOOK28 / "build" / "full"
CHUNKS = book_paths(BOOK28).chunks
RULES = BOOK28 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# B28 danger map: EMPTY (census result -- the sole genuine choice
# leg into the death set, sect168->23, has all live siblings
# P2-gated, so it falls to the notice bucket below).
DANGER_MAP = {}

# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [23, 93, 226, 271]
# Sect93 is also in the bow-scan FP set (arrow-death narrative);
# the sets are independent censuses.
END_DEATH_TERMS = []
PAGED_DEATH_TERMS = []
VICTORY_TERM = 300

DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice branches to death terminals (4): RNT bands.
FORCED_DEATH = [(61, 271), (133, 226), (164, 271), (238, 93)]
# Forced/non-choice branches to victory 300 x2 (skipped, unmarked).
FORCED_VICTORY = [(123, 300), (286, 300)]

FACTUAL_DEATH_LEGS = set()

# Notice legs (B20 form): sect168->23 only (all live siblings
# code-gated at P2: KaiAlchemy+SunThane ->56, GrandNexus ->221,
# Sabito Root ->102; neither-holder sees only the death leg).
# Warning print at entry, leg ungated/unmarked.
NOTICE_MAP = {168: 23}
NOTICE_TEXT = "without Kai-alchemy, Grand Nexus or Sabito Root"

GATED_DEATH_HELD = set()
DIRECT_GAMEOVER_CHOICES = []
ALL_DEATH_CHOICE_KNOTS = []

# All-choice-gated knots at P4 (stage-local): sect27 only
# (both retained-RetDivination legs gated, P3-coded).
ALL_GATED_KNOTS = [27]

# ---------------------------------------------------------------- bow
BOW_GATE = ("{b28_bow_held() == 1 and b28_has_quiver == 1 and "
            "b28_arrows >= 1}")
BOW_GATE_103 = ("{b28_has_gm(MagiMagic) == 1 and b28_bow_held() == 1 "
                "and b28_has_quiver == 1 and b28_arrows >= 1 "
                "and b28_is_guardian() == 1}")

BOW40 = [6, 22, 24, 26, 29, 44, 55, 59, 65, 73, 77, 79, 93, 103,
         113, 124, 129, 137, 140, 160, 162, 173, 174, 184, 186,
         189, 201, 215, 237, 238, 261, 267, 272, 273, 276, 277,
         280, 281, 285, 288]
FIRE_SOURCE = [44, 103, 137, 160, 173, 272, 288]
DRAW_SECTS = [261]
ERASE1_TARGET = [73, 186, 276]
ATONEMENT_SPEND = [65, 6]
ATONEMENT_RETRIEVE = [79, 162]
COMBAT_ONSET_DEFERRED = [77, 174]
RESULT_SECTS = [26, 113, 238, 273]
ARMOURY_SECTS = [237]
SHOP_SECTS = [124]
TAKE_ATONEMENT_SECTS = [267]
FP_SECTS = [22, 24, 29, 55, 59, 93, 129, 140, 184, 189, 201, 215,
            277, 280, 281, 285]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(44, 73), (288, 73), (137, 65), (173, 65),
             (160, 261), (272, 174)]
FIRE_COMPOUND_LEGS = [(103, 77)]

# R1: bow-knot complements named in full (post-P2 renamed
# siblings: Use Kai-alchemy. / Use Magi-magic. / Fire your Bow.).
BOW_COMP_OLD = {
    44: "Nor a Bow, or if you choose not to use any of them.",
    288: "Nor a Bow, or if you choose not to use any of them.",
    272: "Nor a Bow, or if you should choose not to use any of them.",
}
BOW_COMP_NEW = "Do not fire your Bow or use Kai-alchemy or Magi-magic."

FIRE_OLD = {
    44: "+ [Use it (3).] **Use it (3).** -> sect73",
    288: "+ [Use it (3).] **Use it (3).** -> sect73",
    137: "+ [Attempt to stop him with a Bow.] **Attempt to stop him with a Bow.** -> sect65",
    173: "+ [Attempt to stop him with a Bow.] **Attempt to stop him with a Bow.** -> sect65",
    160: "+ [Use it.] **Use it.** -> sect261",
    272: "+ [Use it (3).] **Use it (3).** -> sect174",
    103: "+ [Use this Discipline.] **Use this Discipline.** -> sect77",
}

EXPECTED_INBOUND = {
    73: [44, 288], 77: [103], 65: [137, 173], 261: [160],
    174: [272], 26: [73], 186: [261], 276: [261], 113: [6],
    79: [65], 238: [65], 273: [65], 162: [238],
    6: [46, 79, 83, 162, 191, 269],
}

ERASE_BEFORE = {
    73: "~ temp roll73 = roll_rnt()",
    65: "~ temp roll65 = roll_rnt()",
    276: "+ {b28_has_gm(KaiAlchemy) == 1} [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect214",
    186: "-> sect195",
    6: "-> sect113",
}
RESTORE_BEFORE = {79: "-> sect6", 162: "-> sect6"}

FALLBACKS = {44: 262, 288: 262, 103: 143, 137: 208, 173: 208,
             160: 249, 272: 224}

DISC_SIBLINGS_HELD = {
    44: [(156, "b28_has_gm(KaiAlchemy) == 1"),
         (142, "b28_has_gm(MagiMagic) == 1")],
    288: [(156, "b28_has_gm(KaiAlchemy) == 1"),
          (142, "b28_has_gm(MagiMagic) == 1")],
    103: [(63, "b28_has_gm(Elementalism) == 1"),
          (179, "b28_has_gm(KaiAlchemy) == 1")],
    272: [(115, "b28_has_gm(KaiAlchemy) == 1"),
          (72, "b28_has_gm(MagiMagic) == 1")],
    261: [(186, "b28_has_gm(MagiMagic) == 1 and b28_is_sun_lord() == 1")],
    276: [(214, "b28_has_gm(KaiAlchemy) == 1"),
          (52, "b28_has_gm(MagiMagic) == 1")],
}

NOTICE_SIBLINGS_HELD = {
    56: "b28_has_gm(KaiAlchemy) == 1 and b28_is_sun_thane() == 1",
    221: "b28_has_gm(GrandNexus) == 1",
    102: "b28_has_sabito_root == 1",
}

GWM_BOW_SECTS = [65, 73]
P2_RNT_ANCHOR = "// P2: RNT band coded (GWM-Bow+5)\n"

# ---------------------------------------------------------------- media
LARGE_MAP = {
    1: 3, 2: 18, 3: 40, 4: 54, 5: 78, 6: 82, 7: 100, 8: 122,
    9: 130, 10: 148, 11: 168, 12: 179, 13: 189, 14: 200,
    15: 229, 16: 237, 17: 252, 18: 262, 19: 278, 20: 296,
}

INSERT_MAP = {
    20: [("small3.png", 1, "small")],
    42: [("small2.png", 2, "small")],
    53: [("small3.png", 1, "small")],
    81: [("small11.png", 2, "small")],
    84: [("small7.png", 1, "small")],
    110: [("small11.png", 1, "small")],
    122: [("small4.png", 1, "small")],
    126: [("small8.png", 1, "small")],
    140: [("small9.png", 2, "small")],
    147: [("small1.png", 1, "small")],
    166: [("small8.png", 1, "small")],
    187: [("small4.png", 5, "small")],
    194: [("small10.png", 3, "small")],
    256: [("small12.png", 2, "small")],
    268: [("small5.png", 2, "small")],
    293: [("small6.png", 2, "small")],
}

ILLSTRAT_REP = {42: ["small2.png"], 81: ["small11.png"],
                84: ["small7.png"], 122: ["small4.png"],
                126: ["small8.png"], 140: ["small9.png"],
                147: ["small1.png"], 194: ["small10.png"],
                268: ["small5.png"], 293: ["small6.png"]}
ILLSTRAT_ERRATUM_EMPTY = {117}
ILLSTRAT_ERRATUM_FIRST = {53: "small3.png"}
ILLSTRAT_SECTS = [3, 18, 40, 54, 78, 82, 100, 122, 130, 148, 168,
                  179, 189, 200, 229, 237, 252, 262, 278, 296,
                  53, 42, 81, 84, 117, 122, 126, 140, 147, 194,
                  268, 293]
ILLSTRAT_FIRST_SECTS = [20, 42, 81, 84, 122, 126, 140, 147, 194,
                        256, 268, 293]

BOW_HELPERS = (
    "// ---------- P4(B28): Bow firing helpers (equipmnt quiver+arrow\n"
    "// rule; strict gates/spends coded in enrich_p4) ----------\n"
    "=== function b28_bow_held() ===\n"
    "{ b28_has_bow == 1:\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n"
    "=== function b28_use_arrow() ===\n"
    "{ b28_bow_held() == 0:\n"
    "    ~ return 0\n"
    "}\n"
    "{ b28_arrows > 0:\n"
    "    ~ b28_arrows = b28_arrows - 1\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n"
    "=== function b28_fire_atonement() ===\n"
    "// Arrow of Atonement firing spend (Special-Item token;\n"
    "// sects65/6 releases, sects79/162 retrieval restores).\n"
    "{ b28_has_arrow_of_atonement == 0:\n"
    "    ~ return 0\n"
    "}\n"
    "~ b28_has_arrow_of_atonement = 0\n"
    "~ return 1\n"
    "\n")
WEAPONS_TOTAL_LINE = ("~ return LIST_COUNT(weapons) + b28_has_bow "
                      "+ b28_has_kirusami\n")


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
    if "=== function b28_use_arrow() ===" not in text:
        _knot = text.find("=== function b28_weapons_total() ===")
        pos = text.find(WEAPONS_TOTAL_LINE, _knot) if _knot >= 0 else -1
        if pos < 0:
            errors.append("rules.ink: b28_weapons_total anchor "
                          "missing (P4 helper pass)")
        else:
            at = pos + len(WEAPONS_TOTAL_LINE)
            text = text[:at] + "\n" + BOW_HELPERS + text[at:]
    if text != orig:
        write_text(RULES, text)
        print("p4: rules bow helpers inserted/updated")


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe, amount 1)\n" % note
            + "~ temp fired%d = b28_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b28_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow or no Arrows). Arrows: {b28_arrows}.**\n"
            + "}\n")


def atonement_block(sid, note):
    return ("// P4: Arrow of Atonement spend entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b28_fire_atonement()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired Arrow of Atonement. Arrows: {b28_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow of Atonement not fired (none held). Arrows: {b28_arrows}.**\n"
            + "}\n")


def restore_block(note):
    return ("// P4: Arrow of Atonement recovered entry (%s)\n" % note
            + "~ b28_has_arrow_of_atonement = 1\n"
            + "**Recovered Arrow of Atonement.**\n")


OLD_168 = ("+ {b28_has_gm(KaiAlchemy) == 1 and b28_is_sun_thane() == 1} "
           "[Kai-alchemy and have reached the rank of Sun Thane.] "
           "**Kai-alchemy and have reached the rank of Sun Thane.** "
           "-> sect56")
NEW_168 = ("// P4: entry notice (Kai-alchemy/SunThane, GrandNexus, "
           "Sabito required, 0 divert)\n"
           "**Warning: " + NOTICE_TEXT + " you die.**\n"
           + OLD_168)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    fire_notes = {
        44: "bow+quiver+arrow>=1; complement sect262 open; siblings sects156/142 P2-gated held",
        288: "bow+quiver+arrow>=1; complement sect262 open; siblings sects156/142 P2-gated held",
        272: "bow+quiver+arrow>=1; complement sect224 open; siblings sects115/72 P2-gated held",
        160: "bow+quiver+arrow>=1; complement sect249 open",
        137: "bow+quiver+arrow>=1; chase complement sect208 open",
        173: "bow+quiver+arrow>=1; chase complement sect208 open",
    }
    for sid, tgt in FIRE_LEGS:
        new = ("// P4: Bow strict gate (%s)\n" % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (BOW_GATE, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
    add(103, ("str", FIRE_OLD[103],
              "// P4: Bow compound gate (Magi+bow+quiver+arrow>=1+Guardian>=9; complement sect143 open; siblings sects63/179 P2-gated held)\n"
              + "+ %s [Use Magi-magic and your Bow.] **Use Magi-magic and your Bow.** -> sect77"
              % BOW_GATE_103))
    for _sid, _oldlab in sorted(BOW_COMP_OLD.items()):
        add(_sid, ("str", "[%s] **%s**" % (_oldlab, _oldlab),
                   "[%s] **%s**" % (BOW_COMP_NEW, BOW_COMP_NEW)))
    # Generic release spends (amount 1 each).
    add(73, ("str", P2_RNT_ANCHOR,
             erase_block(73, "44/288 fire inbound; draw+let-fly release before RNT roll (GWM-Bow+5 mod held)")
             + P2_RNT_ANCHOR))
    add(276, ("str",
              "+ {b28_has_gm(KaiAlchemy) == 1} [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect214\n",
              erase_block(276, "sole 261 complement inbound; bowstring release after sect261 draw; before choices")
              + "+ {b28_has_gm(KaiAlchemy) == 1} [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect214\n"))
    add(186, ("str", "-> sect195\n",
              erase_block(186, "sole 261 Magi+SunLord inbound; bowstring release after sect261 draw; before divert")
              + "-> sect195\n"))
    # Atonement spends + retrieval restores.
    add(65, ("str", P2_RNT_ANCHOR,
             atonement_block(65, "137/173 fire inbound; let-fly release before RNT roll (GWM-Bow+5 mod held)")
             + P2_RNT_ANCHOR))
    add(6, ("str", "-> sect113\n",
            atonement_block(6, "ungated forced release; player-judgement form, no gate/divert change; before divert")
            + "-> sect113\n"))
    add(79, ("str", "-> sect6\n",
             restore_block("wrench-free retrieval after sect65 miss; before divert")
             + "-> sect6\n"))
    add(162, ("str", "-> sect6\n",
              restore_block("wrench-free retrieval after sect238 hit; before divert")
              + "-> sect6\n"))
    # Notice insert at sect168 (B20 form; death leg ungated/unmarked).
    add(168, ("str", OLD_168, NEW_168))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B27 shape)."""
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
    """Materials subdir holding sect*.htm + PNGs."""
    cfg = json.loads((BOOK28 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _source_dir(errors):
    src = source_dir()
    if not src.is_dir():
        errors.append(f"source dir missing: {src}")
        return None
    return src


def source_figure_k(src_dir, sect, fname):
    """K = maintext <p> count before <figure> referencing fname."""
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
    """Ordered sect numbers linked from illstrat.htm."""
    p = src_dir / "illstrat.htm"
    if not p.exists():
        return []
    txt = p.read_text(encoding="utf-8", errors="replace")
    return [int(x) for x in re.findall(r"href=[\"']sect(\d+)\.htm[\"']", txt, re.I)]


def _strip_tags(text):
    text = text.replace("&nbsp;", " ")
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def _plain_maintext(src, sid):
    txt = read_text(str(src / f"sect{sid}.htm"))
    m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
    s = txt[m.end():] if m else txt
    for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                r"<footer>"):
        mm = re.search(pat, s, re.I)
        if mm:
            s = s[:mm.start()]
    s = re.sub(r'<p class="combat"[^>]*>.*?</p>', " ", s, flags=re.S | re.I)
    return _strip_tags(s)


BOW_WORD_SECTS = {
    "bow": [6, 44, 65, 73, 103, 129, 137, 160, 173, 174, 237, 261,
            272, 276, 280, 288],
    "bows": [277],
    "arrow": [6, 22, 24, 26, 29, 55, 59, 65, 73, 77, 79, 93, 103,
              113, 129, 140, 162, 174, 184, 186, 189, 201, 215,
              238, 261, 267, 273, 276, 281, 285],
    "arrows": [124, 237, 277],
    "quiver": [237],
}


def _check_source(errors):
    """Fail-loud B28 source census for P4-owned figures (tokens/digits)."""
    src = _source_dir(errors)
    if src is None:
        return
    plain = {sid: _plain_maintext(src, sid) for sid in range(1, 301)}
    low = {sid: p.lower() for sid, p in plain.items()}
    bow = sorted(s for s, p in plain.items()
                 if re.search(r"\b(bow|bows|arrow|arrows|quiver)\b", p, re.I))
    if bow != BOW40:
        errors.append(f"source bow scan mismatch: got {bow} want {BOW40}")
    for word, want in BOW_WORD_SECTS.items():
        got = sorted(s for s, p in plain.items()
                     if re.search(r"\b" + word + r"\b", p, re.I))
        if got != want:
            errors.append(f"source bow word {word} mismatch: got {got} want {want}")
    part = (FIRE_SOURCE + DRAW_SECTS + ERASE1_TARGET + ATONEMENT_SPEND
            + ATONEMENT_RETRIEVE + COMBAT_ONSET_DEFERRED + RESULT_SECTS
            + ARMOURY_SECTS + SHOP_SECTS + TAKE_ATONEMENT_SECTS + FP_SECTS)
    if sorted(part) != BOW40 or len(part) != len(set(part)):
        errors.append("source bow partition != raw40 (bug)")
    # equipmnt bow rule tokens.
    eq_path = src / "equipmnt.htm"
    if not eq_path.exists():
        errors.append("equipmnt.htm missing")
    else:
        eq = _strip_tags(eq_path.read_text(encoding="utf-8", errors="ignore")).lower()
        for tok in ("quiver", "six arrows", "at least one arrow",
                    "erase an arrow"):
            if tok not in eq:
                errors.append(f"equipmnt bow-rule token missing: {tok}")
        if re.search(r"\bbow\b", eq) is None:
            errors.append("equipmnt bow token missing")
    # FN6 category (div6 of footnotz.htm; tokens/digits only).
    foot_path = src / "footnotz.htm"
    if not foot_path.exists():
        errors.append("footnotz.htm missing")
    else:
        divs = re.findall(r'<div class="footnote">(.*?)</div>',
                          foot_path.read_text(encoding="utf-8", errors="ignore"),
                          re.S)
        if len(divs) != 9:
            errors.append(f"footnotz divs={len(divs)} want 9")
        else:
            pl6 = _strip_tags(divs[5]).lower()
            toks6 = re.findall(r"\b\d+\b", _strip_tags(divs[5]))
            tg6 = sorted({int(x) for x in re.findall(
                r'href="[^"]*sect(\d+)\.htm', divs[5], re.I)})
            if toks6 != ["6", "6"] or tg6 != [6] or pl6.count("weapon") != 1 \
                    or pl6.count("combat skill") != 0 \
                    or pl6.count("endurance") != 0 \
                    or pl6.count("deduct") != 0 \
                    or pl6.count("bonus") != 0:
                errors.append(f"FN6 category mismatch: tokens={toks6} tg={tg6} "
                              f"weapon={pl6.count('weapon')}")
    # Sect237 CS-phrase digits {add1 / deduct2}; exit token sect122.
    p237 = low[237]
    if p237.count("combat skill") != 2:
        errors.append(f"sect237 combat-skill occ want 2, got {p237.count('combat skill')}")
    m_add = re.findall(r"add\s+(\d+)\s+to your combat skill", p237)
    m_ded = re.findall(r"deduct\s+(\d+)\s+from your enemy", p237)
    if m_add != ["1"] or m_ded != ["2"]:
        errors.append(f"sect237 CS digits mismatch: add={m_add} deduct={m_ded} want [1]/[2]")
    for word in ("bow", "arrows?", "quiver"):
        if re.search(r"\b" + word + r"\b", plain[237], re.I) is None:
            errors.append(f"sect237 token missing: {word}")
    if "122" not in re.findall(r"\b\d+\b", plain[237]):
        errors.append("sect237 exit digit 122 missing")
    # Release/draw sects carry the arrow word; fire sources the bow word.
    for sid in ERASE1_TARGET + ATONEMENT_SPEND + COMBAT_ONSET_DEFERRED + DRAW_SECTS:
        if re.search(r"\barrow\b", plain[sid], re.I) is None:
            errors.append(f"sect{sid} source arrow token missing (release census)")
    for sid in FIRE_SOURCE:
        if "bow" not in low[sid]:
            errors.append(f"sect{sid} source bow token missing (fire census)")
    print(f"p4: source bow40 fire={len(FIRE_SOURCE)} draw={len(DRAW_SECTS)} "
          f"erase1={len(ERASE1_TARGET)} atonement-spend={len(ATONEMENT_SPEND)} "
          f"retrieve={len(ATONEMENT_RETRIEVE)} combat-onset-deferred={len(COMBAT_ONSET_DEFERRED)} "
          f"result={len(RESULT_SECTS)} armoury={len(ARMOURY_SECTS)} "
          f"shop={len(SHOP_SECTS)} take-atonement={len(TAKE_ATONEMENT_SECTS)} "
          f"fp={len(FP_SECTS)} FN6/237 censused")


def insert_pass(errors):
    """Insert small IMAGEs at figure positions (para-count) + copy PNGs."""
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
    """Count non-code prose lines before the `fname` IMAGE line."""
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
    # Phase A00: source census BEFORE any mutation (abort on drift).
    _check_source(errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    # Phase A0: rules bow helpers.
    rules_pass(errors)
    # Phase A: explicit bow PATCHES (fire gates + spends + notice).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 28 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (B28: empty map -- notice bucket only).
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

    death_set = (set(DEATH_TERMS) | set(END_DEATH_TERMS)
                 | set(PAGED_DEATH_TERMS))

    # ---- danger/notice verify ------------------------------------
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
        for _sib, _tok in sorted(NOTICE_SIBLINGS_HELD.items()):
            ln_sib = choice_line(tables.get(sid, ""), _sib)
            if _tok not in ln_sib:
                errors.append(f"sect{sid} notice sibling {_sib} want held gate '{_tok}' (P2 drift)")
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    if FACTUAL_DEATH_LEGS:
        errors.append(f"factual death legs want empty in B28, got {sorted(FACTUAL_DEATH_LEGS)}")
    for sid in DEATH_TERMS:
        k = tables.get(sid, "")
        if k.count("game_over") != 1 or _sect_divs(k) or choice_line(k, 0):
            errors.append(f"sect{sid} pure-death form drift (want game_over x1, 0 sect diverts, 0 choices)")
        if any(ln.strip().startswith("+") and "->" in ln for ln in k.splitlines()):
            errors.append(f"sect{sid} pure-death form drift (choice line present)")
    if tables.get(VICTORY_TERM, "").count("-> END") != 1 or _sect_divs(tables.get(VICTORY_TERM, "")):
        errors.append("sect300 victory form drift (want -> END x1, 0 sect diverts)")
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
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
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
    got_all_gated = []
    for sid, k in sorted(tables.items()):
        ch = [ln.strip() for ln in k.splitlines()
              if ln.strip().startswith("+") and "->" in ln]
        if ch and all(c.startswith("+ {") or c.startswith("+{") for c in ch):
            got_all_gated.append(sid)
    if got_all_gated != ALL_GATED_KNOTS:
        errors.append(f"all-choice-gated knots want {ALL_GATED_KNOTS} (P4 stage, pinned), got {got_all_gated} (census drift)")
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
    expect_divs = {
        168: [56, 221, 102, 23],
        44: [156, 142, 73, 262], 288: [156, 142, 73, 262],
        272: [115, 72, 174, 224], 103: [63, 179, 77, 143],
        137: [208, 65], 173: [208, 65], 160: [261, 249],
        261: [186, 276], 276: [214, 52, 39],
        73: [17, 26], 65: [79, 238, 273], 186: [195],
        6: [113], 79: [6], 162: [6], 238: [93, 162],
        26: [2], 113: [286], 273: [123],
        123: [300], 286: [300],
    }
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

    # Readability verify (qa_full-aligned counting; no new splits).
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
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->')):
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
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->')):
                    continue
                chars += len(s) + 1
            wrapped = chars / 60.0
        if wrapped > 40:
            long_knots.append((sid, round(wrapped, 1)))
    if long_knots:
        errors.append(f"readability over-long (want none P4): {long_knots[:10]}")

    # ---- bow verify ------------------------------------------------
    census = (FIRE_SOURCE + DRAW_SECTS + ERASE1_TARGET + ATONEMENT_SPEND
              + ATONEMENT_RETRIEVE + COMBAT_ONSET_DEFERRED + RESULT_SECTS
              + ARMOURY_SECTS + SHOP_SECTS + TAKE_ATONEMENT_SECTS + FP_SECTS)
    if sorted(census) != BOW40 or len(census) != len(set(census)):
        errors.append("bow census partition != raw40 (bug)")
    for sid in BOW40:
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
        for need in ("b28_bow_held() == 1", "b28_has_quiver == 1",
                     "b28_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    for sid, tgt in FIRE_COMPOUND_LEGS:
        ln = choice_line(tables.get(sid, ""), tgt)
        if not ln:
            errors.append(f"sect{sid} compound fire divert {tgt} missing (no-divert rule)")
            continue
        for need in ("b28_has_gm(MagiMagic) == 1", "b28_bow_held() == 1",
                     "b28_has_quiver == 1", "b28_arrows >= 1",
                     "b28_is_guardian() == 1"):
            if need not in ln:
                errors.append(f"sect{sid} compound gate term '{need}' missing on line (->sect{tgt})")
    for sid in FIRE_SOURCE:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b28_bow_held" in ln or "b28_has_bow" in ln
              or "b28_has_quiver" in ln or "b28_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    for sid, sibs in sorted(DISC_SIBLINGS_HELD.items()):
        for tgt, token in sibs:
            ln = choice_line(tables.get(sid, ""), tgt)
            if token not in ln:
                errors.append(f"sect{sid} discipline sibling {tgt} want held gate '{token}' (P2 drift)")
    ln276 = choice_line(tables.get(261, ""), 276)
    if not ln276:
        errors.append("sect261 draw complement divert 276 missing")
    elif ln276.strip().startswith("+ {"):
        errors.append("sect261 draw complement leg 276 gated (want open)")
    for sid in DRAW_SECTS:
        if "b28_use_arrow()" in tables.get(sid, "") or "b28_fire_atonement()" in tables.get(sid, ""):
            errors.append(f"sect{sid} draw knot spend want 0 (spend paid at releases)")
    for sid in COMBAT_ONSET_DEFERRED:
        kk = tables.get(sid, "")
        # Dual-stage (B27 precedent): P4 stage wants 0 spends here
        # (P5-deferred, combat args untouched); post-P5 the loud
        # onset spend x1 before the combat call is required.
        if "b28_use_arrow()" in kk:
            if kk.count("b28_use_arrow()") != 1 or ("~ temp fired%d = b28_use_arrow()" % sid) not in kk:
                errors.append(f"sect{sid} combat-onset knot post-P5 spend want exactly 1x fired{sid} loud (P5 form drift)")
        if "b28_fire_atonement()" in kk or "b28_bow_held()" in kk:
            errors.append(f"sect{sid} combat-onset knot P4 spend want 0 (P5-deferred, combat args untouched)")
    for sid in RESULT_SECTS:
        kk = tables.get(sid, "")
        if "b28_use_arrow()" in kk or "b28_fire_atonement()" in kk:
            errors.append(f"sect{sid} result knot spend want 0 (spend paid upstream)")
    n2 = sum(k.count("b28_arrows >= 2") for k in tables.values())
    if n2 != 0:
        errors.append(f"bow arrows>=2 want x0 in B28 (no multi-arrow shot), got x{n2}")
    for sid in ERASE1_TARGET:
        k = tables.get(sid, "")
        if k.count("b28_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow or no Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    got_spend_sites = {sid: k.count("b28_use_arrow()")
                       for sid, k in tables.items() if "b28_use_arrow()" in k}
    # Dual-stage (B27 precedent): P4 stage = erase1 x3 only; post-P5
    #adds the combat-onset spends x2 (sects77/174, coded by P5).
    if got_spend_sites not in ({sid: 1 for sid in ERASE1_TARGET},
                               {sid: 1 for sid in ERASE1_TARGET + COMBAT_ONSET_DEFERRED}):
        errors.append(f"arrow spend-1 call sites want exactly {sorted(ERASE1_TARGET)} x1 (P4 stage) or +onset x2 post-P5, got {sorted(got_spend_sites.items())}")
    for sid in ATONEMENT_SPEND:
        k = tables.get(sid, "")
        if k.count("b28_fire_atonement()") != 1 or "Fired Arrow of Atonement. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} Atonement spend want 1x fired{sid} 0-safe loud")
        if "Arrow of Atonement not fired (none held). Arrows:" not in k:
            errors.append(f"sect{sid} Atonement spend blocked else-print missing")
        if "b28_use_arrow()" in k:
            errors.append(f"sect{sid} Atonement release wrongly generic-spend-coded (double-count)")
    got_aton_sites = {sid: k.count("b28_fire_atonement()")
                      for sid, k in tables.items() if "b28_fire_atonement()" in k}
    if got_aton_sites != {sid: 1 for sid in ATONEMENT_SPEND}:
        errors.append(f"Atonement spend call sites want exactly {sorted(ATONEMENT_SPEND)} x1, got {sorted(got_aton_sites.items())}")
    for sid in ATONEMENT_RETRIEVE:
        k = tables.get(sid, "")
        if k.count("~ b28_has_arrow_of_atonement = 1") != 1 or "Recovered Arrow of Atonement." not in k:
            errors.append(f"sect{sid} Atonement restore want x1 loud (P4)")
        if "b28_use_arrow()" in k or "b28_fire_atonement()" in k:
            errors.append(f"sect{sid} retrieve knot spend want 0 (restore only)")
    for sid, tok in sorted(ERASE_BEFORE.items()):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find(tok)):
            errors.append(f"sect{sid} spend not before '{tok}'")
    for sid, tok in sorted(RESTORE_BEFORE.items()):
        kk = tables.get(sid, "")
        if not (0 <= kk.find("~ b28_has_arrow_of_atonement = 1") < kk.find(tok)):
            errors.append(f"sect{sid} restore not before '{tok}'")
    if P2_RNT_ANCHOR.strip() not in tables.get(73, ""):
        errors.append("sect73 P2 RNT anchor line missing (p2 idempotence anchor)")
    if P2_RNT_ANCHOR.strip() not in tables.get(65, ""):
        errors.append("sect65 P2 RNT anchor line missing (p2 idempotence anchor)")
    for sid in FP_SECTS:
        kk = tables.get(sid, "")
        if "b28_use_arrow()" in kk or "b28_fire_atonement()" in kk or "b28_bow_held()" in kk:
            errors.append(f"sect{sid} FP knot bow-altered (want untouched)")
    n_gwm = sum(k.count("b28_gwm_bow()") for k in tables.values())
    if n_gwm != 2:
        errors.append(f"GWM-Bow helper call sites want exactly 2 in B28, got {n_gwm}")
    for sid in GWM_BOW_SECTS:
        if tables.get(sid, "").count("{ b28_gwm_bow() == 1:") != 1:
            errors.append(f"sect{sid} GW-with-Bow mod want exactly 1 (P2 held)")
    n_conf_set = sum(k.count("~ b28_bow_confiscated = 1")
                     for k in tables.values())
    if n_conf_set != 0:
        errors.append(f"confiscation setters want x0 in B28 chunks, got x{n_conf_set}")
    # Shop / armoury / take held (P2 coding, no P4 double-count).
    for sid, amt in ((124, 2), (237, 6)):
        kk = tables.get(sid, "")
        frag = "~ b28_arrows = b28_arrows + %d" % amt
        if kk.count(frag) != 1:
            errors.append(f"sect{sid} P2 arrow take want +{amt} x1 held")
        if "b28_use_arrow()" in kk or "b28_fire_atonement()" in kk:
            errors.append(f"sect{sid} take/shop knot spend want 0 (P2 held)")
    if tables.get(237, "").count("~ b28_has_bow = 1") != 1:
        errors.append("sect237 P2 Bow take want x1 held")
    if tables.get(237, "").count("~ b28_has_quiver = 1") != 1:
        errors.append("sect237 P2 Quiver take want x1 held")
    if tables.get(237, "").count("~ b28_has_kirusami = 1") != 1:
        errors.append("sect237 P2 Kirusami take want x1 held (P5 +1 reader)")
    if tables.get(237, "").count("~ b28_has_angsei = 1") != 1:
        errors.append("sect237 P2 Angsei take want x1 held (P5 -2 reader)")
    if tables.get(267, "").count("~ b28_has_arrow_of_atonement = 1") != 1:
        errors.append("sect267 P2 Atonement record want x1 held")
    if "b28_use_arrow()" in tables.get(267, "") or "b28_fire_atonement()" in tables.get(267, ""):
        errors.append("sect267 take knot spend want 0 (P2 held)")
    # Rules-side bow parity.
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b28_bow_held() ===")
    hb_end = rules.find("=== function b28_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b28_has_bow == 1" not in hb:
        errors.append("rules.ink b28_bow_held bow term missing")
    if rules.count("function b28_bow_held") != 1:
        errors.append("rules.ink b28_bow_held helper want x1 (P4)")
    if rules.count("function b28_use_arrow") != 1:
        errors.append("rules.ink b28_use_arrow helper want x1 (P4)")
    if rules.count("function b28_fire_atonement") != 1:
        errors.append("rules.ink b28_fire_atonement helper want x1 (P4)")
    if rules.count("~ b28_arrows = b28_arrows - 1") != 1:
        errors.append("rules.ink b28_use_arrow decrement want x1 (P4)")
    if rules.count("~ b28_has_arrow_of_atonement = 0") != 3:
        errors.append("rules.ink Atonement clear want x3 (fire helper + lose-pool + reset held)")
    _wt = rules.find("=== function b28_weapons_total() ===")
    _wt_pos = rules.find(WEAPONS_TOTAL_LINE, _wt) if _wt >= 0 else -1
    _next_fn = rules.find("=== function b28_can_take_all3() ===", _wt_pos) if _wt_pos >= 0 else -1
    if not (_wt >= 0 and _wt_pos >= 0 and _wt_pos < hb_start < _next_fn):
        errors.append("rules.ink bow-helper anchor placement drift (want inside b28_weapons_total knot span)")
    if rules.count(BOW_HELPERS) != 1:
        errors.append("rules.ink bow-helper span want byte-exact x1 vs enrich_p4 template (R4 hardening: insert-once must not go silently stale)")
    if rules.count("~ return LIST_COUNT(weapons) + b28_has_bow + b28_has_kirusami\n") != 1:
        errors.append("rules.ink weapons_total formula want x1 (Bow+Kirusami terms)")
    if rules.count("~ return LIST_COUNT(weapons) + b28_has_bow\n") != 1:
        errors.append("rules.ink wiz_weapons_total formula want x1 (Bow term)")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 (New+Veteran GWM pickers, P3)")
    if rules.count("~ b28_arrows = 6") != 2 or rules.count("~ b28_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (New kit + Veteran quiver, P3)")
    if rules.count("~ b28_has_bow = 1") != 2:
        errors.append("rules.ink wizard Bow grants want x2 (New kit + Veteran Yes-Bow, P3)")
    if rules.count("function b28_gwm_bow") != 1:
        errors.append("rules.ink b28_gwm_bow helper want x1 (P2; 2 knot call sites sects65/73)")
    if rules.count("~ b28_bow_confiscated = 1") != 0:
        errors.append("rules.ink b28_bow_confiscated setter want 0 (no bow-confiscation mechanic in B28)")
    if rules.count("VAR b28_has_bow = 0") != 1 or rules.count("VAR b28_arrows = 0") != 1 or rules.count("VAR b28_has_quiver = 0") != 1 or rules.count("VAR b28_has_arrow_of_atonement = 0") != 1:
        errors.append("rules.ink bow VAR declarations want exactly 1 each (P2/P3)")
    if rules.count("{ b28_has_quiver == 1:\n    ~ b28_has_quiver = 0\n    ~ b28_arrows = 0") != 1:
        errors.append("rules.ink quiver-loss arrows-clear block want x1 held (P2 lose helper)")
    if "b28_arrows > 6" in rules:
        errors.append("rules.ink unexpected arrow-cap clamp (want none; wizard grants x2 only)")
    for _sid, tgt in FIRE_LEGS + FIRE_COMPOUND_LEGS:
        if tgt in death_set:
            errors.append(f"sect{_sid} bow-gated leg targets death sect{tgt} (P5 conflict)")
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
        errors.append(f"media source census mismatch (total got {total_census}): "
                      f"{ {fn: census_src.get(fn) for fn in mism} }")
    if total_census != 36 or len(census_src) != 32:
        errors.append(f"media source totals want 36 placements/32 distinct, got {total_census}/{len(census_src)}")
    illstrat = illstrat_sects(src_dir)
    if illstrat != ILLSTRAT_SECTS:
        errors.append(f"illstrat hrefs mismatch: got {illstrat} want {ILLSTRAT_SECTS}")
    illstrat_ok = 0
    for sid, fns in sorted(ILLSTRAT_REP.items()):
        for fn in fns:
            if source_figure_k(src_dir, sid, fn) is None:
                errors.append(f"illstrat rep sect{sid}/{fn} unplaced in source (placement scan wins)")
            else:
                illstrat_ok += 1
    for _sid in sorted(ILLSTRAT_ERRATUM_EMPTY):
        _placed = [(fn, k) for fn, v in census_src.items()
                   for s, k in v if s == _sid]
        if _placed:
            errors.append(f"illstrat erratum-empty sect{_sid} now placed {_placed} (re-derive P4 erratum)")
    if ILLSTRAT_ERRATUM_EMPTY != {117}:
        errors.append(f"illstrat erratum-empty pin want {{117}}, got {ILLSTRAT_ERRATUM_EMPTY}")
    for sid, fn in sorted(ILLSTRAT_ERRATUM_FIRST.items()):
        if source_figure_k(src_dir, sid, fn) is None:
            errors.append(f"illstrat erratum-first sect{sid}/{fn} now unplaced in source (re-derive P4 erratum)")
        _firsts = [s for s, _k in census_src.get(fn, [])]
        if not _firsts or min(_firsts) == sid:
            errors.append(f"illstrat erratum-first sect{sid}/{fn} now first occurrence (re-derive P4 erratum)")
    if ILLSTRAT_ERRATUM_FIRST != {53: "small3.png"}:
        errors.append(f"illstrat erratum-first pin want {{53: small3.png}}, got {ILLSTRAT_ERRATUM_FIRST}")
    _small_firsts = sorted({min(s for s, _k in census_src[fn])
                            for fn in census_src if fn.startswith("small")})
    if _small_firsts != ILLSTRAT_FIRST_SECTS:
        errors.append(f"small first-occurrence sects want {ILLSTRAT_FIRST_SECTS}, got {_small_firsts}")
    if census_src.get("small3.png") != [(20, 1), (53, 1)]:
        errors.append(f"small3 actual placements want [(20,1),(53,1)] (sect53 erratum), got {census_src.get('small3.png')}")
    if census_src.get("small12.png") != [(256, 2)]:
        errors.append(f"small12 actual placements want [(256,2)], got {census_src.get('small12.png')}")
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
        errors.append(f"insert placements want 16 exact, mismatch sids={mism}: "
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
    if len(all_hits) != 36 or len(set(all_hits)) != 32:
        errors.append(f"IMAGE inventory want 36 placements/32 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    print(f"p4: media verify 36 placements intact (20 ill + 16 small inserts)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/32 sects match={illstrat_ok} (10 secondary reps verified + errata asserted)")
    print(f"p4: bow census40 fire-source={len(FIRE_SOURCE)} "
          f"draw={len(DRAW_SECTS)} erase1={len(ERASE1_TARGET)} "
          f"atonement-spend={len(ATONEMENT_SPEND)} retrieve={len(ATONEMENT_RETRIEVE)} "
          f"combat-onset-deferred={len(COMBAT_ONSET_DEFERRED)} result={len(RESULT_SECTS)} "
          f"armoury={len(ARMOURY_SECTS)} shop={len(SHOP_SECTS)} "
          f"take-atonement={len(TAKE_ATONEMENT_SECTS)} fp={len(FP_SECTS)}")
    print(f"p4: fire legs gated={len(FIRE_LEGS) + len(FIRE_COMPOUND_LEGS)} "
          f"notice={len(NOTICE_MAP)} factual={len(FACTUAL_DEATH_LEGS)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    _deferred = {"temp-mods": 12}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred temp-mods12, full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
