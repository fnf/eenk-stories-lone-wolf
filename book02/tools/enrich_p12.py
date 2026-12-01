#!/usr/bin/env python3
"""P12 content enrichment for Book 2 draft (idempotent, stdlib only).

Review round 3 (Nov 21):
- Seal gates: 149 Show->223, 250 Reveal->223, 80 Show->15 gated on
  {special ? Seal} (honest/no-Seal alternatives already open, 0 divert).
- Shops: 181 + 266 gain Short Sword 3GC buy (gives Sword; merged Armory
  has no ShortSword; Sword 4GC kept; 266 sell Sword 3GC unchanged,
  buy-3/sell-3 no-loss loop harmless, no profit).
- 308 Portholes verified adequate (per-spin result prints), no change.
- Sommerswerd Sword+Broadsword WS verified correct per footnote (Short/
  Sword/Broadsword each grant proficiency), no change.

No book sentences embedded. Match patterns use code context only
(divert targets + Ink code lines scoped per-knot).

Workflow:
    python tools/enrich_p11.py
    python tools/p12_toolkit_patch.py
    python tools/enrich_p12.py
    <inklecate> build/full/book02_full.ink

Idempotent: skips knots with // P12-DONE:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS
from lw_ops import gate_first_ungated_choice

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P12-DONE:"

# Seal-gate op: gate the first ungated P8-bold choice to a target.
# Shared shape (tools/lw_ops.gate_first_ungated_choice); the per-book
# op list is the (section, target, cond) triples in main().
gate_choice_ungated = gate_first_ungated_choice


def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = []

    # --- Seal gates (149/250 ->223, 80 ->15) ---
    for sid, target in [(149, 223), (250, 223), (80, 15)]:
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot and "{special ? Seal}" in knot:
            print(f"sect{sid} P12 seal-gate present, skip")
            continue
        knot2, n = gate_choice_ungated(knot, target, "special ? Seal")
        if n == 0:
            if "{special ? Seal}" in knot and f"-> sect{target}" in knot:
                print(f"sect{sid} seal-gate present (no marker), mark")
                knot2 = knot
            else:
                errors.append(f"sect{sid} missing ungated choice ->sect{target}")
                continue
        if MARKER not in knot2:
            # Tolerant marker insert: after CHECKPOINT (pre-migration) or after
            # header/healing (post @autocheckpoint). Idempotent via MARKER check.
            _ml = f"{MARKER} seal-gate to {target} on Seal, 0 divert\n"
            if "# CHECKPOINT\n" in knot2:
                knot2 = knot2.replace("# CHECKPOINT\n", "# CHECKPOINT\n" + _ml, 1)
            elif "~ end_section_healing(0)\n" in knot2:
                knot2 = knot2.replace("~ end_section_healing(0)\n", "~ end_section_healing(0)\n" + _ml, 1)
            else:
                knot2 = knot2.replace(f"=== sect{sid} ===\n", f"=== sect{sid} ===\n" + _ml, 1)
        data[fn] = data[fn][:s] + knot2 + data[fn][e:]
        patched.append(sid)

    # --- Shop 181: Short Sword 3GC (gives Sword) ---
    fn, s, e = get_knot_span(data, CHUNKS, 181)
    if fn is None:
        errors.append("sect181 missing")
    else:
        knot = data[fn][s:e]
        if "buy181_short" in knot:
            print("sect181 P12 short-sword present, skip")
        else:
            old_buy = "+ {gold >= 4 and not (weapons ? Sword)} [Sword 4GC] **Sword 4GC** -> buy181_sword"
            new_buy = (old_buy + "\n"
                       "+ {gold >= 3 and not (weapons ? Sword)} [Short Sword 3GC] **Short Sword 3GC** -> buy181_short")
            old_knot = ("- (buy181_sword)\n"
                        "-> offer_buy_weapon(Sword, 4) ->\n"
                        "-> shop181")
            new_knot = (old_knot + "\n"
                        "- (buy181_short)\n"
                        "-> offer_buy_weapon(Sword, 3) ->\n"
                        "-> shop181")
            if old_buy not in knot or old_knot not in knot:
                errors.append("sect181 shop pattern missing")
            else:
                knot = knot.replace(old_buy, new_buy, 1).replace(old_knot, new_knot, 1)
                knot = knot.replace(
                    "// P5-DONE: multi-buy loop (Short Sword merged Sword@4, FurBlanket unoffered)",
                    "// P5-DONE: multi-buy loop (Short Sword merged Sword@4, FurBlanket unoffered)\n// P12-DONE: Short Sword 3GC buy (gives Sword)",
                    1,
                )
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched.append(181)

    # --- Shop 266: Short Sword 3GC (gives Sword) ---
    fn, s, e = get_knot_span(data, CHUNKS, 266)
    if fn is None:
        errors.append("sect266 missing")
    else:
        knot = data[fn][s:e]
        if "buy266_short" in knot:
            print("sect266 P12 short-sword present, skip")
        else:
            old_buy = "+ {gold >= 4 and not (weapons ? Sword)} [Buy Sword 4GC] **Buy Sword 4GC** -> buy266_sword"
            new_buy = (old_buy + "\n"
                       "+ {gold >= 3 and not (weapons ? Sword)} [Buy Short Sword 3GC] **Buy Short Sword 3GC** -> buy266_short")
            old_knot = ("- (buy266_sword)\n"
                        "-> offer_buy_weapon(Sword, 4) ->\n"
                        "-> shop266")
            new_knot = (old_knot + "\n"
                        "- (buy266_short)\n"
                        "-> offer_buy_weapon(Sword, 3) ->\n"
                        "-> shop266")
            if old_buy not in knot or old_knot not in knot:
                errors.append("sect266 shop pattern missing")
            else:
                knot = knot.replace(old_buy, new_buy, 1).replace(old_knot, new_knot, 1)
                knot = knot.replace(
                    "// P5-DONE: buy/sell loop (Short Sword merged Sword@4, sells gated gold<50)",
                    "// P5-DONE: buy/sell loop (Short Sword merged Sword@4, sells gated gold<50)\n// P12-DONE: Short Sword 3GC buy (gives Sword; sell Sword 3GC unchanged)",
                    1,
                )
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched.append(266)

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1

    save_chunks(FULL, data)
    print(f"P12 done: patched={patched}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
