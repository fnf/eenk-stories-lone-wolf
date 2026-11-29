#!/usr/bin/env python3
"""P7 review-2 enrichment for Book 5 (idempotent, stdlib only).

Critical gates (79/188/265/305/30/391) + Arrow auto (56) + Rope actual
(29/305) + Backpack actual (40) + half-restore actual (20x2/135/161) +
restore actual+unify (93/103/130/211/237/302/359) + labels (211/395/66/
311/128/256/368/272/279/358/363). Section numbers, stat numbers and Ink
code templates only. Match patterns avoid prose (Ink code context +
divert targets + P1/P2/P3/P5/P6 markers). Emitted Ink uses bare **bold**
(guarded by tools/fix_bold_cond.py later).

Rules fixes (direct book05/rules.ink edit, not here): combat_rnt_trap
dead precedence, combat_oneround mb4 clear, shop refund, choose_loss
Special print, armoury full-kit Back.

Idempotent: knots already containing `// P7:` skip explicit ops.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks

MARKER = "// P7:"

# Each op: ("str"|"regex", old, new) exact-once per knot. New carries `// P7:`.
PATCHES = {
    # Critical: 79 both-disc gate (was Camouflage-only).
    79: [("str",
          "+ {has_disc(Camouflage)} [The Kai Disciplines of both Camouflage and Hunting.] **The Kai Disciplines of both Camouflage and Hunting.** -> sect170\n",
          "// P7: both-disc gate (source requires Camouflage+Hunting)\n"
          "+ {has_disc(Camouflage) and has_disc(Hunting)} [The Kai Disciplines of both Camouflage and Hunting.] **The Kai Disciplines of both Camouflage and Hunting.** -> sect170\n")],
    # Critical: 188 sash item gates (was free pick).
    188: [("str",
          "+ [Wearing a Black Sash.] **Wearing a Black Sash.** -> sect172\n+ [Do not possess a Black Sash.] **Do not possess a Black Sash.** -> sect72\n",
          "// P7: sash item gates (source If-wearing / If-not-possess)\n"
          "+ {b5_has_sash == 1} [Wearing a Black Sash.] **Wearing a Black Sash.** -> sect172\n"
          "+ {b5_has_sash == 0} [Do not possess a Black Sash.] **Do not possess a Black Sash.** -> sect72\n")],
    # Critical: 265 pay-1GC leg (deduct+gate) + refuse leg + labels.
    265: [("str",
          "+ [Make the adjustment to your Action Chart.] **Make the adjustment to your Action Chart.** -> sect397\n+ [Cannot afford, to give her any gold.] **Cannot afford, to give her any gold.** -> sect256\n",
          "// P7: 1GC pay leg (deduct+gate) + refuse leg (source wish/cannot-afford)\n"
          "+ {gold >= 1} [Pay 1 Gold Crown.] **Pay 1 Gold Crown.** ->\n"
          "    ~ add_gold(0 - 1)\n"
          "    **Paid 1 Gold Crown. Pouch: {gold}.**\n"
          "    -> sect397\n"
          "+ [Refuse to pay.] **Refuse to pay.** -> sect256\n")],
    # Critical: 305 rope snaps (strike Rope, no-op if none).
    305: [("str",
          "// P2: FP RNT fall (0-2->293 else->234 kept), no inv\n",
          "// P7: rope snaps (strike Rope, no-op if none)\n"
          "~ temp had_rope305 = pack ? Rope\n"
          "~ pack -= Rope\n"
          "{ had_rope305 == 1:\n"
          "    **Lost Rope (snapped).**\n"
          "}\n"
          "// P2: FP RNT fall (0-2->293 else->234 kept), no inv\n")],
    # Critical: 30 Guardian rank gate (was free pick).
    30: [("str",
          "+ [Reached the Kai rank of Guardian or higher.] **Reached the Kai rank of Guardian or higher.** -> sect62\n",
          "// P7: Guardian rank gate (source If-reached)\n"
          "+ {rank_guardian_plus() == 1} [Reached the Kai rank of Guardian or higher.] **Reached the Kai rank of Guardian or higher.** -> sect62\n")],
    # Critical: 391 Warmarn rank gates (was free pick).
    391: [("str",
          "+ [Reached the Kai rank of Warmarn or higher.] **Reached the Kai rank of Warmarn or higher.** -> sect242\n+ [Not yet reached this level of Kai training.] **Not yet reached this level of Kai training.** -> sect222\n",
          "// P7: Warmarn rank gates (source If-reached / If-not-yet)\n"
          "+ {rank_warmarn_plus() == 1} [Reached the Kai rank of Warmarn or higher.] **Reached the Kai rank of Warmarn or higher.** -> sect242\n"
          "+ {rank_warmarn_plus() == 0} [Not yet reached this level of Kai training.] **Not yet reached this level of Kai training.** -> sect222\n")],
    # 56 Arrow auto (mandatory single shot; Leave still shot + false print).
    56: [("regex",
          r"-> offer_b5_arrow ->\n~ b5_has_arrow = 0\n// P6: M8 arrow-spent print \(0 divert\)\n(?:\{\"\"\})?\*\*Fired 1 Arrow \(spent\)\.\*\*\n",
          "// P7: arrow auto (mandatory single shot, immediate consume)\n"
          "~ b5_add_arrow()\n"
          "~ temp had_arrow56 = b5_has_arrow\n"
          "~ b5_has_arrow = 0\n"
          "{ had_arrow56 == 1:\n"
          "    **Fired 1 Arrow (spent).**\n"
          "}\n"
          "{ had_arrow56 == 0:\n"
          "    **Fired the shot.**\n"
          "}\n")],
    # 29 Rope actual-delta gate (was unconditional print).
    29: [("regex",
          r"~ pack -= Rope\n// P6: M9 rope print \(unconditional, no-op-if-none parity; 0 divert\)\n(?:\{\"\"\})?\*\*Lost Rope \(sacrificed\)\.\*\*\n",
          "// P7: rope actual-delta gate (print only if held)\n"
          "~ temp had_rope29 = pack ? Rope\n"
          "~ pack -= Rope\n"
          "{ had_rope29 == 1:\n"
          "    **Lost Rope (sacrificed).**\n"
          "}\n")],
    # 40 Backpack actual-delta print (gold+END print, pack was silent).
    40: [("str",
          "~ b5_lose_backpack_n(1, 1)\n",
          "// P7: backpack actual-delta print (was silent)\n"
          "~ temp lost40 = b5_lose_backpack_n(1, 1)\n"
          "{ lost40 == 1:\n"
          "    **Lost 1 Backpack item.**\n"
          "}\n"
          "{ lost40 == 0:\n"
          "    **No Backpack item to lose.**\n"
          "}\n")],
    # 20 half-restore actual (win + evaded legs).
    20: [("str",
          "    ~ b5_restore_half()\n    // P3: heal-post win (half-restore first, then potions)\n",
          "    // P7: half-restore actual print (win leg)\n"
          "    ~ temp rh20w = b5_restore_half()\n"
          "    **Restored {rh20w} END (now {lw_end}/{lw_end_max}).**\n"
          "    // P3: heal-post win (half-restore first, then potions)\n"),
         ("str",
          "    ~ b5_restore_half()\n    { b5_evade_target == 1:\n",
          "    // P7: half-restore actual print (evaded leg)\n"
          "    ~ temp rh20e = b5_restore_half()\n"
          "    **Restored {rh20e} END (now {lw_end}/{lw_end_max}).**\n"
          "    { b5_evade_target == 1:\n")],
    # 135 half-restore actual (win leg).
    135: [("str",
          "    ~ b5_restore_half()\n    // P3: heal-post win (half-restore first, then potions)\n",
          "    // P7: half-restore actual print (win leg)\n"
          "    ~ temp rh135 = b5_restore_half()\n"
          "    **Restored {rh135} END (now {lw_end}/{lw_end_max}).**\n"
          "    // P3: heal-post win (half-restore first, then potions)\n")],
    # 161 revive half-restore actual print.
    161: [("str",
          "~ lw_dead = 0\n~ b5_restore_half()\n-> sect69\n",
          "~ lw_dead = 0\n"
          "// P7: revive half-restore actual print\n"
          "~ temp rh161 = b5_restore_half()\n"
          "**Revived. Restored {rh161} END (now {lw_end}/{lw_end_max}).**\n"
          "-> sect69\n")],
    # Restores actual-delta + unify (93:+1, 103:+2, 130:+1, 211:+2, 237:+1, 302:+3, 359:+2).
    93: [("regex",
          r"~ lw_end = lw_end \+ 1\n\{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n\}\n(?:\/\/ P6: P1 heal print \(0 divert\)\n)?(?:\{\"\"\})?\*\*Restored 1 END \(now \{lw_end\}/\{lw_end_max\}\)\.\*\*\n",
          "// P7: restore actual-delta (clamp-aware)\n"
          "~ temp before93 = lw_end\n"
          "~ lw_end = lw_end + 1\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "~ temp got93 = lw_end - before93\n"
          "**Restored {got93} END (now {lw_end}/{lw_end_max}).**\n")],
    103: [("regex",
          r"~ lw_end = lw_end \+ 2\n\{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n\}\n(?:\/\/ P6: P1 heal print \(0 divert\)\n)?(?:\{\"\"\})?\*\*Restored 2 END \(now \{lw_end\}/\{lw_end_max\}\)\.\*\*\n",
          "// P7: restore actual-delta (clamp-aware)\n"
          "~ temp before103 = lw_end\n"
          "~ lw_end = lw_end + 2\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "~ temp got103 = lw_end - before103\n"
          "**Restored {got103} END (now {lw_end}/{lw_end_max}).**\n")],
    130: [("regex",
          r"~ lw_end = lw_end \+ 1\n\{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n\}\n(?:\/\/ P6: P1 heal print \(0 divert\)\n)?(?:\{\"\"\})?\*\*Restored 1 END \(now \{lw_end\}/\{lw_end_max\}\)\.\*\*\n",
          "// P7: restore actual-delta (clamp-aware)\n"
          "~ temp before130 = lw_end\n"
          "~ lw_end = lw_end + 1\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "~ temp got130 = lw_end - before130\n"
          "**Restored {got130} END (now {lw_end}/{lw_end_max}).**\n")],
    211: [("regex",
          r"~ lw_end = lw_end \+ 2\n\{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n\}\n(?:\{\"\"\})?\*\*Restored 2 END \(now \{lw_end\}/\{lw_end_max\}\)\.\*\*\n",
          "// P7: restore actual-delta (clamp-aware)\n"
          "~ temp before211 = lw_end\n"
          "~ lw_end = lw_end + 2\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "~ temp got211 = lw_end - before211\n"
          "**Restored {got211} END (now {lw_end}/{lw_end_max}).**\n"),
         ("regex",
          r"\[Buy Bottle of Kourshah \(5 Gold Crowns\)\] \*\*Buy Bottle of Kourshah \(5 Gold Crowns\)\*\*",
          "[Buy a Bottle of Kourshah for 5 Gold Crowns.] **Buy a Bottle of Kourshah for 5 Gold Crowns.**")],
    237: [("regex",
          r"~ lw_end = lw_end \+ 1\n\{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n\}\n(?:\{\"\"\})?\*\*Restored 1 END \(now \{lw_end\}/\{lw_end_max\}\)\.\*\*\n",
          "// P7: restore actual-delta (clamp-aware)\n"
          "~ temp before237 = lw_end\n"
          "~ lw_end = lw_end + 1\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "~ temp got237 = lw_end - before237\n"
          "**Restored {got237} END (now {lw_end}/{lw_end_max}).**\n")],
    302: [("regex",
          r"~ lw_end = lw_end \+ 3\n\{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n\}\n(?:\{\"\"\})?\*\*Restored 3 ENDURANCE\. END: \{lw_end\}/\{lw_end_max\}\.\*\*\n",
          "// P7: restore actual-delta + format unify (was ENDURANCE. END: outlier)\n"
          "~ temp before302 = lw_end\n"
          "~ lw_end = lw_end + 3\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "~ temp got302 = lw_end - before302\n"
          "**Restored {got302} END (now {lw_end}/{lw_end_max}).**\n")],
    359: [("regex",
          r"~ lw_end = lw_end \+ 2\n\{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n\}\n(?:\{\"\"\})?\*\*Restored 2 ENDURANCE\. END: \{lw_end\}/\{lw_end_max\}\.\*\*\n",
          "// P7: restore actual-delta + format unify (was ENDURANCE. END: outlier)\n"
          "~ temp before359 = lw_end\n"
          "~ lw_end = lw_end + 2\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "~ temp got359 = lw_end - before359\n"
          "**Restored {got359} END (now {lw_end}/{lw_end_max}).**\n")],
    # Labels (gates/diverts kept).
    395: [("str",
          "+ {has_prism() == 1} [Use Prism] **Use Prism** -> sect233\n",
          "// P7: Prism label (article+period, gate/divert kept)\n"
          "+ {has_prism() == 1} [Use the Prism.] **Use the Prism.** -> sect233\n")],
    66: [("str",
          "+ [Before they notice you are there.] **Before they notice you are there.** -> sect124\n",
          "// P7: label verb (gate/divert kept)\n"
          "+ [Attack the guards before they notice you.] **Attack the guards before they notice you.** -> sect124\n")],
    311: [("str",
          "+ [Under cover of the swirling dust.] **Under cover of the swirling dust.** -> sect350\n",
          "// P7: label verb (gate/divert kept)\n"
          "+ [Move to a new hiding place under cover of dust.] **Move to a new hiding place under cover of dust.** -> sect350\n")],
    128: [("str",
          "+ {pack ? Rope} [Use it in the manner described above.] **Use it in the manner described above.** -> sect29\n",
          "// P7: label clarify (gate/divert kept)\n"
          "+ {pack ? Rope} [Use the Rope to swing across.] **Use the Rope to swing across.** -> sect29\n")],
    256: [("str",
          "+ [Ask her if she knows were Tipasa the Wanderer can be found.] **Ask her if she knows were Tipasa the Wanderer can be found.** -> sect314\n",
          "// P7: typo were->where (gate/divert kept)\n"
          "+ [Ask her if she knows where Tipasa the Wanderer can be found.] **Ask her if she knows where Tipasa the Wanderer can be found.** -> sect314\n")],
    368: [("str",
          "+ [Wish cross the bridge and enter the tower.] **Wish cross the bridge and enter the tower.** -> sect396\n",
          "// P7: typo Wish-cross->Cross (gate/divert kept)\n"
          "+ [Cross the bridge and enter the tower.] **Cross the bridge and enter the tower.** -> sect396\n")],
    272: [("str",
          "+ [Towards the Dougga Market.] **Towards the Dougga Market.** -> sect376\n+ [Towards the main square.] **Towards the main square.** -> sect216\n+ [Along the Avenue of Eagles.] **Along the Avenue of Eagles.** -> sect342\n",
          "// P7: labels verb (gates/diverts kept)\n"
          "+ [Go north towards the Dougga Market.] **Go north towards the Dougga Market.** -> sect376\n"
          "+ [Go west towards the main square.] **Go west towards the main square.** -> sect216\n"
          "+ [Go south along the Avenue of Eagles.] **Go south along the Avenue of Eagles.** -> sect342\n")],
    279: [("str",
          "+ [Descending the stairs to the palace gardens.] **Descending the stairs to the palace gardens.** -> sect215\n",
          "// P7: label gerund->imperative (gate/divert kept)\n"
          "+ [Descend the stairs to the palace gardens.] **Descend the stairs to the palace gardens.** -> sect215\n")],
    358: [("str",
          "+ [Either go north towards the Dougga Market.] **Either go north towards the Dougga Market.** -> sect376\n+ [West towards the Main Square.] **West towards the Main Square.** -> sect216\n",
          "// P7: labels Either-drop + verb (gates/diverts kept)\n"
          "+ [Go north towards the Dougga Market.] **Go north towards the Dougga Market.** -> sect376\n"
          "+ [Go west towards the Main Square.] **Go west towards the Main Square.** -> sect216\n")],
    363: [("str",
          "+ [Either climb the stairs to the small portal.] **Either climb the stairs to the small portal.** -> sect352\n",
          "// P7: label Either-drop (gate/divert kept)\n"
          "+ [Climb the stairs to the small portal.] **Climb the stairs to the small portal.** -> sect352\n")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P7 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Critical gates.
    k79 = tables.get(79, "")
    if "has_disc(Camouflage) and has_disc(Hunting)" not in k79 or "-> sect170" not in k79:
        errors.append("sect79 both-disc gate/divert 170 missing")
    k188 = tables.get(188, "")
    if "{b5_has_sash == 1}" not in k188 or "-> sect172" not in k188:
        errors.append("sect188 sash==1 gate/divert 172 missing")
    if "{b5_has_sash == 0}" not in k188 or "-> sect72" not in k188:
        errors.append("sect188 sash==0 gate/divert 72 missing")
    k265 = tables.get(265, "")
    if "{gold >= 1}" not in k265 or "add_gold(0 - 1)" not in k265 or "-> sect397" not in k265:
        errors.append("sect265 pay-1 gate/deduct/divert 397 missing")
    if "[Refuse to pay.]" not in k265 or "-> sect256" not in k265:
        errors.append("sect265 refuse label/divert 256 missing")
    if "Make the adjustment" in k265 or "Cannot afford, to give" in k265:
        errors.append("sect265 old labels still present")
    k305 = tables.get(305, "")
    if "had_rope305" not in k305 or "pack -= Rope" not in k305:
        errors.append("sect305 rope loss missing")
    k30 = tables.get(30, "")
    if "{rank_guardian_plus() == 1}" not in k30 or "-> sect62" not in k30:
        errors.append("sect30 Guardian gate/divert 62 missing")
    k391 = tables.get(391, "")
    if "{rank_warmarn_plus() == 1}" not in k391 or "-> sect242" not in k391:
        errors.append("sect391 Warmarn==1 gate/divert 242 missing")
    if "{rank_warmarn_plus() == 0}" not in k391 or "-> sect222" not in k391:
        errors.append("sect391 Warmarn==0 gate/divert 222 missing")
    # Arrow/Rope/Backpack actual.
    k56 = tables.get(56, "")
    if "had_arrow56" not in k56 or "b5_add_arrow()" not in k56:
        errors.append("sect56 arrow auto missing")
    if "-> offer_b5_arrow ->" in k56:
        errors.append("sect56 old arrow offer still present")
    k29 = tables.get(29, "")
    if "had_rope29" not in k29 or "Lost Rope (sacrificed)" not in k29:
        errors.append("sect29 rope gate/print missing")
    k40 = tables.get(40, "")
    if "lost40 = b5_lose_backpack_n(1, 1)" not in k40:
        errors.append("sect40 backpack actual missing")
    # Half-restore + restores.
    if "rh20w" not in tables.get(20, "") or "rh20e" not in tables.get(20, ""):
        errors.append("sect20 half-restore prints missing")
    if "rh135" not in tables.get(135, ""):
        errors.append("sect135 half-restore print missing")
    if "rh161" not in tables.get(161, ""):
        errors.append("sect161 revive print missing")
    for sid, tmp in ((93, "got93"), (103, "got103"), (130, "got130"), (211, "got211"),
                     (237, "got237"), (302, "got302"), (359, "got359")):
        if tmp not in tables.get(sid, ""):
            errors.append(f"sect{sid} restore actual {tmp} missing")
    if "**Restored 3 ENDURANCE" in tables.get(302, ""):
        errors.append("sect302 old outlier print still present")
    if "**Restored 2 ENDURANCE" in tables.get(359, ""):
        errors.append("sect359 old outlier print still present")
    # Labels.
    if "[Use the Prism.]" not in tables.get(395, ""):
        errors.append("sect395 Prism label missing")
    if "[Use Prism]" in tables.get(395, ""):
        errors.append("sect395 old Prism label still present")
    if "[Buy a Bottle of Kourshah for 5 Gold Crowns.]" not in tables.get(211, ""):
        errors.append("sect211 Kourshah label missing")
    if "were Tipasa" in tables.get(256, ""):
        errors.append("sect256 typo still present")
    if "Wish cross" in tables.get(368, ""):
        errors.append("sect368 typo still present")
    if "[Attack the guards before they notice you.]" not in tables.get(66, ""):
        errors.append("sect66 label missing")
    if "[Move to a new hiding place under cover of dust.]" not in tables.get(311, ""):
        errors.append("sect311 label missing")
    if "[Use the Rope to swing across.]" not in tables.get(128, ""):
        errors.append("sect128 label missing")
    if "[Go north towards the Dougga Market.]" not in tables.get(272, ""):
        errors.append("sect272 labels missing")
    if "[Descend the stairs to the palace gardens.]" not in tables.get(279, ""):
        errors.append("sect279 label missing")
    if "Either go north" in tables.get(358, "") or "[West towards the Main Square.]" in tables.get(358, ""):
        errors.append("sect358 old labels still present")
    if "Either climb" in tables.get(363, ""):
        errors.append("sect363 old label still present")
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
    import sys as _sys
    _sys.exit(main())
