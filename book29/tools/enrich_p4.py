#!/usr/bin/env python3
"""P4 danger/notice + bow-strict + media for Book 29 (idempotent).

One file, sectioned passes (B28 P4 method, re-derived for B29
numbers from B29 source + post-P3 generated graph): rules bow
helpers, bow explicit ops (fire-leg strict gates + loud arrow
spends), danger suffix pass, media audits, then combined
fail-loud audits. Section numbers, stat numbers and Ink code
templates only.

Danger/notice (post-P3 generated graph, census below):
- Terminals [253, 350] both route -> END x1 each, 0 sect diverts
  x2, -> game_over terms x0 bookwide (deadend-class paras x0 in
  source). Death-terminal set is therefore EMPTY at P4:
  DEATH_TERMS [] / closure {} / direct ->game_over choice legs x0.
- Terminal forms (routing + word counts only): sect253 =
  alternate-ending form (121 words, -> END x1, choice lines x0,
  sole inbound choice leg 35->253 open with gated sibling
  35->84; NOT a game_over death terminal, so no danger suffix
  and no notice print is coded); sect350 = victory form
  (1098 words, -> END x1, sect diverts x0; sole inbound is the
  forced branch 107->350, choice legs into 350 x0).
- DANGER_MAP {} and NOTICE_MAP {} are the census result (locked
  danger_choices {} / notice_texts {} in qa_config). Forced
  legs: ->253 x0, ->350 x1 (107). All-choice-to-death knots []
  at P4. All-choice-gated knots [91, 120, 189, 211, 228, 290,
  333] at P4 (stage-local census; P5 dual-stage amendment is
  P5-owned, B27/B28 precedent).

Media (source placement scan AUTHORITATIVE):
- Sect maintext <figure> placements x0 (maintext <img> x0;
  header imgs x2 per sect file sit pre-maintext). Large illN
  placements x0 (ill*.png source files x0, asserted); small
  placements x0 (small*.png source files x0); sect-png specials
  x0. INSERT_MAP {} exact; IMAGE occ x0 / distinct x0 locked.
- Source PNG inventory x30 in source_subdir: frontmatter icon
  figures discplnz.htm x17 + equipmnt.htm x10 (display-only,
  NOT copied, NOT packed), header logos x2
  (lonewolf.png/palogo.png), map.png x1 file with in-file refs
  x0 (map.htm figures x0; map v1 exclusion recorded, NOT
  copied). action.htm figures x0 (header imgs x2 only).
  illstrat.htm absent (support-file listing; secondary errata
  audit N/A, asserted fail-loud). Draft emits IMAGE lines x0
  at P4 stage, so no insert/copy pass acts; PNG copy to
  build/full is packaging (P6). Cover: draft cover.jpg
  480x800 in build/full (verified, no change at P4); packaging
  is NOT pipeline (P6).

Bow (B28 P4 method re-derived for B29 numbers; equipmnt rule
censused in _check_source below: Quiver + at least one Arrow
required, 1 Arrow erased per Bow use):
- Raw word-boundary bow/bows/arrow/arrows/quiver scan: 79
  sects maintext. Disjoint partition asserted: FIRE_SOURCE 12
  [56,84,99,103,104,139,153,165,177,182,250,263] (possess-Bow
  choice legs ->115/333/189/211/83/159/74/91/328/333/18/301,
  the P2-debt open legs x12, each verified a genuine
  fire-the-Bow choice leg) + DRAW 2 [91,189] (aim/RNT-select
  knots; loose narrated downstream at 134/331 resp. 121/198,
  spend paid there, x0 here) + ERASE1_RNT 5 [18,159,211,234,
  333] (shot at knot + RNT band, spend before the roll; sect
  234 second-shot knot downstream of 159) + ERASE1_GENERIC 6
  [74,115,134,198,301,331] (let-loose/fire narrated at knot,
  spend at knot) + COMBAT_ONSET_DEFERRED 3 [83,121,328]
  (release narrated inside labelled combat sects, all
  temp-mods P5 sects -- spend coded by P5 at the combat knots
  with source amounts 83:x2 / 328:x2 / 121:x1, P4 handoff) +
  RESULT 10 [23,66,106,109,131,217,219,235,243,307] (shot
  outcomes, spend paid upstream) + GAIN_SHOP 5 [71,73,124,
  171,325] (P2 buy setters held) + GAIN_ARMOURY 1 [344] (P2
  take tunnel held: Bow / Quiver / arrows=12) + FP 35 [1,35,
  47,78,80,95,98,101,107,113,114,118,129,135,148,158,161,167,
  170,185,206,210,228,232,238,253,256,266,290,291,293,296,
  297,323,350] (enemy/NPC/incoming/player-absent mentions;
  sect101 loss-mention token x1 with loose x0, FP verdict).
- Pure fire legs gated strict x12 relabelled [Fire your Bow.]
  x12: gate {b29_bow_held() == 1 and b29_has_quiver == 1 and
  b29_arrows >= 1} x12 (equipmnt quiver+arrow rule). Compound
  discipline+bow fire legs x0 in B29 (all x12 legs pure at P2,
  verified; no compound gate form coded). No multi-arrow
  P4-coded shot exists (every P4 spend narrates x1 Arrow; the
  x2-Arrow prints sit only in onset sects 83/328, P5-owned),
  so no >=2 gate and no spend-2 helper at P4 (asserted x0 in
  chunks). Complement legs kept ungated at every fire source
  (56->194, 84/182->158, 99->256, 103->242, 104->296,
  139->265, 153->150, 165->53, 177->161, 250->340, 263->140).
  Nor-form complements renamed explicit x2 (153/263, B28
  sects44/288/272 form); other complements verbatim.
  Discipline siblings held as P2-coded (verified) at sects
  56/103/153/165/250/263/74.
- Spends: 0-safe loud b29_use_arrow ("Fired 1 Arrow. Arrows:
  {n}."; blocked else-print) x11 at RNT x5 (before each rollN
  line; GWM-Bow mods sects18/91/159/189/211/234/333 P2-coded,
  held, call sites x7) + generic x6 (74 before choices, other
  x5 before final diverts). Helpers b29_bow_held/b29_use_arrow
  added to rules.ink at P4 anchored in the b29_weapons_total
  knot (B29 rules carried only the b29_has_bow/b29_arrows/
  b29_has_quiver VARs from P2/P3; helpers x0 pre-P4). No named
  special-arrow spend/restore mechanic in B29 (named-token
  sect106 is RESULT mention-only, asserted no-loose).
- Arrow cap: no maximum stated in equipmnt -- no cap clamp
  coded (B28 precedent). Shop +1 buys (sects71/73/124/171/325)
  and armoury fill sect344 carry NO extra state beyond the P2
  coding (held). Quiver-loss arrows-clear semantics live in
  the P2 rules lose helper (held asserted); no B29 sect chunk
  setter clears Bow/Quiver (asserted x0).

Idempotent: bow explicit ops skip knots containing `// P4:`;
rules helper pass skips when the helpers are already present;
danger pass skips legs already carrying (Danger!); media
insert pass skips placements whose IMAGE line is present
(map empty at P4). Fails loudly (exit 1) if any expected
pattern is missing or any census drifts. Source census runs
BEFORE any mutation and aborts the pass on drift.
Stage-local note (B19-B28 semantics): the all-gated census
describes the P4-stage code state (pre-P5 gates); rerun at
the P4 stage. TODO held at P4: temp-mods25 (P5-owned,
asserted exact-or-cleared; P4 adds/clears none).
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
BOOK29 = HERE.parent
FULL = BOOK29 / "build" / "full"
CHUNKS = book_paths(BOOK29).chunks
RULES = BOOK29 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# B29 danger map: EMPTY (census result -- no game_over death
# terminals exist; both terminals route -> END).
DANGER_MAP = {}

# Pure death terminals (game_over only): NONE in B29.
DEATH_TERMS = []
END_DEATH_TERMS = []
PAGED_DEATH_TERMS = []
# Terminal forms: sect253 pre-P5 alternate-ending form (121 words,
# choice lines x0, -> END x1); sect350 victory (1098 words).
# DUAL-STAGE (P5 routing correction, decisions p5-danger):
# post-P5 the sect253 tail is -> game_over (death set {253}) and
# the P4-stage pins below accept that form exactly.
ALT_END_TERM = 253
VICTORY_TERM = 350
ALT_END_WORDS = 121
VICTORY_WORDS = 1098

DEATH_CLOSURE_EXTRA = set()

# Choice legs into the alternate-ending terminal (not death):
# sect35->253 open, sibling 35->84 gated (Tazheng doses).
CHOICE_ALT = [(35, 253)]
# Forced/non-choice branches into terminals.
FORCED_ALT = []
FORCED_VICTORY = [(107, 350)]

FACTUAL_DEATH_LEGS = set()

# Notice legs: EMPTY (no game_over death terminal to warn
# against; sect253 is the alternate-ending form, leg kept
# ungated/unmarked at sect35).
NOTICE_MAP = {}
NOTICE_TEXT = ""

GATED_DEATH_HELD = set()
DIRECT_GAMEOVER_CHOICES = []
ALL_DEATH_CHOICE_KNOTS = []

# All-choice-gated knots at P4 (stage-local).
ALL_GATED_KNOTS = [91, 120, 189, 211, 228, 290, 333]

# ---------------------------------------------------------------- bow
BOW_GATE = ("{b29_bow_held() == 1 and b29_has_quiver == 1 and "
            "b29_arrows >= 1}")
# Compound (discipline+bow) fire legs: x0 in B29 (verified).
FIRE_COMPOUND_LEGS = []

BOW79 = [1, 18, 23, 35, 47, 56, 66, 71, 73, 74, 78, 80, 83, 84,
         91, 95, 98, 99, 101, 103, 104, 106, 107, 109, 113, 114,
         115, 118, 121, 124, 129, 131, 134, 135, 139, 148, 153,
         158, 159, 161, 165, 167, 170, 171, 177, 182, 185, 189,
         198, 206, 210, 211, 217, 219, 228, 232, 234, 235, 238,
         243, 250, 253, 256, 263, 266, 290, 291, 293, 296, 297,
         301, 307, 323, 325, 328, 331, 333, 344, 350]
FIRE_SOURCE = [56, 84, 99, 103, 104, 139, 153, 165, 177, 182,
               250, 263]
DRAW_SECTS = [91, 189]
ERASE1_RNT = [18, 159, 211, 234, 333]
ERASE1_GENERIC = [74, 115, 134, 198, 301, 331]
ERASE1_TARGET = ERASE1_RNT + ERASE1_GENERIC
COMBAT_ONSET_DEFERRED = [83, 121, 328]
# Source onset spend amounts (P5 coding handoff; digits only).
ONSET_AMOUNTS = {83: 2, 121: 1, 328: 2}
RESULT_SECTS = [23, 66, 106, 109, 131, 217, 219, 235, 243, 307]
SHOP_SECTS = [71, 73, 124, 171, 325]
ARMOURY_SECTS = [344]
FP_SECTS = [1, 35, 47, 78, 80, 95, 98, 101, 107, 113, 114, 118,
            129, 135, 148, 158, 161, 167, 170, 185, 206, 210,
            228, 232, 238, 253, 256, 266, 290, 291, 293, 296,
            297, 323, 350]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(56, 115), (84, 333), (99, 189), (103, 211),
             (104, 83), (139, 159), (153, 74), (165, 91),
             (177, 328), (182, 333), (250, 18), (263, 301)]

# Nor-form complements renamed explicit (B28 sects44/288/272
# form). Other complements verbatim.
BOW_COMP_OLD = {
    153: "Of if you decide not to use either of them.",
    263: "A Bow, of if you decide not to use any of them.",
}
BOW_COMP_NEW = {
    153: "Do not fire your Bow or use Magi-magic.",
    263: "Do not fire your Bow or use Magi-magic or Kai-alchemy.",
}

FIRE_OLD = {
    56: "+ [Use it.] **Use it.** -> sect115",
    84: "+ [Use it.] **Use it.** -> sect333",
    99: "+ [Use it.] **Use it.** -> sect189",
    103: "+ [Use it.] **Use it.** -> sect211",
    104: "+ [Use it.] **Use it.** -> sect83",
    139: "+ [Use it.] **Use it.** -> sect159",
    153: "+ [A Bow.] **A Bow.** -> sect74",
    165: "+ [Use it.] **Use it.** -> sect91",
    177: "+ [Use it.] **Use it.** -> sect328",
    182: "+ [Use it.] **Use it.** -> sect333",
    250: "+ [Use it.] **Use it.** -> sect18",
    263: "+ [Use it (3).] **Use it (3).** -> sect301",
}

EXPECTED_INBOUND = {
    115: [56], 333: [84, 182], 189: [99], 211: [103], 83: [104],
    159: [139], 74: [153], 91: [165], 328: [177], 18: [250],
    301: [263], 134: [91], 331: [91], 198: [189], 121: [189],
    235: [18], 219: [18], 66: [159], 234: [159], 307: [211],
    23: [211], 109: [333], 217: [333], 131: [234], 243: [234],
}

# Spend anchors (exact chunk lines; spend inserted before).
ERASE_ANCHOR = {
    18: "~ temp roll18 = roll_rnt()\n",
    159: "~ temp roll159 = roll_rnt()\n",
    211: "~ temp roll211 = roll_rnt()\n",
    234: "~ temp roll234 = roll_rnt()\n",
    333: "~ temp roll333 = roll_rnt()\n",
    74: ("+ {b29_has_gm(MagiMagic) == 1} [The Grand Master "
         "Discipline of Magi-magic.] **The Grand Master "
         "Discipline of Magi-magic.** -> sect24\n"),
    115: "-> sect264\n",
    301: "-> sect140\n",
    198: "-> sect108\n",
    134: "-> sect10\n",
    331: "-> sect257\n",
}
# Audit tokens (spend must precede these).
ERASE_BEFORE = {sid: anchor.strip()
                for sid, anchor in ERASE_ANCHOR.items()}

FALLBACKS = {56: 194, 84: 158, 99: 256, 103: 242, 104: 296,
             139: 265, 153: 150, 165: 53, 177: 161, 182: 158,
             250: 340, 263: 140}

DISC_SIBLINGS_HELD = {
    56: [(2, "b29_has_gm(AnimalMastery) == 1")],
    103: [(268, "b29_has_gm(AnimalMastery) == 1")],
    153: [(24, "b29_has_gm(MagiMagic) == 1")],
    165: [(31, "b29_has_gm(Assimilance) == 1")],
    250: [(80, "b29_has_gm(GrandNexus) == 1"),
          (173, "b29_has_gm(MagiMagic) == 1"),
          (271, "b29_has_gm(KaiAlchemy) == 1")],
    263: [(249, "b29_has_gm(MagiMagic) == 1"),
          (197, "b29_has_gm(KaiAlchemy) == 1")],
    74: [(24, "b29_has_gm(MagiMagic) == 1")],
}

NOTICE_SIBLINGS_HELD = {}

GWM_BOW_SECTS = [18, 91, 159, 189, 211, 234, 333]

# ---------------------------------------------------------------- media
# B29: no large ills (ill*.png x0), no small placements.
LARGE_MAP = {}
INSERT_MAP = {}

SOURCE_PNG_COUNT = 30
FRONTMATTER_FIGURES = {"discplnz.htm": 17, "equipmnt.htm": 10}

BOW_HELPERS = (
    "// ---------- P4(B29): Bow firing helpers (equipmnt quiver+arrow\n"
    "// rule; strict gates/spends coded in enrich_p4) ----------\n"
    "=== function b29_bow_held() ===\n"
    "{ b29_has_bow == 1:\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n"
    "=== function b29_use_arrow() ===\n"
    "{ b29_bow_held() == 0:\n"
    "    ~ return 0\n"
    "}\n"
    "{ b29_arrows > 0:\n"
    "    ~ b29_arrows = b29_arrows - 1\n"
    "    ~ return 1\n"
    "}\n"
    "~ return 0\n"
    "\n")
WEAPONS_TOTAL_LINE = ("~ return LIST_COUNT(weapons) + b29_has_bow "
                      "+ b29_has_kirusami\n")


def rules_pass(errors):
    """Insert P4 bow helpers into rules.ink once (idempotent)."""
    if not RULES.exists():
        errors.append("rules.ink missing (P4 helper pass)")
        return
    text = read_text(RULES)
    orig = text
    if "firing spends P4 (wish legs x12 open)" in text:
        text = text.replace("firing spends P4 (wish legs x12 open)",
                            "firing spends P4 (helpers below)")
    if "=== function b29_use_arrow() ===" not in text:
        _knot = text.find("=== function b29_weapons_total() ===")
        pos = text.find(WEAPONS_TOTAL_LINE, _knot) if _knot >= 0 else -1
        if pos < 0:
            errors.append("rules.ink: b29_weapons_total anchor "
                          "missing (P4 helper pass)")
        else:
            at = pos + len(WEAPONS_TOTAL_LINE)
            text = text[:at] + "\n" + BOW_HELPERS + text[at:]
    if text != orig:
        write_text(RULES, text)
        print("p4: rules bow helpers inserted/updated")


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe, amount 1)\n" % note
            + "~ temp fired%d = b29_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b29_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow or no Arrows). Arrows: {b29_arrows}.**\n"
            + "}\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    fire_notes = {
        56: "bow+quiver+arrow>=1; Kai-Weapon sibling sect194 open held; sibling sect2 P2-gated held",
        84: "bow+quiver+arrow>=1; complement sect158 open",
        99: "bow+quiver+arrow>=1; complement sect256 open",
        103: "bow+quiver+arrow>=1; rank complement sect242 open; sibling sect268 P2-gated held",
        104: "bow+quiver+arrow>=1; complement sect296 open; target sect83 combat-onset (P5 spend-2 handoff)",
        139: "bow+quiver+arrow>=1; complement sect265 open",
        153: "bow+quiver+arrow>=1; complement sect150 open (renamed); sibling sect24 P2-gated held",
        165: "bow+quiver+arrow>=1; complement sect53 open; sibling sect31 P2-gated held; target sect91 draw knot",
        177: "bow+quiver+arrow>=1; complement sect161 open; target sect328 combat-onset (P5 spend-2 handoff)",
        182: "bow+quiver+arrow>=1; complement sect158 open",
        250: "bow+quiver+arrow>=1; complement sect340 open; siblings sects80/173/271 P2-gated held",
        263: "bow+quiver+arrow>=1; complement sect140 open (renamed); siblings sects249/197 P2-gated held",
    }
    for sid, tgt in FIRE_LEGS:
        new = ("// P4: Bow strict gate (%s)\n" % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (BOW_GATE, tgt))
        add(sid, ("str", FIRE_OLD[sid], new))
    for _sid, _oldlab in sorted(BOW_COMP_OLD.items()):
        add(_sid, ("str", "[%s] **%s**" % (_oldlab, _oldlab),
                   "[%s] **%s**" % (BOW_COMP_NEW[_sid],
                                    BOW_COMP_NEW[_sid])))
    # RNT release spends (amount 1 each, before the roll).
    rnt_notes = {
        18: "250 fire inbound; shot at knot, RNT band decides outcome sects235/219 (GWM-Bow mod held)",
        159: "139 fire inbound; shot at knot, RNT band decides outcome sects66/234 (GWM-Bow mod held)",
        211: "103 fire inbound; let-slip release at knot before RNT roll (GWM-Bow mod held)",
        234: "159 else-branch inbound; second draw+aim at knot before RNT roll (GWM-Bow mod held)",
        333: "84/182 fire inbound; nocked shot at knot, RNT band decides outcome sects109/217 (GWM-Bow mod held)",
    }
    for sid in ERASE1_RNT:
        add(sid, ("str", ERASE_ANCHOR[sid],
                  erase_block(sid, rnt_notes[sid])
                  + ERASE_ANCHOR[sid]))
    # Generic release spends (amount 1 each).
    gen_notes = {
        74: "153 fire inbound; let-fly release at knot; before choices (Magi sibling sect24 held)",
        115: "56 fire inbound; load+fire release at knot; before divert",
        301: "263 fire inbound; let-slip release at knot; before divert",
        198: "189 draw-band inbound (roll>=6 outcome); volley release at knot; before divert; sibling sect121 onset P5 handoff",
        134: "91 draw-band inbound (roll>=6 outcome); let-loose release at knot; before divert",
        331: "91 draw-band inbound (roll<=5 outcome); let-loose release at knot; before divert",
    }
    for sid in ERASE1_GENERIC:
        add(sid, ("str", ERASE_ANCHOR[sid],
                  erase_block(sid, gen_notes[sid])
                  + ERASE_ANCHOR[sid]))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B28 shape)."""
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
    cfg = json.loads((BOOK29 / "book.json").read_text(encoding="utf-8"))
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
    "bow": [1, 18, 56, 71, 74, 80, 84, 91, 98, 99, 101, 103, 104,
            106, 107, 109, 113, 115, 118, 121, 124, 139, 153, 158,
            159, 165, 167, 177, 182, 185, 189, 210, 211, 219, 228,
            232, 234, 235, 238, 250, 263, 266, 291, 301, 323, 325,
            331, 333, 344],
    "bows": [47, 83, 95, 99, 114, 135, 148, 161, 165, 198, 238,
             296, 297, 328, 350],
    "arrow": [18, 23, 35, 66, 74, 78, 84, 99, 106, 109, 115, 121,
              129, 131, 134, 170, 182, 206, 211, 217, 219, 228,
              234, 235, 238, 243, 253, 256, 290, 293, 301, 307,
              331, 333],
    "arrows": [71, 73, 83, 101, 118, 121, 124, 165, 171, 198, 256,
               325, 328, 333, 344],
    "quiver": [71, 99, 101, 115, 124, 301, 325, 333, 344],
}


def _check_source(errors):
    """Fail-loud B29 source census for P4-owned figures (tokens/digits)."""
    src = _source_dir(errors)
    if src is None:
        return
    plain = {sid: _plain_maintext(src, sid) for sid in range(1, 351)}
    low = {sid: p.lower() for sid, p in plain.items()}
    bow = sorted(s for s, p in plain.items()
                 if re.search(r"\b(bow|bows|arrow|arrows|quiver)\b", p, re.I))
    if bow != BOW79:
        errors.append(f"source bow scan mismatch: got {bow} want {BOW79}")
    for word, want in BOW_WORD_SECTS.items():
        got = sorted(s for s, p in plain.items()
                     if re.search(r"\b" + word + r"\b", p, re.I))
        if got != want:
            errors.append(f"source bow word {word} mismatch: got {got} want {want}")
    part = (FIRE_SOURCE + DRAW_SECTS + ERASE1_TARGET
            + COMBAT_ONSET_DEFERRED + RESULT_SECTS + SHOP_SECTS
            + ARMOURY_SECTS + FP_SECTS)
    if sorted(part) != BOW79 or len(part) != len(set(part)):
        errors.append("source bow partition != raw79 (bug)")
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
    # Spend/onset sects carry an arrow-family word except sect159
    # (aim beat carries the bow word only); draw knots (91/189)
    # carry the bow word at the aim beat. Fire sources carry
    # the bow word.
    for sid in [s for s in ERASE1_TARGET + COMBAT_ONSET_DEFERRED if s != 159]:
        if re.search(r"\barrows?\b", plain[sid], re.I) is None:
            errors.append(f"sect{sid} source arrow token missing (release census)")
    for sid in DRAW_SECTS + [159]:
        if re.search(r"\bbows?\b", plain[sid], re.I) is None:
            errors.append(f"sect{sid} source bow token missing (draw census)")
    for sid in FIRE_SOURCE:
        if "bow" not in low[sid]:
            errors.append(f"sect{sid} source bow token missing (fire census)")
    for sid in GWM_BOW_SECTS:
        if re.search(r"\bbow\b", plain[sid], re.I) is None:
            errors.append(f"sect{sid} source bow token missing (GWM-Bow census)")
    # Media source census: sect figures x0, maintext imgs x0.
    census_src = source_census(src)
    if census_src != {}:
        errors.append(f"media source census want empty (figures x0), got {census_src}")
    mt_imgs = 0
    for sid in range(1, 351):
        txt = (src / f"sect{sid}.htm").read_text(encoding="utf-8",
                                                   errors="replace")
        mt = txt.find("maintext")
        seg = txt[mt:] if mt >= 0 else ""
        mt_imgs += len(re.findall(r"<img\b", seg, re.I))
    if mt_imgs != 0:
        errors.append(f"sect maintext <img> want x0, got x{mt_imgs}")
    # PNG inventory (filenames/counts only).
    pngs = sorted(p.name for p in src.glob("*.png"))
    if len(pngs) != SOURCE_PNG_COUNT:
        errors.append(f"source PNG inventory want x{SOURCE_PNG_COUNT}, got x{len(pngs)}")
    if [n for n in pngs if re.fullmatch(r"ill\d+\.png", n)]:
        errors.append(f"large illN source PNGs want x0, got {[n for n in pngs if re.fullmatch(r'ill\\d+\\.png', n)]}")
    if [n for n in pngs if re.fullmatch(r"small\d+\.png", n)]:
        errors.append(f"smallN source PNGs want x0, got {[n for n in pngs if re.fullmatch(r'small\\d+\\.png', n)]}")
    if "map.png" not in pngs:
        errors.append("map.png source file missing (want x1, unreferenced)")
    # Frontmatter figure counts (display-only dispositions).
    for _name, _want in sorted(FRONTMATTER_FIGURES.items()):
        _p = src / _name
        if not _p.exists():
            errors.append(f"frontmatter file missing: {_name}")
            continue
        _got = len(re.findall(r"<figure", _p.read_text(
            encoding="utf-8", errors="replace"), re.I))
        if _got != _want:
            errors.append(f"{_name} figures want x{_want}, got x{_got}")
    for _name in ("map.htm", "action.htm"):
        _p = src / _name
        _got = len(re.findall(r"<figure", _p.read_text(
            encoding="utf-8", errors="replace"), re.I)) if _p.exists() else -1
        if _got != 0:
            errors.append(f"{_name} figures want x0, got x{_got}")
    if (src / "illstrat.htm").exists():
        errors.append("illstrat.htm present in B29 (want absent; re-derive errata audit)")
    # deadend-class paras x0 bookwide (no game_over death terms).
    _dead = 0
    for sid in range(1, 351):
        _dead += len(re.findall(r'class="[^"]*\bdeadend\b',
                                 (src / f"sect{sid}.htm").read_text(
                                     encoding="utf-8", errors="replace"), re.I))
    if _dead != 0:
        errors.append(f"source deadend paras want x0, got x{_dead}")
    print(f"p4: source bow79 fire={len(FIRE_SOURCE)} draw={len(DRAW_SECTS)} "
          f"erase1-rnt={len(ERASE1_RNT)} erase1-generic={len(ERASE1_GENERIC)} "
          f"combat-onset-deferred={len(COMBAT_ONSET_DEFERRED)} "
          f"result={len(RESULT_SECTS)} shop={len(SHOP_SECTS)} "
          f"armoury={len(ARMOURY_SECTS)} fp={len(FP_SECTS)}; "
          f"media figures x0 / PNGs x{SOURCE_PNG_COUNT} censused")


def insert_pass(errors):
    """Insert small IMAGEs at figure positions (para-count) + copy PNGs.

    B29 INSERT_MAP is empty (figures x0); pass kept B28-shaped
    and acts as a no-op copy/audit stage.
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
    # Phase A: explicit bow PATCHES (fire gates + spends).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 29 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes (B29: empty map -- no death terms).
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: media inserts (B29: empty map -- figures x0).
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
    if death_set:
        errors.append(f"death set want empty in B29, got {sorted(death_set)}")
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
        errors.append(f"factual death legs want empty in B29, got {sorted(FACTUAL_DEATH_LEGS)}")
    # Terminal forms: 253 pre-P5 -> END x1 / post-P5 -> game_over
    # x1 (dual-stage, exactly one holds), 350 -> END x1, 0 sect
    # diverts; 253 no choice lines at all; 350 choice lines are
    # Continue paging only (0 sect-targeted choices).
    _t253 = tables.get(ALT_END_TERM, "")
    _t253_forms = (_t253.count("-> END"), _t253.count("-> game_over"))
    if _t253_forms not in ((1, 0), (0, 1)) or _sect_divs(_t253):
        errors.append("sect253 terminal form drift (want pre-P5 "
                      "-> END x1 xor post-P5 -> game_over x1, 0 sect "
                      "diverts), got %s" % (_t253_forms,))
    if any(ln.strip().startswith("+") for ln in tables.get(ALT_END_TERM, "").splitlines()):
        errors.append("sect253 form drift (choice line present, want x0)")
    # Word counts are stage-dependent: fix_bold_cond runs AFTER
    # P4 in-pipeline (bare ** pre-fix = ALT_END_WORDS-8 /
    # VICTORY_WORDS-8 split tokens; standalone rerun post-fix
    # sees the prefixed form). Accept exactly the two stages.
    # Post-P5 the P5 marker/comment line swaps the BACK tail tokens
    # for the game_over tail (121 -> 120 split tokens standalone
    # post-fix; in-pipeline pre-fix stage = 113).
    if len(tables.get(ALT_END_TERM, "").split()) not in (ALT_END_WORDS, ALT_END_WORDS - 8, ALT_END_WORDS - 1, ALT_END_WORDS - 9):
        errors.append(f"sect253 word count want {ALT_END_WORDS} or {ALT_END_WORDS - 8} (pre/post fix_bold_cond), got {len(tables.get(ALT_END_TERM, '').split())}")
    if tables.get(VICTORY_TERM, "").count("-> END") != 1 or _sect_divs(tables.get(VICTORY_TERM, "")):
        errors.append("sect350 victory form drift (want -> END x1, 0 sect diverts)")
    if len(tables.get(VICTORY_TERM, "").split()) not in (VICTORY_WORDS, VICTORY_WORDS - 8):
        errors.append(f"sect350 word count want {VICTORY_WORDS} or {VICTORY_WORDS - 8} (pre/post fix_bold_cond), got {len(tables.get(VICTORY_TERM, '').split())}")
    # Leg census into both terminals (choice vs forced).
    got_choice_alt, got_forced_alt = set(), set()
    got_choice_vic, got_forced_vic = set(), set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("//"):
                continue
            for m in re.finditer(r"->\s*sect(\d+)", s):
                t = int(m.group(1))
                if t == ALT_END_TERM:
                    (got_choice_alt if s.startswith("+ ") else got_forced_alt).add((sid, t))
                elif t == VICTORY_TERM:
                    (got_choice_vic if s.startswith("+ ") else got_forced_vic).add((sid, t))
    if got_choice_alt != set(CHOICE_ALT):
        errors.append(f"choice legs into sect253 want {sorted(CHOICE_ALT)}, got {sorted(got_choice_alt)}")
    if got_forced_alt != set(FORCED_ALT):
        errors.append(f"forced legs into sect253 want {sorted(FORCED_ALT)}, got {sorted(got_forced_alt)}")
    if got_choice_vic:
        errors.append(f"choice legs into sect350 want none, got {sorted(got_choice_vic)}")
    if got_forced_vic != set(FORCED_VICTORY):
        errors.append(f"forced legs into sect350 want {sorted(FORCED_VICTORY)}, got {sorted(got_forced_vic)}")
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
        # DUAL-STAGE (P5-owned amendment, B28 precedent): post-P5
        # the win/abort/single-round legs at sects[66,100,101,157,
        # 265,324] are all gated on win_rounds/combat_result by
        # design (dead exits precede them in the knot), so the
        # all-gated census grows by exactly those x6. The P4-stage
        # list stays pinned; either exact stage passes.
        # R3 amendment: sects48/194 doomwolf one-round legs are
        # now gated in the same form, so the post-R3 form grows
        # by exactly sects[48,194] (sects157/324-parallel).
        _post_p5_gated = sorted(set(ALL_GATED_KNOTS)
                                | {66, 100, 101, 157, 265, 324})
        # P6 blast amendment: sect100 now carries the ungated
        # local do-not-use Kai-blast choice leg, so sect100 drops
        # out of this choice-line census (sect-edge census in
        # enrich_p6 still counts sect100 fully-gated).
        _post_blast_gated = sorted(set(_post_p5_gated) - {100})
        _post_r3_gated = sorted(set(_post_blast_gated) | {48, 194})
        if got_all_gated not in (_post_p5_gated, _post_blast_gated, _post_r3_gated):
            errors.append(f"all-choice-gated knots want {ALL_GATED_KNOTS} (P4 stage, pinned) or post-P5 form {_post_p5_gated} or post-blast form {_post_blast_gated} or post-R3 form {_post_r3_gated}, got {got_all_gated} (census drift)")
    expect_divs = {
        35: [84, 253], 107: [350],
        56: [115, 2, 194], 84: [333, 158], 99: [189, 256],
        103: [211, 268, 242], 104: [83, 296], 139: [159, 265],
        153: [74, 24, 150], 165: [91, 31, 53], 177: [328, 161],
        182: [333, 158], 250: [18, 80, 173, 271, 340],
        263: [249, 197, 301, 140],
        115: [264], 333: [109, 217], 189: [121, 198],
        211: [307, 23], 83: [68], 159: [66, 234], 74: [24, 150],
        91: [331, 134], 328: [68], 18: [235, 219], 301: [140],
        234: [131, 243], 134: [10], 331: [257], 198: [108],
        121: [17],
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

    # Readability verify (qa_full-aligned counting; no new splits;
    # sect347 allowed per qa_config readability_allow; sects36/
    # 349 pinned pre-existing P2 borderline: split-page max
    # 40.2/40.1 qa-form, x0 P4 edits in-knot -- P2-owned debt
    # surfaced by this audit, NOT a P4 regression).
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
        if wrapped > 40 and sid not in (347, 36, 349):
            long_knots.append((sid, round(wrapped, 1)))
    if long_knots:
        errors.append(f"readability over-long (want none P4 excl347/36/349 pinned): {long_knots[:10]}")
    for _sid in (36, 349):
        _k = tables.get(_sid, "")
        if "// P4:" in _k or "b29_use_arrow()" in _k or "b29_bow_held()" in _k:
            errors.append(f"sect{_sid} P4-edited knot (borderline pin invalid; P4 owns readability here)")

    # ---- bow verify ------------------------------------------------
    census = (FIRE_SOURCE + DRAW_SECTS + ERASE1_TARGET
              + COMBAT_ONSET_DEFERRED + RESULT_SECTS + SHOP_SECTS
              + ARMOURY_SECTS + FP_SECTS)
    if sorted(census) != BOW79 or len(census) != len(set(census)):
        errors.append("bow census partition != raw79 (bug)")
    for sid in BOW79:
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
        for need in ("b29_bow_held() == 1", "b29_has_quiver == 1",
                     "b29_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    if FIRE_COMPOUND_LEGS:
        errors.append(f"compound fire legs want x0 in B29, got {FIRE_COMPOUND_LEGS}")
    for sid in FIRE_SOURCE:
        if FIRE_OLD[sid] in tables.get(sid, ""):
            errors.append(f"sect{sid} pre-P4 fire leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b29_bow_held" in ln or "b29_has_bow" in ln
              or "b29_has_quiver" in ln or "b29_arrows" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    for sid, sibs in sorted(DISC_SIBLINGS_HELD.items()):
        for tgt, token in sibs:
            ln = choice_line(tables.get(sid, ""), tgt)
            if token not in ln:
                errors.append(f"sect{sid} discipline sibling {tgt} want held gate '{token}' (P2 drift)")
    for sid in DRAW_SECTS:
        kk = tables.get(sid, "")
        if "b29_use_arrow()" in kk:
            errors.append(f"sect{sid} draw knot spend want 0 (spend paid at downstream releases)")
        if ("~ temp roll%d = roll_rnt()" % sid) not in kk:
            errors.append(f"sect{sid} draw knot RNT roll missing (P2 held)")
    for sid in COMBAT_ONSET_DEFERRED:
        kk = tables.get(sid, "")
        # Dual-stage (B28 precedent): P4 stage wants 0 spends here
        # (P5-deferred, combat args untouched); post-P5 the loud
        # onset spend (amounts ONSET_AMOUNTS) before the combat
        # call is required.
        if "b29_use_arrow()" in kk:
            if kk.count("b29_use_arrow()") > ONSET_AMOUNTS[sid] or ("~ temp fired%d = b29_use_arrow()" % sid) not in kk:
                errors.append(f"sect{sid} combat-onset knot post-P5 spend want fired{sid} loud form, amount <={ONSET_AMOUNTS[sid]} (P5 form drift)")
        if "b29_bow_held()" in kk:
            errors.append(f"sect{sid} combat-onset knot P4 gate want 0 (P5-deferred, combat args untouched)")
        if "-> combat(" not in kk:
            errors.append(f"sect{sid} combat-onset knot combat call missing (P5 held)")
    for sid in RESULT_SECTS:
        kk = tables.get(sid, "")
        if "b29_use_arrow()" in kk or "b29_bow_held()" in kk:
            errors.append(f"sect{sid} result knot spend want 0 (spend paid upstream)")
    n2 = sum(k.count("b29_arrows >= 2") for k in tables.values())
    if n2 != 0:
        errors.append(f"bow arrows>=2 want x0 in B29 P4 stage (no multi-arrow P4 shot; onset x2 amounts are P5-owned), got x{n2}")
    for sid in ERASE1_TARGET:
        k = tables.get(sid, "")
        if k.count("b29_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow or no Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    got_spend_sites = {sid: k.count("b29_use_arrow()")
                       for sid, k in tables.items() if "b29_use_arrow()" in k}
    # Dual-stage (B28 precedent): P4 stage = erase1 x11 only;
    # post-P5 adds the combat-onset spends x3 (sects83/121/328,
    # coded by P5 with ONSET_AMOUNTS).
    _spend_ok = True
    for _sid in ERASE1_TARGET:
        if got_spend_sites.get(_sid) != 1:
            _spend_ok = False
    for _sid, _cnt in got_spend_sites.items():
        if _sid in COMBAT_ONSET_DEFERRED:
            if _cnt > ONSET_AMOUNTS[_sid]:
                _spend_ok = False
        elif _sid not in ERASE1_TARGET:
            _spend_ok = False
    if not _spend_ok:
        errors.append(f"arrow spend-1 call sites want exactly erase1 x11 (P4 stage) or +onset post-P5, got {sorted(got_spend_sites.items())}")
    for sid, tok in sorted(ERASE_BEFORE.items()):
        kk = tables.get(sid, "")
        if not (0 <= kk.find(f"fired{sid} =") < kk.find(tok)):
            errors.append(f"sect{sid} spend not before '{tok}'")
    for sid in FP_SECTS:
        kk = tables.get(sid, "")
        if "b29_use_arrow()" in kk or "b29_bow_held()" in kk:
            errors.append(f"sect{sid} FP knot bow-altered (want untouched)")
    n_gwm = sum(k.count("b29_gwm_bow()") for k in tables.values())
    if n_gwm != 7:
        errors.append(f"GWM-Bow helper call sites want exactly 7 in B29, got {n_gwm}")
    for sid in GWM_BOW_SECTS:
        if tables.get(sid, "").count("{ b29_gwm_bow() == 1:") != 1:
            errors.append(f"sect{sid} GW-with-Bow mod want exactly 1 (P2 held)")
    n_bowoff = sum(k.count("~ b29_has_bow = 0") for k in tables.values())
    if n_bowoff != 0:
        errors.append(f"Bow-clear setters want x0 in B29 chunks, got x{n_bowoff}")
    n_quivoff = sum(k.count("~ b29_has_quiver = 0") for k in tables.values())
    if n_quivoff != 0:
        errors.append(f"Quiver-clear setters want x0 in B29 chunks, got x{n_quivoff}")
    # Shop / armoury held (P2 coding, no P4 double-count).
    for sid in (71, 124, 325):
        kk = tables.get(sid, "")
        if kk.count("~ b29_has_bow = 1") != 1:
            errors.append(f"sect{sid} P2 Bow buy want x1 held")
        if kk.count("~ b29_arrows = b29_arrows + 1") != 1:
            errors.append(f"sect{sid} P2 arrow buy want +1 x1 held")
        if "b29_use_arrow()" in kk:
            errors.append(f"sect{sid} shop knot spend want 0 (P2 held)")
    for sid in (73, 171):
        kk = tables.get(sid, "")
        if kk.count("~ b29_arrows = b29_arrows + 1") != 1:
            errors.append(f"sect{sid} P2 arrow buy want +1 x1 held")
        if "b29_use_arrow()" in kk:
            errors.append(f"sect{sid} shop knot spend want 0 (P2 held)")
    if tables.get(344, "").count("~ b29_has_bow = 1") != 1:
        errors.append("sect344 P2 Bow take want x1 held")
    if tables.get(344, "").count("~ b29_has_quiver = 1") != 1:
        errors.append("sect344 P2 Quiver take want x1 held")
    if tables.get(344, "").count("~ b29_arrows = 12") != 1:
        errors.append("sect344 P2 arrows-fill-to-12 want x1 held")
    if "b29_use_arrow()" in tables.get(344, ""):
        errors.append("sect344 armoury knot spend want 0 (P2 held)")
    # Rules-side bow parity.
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b29_bow_held() ===")
    hb_end = rules.find("=== function b29_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b29_has_bow == 1" not in hb:
        errors.append("rules.ink b29_bow_held bow term missing")
    if rules.count("function b29_bow_held") != 1:
        errors.append("rules.ink b29_bow_held helper want x1 (P4)")
    if rules.count("function b29_use_arrow") != 1:
        errors.append("rules.ink b29_use_arrow helper want x1 (P4)")
    if rules.count("~ b29_arrows = b29_arrows - 1") != 1:
        errors.append("rules.ink b29_use_arrow decrement want x1 (P4)")
    _wt = rules.find("=== function b29_weapons_total() ===")
    _wt_pos = rules.find(WEAPONS_TOTAL_LINE, _wt) if _wt >= 0 else -1
    # Helpers sit inside the b29_weapons_total knot span: after
    # its return line, before the next knot (b29_special_count).
    _next_fn = rules.find("=== function b29_special_count() ===",
                          _wt_pos) if _wt_pos >= 0 else -1
    if not (_wt >= 0 and _wt_pos >= 0 and _wt_pos < hb_start < _next_fn):
        errors.append("rules.ink bow-helper anchor placement drift (want inside b29_weapons_total knot span)")
    if rules.count(BOW_HELPERS) != 1:
        errors.append("rules.ink bow-helper span want byte-exact x1 vs enrich_p4 template (R4 hardening: insert-once must not go silently stale)")
    if rules.count("~ return LIST_COUNT(weapons) + b29_has_bow + b29_has_kirusami\n") != 1:
        errors.append("rules.ink weapons_total formula want x1 (Bow+Kirusami terms)")
    if rules.count("~ b29_arrows = 6") != 2 or rules.count("~ b29_has_quiver = 1") != 2:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x2 (P3)")
    if rules.count("~ b29_has_bow = 1") != 2:
        errors.append("rules.ink wizard Bow grants want x2 (P3)")
    if rules.count("function b29_gwm_bow") != 1:
        errors.append("rules.ink b29_gwm_bow helper want x1 (P2; 7 knot call sites)")
    if rules.count("VAR b29_has_bow = 0") != 1 or rules.count("VAR b29_arrows = 0") != 1 or rules.count("VAR b29_has_quiver = 0") != 1:
        errors.append("rules.ink bow VAR declarations want exactly 1 each (P2/P3)")
    if rules.count("{ b29_has_quiver == 1:\n    ~ b29_has_quiver = 0\n    ~ b29_arrows = 0") != 1:
        errors.append("rules.ink quiver-loss arrows-clear block want x1 held (P2 lose helper)")
    if "b29_arrows > 12" in rules:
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
    if total_census != 0 or len(census_src) != 0:
        errors.append(f"media source totals want 0 placements/0 distinct, got {total_census}/{len(census_src)}")
    if (src_dir / "illstrat.htm").exists():
        errors.append("illstrat.htm present (want absent in B29; errata audit N/A)")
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
        errors.append(f"insert placements want 0 exact, mismatch sids={mism}: "
                      f"got { {s: ins_hits.get(s) for s in mism} } "
                      f"want { {s: want_ins.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in ins_hits.values())}")
    for sid, ins_file, k, _kind in INSERT_FLAT:
        src_k = source_figure_k(src_dir, sid, ins_file)
        if src_k != k:
            errors.append(f"sect{sid} {ins_file} source K want {k}, got {src_k}")
    all_hits = []
    for txt in tables.values():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                all_hits.append(s.split(":", 1)[1].strip())
    if len(all_hits) != 0 or len(set(all_hits)) != 0:
        errors.append(f"IMAGE inventory want 0 placements/0 distinct, got {len(all_hits)}/{len(set(all_hits))}")
    cover = FULL / "cover.jpg"
    if not cover.exists():
        errors.append("cover.jpg missing in build/full (want draft EPUB 480x800)")
    elif jpeg_dims(cover) != (480, 800):
        errors.append(f"cover.jpg dims want 480x800, got {jpeg_dims(cover)} {cover.stat().st_size}B (want draft cover-fit with Pillow)")

    seen = set(patched) | set(skipped)
    _missing = report_missing(PATCHES, seen, errors)
    if _missing:
        errors.append("p4: sections not in draft: %s" % (_missing,))
    print(f"p4: bow explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p4: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    print(f"p4: media insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/0")
    print(f"p4: media verify 0 placements intact (0 ill + 0 small inserts; IMAGE 0/0)")
    print(f"p4: bow census79 fire-source={len(FIRE_SOURCE)} "
          f"draw={len(DRAW_SECTS)} erase1-rnt={len(ERASE1_RNT)} "
          f"erase1-generic={len(ERASE1_GENERIC)} "
          f"combat-onset-deferred={len(COMBAT_ONSET_DEFERRED)} result={len(RESULT_SECTS)} "
          f"shop={len(SHOP_SECTS)} armoury={len(ARMOURY_SECTS)} fp={len(FP_SECTS)}")
    print(f"p4: fire legs gated={len(FIRE_LEGS) + len(FIRE_COMPOUND_LEGS)} "
          f"notice={len(NOTICE_MAP)} factual={len(FACTUAL_DEATH_LEGS)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    _deferred = {"temp-mods": 25}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred temp-mods25, full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
