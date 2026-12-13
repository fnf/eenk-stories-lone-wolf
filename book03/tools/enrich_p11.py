#!/usr/bin/env python3
"""P11 review round for Book 3 draft (idempotent, stdlib only).

Review round 3 (0 divert, TODO 0):
- Kalkoth dead-vs-fresh: 138/263 kill sets -1 (was 0, refought dead at 32);
  138 win-clear -1/-1/was2=1 (was 0/0/0); 263 win-clear -1/-1/-1/was2=0;
  32 consume ==0 fresh-full (was <=0) + skip -1 + clear stale result.
- Sect10 once-only: gate Red/Orange/Green/Black with v10_*==0 (Leave free);
  set flags on entry to 90/171/289/225.
- Heal flags: 158 single-round 0->1; 164/200/208 residual 0->1
  (combat occurred, Healing +1 must not trigger).
- Minor: asserts (10 fan-out, 32 inbound 142/277).

No book sentences embedded. Match patterns use code context only
(section numbers + regex + divert targets + mech funcs).

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    ... (p3..p10)
    python tools/p11_toolkit_patch.py
    python tools/enrich_p11.py
    <inklecate> build/full/book03_full.ink

Idempotent: skips knots with // P11:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, inbound_map, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P11:"
DIVERT_RE = re.compile(r"->\s*sect(\d+)")
TODO_RE = re.compile(r"//\s*TODO\(([^)]+)\)")


def main():
    for fn in CHUNKS:
        if not (FULL / fn).exists():
            print(f"ERROR: missing {FULL / fn}", file=sys.stderr)
            return 1
    data = load_chunks(FULL, CHUNKS)
    errors = []
    kalkoth_patched = 0
    once_patched = 0
    heal_patched = 0

    # Phase Kalkoth-A: 138 K1 dead -1.
    fn, s, e = get_knot_span(data, CHUNKS, 138)
    if fn is None:
        errors.append("sect138 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect138 P11 present, skip")
        else:
            old_dead = "~ kalkoth1_end = 0 // P10: K1 dead"
            if old_dead not in knot:
                errors.append("sect138 missing K1-dead anchor")
            else:
                knot = knot.replace(old_dead,
                    "~ kalkoth1_end = -1 // P11: K1 dead (skip at 32, P10 0 refought full)", 1)
                old_win = ("~ kalkoth1_end = 0\n"
                           "~ kalkoth2_end = 0\n"
                           "~ kalkoth_was2 = 0 // P10: win-clear")
                if old_win not in knot:
                    errors.append("sect138 missing win anchor")
                else:
                    new_win = ("~ kalkoth1_end = -1 // P11: both dead (skip at 32)\n"
                               "~ kalkoth2_end = -1 // P11: both dead (skip at 32)\n"
                               "~ kalkoth_was2 = 1 // P11: win-clear (still 2-foe, P10 0 lost was2)")
                    knot = knot.replace(old_win, new_win, 1)
                    data[fn] = data[fn][:s] + knot + data[fn][e:]
                    kalkoth_patched += 1

    # Phase Kalkoth-B: 263 K1/K2 dead -1 + win-clear -1.
    fn, s, e = get_knot_span(data, CHUNKS, 263)
    if fn is None:
        errors.append("sect263 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect263 P11 present, skip")
        else:
            ok = True
            for old_dead in ["~ kalkoth1_end = 0 // P10: K1 dead",
                             "~ kalkoth2_end = 0 // P10: K2 dead"]:
                if old_dead not in knot:
                    errors.append(f"sect263 missing anchor {old_dead[:30]}")
                    ok = False
            if ok:
                knot = knot.replace("~ kalkoth1_end = 0 // P10: K1 dead",
                    "~ kalkoth1_end = -1 // P11: K1 dead (skip at 32, P10 0 refought full)", 1)
                knot = knot.replace("~ kalkoth2_end = 0 // P10: K2 dead",
                    "~ kalkoth2_end = -1 // P11: K2 dead (skip at 32, P10 0 refought full)", 1)
                old_win = ("~ kalkoth1_end = 0\n"
                           "~ kalkoth2_end = 0\n"
                           "~ kalkoth3_end = 0\n"
                           "~ kalkoth_was2 = 0 // P10: win-clear")
                if old_win not in knot:
                    errors.append("sect263 missing win anchor")
                else:
                    new_win = ("~ kalkoth1_end = -1 // P11: all dead (skip at 32)\n"
                               "~ kalkoth2_end = -1 // P11: all dead (skip at 32)\n"
                               "~ kalkoth3_end = -1 // P11: all dead (skip at 32)\n"
                               "~ kalkoth_was2 = 0 // P11: win-clear (still 3-foe)")
                    knot = knot.replace(old_win, new_win, 1)
                    data[fn] = data[fn][:s] + knot + data[fn][e:]
                    kalkoth_patched += 1

    # Phase Kalkoth-C: 32 consume ==0 + skip -1.
    fn, s, e = get_knot_span(data, CHUNKS, 32)
    if fn is None:
        errors.append("sect32 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect32 P11 present, skip")
        else:
            old_init = ("// P10: Kalkoth consume (saved ENDs or full, was2 skips K3)\n"
                        "{ kalkoth1_end == 0:\n"
                        "    ~ kalkoth1_end = 35\n"
                        "}\n"
                        "{ kalkoth2_end == 0:\n"
                        "    ~ kalkoth2_end = 32\n"
                        "}\n"
                        "{ kalkoth3_end == 0:\n"
                        "    ~ kalkoth3_end = 30\n"
                        "}")
            if old_init not in knot:
                errors.append("sect32 missing init anchor")
            else:
                new_init = ("// P10: Kalkoth consume (saved ENDs or full, was2 skips K3)\n"
                            "// P11: -1=dead skip / 0=fresh full / >0=residual (P10 <=0 refought dead)\n"
                            "~ combat_result = \"\" // P11: clear stale (skip-safe heal-post)\n"
                            "{ kalkoth1_end == 0:\n"
                            "    ~ kalkoth1_end = 35\n"
                            "}\n"
                            "{ kalkoth2_end == 0:\n"
                            "    ~ kalkoth2_end = 32\n"
                            "}\n"
                            "{ kalkoth3_end == 0:\n"
                            "    ~ kalkoth3_end = 30\n"
                            "}")
                knot = knot.replace(old_init, new_init, 1)
                # tunnel-sweep: sect32 start_end/lost temp->VAR (reads after
                # offer/combat tunnel returns crash inkcpp_cl)
                for _o, _n in (("~ temp start_end = lw_end", "~ b3_s32_start_end = lw_end"),
                             ("{lw_end < start_end:", "{lw_end < b3_s32_start_end:"),
                             ("~ lost = 1", "~ b3_s32_lost = 1"),
                             ("{lost == 1:", "{b3_s32_lost == 1:")):
                    if _o not in knot:
                        errors.append(f"sect32 tunnel-sweep anchor missing {_o!r}")
                    knot = knot.replace(_o, _n, 1)
                # K1/K2/K3 skip wrappers.
                old_k1 = ("// P5-DONE: offer Alether pre-combat\n"
                          "-> offer_alether ->\n"
                          "-> combat(\"Kalkoth 1\", 11, kalkoth1_end, 0, 0, 0) ->\n"
                          "{\n"
                          "- combat_result == \"dead\" or lw_dead:\n"
                          "    -> game_over\n"
                          "}\n"
                          "-> offer_alether ->\n"
                          "-> combat(\"Kalkoth 2\", 10, kalkoth2_end, 0, 0, 0) ->\n"
                          "{\n"
                          "- combat_result == \"dead\" or lw_dead:\n"
                          "    -> game_over\n"
                          "}\n"
                          "{ kalkoth_was2 == 0:\n"
                          "-> offer_alether ->\n"
                          "-> combat(\"Kalkoth 3\", 8, kalkoth3_end, 0, 0, 0) ->\n"
                          "} // P10: skip K3 if was2")
                if old_k1 not in knot:
                    errors.append("sect32 missing K-block anchor")
                else:
                    new_k = ("// P5-DONE: offer Alether pre-combat\n"
                             "// P11: skip dead (-1), fight fresh/residual (P10 always fought)\n"
                             "{ kalkoth1_end != -1:\n"
                             "-> offer_alether ->\n"
                             "-> combat(\"Kalkoth 1\", 11, kalkoth1_end, 0, 0, 0) ->\n"
                             "{\n"
                             "- combat_result == \"dead\" or lw_dead:\n"
                             "    -> game_over\n"
                             "}\n"
                             "}\n"
                             "{ kalkoth2_end != -1:\n"
                             "-> offer_alether ->\n"
                             "-> combat(\"Kalkoth 2\", 10, kalkoth2_end, 0, 0, 0) ->\n"
                             "{\n"
                             "- combat_result == \"dead\" or lw_dead:\n"
                             "    -> game_over\n"
                             "}\n"
                             "}\n"
                             "{ kalkoth_was2 == 0 and kalkoth3_end != -1:\n"
                             "-> offer_alether ->\n"
                             "-> combat(\"Kalkoth 3\", 8, kalkoth3_end, 0, 0, 0) ->\n"
                             "} // P11: skip K3 if was2 or dead (P10 was2-only)")
                    knot = knot.replace(old_k1, new_k, 1)
                    data[fn] = data[fn][:s] + knot + data[fn][e:]
                    kalkoth_patched += 1

    # Phase Once-A: sect10 gate 4 choices.
    fn, s, e = get_knot_span(data, CHUNKS, 10)
    if fn is None:
        errors.append("sect10 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect10 P11 present, skip")
        else:
            olds = ["+ [Red.] **Red.** -> sect90",
                    "+ [Orange.] **Orange.** -> sect171",
                    "+ [Green.] **Green.** -> sect289",
                    "+ [Black.] **Black.** -> sect225"]
            if not all(o in knot for o in olds):
                errors.append("sect10 missing choice anchors")
            else:
                knot = knot.replace(olds[0],
                    "// P11: once-only (each liquid once, Leave always free)\n"
                    "+ {v10_red == 0} [Red.] **Red.** -> sect90", 1)
                knot = knot.replace(olds[1],
                    "+ {v10_orange == 0} [Orange.] **Orange.** -> sect171", 1)
                knot = knot.replace(olds[2],
                    "+ {v10_green == 0} [Green.] **Green.** -> sect289", 1)
                knot = knot.replace(olds[3],
                    "+ {v10_black == 0} [Black.] **Black.** -> sect225", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                once_patched += 1

    # Phase Once-B: flags on entry to 90/171/289/225.
    for sid, var, label in [(90, "v10_red", "Red"),
                            (171, "v10_orange", "Orange"),
                            (289, "v10_green", "Green"),
                            (225, "v10_black", "Black")]:
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot:
            print(f"sect{sid} P11 present, skip")
            continue
        old_heal = "~ end_section_healing(0)"
        if old_heal not in knot:
            errors.append(f"sect{sid} missing heal anchor")
            continue
        knot = knot.replace(old_heal,
            old_heal + f"\n~ {var} = 1 // P11: examined {label} (once-only, sect10 gate)", 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        once_patched += 1

    # Phase Heal-A: 158 single-round 0->1.
    fn, s, e = get_knot_span(data, CHUNKS, 158)
    if fn is None:
        errors.append("sect158 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect158 P11 present, skip")
        else:
            # Anchor: heal between damage block and compare (unique in knot).
            old_h = ("    {lw_dead:\n"
                     "        -> game_over\n"
                     "    }\n"
                     "}\n"
                     "~ end_section_healing(0)\n"
                     "{ r1_lloss > r1_eloss:")
            if old_h not in knot:
                errors.append("sect158 missing heal anchor")
            else:
                new_h = ("    {lw_dead:\n"
                         "        -> game_over\n"
                         "    }\n"
                         "}\n"
                         "~ end_section_healing(1) // P11: single-round combat, no Healing +1 (was 0)\n"
                         "{ r1_lloss > r1_eloss:")
                knot = knot.replace(old_h, new_h, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                heal_patched += 1

    # Phase Heal-B: 164/200/208 residual 0->1.
    for sid, ecs in [(164, 23), (200, 22), (208, 17)]:
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot:
            print(f"sect{sid} P11 present, skip")
            continue
        # Residual combat uses capped_foe_end (unique 2nd combat in knot).
        old_r = f"-> combat(\""
        # Find residual heal anchor: combat(..., capped_foe_end, ...) ->\n~ end_section_healing(0)
        pat = re.compile(r"(-> combat\([^)]*capped_foe_end[^)]*\) ->\n)~ end_section_healing\(0\)")
        m = pat.search(knot)
        if not m:
            errors.append(f"sect{sid} missing residual-heal anchor")
            continue
        knot = pat.sub(r"\1~ end_section_healing(1) // P11: residual combat, no Healing +1 (was 0)", knot, count=1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        heal_patched += 1

    # Asserts: 32 inbound 142/277; 10 fan-out 5.
    inbound = inbound_map(data)
    src32 = sorted(set(inbound.get(32, [])))
    if src32 != [142, 277]:
        errors.append(f"sect32 inbound want [142, 277] got {src32}")
    fn10, s10, e10 = get_knot_span(data, CHUNKS, 10)
    if fn10 is not None:
        divs10 = sorted(set(int(m.group(1)) for m in DIVERT_RE.finditer(data[fn10][s10:e10])))
        if divs10 != [90, 126, 171, 225, 289]:
            errors.append(f"sect10 diverts want [90,126,171,225,289] got {divs10}")

    # TODO audit (must stay 0).
    total_todo = 0
    for fn in CHUNKS:
        total_todo += len(TODO_RE.findall(data[fn]))

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    print(f"P11 done: kalkoth_patched={kalkoth_patched} once_patched={once_patched} heal_patched={heal_patched} TODO={total_todo}")
    if total_todo != 0:
        print(f"ERROR: TODO={total_todo} want 0", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
