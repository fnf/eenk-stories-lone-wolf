#!/usr/bin/env python3
"""P10 review4 (3-way audit fixes) for Book 7 (idempotent, stdlib only).

Fixes High + selected Medium/Low from P10 audits A/B/C (source-proven,
fuzz-safe). Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets + markers).

A (mechanics H3 single-choice softlock):
- 27 forced Psi-screen auto-divert (source mandates 38; choice forced all,
  softlocked none; auto-divert fixes both).
- 178 Fireseed declinable fallback+gather (optional use; forced-with fixed).
- 221 Invis declinable fallback+gather (may-evade anytime; forced-with fixed).

B (content M3 danger/loud):
- 250 stairs->300 + 200/309/315 dive->254 danger suffix (free-choice deaths,
  unmarked; 0-divert, <=85).
- 5 meal loud END value (No-Meal -3 shows END).
- 270 label verb + Have-no fallback (274 parity).
- 314/196 stale arrow comments, 124 safe-by-context + 180 0-cost comments.

C (docs): edited manually (eenk size, README path); QA danger 5->9.

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops.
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

MARKER = "// P10:"

PATCHES = {
    27: [("str",
          "// P2: Psi-screen pre-combat gate (declinable; P1 post-combat choice removed below)\n+ { b7_has_disc(PsiScreen) } [Use Psi-screen.] **Use Psi-screen.** -> sect38",
          "// P2: Psi-screen pre-combat gate (declinable; P1 post-combat choice removed below)\n// P10: forced auto-divert (single-choice softlock fix; source mandates 38)\n{ b7_has_disc(PsiScreen):\n    -> sect38\n}")],
    178: [("str",
          "// P2: Fireseed pre-combat gate (declinable; consume at 191)\n+ { b7_fireseeds > 0 } [Use a Fireseed.] **Use a Fireseed.** -> sect191",
          "// P2: Fireseed pre-combat gate (declinable; consume at 191)\n// P10: declinable fallback+gather (single-choice softlock fix)\n+ { b7_fireseeds > 0 } [Use a Fireseed.] **Use a Fireseed.** -> sect191\n+ [Fight without a Fireseed.] **Fight without a Fireseed.** -> fight178\n- (fight178)")],
    221: [("str",
          "// P1: Zagothal 29/28 + Invis free-evade (fight ev2->229 win->271; Invis->70; Bow N/A melee)\n+ { b7_has_disc(Invisibility) } [Evade without fighting.] **Evade without fighting.** -> sect70",
          "// P1: Zagothal 29/28 + Invis free-evade (fight ev2->229 win->271; Invis->70; Bow N/A melee)\n// P10: declinable fallback+gather (single-choice softlock fix)\n+ { b7_has_disc(Invisibility) } [Evade without fighting.] **Evade without fighting.** -> sect70\n+ [Fight the Zagothal.] **Fight the Zagothal.** -> fight221\n- (fight221)")],
    250: [("str",
          "+ [Fight your way up the stairs to the prison cell complex level.] **Fight your way up the stairs to the prison cell complex level.** -> sect300",
          "// P10: danger suffix (->sect300 death)\n+ [Fight your way up the stairs to the prison cell complex level (Danger!).] **Fight your way up the stairs to the prison cell complex level (Danger!).** -> sect300")],
    200: [("str",
          "+ [Dive from the cliff into the water far below.] **Dive from the cliff into the water far below.** -> sect254",
          "// P10: danger suffix (->sect254 death)\n+ [Dive from the cliff into the water far below (Danger!).] **Dive from the cliff into the water far below (Danger!).** -> sect254")],
    309: [("str",
          "+ [Climb up the rocks and dive into the lake.] **Climb up the rocks and dive into the lake.** -> sect254",
          "// P10: danger suffix (->sect254 death)\n+ [Climb up the rocks and dive into the lake (Danger!).] **Climb up the rocks and dive into the lake (Danger!).** -> sect254")],
    315: [("str",
          "+ [Dive from the cliff into the water far below.] **Dive from the cliff into the water far below.** -> sect254",
          "// P10: danger suffix (->sect254 death)\n+ [Dive from the cliff into the water far below (Danger!).] **Dive from the cliff into the water far below (Danger!).** -> sect254")],
    5: [("str",
        "{ ate5 == 0:\n    **No Meal: -3 END.**\n}",
        "{ ate5 == 0:\n    // P10: loud END value\n    **No Meal: -3 END. (END: {lw_end})**\n}")],
    314: [("str",
          "// P2: bow-shot hit consumes 1 Arrow (0-safe) + P1 ev-any kept",
          "// P2: bow-shot hit consumes 1 Arrow (0-safe) + P1 ev-any kept\n// P10: 0-erase (175 RNT already counts shot; 19 twin parity, P2 line stale)")],
    196: [("str",
          "// P2: missed Arrow lost (0-safe) + nav 342/16 kept (pre-branch evade)",
          "// P2: missed Arrow lost (0-safe) + nav 342/16 kept (pre-branch evade)\n// P10: 0-erase (225 RNT already counts shot; 112 twin parity, P2 line stale)")],
    270: [("str",
          "+ {b7_has_skeleton_key == 1} [A Skeleton Key.] **A Skeleton Key.** -> sect207\n+ [Do not have this Special Item.] **Do not have this Special Item.** -> sect242",
          "// P10: label verb + Have-no fallback (274 parity)\n+ {b7_has_skeleton_key == 1} [Use Skeleton Key.] **Use Skeleton Key.** -> sect207\n+ [Have no Skeleton Key.] **Have no Skeleton Key.** -> sect242")],
    124: [("str",
          "+ [Use your mastery of Nexus in this way.] **Use your mastery of Nexus in this way.** -> sect279",
          "// P10: safe-by-context (sole inbound 68 Nexus leg; all arrivals have Nexus)\n+ [Use your mastery of Nexus in this way.] **Use your mastery of Nexus in this way.** -> sect279")],
    180: [("str",
          "-> sect236",
          "// P10: 0-cost both legs (no numeric loss in source; Psi exemption note)\n-> sect236")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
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
        27: "-> sect38",
        178: "- (fight178)",
        221: "- (fight221)",
        250: "(Danger!).]",
        200: "(Danger!).]",
        309: "(Danger!).]",
        315: "(Danger!).]",
        5: "No Meal: -3 END. (END:",
        314: "19 twin parity",
        196: "112 twin parity",
        270: "Have no Skeleton Key",
        124: "safe-by-context",
        180: "0-cost both legs",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P10 verify missing '{frag}'")
    # 27 must have no Psi-screen choice (auto-divert)
    if "+ { b7_has_disc(PsiScreen)" in tables.get(27, ""):
        errors.append("sect27 still has Psi-screen choice (should be auto-divert)")
    # 178/221 must have fallback + gather
    for sid, fb in ((178, "Fight without a Fireseed"), (221, "Fight the Zagothal")):
        if fb not in tables.get(sid, ""):
            errors.append(f"sect{sid} P10 fallback missing '{fb}'")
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
    print(f"p10: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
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
