#!/usr/bin/env python3
"""P7 review-round-2 enrichment for Book 3 draft (idempotent, stdlib only).

Fixes audit gaps on top of draft+p2..p6:
- 107/329 Baknar-oil gates (202 oil-only, 284 no-oil-only, 138 always) + 329 label
- 10 forced possess branches (45/50/104/139/169/192/229/242/344/349)
- 4 Otherwise/Neither partitions (15/160/173/301, +173 Sword NOT-Effigy)
- 6 silent pickups (Bracelet 26/210/231/316, SilverHelm 308, start-kit 12)
- 4 rib had-before guard (26/210 carriers excluded)

No book sentences embedded. Match patterns avoid prose (code context
+ exact anchors).

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    python tools/p3_toolkit_patch.py
    python tools/enrich_p3.py
    python tools/p4_toolkit_patch.py
    python tools/enrich_p4.py
    python tools/p5_toolkit_patch.py
    python tools/enrich_p5.py
    python tools/p6_toolkit_patch.py
    python tools/enrich_p6.py
    python tools/p7_toolkit_patch.py
    python tools/enrich_p7.py
    <inklecate> build/full/book03_full.ink

Idempotent: knots already containing `// P7:` skip explicit ops.
Fails loudly (exit 1) if any expected pattern is missing.

Requires toolkit.ink P7 (take_pack_slots/take_silverhelm) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_knot_tables, save_knot_table, read_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import STYLE_SHORT, explicit_table_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"
TOOLKIT = BOOK03.parent / "engine" / "toolkit.ink"  # Wave 3: shared engine
RULES = BOOK03 / "rules.ink"  # Wave 3: per-book rules (verifications span both)


MARKER = "// P7:"

PATCHES = {
    107: [("str",
          "+ [Smeared Baknar oil into your skin.] **Smeared Baknar oil into your skin.** -> sect202\n+ [Avoid the Kalkoth by retracing your steps back to the other tunnel.] **Avoid the Kalkoth by retracing your steps back to the other tunnel.** -> sect284\n+ [Attack the squabbling creatures.] **Attack the squabbling creatures.** -> sect138\n",
          "// P7: oil gates (202 oil-only, 284 no-oil-only, 138 always)\n+ {baknar_oil == 1} [Smeared Baknar oil into your skin.] **Smeared Baknar oil into your skin.** -> sect202\n+ {baknar_oil == 0} [Avoid the Kalkoth by retracing your steps back to the other tunnel.] **Avoid the Kalkoth by retracing your steps back to the other tunnel.** -> sect284\n+ [Attack the squabbling creatures.] **Attack the squabbling creatures.** -> sect138\n")],
    329: [("str",
          "+ [Smeared Baknar oil into your skin.] **Smeared Baknar oil into your skin.** -> sect202\n+ [Avoid the Kalkoth by retracing your route back to the entrance of the other tunnel.] **Avoid the Kalkoth by retracing your route back to the entrance of the other tunnel.** -> sect284\n+ [You can.] **You can.** -> sect138\n",
          "// P7: oil gates (202 oil-only, 284 no-oil-only, 138 always; label fix)\n+ {baknar_oil == 1} [Smeared Baknar oil into your skin.] **Smeared Baknar oil into your skin.** -> sect202\n+ {baknar_oil == 0} [Avoid the Kalkoth by retracing your route back to the entrance of the other tunnel.] **Avoid the Kalkoth by retracing your route back to the entrance of the other tunnel.** -> sect284\n+ [Attack the creatures.] **Attack the creatures.** -> sect138\n")],
    45: [("str",
         "+ {special ? OrnateKey} [An Ornate Silver Key.] **An Ornate Silver Key.** -> sect303\n+ [Do not possess this Special Item.] **Do not possess this Special Item.** -> sect15\n",
         "// P7: forced possess (no wish language, must not lie about inventory)\n{ special ? OrnateKey:\n    -> sect303\n- else:\n    -> sect15\n}\n")],
    50: [("str",
         "+ {special ? GlowingCrystal} [This Special Item.] **This Special Item.** -> sect139\n+ [Do not have it.] **Do not have it.** -> sect189\n",
         "// P7: forced possess (Doomstone check, must not evade)\n{ special ? GlowingCrystal:\n    -> sect139\n- else:\n    -> sect189\n}\n")],
    104: [("str",
          "+ {special ? BlueDisc} [A Blue Stone Disc.] **A Blue Stone Disc.** -> sect135\n+ [You will have to return along the corridor and head south.] **You will have to return along the corridor and head south.** -> sect330\n",
          "// P7: forced possess (no wish language)\n{ special ? BlueDisc:\n    -> sect135\n- else:\n    -> sect330\n}\n")],
    139: [("str",
          "+ {pack ? LaumspurPotion} [A Red Potion of Laumspur.] **A Red Potion of Laumspur.** -> sect116\n+ [Do not possess this Potion.] **Do not possess this Potion.** -> sect239\n",
          "// P7: forced possess (Red antidote check, must not evade)\n{ pack ? LaumspurPotion:\n    -> sect116\n- else:\n    -> sect239\n}\n")],
    169: [("str",
          "+ {special ? BlueTriangle} [A Blue Stone Triangle.] **A Blue Stone Triangle.** -> sect41\n+ [Do not.] **Do not.** -> sect265\n",
          "// P7: forced possess (no wish language)\n{ special ? BlueTriangle:\n    -> sect41\n- else:\n    -> sect265\n}\n")],
    192: [("str",
          "+ {special ? GlowingCrystal} [A Glowing Crystal.] **A Glowing Crystal.** -> sect267\n+ [Do not.] **Do not.** -> sect44\n",
          "// P7: forced possess (no wish language)\n{ special ? GlowingCrystal:\n    -> sect267\n- else:\n    -> sect44\n}\n")],
    229: [("str",
          "+ {pack ? Firesphere or special ? Firesphere} [A Firesphere.] **A Firesphere.** -> sect46\n+ [Prepare to fight.] **Prepare to fight.** -> sect88\n",
          "// P7: forced possess (must show Firesphere or fight)\n{ pack ? Firesphere or special ? Firesphere:\n    -> sect46\n- else:\n    -> sect88\n}\n")],
    242: [("str",
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect42\n+ [Only leave this room via the passage in the north wall.] **Only leave this room via the passage in the north wall.** -> sect145\n",
          "// P7: forced possess (can-only language)\n{ has_sommerswerd() == 1:\n    -> sect42\n- else:\n    -> sect145\n}\n")],
    344: [("str",
          "+ {special ? BlueTriangle} [A Blue Stone Triangle.] **A Blue Stone Triangle.** -> sect41\n+ [Do not.] **Do not.** -> sect147\n",
          "// P7: forced possess (no wish language)\n{ special ? BlueTriangle:\n    -> sect41\n- else:\n    -> sect147\n}\n")],
    349: [("str",
          "+ {special ? GlowingCrystal} [This Special Item.] **This Special Item.** -> sect139\n+ [Do not have it.] **Do not have it.** -> sect97\n",
          "// P7: forced possess (Doomstone check, must not evade)\n{ special ? GlowingCrystal:\n    -> sect139\n- else:\n    -> sect97\n}\n")],
    15: [("str",
         "+ [You should leave the chamber and investigate the stairs.] **You should leave the chamber and investigate the stairs.** -> sect323\n",
         "// P7: Otherwise gated on neither (MoM + Dagger/Bone partition)\n+ {not has_disc(MindOverMatter) and not (weapons ? Dagger) and not (weapons ? BoneSword)} [You should leave the chamber and investigate the stairs.] **You should leave the chamber and investigate the stairs.** -> sect323\n")],
    160: [("str",
          "+ [Otherwise, leave the tent and attack the Baknar.] **Otherwise, leave the tent and attack the Baknar.** -> sect78\n",
          "// P7: Otherwise gated on neither (Hunting/Animal partition)\n+ {not has_disc(Hunting) and not has_disc(AnimalKinship)} [Otherwise, leave the tent and attack the Baknar.] **Otherwise, leave the tent and attack the Baknar.** -> sect78\n")],
    173: [("str",
          "+ {has_sommerswerd() == 1} [Do not possess an Effigy but do possess the Sommerswerd.] **Do not possess an Effigy but do possess the Sommerswerd.** -> sect164\n",
          "// P7: Sword leg requires NOT Effigy (source explicit priority)\n+ {not (special ? Effigy) and has_sommerswerd() == 1} [Do not possess an Effigy but do possess the Sommerswerd.] **Do not possess an Effigy but do possess the Sommerswerd.** -> sect164\n"),
         ("str",
          "+ [Neither of the above.] **Neither of the above.** -> sect200\n",
          "// P7: Neither gated on neither (Effigy/Sword partition)\n+ {not (special ? Effigy) and has_sommerswerd() == 0} [Neither of the above.] **Neither of the above.** -> sect200\n")],
    301: [("str",
          "+ [Do not possess any of the above Kai Disciplines.] **Do not possess any of the above Kai Disciplines.** -> sect179\n",
          "// P7: Neither gated on none (3-disc partition)\n+ {not has_disc(Camouflage) and not has_disc(MindOverMatter) and not has_disc(Hunting)} [Do not possess any of the above Kai Disciplines.] **Do not possess any of the above Kai Disciplines.** -> sect179\n")],
    26: [("str",
         "- (take26b)\n~ add_special(Bracelet)\n-> sect187\n",
         "- (take26b)\n// P7: take_special feedback + dup guard\n-> take_special(Bracelet) ->\n-> sect187\n")],
    210: [("str",
          "- (take210)\n~ add_special(Bracelet)\n-> sect236\n",
          "- (take210)\n// P7: take_special feedback + dup guard\n-> take_special(Bracelet) ->\n-> sect236\n")],
    231: [("str",
          "- (take231)\n~ add_special(Bracelet)\n-> sect187\n",
          "- (take231)\n// P7: take_special feedback + dup guard\n-> take_special(Bracelet) ->\n-> sect187\n")],
    316: [("str",
          "- (take316)\n~ add_special(Bracelet)\n-> sect236\n",
          "- (take316)\n// P7: take_special feedback + dup guard\n-> take_special(Bracelet) ->\n-> sect236\n")],
    308: [("str",
          "~ add_silverhelm()\n-> sect323\n",
          "// P7: take_silverhelm feedback (Helmet discard visible)\n-> take_silverhelm ->\n-> sect323\n")],
    12: [("str",
         "~ add_pack_slots(Rope, 2)\n~ add_pack_slots(Furs, 2)\n~ add_meals_partial(3)\n~ meals = meals - 1\n",
         "// P7: take_* feedback + meals floor (no-backpack/negative guard)\n-> take_pack_slots(Rope, 2) ->\n-> take_pack_slots(Furs, 2) ->\n~ add_meals_partial(3)\n~ meals = meals - 1\n{ meals < 0:\n    ~ meals = 0\n}\n**Took expedition kit. Meals: {meals}. Pack: {pack}.**\n")],
    4: [("str",
        "// P6: rib-blade flag iff BoneSword kept (Collector +1, sect4 only)\n-> offer_weapon(BoneSword) ->\n{ weapons ? BoneSword:\n    ~ bone_rib_plus = 1\n}\n",
        "// P6: rib-blade flag iff BoneSword kept (Collector +1, sect4 only)\n// P7: had-before guard (26/210 carriers do not gain rib upgrade)\n~ temp had_rib_bone = 0\n{ weapons ? BoneSword:\n    ~ had_rib_bone = 1\n}\n-> offer_weapon(BoneSword) ->\n{ weapons ? BoneSword and had_rib_bone == 0:\n    ~ bone_rib_plus = 1\n}\n")],
}


def main():
    errors = []
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        if not p.exists():
            print(f"ERROR: missing {p} (run draft_book03.py first)", file=sys.stderr)
            return 1
    data = load_knot_tables(FULL, CHUNKS)
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    patched, skipped = explicit_table_pass(
        data, CHUNKS, PATCHES, MARKER, errors, style=STYLE_SHORT,
        no_marker_msg="sect{sid}: patched but no P7 marker",
        save=lambda fname, head, spans, knots: save_knot_table(FULL, fname, head, spans, knots))
    # Verifications (requires P7 toolkit)
    tk = (read_text(TOOLKIT) if TOOLKIT.exists() else "") + chr(10) + (read_text(RULES) if RULES.exists() else "")
    for need in ["=== take_pack_slots(item, slots) ===", "=== take_silverhelm ===",
                 "capped_foe_end = 0", "// Book03 P7: BoneSword swap"]:
        if need not in tk:
            errors.append(f"toolkit missing {need}; run p7_toolkit_patch.py first")
    if tk.count("~ clear_alether()\n        ~ clear_alether()") > 0:
        errors.append("toolkit still has double clear_alether; run p7_toolkit_patch.py")
    # 107/329 oil gates
    for fname in CHUNKS:
        _, _, knots = data[fname]
        for sid in (107, 329):
            if sid in knots and (sid in patched or sid in skipped):
                k = knots[sid]
                if "{baknar_oil == 1}" not in k or "{baknar_oil == 0}" not in k:
                    errors.append(f"sect{sid} oil gates missing")
        if 329 in knots and (329 in patched or 329 in skipped):
            if "[You can.]" in knots[329]:
                errors.append("sect329 label not fixed (still 'You can.')")
    # Forced branches (10): no free + choices remain, has if-else
    for fname in CHUNKS:
        _, _, knots = data[fname]
        for sid in (45, 50, 104, 139, 169, 192, 229, 242, 344, 349):
            if sid in knots and (sid in patched or sid in skipped):
                k = knots[sid]
                if "- else:" not in k:
                    errors.append(f"sect{sid} forced if-else missing")
                # must not have ungated + choice
                for line in k.splitlines():
                    s = line.strip()
                    if s.startswith("+ ["):
                        errors.append(f"sect{sid} still has free choice: {s[:60]}")
    # Partitions (4)
    for fname in CHUNKS:
        _, _, knots = data[fname]
        checks = {15: "not has_disc(MindOverMatter)", 160: "not has_disc(Hunting)",
                  173: "not (special ? Effigy)", 301: "not has_disc(Camouflage)"}
        for sid, needle in checks.items():
            if sid in knots and (sid in patched or sid in skipped):
                if needle not in knots[sid]:
                    errors.append(f"sect{sid} partition gate missing ({needle})")
        if 173 in knots and (173 in patched or 173 in skipped):
            if "not (special ? Effigy) and has_sommerswerd() == 1" not in knots[173]:
                errors.append("sect173 Sword NOT-Effigy missing")
    # take_* usage
    for fname in CHUNKS:
        _, _, knots = data[fname]
        for sid in (26, 210, 231, 316):
            if sid in knots and (sid in patched or sid in skipped):
                if "-> take_special(Bracelet) ->" not in knots[sid]:
                    errors.append(f"sect{sid} take_special missing")
                if "~ add_special(Bracelet)" in knots[sid]:
                    errors.append(f"sect{sid} still has silent add_special")
        if 308 in knots and (308 in patched or 308 in skipped):
            if "-> take_silverhelm ->" not in knots[308]:
                errors.append("sect308 take_silverhelm missing")
        if 12 in knots and (12 in patched or 12 in skipped):
            if "-> take_pack_slots(Rope, 2) ->" not in knots[12]:
                errors.append("sect12 take_pack_slots missing")
    # rib guard
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 4 in knots and (4 in patched or 4 in skipped):
            if "had_rib_bone" not in knots[4]:
                errors.append("sect4 rib had-before guard missing")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p7: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p7: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
