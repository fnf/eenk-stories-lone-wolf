#!/usr/bin/env python3
"""P11 review5 (3-way audit fixes) for Book 7 (idempotent, stdlib only).

Fixes Medium + selected Low from P11 audits A/B/C (source-proven,
fuzz-safe via open fallbacks / declinable offers / 0-divert danger).
Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets + markers).

A (mechanics):
- 214 Nexus weaponless waive (source need-not-deduct-any; toolkit unarmed
  -4 persists when weapons empty; suppress when Nexus + no Sword).

B (content):
- 43 convert-only Sabito (source assumes pills from 227; no free grant).
- 161/236 rack Spear/Broadsword offers (equipmnt found-weapon rule;
  333 parity; Path stays ungated info-only P7/P10 precedent).
- 2/46 danger both arches (163 jadin + 349 ruby both source deaths;
  safe wall/disc legs unmarked; 0-divert, <=85).
- 314/196/232 comment hygiene (P2 consume wording fixed; 0-erase kept).

C (docs): edited manually (README chain, tools-README, rules B6 marker,
converter newline, qa_config fuzz, TOOLCHAIN path); QA danger 9->11 keys
(13 legs).

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P11:` skip explicit ops.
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

MARKER = "// P11:"

PATCHES = {
    214: [("str",
          "{ b7_has_disc(Nexus) == 0:\n    ~ b7_force_unarmed = 1\n}",
          "{ b7_has_disc(Nexus) == 0:\n    ~ b7_force_unarmed = 1\n}\n// P11: Nexus weaponless waive (source need-not-deduct-any; toolkit -4 persists when empty)\n{ b7_has_disc(Nexus) == 1 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:\n    ~ suppress_unarmed = 1\n}")],
    43: [("str",
          "// P2: Blue Pills identify to Sabito (same Backpack slot; fresh grant if room)\n{ b7_has_bluepills == 1:\n    ~ b7_has_bluepills = 0\n    ~ b7_has_sabito = 1\n    **Identified: Sabito (Backpack).**\n}\n{ b7_has_bluepills == 0 and b7_has_sabito == 0 and has_backpack == 1 and pack_used() < 8:\n    ~ b7_has_sabito = 1\n    **Took Sabito (Backpack).**\n}\n{ b7_has_bluepills == 0 and b7_has_sabito == 0 and (has_backpack == 0 or pack_used() >= 8):\n    **No room for Sabito (pack full).**\n}\n-> sect323",
          "// P2: Blue Pills identify to Sabito (same Backpack slot; fresh grant if room)\n// P11: convert-only (source assumes pills from 227; no free grant)\n{ b7_has_bluepills == 1:\n    ~ b7_has_bluepills = 0\n    ~ b7_has_sabito = 1\n    **Identified: Sabito (Backpack).**\n}\n-> sect323")],
    161: [("str",
          "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect139\n+ [Enter the north tunnel.] **Enter the north tunnel.** -> sect187\n+ [Enter the east tunnel.] **Enter the east tunnel.** -> sect101",
          "// P11: rack Spear/Broadsword offers (equipmnt found-weapon rule; 333 parity; Path stays open info-only)\n-> b7_offer_weapon(Spear) ->\n-> b7_offer_weapon(Broadsword) ->\n+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect139\n+ [Enter the north tunnel.] **Enter the north tunnel.** -> sect187\n+ [Enter the east tunnel.] **Enter the east tunnel.** -> sect101")],
    236: [("str",
          "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect139\n+ [Enter the north tunnel.] **Enter the north tunnel.** -> sect187\n+ [Enter the east tunnel.] **Enter the east tunnel.** -> sect101",
          "// P11: rack Spear/Broadsword offers (equipmnt found-weapon rule; 333 parity; Path stays open info-only)\n-> b7_offer_weapon(Spear) ->\n-> b7_offer_weapon(Broadsword) ->\n+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect139\n+ [Enter the north tunnel.] **Enter the north tunnel.** -> sect187\n+ [Enter the east tunnel.] **Enter the east tunnel.** -> sect101")],
    2: [("str",
          "+ [Still enter the ruby corridor.] **Still enter the ruby corridor.** -> sect349\n+ [Enter the jadin corridor.] **Enter the jadin corridor.** -> sect163",
          "// P11: danger both arches (349 ruby + 163 jadin deaths; wall safe)\n+ [Still enter the ruby corridor (Danger!).] **Still enter the ruby corridor (Danger!).** -> sect349\n+ [Enter the jadin corridor (Danger!).] **Enter the jadin corridor (Danger!).** -> sect163")],
    46: [("str",
          "+ [Pass under the red ruby arch.] **Pass under the red ruby arch.** -> sect349\n+ [Pass under the green jadin arch.] **Pass under the green jadin arch.** -> sect163",
          "// P11: danger both arches (349 ruby + 163 jadin deaths; disc safe)\n+ [Pass under the red ruby arch (Danger!).] **Pass under the red ruby arch (Danger!).** -> sect349\n+ [Pass under the green jadin arch (Danger!).] **Pass under the green jadin arch (Danger!).** -> sect163")],
    314: [("str",
          "// P2: bow-shot hit consumes 1 Arrow (0-safe) + P1 ev-any kept",
          "// P2: bow-shot hit (ev-any P1-kept)\n// P11: comment hygiene (175 counts shot; P2 consume wording fixed)")],
    196: [("str",
          "// P2: missed Arrow lost (0-safe) + nav 342/16 kept (pre-branch evade)",
          "// P2: nav 342/16 kept (pre-branch evade)\n// P11: comment hygiene (225 counts shot; P2 consume wording fixed)")],
    232: [("str",
          "// P2: entry Arrow spent (hit) + re-fire gate 152 needs Arrow (evade 241 open)",
          "// P2: re-fire gate 152 needs Arrow (evade 241 open)\n// P11: comment hygiene (328 counts shot; P2 spent wording fixed)")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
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
        214: "suppress_unarmed = 1",
        43: "convert-only",
        161: "b7_offer_weapon(Broadsword)",
        236: "b7_offer_weapon(Spear)",
        2: "(Danger!).] **Still enter the ruby",
        46: "Pass under the red ruby arch (Danger!)",
        314: "P2 consume wording fixed",
        196: "P2 consume wording fixed",
        232: "P2 spent wording fixed",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P11 verify missing '{frag}'")
    # 43 must have no free grant
    if "Took Sabito (Backpack)" in tables.get(43, ""):
        errors.append("sect43 still has free Sabito grant (should be convert-only)")
    if "No room for Sabito" in tables.get(43, ""):
        errors.append("sect43 still has pack-full message (should be convert-only)")
    # 161/236 Path stays ungated (info-only)
    for sid in (161, 236):
        txt = tables.get(sid, "")
        if "{b7_has_disc(Pathsmanship)}" in txt or "{ b7_has_disc(Pathsmanship)" in txt:
            errors.append(f"sect{sid} Path gated (should stay open info-only)")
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
    print(f"p11: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
