#!/usr/bin/env python3
"""P4 danger/notice + bow-strict + media56 for Book 23 (idempotent).

One file, sectioned passes (B22 P4 method + B20 notice/small-insert
methods, re-derived for B23 numbers from B23 source + post-P3
generated graph): bow/notice explicit ops, danger suffix pass,
small media inserts, then combined fail-loud audits. Section
numbers, stat numbers and Ink code templates only. Match patterns
avoid body prose (choice lines + divert targets + markers; danger
labels are regex-captured).

Danger/notice (B22 P4 code-state method, post-P3 generated graph):
- Terminals 8 verified: 6 pure death (game_over only, 0 choices,
  0 sect diverts) [36,147,225,319,339,343] + sect162 paged death
  (game_over + P2 Continue paging only, 0 sect diverts) + sect350
  victory (-> END only).
- Danger 0 legs coded at P4: the only ungated choice leg into a
  death terminal, sect118->162, fails the danger live-siblings-
  ungated test (its sole live sibling sect83 is gated by the single
  Sadanzo Scroll possession at P2) and passes the B20 notice
  single-gated-sibling test -> notice, not danger (below). The
  other choice leg into a death terminal, sect55->36, is P2-gated
  (Stone Dagger possession) and held gated. Danger lock {} held.
- Notice 1 coded (B20 sect239 pattern): sect118->162 (ungated
  do-not-possess leg to the paged-death terminal; sole live sibling
  ->83 gated by single Scroll possession) -> entry warning print,
  leg kept ungated/unmarked, notice_texts {118: warning substring}
  locked in qa_config. 0 diverts changed.
- Closure (full-graph scan): the 7 death terminals (6 pure +
  paged 162) only, extra 0. 0 all-choice-to-death knots, 0
  self-loop/2-cycle traps into the death set. All-choice-gated
  knots {266} at P4 (two gold>=8 legs, P2-coded exhaustive pair;
  stage-local census).
- Skips: gated-coded choice legs -> death x1 held (55/36) +
  forced non-choice RNT branches to death x5 (40/343, 114/339,
  204/319, 289/147, 326/225) + forced branches to victory 350 x2
  (148/350, 270/350). Direct ->game_over choice legs 0.

Media (B22 P4 insert method, B23 census; source placement scan
AUTHORITATIVE):
- 56 maintext <figure> placements = 20 large illN + 36 small + 0
  sect-png specials; 32 distinct inline PNGs (20 ill + small1-12).
  Large ills already via draft, verified 1:1 fail-loud (ill1-20 ->
  sect 10/34/46/60/83/90/100/139/148/165/177/203/220/254/256/282/
  295/300/310/342; placement + PNG present + source byte-identity
  20/20; calibration source-K == Ink prose-before-IMAGE 20/20).
- Small: 36 placements/12 unique (small3 x8, small5 x7, small1 x6,
  small7 x5, small2/small11 x2, small4/small6/small8/small9/
  small10/small12 x1; all small1-12 present) inserted at figure
  position (para-count K == source maintext <p>-before-<figure>)
  + PNG copy to build/full; exact sect/file/K list is INSERT_MAP
  below. Source PNG inventory 72 files; frontmatter PNGs (equipmnt/
  ac/discipline icons etc.) have 0 sect placements -> display-only,
  NOT copied and NOT packed (no IMAGE warrant).
- illstrat.htm: Primary 20 sect hrefs = large sects in ill order
  (exact); Secondary 12 sect hrefs in href order [9,12,18,45,46,
  54,84,100,104,125,270,327] claim one representative per distinct
  small file. 11/12 verified against the placement scan (9/small11,
  12/small5, 18/small1, 45/small3, 46/small12, 54/small7, 84/small9,
  100/small4, 104/small6, 270/small10, 327/small8). KNOWN ERRATUM:
  the 125/small2 claim fails -- sect125 has no <img> at all; actual
  small2 placements are sects159/171. Placement scan wins; the
  erratum is asserted fail-loud below (32 hrefs = 32 distinct
  claimed images, 11 reps real + 1 erratum at sect125).
- Cover: draft EPUB cover.jpg -> cover-fit 480x800 in build/full
  (no change at P4); packaging is NOT pipeline (shared
  package_media --check only, at P4 as in B22; with-media build
  deferred to P6).

Bow (B22 P4 method re-derived for B23 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 40 sects
  maintext == full-text (diff 0), disjoint partition asserted:
  FIRE_SOURCE 5 [12,53,88,157,249] (possess-Bow legs ->135/102/
  345/286/278) + ERASE_TARGET 5 [102,135,278,286,345] (release
  knots narrating the player's single loosed arrow; inbound
  102[53] 135[12] 278[249] 286[157] 345[88]) + SHOP 1 [166]
  (Arrow 4 Lune each / Bow 32 Lune buys, P2-coded, held) +
  CONFISC_RETURN 4 [39,150,211,324] (equipment-restore lists
  Bow/6 Arrows at 39/150/211 and Bow/3 Arrows at 324, P2-coded
  _cell gains held) + FP 25 [15,16,33,36,51,79,94,104,106,119,
  120,170,172,184,190,199,208,224,253,255,312,313,316,327,342]
  (enemy bows/arrows, incoming shafts/arrows, ship-bow prose,
  bow-as-verb NB sects104/170/184/327, NPC fletching sect120 /
  put-down-your-bow sect253 narrative; no shot fired).
  Shaft words occur only inside the fire/release/FP sects above
  (sects33/102/135/224/255/278/286/345), no shaft-only sect.
- Pure fire legs gated strict x5, generic labels relabelled
  [Fire your Bow.] x5, 0 diverts changed: gate {b23_bow_held() == 1
  and b23_has_quiver == 1 and b23_arrows >= 1} x5 (equipmnt rule
  "must possess a Quiver and at least one Arrow; each use erases
  an Arrow"). Sects12/53/88/157 upgraded from their P2
  possession-only {b23_bow_held() == 1} gates; sect249 (return-fire
  leg) gated from ungated. >=2 forms x0 and >=3 forms x0: B23 has
  NO two-arrow sentence (full-source scan), so no BOW2 gate (B22
  R1 sect140 precedent deliberately not applied -- no dest looses
  two arrows). No confiscated term (B23 delta, B22 form): B23
  confiscation is the P2 flag-only asterisk model
  (b23_gear_confiscated; bow VARs never deleted there, items stay
  recorded) and a gate-blind graph BFS over the post-P4 graph
  proves no fire source or release knot is reachable while the
  flag is set (recoveries sects39/131/150/211/324 intervene) --
  asserted below. Open fallbacks kept ungated at all fire sources
  (12->314, 53->301, 88->18, 157->137, 249->133 evade leg, P5-owned
  pricing). Discipline siblings held as P2-coded (gated: sect12
  KaiAlchemy97/MagiMagic205, sect53 KaiAlchemy210/MagiMagic28,
  sect88 KaiAlchemy242/MagiMagic138/Elementalism291, sect157
  KaiAlchemy191/MagiMagic305; non-TODO audit is P5-owned).
- Entry erases 0-safe loud b23_use_arrow ("Fired 1 Arrow.
  Arrows: {n}."; blocked else-print "Arrow not fired...") x5 at
  the release knots (sect102 before its RNT roll, sects135/278/
  286/345 before their diverts ->250/80/207/180). No spend-2
  target exists in B23 (no two-arrow narrative). GWM-Bow knot
  call sites 0 in B23 (no sect combines a bow sentence with a
  Grand Weaponmastery RNT mod; the b23_gwm_bow helper + x2
  picker labels stay rules-side inert parity, asserted below).
  Silver Bow inert parity (0 grants in rules; VAR x1; bow_held
  silver term present; weapons formula x2; [Bow (RNT +5)] x2;
  quiver+arrows=6 wizard grants paired x2). Shop sect166 arrow
  buy records the Quiver guarded (P2-verified at P4: guarded
  grant x1 + arrows+1), so the equipmnt quiver term never
  refuses a bow+arrows shooter who bought arrows.

Idempotent: bow/notice explicit ops skip knots containing
`// P4:`; danger pass skips legs already carrying (Danger!);
media insert pass skips knots containing the IMAGE line. Fails
loudly (exit 1) if any expected pattern is missing or any census
drifts. Stage-local note (B19/B20/B21/B22 semantics): the
danger/all-gated censuses describe the P4-stage code state
(pre-P5 gates); rerun at the P4 stage. TODO held at P4:
immunity7 / temp-mods12 = 19 (P5-owned, asserted exact-or-cleared
per B22/B23 P3 form; P4 adds/clears none).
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
BOOK23 = HERE.parent
FULL = BOOK23 / "build" / "full"
CHUNKS = book_paths(BOOK23).chunks
RULES = BOOK23 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# B23 danger map: EMPTY at P4 (census above). The sole ungated
# choice leg into a death terminal (118->162) is coded as notice
# (single-gated sibling), not danger; the gated leg 55->36 is
# P2-held. danger_choices {} in qa_config is the locked set.
DANGER_MAP = {}

# Live siblings per danger knot: none (no danger legs coded).
DANGER_SIBLINGS = {}

# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [36, 147, 225, 319, 339, 343]
# Paged death terminals: sect162 (game_over + Continue paging only).
PAGED_DEATH_TERMS = [162]
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate): none in B23.
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice RNT branches (5) to death terminals (skipped,
# unmarked); forced branches to victory 350 x2 (skipped, unmarked).
FORCED_DEATH = [(40, 343), (114, 339), (204, 319), (289, 147),
                (326, 225)]
FORCED_VICTORY = [(148, 350), (270, 350)]

# Notice leg: sect118->162 (ungated do-not-possess leg; sole live
# sibling ->83 gated by single Sadanzo Scroll possession, P2).
NOTICE_MAP = {118: 162}
NOTICE_TEXT = "without the Sadanzo Scroll"

# Gated-coded choice legs into death terminals, P2-held at P4:
# sect55 Stone Dagger possession gate ->36 (do-not sibling ->247
# open). Exactly this set is asserted in the census verify below.
GATED_DEATH_HELD = {(55, 36)}

# Direct ->game_over choice legs: none exist in B23 (census 0).
DIRECT_GAMEOVER_CHOICES = []

# All-choice-gated knots at P4 (stage-local): sect266 only (both
# legs gated gold>=8, P2-coded exhaustive pair).
ALL_GATED_KNOTS = [32, 266]  # R1: sect32 farm32 tunnel added -- its 4 choices partition all states (pay-8 / give-weapon / give-pack / complement free leg gold<8+weaponless+packless), so one is always visible; sect266 as before

# ---------------------------------------------------------------- bow
# Strict gate (equipmnt quiver+arrow rule; no confiscated term in
# B23 -- see docstring BFS note). No BOW2 gate: no two-arrow
# sentence exists in B23 (asserted via >=2 count x0 below).
BOW_GATE = ("{b23_bow_held() == 1 and b23_has_quiver == 1 and "
            "b23_arrows >= 1}")

# Bow census (raw word-boundary scan = 40 sects; disjoint, union
# asserted).
BOW40 = [12, 15, 16, 33, 36, 39, 51, 53, 79, 88, 94, 102, 104, 106,
         119, 120, 135, 150, 157, 166, 170, 172, 184, 190, 199, 208,
         211, 224, 249, 253, 255, 278, 286, 312, 313, 316, 324, 327,
         342, 345]
FIRE_SOURCE = [12, 53, 88, 157, 249]
ERASE_TARGET = [102, 135, 278, 286, 345]
ERASE_NEW = [102, 135, 278, 286, 345]
SHOP_SECTS = [166]
CONFISC_SECTS = [39, 150, 211, 324]
FP_SECTS = [15, 16, 33, 36, 51, 79, 94, 104, 106, 119, 120, 170, 172,
            184, 190, 199, 208, 224, 253, 255, 312, 313, 316, 327, 342]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(12, 135), (53, 102), (88, 345), (157, 286), (249, 278)]

# Pre-P4 fire-leg lines (exact; sects12/53/88/157 carry the P2
# possession-only gate, sect249 is ungated return-fire).
FIRE_OLD = {
    12: ("+ {b23_bow_held() == 1} [Use it (3).] **Use it (3).** "
         "-> sect135"),
    53: "+ {b23_bow_held() == 1} [Use it.] **Use it.** -> sect102",
    88: "+ {b23_bow_held() == 1} [Use it.] **Use it.** -> sect345",
    157: ("+ {b23_bow_held() == 1} [Use it (3).] **Use it (3).** "
          "-> sect286"),
    249: ("+ [Return fire at these hunters.] "
          "**Return fire at these hunters.** -> sect278"),
}

# GWM-Bow RNT release knots in B23: none (0 knot call sites,
# asserted below; helper stays rules-side only).
GWM_BOW_SECTS = []

# Sole inbound sets for release knots.
EXPECTED_INBOUND = {
    102: [53], 135: [12], 278: [249], 286: [157], 345: [88],
}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {12: 314, 53: 301, 88: 18, 157: 137, 249: 133}

# P2-gated discipline siblings held at fire sources (P5 audit):
# sid -> [(target, gate token)].
DISC_SIBLINGS_HELD = {
    12: [(97, "b23_has_gm(KaiAlchemy) == 1"),
         (205, "b23_has_gm(MagiMagic) == 1")],
    53: [(210, "b23_has_gm(KaiAlchemy) == 1"),
         (28, "b23_has_gm(MagiMagic) == 1")],
    88: [(242, "b23_has_gm(KaiAlchemy) == 1"),
         (138, "b23_has_gm(MagiMagic) == 1"),
         (291, "b23_has_elementalism == 1")],
    157: [(191, "b23_has_gm(KaiAlchemy) == 1"),
          (305, "b23_has_gm(MagiMagic) == 1")],
}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 10, 2: 34, 3: 46, 4: 60, 5: 83, 6: 90, 7: 100, 8: 139,
    9: 148, 10: 165, 11: 177, 12: 203, 13: 220, 14: 254, 15: 256,
    16: 282, 17: 295, 18: 300, 19: 310, 20: 342,
}

# Insert figures: sid -> (file, K, kind); K = source maintext <p>
# count before the <figure>. 36 small placements / 12 distinct.
INSERT_MAP = {
    9: ("small11.png", 2, "small"),
    12: ("small5.png", 6, "small"),
    13: ("small5.png", 1, "small"),
    18: ("small1.png", 1, "small"),
    45: ("small3.png", 2, "small"),
    46: ("small12.png", 1, "small"),
    54: ("small7.png", 2, "small"),
    71: ("small7.png", 1, "small"),
    82: ("small3.png", 2, "small"),
    84: ("small9.png", 1, "small"),
    88: ("small1.png", 1, "small"),
    93: ("small11.png", 1, "small"),
    94: ("small7.png", 1, "small"),
    100: ("small4.png", 3, "small"),
    104: ("small6.png", 1, "small"),
    110: ("small5.png", 1, "small"),
    115: ("small3.png", 2, "small"),
    130: ("small5.png", 2, "small"),
    132: ("small3.png", 5, "small"),
    138: ("small1.png", 1, "small"),
    159: ("small2.png", 2, "small"),
    160: ("small3.png", 2, "small"),
    162: ("small5.png", 3, "small"),
    171: ("small2.png", 4, "small"),
    213: ("small7.png", 1, "small"),
    219: ("small5.png", 1, "small"),
    242: ("small1.png", 1, "small"),
    248: ("small3.png", 2, "small"),
    270: ("small10.png", 1, "small"),
    291: ("small1.png", 1, "small"),
    304: ("small3.png", 2, "small"),
    325: ("small3.png", 4, "small"),
    327: ("small8.png", 1, "small"),
    333: ("small5.png", 1, "small"),
    340: ("small7.png", 1, "small"),
    345: ("small1.png", 1, "small"),
}

# illstrat secondary representatives VERIFIED against the placement
# scan (11 of 12 claimed; href order).
ILLSTRAT_REP = {9: "small11.png", 12: "small5.png", 18: "small1.png",
                45: "small3.png", 46: "small12.png", 54: "small7.png",
                84: "small9.png", 100: "small4.png",
                104: "small6.png", 270: "small10.png",
                327: "small8.png"}

# illstrat erratum: sect125 claimed as the small2 representative but
# sect125 has no figure placement at all (actual small2 placements
# sects159/171). Placement scan wins; asserted fail-loud below.
ILLSTRAT_ERRATUM = {125: "small2.png"}

# Full illstrat href list in file order (20 primary + 12 secondary
# claims incl. the sect125 erratum).
ILLSTRAT_SECTS = [10, 34, 46, 60, 83, 90, 100, 139, 148, 165, 177,
                  203, 220, 254, 256, 282, 295, 300, 310, 342,
                  9, 12, 18, 45, 46, 54, 84, 100, 104, 125, 270, 327]


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b23_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b23_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow/Quiver/Arrows). Arrows: {b23_arrows}.**\n"
            + "}\n")


# P2 RNT anchor line at the sect102 release knot (erase inserted
# before it, i.e. before the roll; asserted retained post-P4).
P2_ANCHOR_102 = "// P2: RNT band coded (GH+1)\n"

# Notice insert anchor at sect118 (entry warning before the gated
# sibling; 0 diverts changed).
OLD_118 = ("+ {b23_has_scroll == 1} [Sadanzo's Scroll.] "
           "**Sadanzo's Scroll.** -> sect83")
NEW_118 = ("// P4: entry notice (Sadanzo Scroll required, 0 divert)\n"
           "**Warning: without the Sadanzo Scroll you die.**\n"
           + OLD_118)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess a Bow + wish to use/return-fire) ->
    # strict gate + Fire your Bow. label. Sects12/53/88/157
    # upgraded from the P2 possession-only gate; sect249 gated
    # from ungated. No BOW2 gate (no two-arrow dest in B23).
    fire_notes = {
        12: ("upgraded from P2 possession-only bow_held gate to "
             "held+quiver+arrow; fallback sect314 open; skill "
             "legs sects97/205 P2-gated held"),
        53: ("upgraded from P2 possession-only bow_held gate to "
             "held+quiver+arrow; fallback sect301 open; skill "
             "legs sects210/28 P2-gated held"),
        88: ("upgraded from P2 possession-only bow_held gate to "
             "held+quiver+arrow; fallback sect18 open; skill "
             "legs sects242/138/291 P2-gated held"),
        157: ("upgraded from P2 possession-only bow_held gate to "
              "held+quiver+arrow; fallback sect137 open; skill "
              "legs sects191/305 P2-gated held"),
        249: ("gated from ungated return-fire leg to "
              "held+quiver+arrow; evade sibling sect133 open "
              "(P5 pricing)"),
    }
    for sid, tgt in FIRE_LEGS:
        new = ("// P4: Bow strict held+quiver+arrow (%s)\n"
               % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (BOW_GATE, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
    # Entry erases at the release knots (before RNT roll / divert).
    # One arrow per narrative shot; B23 has no spend-2 knot.
    add(102, ("str", P2_ANCHOR_102,
              erase_block(102, "sole 53 fire inbound; single-shot "
                               "narrative; before RNT roll")
              + P2_ANCHOR_102))
    add(135, ("str", "-> sect250\n",
              erase_block(135, "sole 12 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect250\n"))
    add(278, ("str", "-> sect80\n",
              erase_block(278, "sole 249 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect80\n"))
    add(286, ("str", "-> sect207\n",
              erase_block(286, "sole 157 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect207\n"))
    add(345, ("str", "-> sect180\n",
              erase_block(345, "sole 88 fire inbound; single-shot "
                               "narrative; before divert")
              + "-> sect180\n"))
    # Notice insert sect118 (entry warning; leg kept ungated).
    add(118, ("str", OLD_118, NEW_118))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B22 shape).

    B23 DANGER_MAP is empty at P4 (sole ungated death leg coded
    as notice instead); the pass is kept for pattern parity and
    verifies as patched=[] skipped=[].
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
    cfg = json.loads((BOOK23 / "book.json").read_text(encoding="utf-8"))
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
    # Phase A: explicit bow/notice PATCHES (fire legs + entry
    # erases + sect118 notice insert).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 23 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (empty map at P4; pass kept).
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

    # ---- danger/notice verify ------------------------------------
    # Notice (B20 form): sect118 leg ungated/unmarked, warning
    # printed, sole live sibling gated by the single Scroll item.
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
        # Sole live sibling ->83 must stay single-item gated (this
        # is what makes the leg notice, not danger).
        ln_sib = choice_line(tables.get(sid, ""), 83)
        if "b23_has_scroll == 1" not in ln_sib:
            errors.append(f"sect{sid} notice sibling 83 want single Scroll gate (P2 drift)")
    # Danger legs (empty map at P4; generic loop kept for parity).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b23_bow_held" in ln or "b23_has_quiver" in ln
                       or "b23_arrows" in ln):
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
    want_choice |= set(GATED_DEATH_HELD)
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
        errors.append(f"gated death-leg census drift: got {sorted(got_gated_death)} want {sorted(GATED_DEATH_HELD)} (P2-held sect55 Stone Dagger gate)")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    if got_forced_victory != want_forced_victory:
        errors.append(f"forced victory-leg census drift: got {sorted(got_forced_victory)} want {sorted(want_forced_victory)}")
    # Direct ->game_over choice legs held (none in B23).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra 0 in B23).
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
    # All-choice-gated knots == {32, 266} at P4 stage (B20/B21 form + R1 sect32 partition above).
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
    expect_divs = {118: [83, 162], 55: [36, 247],
                   12: [135, 314], 53: [102, 301], 88: [345, 18],
                   157: [286, 137], 249: [278, 133]}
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
    # Meal census cross-check (25 sects P2-coded, P3 prints held).
    for sid in (32, 33, 35, 45, 67, 82, 115, 121, 129, 132, 160, 172,
                174, 176, 193, 215, 220, 221, 245, 248, 255, 295, 304,
                325, 329):
        if "b23_require_meal" not in tables.get(sid, ""):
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
    census = (FIRE_SOURCE + ERASE_TARGET + SHOP_SECTS
              + CONFISC_SECTS + FP_SECTS)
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
        for need in ("b23_bow_held() == 1", "b23_has_quiver == 1",
                     "b23_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if "b23_arrows >= 2" in ln or "b23_arrows >= 3" in ln:
            errors.append(f"sect{sid} strict gate wrongly arrows>=2/3 (->sect{tgt}; B23 has no two-arrow sentence)")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Ungated/possession-only fire legs must be gone at fire targets.
    for sid, tgt in FIRE_LEGS:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b23_bow_held" in ln or "b23_has_bow" in ln
              or "b23_has_quiver" in ln or "b23_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Discipline siblings held as P2-coded at fire sources; the
    # sect249 evade sibling stays open (P5 pricing).
    for sid, sibs in sorted(DISC_SIBLINGS_HELD.items()):
        for tgt, token in sibs:
            ln = choice_line(tables.get(sid, ""), tgt)
            if token not in ln:
                errors.append(f"sect{sid} discipline sibling {tgt} want held gate '{token}' (P2 drift)")
    ln133 = choice_line(tables.get(249, ""), 133)
    if not ln133 or ln133.strip().startswith("+ {"):
        errors.append("sect249 evade leg 133 want open at P4 (P5 pricing)")
    # No >=2 / >=3 firing gates or spend-2 blocks anywhere in B23
    # (no two-arrow sentence; BOW2 deliberately not applied).
    n2 = sum(k.count("b23_arrows >= 2") for k in tables.values())
    n3 = sum(k.count("b23_arrows >= 3") for k in tables.values())
    if n2 != 0:
        errors.append(f"bow arrows>=2 want x0 in B23 (no two-arrow sentence), got x{n2}")
    if n3 != 0:
        errors.append(f"bow arrows>=3 want x0, got x{n3}")
    if any("~ b23_arrows = b23_arrows - 2" in k for k in tables.values()):
        errors.append("bow spend-2 decrement want x0 in B23 (no two-arrow narrative)")
    # Spend-1 targets (new): exactly 1 call each, loud prints,
    # temp name; global call-site census exactly the 5 targets.
    for sid in ERASE_NEW:
        k = tables.get(sid, "")
        if k.count("b23_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow/Quiver/Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    got_spend_sites = {sid: k.count("b23_use_arrow()")
                       for sid, k in tables.items() if "b23_use_arrow()" in k}
    if got_spend_sites != {sid: 1 for sid in ERASE_NEW}:
        errors.append(f"arrow spend call sites want exactly {sorted(ERASE_NEW)} x1, got {sorted(got_spend_sites.items())}")
    # Erase positions: before RNT roll / divert.
    k102 = tables.get(102, "")
    if not (0 <= k102.find("fired102 =") < k102.find("~ temp roll102 = roll_rnt()")):
        errors.append("sect102 arrow erase not before RNT roll")
    if P2_ANCHOR_102.strip() not in k102:
        errors.append("sect102 P2 anchor line missing (p2 idempotence anchor)")
    for sid, marker in ((135, "-> sect250"), (278, "-> sect80"),
                        (286, "-> sect207"), (345, "-> sect180")):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find(marker)):
            errors.append(f"sect{sid} arrow erase not before divert {marker}")
    # Exactly 0 GWM-Bow RNT sects in B23 (no bow sentence carries a
    # GWM mod; helper + picker parity asserted rules-side below).
    n_gwm_knots = sum(k.count("b23_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 0:
        errors.append(f"GWM-Bow knot call sites want exactly 0 in B23, got {n_gwm_knots}")
    # Confiscation held (P2 flag model; bow VARs never deleted by
    # the flag, recoveries clear it). Gate-blind BFS: no fire
    # source / release knot reachable while the flag is set.
    CONF_SET = (130, 247, 36, 162)
    CONF_CLEAR = (39, 131, 150, 211, 324)
    for sid in CONF_SET:
        if tables.get(sid, "").count("~ b23_gear_confiscated = 1") != 1:
            errors.append(f"sect{sid} gear-confiscation set want x1 (P2 drift)")
    for sid in CONF_CLEAR:
        if tables.get(sid, "").count("~ b23_gear_confiscated = 0") != 1:
            errors.append(f"sect{sid} gear-confiscation return want x1 (P2 drift)")
    _seen = {(1, 0)}
    _q = deque([(1, 0)])
    _flagged_fire = set()
    while _q:
        _sid, _flag = _q.popleft()
        if _flag and _sid in (FIRE_SOURCE + ERASE_TARGET):
            _flagged_fire.add(_sid)
        _k = tables.get(_sid, "")
        _nf = _flag
        if "~ b23_gear_confiscated = 1" in _k:
            _nf = 1
        if "~ b23_gear_confiscated = 0" in _k:
            _nf = 0
        for _t in _sect_divs(_k):
            if (_t, _nf) not in _seen:
                _seen.add((_t, _nf))
                _q.append((_t, _nf))
    if _flagged_fire:
        errors.append(f"fire/release knots reachable while gear_confiscated (want none; no-confiscated-term proof): {sorted(_flagged_fire)}")
    # Confiscation-return cell gains held (P2 _cell form): guarded
    # Bow/Quiver takes + arrows +6 (sects39/150/211) / +3 (sect324).
    for sid in (39, 150, 211):
        kk = tables.get(sid, "")
        if ("{ b23_has_bow == 0 and b23_weapons_total() < 2:" not in kk
                or "~ b23_arrows = b23_arrows + 6" not in kk
                or "{ b23_has_quiver == 0:" not in kk):
            errors.append(f"sect{sid} cell Bow/6-Arrows gain lost (P2 drift)")
    kk324 = tables.get(324, "")
    if ("{ b23_has_bow == 0 and b23_weapons_total() < 2:" not in kk324
            or "~ b23_arrows = b23_arrows + 3" not in kk324
            or "{ b23_has_quiver == 0:" not in kk324):
        errors.append("sect324 cell Bow/3-Arrows gain lost (P2 drift)")
    # Shop sect166 held (P2): buy-Bow take + buy-Arrow records the
    # Quiver guarded x1, arrows+1 (verified at P4, no fix needed).
    k166 = tables.get(166, "")
    if "~ b23_has_bow = 1" not in k166:
        errors.append("sect166 buy-Bow take lost (P2 drift)")
    if ("~ b23_arrows = b23_arrows + 1" not in k166
            or k166.count("~ b23_has_quiver = 1") != 1
            or k166.count("{ b23_has_quiver == 0:") != 1):
        errors.append("sect166 arrow-buy Quiver grant want guarded x1 + arrows+1 (P2, verified P4)")
    # Silver Bow inert parity + wizard sync (rules-side, P2/P3;
    # verified here, no rules change). Both New and Veteran
    # builders grant bow state, hence the x2 picker/quiver counts.
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b23_bow_held() ===")
    hb_end = rules.find("=== function b23_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b23_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b23_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b23_has_bow + b23_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b23_has_silver_bow = 0") != 1:
        errors.append("rules.ink b23_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("~ b23_has_silver_bow = 1") != 0:
        errors.append("rules.ink Silver Bow grants want 0 (inert parity, neither wizard path)")
    if rules.count("[Bow (RNT +5)]") != 2:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x2 (New+Veteran GWM pickers, P3)")
    if rules.count("~ b23_arrows = 6") != 2 or rules.count("~ b23_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (New kit + Veteran quiver, P3)")
    if rules.count("function b23_gwm_bow") != 1:
        errors.append("rules.ink b23_gwm_bow helper want x1 (0 knot call sites in B23)")
    if rules.count("~ b23_bow_confiscated = 1") != 0:
        errors.append("rules.ink b23_bow_confiscated setter want 0 (inert clone VAR in B23; flag model is gear)")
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
    if total_census != 56:
        errors.append(f"source census total want 56 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B23 census), got {sectpng}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + [9, 12, 18, 45, 46, 54, 84, 100, 104, 125, 270, 327])
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
    if ILLSTRAT_SECTS != want_illstrat:
        errors.append("ILLSTRAT_SECTS constant drift vs primary+secondary claim list (bug)")
    # Verified secondary reps (11) must each be a real placement;
    # the one erratum rep (sect125/small2) must NOT be.
    for sid, fn in sorted(ILLSTRAT_REP.items()):
        if (sid, INSERT_MAP[sid][1]) not in census_src.get(fn, []):
            errors.append(f"illstrat representative sect{sid}/{fn} not in source census")
    for sid, fn in sorted(ILLSTRAT_ERRATUM.items()):
        if source_figure_k(src_dir, sid, fn) is not None:
            errors.append(f"illstrat erratum sect{sid}/{fn} now placed in source (re-derive P4 erratum)")
        if any(s == sid for _fn, v in census_src.items() for s, _k in v):
            errors.append(f"illstrat erratum sect{sid} now has a figure placement (re-derive P4 erratum)")
    if census_src.get("small2.png") != [(159, 2), (171, 4)]:
        errors.append(f"small2 actual placements want [(159,2),(171,4)] (sect125 erratum), got {census_src.get('small2.png')}")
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
        errors.append(f"insert placements want 36 exact, mismatch sids={mism}: "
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
    if len(all_hits) != 56 or len(set(all_hits)) != 32:
        errors.append(f"IMAGE inventory want 56 placements/32 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    print(f"p4: bow/notice explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p4: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    print(f"p4: media insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/12")
    print(f"p4: media verify 56 placements intact (20 ill + 36 small inserts)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/32 sects match={illstrat_ok} (11 reps verified + sect125/small2 erratum)")
    print(f"p4: bow census40 fire-source={len(FIRE_SOURCE)} "
          f"erase-target={len(ERASE_TARGET)} shop={len(SHOP_SECTS)} "
          f"confisc-return={len(CONFISC_SECTS)} fp={len(FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} notice={len(NOTICE_MAP)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B23 P3 form): in-pipeline sees the P5-deferred
    # TODOs held; a rerun sees the same 19 (P4-owned categories must
    # be 0 either way; bow TODOs do not exist in B23 P3 baseline).
    _deferred = {"immunity": 7, "temp-mods": 12}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity7/temp-mods12, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
