#!/usr/bin/env python3
"""P12 review6 (3-way audit fixes) for Book 7 (idempotent, stdlib only).

Fixes Medium + selected Low from P12 audits A/B/C (source-proven,
fuzz-safe via open fallbacks / 0-divert danger+notices).
Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets + markers).

A (mechanics):
- 222 under-damage 2->3 (source lose-2 + another-1).
- 131/32 B7-aware weapon loss (toolkit remove_one_weapon is Kai-WS-only;
  B7 WM +3 needs protection; new b7_remove_one_weapon in rules).

B (content):
- 265/107/287 danger (decline/burn/push deaths unmarked; reverses P5/P6
  skips with P11 precedent: pursuit/puzzle does not telegraph death).
- 66 notice fatal wording (source 263 drowning; keeps QA substring).
- 257 evade-death notice (ev3->64 death untelegraphed in mechanic UI).
- 252 label verb (abandon-door action; P6 verb honesty).
- 5/27/43/79 comment hygiene (P2 stale lines fixed, markers kept).

C (docs): edited manually (README chain, tools-README, qa_config danger
14 keys/16 legs + notice3, book.json pipeline, decisions, TOOLCHAIN).

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P12:` skip explicit ops.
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

MARKER = "// P12:"

PATCHES = {
    222: [("str",
          "~ lw_end = lw_end - 2\n// P7: loud actual-delta",
          "~ lw_end = lw_end - 3\n// P12: 2+1 whip total (source lose-2 + another-1)\n// P7: loud actual-delta"),
          ("str",
          "**Lost 2 END. (END: {lw_end})**",
          "**Lost 3 END. (END: {lw_end})**")],
    131: [("str",
          "~ temp _w131 = remove_one_weapon()",
          "// P12: B7-aware loss (protect WM +3)\n~ temp _w131 = b7_remove_one_weapon()")],
    32: [("str",
          "~ temp _w32 = remove_one_weapon()",
          "// P12: B7-aware loss (protect WM +3)\n~ temp _w32 = b7_remove_one_weapon()")],
    265: [("str",
          "+ [Have no Psi-surge, or decline it.] **Have no Psi-surge, or decline it.** -> sect121",
          "// P12: danger decline->121 death (Psi-use 190 safe)\n+ [Have no Psi-surge, or decline it (Danger!).] **Have no Psi-surge, or decline it (Danger!).** -> sect121")],
    107: [("str",
          "+ {(pack ? Torch and pack ? Tinderbox) or b7_has_lantern == 1} [Try to burn your way free.] **Try to burn your way free.** -> sect51",
          "// P12: danger burn->51 death (gated-trap reverses P5/P6 skip)\n+ {(pack ? Torch and pack ? Tinderbox) or b7_has_lantern == 1} [Try to burn your way free (Danger!).] **Try to burn your way free (Danger!).** -> sect51")],
    287: [("str",
          "+ [Push through the bubbles and continue along the passage beyond.] **Push through the bubbles and continue along the passage beyond.** -> sect84",
          "// P12: danger push->84 death (pursuit does not telegraph bubbles)\n+ [Push through the bubbles and continue along the passage beyond (Danger!).] **Push through the bubbles and continue along the passage beyond (Danger!).** -> sect84")],
    66: [("str",
          "// P5: entry notice (!Sword, 0 divert)",
          "// P5: entry notice (!Sword, 0 divert)\n// P12: fatal wording (source 263 drowning death; keeps without-a-Sword QA)"),
          ("str",
          "**Warning: without a Sword the lock cannot be opened.**",
          "**Warning: without a Sword you will drown (fatal).**")],
    257: [("str",
          '-> combat_temp("Invisible Whipmaster", 24, 26, 1, 3, 0, delta257, 99) ->',
          '// P12: entry notice (evade->64 death, 0 divert)\n**Warning: evading leads back to death.**\n-> combat_temp("Invisible Whipmaster", 24, 26, 1, 3, 0, delta257, 99) ->')],
    252: [("str",
          "+ [Only the statue offers any hope of escaping from this chamber.] **Only the statue offers any hope of escaping from this chamber.** -> sect168",
          "// P12: label verb (abandon-door action; P6 verb honesty)\n+ [Abandon the door and examine the statue.] **Abandon the door and examine the statue.** -> sect168")],
    5: [("str",
          "// P2: eat-or--3 (Hunt N/A indoors; Alether/heal suite P3)",
          "// P2: eat-or--3 (Hunt N/A superseded P3 unconditional)\n// P12: comment hygiene (P2 Hunt-N/A stale fixed)")],
    27: [("str",
          "// P2: Psi-screen pre-combat gate (declinable; P1 post-combat choice removed below)",
          "// P2: Psi-screen pre-combat gate (forced auto P10; declinable superseded)\n// P12: comment hygiene (P2 declinable stale fixed)")],
    43: [("str",
          "// P2: Blue Pills identify to Sabito (same Backpack slot; fresh grant if room)",
          "// P2: Blue Pills identify to Sabito (same slot; fresh-grant superseded P11 convert-only)\n// P12: comment hygiene (P2 fresh-grant stale fixed)")],
    79: [("str",
          "// P2: Bow gate 328 (held; arrows 0-safe at RNT) + evade leg 241 open",
          "// P2: Bow gate 328 (held superseded P5 held+arrow; evade 241 open)\n// P12: comment hygiene (P2 held-only stale fixed)")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P12 marker (bug)",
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
    checks = {
        222: "lw_end - 3",
        131: "b7_remove_one_weapon()",
        32: "b7_remove_one_weapon()",
        265: "decline it (Danger!)",
        107: "burn your way free (Danger!)",
        287: "passage beyond (Danger!)",
        66: "you will drown (fatal)",
        257: "evading leads back to death",
        252: "Abandon the door and examine the statue",
        5: "superseded P3 unconditional",
        27: "forced auto P10",
        43: "superseded P11 convert-only",
        79: "superseded P5 held+arrow",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P12 verify missing '{frag}'")
    # 222 must have no stale -2
    if "Lost 2 END" in tables.get(222, ""):
        errors.append("sect222 still has Lost 2 END (should be 3)")
    # 66 must keep QA substring
    if "without a Sword" not in tables.get(66, ""):
        errors.append("sect66 lost QA substring 'without a Sword'")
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
    print(f"p12: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p12: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
