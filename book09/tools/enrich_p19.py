#!/usr/bin/env python3
"""P19 review round 4 (R4) for Book 9: Laumspur honesty, loud parity, labels.

Fixes from R4 audits (section numbers only, no prose):
- 177 Left-no-Bow loud (was silent-skip, 13/58 parity)
- 25 Sabito single-message if/else (was double-print on 1->0)
- 29 Have only if pre-existing (was duplicate on fresh convert)
- 346 clear potion counts (was stranded Laumspur/Healing)
- 261 droppack/dropweap honest gate on return (was unconditional)
- 289 Use-verb (was noun-only consumable gate)
- Rules (direct): Laumspur stash/remove/restore + combat_temp display + entry-dead clears.

Idempotent: knots containing `// P19:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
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

MARKER = "// P19:"

PATCHES = {}

# 177 Left-no-Bow loud.
PATCHES[177] = [("str",
"{ b9_has_bow == 1:\n    ~ b9_arrows = b9_arrows + 6\n    **Took 6 Arrows. Arrows: {b9_arrows}.**\n}\n-> sect197",
"""// P19: Left-no-Bow loud (was silent-skip, 13/58 parity)
{ b9_has_bow == 1:
    ~ b9_arrows = b9_arrows + 6
    **Took 6 Arrows. Arrows: {b9_arrows}.**
}
{ b9_has_bow == 0:
    **Left 6 Arrows (no Bow).**
}
-> sect197""")]

# 25 Sabito single-message.
PATCHES[25] = [("str",
"""// P2: consume 1 Sabito dose + Div gate 298
{ b9_sabito_doses > 0:
    ~ b9_sabito_doses = b9_sabito_doses - 1
    **Used 1 Sabito dose. Left: {b9_sabito_doses}.**
}
{ b9_sabito_doses == 0:
    **No Sabito dose to use.**
}""",
"""// P2: consume 1 Sabito dose + Div gate 298
// P19: single-message if/else (was double-print on 1->0)
~ temp pre25 = b9_sabito_doses
{ pre25 > 0:
    ~ b9_sabito_doses = b9_sabito_doses - 1
    **Used 1 Sabito dose. Left: {b9_sabito_doses}.**
- else:
    **No Sabito dose to use.**
}""")]

# 29 Have only if pre-existing.
PATCHES[29] = [("str",
"""{ has_backpack == 1 and (pack_used() < 8 or b9_has_bluepills == 1) and b9_sabito_doses == 0:
    // P12: BluePills convert (identified as Sabito, single slot)
    ~ b9_has_bluepills = 0
    ~ b9_sabito_doses = 2
    **Took Sabito 2 doses (Backpack).**
}
{ b9_sabito_doses > 0:
    **Have Sabito. Doses: {b9_sabito_doses}.**
}""",
"""// P19: Have only if pre-existing (was duplicate on fresh convert)
~ temp pre29 = b9_sabito_doses
{ has_backpack == 1 and (pack_used() < 8 or b9_has_bluepills == 1) and b9_sabito_doses == 0:
    // P12: BluePills convert (identified as Sabito, single slot)
    ~ b9_has_bluepills = 0
    ~ b9_sabito_doses = 2
    **Took Sabito 2 doses (Backpack).**
}
{ pre29 > 0:
    **Have Sabito. Doses: {b9_sabito_doses}.**
}""")]

# 346 clear potion counts.
PATCHES[346] = [("str",
"""~ b9_has_boza = 0
~ has_backpack = 0
**Discarded Backpack and contents.**""",
"""~ b9_has_boza = 0
// P19: clear potion counts (was stranded Laumspur/Healing)
~ laumspur_potion = 0
~ healing_potion = 0
~ has_backpack = 0
**Discarded Backpack and contents.**""")]

# 261 honest gates.
PATCHES[261] = [("str",
"""- (droppack261)
~ temp _d261 = b9_remove_one_pack_item()
**Dropped Backpack Item. Pack: {pack_used()}/8.**
-> sect280
- (dropweap261)
~ temp _w261 = b9_remove_one_weapon()
**Dropped Weapon. Weapons: {weapons}.**
-> sect280""",
"""- (droppack261)
// P19: honest gate on return (was unconditional)
~ temp _d261 = b9_remove_one_pack_item()
{ _d261 == 1:
    **Dropped Backpack Item. Pack: {pack_used()}/8.**
- else:
    **Have nothing to drop.**
}
-> sect280
- (dropweap261)
~ temp _w261 = b9_remove_one_weapon()
{ _w261 == 1:
    **Dropped Weapon. Weapons: {weapons}.**
- else:
    **Have nothing to drop.**
}
-> sect280""")]

# 289 Use-verb.
PATCHES[289] = [("str",
"+ {b9_sabito_doses > 0} [Some Sabito.] **Some Sabito.** -> sect25",
"""// P19: Use-verb (was noun-only consumable gate)
+ {b9_sabito_doses > 0} [Use some Sabito.] **Use some Sabito.** -> sect25""")]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P19 marker (bug)",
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
    # Verify sections.
    k177 = tables.get(177, "")
    if "Left 6 Arrows (no Bow)" not in k177:
        errors.append("sect177 Left-no-Bow missing")
    if "-> sect197" not in k177:
        errors.append("sect177 divert 197 missing")
    k25 = tables.get(25, "")
    if "pre25" not in k25 or "Used 1 Sabito dose" not in k25 or "No Sabito dose" not in k25:
        errors.append("sect25 single-message missing")
    for d in (298, 41):
        if f"-> sect{d}" not in k25:
            errors.append(f"sect25 divert {d} missing")
    k29 = tables.get(29, "")
    if "pre29" not in k29 or "Took Sabito" not in k29 or "Have Sabito" not in k29:
        errors.append("sect29 pre-gate missing")
    for d in (334, 278):
        if f"-> sect{d}" not in k29:
            errors.append(f"sect29 divert {d} missing")
    k346 = tables.get(346, "")
    if "laumspur_potion = 0" not in k346 or "healing_potion = 0" not in k346:
        errors.append("sect346 potion clear missing")
    if "Discarded Backpack" not in k346 or "has_backpack = 0" not in k346:
        errors.append("sect346 clear missing")
    k261 = tables.get(261, "")
    if "_d261 == 1" not in k261 or "_w261 == 1" not in k261:
        errors.append("sect261 honest gates missing")
    if k261.count("-> sect280") < 5:
        errors.append("sect261 diverts 280 missing")
    k289 = tables.get(289, "")
    if "[Use some Sabito.]" not in k289:
        errors.append("sect289 Use-verb missing")
    for d in (25, 329):
        if f"-> sect{d}" not in k289:
            errors.append(f"sect289 divert {d} missing")
    # Verify rules (direct edits).
    if "b9_wager_laumspur" not in rules or "b9_stolen_laumspur" not in rules:
        errors.append("rules Laumspur VARs missing")
    if rules.count("pack ? LaumspurPotion") < 3:
        errors.append("rules Laumspur legs missing (want 3)")
    if "laumspur_potion = laumspur_potion + b9_wager_laumspur" not in rules:
        errors.append("rules wager Laumspur restore missing")
    if "laumspur_potion = laumspur_potion + b9_stolen_laumspur" not in rules:
        errors.append("rules stolen Laumspur restore missing")
    if "b9_effective_cs(immune_mb)+eff_delta" not in rules:
        errors.append("rules combat_temp display missing")
    if rules.count("clear_potion()") < 10:
        errors.append("rules entry-dead clears missing")
    if "P19: clear flags on entry-dead" not in rules:
        errors.append("rules entry-dead marker missing")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1
    print(f"P19 done: patched={sorted(patched)} skipped={sorted(skipped)}")
    report_missing(PATCHES, set(tables.keys()), [])
    print(f"TODO remaining: {todo_counts(FULL, CHUNKS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
