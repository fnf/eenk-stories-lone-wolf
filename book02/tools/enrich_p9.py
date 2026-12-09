#!/usr/bin/env python3
"""P9 review-round 2 enrichment for Book 2 draft (idempotent, stdlib only).

Fixes audit P0/P1 + feedback gaps on top of draft+p2..p7:
- 240 Healing-conditional restore (full if Healing else half lost via INT)
- take_gold/take_special migration (silent auto-pickups -> feedback tunnels)
  Excludes loops with prints: 93 donate, 238 loop gains, 266 sells, 283 meal,
  308 loop, 327 buy (all already print). 238 token migrates.
- 86/231 weapon autos -> offer_weapon (overflow-safe + feedback)
- 165 sale feedback (take_gold + Sold print)
- 139/144/228 meal autos -> take_meals (partial-aware feedback)
- 338 drop print (explicit erase feedback)
- 350 Continue-split (46.4 wrapped -> 23.8+22.6, stitch, preserves END)

No book sentences embedded. Match patterns use code context only
(divert targets + Ink code lines scoped per-knot + structural line idx).

Workflow:
    python tools/draft_book02.py --force
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    python tools/enrich_p5.py
    python tools/p6_toolkit_patch.py
    python tools/enrich_p6.py
    python tools/p7_toolkit_patch.py
    python tools/enrich_p7.py
    python tools/p9_toolkit_patch.py
    python tools/enrich_p9.py
    <inklecate> build/full/book02_full.ink

Idempotent: generic migration skips knots with // P9:; explicit ops skip
if marker present. Fails loudly (exit 1) if expected pattern missing.

Requires toolkit.ink P9 (take_meals/take_special-dup) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import knot_spans, load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS
from lw_ops import ADD_SPECIAL_RE, take_gold_line, take_special_line

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P9:"

# Knots where generic gold migration must skip (already print or loop shows pouch).
# 238 handled specially (token only).
SKIP_GOLD = {93, 266, 283, 308, 327}


def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    gold_migrated = 0
    special_migrated = 0

    # Phase A: generic gold/special migration (code-only).
    for fn in CHUNKS:
        text = data[fn]
        for sid, s, e in reversed(knot_spans(text)):
            # Refresh text view after each edit? Use data[fn] as source.
            # To keep offsets stable, process back-to-front on current data[fn].
            cur_text = data[fn]
            # Re-find span (offsets shift only after e, safe back-to-front)
            knot = cur_text[s:e]
            if MARKER in knot:
                # Already P9-processed (explicit or generic), skip generic to avoid double.
                # But generic marker is also // P9:, so first run migrates, second skips. Good.
                continue
            if sid in SKIP_GOLD:
                continue
            orig = knot
            if sid == 238:
                # Token only: ~ add_gold(1) inside got_238_token block. Loop gains keep add_gold.
                if "~ add_gold(1)" in knot:
                    knot = knot.replace(
                        "~ add_gold(1)",
                        "// P9: feedback via take_gold (token once; loop gains keep add_gold + Spin prints)\n    -> take_gold(1) ->",
                        1,
                    )
                    gold_migrated += 1
            else:
                if "~ add_gold(" in knot:
                    # Match ~ add_gold(<expr>) where expr has no paren (all current cases).
                    new_knot, n = re.subn(r"~ add_gold\(([^)]+)\)",
                                        lambda m: take_gold_line(m.group(1).strip()), knot)
                    if n:
                        knot = new_knot
                        gold_migrated += n
                if "~ add_special(" in knot:
                    new_knot, n = re.subn(ADD_SPECIAL_RE,
                                        lambda m: take_special_line(m.group(1).strip()), knot)
                    if n:
                        knot = new_knot
                        special_migrated += n
            if knot != orig:
                data[fn] = cur_text[:s] + knot + cur_text[e:]

    # Phase B: explicit patches (all idempotent via marker checks).
    # 240: Healing-conditional restore (full if Healing else half lost via loop).
    fn, s, e = get_knot_span(data, CHUNKS, 240)
    if fn is None:
        errors.append("sect240 missing")
    else:
        knot = data[fn][s:e]
        if "P9: Healing-conditional restore" not in knot:
            anchor = "~ end_section_healing(0)\n"
            if anchor not in knot:
                errors.append("sect240 missing healing anchor")
            else:
                insert = (
                    "// P9: Healing-conditional restore (full if Healing else half lost)\n"
                    "{ has_disc(Healing):\n"
                    "    ~ lw_end = lw_end_max\n"
                    "    **Restored to full END {lw_end}/{lw_end_max}.**\n"
                    "- else:\n"
                    "    ~ temp lost240 = lw_end_max - lw_end\n"
                    "    ~ temp half240 = INT(lost240 / 2)\n"
                    "    ~ lw_end = lw_end + half240\n"
                    "    { lw_end > lw_end_max:\n"
                    "        ~ lw_end = lw_end_max\n"
                    "    }\n"
                    "    **Restored half lost END {lw_end}/{lw_end_max}.**\n"
                    "}\n"
                )
                knot = knot.replace(anchor, anchor + insert, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
        else:
            print("sect240 restore present, skip")

    # 86: auto +3 +Mace silent + overflow risk -> take_gold + offer_weapon.
    fn, s, e = get_knot_span(data, CHUNKS, 86)
    if fn is None:
        errors.append("sect86 missing")
    else:
        knot = data[fn][s:e]
        if "P9: 86 feedback + overflow-safe" not in knot:
            # Generic phase already migrated add_gold(3) if no marker; but 86 had no marker,
            # so generic migrated gold to take_gold. Now handle weapon.
            # Cases: pre-generic (add_gold+add_weapon) or post-generic (take_gold+add_weapon).
            if "~ add_weapon(Mace)" in knot:
                old_w = "~ add_weapon(Mace)"
                new_w = ("// P9: 86 feedback + overflow-safe (was auto silent)\n"
                         "-> offer_weapon(Mace) ->")
                knot = knot.replace(old_w, new_w, 1)
                # If gold not yet migrated (e.g., rerun after explicit only), migrate now.
                if "~ add_gold(3)" in knot:
                    knot = knot.replace(
                        "~ add_gold(3)",
                        take_gold_line("3"),
                        1,
                    )
                    gold_migrated += 1
                data[fn] = data[fn][:s] + knot + data[fn][e:]
            elif "offer_weapon(Mace)" in knot:
                print("sect86 offer present, skip")
            else:
                errors.append("sect86 missing add_weapon(Mace) and offer")
        else:
            print("sect86 P9 present, skip")

    # 231: auto +5 +Dagger +Seal -> take_gold + offer_weapon + take_special.
    fn, s, e = get_knot_span(data, CHUNKS, 231)
    if fn is None:
        errors.append("sect231 missing")
    else:
        knot = data[fn][s:e]
        if "P9: 231 feedback + overflow-safe" not in knot:
            if "~ add_weapon(Dagger)" in knot:
                knot = knot.replace(
                    "~ add_weapon(Dagger)",
                    "// P9: 231 feedback + overflow-safe (was auto silent)\n-> offer_weapon(Dagger) ->",
                    1,
                )
                # Gold/special may already be migrated by generic; migrate if not.
                if "~ add_gold(5)" in knot:
                    knot = knot.replace(
                        "~ add_gold(5)",
                        take_gold_line("5"),
                        1,
                    )
                    gold_migrated += 1
                if "~ add_special(Seal)" in knot:
                    knot = knot.replace(
                        "~ add_special(Seal)",
                        take_special_line("Seal"),
                        1,
                    )
                    special_migrated += 1
                data[fn] = data[fn][:s] + knot + data[fn][e:]
            elif "offer_weapon(Dagger)" in knot:
                print("sect231 offer present, skip")
            else:
                errors.append("sect231 missing add_weapon(Dagger) and offer")
        else:
            print("sect231 P9 present, skip")

    # 165: +40 -Seal silent sale -> take_gold + Sold print.
    fn, s, e = get_knot_span(data, CHUNKS, 165)
    if fn is None:
        errors.append("sect165 missing")
    else:
        knot = data[fn][s:e]
        if "P9: 165 sale feedback" not in knot:
            # Generic may have migrated gold already.
            if "-> take_gold(40) ->" in knot:
                # Add Sold print after special -= Seal if missing.
                if "**Sold Seal of Hammerdal" not in knot:
                    old2 = "~ special -= Seal\n-> sect186"
                    new2 = ("~ special -= Seal\n"
                            "// P9: 165 sale feedback\n"
                            "**Sold Seal of Hammerdal for 40GC.**\n"
                            "-> sect186")
                    if old2 not in knot:
                        errors.append("sect165 missing seal-drop anchor (post-generic)")
                    else:
                        knot = knot.replace(old2, new2, 1)
                        data[fn] = data[fn][:s] + knot + data[fn][e:]
                else:
                    print("sect165 Sold print present, skip")
            elif "~ add_gold(40)" in knot:
                old = "~ add_gold(40)\n~ special -= Seal\n-> sect186"
                new = ("// P9: feedback via take_gold\n"
                       "-> take_gold(40) ->\n"
                       "~ special -= Seal\n"
                       "// P9: 165 sale feedback\n"
                       "**Sold Seal of Hammerdal for 40GC.**\n"
                       "-> sect186")
                if old not in knot:
                    errors.append("sect165 missing sale anchor (pre-generic)")
                else:
                    knot = knot.replace(old, new, 1)
                    data[fn] = data[fn][:s] + knot + data[fn][e:]
                    gold_migrated += 1
            else:
                errors.append("sect165 missing gold40 patterns")
        else:
            print("sect165 P9 present, skip")

    # 139/144/228: meal autos silent -> take_meals.
    for sid in (139, 144, 228):
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if "take_meals(2)" in knot:
            print(f"sect{sid} take_meals present, skip")
            continue
        if "~ add_meals_partial(2)" in knot:
            knot = knot.replace(
                "~ add_meals_partial(2)",
                "// P9: feedback via take_meals\n-> take_meals(2) ->",
                1,
            )
            data[fn] = data[fn][:s] + knot + data[fn][e:]
        else:
            errors.append(f"sect{sid} missing add_meals_partial(2)")

    # 338: drop stitch silent erase -> Dropped print.
    fn, s, e = get_knot_span(data, CHUNKS, 338)
    if fn is None:
        errors.append("sect338 missing")
    else:
        knot = data[fn][s:e]
        if "P9: 338 drop feedback" not in knot:
            old = "- (drop338)\n~ special -= MagicSpear\n-> sect349"
            new = ("- (drop338)\n"
                   "~ special -= MagicSpear\n"
                   "// P9: 338 drop feedback\n"
                   "**Dropped Magic Spear.**\n"
                   "-> sect349")
            if old not in knot:
                errors.append("sect338 missing drop anchor")
            else:
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
        else:
            print("sect338 P9 present, skip")

    # 350: Continue-split long victory (structural, no prose embed).
    fn, s, e = get_knot_span(data, CHUNKS, 350)
    if fn is None:
        errors.append("sect350 missing")
    else:
        knot = data[fn][s:e]
        if "P9: split long victory" not in knot:
            lines = knot.splitlines(keepends=True)
            # Find first prose line after healing (non-code, non-empty, not divert).
            # Code prefixes: ~ { } - + # / -> === and empty.
            def is_code(stripped):
                if not stripped:
                    return True
                return stripped.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "==="))
            # Locate healing line idx
            heal_idx = None
            for i, ln in enumerate(lines):
                if ln.strip() == "~ end_section_healing(0)":
                    heal_idx = i
                    break
            if heal_idx is None:
                errors.append("sect350 missing healing anchor")
            else:
                # First two prose lines after healing (balanced 23.8+22.6 split).
                prose_idxs = []
                for i in range(heal_idx+1, len(lines)):
                    if not is_code(lines[i].strip()):
                        prose_idxs.append(i)
                        if len(prose_idxs) >= 2:
                            break
                if len(prose_idxs) < 2:
                    errors.append("sect350 missing prose for split")
                else:
                    # Insert Continue choice + stitch after second prose (P2).
                    insert = ("// P9: split long victory (46.4 wrapped -> 23.8+22.6, preserves END)\n"
                              "+ [Continue.] **Continue.**<br> -> cont350\n"
                              "- (cont350)\n")
                    lines.insert(prose_idxs[1]+1, insert)
                    new_knot = "".join(lines)
                    # Sanity: still ends with -> END, 0 sect diverts
                    if "-> END" not in new_knot:
                        errors.append("sect350 split broke END")
                    else:
                        data[fn] = data[fn][:s] + new_knot + data[fn][e:]
        else:
            print("sect350 split present, skip")

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    print(f"P9 done: gold_migrated={gold_migrated} special_migrated={special_migrated}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
