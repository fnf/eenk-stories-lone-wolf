#!/usr/bin/env python3
"""P4 danger + bow-strict + media verify for Book 21 (idempotent).

One file, three sectioned passes (B20 P4 method re-derived for B21
numbers): bow explicit ops, danger suffix pass, then combined
fail-loud audits incl. media verification (no media inserts due --
B21 draft placements already 1:1 with source, verified here).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers;
danger labels are regex-captured, never copied).

Danger (B20 P4 code-state method, post-P3 generated graph):
- Terminals 5 verified: 4 pure death (game_over only, 0 choices,
  0 sect diverts) [16,18,304,320] + sect350 victory (-> END only).
  No paged-death terminal in B21 (B20 delta).
- Danger 1 leg/1 knot at P4 stage (ungated choice -> death
  terminal): sect187->18 (choose-not leg; live siblings ->123/47
  code-ungated at P4, discipline-gate audit P5-owned) -> danger
  coded with the generic (Danger!) suffix. Notice 0 coded: sect187
  fails the notice test (siblings not gated) -> danger, not notice;
  direct ->game_over choice legs 0.
- Closure (full-graph scan): the 4 death terminals only, extra 0.
  0 all-choice-to-death knots, 0 self-loop/2-cycle traps into the
  death set. All-choice-gated knots 3 at P4 (sect34/321 gold-room
  partitions + sect54 treasure-trio gates, exhaustive P2 pairs).
- Skips: gated-coded choice legs -> death 0 + forced non-choice
  branches to death x3 (55/16, 91/304, 136/320 -- RNT bands) +
  forced branch to victory 350 x1 (76/350).

Media (B20 P4 method, B21 census):
- 20 maintext <figure> placements = 20 large illN + 0 small + 0
  sect-png specials; 20 distinct inline PNGs. Large ills already
  via draft, verified 1:1 fail-loud here (ill1-20 -> sect
  5/31/50/68/75/91/124/129/150/160/180/200/235/250/256/289/297/311/
  332/338; placement + PNG present + source byte-identity 20/20;
  calibration source-K == Ink prose-before-IMAGE 20/20).
- Source PNG inventory 60 files; frontmatter PNGs (equipmnt
  qurtstff/bow/quiver/flute/dagger/sword/food/rope/potion/axe +
  discplnz/action/crtable icons) have 0 sect placements ->
  display-only, NOT copied and NOT packed (no IMAGE warrant; B20
  frontmatter precedent).
- illstrat.htm: Primary 20 sect hrefs = large sects in ill order
  (exact); no secondary representatives (0 small files).
- Cover: draft EPUB cover-fit 480x800 in build/full; packaging is
  NOT pipeline (shared package_media --check only, at P4 as in B20;
  with-media build deferred to P6). No inserts due at P4 in B21.

Bow (B20 P4 method re-derived for B21 numbers):
- Raw word-boundary bow/bows/arrow/arrows/quiver/shaft/shafts scan:
  61 sects maintext == full-text (diff 0; ingest bow signal 61),
  disjoint partition asserted: FIRE_SOURCE 7 [68,72,75,200,220,238,
  315] (possess a Bow + wish to use it -> 326/345/101/10/326/136/244)
  + FIRE_CHOICE 1 [101] (sole inbound gated fire sect75; target-
  choice legs ->322/170 kept ungated) + ERASE_TARGET 7
  [10,136,170,244,322,326,345] (release knots narrating the
  player's single loosed arrow; 136/170/244/322/345 also carry the
  P3-coded GWM-Bow RNT +5 mod -- spend paid at release, before the
  roll, no double-count) + RESULT 11 [49,59,71,81,154,222,266,279,
  296,320,348] (RNT outcomes of the releases; spend paid at
  release, reload-interrupted results fire no second arrow) +
  SHOP 2 [142,151] (arrow buys @sign prices, P2-coded, held) +
  CONFISC_RETURN 2 [82,268] (P2-coded confiscation/return, held) +
  FP 31 (enemy arrows incl. sect5 shoulder-bow combat mention +
  ship-bow/fire-volley prose). Sect33 has no bow-word hit (generic
  Weapons confiscation, P2-coded weapons=() only -- censused and
  deferred in decisions p4-confiscated/p4-deferred, not recoded).
- Pure fire legs gated strict x7, generic labels relabelled
  [Fire your Bow.] x7, 0 diverts changed: BOW gate
  {b21_bow_held() == 1 and b21_bow_confiscated == 0 and
  b21_has_quiver == 1 and b21_arrows >= 1} (equipmnt rule "must
  possess a Quiver and at least one Arrow; each use erases an
  Arrow" + B21 confiscated-flag term; BOW2/BOW3 forms x0 -- every
  release narrative looses exactly one arrow). Open fallbacks kept
  ungated (68/220->53, 72->204, 75->270, 200->260, 238->187,
  315->230). Discipline siblings stay open/code-ungated at P4
  (sects68/220 KaiAlchemy/AnimalMastery, sect200 KaiAlchemy/
  Elementalism = P5 audit legs).
- Entry erases 0-safe loud b21_use_arrow ("Fired 1 Arrow.
  Arrows: {n}."; blocked else-print "Arrow not fired...") x7 at
  the release knots (10 before its divert, 326 before its choices,
  136/170/244/322/345 before their RNT rolls/mods). Inbound
  asserted: 326[68,220] 345[72] 101[75] 10[200] 136[238] 244[315]
  322[101] 170[101] + results sole-inbound each. GWM-Bow knot call
  sites exactly 5 (sects136/170/244/322/345, P3-coded, held).
  Silver Bow inert parity (Senior new-only wizard grants none;
  rules sync asserted, 0 grants, 0 knot choice lines). R1 ruling
  (supersedes the P4 LOUD edge): shop-bought arrows (sects142/151)
  now record the Quiver if not held (B20 sect260 R6 form), so the
  equipmnt quiver term never refuses a bow+arrows shooter who
  bought arrows; asserted fail-loud below in both shop knots.

Idempotent: bow explicit ops skip knots containing `// P4:`;
danger pass skips legs already carrying (Danger!); media is
verify-only. Fails loudly (exit 1) if any expected pattern is
missing or any census drifts. Stage-local note (B19/B20
semantics): the danger/all-gated censuses describe the P4-stage
code state (pre-P5 gates); rerun at the P4 stage. TODO held at
P4: immunity13 / temp-mods5 / evade-rounds2 = 20 (P5-owned,
asserted exact-or-cleared per B21 P3 form).
"""
import filecmp
import json
import os
import re
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re)

HERE = Path(__file__).resolve().parent
BOOK21 = HERE.parent
FULL = BOOK21 / "build" / "full"
CHUNKS = book_paths(BOOK21).chunks
RULES = BOOK21 / "rules.ink"

MARKER = "// P4:"

# ---------------------------------------------------------------- danger
# Bespoke danger map: sid -> death divert target(s).
# 1 leg/1 knot (sect187 choose-not ->18; live siblings ->123/47
# code-ungated at P4 -- fails the notice single-item test, passes
# the danger live-siblings-ungated test). Notice coded 0.
DANGER_MAP = {187: 18}

# Pure death terminals (game_over only, 0 choices, 0 sect diverts).
DEATH_TERMS = [16, 18, 304, 320]
# Paged death terminals: none in B21 (B20 delta; asserted empty).
PAGED_DEATH_TERMS = []
VICTORY_TERM = 350

# Death-only closure extra (coded intermediate): none in B21.
DEATH_CLOSURE_EXTRA = set()

# Forced/non-choice RNT branches (3) to death terminals (skipped,
# unmarked); forced branch to victory 350 x1 (skipped, unmarked).
FORCED_DEATH = [(55, 16), (91, 304), (136, 320)]
FORCED_VICTORY = [(76, 350)]

# Notice legs: none coded (sect187 checked and skipped -> danger).
NOTICE_MAP = {}
NOTICE_TEXT = ""

# Direct ->game_over choice legs: none exist in B21 (census 0).
DIRECT_GAMEOVER_CHOICES = []

# All-choice-gated knots at P4 (exhaustive P2 partition pairs:
# gold-room sects34/321 + treasure-trio sect54).
ALL_GATED_KNOTS = [34, 54, 321]

# ---------------------------------------------------------------- bow
# Strict gate (equipmnt quiver+arrow rule + B21 confiscated term).
BOW_GATE = ("{b21_bow_held() == 1 and b21_bow_confiscated == 0 and "
            "b21_has_quiver == 1 and b21_arrows >= 1}")

# Bow census (raw word-boundary scan incl. shaft = 61 sects;
# disjoint, union asserted).
BOW61 = [5, 10, 18, 27, 44, 47, 49, 59, 68, 71, 72, 73, 75, 78, 81,
         82, 84, 91, 93, 101, 109, 117, 123, 126, 136, 142, 151, 154,
         170, 187, 190, 192, 198, 200, 212, 220, 222, 238, 240, 244,
         257, 261, 263, 264, 266, 268, 275, 279, 284, 292, 296, 306,
         308, 315, 320, 322, 326, 335, 343, 345, 348]
FIRE_SOURCE = [68, 72, 75, 200, 220, 238, 315]
FIRE_CHOICE = [101]
ERASE_TARGET = [10, 136, 170, 244, 322, 326, 345]
RESULT_SECTS = [49, 59, 71, 81, 154, 222, 266, 279, 296, 320, 348]
SHOP_SECTS = [142, 151]
CONFISC_SECTS = [82, 268]
FP_SECTS = [5, 18, 27, 44, 47, 73, 78, 84, 91, 93, 109, 117, 123, 126,
            187, 190, 192, 198, 212, 240, 257, 261, 263, 264, 275, 284,
            292, 306, 308, 335, 343]

# Pure fire legs gated at P4: (source sid, target).
FIRE_LEGS = [(68, 326), (72, 345), (75, 101), (200, 10), (220, 326),
             (238, 136), (315, 244)]

# P3-coded GWM-Bow RNT release knots (subset of ERASE_TARGET).
GWM_BOW_SECTS = [136, 170, 244, 322, 345]

# Sole inbound sets for release / choice / result knots.
EXPECTED_INBOUND = {
    326: [68, 220], 345: [72], 101: [75], 10: [200], 136: [238],
    244: [315], 322: [101], 170: [101],
    49: [244], 71: [244], 59: [170], 348: [170], 81: [322],
    154: [322], 222: [322], 266: [345], 279: [345], 296: [136],
    320: [136],
}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {68: 53, 72: 204, 75: 270, 200: 260, 220: 53, 238: 187,
             315: 230}

# ---------------------------------------------------------------- media
# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 5, 2: 31, 3: 50, 4: 68, 5: 75, 6: 91, 7: 124, 8: 129,
    9: 150, 10: 160, 11: 180, 12: 200, 13: 235, 14: 250, 15: 256,
    16: 289, 17: 297, 18: 311, 19: 332, 20: 338,
}

# Insert figures: none in B21 (0 small + 0 sect specials censused;
# all 20 draft placements verified intact below, verify-only pass).
INSERT_MAP = {}


def erase_block(sid, note):
    return ("// P4: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b21_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b21_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    **Arrow not fired (no Bow/Quiver/Arrows). Arrows: {b21_arrows}.**\n"
            + "}\n")


# P3 anchor lines at the RNT release knots (idempotence anchors,
# asserted retained post-P4).
P3_ANCHORS = {
    136: "// P3: RNT band coded (GWM-Bow+5 END<=15-1 <=4->320 else->296; silent shape per B21 P2 RNT sects)\n",
    170: "// P3: RNT band coded (GWM-Bow+5 <=7->348 else->59; silent shape per B21 P2 RNT sects)\n",
    244: "// P3: RNT band coded (GWM-Bow+5 <=5->71 else->49; silent shape per B21 P2 RNT sects)\n",
    322: "// P3: RNT band coded (GWM-Bow+5 <=3->81 <=6->154 else->222; silent shape per B21 P2 RNT sects)\n",
    345: "// P3: RNT band coded (GWM-Bow+5 END<=10-2 <=4->266 else->279; silent shape per B21 P2 RNT sects)\n",
}


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Pure Bow legs (possess a Bow + wish to use it) -> strict gate
    # + Fire your Bow. label.
    fire_notes = {
        68: ("gated from ungated Use-it to held+not-confiscated+"
             "quiver+arrow; fallback sect53 open; discipline "
             "siblings open (P5 audit)"),
        72: ("gated from ungated Use-it to held+not-confiscated+"
             "quiver+arrow; fallback sect204 open"),
        75: ("gated from ungated Use-it to held+not-confiscated+"
             "quiver+arrow; fallback sect270 open; target-choice "
             "sect101 ungated downstream"),
        200: ("gated from ungated Use-it to held+not-confiscated+"
              "quiver+arrow; fallback sect260 open; discipline "
              "siblings open (P5 audit)"),
        220: ("gated from ungated Use-it to held+not-confiscated+"
              "quiver+arrow; fallback sect53 open; discipline "
              "siblings open (P5 audit)"),
        238: ("gated from ungated Use-it to held+not-confiscated+"
              "quiver+arrow; fallback sect187 open"),
        315: ("gated from ungated Use-it to held+not-confiscated+"
              "quiver+arrow; fallback sect230 open"),
    }
    fire_old = {
        68: "+ [Use it (3).] **Use it (3).** -> sect326",
        72: "+ [Use it.] **Use it.** -> sect345",
        75: "+ [Use it.] **Use it.** -> sect101",
        200: "+ [Use it (3).] **Use it (3).** -> sect10",
        220: "+ [Use it (3).] **Use it (3).** -> sect326",
        238: "+ [Use it.] **Use it.** -> sect136",
        315: "+ [Use it.] **Use it.** -> sect244",
    }
    for sid, tgt in FIRE_LEGS:
        new = ("// P4: Bow strict held+not-confiscated+quiver+arrow (%s)\n"
               % fire_notes[sid]
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d"
               % (BOW_GATE, tgt))
        add(sid, ("str", fire_old[sid], new))
    # Entry erases at the release knots (before RNT rolls / choices
    # / divert). One arrow per narrative shot; no two-arrow release
    # exists in B21 (BOW2 x0).
    add(10, ("str",
             "// P2: FP no txn (bow dropped to raise weapon is narrative combat staging; no delete instruction here (explicit Bow-delete contrast sect82); single ->300 kept)\n",
             erase_block(10, "sole 200 pure-fire inbound; "
                             "single-shot narrative; before divert")
             + "// P2: FP no txn (bow dropped to raise weapon is narrative combat staging; no delete instruction here (explicit Bow-delete contrast sect82); single ->300 kept)\n"))
    for sid in GWM_BOW_SECTS:
        src_note = {136: "sole 238 pure-fire inbound",
                    170: "sole 101 warrior-choice inbound",
                    244: "sole 315 pure-fire inbound",
                    322: "sole 101 spider-choice inbound",
                    345: "sole 72 pure-fire inbound"}[sid]
        add(sid, ("str", P3_ANCHORS[sid],
                  erase_block(sid, "%s; GWM-Bow RNT release; "
                                   "before RNT roll" % src_note)
                  + P3_ANCHORS[sid]))
    add(326, ("str", "+ [Kai-alchemy.] **Kai-alchemy.** -> sect107",
              erase_block(326, "68/220 pure-fire inbound; "
                               "single-shot narrative; before choices")
              + "+ [Kai-alchemy.] **Kai-alchemy.** -> sect107"))
    return patches


PATCHES = build_patches()


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B20 shape)."""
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
    """Materials subdir holding sect*.htm + PNGs (B20 P4 pattern)."""
    cfg = json.loads((BOOK21 / "book.json").read_text(encoding="utf-8"))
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
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft.py --book 21 first (then enrich_p1, enrich_p2, enrich_p3)")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes.
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: verifications (re-read after passes; media verify-only).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]

    death_set = set(DEATH_TERMS) | set(PAGED_DEATH_TERMS)

    # ---- danger/notice verify -------------------------------------------
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
            ln = choice_line(tables.get(sid, ""), tgt)
            if ln and ("b21_bow_held" in ln or "b21_has_quiver" in ln
                       or "b21_arrows" in ln):
                errors.append(f"sect{sid} danger leg {tgt} bow-altered (want ungated-coded)")
            if ln and ln.strip().startswith("+ {"):
                errors.append(f"sect{sid} danger leg {tgt} gated (want ungated-coded)")
    # Notice: none coded in B21; sect187 siblings must stay code-open
    # (P5 audit legs), which is why the leg is danger, not notice.
    for _sib in (123, 47):
        ln = choice_line(tables.get(187, ""), _sib)
        if not ln:
            errors.append(f"sect187 sibling divert {_sib} missing")
        elif ln.strip().startswith("+ {"):
            errors.append(f"sect187 sibling {_sib} gated (want code-open at P4; P5 audit)")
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
    # Direct ->game_over choice legs held (none in B21).
    got_direct = set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and re.search(r"->\s*game_over", s):
                got_direct.add(sid)
    if got_direct != {s for s, _ in DIRECT_GAMEOVER_CHOICES}:
        errors.append(f"direct game_over choice census drift: got {sorted(got_direct)}")
    # Death-only closure: death terminals only (extra 0 in B21).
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
    # All-choice-gated knots == exhaustive P2 partition pairs.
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
    expect_divs = {187: [123, 47, 18], 238: [136, 187]}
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
    # Meal census cross-check (P2-coded, P3 print upgrades held).
    for sid in (23, 99, 104, 109, 137, 185, 188, 213, 241, 262, 314, 349):
        if "b21_require_meal" not in tables.get(sid, ""):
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
    census = (FIRE_SOURCE + FIRE_CHOICE + ERASE_TARGET + RESULT_SECTS
              + SHOP_SECTS + CONFISC_SECTS + FP_SECTS)
    if sorted(census) != BOW61 or len(census) != len(set(census)):
        errors.append("bow census partition != raw61 (bug)")
    for sid in BOW61:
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
        for need in ("b21_bow_held() == 1", "b21_bow_confiscated == 0",
                     "b21_has_quiver == 1", "b21_arrows >= 1"):
            if need not in ln:
                errors.append(f"sect{sid} Bow strict gate term '{need}' missing on line (->sect{tgt})")
        if "b21_arrows >= 2" in ln or "b21_arrows >= 3" in ln:
            errors.append(f"sect{sid} strict gate wrongly arrows>=2/3 (->sect{tgt})")
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing (want [Fire your Bow.])")
    # Ungated Use-it legs must be gone at pure fire targets.
    for sid, tgt in FIRE_LEGS:
        k = tables.get(sid, "")
        lab = "Use it (3)." if sid in (68, 200, 220) else "Use it."
        if ("+ [%s] **%s** -> sect%d" % (lab, lab, tgt)) in k:
            errors.append(f"sect{sid} ungated Use-it leg remains (want strict form)")
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P4 must keep open)")
        elif ("b21_bow_held" in ln or "b21_has_bow" in ln
              or "b21_has_quiver" in ln or "b21_arrows" in ln
              or "b21_bow_confiscated" in ln):
            errors.append(f"sect{sid} fallback leg {fb} bow-gated (want open)")
    # Sect101 target-choice legs held ungated (inbound gated at 75).
    for tgt in (322, 170):
        ln = choice_line(tables.get(101, ""), tgt)
        if not ln:
            errors.append(f"sect101 divert {tgt} missing (no-divert rule)")
        elif ("b21_bow_held" in ln or "b21_arrows" in ln
              or "b21_has_quiver" in ln):
            errors.append(f"sect101 leg {tgt} bow-gated (want open target choice)")
    # No >=2 / >=3 firing gates anywhere at bow knots (single-arrow
    # narrations only in B21).
    bow_scope = FIRE_SOURCE + FIRE_CHOICE + ERASE_TARGET
    n2 = sum(tables.get(s, "").count("b21_arrows >= 2") for s in bow_scope)
    n3 = sum(tables.get(s, "").count("b21_arrows >= 3") for s in bow_scope)
    if n2 != 0 or n3 != 0:
        errors.append(f"bow firing gates want >=2 x0 and >=3 x0, got >=2 x{n2} >=3 x{n3}")
    # Spend-1 targets: exactly 1 call, loud prints, temp name.
    for sid in ERASE_TARGET:
        k = tables.get(sid, "")
        if k.count("b21_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
        if "Arrow not fired (no Bow/Quiver/Arrows). Arrows:" not in k:
            errors.append(f"sect{sid} arrow erase blocked else-print missing")
    for sid in (FIRE_SOURCE + FIRE_CHOICE + RESULT_SECTS + SHOP_SECTS
                + CONFISC_SECTS + FP_SECTS):
        if "b21_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (non-release knot)")
    # Erase positions: before RNT rolls / choices / divert.
    for sid in GWM_BOW_SECTS:
        k = tables.get(sid, "")
        pos = k.find(f"fired{sid} =")
        if not (0 <= pos < k.find(f"~ temp pick{sid} = roll_rnt()")):
            errors.append(f"sect{sid} arrow erase not before RNT roll")
        if P3_ANCHORS[sid].strip() not in k:
            errors.append(f"sect{sid} P3 anchor line missing (p3 idempotence anchor)")
    k326 = tables.get(326, "")
    if not (0 <= k326.find("fired326 =") < k326.find("+ [Kai-alchemy.]")):
        errors.append("sect326 arrow erase not before choices")
    k10 = tables.get(10, "")
    if not (0 <= k10.find("fired10 =") < k10.find("-> sect300")):
        errors.append("sect10 arrow erase not before divert")
    # Exactly 5 GWM-Bow RNT sects in B21 (P3-coded +5; each also a
    # P4 release-erase knot, spend before the modded roll).
    n_gwm_knots = sum(k.count("b21_gwm_bow()") for k in tables.values())
    if n_gwm_knots != 5:
        errors.append(f"GWM-Bow knot call sites want exactly 5, got {n_gwm_knots}")
    for sid in GWM_BOW_SECTS:
        if tables.get(sid, "").count("b21_gwm_bow()") != 1:
            errors.append(f"sect{sid} GWM-Bow call want exactly 1 (P3 drift)")
    for sid in (10, 326):
        if "b21_gwm_bow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected GWM-Bow mod (non-GWM release)")
    # Result diverts preserved (no-divert rule).
    for sid, tgt in [(49, 63), (71, 5), (59, 274), (348, 274),
                     (81, 274), (154, 274), (222, 274), (266, 41),
                     (279, 41), (296, 52)]:
        if ("-> sect%d" % tgt) not in tables.get(sid, ""):
            errors.append(f"sect{sid} result divert {tgt} missing (no-divert rule)")
    # Confiscation/return held (P2-coded sects82/268).
    if "b21_bow_confiscated = 1" not in tables.get(82, "") \
            or "b21_has_bow = 0" not in tables.get(82, ""):
        errors.append("sect82 bow confiscation lost (P2 drift)")
    if "b21_bow_confiscated = 0" not in tables.get(268, "") \
            or "b21_has_bow = 1" not in tables.get(268, ""):
        errors.append("sect268 bow return lost (P2 drift)")
    # Shop arrow takes held (P2-coded sects142/151; R1 quiver grant).
    if "~ b21_arrows = b21_arrows + 3" not in tables.get(142, ""):
        errors.append("sect142 buy-3-Arrows take lost (P2 drift)")
    if "~ b21_arrows = b21_arrows + 1" not in tables.get(151, ""):
        errors.append("sect151 buy-1-Arrow take lost (P2 drift)")
    for _sid in SHOP_SECTS:
        _knot = tables.get(_sid, "")
        if _knot.count("~ b21_has_quiver = 1") != 1 or _knot.count("{ b21_has_quiver == 0:") != 1:
            errors.append("sect%d arrow-buy Quiver grant want guarded x1 (R1, B20 sect260 form)" % _sid)
    # Silver Bow inert parity + wizard sync (rules-side, P3; verified
    # here, no rules change). Senior new-only wizard grants none.
    rules = read_text(RULES) if RULES.exists() else ""
    hb_start = rules.find("=== function b21_bow_held() ===")
    hb_end = rules.find("=== function b21_use_arrow() ===")
    hb = rules[hb_start:hb_end] if 0 <= hb_start < hb_end else ""
    if "b21_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b21_bow_held silver-bow term missing")
    if rules.count("~ return LIST_COUNT(weapons) + b21_has_bow + b21_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("VAR b21_has_silver_bow = 0") != 1:
        errors.append("rules.ink b21_has_silver_bow VAR want exactly 1 declaration")
    if rules.count("~ b21_has_silver_bow = 1") != 0:
        errors.append("rules.ink Silver Bow grants want 0 (Senior new-only, inert parity)")
    if rules.count("[Bow (RNT +5)]") != 1:
        errors.append("rules.ink [Bow (RNT +5)] picker labels want x1 occurrence (Senior GWM picker)")
    if rules.count("~ b21_arrows = 6") != 1 or rules.count("~ b21_has_quiver = 1") != 1:
        errors.append("rules.ink quiver+arrows=6 wizard grants want paired x1 (single new-only kit path)")
    if rules.count("function b21_gwm_bow") != 1:
        errors.append("rules.ink b21_gwm_bow helper want x1 (5 knot call sites)")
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
    total_census = sum(len(v) for v in census_src.values())
    if census_src != want_census:
        mism = sorted(set(census_src) | set(want_census))
        mism = [fn for fn in mism if census_src.get(fn) != want_census.get(fn)]
        errors.append(f"source census mismatch for {mism}: "
                      f"got { {fn: census_src.get(fn) for fn in mism} } "
                      f"want { {fn: want_census.get(fn) for fn in mism} } "
                      f"total={total_census}")
    if total_census != 20:
        errors.append(f"source census total want 20 placements, got {total_census}")
    sectpng = sorted(fn for fn in census_src if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B21 census), got {sectpng}")
    smalls = sorted(fn for fn in census_src if fn.startswith("small"))
    if smalls:
        errors.append(f"small placements want 0 (B21 census), got {smalls}")
    illstrat = illstrat_sects(src_dir)
    want_illstrat = [LARGE_MAP[n] for n in range(1, 21)]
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
    all_hits = []
    for txt in tables.values():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                all_hits.append(s.split(":", 1)[1].strip())
    if len(all_hits) != 20 or len(set(all_hits)) != 20:
        errors.append(f"IMAGE inventory want 20 placements/20 distinct, got {len(all_hits)}/{len(set(all_hits))}")
    for pref in ("map", "ac", "crt", "random", "qurtstff", "bow", "quiver",
                 "small", "sect"):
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
    print(f"p4: media verify 20 placements intact (no inserts due)")
    print(f"p4: calibration {calib_ok}/20")
    print(f"p4: illstrat {len(illstrat)}/20 sects match={illstrat_ok}")
    print(f"p4: bow census61 fire-source={len(FIRE_SOURCE)} fire-choice={len(FIRE_CHOICE)} "
          f"erase-target={len(ERASE_TARGET)} result={len(RESULT_SECTS)} shop={len(SHOP_SECTS)} "
          f"confisc-return={len(CONFISC_SECTS)} fp={len(FP_SECTS)} special=0")
    print(f"p4: fire legs gated={len(FIRE_LEGS)} notice={len(NOTICE_MAP)} "
          f"danger legs={sum(len(v) if isinstance(v, list) else 1 for v in DANGER_MAP.values())}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B21 P3 form): in-pipeline sees the P5-deferred
    # TODOs held; a rerun sees the same 20 (P4-owned categories must
    # be 0 either way; bow TODOs do not exist in B21 P3 baseline).
    _deferred = {"immunity": 13, "temp-mods": 5, "evade-rounds": 2}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P4 TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity13/temp5/evade2, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
