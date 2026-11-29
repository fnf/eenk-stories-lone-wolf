#!/usr/bin/env python3
"""P6 bleed+prints+labels enrichment for Book 5 (idempotent, stdlib only).

M1 bleed-tick sweep (generic: all knots, entry tick, no-op unless
poisoned; healing(0) anchor else top-insert after CHECKPOINT/header for
combat knots) + M3 Mace !Sword gate + M5/M6/M7/M8/M9/M10 state-change prints
+ M11 pay-5 relabel + M12 Copper dup-print gate + P1 heal prints + P2
gate-label polish + P3 poor notice. Section numbers, stat numbers and Ink
code templates only. Match patterns avoid prose (Ink code context +
divert targets + P1/P2/P3/P5 markers). Emitted Ink uses bare **bold**
(guarded by tools/fix_bold_cond.py later).

Rules fixes direct edit (see decisions p6-rules-sync), not here.

Idempotent: knots already containing `// P6:` skip explicit ops; bleed
pass skips knots containing b5_bleed_tick or the bleed marker.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks

MARKER = "// P6:"
BLEED_MARKER = "// P6: bleed"
HEAL0 = "~ end_section_healing(0)"

# M1: P2 wound-chain ticks to preserve (skip) + P6 additions to verify.
BLEED_EXISTING = [14, 101, 102, 111, 122, 131, 136, 140, 150, 158,
                  181, 186, 200]
BLEED_NEW = [3, 6, 26, 41, 44, 52, 58, 67, 71, 74, 83, 90, 93, 97,
             103, 130, 137, 155, 167, 182]
BLEED_COMBAT = [4, 12, 20, 46, 57, 64, 91, 106, 110, 119, 123, 135, 159,
               162, 168, 178, 190, 194, 223, 231, 240, 244, 253, 273,
               280, 299, 316, 324, 330, 334, 353, 355, 357, 361, 370,
               375, 387, 389, 393]

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P6:`.
PATCHES = {
    # M5 confiscate prints (10/69/176) + restore print (14).
    10: [("str",
          "~ b5_confiscate()\n",
          "~ b5_confiscate()\n"
          "// P6: M5 confiscate print (0 divert)\n"
          "**Your gear is seized.**\n")],
    69: [("str",
          "~ b5_confiscate()\n",
          "~ b5_confiscate()\n"
          "// P6: M5 confiscate print (0 divert)\n"
          "**Your gear is seized.**\n")],
    176: [("str",
           "~ b5_confiscate()\n",
           "~ b5_confiscate()\n"
           "// P6: M5 confiscate print (0 divert)\n"
           "**Your gear is seized.**\n")],
    14: [("str",
          "~ b5_restore()\n",
          "~ b5_restore()\n"
          "// P6: M5 restore print (0 divert)\n"
          "**Confiscated gear restored.**\n")],
    # M6 one-arm prints.
    166: [("str",
           "~ b5_set_one_arm()\n",
           "~ b5_set_one_arm()\n"
           "// P6: M6 one-arm print (0 divert)\n"
           "**One arm unusable (-3 CS, no Shield).**\n")],
    2: [("str",
         "~ b5_clear_one_arm()\n",
         "~ b5_clear_one_arm()\n"
         "// P6: M6 arm-restored print (0 divert)\n"
         "**Arm use restored.**\n")],
    # M7 bleed-set print.
    63: [("str",
          "~ b5_bleed = 1\n",
          "~ b5_bleed = 1\n"
          "// P6: M7 bleed-set print (0 divert)\n"
          "**Infected wound: -2 END every section until Laumspur.**\n")],
    # M8 arrow-spent print.
    56: [("str",
          "~ b5_has_arrow = 0\n",
          "~ b5_has_arrow = 0\n"
          "// P6: M8 arrow-spent print (0 divert)\n"
          "**Fired 1 Arrow (spent).**\n")],
    # M9 rope-sacrifice print (unconditional, P2 no-op-if-none parity).
    29: [("str",
          "~ pack -= Rope\n",
          "~ pack -= Rope\n"
          "// P6: M9 rope print (unconditional, no-op-if-none parity; 0 divert)\n"
          "**Lost Rope (sacrificed).**\n")],
    # M10 gold + END loss prints.
    40: [("str",
          "~ gold = 0\n",
          "~ gold = 0\n"
          "// P6: M10 gold-loss print (0 divert)\n"
          "**Lost all Gold Crowns. Pouch: {gold}.**\n"),
         ("str",
          "~ lw_end = lw_end - 2\n~ check_death()",
          "~ lw_end = lw_end - 2\n"
          "// P6: M10 END-loss print (0 divert)\n"
          "**Lost 2 END ({lw_end}/{lw_end_max}).**\n"
          "~ check_death()")],
    # M3 Mace +5/-5 legs gated !Sword (no stack).
    253: [("str",
           "{ has_jewelled_mace() == 1:\n    ~ lw_cs = lw_cs + 5",
           "// P6: M3 Mace gate !Sword (no stack)\n"
           "{ has_jewelled_mace() == 1 and has_sommerswerd() == 0:\n"
           "    ~ lw_cs = lw_cs + 5"),
          ("str",
           "{ has_jewelled_mace() == 1:\n    ~ lw_cs = lw_cs - 5",
           "// P6: M3 Mace gate !Sword (no stack)\n"
           "{ has_jewelled_mace() == 1 and has_sommerswerd() == 0:\n"
           "    ~ lw_cs = lw_cs - 5")],
    # M11 pay-5 relabel (gate/divert/Paid print kept).
    276: [("regex",
           r"\+ \{gold >= 5\} \[[^\n]*?->\n",
           "// P6: M11 pay-5 label (gate/divert/Paid kept)\n"
           "+ {gold >= 5} [Pay 5 Gold Crowns.] **Pay 5 Gold Crowns.** ->\n")],
    # M12 Copper dup-print gate (was-0-before; optional BOLD-COND prefix).
    310: [("regex",
           r"~ b5_add_copper\(\)\n(?:\{\"\"\})?\*\*Copper Key secured \(Special Item\)\.\*\*",
           "// P6: M12 Copper dup-print gate (was-0-before)\n"
           "~ temp had_copper = b5_has_copper\n"
           "~ b5_add_copper()\n"
           "{ had_copper == 0 and b5_has_copper == 1:\n"
           "    **Copper Key secured (Special Item).**\n"
           "}")],
    341: [("regex",
           r"~ b5_add_copper\(\)\n(?:\{\"\"\})?\*\*Copper Key secured \(Special Item\)\.\*\*",
           "// P6: M12 Copper dup-print gate (was-0-before)\n"
           "~ temp had_copper = b5_has_copper\n"
           "~ b5_add_copper()\n"
           "{ had_copper == 0 and b5_has_copper == 1:\n"
           "    **Copper Key secured (Special Item).**\n"
           "}")],
    # P1 silent-heal prints (211/237 shape, bare bold).
    93: [("str",
          "~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}",
          "~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n"
          "// P6: P1 heal print (0 divert)\n"
          "**Restored 1 END (now {lw_end}/{lw_end_max}).**")],
    103: [("str",
           "~ lw_end = lw_end + 2\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}",
           "~ lw_end = lw_end + 2\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n"
           "// P6: P1 heal print (0 divert)\n"
           "**Restored 2 END (now {lw_end}/{lw_end_max}).**")],
    130: [("str",
           "~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}",
           "~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n"
           "// P6: P1 heal print (0 divert)\n"
           "**Restored 1 END (now {lw_end}/{lw_end_max}).**")],
    # P2 gate-label polish (gates/diverts kept).
    221: [("regex",
           r"\+ \{has_ever_pendant\(\) == 1\} \[[^\n]*?-> sect336\n",
           "// P6: P2 gate label (gate/divert kept)\n"
           "+ {has_ever_pendant() == 1} [If you have ever been given a Crystal Star Pendant.] **If you have ever been given a Crystal Star Pendant.** -> sect336\n")],
    288: [("regex",
           r"\+ \{has_ever_pendant\(\) == 1\} \[[^\n]*?-> sect399\n",
           "// P6: P2 gate label (gate/divert kept)\n"
           "+ {has_ever_pendant() == 1} [If you have ever been given a Crystal Star Pendant.] **If you have ever been given a Crystal Star Pendant.** -> sect399\n")],
    382: [("regex",
           r"\+ \{has_ever_pendant\(\) == 1\} \[[^\n]*?-> sect399\n",
           "// P6: P2 gate label (gate/divert kept)\n"
           "+ {has_ever_pendant() == 1} [If you have ever been given a Crystal Star Pendant.] **If you have ever been given a Crystal Star Pendant.** -> sect399\n")],
    # P2 Prism label (Prism-gated choice verified: has_prism ->233).
    395: [("regex",
           r"\+ \{has_prism\(\) == 1\} \[[^\n]*?-> sect233\n",
           "// P6: P2 Prism label (gate/divert kept)\n"
           "+ {has_prism() == 1} [Use Prism] **Use Prism** -> sect233\n")],
    # P3 sash poor notice (0-divert, outside gold>=2 block).
    169: [("str",
           "        -> take_gold(-2) ->\n    }\n}\n",
           "        -> take_gold(-2) ->\n    }\n}\n"
           "// P6: P3 poor notice (0 divert)\n"
           "{ gold < 2:\n"
           "    **Sash costs 2GC (purse {gold}).**\n"
           "}\n")],
}


def bleed_pass(errors):
    """Generic bleed-tick sweep (entry tick; P2 shape, P6 marker).

    Non-combat: insert after healing(0). Combat (no healing(0), heal-post
    healing(1) only): top-insert after CHECKPOINT else header, so bleed
    ticks at entry before combat, not post-combat.
    """
    patched, skipped, noanchor = [], [], []
    insert = (HEAL0 + "\n"
              + BLEED_MARKER + " (63 wound chain; no-op unless poisoned)\n"
              + "~ b5_bleed_tick()\n{lw_dead:\n    -> game_over\n}")
    top_insert = (BLEED_MARKER + " (63 wound chain; no-op unless poisoned)\n"
                  + "~ b5_bleed_tick()\n{lw_dead:\n    -> game_over\n}\n")
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, _s, _e in spans:
            knot = knots[sid]
            if sid == 63:
                skipped.append(sid)
                continue
            if "b5_bleed_tick" in knot or BLEED_MARKER in knot:
                skipped.append(sid)
                continue
            if HEAL0 in knot:
                n = knot.count(HEAL0)
                if n != 1:
                    errors.append(f"sect{sid} bleed anchor found {n}x (want 1x)")
                    continue
                knots[sid] = knot.replace(HEAL0, insert, 1)
                patched.append(sid)
                dirty = True
                continue
            # Combat/no-healing knots: top-insert after CHECKPOINT else header.
            lines = knot.splitlines(keepends=True)
            if not lines:
                noanchor.append(sid)
                continue
            idx = 0
            for i, ln in enumerate(lines):
                if ln.strip() == "# CHECKPOINT":
                    idx = i + 1
                    break
            else:
                # No CHECKPOINT: insert after === header (line 0).
                idx = 1
            lines.insert(idx, top_insert)
            knots[sid] = "".join(lines)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped, noanchor


def main():
    errors = []
    # Phase A: explicit PATCHES.
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: generic bleed sweep.
    b_patched, b_skipped, b_noanchor = bleed_pass(errors)
    # Phase C: verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # M1: existing ticks preserved, new ticks present, 63 set-only.
    for sid in BLEED_EXISTING:
        if "b5_bleed_tick()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} existing bleed tick missing")
    for sid in BLEED_NEW:
        if "b5_bleed_tick()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} P6 bleed tick missing")
    for sid in BLEED_COMBAT:
        if "b5_bleed_tick()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} P6 combat bleed tick missing")
    if "b5_bleed_tick()" in tables.get(63, ""):
        errors.append("sect63 must keep set only (no tick)")
    if "~ b5_bleed = 1" not in tables.get(63, ""):
        errors.append("sect63 bleed set missing")
    if "**Infected wound: -2 END every section until Laumspur.**" not in tables.get(63, ""):
        errors.append("sect63 M7 print missing")
    # M3: both Mace legs gated !Sword.
    k253 = tables.get(253, "")
    if k253.count("has_jewelled_mace() == 1 and has_sommerswerd() == 0") != 2:
        errors.append("sect253 Mace !Sword gate want 2x")
    if "~ lw_cs = lw_cs + 5" not in k253 or "~ lw_cs = lw_cs - 5" not in k253:
        errors.append("sect253 Mace +5/-5 legs missing")
    # M5/M6/M8/M9 prints.
    for sid in (10, 69, 176):
        if "**Your gear is seized.**" not in tables.get(sid, ""):
            errors.append(f"sect{sid} M5 confiscate print missing")
    if "**Confiscated gear restored.**" not in tables.get(14, ""):
        errors.append("sect14 M5 restore print missing")
    if "**One arm unusable (-3 CS, no Shield).**" not in tables.get(166, ""):
        errors.append("sect166 M6 one-arm print missing")
    if "**Arm use restored.**" not in tables.get(2, ""):
        errors.append("sect2 M6 arm-restored print missing")
    if "**Fired 1 Arrow (spent).**" not in tables.get(56, ""):
        errors.append("sect56 M8 arrow print missing")
    if "**Lost Rope (sacrificed).**" not in tables.get(29, ""):
        errors.append("sect29 M9 rope print missing")
    # M10 prints + death check order.
    k40 = tables.get(40, "")
    if "**Lost all Gold Crowns. Pouch: {gold}.**" not in k40:
        errors.append("sect40 M10 gold print missing")
    if "**Lost 2 END ({lw_end}/{lw_end_max}).**" not in k40:
        errors.append("sect40 M10 END print missing")
    if k40.find("**Lost 2 END") > k40.find("~ check_death()") and "~ check_death()" in k40:
        errors.append("sect40 M10 END print after check_death (want before)")
    # M11 label + gate/divert/Paid kept.
    k276 = tables.get(276, "")
    if "[Pay 5 Gold Crowns.] **Pay 5 Gold Crowns.**" not in k276:
        errors.append("sect276 M11 pay-5 label missing")
    if "Erase them from your Action Chart" in k276:
        errors.append("sect276 M11 old label still present")
    if "{gold >= 5}" not in k276 or "-> sect326" not in k276 or "-> sect202" not in k276:
        errors.append("sect276 M11 gate/divert missing")
    if "**Paid 5 Gold Crowns. Pouch: {gold}.**" not in k276:
        errors.append("sect276 M11 Paid print missing")
    # M12 Copper gates.
    for sid in (310, 341):
        k = tables.get(sid, "")
        if "~ temp had_copper = b5_has_copper" not in k:
            errors.append(f"sect{sid} M12 had_copper pre-check missing")
        if "{ had_copper == 0 and b5_has_copper == 1:" not in k:
            errors.append(f"sect{sid} M12 dup-print gate missing")
        if "**Copper Key secured (Special Item).**" not in k:
            errors.append(f"sect{sid} M12 Copper print missing")
    # P1 heal prints.
    if "**Restored 1 END (now {lw_end}/{lw_end_max}).**" not in tables.get(93, ""):
        errors.append("sect93 P1 heal print missing")
    if "**Restored 2 END (now {lw_end}/{lw_end_max}).**" not in tables.get(103, ""):
        errors.append("sect103 P1 heal print missing")
    if "**Restored 1 END (now {lw_end}/{lw_end_max}).**" not in tables.get(130, ""):
        errors.append("sect130 P1 heal print missing")
    # P2 gate labels + gates/diverts kept.
    for sid, tgt in ((221, 336), (288, 399), (382, 399)):
        k = tables.get(sid, "")
        if "[If you have ever been given a Crystal Star Pendant.] **If you have ever been given a Crystal Star Pendant.**" not in k:
            errors.append(f"sect{sid} P2 gate label missing")
        if "[Ever been given a Crystal Star Pendant.]" in k:
            errors.append(f"sect{sid} P2 old label still present")
        if "has_ever_pendant() == 1" not in k or f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} P2 gate/divert {tgt} missing")
    k395 = tables.get(395, "")
    if "[Use Prism] **Use Prism**" not in k395:
        errors.append("sect395 P2 Prism label missing")
    if "[A Prism.]" in k395:
        errors.append("sect395 P2 old Prism label still present")
    if "{has_prism() == 1}" not in k395 or "-> sect233" not in k395:
        errors.append("sect395 P2 gate/divert 233 missing")
    # P3 poor notice outside gold>=2 block.
    k169 = tables.get(169, "")
    if "{ gold < 2:" not in k169 or "**Sash costs 2GC (purse {gold}).**" not in k169:
        errors.append("sect169 P3 poor notice missing")
    if "{ gold >= 2 and b5_has_sash == 0:" not in k169:
        errors.append("sect169 P3 gold>=2 block missing")
    if "-> sect88" not in k169 or "-> sect113" not in k169:
        errors.append("sect169 P3 diverts 88/113 missing")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: bleed patched={len(b_patched)} skipped={len(b_skipped)} noanchor={sorted(b_noanchor)}")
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
