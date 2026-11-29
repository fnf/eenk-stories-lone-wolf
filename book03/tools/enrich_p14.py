#!/usr/bin/env python3
"""P14 review-round-6 fixes for Book 3 draft (idempotent, stdlib only).

Content review (Nov 29): actual-delta prints, silent-loss feedback
parity (B2 P14), No-Backpack accuracy. Zero logic change except print
accuracy + feedback (no divert/gate/stat changes).

Patches (all per-knot, marker // P14-DONE:):
- 12 expedition kit: capture ~ temp got12 = add_meals_partial(3),
  conditional evening meal ({meals>0} instead of deduct-then-floor,
  same result), No-Backpack branch message + delta print
  (+{got12} Meals). Offer/swap flow unchanged.
- 303 OrnateKey: Dropped print after ~ special -= OrnateKey
  (was silent consume in lock).
- 267 GlowingCrystal: Dropped print after Doomstone discard
  (was silent auto-loss).
- 258 Bracelet: Dropped print after psychic-attack discard
  (was silent; alive-only, after lw_dead game_over check).
- 152 wager: Paid {stake152} + Pouch {gold} prefix on spin print
  (spend was silent; stake exact, no cap on spend).

Rules.ink (direct source edits, not here):
- offer_alether Drink: Drank (+4 CS) confirmation (was silent).
- vet_meals: pack-aware cap (Laumspur 1 slot + Meals 8 = 9
  overflowed; now trims to pack 8).

No book sentences embedded. Match patterns use code context only
(knot header + P2..P13 markers + Ink code lines scoped per-knot).

Workflow:
    python tools/enrich_p13.py
    python tools/enrich_p14.py
    python ../tools/fix_bold_cond.py --book 03
    <inklecate> build/full/book03_full.ink

Idempotent: skips knots with // P14-DONE:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4 style: per-book op list over shared harness (tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"

MARKER = "// P14-DONE:"
BP = '{"\"}'  # bold-cond prefix (fix_bold_cond.py adds to bare **)


def _swap(knot, olds, new, label, errors):
    """Replace exactly one of `olds` variants with `new`; else error."""
    for old in olds:
        if knot.count(old) == 1:
            return knot.replace(old, new, 1), True
    errors.append(f"{label} anchor found 0x (want 1x of {len(olds)} variants)")
    return knot, False


def patch_12(data, errors, patched):
    sid = 12
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect12 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect12 P14 present, skip")
        return
    if "offer_pack_slots(Rope, 2)" not in knot or "offer_pack_slots(Furs, 2)" not in knot:
        errors.append("sect12 missing P10 offer kit (run enrich_p10 first)")
        return
    olds = [
        ("-> offer_pack_slots(Rope, 2) ->\n"
         "-> offer_pack_slots(Furs, 2) ->\n"
         "~ add_meals_partial(3)\n"
         "~ meals = meals - 1\n"
         "{ meals < 0:\n"
         "    ~ meals = 0\n"
         "}\n"
         f"{BP}**Took expedition kit. Meals: {{meals}}. Pack: {{pack}}.**"),
        ("-> offer_pack_slots(Rope, 2) ->\n"
         "-> offer_pack_slots(Furs, 2) ->\n"
         "~ add_meals_partial(3)\n"
         "~ meals = meals - 1\n"
         "{ meals < 0:\n"
         "    ~ meals = 0\n"
         "}\n"
         "**Took expedition kit. Meals: {meals}. Pack: {pack}.**"),
    ]
    new = (
        MARKER + " actual-delta kit (+got12, conditional evening meal, No-Backpack branch)\n"
        "-> offer_pack_slots(Rope, 2) ->\n"
        "-> offer_pack_slots(Furs, 2) ->\n"
        "~ temp got12 = add_meals_partial(3)\n"
        "{ meals > 0:\n"
        "    ~ meals = meals - 1\n"
        "}\n"
        "{ has_backpack == 0:\n"
        f"    {BP}**No Backpack: left expedition kit.**\n"
        "- else:\n"
        f"    {BP}**Took expedition kit (+{{got12}} Meals). Meals: {{meals}}. Pack: {{pack}}.**\n"
        "}"
    )
    knot, ok = _swap(knot, olds, new, "sect12 kit", errors)
    if not ok:
        return
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_303(data, errors, patched):
    sid = 303
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect303 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect303 P14 present, skip")
        return
    old = "~ special -= OrnateKey\n"
    if knot.count(old) != 1:
        errors.append("sect303 OrnateKey loss anchor found Nx (want 1x)")
        return
    new = (MARKER + " Dropped feedback (was silent consume)\n"
           "~ special -= OrnateKey\n"
           f"{BP}**Dropped OrnateKey. Special: {{special}}.**\n")
    knot = knot.replace(old, new, 1)
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_267(data, errors, patched):
    sid = 267
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect267 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect267 P14 present, skip")
        return
    old = "~ special -= GlowingCrystal\n"
    if knot.count(old) != 1:
        errors.append("sect267 GlowingCrystal loss anchor found Nx (want 1x)")
        return
    new = (MARKER + " Dropped feedback (was silent auto-loss)\n"
           "~ special -= GlowingCrystal\n"
           f"{BP}**Dropped GlowingCrystal. Special: {{special}}.**\n")
    knot = knot.replace(old, new, 1)
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_258(data, errors, patched):
    sid = 258
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect258 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect258 P14 present, skip")
        return
    old = "~ special -= Bracelet\n-> sect63"
    if knot.count(old) != 1:
        errors.append("sect258 Bracelet loss anchor found Nx (want 1x)")
        return
    new = (MARKER + " Dropped feedback (was silent; alive-only)\n"
           "~ special -= Bracelet\n"
           f"{BP}**Dropped Bracelet. Special: {{special}}.**\n"
           "-> sect63")
    knot = knot.replace(old, new, 1)
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_152(data, errors, patched):
    sid = 152
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect152 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect152 P14 present, skip")
        return
    if "~ add_gold(0 - stake152)" not in knot:
        errors.append("sect152 missing P2 wager spend (run enrich_p2 first)")
        return
    olds = [
        (f"~ add_gold(0 - stake152)\n"
         f"{BP}**You pick {{face152}} vs {{stake152}}.**"),
        ("~ add_gold(0 - stake152)\n"
         "**You pick {face152} vs {stake152}.**"),
    ]
    new = (MARKER + " Paid/Pouch prefix (spend was silent; stake exact)\n"
           "~ add_gold(0 - stake152)\n"
           f"{BP}**Paid {{stake152}}. Pouch {{gold}}. "
           "You pick {face152} vs {stake152}.**")
    knot, ok = _swap(knot, olds, new, "sect152 wager print", errors)
    if not ok:
        return
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = []

    patch_12(data, errors, patched)
    patch_303(data, errors, patched)
    patch_267(data, errors, patched)
    patch_258(data, errors, patched)
    patch_152(data, errors, patched)

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    if patched:
        save_chunks(FULL, data)
    print(f"P14 done: patched {patched} ({len(patched)}/5)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
