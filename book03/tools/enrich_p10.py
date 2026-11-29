#!/usr/bin/env python3
"""P10 review round for Book 3 draft (idempotent, stdlib only).

Closes P4-P9 deferrals (0 divert, TODO 0):
- Red-split: 233 offer_red_pickup, 139 gate RedLaumspur, 116 consume Red,
  generic heal-post +offer_red_laumspur (win-only, post-combat).
- Kalkoth carryover: 138/263 init + combat_kalkoth + evade-save + win-clear,
  32 consume saved ENDs + was2 skips K3 + clear.
- Multi-slot: 12 take->offer (swaps), 119/223 salvage Discard options.
- Minor: 24/196 comment-only, 42/99/304 single-in asserts, signpost-n/a log.

No book sentences embedded. Match patterns use code context only
(section numbers + regex + divert targets + mech funcs).

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    ... (p3..p9)
    python tools/p10_toolkit_patch.py
    python tools/enrich_p10.py
    <inklecate> build/full/book03_full.ink

Idempotent: skips knots with // P10:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, load_chunks, save_chunks, get_knot_span, inbound_map, assert_single_inbound, read_text, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P10:"
TODO_RE = re.compile(r"//\s*TODO\(([^)]+)\)")


def main():
    for fn in CHUNKS:
        if not (FULL / fn).exists():
            print(f"ERROR: missing {FULL / fn}", file=sys.stderr)
            return 1
    data = load_chunks(FULL, CHUNKS)
    errors = []
    red_patched = 0
    kalkoth_patched = 0
    multi_patched = 0
    minor_patched = 0

    # Phase Red-A: 233 pickup Red.
    fn, s, e = get_knot_span(data, CHUNKS, 233)
    if fn is None:
        errors.append("sect233 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect233 P10 present, skip")
        else:
            old = "-> offer_laumspur_potion_pickup(1) ->"
            if old not in knot:
                errors.append("sect233 missing laumspur_pickup anchor")
            else:
                new = ("// P10: Red concentrated pickup (+5, 139 gate only)\n"
                       "-> offer_red_laumspur_pickup(1) ->")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                red_patched += 1

    # Phase Red-B: 139 gate Red (forced + P9 notice cond).
    fn, s, e = get_knot_span(data, CHUNKS, 139)
    if fn is None:
        errors.append("sect139 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect139 P10 present, skip")
        else:
            # Gate + notice both use LaumspurPotion; migrate both to Red.
            if "{ pack ? LaumspurPotion:" not in knot:
                errors.append("sect139 missing gate anchor")
            elif "{ pack ? LaumspurPotion == 0:" not in knot:
                errors.append("sect139 missing P9 notice anchor")
            else:
                knot = knot.replace("{ pack ? LaumspurPotion:",
                                    "// P10: Red gate (regular +4 no longer qualifies)\n{ pack ? RedLaumspur:", 1)
                knot = knot.replace("{ pack ? LaumspurPotion == 0:",
                                    "{ pack ? RedLaumspur == 0:", 1)
                # Update P9 warning text to Red (col0? No, indented {"**}, keep prefix).
                knot = knot.replace("Without a Laumspur Potion",
                                    "Without a Red Potion", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                red_patched += 1

    # Phase Red-C: 116 consume Red + drop print.
    fn, s, e = get_knot_span(data, CHUNKS, 116)
    if fn is None:
        errors.append("sect116 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect116 P10 present, skip")
        else:
            old = ("~ laumspur_potion = laumspur_potion - 1\n"
                   "{ laumspur_potion <= 0:\n"
                   "    ~ laumspur_potion = 0\n"
                   "    ~ pack -= LaumspurPotion\n"
                   "}")
            if old not in knot:
                errors.append("sect116 missing vial anchor")
            else:
                new = ("// P10: consume Red (concentrated, not regular)\n"
                       "~ red_laumspur = red_laumspur - 1\n"
                       "{ red_laumspur <= 0:\n"
                       "    ~ red_laumspur = 0\n"
                       "    ~ pack -= RedLaumspur\n"
                       "}")
                knot = knot.replace(old, new, 1)
                # Drop print (P9 col0 bold).
                knot = knot.replace("**Dropped Glowing Crystal and Laumspur Potion.**",
                                    "**Dropped Glowing Crystal and Red Potion.**", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                red_patched += 1

    # Phase Red-D: generic heal-post +offer_red (win-only, 29 knots).
    # Pattern: // P6: offer healing+laumspur post-combat (win-only)\n{combat_result == "win" ...
    #          -> offer_laumspur_potion ->\n}
    heal_pat = re.compile(
        r"(// P6: offer healing\+laumspur post-combat \(win-only\)\n"
        r"\{combat_result == \"win\" and lw_dead == 0:\n"
        r"-> offer_healing_potion ->\n"
        r"-> offer_laumspur_potion ->\n"
        r"\})"
    )
    for fn in CHUNKS:
        text = data[fn]
        # Skip knots already P10 heal (check per-knot later); global replace with marker guard.
        # Split per-knot to respect idempotency.
        _, spans = split_knots(text)
        # Process reverse to keep offsets stable.
        for sid, a, b in reversed(spans):
            knot = text[a:b]
            if "// P10: red-heal" in knot:
                continue
            if "// P6: offer healing+laumspur post-combat (win-only)" not in knot:
                continue
            m = heal_pat.search(knot)
            if not m:
                continue
            old_block = m.group(1)
            new_block = old_block.replace(
                "-> offer_laumspur_potion ->\n}",
                "-> offer_laumspur_potion ->\n-> offer_red_laumspur -> // P10: red-heal (+5)\n}"
            )
            # Prepend marker comment for idempotency (outside block, safe).
            new_block = new_block.replace(
                "// P6: offer healing+laumspur post-combat (win-only)",
                "// P6: offer healing+laumspur post-combat (win-only)\n// P10: red-heal (Red +5 post-combat)"
            )
            knot = knot.replace(old_block, new_block, 1)
            text = text[:a] + knot + text[b:]
            red_patched += 1
        data[fn] = text
    print(f"Red heal-post patched (generic, count in red_patched)")

    # Phase Red-E: 164/200/208/296 explicit heal-post (win-leg/residual/timeout, P6 split).
    for sid in [164, 200, 208, 296]:
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if "// P10: red-heal" in knot:
            print(f"sect{sid} P10 red-heal present, skip")
            continue
        if "-> offer_laumspur_potion ->" not in knot:
            errors.append(f"sect{sid} missing laumspur anchor")
            continue
        # Add Red after every Laumspur offer (win-leg indented + residual col0 + timeout).
        n0 = knot.count("-> offer_laumspur_potion ->")
        knot = knot.replace("-> offer_laumspur_potion ->",
                            "-> offer_laumspur_potion ->\n-> offer_red_laumspur -> // P10: red-heal (+5)")
        # Marker for idempotency (first occurrence).
        knot = knot.replace("// P6: heal-post",
                            "// P10: red-heal (Red +5 post-combat)\n// P6: heal-post", 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        red_patched += 1
        print(f"sect{sid} red-heal explicit patched ({n0} blocks)")

    # Phase Kalkoth-A: 138 (2-foe, was2=1).
    fn, s, e = get_knot_span(data, CHUNKS, 138)
    if fn is None:
        errors.append("sect138 missing")
    else:
        knot = data[fn][s:e]
        if "// P10: Kalkoth" in knot:
            print("sect138 P10 Kalkoth present, skip")
        else:
            # Init after start_end.
            old_init = "~ temp start_end = lw_end\n// P5-DONE: offer Alether pre-combat"
            if old_init not in knot:
                errors.append("sect138 missing init anchor")
            else:
                new_init = ("~ temp start_end = lw_end\n"
                            "// P10: Kalkoth init (2-foe, was2=1, full ENDs)\n"
                            "~ kalkoth1_end = 35\n"
                            "~ kalkoth2_end = 32\n"
                            "~ kalkoth3_end = 0\n"
                            "~ kalkoth_was2 = 1\n"
                            "// P5-DONE: offer Alether pre-combat")
                knot = knot.replace(old_init, new_init, 1)
                # K1 combat -> kalkoth with saved END.
                old_k1 = '-> combat("Kalkoth 1", 11, 35, 1, 0, 0) ->'
                if old_k1 not in knot:
                    errors.append("sect138 missing K1 anchor")
                else:
                    knot = knot.replace(old_k1, '-> combat_kalkoth("Kalkoth 1", 11, kalkoth1_end, 1, 0, 0) ->', 1)
                    # K1 evade-save before -> sect277 (first occurrence).
                    # Evade block: - combat_result == "evaded":\n    {lw_end < start_end:\n        -> sect66\n    - else:\n        -> sect277\n    }
                    # There are 2 such blocks (K1/K2); patch K1 first, K2 second with slot saves.
                    ev_pat = ("- combat_result == \"evaded\":\n"
                              "    {lw_end < start_end:\n"
                              "        -> sect66\n"
                              "    - else:\n"
                              "        -> sect277\n"
                              "    }")
                    if knot.count(ev_pat) != 2:
                        errors.append(f"sect138 evade blocks {knot.count(ev_pat)}x want 2x")
                    else:
                        # K1 save.
                        knot = knot.replace(ev_pat,
                            "- combat_result == \"evaded\":\n"
                            "    {lw_end < start_end:\n"
                            "        -> sect66\n"
                            "    - else:\n"
                            "        ~ kalkoth1_end = kalkoth_foe_end // P10: save K1\n"
                            "        -> sect277\n"
                            "    }", 1)
                        # K1 win clears K1 (after first evade block, before 2nd offer).
                        # Insert after first "...evaded..." block close: anchor on 2nd offer_alether.
                        # Simpler: after K1 block, set kalkoth1_end=0 on win path (fall-through).
                        # Use: }\n-> offer_alether ->\n-> combat("Kalkoth 2"
                        old_mid = ("}\n-> offer_alether ->\n"
                                   "-> combat(\"Kalkoth 2\", 10, 32, 1, 0, 0) ->")
                        if old_mid not in knot:
                            errors.append("sect138 missing K1/K2 mid anchor")
                        else:
                            new_mid = ("}\n"
                                       "~ kalkoth1_end = 0 // P10: K1 dead\n"
                                       "-> offer_alether ->\n"
                                       "-> combat_kalkoth(\"Kalkoth 2\", 10, kalkoth2_end, 1, 0, 0) ->")
                            knot = knot.replace(old_mid, new_mid, 1)
                            # K2 evade-save (remaining ev_pat).
                            knot = knot.replace(ev_pat,
                                "- combat_result == \"evaded\":\n"
                                "    {lw_end < start_end:\n"
                                "        -> sect66\n"
                                "    - else:\n"
                                "        ~ kalkoth2_end = kalkoth_foe_end // P10: save K2\n"
                                "        -> sect277\n"
                                "    }", 1)
                            # Win-clear before flawless check (lost var).
                            old_win = ("~ temp lost = 0\n"
                                       "{lw_end < start_end:\n"
                                       "    ~ lost = 1\n"
                                       "}")
                            if old_win not in knot:
                                errors.append("sect138 missing win anchor")
                            else:
                                new_win = ("~ kalkoth1_end = 0\n"
                                           "~ kalkoth2_end = 0\n"
                                           "~ kalkoth_was2 = 0 // P10: win-clear\n"
                                           + old_win)
                                knot = knot.replace(old_win, new_win, 1)
                                data[fn] = data[fn][:s] + knot + data[fn][e:]
                                kalkoth_patched += 1

    # Phase Kalkoth-B: 263 (3-foe, was2=0).
    fn, s, e = get_knot_span(data, CHUNKS, 263)
    if fn is None:
        errors.append("sect263 missing")
    else:
        knot = data[fn][s:e]
        if "// P10: Kalkoth" in knot:
            print("sect263 P10 Kalkoth present, skip")
        else:
            old_init = "~ temp start_end = lw_end\n// P5-DONE: offer Alether pre-combat"
            if old_init not in knot:
                errors.append("sect263 missing init anchor")
            else:
                new_init = ("~ temp start_end = lw_end\n"
                            "// P10: Kalkoth init (3-foe, was2=0, full ENDs)\n"
                            "~ kalkoth1_end = 35\n"
                            "~ kalkoth2_end = 32\n"
                            "~ kalkoth3_end = 30\n"
                            "~ kalkoth_was2 = 0\n"
                            "// P5-DONE: offer Alether pre-combat")
                knot = knot.replace(old_init, new_init, 1)
                # K1/K2/K3 combat.
                for kname, ecs, slot in [("Kalkoth 1", 11, 1), ("Kalkoth 2", 10, 2), ("Kalkoth 3", 8, 3)]:
                    full = {1: 35, 2: 32, 3: 30}[slot]
                    old_c = f'-> combat("{kname}", {ecs}, {full}, 1, 0, 0) ->'
                    if old_c not in knot:
                        errors.append(f"sect263 missing K{slot} anchor")
                        break
                    knot = knot.replace(old_c, f'-> combat_kalkoth("{kname}", {ecs}, kalkoth{slot}_end, 1, 0, 0) ->', 1)
                else:
                    ev_pat = ("- combat_result == \"evaded\":\n"
                              "    {lw_end < start_end:\n"
                              "        -> sect66\n"
                              "    - else:\n"
                              "        -> sect277\n"
                              "    }")
                    if knot.count(ev_pat) != 3:
                        errors.append(f"sect263 evade blocks {knot.count(ev_pat)}x want 3x")
                    else:
                        # Save per slot in order.
                        for slot in [1, 2, 3]:
                            knot = knot.replace(ev_pat,
                                "- combat_result == \"evaded\":\n"
                                "    {lw_end < start_end:\n"
                                "        -> sect66\n"
                                "    - else:\n"
                                f"        ~ kalkoth{slot}_end = kalkoth_foe_end // P10: save K{slot}\n"
                                "        -> sect277\n"
                                "    }", 1)
                        # Win-clears between phases (fall-through).
                        # After K1 block -> before K2 offer: anchor "}\n-> offer_alether ->\n-> combat_kalkoth(\"Kalkoth 2\""
                        # There are 2 mids (K1/K2, K2/K3).
                        mid12 = ("}\n-> offer_alether ->\n"
                                 "-> combat_kalkoth(\"Kalkoth 2\", 10, kalkoth2_end, 1, 0, 0) ->")
                        if mid12 not in knot:
                            errors.append("sect263 missing mid12 anchor")
                        else:
                            knot = knot.replace(mid12,
                                ("}\n"
                                 "~ kalkoth1_end = 0 // P10: K1 dead\n"
                                 "-> offer_alether ->\n"
                                 "-> combat_kalkoth(\"Kalkoth 2\", 10, kalkoth2_end, 1, 0, 0) ->"), 1)
                            mid23 = ("}\n-> offer_alether ->\n"
                                     "-> combat_kalkoth(\"Kalkoth 3\", 8, kalkoth3_end, 1, 0, 0) ->")
                            if mid23 not in knot:
                                errors.append("sect263 missing mid23 anchor")
                            else:
                                knot = knot.replace(mid23,
                                    ("}\n"
                                     "~ kalkoth2_end = 0 // P10: K2 dead\n"
                                     "-> offer_alether ->\n"
                                     "-> combat_kalkoth(\"Kalkoth 3\", 8, kalkoth3_end, 1, 0, 0) ->"), 1)
                                old_win = ("~ temp lost = 0\n"
                                           "{lw_end < start_end:\n"
                                           "    ~ lost = 1\n"
                                           "}")
                                if old_win not in knot:
                                    errors.append("sect263 missing win anchor")
                                else:
                                    new_win = ("~ kalkoth1_end = 0\n"
                                               "~ kalkoth2_end = 0\n"
                                               "~ kalkoth3_end = 0\n"
                                               "~ kalkoth_was2 = 0 // P10: win-clear\n"
                                               + old_win)
                                    knot = knot.replace(old_win, new_win, 1)
                                    data[fn] = data[fn][:s] + knot + data[fn][e:]
                                    kalkoth_patched += 1

    # Phase Kalkoth-C: 32 consume + was2 skip + clear.
    fn, s, e = get_knot_span(data, CHUNKS, 32)
    if fn is None:
        errors.append("sect32 missing")
    else:
        knot = data[fn][s:e]
        if "// P10: Kalkoth" in knot:
            print("sect32 P10 Kalkoth present, skip")
        else:
            old_init = "~ temp start_end = lw_end\n// P5-DONE: offer Alether pre-combat"
            if old_init not in knot:
                errors.append("sect32 missing init anchor")
            else:
                new_init = ("~ temp start_end = lw_end\n"
                            "// P10: Kalkoth consume (saved ENDs or full, was2 skips K3)\n"
                            "~ temp k1_end = kalkoth1_end\n"
                            "{ k1_end <= 0:\n"
                            "    ~ k1_end = 35\n"
                            "}\n"
                            "~ temp k2_end = kalkoth2_end\n"
                            "{ k2_end <= 0:\n"
                            "    ~ k2_end = 32\n"
                            "}\n"
                            "~ temp k3_end = kalkoth3_end\n"
                            "{ k3_end <= 0:\n"
                            "    ~ k3_end = 30\n"
                            "}\n"
                            "// P5-DONE: offer Alether pre-combat")
                knot = knot.replace(old_init, new_init, 1)
                # K1/K2 combat with temps.
                old_k1 = '-> combat("Kalkoth 1", 11, 35, 0, 0, 0) ->'
                old_k2 = '-> combat("Kalkoth 2", 10, 32, 0, 0, 0) ->'
                old_k3 = '-> combat("Kalkoth 3", 8, 30, 0, 0, 0) ->'
                if old_k1 not in knot or old_k2 not in knot or old_k3 not in knot:
                    errors.append("sect32 missing combat anchors")
                else:
                    knot = knot.replace(old_k1, '-> combat("Kalkoth 1", 11, k1_end, 0, 0, 0) ->', 1)
                    knot = knot.replace(old_k2, '-> combat("Kalkoth 2", 10, k2_end, 0, 0, 0) ->', 1)
                    # K3 was2-gated (skip if prior was 2-foe).
                    # Anchor: "-> offer_alether ->\n-> combat(\"Kalkoth 3\"... " (3rd offer).
                    # Wrap K3 offer+combat in was2==0 block.
                    old_k3block = ("-> offer_alether ->\n"
                                   "-> combat(\"Kalkoth 3\", 8, k3_end, 0, 0, 0) ->")
                    # After K2 replacement, K3 still old; handle both orders.
                    if old_k3block not in knot:
                        # Try with original full (if K3 not yet replaced).
                        old_k3block2 = ("-> offer_alether ->\n" + old_k3)
                        if old_k3block2 not in knot:
                            errors.append("sect32 missing K3 block anchor")
                        else:
                            new_k3block = ("{ kalkoth_was2 == 0:\n"
                                           "-> offer_alether ->\n"
                                           "-> combat(\"Kalkoth 3\", 8, k3_end, 0, 0, 0) ->\n"
                                           "} // P10: skip K3 if was2")
                            knot = knot.replace(old_k3block2, new_k3block, 1)
                            # Clear after (before lost var).
                            old_lost = "~ temp lost = 0"
                            if old_lost not in knot:
                                errors.append("sect32 missing lost anchor")
                            else:
                                knot = knot.replace(old_lost,
                                    ("~ kalkoth1_end = 0\n"
                                     "~ kalkoth2_end = 0\n"
                                     "~ kalkoth3_end = 0\n"
                                     "~ kalkoth_was2 = 0 // P10: consume-clear\n"
                                     + old_lost), 1)
                                data[fn] = data[fn][:s] + knot + data[fn][e:]
                                kalkoth_patched += 1
                    else:
                        new_k3block = ("{ kalkoth_was2 == 0:\n"
                                       "-> offer_alether ->\n"
                                       "-> combat(\"Kalkoth 3\", 8, k3_end, 0, 0, 0) ->\n"
                                       "} // P10: skip K3 if was2")
                        knot = knot.replace(old_k3block, new_k3block, 1)
                        old_lost = "~ temp lost = 0"
                        if old_lost not in knot:
                            errors.append("sect32 missing lost anchor")
                        else:
                            knot = knot.replace(old_lost,
                                ("~ kalkoth1_end = 0\n"
                                 "~ kalkoth2_end = 0\n"
                                 "~ kalkoth3_end = 0\n"
                                 "~ kalkoth_was2 = 0 // P10: consume-clear\n"
                                 + old_lost), 1)
                            data[fn] = data[fn][:s] + knot + data[fn][e:]
                            kalkoth_patched += 1

    # Phase Multi-A: 12 take->offer (slot-aware swaps).
    fn, s, e = get_knot_span(data, CHUNKS, 12)
    if fn is None:
        errors.append("sect12 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect12 P10 present, skip")
        else:
            old = ("-> take_pack_slots(Rope, 2) ->\n"
                   "-> take_pack_slots(Furs, 2) ->")
            if old not in knot:
                errors.append("sect12 missing take anchor")
            else:
                new = ("// P10: offer kit (slot-aware swaps, vet full-pack can make room)\n"
                       "-> offer_pack_slots(Rope, 2) ->\n"
                       "-> offer_pack_slots(Furs, 2) ->")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                multi_patched += 1

    # Phase Multi-B: 119/223 salvage Discard options.
    for sid, tag in [(119, "119"), (223, "223")]:
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot:
            print(f"sect{sid} P10 present, skip")
            continue
        # Anchor: "+ [Done] **Done** -> done{SID}" (salvage picker Done).
        old_done = f"+ [Done] **Done** -> done{tag}"
        if old_done not in knot:
            errors.append(f"sect{sid} missing Done anchor")
            continue
        discards = (
            f"// P10: discards (free slots for multi-slot takes)\n"
            f"+ {{ meals > 0 }} [Drop Meal] **Drop Meal** ->\n"
            f"    ~ meals = meals - 1\n"
            f"    {{\"\"}}**Dropped Meal. Meals: {{meals}}.**\n"
            f"    -> salvage{tag}\n"
            f"+ {{ pack ? Rope }} [Drop Rope] **Drop Rope** ->\n"
            f"    ~ pack -= Rope\n"
            f"    {{\"\"}}**Dropped Rope. Pack: {{pack}}.**\n"
            f"    -> salvage{tag}\n"
            f"+ {{ pack ? Furs }} [Drop Furs] **Drop Furs** ->\n"
            f"    ~ pack -= Furs\n"
            f"    {{\"\"}}**Dropped Furs. Pack: {{pack}}.**\n"
            f"    -> salvage{tag}\n"
            f"+ {{ pack ? Tent }} [Drop Tent] **Drop Tent** ->\n"
            f"    ~ pack -= Tent\n"
            f"    {{\"\"}}**Dropped Tent. Pack: {{pack}}.**\n"
            f"    -> salvage{tag}\n"
            f"+ {{ LIST_COUNT(pack) > 0 }} [Drop item] **Drop item** ->\n"
            f"    ~ remove_one_pack_item()\n"
            f"    {{\"\"}}**Dropped item. Pack: {{pack}}.**\n"
            f"    -> salvage{tag}\n"
            + old_done
        )
        knot = knot.replace(old_done, discards, 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        multi_patched += 1

    # Phase Minor-A: 24 Diamond kept comment.
    fn, s, e = get_knot_span(data, CHUNKS, 24)
    if fn is None:
        errors.append("sect24 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect24 P10 present, skip")
        else:
            old = "-> sect332"
            if old not in knot:
                errors.append("sect24 missing divert anchor")
            else:
                knot = knot.replace(old, "// P10: Diamond kept (no discard instruction, no further gate)\n" + old, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                minor_patched += 1

    # Phase Minor-B: 196 Sword-kept comment.
    fn, s, e = get_knot_span(data, CHUNKS, 196)
    if fn is None:
        errors.append("sect196 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect196 P10 present, skip")
        else:
            old = "~ weapons = ()"
            if old not in knot:
                errors.append("sect196 missing disarm anchor")
            else:
                knot = knot.replace(old, "// P10: Sword-kept lenient (Specials kept, strict strip would brick Sword gates)\n" + old, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                minor_patched += 1

    inbound = inbound_map(data, CHUNKS)
    # Phase Minor-C: single-in asserts (42/99/304 potion-ban lineage).
    assert_single_inbound(inbound, 42, 242, errors)
    assert_single_inbound(inbound, 99, 328, errors)
    assert_single_inbound(inbound, 304, 170, errors)
    assert_single_inbound(inbound, 116, 139, errors)
    print("Single-in asserts 42/99/304/116 checked")

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    total_todo = 0
    for fn in CHUNKS:
        txt = read_text(FULL / fn)
        total_todo += len(TODO_RE.findall(txt))
    print(f"P10 done: red_patched={red_patched} kalkoth_patched={kalkoth_patched} multi_patched={multi_patched} minor_patched={minor_patched} TODO={total_todo}")
    if total_todo != 0:
        print(f"ERROR: TODO {total_todo} != 0 (P10 expects 0)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
