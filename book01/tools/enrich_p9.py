#!/usr/bin/env python3
"""P9 pickup-feedback enrichment for Book 1 draft (idempotent, stdlib only).

Closes user-reported silent-pickup gap + 3 missed weapon offers:
- gold/special auto-take migrate to take_gold/take_special tunnels (toolkit prints).
- 267/319/346 add missing offer_weapon (ingest item=0 signal, no TODO emitted).
- 307 exchange verifies offer_weapon_exchange UI (P5 explicit, feedback in rules.ink tunnel).
- toolkit.ink offer_* Take/Swap prints applied via tools/p9_toolkit_patch.py (separate, engine file).

No book sentences embedded. Match patterns use code context only
(divert targets + Inkcode lines scoped per-knot).

Workflow:
    python tools/draft_book01.py
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    python tools/enrich_p5.py
    python tools/enrich_p6.py
    python tools/p9_toolkit_patch.py   (toolkit.ink only, once)
    python tools/enrich_p9.py
    <inklecate> build/full/book01_full.ink

Idempotent: generic gold/special skip knots already containing
take_gold/take_special; explicit weapon patches skip if offer already present.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS
from lw_ops import ADD_SPECIAL_RE, take_gold_line, take_special_line

HERE = Path(__file__).resolve().parent
BOOK01 = HERE.parent
FULL = BOOK01 / "build" / "full"




def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    gold_migrated = 0
    special_migrated = 0

    # Phase A: generic gold/special migration (code-only, prose-free).
    for fname in CHUNKS:
        text = data[fname]
        _, spans = split_knots(text)
        # process back-to-front to keep offsets stable
        for sid, s, e in reversed(spans):
            knot = text[s:e]
            orig = knot
            # skip if already migrated
            if "~ add_gold(" in knot and "-> take_gold(" not in knot:
                # replace each ~ add_gold(N) with P9 comment + tunnel call
                knot = re.sub(r"~ add_gold\((-?\d+)\)",
                              lambda m: take_gold_line(m.group(1)), knot)
                gold_migrated += orig.count("~ add_gold(")
            if "~ add_special(" in knot and "-> take_special(" not in knot:
                knot = re.sub(ADD_SPECIAL_RE,
                              lambda m: take_special_line(m.group(1)), knot)
                special_migrated += orig.count("~ add_special(")
            if knot != orig:
                text = text[:s] + knot + text[e:]
        data[fname] = text

    # Phase B: explicit weapon offers + exchange feedback.
    # 267: single divert -> sect125, add Dagger offer before it.
    fname, s, e = get_knot_span(data, CHUNKS, 267)
    knot = data[fname][s:e]
    if "offer_weapon(Dagger)" not in knot:
        old = "-> sect125"
        if old not in knot:
            errors.append("sect267 missing -> sect125")
        else:
            new = "// P9: Dagger offer missed (item=0 signal, Message narrative only)\n-> offer_weapon(Dagger) ->\n-> sect125"
            # replace last occurrence (the divert line)
            idx = knot.rfind(old)
            knot = knot[:idx] + new + knot[idx+len(old):]
            data[fname] = data[fname][:s] + knot + data[fname][e:]
    # 346: single divert -> sect14, add Spear offer.
    fname, s, e = get_knot_span(data, CHUNKS, 346)
    knot = data[fname][s:e]
    if "offer_weapon(Spear)" not in knot:
        old = "-> sect14"
        if old not in knot:
            errors.append("sect346 missing -> sect14")
        else:
            new = "// P9: Spear offer missed (item=0 signal)\n-> offer_weapon(Spear) ->\n-> sect14"
            idx = knot.rfind(old)
            knot = knot[:idx] + new + knot[idx+len(old):]
            data[fname] = data[fname][:s] + knot + data[fname][e:]
    # 319: gold now take_gold, add Dagger offer after it.
    fname, s, e = get_knot_span(data, CHUNKS, 319)
    knot = data[fname][s:e]
    if "offer_weapon(Dagger)" not in knot:
        old = "-> take_gold(20) ->"
        if old not in knot:
            # fallback: pre-migration form (if generic skipped)
            old2 = "~ add_gold(20)"
            if old2 not in knot:
                errors.append("sect319 missing take_gold(20) and add_gold(20)")
            else:
                new2 = "// P9: feedback via take_gold\n-> take_gold(20) ->\n// P9: Dagger offer missed (gold-only P4)\n-> offer_weapon(Dagger) ->"
                knot = knot.replace(old2, new2, 1)
                data[fname] = data[fname][:s] + knot + data[fname][e:]
                gold_migrated += 1
        else:
            new = "-> take_gold(20) ->\n// P9: Dagger offer missed (gold-only P4)\n-> offer_weapon(Dagger) ->"
            knot = knot.replace(old, new, 1)
            data[fname] = data[fname][:s] + knot + data[fname][e:]
    # 307: exchange via offer_weapon_exchange (P5 explicit UI, feedback in rules.ink).
    # Verify-only: fail-loud if P5 conversion missing or old auto block remains.
    fname, s, e = get_knot_span(data, CHUNKS, 307)
    knot = data[fname][s:e]
    if "-> offer_weapon_exchange(Warhammer) ->" not in knot:
        errors.append("sect307 missing offer_weapon_exchange (P5 conversion failed)")
    else:
        if "{ LIST_COUNT(weapons) >= 1 and not (weapons ? Warhammer):" in knot:
            errors.append("sect307 old auto-exchange still present (P5 conversion failed)")
        if "-> offer_meals(1) ->" not in knot:
            errors.append("sect307 missing offer_meals(1)")
        if "~ remove_one_weapon()" in knot:
            errors.append("sect307 old remove_one_weapon still present (P5 conversion failed)")

    if errors:
        print("P9 FAIL:")
        for er in errors:
            print(f"  {er}")
        sys.exit(1)

    # P9 idempotent: LF to match p2..p6/fix (None wrote CRLF on Win, drift on re-run).
    save_chunks(FULL, data, newline="\n")
    print(f"P9 OK: gold_migrated={gold_migrated} special_migrated={special_migrated}")

if __name__ == "__main__":
    main()
