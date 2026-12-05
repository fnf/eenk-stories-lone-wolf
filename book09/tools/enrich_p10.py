#!/usr/bin/env python3
"""P10 review2 (discipline/item gates + caps/flags + 91 edge) for Book 9.

Fixes P2 deferred gates (source-proven, fuzz-safe via open fallbacks):
- 134 Psi-surge + Primate rank (raw "Psi-surge and Primate or higher";
  P2 gated discipline-only).
- 100/193 Invitation strict + noun labels (raw "If you have an
  Invitation"; P2 left ungated Show-it).
- 91 pack1 edge (raw odd-erase: start 1 -> 0; P2 deterministic halve
  left 1 -> 1). Fix captures start count, removes last only when
  start==1 (pack 3/5/7 paths unchanged).
- 261 nothing-to-drop fallback (empty-kit net ->280, same divert as
  all drop legs; raw assumes possession).

Generic audit (caps/flags/gates, B8-P10 parity): Action Chart limits
in rules offers/shops/steppers (2 weapons incl Bow, 8 backpack incl
meals, 50GC pouch, Quiver/arrow, Fireseed pocket), stash/restore
roundtrip fns, no fully-gated knots, labels <=85.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks
RULES = BOOK09 / "rules.ink"

MARKER = "// P10:"

PATCHES = {
    91: [("str",
          "// P2: discard half Backpack (deterministic halve, coin abstracted)",
          "// P2: discard half Backpack (deterministic halve, coin abstracted)\n"
          "// P10: pack1 edge (start==1 -> 0, raw odd-erase)\n"
          "~ temp start91 = pack_used()"),
         ("str",
          "{ pack_used() > 2:\n    ~ temp _h91d = b9_remove_one_pack_item()\n}\n"
          "**Discarded half gear. Pack: {pack_used()}/8.**",
          "{ pack_used() > 2:\n    ~ temp _h91d = b9_remove_one_pack_item()\n}\n"
          "{ start91 == 1 and pack_used() == 1:\n"
          "    ~ temp _h91e = b9_remove_one_pack_item()\n"
          "}\n"
          "**Discarded half gear. Pack: {pack_used()}/8.**")],
    100: [("str",
           "+ [Show it.] **Show it.** -> sect321",
           "// P10: Invitation strict + label noun (196/60 open)\n"
           "+ {b9_has_invitation == 1} [Show the Invitation.] **Show the Invitation.** -> sect321")],
    134: [("str",
           "+ {b9_has_disc(PsiSurge)} [The Magnakai Discipline of Psi-surge.] **The Magnakai Discipline of Psi-surge.** -> sect47",
           "// P10: Psi-surge+Primate rank gate (202/227 open)\n"
           "+ {b9_has_disc(PsiSurge) and b9_is_primate() == 1} [The Magnakai Discipline of Psi-surge and have reached the rank of Primate or higher.] **The Magnakai Discipline of Psi-surge and have reached the rank of Primate or higher.** -> sect47")],
    193: [("str",
           "+ [Show it to him.] **Show it to him.** -> sect136",
           "// P10: Invitation strict + label noun (279/343 open)\n"
           "+ {b9_has_invitation == 1} [Show the Invitation to him.] **Show the Invitation to him.** -> sect136")],
    261: [("str",
           "+ {b9_weapons_total() > 0} [Drop a Weapon.] **Drop a Weapon.** -> dropweap261\n"
           "- (dropcoin261)",
           "+ {b9_weapons_total() > 0} [Drop a Weapon.] **Drop a Weapon.** -> dropweap261\n"
           "// P10: nothing-to-drop fallback (empty-kit net, ->280 same)\n"
           "+ {gold == 0 and b9_lune == 0 and LIST_COUNT(special) == 0 and b9_has_invitation == 0 and b9_has_receipt == 0 and b9_has_psychic_ring == 0 and b9_fireseeds == 0 and b9_has_vashna == 0 and pack_used() == 0 and b9_weapons_total() == 0} [You have nothing to drop.] **You have nothing to drop.** -> dropnone261\n"
           "- (dropnone261)\n"
           "**Have nothing to drop.**\n"
           "-> sect280\n"
           "- (dropcoin261)")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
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
    # Explicit verify.
    k91 = tables.get(91, "")
    if "start91 = pack_used()" not in k91:
        errors.append("sect91 start-count capture missing")
    if "start91 == 1 and pack_used() == 1" not in k91:
        errors.append("sect91 pack1 edge conditional missing")
    if "-> sect73" not in k91 or "-> sect246" not in k91:
        errors.append("sect91 RNT diverts 73/246 missing")
    if "+ {b9_has_invitation == 1} [Show the Invitation.]" not in tables.get(100, ""):
        errors.append("sect100 Invitation gate missing")
    for d in (321, 196, 60):
        if f"-> sect{d}" not in tables.get(100, ""):
            errors.append(f"sect100 divert {d} missing (no-divert rule)")
    if "b9_has_disc(PsiSurge) and b9_is_primate() == 1" not in tables.get(134, ""):
        errors.append("sect134 Psi-surge+Primate gate missing")
    for d in (202, 47, 227):
        if f"-> sect{d}" not in tables.get(134, ""):
            errors.append(f"sect134 divert {d} missing (no-divert rule)")
    if "+ {b9_has_invitation == 1} [Show the Invitation to him.]" not in tables.get(193, ""):
        errors.append("sect193 Invitation gate missing")
    for d in (279, 136, 343):
        if f"-> sect{d}" not in tables.get(193, ""):
            errors.append(f"sect193 divert {d} missing (no-divert rule)")
    # Generic caps audit (rules.ink Action Chart limits).
    gen_checks = 0
    for need in ("function b9_weapons_total", "pack_used() + 1 <= 8",
                 "pack_used() > 8", "b9_offer_weapon",
                 "=== b9_offer_bow ===", "function b9_bow_held",
                 "function b9_use_arrow", "function b9_stash_all",
                 "function b9_restore_all", "function b9_restore_nonweapon",
                 "function b9_restore_weaponlike",
                 "function b9_remove_one_pack_item",
                 "function b9_remove_one_weapon",
                 "function b9_has_light"):
        gen_checks += 1
        if need not in rules:
            errors.append(f"rules.ink caps/flags missing {need}")
    gen_checks += 1
    if "pack_used() + 2 <= 8" not in tables.get(331, ""):
        errors.append("sect331 market 2-slot cap missing")
    # Pouch cap50 + Lune side-pouch + Quiver/Fireseed pocket in rules.
    for need in ("b9_safekept", "b9_lune", "b9_arrows = 6",
                 "b9_fireseeds", "b9_has_quiver"):
        gen_checks += 1
        if need not in rules:
            errors.append(f"rules.ink pouch/pocket missing {need}")
    # No fully-gated knots (every choice knot keeps an open or roll leg).
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+ ") and "->" in ln]
        if not choices:
            continue
        if sid == 261 and "dropnone261" in k:
            continue
        if all(re.match(r"\+\s*\{", c) for c in choices):
            # All-conditional: allowed only if a roll-gated RNT leg exists.
            if "roll" not in k or "roll_rnt()" not in k:
                gated_only.append(sid)
    gen_checks += 1
    if gated_only:
        errors.append(f"fully-gated knots (want none): {gated_only}")
    # Discipline-gate spot audit (rank gates carry rank checks).
    for sid, frag in ((40, "b9_is_primate"), (56, "b9_is_principalin"),
                      (111, "b9_is_primate"), (134, "b9_is_primate"),
                      (156, "b9_is_principalin"), (187, "b9_is_principalin"),
                      (213, "b9_is_tutelary"), (248, "b9_is_principalin"),
                      (303, "b9_is_principalin"), (342, "b9_is_principalin")):
        gen_checks += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} rank gate missing {frag}")
    # RNT auto-divert gates (8 Hunt-only, 347 Div/Hunt -> 36) preserved.
    for sid, wants in ((8, ("Huntmastery",)), (347, ("Huntmastery", "Divination"))):
        gen_checks += 1
        k = tables.get(sid, "")
        if "-> sect36" not in k:
            errors.append(f"sect{sid} auto-divert 36 missing")
        for w in wants:
            if w not in k:
                errors.append(f"sect{sid} {w} gate missing")
    if "dropnone261" not in tables.get(261, ""):
        errors.append("sect261 nothing-to-drop fallback missing")
    if "You have nothing to drop." not in tables.get(261, ""):
        errors.append("sect261 fallback label missing")
    # Label audit for touched sids.
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append(f"sect{sid} label has digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p10: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen_checks}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
