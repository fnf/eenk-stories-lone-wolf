#!/usr/bin/env python3
"""P8 review-3 enrichment for Book 5 (idempotent, stdlib only).

Critical END deducts (22/278/354/371) + Gaoler gates (122) + pickups
(182) + shop (388) + bare-hands 91 + Kourshah refund (211) + restore
gate (14) + labels (45/65/107) + restore order (237) + Sword notice
(353) + puzzle dead guards (58/331). Generic: bleed-cure offers,
Kourshah heal-post, Jakan weapon wrappers.

Section numbers, stat numbers and Ink code templates only. Emitted Ink
uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Rules fixes (direct book05/rules.ink edit, not here): offer_b5_bleed_cure,
b5_drink_kourshah + offer, offer_b5_weapon + offer_b5_buy_weapon, capped
b5_mb4 hygiene, 2evade auto cleanup.

Idempotent: knots already containing `// P8:` skip explicit ops; generic
passes skip knots containing their markers/targets.
Fails loudly (exit 1) if any expected pattern is missing.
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

MARKER = "// P8:"
BLEED_CURE = "-> offer_b5_bleed_cure ->"
KOURSHAH_DRINK = "-> offer_b5_kourshah_drink ->"

PATCHES = {
    22: [("str",
          "{has_disc(Healing):\n    -> sect107\n- else:\n    -> sect63\n}",
          "// P8: -8 END + death check (source If-still-alive gate)\n~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{has_disc(Healing):\n    -> sect107\n- else:\n    -> sect63\n}")],
    278: [("str",
          "{has_disc(Mindshield):\n    -> sect223\n- else:\n    -> sect379\n}",
          "// P8: -3 END + death check (gate assumes alive)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{has_disc(Mindshield):\n    -> sect223\n- else:\n    -> sect379\n}")],
    354: [("str",
          "{has_disc(Healing):\n    -> sect377\n- else:\n    -> sect339\n}",
          "// P8: -2 END + death check (gate assumes alive)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{has_disc(Healing):\n    -> sect377\n- else:\n    -> sect339\n}")],
    371: [("str",
          "{has_disc(Healing):\n    -> sect377\n- else:\n    -> sect339\n}",
          "// P8: -4 END + death check (gate assumes alive)\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{has_disc(Healing):\n    -> sect377\n- else:\n    -> sect339\n}")],
    122: [("str",
          "+ [The Gaoler's Keys.] **The Gaoler's Keys.** -> sect136\n+ [Do not have this Special Item.] **Do not have this Special Item.** -> sect26\n",
          "// P8: Gaoler item gates (source If-possess / If-not-have)\n+ {b5_has_gaoler == 1} [The Gaoler's Keys.] **The Gaoler's Keys.** -> sect136\n+ {b5_has_gaoler == 0} [Do not have this Special Item.] **Do not have this Special Item.** -> sect26\n")],
    182: [("str",
          "+ [Enter the passage.] **Enter the passage.** -> sect132\n+ [Listen at the door.] **Listen at the door.** -> sect115\n",
          "// P8: Spear+Broadsword offers (source either-or-both)\n-> offer_b5_weapon(Spear) ->\n-> offer_b5_weapon(Broadsword) ->\n+ [Enter the passage.] **Enter the passage.** -> sect132\n+ [Listen at the door.] **Listen at the door.** -> sect115\n")],
    388: [("str",
          "+ [Take the left street.] **Take the left street.** -> sect216\n+ [Take the right street.] **Take the right street.** -> sect367\n",
          "// P8: armourer shop 5/3/9 once-each (source may-purchase-any, cap-2)\n-> offer_b5_buy_weapon(Sword, 5) ->\n-> offer_b5_buy_weapon(Dagger, 3) ->\n-> offer_b5_buy_weapon(Broadsword, 9) ->\n+ [Take the left street.] **Take the left street.** -> sect216\n+ [Take the right street.] **Take the right street.** -> sect367\n")],
    91: [("str",
          "// P1: whole-4 + capped4 win<=4->65 timeout->180\n~ lw_cs = lw_cs - 4\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_capped(\"Palace Gaoler\", 14, 21, 0, 0, 0, 4) ->\n~ lw_cs = lw_cs + 4\n",
          "// P8: bare-hands -4 exact (suppress engine -4/WS/Sword, explicit -4 only)\n~ suppress_unarmed = 1\n~ lw_cs = lw_cs - 4\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_capped(\"Palace Gaoler\", 14, 21, 0, 0, 0, 4) ->\n~ lw_cs = lw_cs + 4\n")],
    211: [("str",
          "    ~ add_gold(0 - 5)\n    ~ b5_add_kourshah(1)\n    ~ bought211 = 1\n    **Bought Bottle of Kourshah ({b5_kourshah_n} total). Pouch: {gold}.**\n",
          "    // P8: refund guard (P7 shop pattern)\n    ~ add_gold(0 - 5)\n    ~ temp _ok211 = b5_add_kourshah(1)\n    { _ok211 == 0:\n        ~ add_gold(5)\n    }\n    { _ok211 == 1:\n        ~ bought211 = 1\n        **Bought Bottle of Kourshah ({b5_kourshah_n} total). Pouch: {gold}.**\n    }\n")],
    14: [("str",
          "~ b5_restore()\n// P6: M5 restore print (0 divert)\n**Confiscated gear restored.**\n",
          "// P8: restore print gated on actual (no-op when never-captured)\n~ temp _r14 = b5_restore()\n{ _r14 == 1:\n    **Confiscated gear restored.**\n}\n")],
    45: [("str",
          "+ [Wish simply to overpower him and capture him alive.] **Wish simply to overpower him and capture him alive.** -> sect199\n",
          "// P8: label imperative parity (gate/divert kept)\n+ [Overpower him and capture him alive.] **Overpower him and capture him alive.** -> sect199\n")],
    65: [("str",
          "+ [Wish simply to overpower him and capture him alive.] **Wish simply to overpower him and capture him alive.** -> sect199\n",
          "// P8: label imperative parity (gate/divert kept)\n+ [Overpower him and capture him alive.] **Overpower him and capture him alive.** -> sect199\n")],
    107: [("str",
          "+ [Search the guards bodies.] **Search the guards bodies.** -> sect102\n",
          "// P8: typo guards bodies (gate/divert kept)\n+ [Search the guards' bodies.] **Search the guards' bodies.** -> sect102\n")],
    353: [("str",
          "// P1: cond-2 unless Mindshield (win->400)\n",
          "// P8: entry notice (!Sword, 0 divert; 350 erase makes prose conditional)\n{ has_sommerswerd() == 0:\n    **Warning: without the Sommerswerd this fight is far deadlier.**\n}\n// P1: cond-2 unless Mindshield (win->400)\n")],
    58: [("str",
          "-> b5_puzzle_58 ->\n{b5_puzzle58_result == 67:",
          "// P8: dead guard after puzzle (defense, unreachable today)\n-> b5_puzzle_58 ->\n{lw_dead:\n    -> game_over\n}\n{b5_puzzle58_result == 67:")],
    331: [("str",
          "-> b5_puzzle_331 ->\n{ b5_puzzle331_ok == 1:",
          "// P8: dead guard after puzzle (defense, unreachable today)\n-> b5_puzzle_331 ->\n{lw_dead:\n    -> game_over\n}\n{ b5_puzzle331_ok == 1:")],
}


def bleed_cure_pass(errors):
    patched, skipped = [], []
    anchor = "~ b5_bleed_tick()\n{lw_dead:\n    -> game_over\n}"
    insert = anchor + "\n// P8: bleed cure (Laumspur-only, no-op unless bleeding+dose)\n" + BLEED_CURE
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, _s, _e in spans:
            knot = knots[sid]
            if BLEED_CURE in knot:
                skipped.append(sid)
                continue
            if anchor not in knot:
                if sid == 63:
                    skipped.append(sid)
                    continue
                continue
            if knot.count(anchor) != 1:
                errors.append(f"sect{sid} bleed-cure anchor {knot.count(anchor)}x want 1x")
                continue
            knots[sid] = knot.replace(anchor, insert, 1)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def kourshah_pass(errors):
    patched, skipped = [], []
    anchor = "-> offer_laumspur_potion ->\n-> offer_b5_rendalim ->"
    insert = "-> offer_laumspur_potion ->\n// P8: Kourshah +4 tier (after Laumspur, before Rendalim)\n" + KOURSHAH_DRINK + "\n-> offer_b5_rendalim ->"
    anchor_ind = "    -> offer_laumspur_potion ->\n    -> offer_b5_rendalim ->"
    insert_ind = "    -> offer_laumspur_potion ->\n    // P8: Kourshah +4 tier (after Laumspur, before Rendalim)\n    " + KOURSHAH_DRINK + "\n    -> offer_b5_rendalim ->"
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, _s, _e in spans:
            knot = knots[sid]
            if KOURSHAH_DRINK in knot:
                skipped.append(sid)
                continue
            if anchor in knot:
                knots[sid] = knot.replace(anchor, insert)
                patched.append(sid)
                dirty = True
            elif anchor_ind in knot:
                knots[sid] = knot.replace(anchor_ind, insert_ind)
                patched.append(sid)
                dirty = True
            else:
                skipped.append(sid)
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def weapon_pass(errors):
    patched = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        if "-> offer_weapon(" not in text:
            continue
        n = text.count("-> offer_weapon(")
        text = text.replace("-> offer_weapon(", "-> offer_b5_weapon(")
        write_text(p, text)
        patched.append(f"{fname}:{n}")
    return patched


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P8 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    try:
        for fname in CHUNKS:
            p = FULL / fname
            text = read_text(p)
            if "=== sect237 ===" not in text:
                continue
            head, spans = split_knots(text)
            knots = {sid: text[s:e] for sid, s, e in spans}
            k = knots.get(237, "")
            # P9: specific marker (generic // P8: also added by cure/kourshah; partial-retry would false-skip).
            if k and "// P8: restore-after-prose" not in k:
                old_block = "// P2: jala +1 END capped (untodoed)\n// P7: restore actual-delta (clamp-aware)\n~ temp before237 = lw_end\n~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n~ temp got237 = lw_end - before237\n**Restored {got237} END (now {lw_end}/{lw_end_max}).**\nThe jala tastes"
                new_block = "// P8: restore-after-prose (print after narrative, before ->376)\nThe jala tastes"
                if old_block not in k:
                    errors.append("sect237 restore-before-prose anchor missing")
                else:
                    k2 = k.replace(old_block, new_block, 1)
                    old_tail = "You thank the Ikareshi and leave the eating house. Retracing your steps to the square, you set off towards the Dougga Market in search of Soushilla the Widow.\n-> sect376"
                    new_tail = "You thank the Ikareshi and leave the eating house. Retracing your steps to the square, you set off towards the Dougga Market in search of Soushilla the Widow.\n~ temp before237 = lw_end\n~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n~ temp got237 = lw_end - before237\n**Restored {got237} END (now {lw_end}/{lw_end_max}).**\n-> sect376"
                    if old_tail not in k2:
                        errors.append("sect237 tail anchor missing")
                    else:
                        k2 = k2.replace(old_tail, new_tail, 1)
                        knots[237] = k2
                        out = [head]
                        for sid, _s, _e in spans:
                            out.append(knots[sid])
                        write_text(p, "".join(out))
                        patched.append(237)
            elif k and "// P8: restore-after-prose" in k:
                skipped.append(237)
    except Exception as e:
        errors.append(f"sect237 reorder failed: {e}")
    b_patched, b_skipped = bleed_cure_pass(errors)
    k_patched, k_skipped = kourshah_pass(errors)
    w_patched = weapon_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    for sid, sub in ((22, "lw_end - 8"), (278, "lw_end - 3"), (354, "lw_end - 2"), (371, "lw_end - 4")):
        if sub not in tables.get(sid, ""):
            errors.append(f"sect{sid} END deduct {sub} missing")
    k122 = tables.get(122, "")
    if "{b5_has_gaoler == 1}" not in k122 or "-> sect136" not in k122:
        errors.append("sect122 gaoler==1 gate/divert 136 missing")
    if "{b5_has_gaoler == 0}" not in k122 or "-> sect26" not in k122:
        errors.append("sect122 gaoler==0 gate/divert 26 missing")
    if "offer_b5_weapon(Spear)" not in tables.get(182, "") or "offer_b5_weapon(Broadsword)" not in tables.get(182, ""):
        errors.append("sect182 weapon offers missing")
    k388 = tables.get(388, "")
    if "offer_b5_buy_weapon(Sword, 5)" not in k388 or "offer_b5_buy_weapon(Dagger, 3)" not in k388 or "offer_b5_buy_weapon(Broadsword, 9)" not in k388:
        errors.append("sect388 buy offers missing")
    k91 = tables.get(91, "")
    if "suppress_unarmed = 1" not in k91 or "lw_cs = lw_cs - 4" not in k91:
        errors.append("sect91 bare-hands suppress/explicit missing")
    if "-> offer_weapon(" in "".join(tables.values()):
        errors.append("offer_weapon still present (want all offer_b5_weapon)")
    if "_ok211" not in tables.get(211, "") or "add_gold(5)" not in tables.get(211, ""):
        errors.append("sect211 refund guard missing")
    if "_r14 = b5_restore()" not in tables.get(14, "") or "{ _r14 == 1:" not in tables.get(14, ""):
        errors.append("sect14 restore gate missing")
    if "[Overpower him and capture him alive.]" not in tables.get(45, ""):
        errors.append("sect45 label missing")
    if "[Overpower him and capture him alive.]" not in tables.get(65, ""):
        errors.append("sect65 label missing")
    if "[Search the guards' bodies.]" not in tables.get(107, ""):
        errors.append("sect107 typo fix missing")
    k237 = tables.get(237, "")
    if "The jala tastes" not in k237 or "got237" not in k237:
        errors.append("sect237 reorder missing")
    else:
        if k237.find("The jala tastes") > k237.find("got237 = lw_end - before237"):
            errors.append("sect237 restore still before prose")
    if "without the Sommerswerd" not in tables.get(353, ""):
        errors.append("sect353 Sword notice missing")
    if BLEED_CURE not in tables.get(20, ""):
        errors.append("sect20 bleed cure missing")
    if KOURSHAH_DRINK not in tables.get(4, ""):
        errors.append("sect4 kourshah heal-post missing")
    if KOURSHAH_DRINK in tables.get(137, "") or KOURSHAH_DRINK in tables.get(320, ""):
        errors.append("meal-after 137/320 must not have Kourshah (Laumspur-only)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p8: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p8: bleed_cure patched={len(b_patched)} skipped={len(b_skipped)}")
    print(f"p8: kourshah patched={len(k_patched)} skipped={len(k_skipped)}")
    print(f"p8: weapon_replace {w_patched}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p8: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
