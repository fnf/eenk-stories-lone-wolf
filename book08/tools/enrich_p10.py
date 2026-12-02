#!/usr/bin/env python3
"""P10 review (Audit A/B/C fixes) for Book 8 (idempotent, stdlib only).

Source-proven, fuzz-safe via open fallbacks / 0-safe consumes / 0-divert
loud+notices. Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets + markers).

Discipline gates (21, all open fallbacks, labels already honest):
- Div single 12/84/85/163/174/217/249/336, Path 58/136, Invis 61,
  Animal 198, Hunt 301, Psi-screen 2/238, Psi-surge+Primate 49,
  Psi-screen+Tutelary 73, Path+Tutelary 138, Nexus+Primate 300,
  Animal+Primate 307, Div-or-Tutelary 72.
Item gates (4 + 305 + 214 labels):
- 123 Fireseed->81 + noun label, 194 light->283 + Lantern noun,
  204 Map->22 + noun label, 305 Bow+2Arrows pre-gate (164 skips combat,
  else fight->231 only; P1 win->247 stale fixed; 2-arrow 0-safe loud),
  214 edged/blunt labels fixed (weapon gates deferred, softlock risk).
Story flag (1):
- 262 sets b8_met_jako + loud, 130 gates 329 + fallback rewrite.
Notice (1):
- 258 Helghast entry notice (211 parity, 0 divert).
Shop/caps (2):
- 168 arrows 2-per-1C + quiver-required + 6/quiver cap + 2nd quiver,
  Bow rebuy blocked when held; 201 +3 arrows capped + quiver-required.
Heal (generic):
- Append jar offer_b8_laumspur8_drink to all 37 win-only post-combat
  chains (P3 gap, 0 calls before).
Stale comments (0):
- 125/127/317 P2 lines already carry P9 superseded notes (verified);
  no action.

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops; generic jar
skips knots already containing jar offer.
Fails loudly (exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P10:"

DIV = "{b8_has_disc(Divination)}"
PATH = "{b8_has_disc(Pathsmanship)}"
INVIS = "{b8_has_disc(Invisibility)}"
ANIMAL = "{b8_has_disc(AnimalControl)}"
HUNT = "{b8_has_disc(Huntmastery)}"
PSIS = "{b8_has_disc(PsiScreen)}"
PSIU = "{b8_has_disc(PsiSurge)}"
NEXUS = "{b8_has_disc(Nexus)}"
PRIM = "b8_is_primate() == 1"
TUTE = "b8_is_tutelary() == 1"

def gate_regex(target, cond, note):
    # Match ungated choice to target, preserve label, add gate + marker.
    # Ungated: "+ [label] **label** -> sectT". Gated: "+ {cond} [label]...".
    pat = r"\+ \[([^\]]*)\] \*\*(.*?)\*\* -> sect%d\n" % target
    rep = "// P10: %s\n+ %s [\\1] **\\2** -> sect%d\n" % (note, cond, target)
    return ("regex", pat, rep)

PATCHES = {
    # Div single (8)
    12: [gate_regex(341, DIV, "Div gate 341 (122 open)")],
    84: [gate_regex(341, DIV, "Div gate 341 (122 open)")],
    85: [gate_regex(94, DIV, "Div gate 94 (298 open)")],
    163: [gate_regex(341, DIV, "Div gate 341 (122 open)")],
    174: [gate_regex(93, DIV, "Div gate 93 (128 open)")],
    217: [gate_regex(93, DIV, "Div gate 93 (128 open)")],
    249: [gate_regex(76, DIV, "Div gate 76 (221 open)")],
    336: [gate_regex(343, DIV, "Div gate 343 (190 open)")],
    # Single disciplines (7)
    58: [gate_regex(108, PATH, "Path gate 108 (335 open)")],
    136: [gate_regex(256, PATH, "Path gate 256 (342 open)")],
    61: [gate_regex(95, INVIS, "Invis gate 95 (210 open)")],
    198: [gate_regex(279, ANIMAL, "Animal gate 279 (241 open)")],
    301: [gate_regex(148, HUNT, "Hunt gate 148 (290/177 open)")],
    2: [gate_regex(116, PSIS, "Psi-screen gate 116 (315/177 open)")],
    238: [gate_regex(186, PSIS, "Psi-screen gate 186 (230 open)")],
    # Ranked/OR (6)
    49: [gate_regex(84, "{b8_has_disc(PsiSurge) and %s}" % PRIM, "Psi-surge+Primate gate 84 (257 open)")],
    73: [gate_regex(23, "{b8_has_disc(PsiScreen) and %s}" % TUTE, "Psi-screen+Tutelary gate 23 (325 open)")],
    138: [gate_regex(203, "{b8_has_disc(Pathsmanship) and %s}" % TUTE, "Path+Tutelary gate 203 (36/300 open)")],
    300: [gate_regex(326, "{b8_has_disc(Nexus) and %s}" % PRIM, "Nexus+Primate gate 326 (105/123 open)")],
    307: [gate_regex(45, "{b8_has_disc(AnimalControl) and %s}" % PRIM, "Animal+Primate gate 45 (155 open)")],
    72: [gate_regex(270, "{b8_has_disc(Divination) or %s}" % TUTE, "Div-or-Tutelary gate 270 (32/41 open)")],
    # 123 Fireseed + noun label
    123: [("str",
          "+ [Scare them with it.] **Scare them with it.** -> sect81",
          "// P10: Fireseed gate 81 + noun label (339/105 open)\n+ {b8_fireseeds > 0} [Scare them with a Fireseed.] **Scare them with a Fireseed.** -> sect81")],
    # 194 light + Lantern noun
    194: [("str",
          "+ [A Torch and Tinderbox, or a Kalte Firesphere.] **A Torch and Tinderbox, or a Kalte Firesphere.** -> sect283",
          "// P10: light gate 283 + Lantern noun (118/152 open)\n+ {b8_has_light() == 1} [Use a light (Torch, Lantern, or Firesphere).] **Use a light (Torch, Lantern, or Firesphere).** -> sect283")],
    # 204 Map + noun label
    204: [("str",
          "+ [Consult it before choosing any of the following options.] **Consult it before choosing any of the following options.** -> sect22",
          "// P10: Map gate 22 + noun label (327/78/14 open)\n+ {b8_has_tharro_map == 1} [Consult your Map of Tharro.] **Consult your Map of Tharro.** -> sect22")],
    # 214 labels (gates deferred, taxonomy+Mace ambiguity + softlock risk)
    214: [("str",
          "+ [Dagger, Axe, Spear, Short Sword, or Broadsword).] **Dagger, Axe, Spear, Short Sword, or Broadsword).** -> sect235",
          "// P10: edged label fix (gates deferred, both open)\n+ [Use an edged weapon (Dagger, Axe, Spear, Sword, or Broadsword).] **Use an edged weapon (Dagger, Axe, Spear, Sword, or Broadsword).** -> sect235"),
          ("str",
          "+ [Warhammer, Quarterstaff, or Bow).] **Warhammer, Quarterstaff, or Bow).** -> sect187",
          "// P10: blunt label fix (gates deferred, both open)\n+ [Use a blunt weapon (Warhammer, Quarterstaff, or Bow).] **Use a blunt weapon (Warhammer, Quarterstaff, or Bow).** -> sect187")],
    # 262 flag set + 130 gate
    262: [("str",
          "// P2: gold FP (Tadia price lore, no txn; single 318)\n-> sect318",
          "// P10: met-Jako flag (130 recall)\n~ b8_met_jako = 1\n**Met Jako.**\n// P2: gold FP (Tadia price lore, no txn; single 318)\n-> sect318")],
    130: [("str",
          "+ [Met Jako.] **Met Jako.** -> sect329",
          "// P10: met-Jako gate 329 (193 open)\n+ {b8_met_jako == 1} [Met Jako.] **Met Jako.** -> sect329"),
          ("str",
          "+ [Not.] **Not.** -> sect193",
          "// P10: fallback rewrite (have-not honesty)\n+ [Have not met Jako.] **Have not met Jako.** -> sect193")],
    # 258 notice (211 parity)
    258: [("str",
          "**Lost 8 END. (END: {lw_end})**\n+ [Try to avoid the missile by diving aside at the last possible moment.]",
          "**Lost 8 END. (END: {lw_end})**\n// P10: entry notice (Helghast immune, 0 divert)\n**Warning: hand weapons cannot harm the Helghast.**\n+ [Try to avoid the missile by diving aside at the last possible moment.]")],
    # 168 shop: arrows 2-per-1C + quiver + cap, quiver 2nd, Bow rebuy block
    168: [("str",
          "+ {gold >= 1 and b8_arrows < 12} [Buy 1 Arrow (1C).] **Buy 1 Arrow (1C).** ->\n    ~ gold = gold - 1\n    ~ b8_arrows = b8_arrows + 1\n    **Bought Arrow. Arrows: {b8_arrows}. Gold: {gold}.**",
          "// P10: arrows 2-per-1C + quiver + 6/quiver cap (P2 1C single superseded)\n+ {gold >= 1 and b8_has_quiver >= 1 and b8_arrows + 2 <= b8_has_quiver * 6} [Buy 2 Arrows (1C).] **Buy 2 Arrows (1C).** ->\n    ~ gold = gold - 1\n    ~ b8_arrows = b8_arrows + 2\n    **Bought 2 Arrows. Arrows: {b8_arrows}. Gold: {gold}.**"),
          ("str",
          "+ {gold >= 3 and b8_has_quiver == 0} [Buy Quiver (3C).] **Buy Quiver (3C).** ->\n    ~ gold = gold - 3\n    ~ b8_has_quiver = 1",
          "// P10: 2nd quiver for 7-12 (P2 single superseded)\n+ {gold >= 3 and b8_has_quiver < 2} [Buy Quiver (3C).] **Buy Quiver (3C).** ->\n    ~ gold = gold - 3\n    ~ b8_has_quiver = b8_has_quiver + 1"),
          ("str",
          "+ {gold >= 8 and b8_weapons_total() < 2} [Buy Bow (8C).] **Buy Bow (8C).** ->",
          "// P10: Bow rebuy blocked when held\n+ {gold >= 8 and b8_has_bow == 0 and b8_weapons_total() < 2} [Buy Bow (8C).] **Buy Bow (8C).** ->")],
    # 201 arrows capped + quiver
    201: [("str",
          "// P2: loot Sword/Bow/3Arrows/2Meals (lever flavor)\n-> b8_offer_weapon(Sword) ->\n-> b8_offer_bow ->\n~ b8_arrows = b8_arrows + 3\n**Took 3 Arrows. Arrows: {b8_arrows}.**",
          "// P10: arrows capped + quiver (P2 uncapped superseded)\n// P2: loot Sword/Bow/3Arrows/2Meals (lever flavor)\n-> b8_offer_weapon(Sword) ->\n-> b8_offer_bow ->\n{ b8_has_quiver >= 1 and b8_arrows < b8_has_quiver * 6:\n    ~ temp space201 = b8_has_quiver * 6 - b8_arrows\n    { space201 > 3:\n        ~ space201 = 3\n    }\n    ~ b8_arrows = b8_arrows + space201\n    **Took {space201} Arrows. Arrows: {b8_arrows}.**\n}\n{ b8_has_quiver == 0:\n    **No Quiver: left the Arrows.**\n}")],
    # 305 pre-Bow gate (full knot rewrite from P1 marker)
    305: [("str",
          "// P1: verified (win->247)\n-> combat(\"Hunting Dogs\", 15, 25, 0, 0, 0) ->\n~ end_section_healing(1)\n// P3: offer healing+laumspur+flask+rendalim+tincture+alether post-combat (win-only)\n{combat_result == \"win\" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n-> offer_b8_flask ->\n-> offer_b8_rendalim ->\n-> offer_b8_tincture ->\n-> offer_b8_alether ->\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n+ [Use them.] **Use them.** -> sect164\n+ [Win the combat.] **Win the combat.** -> sect231",
          "// P1: verified (win->231; 247 stale fixed P10)\n// P10: Bow+2Arrows pre-gate (164 skips 305 combat; else fight->231 only)\n{ b8_bow_held() == 1 and b8_arrows >= 2:\n    ~ temp fired305a = b8_use_arrow()\n    ~ temp fired305b = b8_use_arrow()\n    **Fired 2 Arrows. Arrows: {b8_arrows}.**\n    -> sect164\n- else:\n    -> combat(\"Hunting Dogs\", 15, 25, 0, 0, 0) ->\n    ~ end_section_healing(1)\n    {combat_result == \"win\" and lw_dead == 0:\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> offer_b8_flask ->\n    -> offer_b8_rendalim ->\n    -> offer_b8_tincture ->\n    -> offer_b8_laumspur8_drink ->\n    -> offer_b8_alether ->\n    }\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    {\n    - combat_result == \"dead\":\n        -> game_over\n    }\n    -> sect231\n}")],
    # Stale P2 comments: none (125/127/317 already carry P9 superseded notes).
}


def generic_jar():
    """Append jar offer to all win-only post-combat chains missing it."""
    patched = 0
    for fname in CHUNKS:
        fp = FULL / fname
        text = read_text(fp)
        head, spans = split_knots(text)
        out = text
        # Process spans reverse to keep offsets stable (re-read each time).
        for sid, s, e in sorted(spans, reverse=True):
            knot = out[s:e]
            if "-> offer_b8_tincture ->" in knot and "offer_b8_laumspur8_drink" not in knot:
                nknot = knot.replace(
                    "-> offer_b8_tincture ->\n-> offer_b8_alether ->",
                    "-> offer_b8_tincture ->\n// P10: jar post-combat (P3 gap)\n-> offer_b8_laumspur8_drink ->\n-> offer_b8_alether ->",
                    1)
                if nknot != knot:
                    out = out[:s] + nknot + out[e:]
                    patched += 1
        if out != text:
            write_text(fp, out)
    return patched


def main():
    errors = []
    patches = dict(PATCHES)
    # P13: skip superseded knots (later pass rewrote + dropped P10 marker; C-M1)
    _sup = set()
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            if _sid in patches and MARKER not in _text[_s:_e] and any(
                    m in _text[_s:_e] for m in ("// P11:", "// P12:", "// P13:")):
                _sup.add(_sid)
    patches = {k: v for k, v in patches.items() if k not in _sup}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        return 1
    patched, skipped = res
    # Generic jar (37 chains incl 305 already? 305 rewrite includes jar, skipped).
    try:
        jar_n = generic_jar()
    except Exception as ex:  # noqa: BLE001
        errors.append(f"generic jar failed: {ex}")
        jar_n = 0
    print(f"p10: generic jar chains patched={jar_n}")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = {
        2: "b8_has_disc(PsiScreen)",
        12: "b8_has_disc(Divination)",
        49: "b8_is_primate",
        58: "b8_has_disc(Pathsmanship)",
        61: "b8_has_disc(Invisibility)",
        72: "b8_is_tutelary",
        73: "b8_is_tutelary",
        123: "Scare them with a Fireseed",
        130: "b8_met_jako",
        138: "b8_is_tutelary",
        194: "b8_has_light",
        198: "b8_has_disc(AnimalControl)",
        201: "space201",
        204: "b8_has_tharro_map",
        214: "edged weapon",
        249: "b8_has_disc(Divination)",
        258: "hand weapons cannot harm the Helghast",
        262: "b8_met_jako = 1",
        300: "b8_is_primate",
        301: "b8_has_disc(Huntmastery)",
        305: "fired305a",
        307: "b8_is_primate",
        168: "Buy 2 Arrows",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P10 verify missing '{frag}'")
    # Jar present in all combat knots (37 incl 305).
    for sid in (8, 13, 30, 38, 40, 41, 47, 52, 74, 88, 101, 106, 110, 155, 159, 162, 164, 169, 183, 199, 205, 231, 233, 241, 251, 252, 257, 265, 287, 298, 305, 308, 313, 323, 333, 339, 346):
        if sid in tables and "offer_b8_laumspur8_drink" not in tables[sid]:
            errors.append(f"sect{sid} jar offer missing (generic)")
    # Danger preserved (9 legs) + notices (211/283 old, 258 new).
    for sid, tgt in ((31, 237), (132, 263), (142, 21), (211, 75), (216, 21), (258, 75), (283, 165), (337, 200), (344, 21)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P10 must preserve)")
    for sid, frag in ((211, "hand weapons cannot harm"), (283, "calling to the dwarf is fatal"), (258, "hand weapons cannot harm the Helghast")):
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} notice missing '{frag}'")
    # No-divert-change audit for gated sids (fan-out preserved; 305 164/231 kept).
    expect_divs = {2: [116, 315, 177], 12: [122, 341], 49: [84, 257], 58: [108, 335],
                   61: [95, 210], 72: [270, 32, 41], 73: [23, 325], 84: [122, 341],
                   85: [94, 298], 123: [81, 105, 339], 130: [329, 193], 136: [256, 342],
                   138: [36, 203, 300], 163: [122, 341], 168: [264, 304], 174: [93, 128],
                   194: [283, 118, 152], 198: [241, 279], 201: [259], 204: [22, 327, 78, 14],
                   214: [187, 235], 217: [93, 128], 238: [186, 230], 249: [76, 221],
                   258: [27, 75], 262: [318], 300: [105, 123, 326], 301: [148, 177, 290],
                   305: [164, 231], 307: [45, 155], 336: [190, 343]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
    for sid in sorted(set(patched) | set(PATCHES)):
        txt = tables.get(sid, "")
        if not txt:
            continue
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                mm = re.search(r"\[([^\]]*)\]", s)
                if mm:
                    if mm.group(1) != "Continue.":
                        labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped) | _sup
    skipped = sorted(set(skipped) | _sup)
    missing = report_missing(patches, seen, errors)
    print(f"p10: explicit patched={sorted(patched)} skipped={skipped} superseded={sorted(_sup)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
