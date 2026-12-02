#!/usr/bin/env python3
"""P6 ills/small + review1 (labels/Sword+gaps/danger-twin/loud) for Book 7 (idempotent).

Ills: 14 small-figure placements (8 unique small1-8.png, reused) via
figure-position insertion (para-count, prose-free) + PNG copy to build/full.
20 large ills (ill1-20) already via draft figure capture; map.png skipped v1
(B1-6 parity). Cover EPUB 480x800 via draft; package_media packs 20+8+cover+thumb.

Review1 (P5 leftovers + gap-closure, source-proven, fuzz-safe via open fallbacks):
- Sword honesty: 98 Sommerswerd gate (42/143/165 parity); 298/287/259 Sword
  gates (107/168 parity; 259 same-pattern extra, source "with your sword").
- Bow/disc gap-closure (P2/P5 omissions): 69/295 Bow+Arrow gates + 276 re-fire
  gate (equipmnt field-needs-Arrow); 164 Animal+Primate + Bow-only gates
  (7 zeroes arrows, held-only); 265 PsiSurge gate; 117 Curing gate.
- Arrows strict: +1 erase at 276 + 50 (295->276->50 chain, 0-safe, loud).
- Labels core-action: Prefer-strip x19 (generic pass), Use-it/Fireseed/Rope/
  Sabito/Whistle/Key/Firesphere/Sword verb honesty, 25 fragment, 99 west tunnel.
- Danger twin: 304->64 suffix (twin of marked 186->64); 282/2/46/107/287 skips
  logged (telegraphed/puzzle/gated, P5 precedent).
- Loud actual-delta: 122 values; Helmet/Waistcoat END values (rules.ink).
- END-revert: none required Section-side (survey: 0 give/loss of END gear;
  122/264/335 keep worn Specials; wizard has inline revert).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later),
except BOLD-COND knots keep the {""} guard form.

Requires book07/rules.ink P6 (Helmet/Waistcoat END-value prints) before inklecate.

Idempotent: knots already containing `// P6:` skip explicit ops; prefer pass
strips remaining "Prefer to " labels (0 on rerun); danger pass skips tagged
legs; small pass skips knots containing small IMAGE. Fails loudly (exit 1)
if any pattern missing.

Small pass skips === header when counting paras (B6 P8 off-by-one lesson).

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import filecmp
import re
import shutil
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re,
                    DANGER_TAG as DANGER)

HERE = Path(__file__).resolve().parent
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks
RULES = BOOK07 / "rules.ink"

MARKER = "// P6:"

# Small figures: sid -> (small file, fig_after Kth prose para, source-verified).
# K counts non-code ink prose lines (skip === header, code, choices, tags).
SMALL_MAP = {
    3: ("small5.png", 1),
    9: ("small5.png", 1),
    11: ("small2.png", 1),
    33: ("small5.png", 1),
    127: ("small4.png", 1),
    131: ("small6.png", 1),
    145: ("small3.png", 2),
    151: ("small3.png", 2),
    178: ("small1.png", 1),
    220: ("small8.png", 1),
    224: ("small3.png", 1),
    286: ("small3.png", 2),
    336: ("small7.png", 1),
    349: ("small3.png", 1),
}

# P6 danger twin (0-divert suffix only; P5's 4 verified intact, not re-patched).
DANGER_MAP = {304: 64}

# Prefer-strip expectation (generic pass, fail-loud on count drift).
PREFER_EXPECT = 19
PREFER_MARKER = "// P6: label core-action (Prefer-strip)"

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P6:`.
PATCHES = {
    98: [("str",
          "+ [The Sommerswerd.] **The Sommerswerd.** -> sect174\n+ [Do not have this Special Item.] **Do not have this Special Item.** -> sect202",
          "// P6: Sommerswerd gate 174 (forced 2-way; 42/143/165 parity, 202 fallback open)\n"
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect174\n"
          "+ [Do not have this Special Item.] **Do not have this Special Item.** -> sect202")],
    298: [("str",
           "+ [Strike out at them.] **Strike out at them.** -> sect151",
           "// P6: Sword gate 151 (Sword or Sommerswerd; 107/168 parity, 107/322 open)\n"
           "+ {weapons ? Sword or has_sommerswerd() == 1} [Strike out at them (with Sword).] **Strike out at them (with Sword).** -> sect151")],
    287: [("str",
           "+ [Cut your way through the bubbles with your sword.] **Cut your way through the bubbles with your sword.** -> sect218",
           "// P6: Sword gate 218 (Sword or Sommerswerd; 84/245 open)\n"
           "+ {weapons ? Sword or has_sommerswerd() == 1} [Cut your way through the bubbles with your sword.] **Cut your way through the bubbles with your sword.** -> sect218")],
    259: [("str",
           "+ [Cut a path through them with your sword.] **Cut a path through them with your sword.** -> sect151",
           "// P6: Sword gate 151 (Sword or Sommerswerd; 107/322 open)\n"
           "+ {weapons ? Sword or has_sommerswerd() == 1} [Cut a path through them with your sword.] **Cut a path through them with your sword.** -> sect151")],
    69: [("str",
          "+ [Use it.] **Use it.** -> sect50",
          "// P6: Bow+Arrow gate (50 field shot needs Arrow per equipmnt; 316 open)\n"
          "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect50")],
    295: [("str",
           "+ [Use it.] **Use it.** -> sect276",
           "// P6: Bow+Arrow gate (276 field shot needs Arrow per equipmnt; 31 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect276")],
    164: [("str",
           "+ [The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.] **The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.** -> sect137",
           "// P6: Animal+Primate gate 137 (forced 3-way; 34 parity, 301 fallback open)\n"
           "+ {b7_has_disc(AnimalControl) and b7_is_primate() == 1} [The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.] **The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.** -> sect137"),
          ("str",
           "+ [Use it.] **Use it.** -> sect7",
           "// P6: Bow-only gate (7 trap zeroes arrows; held-only per source wish-to-use; 301 open)\n"
           "+ {b7_bow_held() == 1} [Use Bow.] **Use Bow.** -> sect7")],
    265: [("str",
           "+ [Use it.] **Use it.** -> sect190\n+ [Do not wish to use it.] **Do not wish to use it.** -> sect121",
           "// P6: PsiSurge gate 190 (declinable use; 121 fallback open)\n"
           "+ {b7_has_disc(PsiSurge)} [Use Psi-surge.] **Use Psi-surge.** -> sect190\n"
           "+ [Have no Psi-surge, or decline it.] **Have no Psi-surge, or decline it.** -> sect121")],
    117: [("str",
           "+ [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect234\n+ [Do not wish to use it.] **Do not wish to use it.** -> sect325",
           "// P6: Curing gate 234 (declinable use; 325 fallback open)\n"
           "+ {b7_has_disc(Curing)} [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect234\n"
           "+ [Have no Curing, or decline it.] **Have no Curing, or decline it.** -> sect325")],
    31: [("str",
          "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect266\n+ [Do not wish to use it.] **Do not wish to use it.** -> sect40",
          "// P6: Bow honesty (266 RNT shot; fallback covers no-Bow-or-decline per source)\n"
          "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect266\n"
          "+ [Have no Bow, or decline it.] **Have no Bow, or decline it.** -> sect40")],
    197: [("str",
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect266\n+ [Do not wish to use it.] **Do not wish to use it.** -> sect40",
           "// P6: Bow honesty (266 RNT shot; fallback covers no-Bow-or-decline per source)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect266\n"
           "+ [Have no Bow, or decline it.] **Have no Bow, or decline it.** -> sect40")],
    104: [("str",
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect225",
           "// P6: Bow honesty (225 RNT shot; 16/342 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect225")],
    177: [("str",
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect225",
           "// P6: Bow honesty (225 RNT shot; 16/342 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect225")],
    150: [("str",
           "+ {b7_has_disc(Nexus)} [Use it.] **Use it.** -> sect255",
           "// P6: label verb (Nexus use; 310/211 open)\n"
           "+ {b7_has_disc(Nexus)} [Use Nexus.] **Use Nexus.** -> sect255"),
          ("str",
           "+ {pack ? Rope} [A Rope.] **A Rope.** -> sect310",
           "// P6: label verb (Rope use)\n"
           "+ {pack ? Rope} [Use Rope.] **Use Rope.** -> sect310")],
    154: [("str",
           "+ {pack ? Rope} [A Rope.] **A Rope.** -> sect310\n+ [Do not possess a Rope.] **Do not possess a Rope.** -> sect211",
           "// P6: label verb (Rope use; forced 2-way)\n"
           "+ {pack ? Rope} [Use Rope.] **Use Rope.** -> sect310\n"
           "+ [Have no Rope.] **Have no Rope.** -> sect211")],
    208: [("str",
           "+ {pack ? Rope} [A Rope.] **A Rope.** -> sect310\n+ [Do not possess a Rope.] **Do not possess a Rope.** -> sect211",
           "// P6: label verb (Rope use; forced 2-way)\n"
           "+ {pack ? Rope} [Use Rope.] **Use Rope.** -> sect310\n"
           "+ [Have no Rope.] **Have no Rope.** -> sect211")],
    60: [("str",
          "+ {b7_has_sabito == 1} [Some Sabito.] **Some Sabito.** -> sect230\n+ [Do not possess this item.] **Do not possess this item.** -> sect263",
          "// P6: label verb (Sabito use)\n"
          "+ {b7_has_sabito == 1} [Use Sabito.] **Use Sabito.** -> sect230\n"
          "+ [Have no Sabito.] **Have no Sabito.** -> sect263")],
    184: [("str",
           "+ {b7_has_sabito == 1} [Some Sabito.] **Some Sabito.** -> sect230",
           "// P6: label verb (Sabito use; 313/153 open)\n"
           "+ {b7_has_sabito == 1} [Use Sabito.] **Use Sabito.** -> sect230")],
    53: [("str",
          "+ {b7_fireseeds > 0} [Throw it at the plinth.] **Throw it at the plinth.** -> sect157",
          "// P6: label verb (Fireseed referent; gate-held)\n"
          "+ {b7_fireseeds > 0} [Throw Fireseed at plinth.] **Throw Fireseed at plinth.** -> sect157")],
    226: [("str",
           "+ {b7_fireseeds > 0} [Throw it at the plinth.] **Throw it at the plinth.** -> sect157",
           "// P6: label verb (Fireseed referent; gate-held)\n"
           "+ {b7_fireseeds > 0} [Throw Fireseed at plinth.] **Throw Fireseed at plinth.** -> sect157")],
    297: [("str",
           "+ {b7_fireseeds > 0} [Throw it at the plinth.] **Throw it at the plinth.** -> sect157",
           "// P6: label verb (Fireseed referent; gate-held)\n"
           "+ {b7_fireseeds > 0} [Throw Fireseed at plinth.] **Throw Fireseed at plinth.** -> sect157")],
    34: [("str",
          "+ {b7_has_whistle == 1} [A Silver Whistle.] **A Silver Whistle.** -> sect347",
          "// P6: label verb (Whistle use)\n"
          "+ {b7_has_whistle == 1} [Use Silver Whistle.] **Use Silver Whistle.** -> sect347")],
    274: [("str",
           "+ {b7_has_gold_key == 1} [A Gold Key.] **A Gold Key.** -> sect333\n+ [Do not possess this Special Item.] **Do not possess this Special Item.** -> sect54",
           "// P6: label verb (Gold Key use; forced 2-way)\n"
           "+ {b7_has_gold_key == 1} [Use Gold Key.] **Use Gold Key.** -> sect333\n"
           "+ [Have no Gold Key.] **Have no Gold Key.** -> sect54")],
    107: [("str",
           "+ {special ? Firesphere} [A Kalte Firesphere.] **A Kalte Firesphere.** -> sect145",
           "// P6: label verb (Firesphere use)\n"
           "+ {special ? Firesphere} [Use Kalte Firesphere.] **Use Kalte Firesphere.** -> sect145")],
    66: [("str",
          "+ {weapons ? Sword or has_sommerswerd() == 1} [A sword.] **A sword.** -> sect252\n+ [Do not have a sword.] **Do not have a sword.** -> sect263",
          "// P6: label verb (Sword use; gate P5)\n"
          "+ {weapons ? Sword or has_sommerswerd() == 1} [Use Sword.] **Use Sword.** -> sect252\n"
          "+ [Have no Sword.] **Have no Sword.** -> sect263")],
    168: [("str",
           "+ {weapons ? Sword or weapons ? Spear or has_sommerswerd() == 1} [A Sword or a Spear.] **A Sword or a Spear.** -> sect32\n+ [Do not have either of these weapons.] **Do not have either of these weapons.** -> sect263",
           "// P6: label verb (Sword/Spear use; forced 2-way)\n"
           "+ {weapons ? Sword or weapons ? Spear or has_sommerswerd() == 1} [Use Sword or Spear.] **Use Sword or Spear.** -> sect32\n"
           "+ [Have neither weapon.] **Have neither weapon.** -> sect263")],
    25: [("str",
          "+ [From which the Dhax appeared.] **From which the Dhax appeared.** -> sect185",
          "// P6: fragment fix (east tunnel, Dhax clause per source)\n"
          "+ [Enter the east tunnel, from which the Dhax appeared.] **Enter the east tunnel, from which the Dhax appeared.** -> sect185")],
    99: [("str",
          "+ [Decide that the west tunnel would be safer.] **Decide that the west tunnel would be safer.** -> sect323",
          "// P6: label core-action (west tunnel)\n"
          "+ [Enter the west tunnel.] **Enter the west tunnel.** -> sect323")],
    276: [("str",
           "+ [Fire your Bow again.] **Fire your Bow again.** -> sect50",
           "// P6: erase 1 Arrow (aimed shot from 295; 0-safe, loud)\n"
           "~ temp fired276 = b7_use_arrow()\n"
           "{ fired276 == 1:\n"
           "    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n"
           "}\n"
           "// P6: Bow+Arrow gate (50 field shot needs Arrow per equipmnt; 316 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire your Bow again.] **Fire your Bow again.** -> sect50")],
    50: [("str",
          "// P1: win_branch capped3 (<=3->248 slow->160)",
          "// P6: erase 1 Arrow (leader shot from 69/276; 0-safe, loud)\n"
          "~ temp fired50 = b7_use_arrow()\n"
          "{ fired50 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n"
          "}\n"
          "// P1: win_branch capped3 (<=3->248 slow->160)")],
    122: [("str",
           "**Backpack lost with all contents.**",
           "// P6: loud values (Lost + meals, B2/B5 parity)\n"
           "**Lost Backpack with all contents. Meals: {meals}.**")],
}


def prefer_pass(errors):
    """Strip 'Prefer to ' prefix in choice labels (generic, count-verified)."""
    patched, skipped = [], []
    stripped_total = 0
    pat = re.compile(r"^(\s*\+[^\[]*\[)Prefer to ([a-z])")
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, _s, _e in spans:
            knot = knots[sid]
            lines = knot.splitlines(keepends=True)
            changed = 0
            for idx, ln in enumerate(lines):
                m = pat.match(ln)
                if not m:
                    continue
                # Strip in both [..] and **..** (same label text twice),
                # then capitalize the stripped verb in both copies.
                new_ln = ln.replace("Prefer to ", "")
                new_ln = re.sub(r"(\[)([a-z])",
                                lambda mm: mm.group(1) + mm.group(2).upper(),
                                new_ln, count=1)
                new_ln = re.sub(r"(\*\*)([a-z])",
                                lambda mm: mm.group(1) + mm.group(2).upper(),
                                new_ln, count=1)
                if "Prefer to " in new_ln:
                    errors.append(f"sect{sid} prefer-strip failed: {ln.strip()[:100]}")
                    continue
                lines[idx] = PREFER_MARKER + "\n" + new_ln
                changed += 1
            if changed:
                knots[sid] = "".join(lines)
                patched.append(sid)
                stripped_total += changed
                dirty = True
            else:
                skipped.append(sid)
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    if stripped_total != PREFER_EXPECT and not errors:
        # Rerun idempotence: 0 stripped is fine iff markers already present.
        markers = 0
        for fname in CHUNKS:
            markers += read_text(FULL / fname).count(PREFER_MARKER)
        if stripped_total == 0 and markers == PREFER_EXPECT:
            pass
        elif stripped_total != PREFER_EXPECT:
            errors.append(
                f"prefer-strip want {PREFER_EXPECT}, got {stripped_total} "
                f"(markers={markers})")
    # Absolute verify: no choice label may retain the prefix.
    for fname in CHUNKS:
        for ln in read_text(FULL / fname).splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "Prefer to " in s:
                errors.append(f"prefer-strip leftover: {s[:120]}")
                break
    return patched, stripped_total


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B6-P5 shape)."""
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
                marker_line = f"// P6: danger suffix (->sect{tgt} death)\n"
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


def small_pass(errors):
    """Insert small IMAGE at figure position (para-count) + copy PNGs."""
    import json as _json
    import os as _os
    cfg = _json.loads((BOOK07 / "book.json").read_text(encoding="utf-8"))
    mat_env = _os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    src_dir = mat / cfg["materials_dir"] / cfg["source_subdir"]
    copied, missing = [], []
    for i in range(1, 9):
        name = f"small{i}.png"
        src = src_dir / name
        dst = FULL / name
        if not src.exists():
            alt = HERE.parents[1] / "Materials" / cfg["materials_dir"] / cfg["source_subdir"] / name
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
            errors.append(f"small copy {name} failed: {e}")
    if missing:
        errors.append(f"small PNGs missing in {src_dir}: {missing}")

    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, (small_file, k) in sorted(SMALL_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if f"# IMAGE: {small_file}" in knot:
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
                errors.append(f"sect{sid} small insert want {k} prose, got {len(prose_idx)}")
                continue
            insert_at = prose_idx[k - 1] + 1
            marker_line = f"// P6: small illustration {small_file} (figure position, reuse)\n"
            image_line = f"# IMAGE: {small_file}\n"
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


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
    if res is None:
        return 1
    patched, skipped = res
    p_patched, p_stripped = prefer_pass(errors)
    d_patched, d_skipped = danger_pass(errors)
    s_patched, s_skipped, copied = small_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Rules requirements (apply P6 rules patch first).
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("Took Helmet +2 END (Special). END:",
                 "Took Waistcoat +2 END (Special). END:"):
        if need not in rules:
            errors.append(f"rules.ink missing P6 loud '{need}'; apply P6 rules patch first")
    # Sword honesty verify.
    if "has_sommerswerd() == 1" not in tables.get(98, ""):
        errors.append("sect98 Sommerswerd gate missing")
    for sid, tgt in ((298, 151), (287, 218), (259, 151)):
        k = tables.get(sid, "")
        if "weapons ? Sword" not in k or "has_sommerswerd() == 1" not in k:  # P7: accepts BoneSword variant
            errors.append(f"sect{sid} Sword gate missing")
        if f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} divert {tgt} missing")
    if "(with Sword)" not in tables.get(298, ""):
        errors.append("sect298 Sword honesty label missing")
    # Bow/disc gap-closure verify.
    for sid in (69, 295):
        if "b7_bow_held() == 1 and b7_arrows > 0" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow+Arrow gate missing")
        if "Fire Bow (with Arrow)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow honesty label missing")
    for sid in (31, 197, 104, 177):
        if "Fire Bow (with Arrow)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow honesty label missing")
    for sid in (31, 197):
        if "Have no Bow, or decline it." not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow fallback honesty label missing")
    k164 = tables.get(164, "")
    if "b7_has_disc(AnimalControl) and b7_is_primate() == 1" not in k164:
        errors.append("sect164 Animal+Primate gate missing")
    if "+ {b7_bow_held() == 1} [Use Bow.]" not in k164:
        errors.append("sect164 Bow-only gate/label missing")
    if "b7_has_disc(PsiSurge)" not in tables.get(265, "") or "Use Psi-surge." not in tables.get(265, ""):
        errors.append("sect265 PsiSurge gate/label missing")
    if "b7_has_disc(Curing)" not in tables.get(117, ""):
        errors.append("sect117 Curing gate missing")
    if "Use Nexus." not in tables.get(150, ""):
        errors.append("sect150 Nexus verb label missing")
    # Arrow erases verify.
    for sid in (50, 276):
        if "b7_use_arrow()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow erase missing")
        if "Fired 1 Arrow" not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow loud missing")
    if "b7_bow_held() == 1 and b7_arrows > 0" not in tables.get(276, ""):
        errors.append("sect276 re-fire Bow+Arrow gate missing")
    # Label verb verify (spot).
    for sid, want in ((34, "Use Silver Whistle."), (274, "Use Gold Key."),
                      (107, "Use Kalte Firesphere."), (66, "Use Sword."),
                      (168, "Use Sword or Spear."), (150, "Use Rope."),
                      (154, "Use Rope."), (208, "Use Rope."),
                      (60, "Use Sabito."), (184, "Use Sabito."),
                      (53, "Throw Fireseed at plinth."), (226, "Throw Fireseed at plinth."),
                      (297, "Throw Fireseed at plinth."),
                      (25, "Enter the east tunnel, from which the Dhax appeared."),
                      (99, "Enter the west tunnel.")):
        if want not in tables.get(sid, ""):
            errors.append(f"sect{sid} label '{want}' missing")
    for sid, gone in ((34, "[A Silver Whistle.]"), (274, "[A Gold Key.]"),
                      (107, "[A Kalte Firesphere.]"), (66, "[A sword.]"),
                      (168, "[A Sword or a Spear.]"), (25, "[From which the Dhax appeared.]"),
                      (99, "[Decide that the west tunnel would be safer.]")):
        if gone in tables.get(sid, ""):
            errors.append(f"sect{sid} stale label {gone} remains")
    # Vague-label absence (all Use-it legs resolved).
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[Use it.]" in s:
                errors.append(f"sect{sid} vague 'Use it.' remains")
            if s.startswith("+ ") and "[Do not wish to use it.]" in s:
                errors.append(f"sect{sid} vague 'Do not wish to use it.' remains")
    # Label length audit (all knots, choices only).
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m and len(m.group(1)) > 85:
                    errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
    # Nav-label distinctness (touched sids only).
    for sid in sorted(set(patched) | set(PATCHES)):
        txt = tables.get(sid, "")
        if not txt:
            continue
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "-> sect" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    labs.append(m.group(1))
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    # Loud verify.
    if "Meals: {meals}" not in tables.get(122, ""):
        errors.append("sect122 loud values missing")
    # Danger verify (P6 twin + P5 intact).
    for sid, tgt in list(DANGER_MAP.items()) + [(22, 77), (186, 64), (220, 28), (282, 159)]:
        if sid in tables and f"-> sect{tgt}" not in tables[sid]:
            errors.append(f"sect{sid} danger divert {tgt} missing")
        elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    if "**Warning: without a Sword" not in tables.get(66, ""):
        errors.append("sect66 sword notice missing (P5 drift)")
    if "**Warning: opening the doors is fatal" not in tables.get(282, ""):
        errors.append("sect282 doors notice missing (P5 drift)")
    # Small verify: 14 placements, 8 unique.
    small_hits = [sid for sid in SMALL_MAP if sid in tables and "# IMAGE: small" in tables[sid]]
    if len(small_hits) != 14:
        errors.append(f"small placements want 14, got {len(small_hits)} missing={sorted(set(SMALL_MAP) - set(small_hits))}")
    uniq = set()
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small"):
                uniq.add(s.split(":", 1)[1].strip())
    if len(uniq) != 8:
        errors.append(f"small unique want 8, got {len(uniq)}: {sorted(uniq)}")
    illn = sum(1 for _sid, txt in tables.items() for ln in txt.splitlines() if ln.strip().startswith("# IMAGE: ill"))
    if illn != 20:
        errors.append(f"large ills want 20, got {illn}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: prefer stripped={p_stripped} sids={sorted(p_patched)}")
    print(f"p6: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    print(f"p6: small patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/8")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
