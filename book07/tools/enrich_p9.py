#!/usr/bin/env python3
"""P9 review3 (3-way audit fixes) for Book 7 (idempotent, stdlib only).

Fixes Med + selected Low from P9 audits A/B/C (source-proven, fuzz-safe
via open fallbacks). Section numbers, stat numbers and Ink code templates
only. Match patterns avoid prose (Ink code context + divert targets).

B (content gates):
- 135 Div gate 57 + 187 Div gate 205 + 239 Path gate 251 (forced 3-way;
  open fallbacks; P7 info-only deferred, Audit B proves new divert).

A (mechanics):
- 241 floor display (Curing 0->-1 shows -1; loss logic unchanged).
- 131 Bow fallback (Bow-only hero loses Bow; arrows kept in quiver).
- Rules: b7_restore_weapons quiver cap6 (15 additive merge safety).

B (labels/loud):
- 107 label Sword noun (with-sword source; 298/259 parity).
- 59/104 loud END value (flavor kept + actual END).

C (docs): edited manually (README/TOOLCHAIN hash algo, P3 counts,
eenk wording); no QA gate change (expects 39/40/21, danger5/notice2,
MC ALLOW11 unchanged).

Requires book07/rules.ink P9 (restore cap6) before inklecate.
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P9:` skip explicit ops.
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
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks
RULES = BOOK07 / "rules.ink"

MARKER = "// P9:"

PATCHES = {
    135: [("str",
          "+ [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect57",
          "// P9: Div gate 57 (forced 3-way; 203/325 open)\n+ {b7_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect57")],
    187: [("str",
          "+ [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect205",
          "// P9: Div gate 205 (forced 3-way; Bow79/95 open)\n+ {b7_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect205")],
    239: [("str",
          "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect251",
          "// P9: Path gate 251 (forced 3-way; 82/30 open)\n+ {b7_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect251")],
    241: [("str",
          "// P1: cost roll Curing-1 floor0 (single->277)\n~ temp roll = roll_rnt()\n{ b7_has_disc(Curing):\n    ~ roll = roll - 1\n}\n**You pick {roll}.**",
          "// P1: cost roll Curing-1 floor0 (single->277)\n// P9: floor display (Curing 0->-1 shows -1; loss unchanged)\n~ temp roll = roll_rnt()\n{ b7_has_disc(Curing):\n    ~ roll = roll - 1\n}\n{ roll < 0:\n    ~ roll = 0\n}\n**You pick {roll}.**")],
    131: [("str",
          "~ temp _w131 = remove_one_weapon()\n{ _w131 == 1:\n    **Weapon lost. Weapons: {weapons}.**\n}",
          "~ temp _w131 = remove_one_weapon()\n{ _w131 == 1:\n    **Weapon lost. Weapons: {weapons}.**\n}\n// P9: Bow counts as weapon for loss (Bow-only hero; arrows kept)\n{ _w131 == 0 and b7_has_bow == 1:\n    ~ b7_has_bow = 0\n    **Lost Bow. (Arrows kept: {b7_arrows}.)**\n}")],
    107: [("str",
          "// P7: BoneSword counts as sword\n+ {weapons ? Sword or weapons ? BoneSword or has_sommerswerd() == 1} [Try to cut your way out of the bubble.] **Try to cut your way out of the bubble.** -> sect26",
          "// P7: BoneSword counts as sword\n// P9: label Sword noun (with-sword source; 298/259 parity)\n+ {weapons ? Sword or weapons ? BoneSword or has_sommerswerd() == 1} [Cut your way out of the bubble with your sword.] **Cut your way out of the bubble with your sword.** -> sect26")],
    59: [("str",
         "{ b7_has_disc(Nexus) == 0 or b7_is_primate() == 0:\n    ~ lw_end = lw_end - 3\n    **Suffocating heat: -3 END.**",
         "// P9: loud END value (flavor kept)\n{ b7_has_disc(Nexus) == 0 or b7_is_primate() == 0:\n    ~ lw_end = lw_end - 3\n    **Suffocating heat: -3 END. (END: {lw_end})**")],
    104: [("str",
          "{ b7_has_disc(Nexus) == 0:\n    ~ lw_end = lw_end - 3\n    **Scorching sand: -3 END.**",
          "// P9: loud END value (flavor kept)\n{ b7_has_disc(Nexus) == 0:\n    ~ lw_end = lw_end - 3\n    **Scorching sand: -3 END. (END: {lw_end})**")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    if "// P9: quiver cap 6" not in rules:
        errors.append("rules.ink missing P9 restore cap6; apply P9 rules patch first")
    checks = {
        135: "{b7_has_disc(Divination)}",
        187: "-> sect205",
        239: "{b7_has_disc(Pathsmanship)}",
        241: "{ roll < 0:",
        131: "b7_has_bow == 1",
        107: "with your sword",
        59: "Suffocating heat: -3 END. (END:",
        104: "Scorching sand: -3 END. (END:",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P9 verify missing '{frag}'")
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
                    labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p9: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
