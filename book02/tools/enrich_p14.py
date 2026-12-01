#!/usr/bin/env python3
"""P14 review-round-4 fixes for Book 2 draft (idempotent, stdlib only).

Content review (Nov 29): actual-delta prints at 50GC cap, silent-pickup
feedback parity, R1 cleanup parity, RNT label clarity. Zero logic change
except print accuracy + feedback (no divert/gate/stat changes).

Patches (all per-knot, marker // P14-DONE:):
- 266 sell dispatcher: capture gold before add_gold, print actual
  {gold - gain_before266} instead of theoretical price (50-cap
  truncation misreported, e.g. 49+6 printed +6 for actual +1).
  Stepper shape preserved (Top3/Buy4/Sell4, P13 blowup fix intact).
- 106 MagicSpear: ~ special += -> take_special() tunnel (Took print +
  dup guard, Sommerswerd 79/123 parity).
- 7/270 R1 early-win: add ~ clear_potion() (engine win-branch parity;
  harmless today, potion_active always 0 in Book 2).
- 238 Cartwheel exact/adjacent: print actual {gold - before238}
  instead of theoretical {gain238} (50-cap divergence; cart_won
  already actual since P7, header Won/40 unchanged).
- 327 papers: append Pouch {gold} to Bought/Took (poor Take-all hid
  amount paid; Buy/Take-all/Decline + flag unchanged).
- 31 physician Backpack: wrap has_backpack=1 in {==0} guard + Took
  print (was silent unconditional set).
- 308 Portholes +6 wins: capture before308, print actual
  {gold - before308} (50-cap truncation; -3 losses exact, untouched).
- 7/270 R1 label: "Round 1" -> "Round 1 (surprise +2)" (disambiguate
  phase-2 restart; label only, 0 divert).

No book sentences embedded. Match patterns use code context only
(knot header + P2..P13 markers + Ink code lines scoped per-knot).

Workflow:
    python tools/enrich_p13.py
    python tools/enrich_p14.py
    python ../tools/fix_bold_cond.py --book 02
    <inklecate> build/full/book02_full.ink

Idempotent: skips knots with // P14-DONE:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4 style: per-book op list over shared harness (tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"

MARKER = "// P14-DONE:"
BP = '{""}'  # bold-cond prefix (fix_bold_cond.py adds to bare indented **)

def _insert_marker(knot, sid, suffix):
    """Tolerant MARKER insert after CHECKPOINT (pre-migration) or header/healing
    (post @autocheckpoint). Idempotent: no-op if MARKER already present."""
    if MARKER in knot:
        return knot
    ml = MARKER + suffix + "\n"
    if "# CHECKPOINT\n" in knot:
        return knot.replace("# CHECKPOINT\n", "# CHECKPOINT\n" + ml, 1)
    if "~ end_section_healing(0)\n" in knot:
        return knot.replace("~ end_section_healing(0)\n", "~ end_section_healing(0)\n" + ml, 1)
    return knot.replace(f"=== sect{sid} ===\n", f"=== sect{sid} ===\n" + ml, 1)


def _swap(knot, olds, new, label, errors):
    """Replace exactly one of `olds` variants with `new`; else error."""
    for old in olds:
        if knot.count(old) == 1:
            return knot.replace(old, new, 1), True
    errors.append(f"{label} anchor found 0x (want 1x of {len(olds)} variants)")
    return knot, False


def patch_266(data, errors, patched):
    sid = 266
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect266 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect266 P14 present, skip")
        return
    if "// P13-DONE:" not in knot or "- (sell266_do)" not in knot:
        errors.append("sect266 missing P13 stepper (run enrich_p13 first)")
        return
    # Temp decl after sell dispatcher header (once).
    anchor = "- (sell266_do)\n"
    if knot.count(anchor) != 1:
        errors.append("sect266 sell266_do header found Nx (want 1x)")
        return
    if "gain_before266" in knot:
        errors.append("sect266 already has gain_before266 (partial P14?)")
        return
    knot = knot.replace(anchor, anchor + "~ temp gain_before266 = 0\n", 1)
    sells = [("Sword", 3), ("Dagger", 1), ("Broadsword", 6), ("Warhammer", 5),
             ("Spear", 4), ("Mace", 3), ("Axe", 2)]
    for weapon, price in sells:
        olds = [
            f"    ~ drop_weapon({weapon})\n    ~ add_gold({price})\n    {BP}**Sold {weapon} for {price}GC.**",
            f"    ~ drop_weapon({weapon})\n    ~ add_gold({price})\n    **Sold {weapon} for {price}GC.**",
        ]
        new = (f"    ~ gain_before266 = gold\n    ~ drop_weapon({weapon})\n"
               f"    ~ add_gold({price})\n    {BP}**Sold {weapon} for "
               f"{{gold - gain_before266}}GC.**")
        knot, ok = _swap(knot, olds, new, f"sect266 sell {weapon}", errors)
        if not ok:
            return
    # Staff uses Quarterstaff weapon id with "Staff" label.
    olds = [
        f"    ~ drop_weapon(Quarterstaff)\n    ~ add_gold(2)\n    {BP}**Sold Staff for 2GC.**",
        f"    ~ drop_weapon(Quarterstaff)\n    ~ add_gold(2)\n    **Sold Staff for 2GC.**",
    ]
    new = (f"    ~ gain_before266 = gold\n    ~ drop_weapon(Quarterstaff)\n"
           f"    ~ add_gold(2)\n    {BP}**Sold Staff for "
           f"{{gold - gain_before266}}GC.**")
    knot, ok = _swap(knot, olds, new, "sect266 sell Staff", errors)
    if not ok:
        return
    knot = knot.replace(
        "// P13-DONE: stepper Buy/Sell (inkcpp 18-choice loop blowup fix; 0 logic change)",
        "// P13-DONE: stepper Buy/Sell (inkcpp 18-choice loop blowup fix; 0 logic change)\n"
        + MARKER + " sell actual-delta prints (50-cap; stepper intact)",
        1,
    )
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_106(data, errors, patched):
    sid = 106
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect106 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect106 P14 present, skip")
        return
    old = "~ special += MagicSpear\n-> sect320"
    if knot.count(old) != 1:
        errors.append("sect106 MagicSpear acquire anchor found Nx (want 1x)")
        return
    new = ("// P14-DONE: take_special feedback (Sommerswerd parity)\n"
           "-> take_special(MagicSpear) ->\n-> sect320")
    knot = knot.replace(old, new, 1)
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_r1(sid, foe, data, errors, patched):
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append(f"sect{sid} missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print(f"sect{sid} P14 present, skip")
        return
    # Early-win cleanup parity (engine win branches clear potion).
    old_win = ('{ foe_end_%d <= 0 and lw_dead == 0:\n'
               '    ~ combat_result = "win"\n}') % sid
    if knot.count(old_win) != 1:
        errors.append(f"sect{sid} R1 win anchor found Nx (want 1x)")
        return
    new_win = ('{ foe_end_%d <= 0 and lw_dead == 0:\n'
               '    ~ combat_result = "win"\n'
               '    ~ clear_potion()\n}') % sid
    knot = knot.replace(old_win, new_win, 1)
    # Label clarity (phase-1 vs phase-2 restart).
    old_lab = f"**Round 1: {foe} (CS 28,"
    if knot.count(old_lab) != 1:
        errors.append(f"sect{sid} R1 label anchor found Nx (want 1x)")
        return
    knot = knot.replace(old_lab, f"**Round 1 (surprise +2): {foe} (CS 28,", 1)
    knot = _insert_marker(knot, sid, " R1 clear_potion + label (0 divert)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_238(data, errors, patched):
    sid = 238
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect238 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect238 P14 present, skip")
        return
    if "~ before238 = gold" not in knot:
        errors.append("sect238 missing P7 before238 snapshot")
        return
    for kind in ("exact", "adjacent"):
        olds = [
            f"{BP}**Spin {{spin238}}: {kind} +{{gain238}}.**",
            f"**Spin {{spin238}}: {kind} +{{gain238}}.**",
        ]
        new = f"{BP}**Spin {{spin238}}: {kind} +{{gold - before238}}.**"
        found = False
        for old in olds:
            if knot.count(old) == 1:
                knot = knot.replace(old, new, 1)
                found = True
                break
        if not found:
            errors.append(f"sect238 {kind} print anchor found 0x")
            return
    knot = _insert_marker(knot, sid, " actual-delta spin prints (50-cap)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_327(data, errors, patched):
    sid = 327
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect327 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect327 P14 present, skip")
        return
    swaps = [
        ("**Bought papers for 6GC.**",
         "**Bought papers for 6GC. Pouch {gold}GC.**"),
        ("**Took papers.**",
         "**Took papers. Pouch {gold}GC.**"),
    ]
    for old_core, new_core in swaps:
        olds = [old_core, old_core]  # 327 prints are unindented (no prefix)
        if knot.count(olds[0]) != 1:
            errors.append(f"sect327 '{old_core}' anchor found Nx (want 1x)")
            return
        knot = knot.replace(olds[0], new_core, 1)
    knot = _insert_marker(knot, sid, " pouch prints (Buy/Take/Decline kept)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_31(data, errors, patched):
    sid = 31
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect31 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect31 P14 present, skip")
        return
    old = "~ has_backpack = 1\n"
    if knot.count(old) != 1:
        errors.append("sect31 backpack anchor found Nx (want 1x)")
        return
    new = ("// P14-DONE: Backpack guard + feedback (was silent set)\n"
           "{ has_backpack == 0:\n"
           "    ~ has_backpack = 1\n"
           f"    {BP}**Took Backpack.**\n"
           "}\n")
    knot = knot.replace(old, new, 1)
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_308(data, errors, patched):
    sid = 308
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect308 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect308 P14 present, skip")
        return
    anchor = "~ temp mep308 = 0\n"
    if knot.count(anchor) != 1:
        errors.append("sect308 temp anchor found Nx (want 1x)")
        return
    if "before308" in knot:
        errors.append("sect308 already has before308 (partial P14?)")
        return
    knot = knot.replace(anchor, anchor + "~ temp before308 = 0\n", 1)
    wins = [
        ("portholes +6", "portholes +{gold - before308}"),
        ("win +6", "win +{gold - before308}"),
    ]
    for old_tail, new_tail in wins:
        olds = [
            f"    ~ add_gold(6)\n    {BP}**You {{me308}} vs {{o1_308}}/{{o2_308}}: {old_tail}.**",
            f"    ~ add_gold(6)\n    **You {{me308}} vs {{o1_308}}/{{o2_308}}: {old_tail}.**",
        ]
        new = (f"    ~ before308 = gold\n    ~ add_gold(6)\n"
               f"    {BP}**You {{me308}} vs {{o1_308}}/{{o2_308}}: {new_tail}.**")
        knot, ok = _swap(knot, olds, new, f"sect308 {old_tail}", errors)
        if not ok:
            return
    knot = _insert_marker(knot, sid, " actual-delta +6 prints (50-cap)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = []

    patch_266(data, errors, patched)
    patch_106(data, errors, patched)
    patch_r1(7, "Dorier + Ganon", data, errors, patched)
    patch_r1(270, "Ganon + Dorier", data, errors, patched)
    patch_238(data, errors, patched)
    patch_327(data, errors, patched)
    patch_31(data, errors, patched)
    patch_308(data, errors, patched)

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    print(f"P14 done: patched={patched}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
