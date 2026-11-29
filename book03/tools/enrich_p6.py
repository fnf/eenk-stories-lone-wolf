#!/usr/bin/env python3
"""P6 review-fix enrichment for Book 3 draft (idempotent, stdlib only).

Closes mechanics gaps on top of draft+p2..p5: permanent CS (55),
Guardian rank (36/290), OR-gates (33/76/132/190/275/276/332),
Sword gate (242), Alether suppress (99/304), Bone+1 flag (4/196),
WS fix (86), dose-decrement (116), plus generic laumspur-after-meal
and healing-post win-only (Book02 P6 parity). No book sentences
embedded. Match patterns avoid prose (code context + exact anchors).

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
    <inklecate> build/full/book03_full.ink

Idempotent: knots already containing `// P6:` skip explicit ops;
generic passes skip knots containing respective offers.
Fails loudly (exit 1) if any expected pattern is missing.

Requires toolkit.ink P6 (bone_rib_plus/bonus_bonesword) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_knot_tables, save_knot_table, read_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import COMBAT_VERBS_B3, STYLE_SHORT, explicit_table_pass, report_missing, sweep_healing_posts, sweep_meal_offers, todo_counts

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"
TOOLKIT = BOOK03.parent / "engine" / "toolkit.ink"  # Wave 3: shared engine
RULES = BOOK03 / "rules.ink"  # Wave 3: per-book rules (verifications span both)


MARKER = "// P6:"

PATCHES = {
    55: [("str",
          "~ lw_end = lw_end - 5\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect182\n",
          "// P6: permanent -2 CS frostbite (no death check for CS)\n~ lw_end = lw_end - 5\n~ lw_cs = lw_cs - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect182\n")],
    36: [("str",
          "+ {has_disc(SixthSense)} [The Kai Discipline of Sixth Sense.] **The Kai Discipline of Sixth Sense.** -> sect341\n+ {has_disc(SixthSense)} [But have not yet reached the Kai rank of Guardian.] **But have not yet reached the Kai rank of Guardian.** -> sect124\n",
          "// P6: Guardian rank split (7 discs per levels.htm, 2nd was unreachable)\n+ {has_disc(SixthSense) and LIST_COUNT(disciplines) >= 7} [The Kai Discipline of Sixth Sense.] **The Kai Discipline of Sixth Sense.** -> sect341\n+ {has_disc(SixthSense) and LIST_COUNT(disciplines) < 7} [But have not yet reached the Kai rank of Guardian.] **But have not yet reached the Kai rank of Guardian.** -> sect124\n")],
    290: [("str",
           "+ {has_disc(SixthSense)} [The Kai Discipline of Sixth Sense and if you have reached the Kai rank of Guardian.] **The Kai Discipline of Sixth Sense and if you have reached the Kai rank of Guardian.** -> sect341\n+ {has_disc(SixthSense)} [The Kai Discipline of Sixth Sense but have not yet reached the rank of Guardian.] **The Kai Discipline of Sixth Sense but have not yet reached the rank of Guardian.** -> sect124\n",
           "// P6: Guardian rank split (7 discs per levels.htm, 2nd was unreachable)\n+ {has_disc(SixthSense) and LIST_COUNT(disciplines) >= 7} [The Kai Discipline of Sixth Sense and if you have reached the Kai rank of Guardian.] **The Kai Discipline of Sixth Sense and if you have reached the Kai rank of Guardian.** -> sect341\n+ {has_disc(SixthSense) and LIST_COUNT(disciplines) < 7} [The Kai Discipline of Sixth Sense but have not yet reached the rank of Guardian.] **The Kai Discipline of Sixth Sense but have not yet reached the rank of Guardian.** -> sect124\n")],
    33: [("str",
          "+ {has_disc(SixthSense)} [The Kai Discipline either of Tracking or of Sixth Sense.] **The Kai Discipline either of Tracking or of Sixth Sense.** -> sect348\n",
          "// P6: OR Tracking/SixthSense (source either-or, was SS-only)\n+ {has_disc(Tracking) or has_disc(SixthSense)} [The Kai Discipline either of Tracking or of Sixth Sense.] **The Kai Discipline either of Tracking or of Sixth Sense.** -> sect348\n")],
    190: [("str",
           "+ {has_disc(SixthSense)} [The Kai Discipline of either Tracking or Sixth Sense.] **The Kai Discipline of either Tracking or Sixth Sense.** -> sect348\n",
           "// P6: OR Tracking/SixthSense (source either-or, was SS-only)\n+ {has_disc(Tracking) or has_disc(SixthSense)} [The Kai Discipline of either Tracking or Sixth Sense.] **The Kai Discipline of either Tracking or Sixth Sense.** -> sect348\n")],
    76: [("str",
          "+ {has_disc(AnimalKinship)} [The Kai Discipline of Hunting or Animal Kinship.] **The Kai Discipline of Hunting or Animal Kinship.** -> sect51\n",
          "// P6: OR Hunting/Animal (source either-or, was Animal-only)\n+ {has_disc(Hunting) or has_disc(AnimalKinship)} [The Kai Discipline of Hunting or Animal Kinship.] **The Kai Discipline of Hunting or Animal Kinship.** -> sect51\n")],
    275: [("str",
           "{has_disc(AnimalKinship):\n    -> sect293\n- else:\n    -> sect197\n}\n",
           "// P6: OR Hunting/Tracking/Animal (source 3-way, was Animal-only)\n{has_disc(Hunting) or has_disc(Tracking) or has_disc(AnimalKinship):\n    -> sect293\n- else:\n    -> sect197\n}\n")],
    276: [("str",
           "+ {has_disc(Tracking)} [The Kai Discipline of Hunting or Tracking.] **The Kai Discipline of Hunting or Tracking.** -> sect219\n",
           "// P6: OR Hunting/Tracking (source either-or, was Tracking-only)\n+ {has_disc(Hunting) or has_disc(Tracking)} [The Kai Discipline of Hunting or Tracking.] **The Kai Discipline of Hunting or Tracking.** -> sect219\n")],
    332: [("str",
           "+ {has_disc(SixthSense)} [The Kai Discipline of Sixth Sense or Hunting.] **The Kai Discipline of Sixth Sense or Hunting.** -> sect249\n",
           "// P6: OR SixthSense/Hunting (source either-or, was SS-only)\n+ {has_disc(SixthSense) or has_disc(Hunting)} [The Kai Discipline of Sixth Sense or Hunting.] **The Kai Discipline of Sixth Sense or Hunting.** -> sect249\n")],
    132: [("str",
           "    ~ require_meal(0)\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n}\n",
           "    ~ require_meal(0)\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    // P6: offer laumspur after meal (just-ate else only)\n    -> offer_laumspur ->\n}\n"),
          ("str",
           "{has_disc(AnimalKinship):\n    -> sect229\n- else:\n    -> sect88\n}\n",
           "// P6: OR Tracking/Animal (source either-or, was Animal-only)\n{has_disc(Tracking) or has_disc(AnimalKinship):\n    -> sect229\n- else:\n    -> sect88\n}\n")],
    242: [("str",
           "+ [The Sommerswerd.] **The Sommerswerd.** -> sect42\n",
           "// P6: Sword gate 42 (source possess-Sword, 145 free)\n+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect42\n")],
    99: [("str",
          "// P5-DONE: offer Alether pre-combat\n-> offer_alether ->\n-> combat_drain(\"Helghast\", 22, 30, 0, 0, 1, 2) ->\n",
          "// P5-DONE: offer Alether pre-combat\n// P6: no Alether (potion-forbidden inbound 328 single-in)\n-> combat_drain(\"Helghast\", 22, 30, 0, 0, 1, 2) ->\n")],
    304: [("str",
           "// P5-DONE: offer Alether pre-combat\n-> offer_alether ->\n-> combat_drain(\"Helghast\", 22, 30, 0, 0, 1, 2) ->\n",
           "// P5-DONE: offer Alether pre-combat\n// P6: no Alether (potion-forbidden inbound 170 single-in)\n-> combat_drain(\"Helghast\", 22, 30, 0, 0, 1, 2) ->\n")],
    4: [("str",
         "-> offer_weapon(BoneSword) ->\n-> offer_special(BlueDisc) ->\n-> sect332\n",
         "// P6: rib-blade flag iff BoneSword kept (Collector +1, sect4 only)\n-> offer_weapon(BoneSword) ->\n{ weapons ? BoneSword:\n    ~ bone_rib_plus = 1\n}\n-> offer_special(BlueDisc) ->\n-> sect332\n")],
    86: [("str",
          "// P2: +3 only with wielded-weapon WS (bonus>0 proxy)\n{ bonus_weaponskill() > 0:\n    ~ roll = roll + 3\n}\n",
          "// P2: +3 only with wielded-weapon WS (bonus>0 proxy)\n// P6: WS Dagger/Sword only (Bone maps Sword, single-in 15)\n{ has_disc(Weaponskill) and (ws_weapon == Dagger or ws_weapon == Sword):\n    ~ roll = roll + 3\n}\n")],
    116: [("str",
           "~ special -= GlowingCrystal\n~ pack -= LaumspurPotion\n~ laumspur_potion = 0\n",
           "// P6: lose 1 Red dose (not wipe-all, veteran may hold 2)\n~ special -= GlowingCrystal\n~ laumspur_potion = laumspur_potion - 1\n{ laumspur_potion <= 0:\n    ~ laumspur_potion = 0\n    ~ pack -= LaumspurPotion\n}\n")],
    196: [("str",
           "~ weapons = ()\n~ lw_end = lw_end - 2\n",
           "// P6: disarm clears rib-blade flag\n~ weapons = ()\n~ bone_rib_plus = 0\n~ lw_end = lw_end - 2\n")],
    164: [("str",
           "- combat_result == \"win\":\n    -> sect272\n",
           "- combat_result == \"win\":\n    // P6: heal-post win-leg (first-phase kill)\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> sect272\n"),
          ("str",
           "~ end_section_healing(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n-> sect324\n",
           "~ end_section_healing(0)\n// P6: heal-post residual win-only\n{combat_result == \"win\" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n-> sect324\n")],
    200: [("str",
           "- combat_result == \"win\":\n    -> sect272\n",
           "- combat_result == \"win\":\n    // P6: heal-post win-leg (first-phase kill)\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> sect272\n"),
          ("str",
           "~ end_section_healing(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n-> sect324\n",
           "~ end_section_healing(0)\n// P6: heal-post residual win-only\n{combat_result == \"win\" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n-> sect324\n")],
    208: [("str",
           "- combat_result == \"win\":\n    -> sect4\n",
           "- combat_result == \"win\":\n    // P6: heal-post win-leg (first-phase kill)\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> sect4\n"),
          ("str",
           "~ end_section_healing(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n-> sect81\n",
           "~ end_section_healing(0)\n// P6: heal-post residual win-only\n{combat_result == \"win\" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n-> sect81\n")],
    296: [("str",
           "-> combat_capped(\"Ice Barbarians\", 17, 30, 0, 0, 0, 3) ->\n~ end_section_healing(1)\n~ check_death()\n",
           "-> combat_capped(\"Ice Barbarians\", 17, 30, 0, 0, 0, 3) ->\n~ end_section_healing(1)\n// P6: heal-post win-or-timeout (guards collapse)\n{combat_result == \"win\" or combat_result == \"timeout\":\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}\n~ check_death()\n")],
    294: [("str",
           "~ require_meal(0)\n~ require_meal(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect106\n",
           "// P6: offer laumspur after 2nd meal only\n~ require_meal(0)\n~ require_meal(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> offer_laumspur ->\n-> sect106\n")],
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
        no_marker_msg="sect{sid}: patched but no P6 marker",
        save=lambda fname, head, spans, knots: save_knot_table(FULL, fname, head, spans, knots))
    # Phase B: verifications (requires P6 toolkit)
    tk = (read_text(TOOLKIT) if TOOLKIT.exists() else "") + chr(10) + (read_text(RULES) if RULES.exists() else "")
    for need in ["VAR bone_rib_plus", "bonus_bonesword()", "bonus_bonesword() + unarmed"]:
        if need not in tk:
            errors.append(f"toolkit missing {need}; run p6_toolkit_patch.py first")
    # 99/304 must NOT contain offer_alether (potion-forbidden)
    for fname in CHUNKS:
        _, _, knots = data[fname]
        for sid in (99, 304):
            if sid in knots and (sid in patched or sid in skipped):
                if "-> offer_alether ->" in knots[sid]:
                    errors.append(f"sect{sid} still has offer_alether (must suppress)")
    # 36/290 must have rank split
    for fname in CHUNKS:
        _, _, knots = data[fname]
        for sid in (36, 290):
            if sid in knots and (sid in patched or sid in skipped):
                if "LIST_COUNT(disciplines) >= 7" not in knots[sid]:
                    errors.append(f"sect{sid} rank split missing")
    # Phase C: generic laumspur-after-meal (shared sweep; excl 132/294 explicit).
    gen_meal = []
    for fname in CHUNKS:
        head, spans, knots = data[fname]
        did = sweep_meal_offers(knots, spans, exclude=(132, 294))
        gen_meal.extend(did)
        if did:
            save_knot_table(FULL, fname, head, spans, knots)
            data[fname] = (head, spans, knots)
    # Phase D: generic healing-post win-only (shared sweep; excl explicit 164/200/208/296).
    gen_heal = []
    for fname in CHUNKS:
        head, spans, knots = data[fname]
        did = sweep_healing_posts(knots, spans, verbs=COMBAT_VERBS_B3,
                                  exclude=(164, 200, 208, 296),
                                  errors=errors)
        gen_heal.extend(did)
        if did:
            save_knot_table(FULL, fname, head, spans, knots)
            data[fname] = (head, spans, knots)
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: generic meal-after knots={sorted(gen_meal)}")
    print(f"p6: generic healing-post knots={sorted(gen_heal)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
