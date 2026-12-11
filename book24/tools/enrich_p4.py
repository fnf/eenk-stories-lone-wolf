#!/usr/bin/env python3
"""P4 danger + bow-strict + media46 for Book 24 (idempotent).

One file, sectioned passes (B22/B23 P4 method, re-derived for B24
numbers from B24 source + post-P3 generated graph): bow explicit
ops, danger suffix pass, small media inserts, then combined
fail-loud audits. Section numbers, stat numbers and Ink code
templates only. Match patterns avoid body prose (choice lines +
divert targets + markers; danger labels are regex-captured).

Danger (B22/B23 P4 code-state method, post-P3 generated graph):
- Terminals 7 verified: 2 pure death (game_over only, 0 choices,
  0 sect diverts) [134,229] + 4 END-death (death prose -> END,
  0 choices, 0 sect diverts) [42,111,267,300] + sect350 victory
  (-> END + Continue paging only, 0 sect diverts). No paged-death
  terminal in B24.
- Danger 6 legs / 3 knots coded at P4: sect46->{229,134} +
  sect243->{229,134} (surrender / evade-dash legs; live siblings
  code-ungated at P4 incl. the resist leg ->116) + sect116->
  {229,134} (doomed-chain middle knot: both choices death, no
  live sibling exists -- suffix kept truthful on both legs).
  Death-only closure extra {46,104,116,243,248}: the doomed
  chain 46/243->116->death plus single-exit forced knots
  104/248->229. Sect80->111 is NOT danger-coded (factual
  loss-report declaration leg of the P5-owned single-round
  combat shape; becomes forced routing at P5, label already at
  the 85-char limit -- held ungated/unmarked at P4, asserted).
  Skips: gated-coded choice legs -> death 0 + forced RNT
  branches to death x6 (33/267, 104/229, 106/42, 178/300,
  248/229, 295/267) + forced branches to victory 350 x2
  (64/350, 325/350). Direct ->game_over choice legs 0.
- Notice 0 coded: every ungated death leg either passes the
  danger live-siblings-ungated test (46/116/243; 116 has no
  live sibling) or is the P5 factual leg (80). notice_texts {}
  held. All-choice-gated knots {61,140,221,289,334} at P4 (forfeit
  tunnels x3 + psychic partition pairs x2, P2-coded exhaustive).

Media (B22/B23 P4 insert method, B24 census; source placement
scan AUTHORITATIVE):
- 46 maintext <figure> placements = 20 large illN + 26 small + 0
  sect-png specials; 32 distinct inline PNGs (20 ill + small1-12).
  Large ills already via draft, verified 1:1 fail-loud (ill1-20 ->
  sect 12/34/44/50/80/115/120/143/156/178/199/214/223/228/260/277/
  299/314/326/338; placement + PNG present + source byte-identity
  20/20; calibration source-K == Ink prose-before-IMAGE 20/20).
- Small: 26 placements / 12 unique (small6 x8, small8 x5,
  small4/small7/small9 x2, small1/small2/small3/small5/small10/
  small11/small12 x1; all small1-12 present) inserted at figure
  position (para-count K == source maintext <p>-before-<figure>)
  + PNG copy to build/full; exact sect/file/K list is INSERT_MAP
  below (sects1/102 carry two smalls each -- multi-insert pass).
  Source PNG inventory 72 files; frontmatter PNGs (equipmnt/ac/
  discipline icons etc.) have 0 sect placements -> display-only,
  NOT copied and NOT packed (no IMAGE warrant).
- illstrat.htm: Primary 20 sect hrefs = large sects in ill order
  (exact); Secondary 10 sect hrefs in href order [1,27,40,42,102,
  140,197,200,340,350] = the distinct first-occurrence sects of
  the 12 small files, exact (sect1 covers small2+small11, sect102
  covers small5+small12, sects27/40/42/140/197/200/340/350 cover
  small6/small9/small8/small7/small3/small4/small1/small10). No
  erratum in B24 (asserted fail-loud below).
- Cover: draft EPUB cover.jpg -> cover-fit 480x800 in build/full
  (no change at P4); packaging is NOT pipeline (shared
  package_media --check / one full run at P4 as in B22/B23;
  with-media build stays P6).

Bow (B22/B23 P4 method re-derived for B24 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 34 sects
  maintext (shaft-word sects are mine/hammer/spear shafts only,
  asserted FP there -- no arrow shaft reader). Disjoint partition
  asserted: FIRE_SOURCE 5 [35,44,55,168,231] (possess-Bow legs
  ->238/291/242/6/56) + AIM 1 [56] (sole inbound 231; unshoulder-
  Bow aim knot splitting to the two rune shots 262/293, choices
  kept ungated, spend paid at the release dests) + ERASE_TARGET
  6 [6,238,242,262,291,293] (release knots narrating the player's
  single loosed arrow; inbound 6[168] 238[35] 242[55] 262[56]
  291[44] 293[56]) + SHOP 1 [237] (Arrow 1 GC each / Bow 10 GC
  buys, P2-coded, held) + RESTOCK 1 [66] (rack bundles of arrows
  parenthetical: refill Quiver to the print cap of 6, guarded
  loud entry, P4-coded; the equipmnt replenish opportunity) +
  FP 20 [15,34,39,43,78,95,102,117,118,123,132,145,174,201,235,
  268,275,306,313,322] (enemy/incoming arrows, shop-window bows
  sects34/123, neither-a-Bow hand-weapon sect39, archers scenery;
  no shot fired, no gates/spends invented).
- Pure fire legs gated strict x5, generic labels relabelled
  [Fire your Bow.] x5, 0 diverts changed: gate {b24_bow_held() == 1
  and b24_has_quiver == 1 and b24_arrows >= 1} x5 (equipmnt rule
  "must possess a Quiver and at least one Arrow; each use erases
  an Arrow"). All 5 gated from ungated at P4 (P2 held every Bow
  leg open for this audit). >=2 forms x0 and >=3 forms x0: B24
  has NO two-arrow sentence (full-source scan), so no BOW2 gate
  (B22 R1 sect140 precedent deliberately not applied -- no dest
  looses two arrows). No confiscated term: B24 has no
  confiscation mechanic (0 setters in chunks+rules asserted;
  clone flags are inert parity at 0). Open fallbacks kept ungated
  at all fire sources (35->73 neither leg, 44->145 evade,
  55->161 complement, 168->230 complement, 231->253 complement).
  Discipline siblings held as P2-coded: sect35 KaiAlchemy69 /
  Elementalism+Defender316 gated held; sects168 (KaiAlchemy131 /
  MagiMagic342) + 231 (KaiAlchemy113) siblings code-open at P4 =
  P5 audit-owned (asserted held-open).
- Entry erases 0-safe loud b24_use_arrow ("Fired 1 Arrow.
  Arrows: {n}."; blocked else-print "Arrow not fired...") x6 at
  the release knots before their diverts (->49/202/88/340/145/
  175). No spend-2 target exists in B24 (no two-arrow narrative).
  GWM-Bow knot call sites 0 in B24 (no sect combines a bow
  sentence with a Grand Weaponmastery RNT mod; the b24_gwm_bow
  helper + x2 picker labels stay rules-side inert parity,
  asserted below). Silver Bow inert parity (0 grants in rules;
  VAR x1; bow_held silver term present; weapons formula x2;
  [Bow (RNT +5)] x2; quiver+arrows=6 wizard grants paired x2).
  Shop sect237 Arrow buy records the Quiver guarded (P2-verified
  at P4: guarded grant x1 + arrows+1), so the equipmnt quiver
  term never refuses a bow+arrows shooter who bought arrows.

Idempotent: bow explicit ops skip knots containing `// P4:`;
danger pass skips legs already carrying (Danger!); media insert
pass skips placements whose IMAGE line is present. Fails loudly
(exit 1) if any expected pattern is missing or any census drifts.
Stage-local note (B19-B23 semantics): the danger/all-gated
censuses describe the P4-stage code state (pre-P5 gates); rerun
at the P4 stage. TODO held at P4: immunity11 / temp-mods7 = 18
(P5-owned, asserted exact-or-cleared per B23 P3 form; P4
adds/clears none).
"""
import filecmp
import json
import os
import re
import shutil
import struct
import sys
from collections import deque
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re)

HERE = Path(__file__).resolve().parent
BOOK24 = HERE.parent
FULL = BOOK24 / "build" / "full"
CHUNKS = book_paths(BOOK24).chunks
RULES = BOOK24 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# B24 danger map: 6 legs / 3 knots (census in docstring). Sect46
# and its clone sect243 (surrender/ evade-dash legs -> death
# terminals 229/134; live resist sibling ->116 code-ungated at
# P4) + sect116 (doomed-chain middle knot, both choices death).
# Sect80->111 factual loss-report leg is P5-owned (not coded).
DANGER_MAP = {46: [229, 134], 116: [229, 134], 243: [229, 134]}

# Live siblings per danger knot: resist leg ->116 at sects46/243
# (code-ungated at P4; itself the doomed-chain middle knot).
# Sect116 has no live sibling (all choices death).
DANGER_SIBLINGS = {46: [116], 243: [116], 116: []}

# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [134, 229]
# END-death terminals: death prose -> END (mission accomplished
# endings), 0 choices, 0 sect diverts.
END_DEATH_TERMS = [42, 111, 267, 300]
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate knots whose every
# divert lands in the death set): doomed chain 46/116/243 plus
# single-exit forced knots 104/248 ->229.
DEATH_CLOSURE_EXTRA = {46, 104, 116, 243, 248}

# Forced/non-choice RNT branches (6) to death terminals plus
# single-exit forced knots (2, counted in closure extra above);
# forced branches to victory 350 x2 (skipped, unmarked).
FORCED_DEATH = [(33, 267), (104, 229), (106, 42), (178, 300),
                (248, 229), (295, 267)]
FORCED_VICTORY = [(64, 350), (325, 350)]

# Factual loss-report leg into a death terminal, P5-owned and
# NOT danger-coded at P4: sect80->111 (single-round combat
# outcome declaration; becomes forced routing at P5). Held
# ungated/unmarked at P4, asserted in the census verify below.
FACTUAL_DEATH_LEGS = {(80, 111)}

# Notice legs: none in B24 (every ungated death leg passes the
# danger test or is the P5 factual leg above).
NOTICE_MAP = {}
NOTICE_TEXT = ""

# Gated-coded choice legs into death terminals: none in B24
# (all choice legs into the death set are ungated at P4).
GATED_DEATH_HELD = set()

# Direct ->game_over choice legs: none exist in B24 (census 0).
DIRECT_GAMEOVER_CHOICES = []

# All-choice-to-death knots at P4 (stage-local, pinned): sect116
# only (doomed-chain middle knot; both choices -> death set).
ALL_DEATH_CHOICE_KNOTS = [116]

# All-choice-gated knots at P4 (stage-local): sects140/221 only
# (psychic partition pairs: KaiSurge-or-KaiScreen / neither).
ALL_GATED_KNOTS = [61, 140, 221, 289, 334]

# ---------------------------------------------------------------- bow
# Strict gate (equipmnt quiver+arrow rule; no confiscated term in
# B24 -- no confiscation mechanic exists, 0 setters asserted).
# No BOW2 gate: no two-arrow sentence in B24 (asserted via >=2
# count x0 below).
BOW_GATE = ("{b24_bow_held() == 1 and b24_has_quiver == 1 and "
            "b24_arrows >= 1}")

# Bow census (raw word-boundary scan = 34 sects; disjoint, union
# asserted). Shaft-only sects (mine/hammer/spear shafts) are FP
# outside this scan -- asserted spend/gate-free below.
BOW34 = [6, 15, 34, 35, 39, 43, 44, 55, 56, 66, 78, 95, 102, 117,
         118, 123, 132, 145, 168, 174, 201, 231, 235, 237, 238,
         242, 262, 268, 275, 291, 293, 306, 313, 322]
FIRE_SOURCE = [35, 44, 55, 168, 231]
AIM_SECTS = [56]
ERASE_TARGET = [6, 238, 242, 262, 291, 293]
ERASE_NEW = [6, 238, 242, 262, 291, 293]
SHOP_SECTS = [237]
RESTOCK_SECTS = [66]
FP_SECTS = [15, 34, 39, 43, 78, 95, 102, 117, 118, 123, 132, 145,
            174, 201, 235, 268, 275, 306, 313, 322]
# Shaft-word-only sects (mine shaft / hammer shaft / spear shafts;
# no player arrow shot -- FP outside the bow scan).
SHAFT_FP_SECTS = [5, 12, 17, 18, 47, 129, 184, 199, 245, 260, 278,
                  286, 344]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(35, 238), (44, 291), (55, 242), (168, 6), (231, 56)]

# Pre-P4 fire-leg lines (exact; all ungated at P2, held open for
# the P4 bow audit).
FIRE_OLD = {
    35: "+ [Use it (2).] **Use it (2).** -> sect238",
    44: ("+ [Return fire at the Eldenoran guardsmen.] "
         "**Return fire at the Eldenoran guardsmen.** -> sect291"),
    55: "+ [Use it.] **Use it.** -> sect242",
    168: "+ [Use it.] **Use it.** -> sect6",
    231: "+ [Use it.] **Use it.** -> sect56",
}

# GWM-Bow RNT release knots in B24: none (0 knot call sites,
# asserted below; helper stays rules-side only).
GWM_BOW_SECTS = []

# Sole inbound sets for release knots (+ aim knot sect56).
EXPECTED_INBOUND = {
    6: [168], 238: [35], 242: [55], 262: [56], 291: [44],
    293: [56], 56: [231],
}

# Release-knot exit divert per erase target (erase inserted
# before it).
ERASE_DIVERTS = {6: 49, 238: 202, 242: 88, 262: 340, 291: 145,
                 293: 175}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {35: 73, 44: 145, 55: 161, 168: 230, 231: 253}

# P2-gated discipline siblings held at fire sources (sect35 only;
# sects168/231 discipline siblings are code-open at P4 = P5 audit,
# asserted held-open below).
DISC_SIBLINGS_HELD = {
    35: [(69, "b24_has_gm(KaiAlchemy) == 1"),
         (316, "b24_has_elementalism == 1")],
}
DISC_SIBLINGS_OPEN_P5 = {168: [131, 342], 231: [113]}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 12, 2: 34, 3: 44, 4: 50, 5: 80, 6: 115, 7: 120, 8: 143,
    9: 156, 10: 178, 11: 199, 12: 214, 13: 223, 14: 228, 15: 260,
    16: 277, 17: 299, 18: 314, 19: 326, 20: 338,
}

# Insert figures: sid -> [(file, K, kind), ...] in K order; K =
# source maintext <p> count before the <figure>. 26 small
# placements / 12 distinct; sects1/102 carry two smalls each.
INSERT_MAP = {
    1: [("small2.png", 2, "small"), ("small11.png", 4, "small")],
    27: [("small6.png", 2, "small")],
    40: [("small9.png", 7, "small")],
    42: [("small8.png", 3, "small")],
    45: [("small6.png", 4, "small")],
    72: [("small6.png", 3, "small")],
    76: [("small6.png", 4, "small")],
    86: [("small6.png", 4, "small")],
    102: [("small5.png", 3, "small"), ("small12.png", 4, "small")],
    111: [("small8.png", 3, "small")],
    140: [("small7.png", 1, "small")],
    164: [("small6.png", 1, "small")],
    197: [("small3.png", 2, "small")],
    200: [("small4.png", 1, "small")],
    203: [("small6.png", 4, "small")],
    210: [("small4.png", 1, "small")],
    221: [("small7.png", 1, "small")],
    231: [("small8.png", 1, "small")],
    263: [("small6.png", 2, "small")],
    267: [("small8.png", 3, "small")],
    280: [("small9.png", 6, "small")],
    300: [("small8.png", 3, "small")],
    340: [("small1.png", 1, "small")],
    350: [("small10.png", 2, "small")],
}

# illstrat secondary representatives VERIFIED against the placement
# scan: secondary sects are exactly the distinct first-occurrence
# sects of the 12 small files (href order).
ILLSTRAT_REP = {1: ["small2.png", "small11.png"], 27: ["small6.png"],
                40: ["small9.png"], 42: ["small8.png"],
                102: ["small5.png", "small12.png"],
                140: ["small7.png"], 197: ["small3.png"],
                200: ["small4.png"], 340: ["small1.png"],
                350: ["small10.png"]}

# illstrat errata: none in B24 (every secondary rep verified).
ILLSTRAT_ERRATUM = {}

# Full illstrat href list in file order (20 primary + 10 secondary).
ILLSTRAT_SECTS = [12, 34, 44, 50, 80, 115, 120, 143, 156, 178,
                  199, 214, 223, 228, 260, 277, 299, 314, 326, 338,
                  1, 27, 40, 42, 102, 140, 197, 200, 340, 350]


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b24_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b24_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow/Quiver/Arrows). Arrows: {b24_arrows}.**\n"
            + "}\n")


# Sect66 restock insert anchor (entry effect before the first
# choice; rack-of-arrows parenthetical, quiver-cap refill).
OLD_66 = ("+ [Investigate where these stairs lead.] "
          "**Investigate where these stairs lead.** -> sect140")
NEW_66 = ("// P4: Arrow replenish (rack bundles; refill Quiver to "
          "print cap 6, guarded)\n"
          "{ b24_has_quiver == 1 and b24_arrows < 6:\n"
          "    ~ b24_arrows = 6\n"
          "    **Replenished Arrows. Arrows: {b24_arrows}.**\n"
          "}\n"
          + OLD_66)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess a Bow + wish to use/return-fire) ->
    # strict gate + Fire your Bow. label. All 5 gated from ungated
    # (P2 held every Bow leg open for the P4 audit). No BOW2 gate
    # (no two-arrow dest in B24).
    fire_notes = {
        35: ("gated from ungated possession leg to held+quiver+"
             "arrow; neither fallback sect73 open; discipline "
             "legs sects69/316 P2-gated held"),
        44: ("gated from ungated return-fire leg to held+quiver+"
             "arrow; evade sibling sect145 open (narrative)"),
        55: ("gated from ungated possession leg to held+quiver+"
             "arrow; complement sect161 open"),
        168: ("gated from ungated possession leg to held+quiver+"
              "arrow; complement sect230 open; discipline legs "
              "sects131/342 code-open at P4 (P5 audit)"),
        231: ("gated from ungated possession leg to held+quiver+"
              "arrow; aim knot sect56 (choices ungated, spends at "
              "release dests sects262/293); complement sect253 "
              "open; KaiAlchemy leg sect113 code-open (P5 audit)"),
    }
    for sid, tgt in FIRE_LEGS:
        new = ("// P4: Bow strict held+quiver+arrow (%s)\n"
               % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (BOW_GATE, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
    # Entry erases at the release knots (before their diverts).
    # One arrow per narrative shot; B24 has no spend-2 knot.
    # Sect56 aim knot carries no spend (paid at sects262/293).
    erase_notes = {
        6: "sole 168 fire inbound; single-shot narrative",
        238: "sole 35 fire inbound; single-shot narrative",
        242: "sole 55 fire inbound; single-shot narrative",
        262: "sole 56 aim inbound; single-shot narrative",
        291: "sole 44 fire inbound; single-shot narrative",
        293: "sole 56 aim inbound; single-shot narrative",
    }
    for sid, exit_sid in sorted(ERASE_DIVERTS.items()):
        add(sid, ("str", "-> sect%d\n" % exit_sid,
                  erase_block(sid, erase_notes[sid])
                  + "-> sect%d\n" % exit_sid))
    # Sect66 Arrow replenish (entry effect; leg kept ungated).
    add(66, ("str", OLD_66, NEW_66))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B22 shape).

    B24 DANGER_MAP = sects46/116/243 -> {229, 134} (6 legs).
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
    cfg = json.loads((BOOK24 / "book.json").read_text(encoding="utf-8"))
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

    INSERT_MAP values are per-sect placement lists (sects1/102
    carry two smalls); inserts apply in descending-K order so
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
    # Phase A: explicit bow PATCHES (fire legs + entry erases
    # + sect66 restock insert).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 24 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (sects46/116/243).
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

    death_set = set(DEATH_TERMS) | set(END_DEATH_TERMS)

    # ---- danger/notice verify ------------------------------------
    # Notice (B20 form): none coded in B24 (NOTICE_MAP empty;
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
        # what makes a leg notice, not danger) -- B24: n/a.
        pass
    # Danger legs (sects46/116/243 -> {229,134}).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b24_bow_held" in ln or "b24_has_quiver" in ln
                       or "b24_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    # Factual P5 leg held: sect80->111 ungated/unmarked, sibling
    # ->64 ungated (single-round shape becomes forced at P5).
    _ln80 = choice_line(tables.get(80, ""), 111)
    if (not _ln80 or _ln80.strip().startswith("+ {")
            or "(Danger!)" in _ln80):
        errors.append("sect80 factual leg 111 want ungated/unmarked at P4 (P5 shape)")
    _ln80s = choice_line(tables.get(80, ""), 64)
    if not _ln80s or _ln80s.strip().startswith("+ {"):
        errors.append("sect80 sibling 64 want ungated at P4")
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
            or len(_ch350) != 2
            or any("Continue" not in c for c in _ch350)):
        errors.append("sect350 victory terminal structure changed (want END + Continue paging only)")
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
        errors.append(f"gated death-leg census drift: got {sorted(got_gated_death)} want {sorted(GATED_DEATH_HELD)} (B24 census: 0 gated death legs)")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    if got_forced_victory != want_forced_victory:
        errors.append(f"forced victory-leg census drift: got {sorted(got_forced_victory)} want {sorted(want_forced_victory)}")
    # Direct ->game_over choice legs held (none in B24).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra {46,104,116,243,248} in B24).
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
    # All-choice-to-death knots pinned at P4: sect116 only
    # (doomed-chain middle knot; both choices -> death set).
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
    # All-choice-gated knots == {61,140,221,289,334} at P4 stage.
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
    expect_divs = {46: [229, 116, 134], 116: [229, 134],
                   243: [229, 116, 134], 80: [64, 111],
                   35: [238, 73], 44: [291, 145], 55: [242, 161],
                   168: [6, 230], 231: [56, 253], 56: [262, 293]}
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
    # Meal census cross-check (23 sects P2-coded, P3 prints held;
    # forced x4 incl. sects13/63/162/194 carry _forced suffix).
    for sid in (13, 37, 43, 63, 78, 95, 99, 121, 153, 162, 188, 189,
                194, 216, 220, 235, 255, 266, 275, 302, 306, 324, 333):
        if "b24_require_meal" not in tables.get(sid, ""):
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
    census = (FIRE_SOURCE + AIM_SECTS + ERASE_TARGET + SHOP_SECTS
              + RESTOCK_SECTS + FP_SECTS)
    if sorted(census) != BOW34 or len(census) != len(set(census)):
        errors.append("bow census partition != raw34 (bug)")
    for sid in BOW34:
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
        for need in ("b24_bow_held() == 1", "b24_has_quiver == 1",
                     "b24_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if "b24_arrows >= 2" in ln or "b24_arrows >= 3" in ln:
            errors.append(f"sect{sid} strict gate wrongly arrows>=2/3 (->sect{tgt}; B24 has no two-arrow sentence)")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Ungated fire legs must be gone at fire targets.
    for sid, tgt in FIRE_LEGS:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b24_bow_held" in ln or "b24_has_bow" in ln
              or "b24_has_quiver" in ln or "b24_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Discipline siblings held as P2-coded at sect35; sects168/231
    # discipline siblings stay code-open at P4 (P5 audit-owned).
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
    # Aim knot sect56: sole inbound 231 (asserted above), both
    # target choices ungated, no spend here (paid at dests).
    k56 = tables.get(56, "")
    if "b24_use_arrow()" in k56:
        errors.append("sect56 aim knot spend-free want (spend at release dests)")
    for tgt in (262, 293):
        ln = choice_line(k56, tgt)
        if not ln or ln.strip().startswith("+ {"):
            errors.append(f"sect56 aim leg {tgt} want ungated at P4")
    # No >=2 / >=3 firing gates or spend-2 blocks anywhere in B24
    # (no two-arrow sentence; BOW2 deliberately not applied).
    n2 = sum(k.count("b24_arrows >= 2") for k in tables.values())
    n3 = sum(k.count("b24_arrows >= 3") for k in tables.values())
    if n2 != 0:
        errors.append(f"bow arrows>=2 want x0 in B24 (no two-arrow sentence), got x{n2}")
    if n3 != 0:
        errors.append(f"bow arrows>=3 want x0, got x{n3}")
    if any("~ b24_arrows = b24_arrows - 2" in k for k in tables.values()):
        errors.append("bow spend-2 decrement want x0 in B24 (no two-arrow narrative)")
    # Spend-1 targets (new): exactly 1 call each, loud prints,
    # temp name; global call-site census exactly the 6 targets.
    for sid in ERASE_NEW:
        k = tables.get(sid, "")
        if k.count("b24_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow/Quiver/Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    got_spend_sites = {sid: k.count("b24_use_arrow()")
                       for sid, k in tables.items() if "b24_use_arrow()" in k}
    if got_spend_sites != {sid: 1 for sid in ERASE_NEW}:
        errors.append(f"arrow spend call sites want exactly {sorted(ERASE_NEW)} x1, got {sorted(got_spend_sites.items())}")
    # Erase positions: before the release-knot divert.
    for sid, exit_sid in sorted(ERASE_DIVERTS.items()):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find("-> sect%d" % exit_sid)):
            errors.append(f"sect{sid} arrow erase not before divert ->{exit_sid}")
    # Sect66 Arrow replenish held: guarded refill to cap 6 x1,
    # loud print, choices ungated.
    k66 = tables.get(66, "")
    if (k66.count("~ b24_arrows = 6") != 1
            or "{ b24_has_quiver == 1 and b24_arrows < 6:" not in k66
            or "Replenished Arrows. Arrows:" not in k66):
        errors.append("sect66 replenish want guarded refill-to-6 x1 loud (P4)")
    for tgt in (140, 183):
        ln = choice_line(k66, tgt)
        if not ln or ln.strip().startswith("+ {"):
            errors.append(f"sect66 navigation leg {tgt} want ungated at P4")
    # Shaft-word FP sects spend/gate-free (mine/hammer/spear shafts).
    for sid in SHAFT_FP_SECTS:
        kk = tables.get(sid, "")
        if "b24_use_arrow()" in kk or "b24_bow_held" in kk:
            errors.append(f"sect{sid} shaft-FP knot bow-altered (want untouched)")
    # Exactly 0 GWM-Bow RNT sects in B24 (no bow sentence carries a
    # GWM mod; helper + picker parity asserted rules-side below).
    n_gwm_knots = sum(k.count("b24_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 0:
        errors.append(f"GWM-Bow knot call sites want exactly 0 in B24, got {n_gwm_knots}")
    # No confiscation mechanic in B24: 0 gear-confiscation setters
    # in generated chunks (clone flags inert parity at 0; no
    # confiscated term in any fire gate asserted above).
    n_conf_set = sum(k.count("~ b24_gear_confiscated = 1")
                     for k in tables.values())
    if n_conf_set != 0:
        errors.append(f"gear-confiscation setters want x0 in B24 chunks, got x{n_conf_set}")
    # Shop sect237 held (P2): buy-Bow take + buy-Arrow records the
    # Quiver guarded x1, arrows+1 (verified at P4, no fix needed).
    k237 = tables.get(237, "")
    if "~ b24_has_bow = 1" not in k237:
        errors.append("sect237 buy-Bow take lost (P2 drift)")
    if ("~ b24_arrows = b24_arrows + 1" not in k237
            or k237.count("~ b24_has_quiver = 1") != 1
            or k237.count("{ b24_has_quiver == 0:") != 1):
        errors.append("sect237 arrow-buy Quiver grant want guarded x1 + arrows+1 (P2, verified P4)")
    # Silver Bow inert parity + wizard sync (rules-side, P2/P3;
    # verified here, no rules change). Both New and Veteran
    # builders grant bow state, hence the x2 picker/quiver counts.
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b24_bow_held() ===")
    hb_end = rules.find("=== function b24_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b24_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b24_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b24_has_bow + b24_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b24_has_silver_bow = 0") != 1:
        errors.append("rules.ink b24_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("~ b24_has_silver_bow = 1") != 0:
        errors.append("rules.ink Silver Bow grants want 0 (inert parity, neither wizard path)")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 (New+Veteran GWM pickers, P3)")
    if rules.count("~ b24_arrows = 6") != 2 or rules.count("~ b24_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (New kit + Veteran quiver, P3)")
    if rules.count("function b24_gwm_bow") != 1:
        errors.append("rules.ink b24_gwm_bow helper want x1 (0 knot call sites in B24)")
    if rules.count("~ b24_bow_confiscated = 1") != 0:
        errors.append("rules.ink b24_bow_confiscated setter want 0 (inert clone VAR in B24; no confiscation mechanic)")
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
    # Label audit for touched bow/notice sids (<=85, no sect
    # numbers, distinct).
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
    if total_census != 46:
        errors.append(f"source census total want 46 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B24 census), got {sectpng}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + [1, 27, 40, 42, 102, 140, 197, 200, 340, 350])
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
    if ILLSTRAT_SECTS != want_illstrat:
        errors.append("ILLSTRAT_SECTS constant drift vs primary+secondary claim list (bug)")
    # Verified secondary reps: each listed sect holds a real
    # placement of its claimed file(s), and the secondary sect
    # set equals the distinct first-occurrence sect set of the
    # 12 small files (no erratum in B24).
    _ins_k = {(sid, fn): k for sid, fn, k, _kind in INSERT_FLAT}
    for sid, fns in sorted(ILLSTRAT_REP.items()):
        for fn in fns:
            if (sid, _ins_k[(sid, fn)]) not in census_src.get(fn, []):
                errors.append(f"illstrat representative sect{sid}/{fn} not in source census")
    _first_sects = sorted({min(s for s, _k in v)
                           for fn, v in census_src.items()
                           if fn.startswith("small")})
    if _first_sects != [1, 27, 40, 42, 102, 140, 197, 200, 340, 350]:
        errors.append(f"small first-occurrence sects drift: got {_first_sects}")
    if ILLSTRAT_ERRATUM:
        errors.append(f"illstrat erratum want empty in B24 (no B23-style erratum), got {ILLSTRAT_ERRATUM}")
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
        errors.append(f"insert placements want 26 exact, mismatch sids={mism}: "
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
    if len(all_hits) != 46 or len(set(all_hits)) != 32:
        errors.append(f"IMAGE inventory want 46 placements/32 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    print(f"p4: media verify 46 placements intact (20 ill + 26 small inserts)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/30 sects match={illstrat_ok} (10 secondary reps verified, no erratum)")
    print(f"p4: bow census34 fire-source={len(FIRE_SOURCE)} "
          f"aim={len(AIM_SECTS)} erase-target={len(ERASE_TARGET)} "
          f"shop={len(SHOP_SECTS)} restock={len(RESTOCK_SECTS)} "
          f"fp={len(FP_SECTS)} shaft-fp={len(SHAFT_FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} notice={len(NOTICE_MAP)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B23 P3 form): in-pipeline sees the P5-deferred
    # TODOs held; a rerun sees the same 18 (P4-owned categories must
    # be 0 either way; bow TODOs do not exist in B24 P3 baseline).
    _deferred = {"immunity": 11, "temp-mods": 7}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity11/temp-mods7, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
