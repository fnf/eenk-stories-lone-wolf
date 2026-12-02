#!/usr/bin/env python3
"""P3 heal/meal/consumables for Book 7 draft (idempotent, stdlib only).

Explicit knots (5 Hunt-meal, 18 Wine/Water consume, 59/104 heat-END Nexus
gates, 60/184 Sabito gates, 90 Nexus/Amulet guard, 131/158 B7-aware loss,
216 Solaris gate, 230 Sabito swallow, 279 Sword take) plus 2 generic
sweeps: Curing tick after every healing(0), healing-post win-only
(Healing+Laumspur+4+Laumspur8 weakest-first). Adgana pre-offer embedded
P1 in all 6 combat variants; P3 audits clears (win/dead/evade/timeout/
trapped) without sweeping. Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (Ink code context + divert
targets + P1/P2 markers).

Requires book07/rules.ink P3 extensions (b7_curing_tick, b7_require_meal,
b7_has_solaris, b7_heat_safe, drink/offer LaumspurPotion, b7_drink_
laumspur8/offer, b7_remove_one_pack_item) before inklecate.
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots already containing `// P3:` skip explicit ops; generic
passes skip knots containing respective ticks/offers.
Fails loudly (exit 1) if any expected pattern is missing.

VAR-pack swaps: leave-only kept (P2 offers unchanged); B6 P3 precedent
(take-only + B6-aware loss, no VAR swap UI). Revisit P4 if playtest needs.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts

HERE = Path(__file__).resolve().parent
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks
RULES = BOOK07 / "rules.ink"

MARKER = "// P3:"

# B7 combat verbs (no threshold/win_branch_evade per P1; specific-first).
# sweep_healing_posts takes divert prefixes.
OFFER_VERBS_B7 = ("combat_win_branch(", "combat_rnt_trap(",
                  "combat_capped(", "combat_surprise(",
                  "combat_temp(", "combat(")
HEAL_VERBS_B7 = tuple("-> " + v for v in OFFER_VERBS_B7)

# Weakest-first: Healing +4, Laumspur +4, Laumspur8 jar +8.
HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing+laumspur+laumspur8 post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_healing_potion ->\n"
    "-> offer_laumspur_potion ->\n"
    "-> offer_b7_laumspur8_drink ->\n"
    "}"
)

PATCHES = {
    5: [("str",
          '// P2: eat-or--3 (Hunt N/A indoors; Alether/heal suite P3)\n'
          '~ temp ate5 = require_meal(0)\n'
          '{ ate5 == 1:\n'
          '    **Sustained. Meals: {meals}.**\n'
          '}\n'
          '{ ate5 == 0:\n'
          '    **No Meal: -3 END.**\n'
          '}\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect293',
          '// P2: eat-or--3 (Hunt N/A indoors; Alether/heal suite P3)\n'
          '// P3: meal via b7_require_meal (Hunt first, unconditional) + feedback\n'
          '~ temp ate5 = b7_require_meal()\n'
          '{ ate5 == 2:\n'
          '    **Huntmastery sustains you (no Meal needed).**\n'
          '}\n'
          '{ ate5 == 1:\n'
          '    **Ate 1 Meal. Meals: {meals}.**\n'
          '}\n'
          '{ ate5 == 0:\n'
          '    **No Meal: -3 END.**\n'
          '}\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect293')],
    18: [("str",
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '+ [Step onto the invisible bridge.] **Step onto the invisible bridge.** -> sect166',
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '// P3: container lost in void (Wine first if both held)\n'
          '{ b7_has_wine == 1:\n'
          '    ~ b7_has_wine = 0\n'
          '    **Lost Flask of Wine in the void.**\n'
          '}\n'
          '{ b7_has_wine == 0 and b7_has_water == 1:\n'
          '    ~ b7_has_water = 0\n'
          '    **Lost Bottle of Water in the void.**\n'
          '}\n'
          '+ [Step onto the invisible bridge.] **Step onto the invisible bridge.** -> sect166')],
    59: [("str",
          '~ lw_end = lw_end - 3\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '+ [Investigate the red glow.] **Investigate the red glow.** -> sect144',
          '// P3: Nexus+Primate heat immunity (Amulet N/A per source; P2-missed gate)\n'
          '{ b7_has_disc(Nexus) == 0 or b7_is_primate() == 0:\n'
          '    ~ lw_end = lw_end - 3\n'
          '    **Suffocating heat: -3 END.**\n'
          '    ~ check_death()\n'
          '}\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '+ [Investigate the red glow.] **Investigate the red glow.** -> sect144')],
    60: [("str",
          '+ [Some Sabito.] **Some Sabito.** -> sect230\n'
          '+ [Do not possess this item.] **Do not possess this item.** -> sect263',
          '// P3: Sabito gate 230 (dose swallowed at 230; BluePills unusable unidentified)\n'
          '+ {b7_has_sabito == 1} [Some Sabito.] **Some Sabito.** -> sect230\n'
          '+ [Do not possess this item.] **Do not possess this item.** -> sect263')],
    90: [("str",
          '+ [The Magnakai Discipline of Nexus or a Kazan-Oud Platinum Amulet.] **The Magnakai Discipline of Nexus or a Kazan-Oud Platinum Amulet.** -> sect24\n'
          '+ [Neither the skill nor the Special Item.] **Neither the skill nor the Special Item.** -> sect324',
          '// P3: Nexus/Amulet heat-guard 24 (wrist Special; neither -> 324)\n'
          '+ {b7_heat_safe() == 1} [The Magnakai Discipline of Nexus or a Kazan-Oud Platinum Amulet.] **The Magnakai Discipline of Nexus or a Kazan-Oud Platinum Amulet.** -> sect24\n'
          '+ [Neither the skill nor the Special Item.] **Neither the skill nor the Special Item.** -> sect324')],
    104: [("str",
          '~ lw_end = lw_end - 3\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '+ [Take cover inside the fissure.] **Take cover inside the fissure.** -> sect16',
          '// P3: Nexus heat immunity (Amulet N/A per source; P2-missed gate)\n'
          '{ b7_has_disc(Nexus) == 0:\n'
          '    ~ lw_end = lw_end - 3\n'
          '    **Scorching sand: -3 END.**\n'
          '    ~ check_death()\n'
          '}\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '+ [Take cover inside the fissure.] **Take cover inside the fissure.** -> sect16')],
    131: [("str",
          '~ temp _p131 = remove_one_pack_item()',
          '// P3: B7-aware loss (VAR pack included)\n'
          '~ temp _p131 = b7_remove_one_pack_item()')],
    158: [("str",
          '~ temp _p158a = remove_one_pack_item()\n'
          '~ temp _p158b = remove_one_pack_item()',
          '// P3: B7-aware loss x2 (VAR pack included)\n'
          '~ temp _p158a = b7_remove_one_pack_item()\n'
          '~ temp _p158b = b7_remove_one_pack_item()')],
    184: [("str",
          '+ [Some Sabito.] **Some Sabito.** -> sect230\n'
          '+ [Continue to try to open the door with your Magnakai Discipline.] **Continue to try to open the door with your Magnakai Discipline.** -> sect313',
          '// P3: Sabito gate 230 (dose swallowed at 230; BluePills unusable unidentified)\n'
          '+ {b7_has_sabito == 1} [Some Sabito.] **Some Sabito.** -> sect230\n'
          '+ [Continue to try to open the door with your Magnakai Discipline.] **Continue to try to open the door with your Magnakai Discipline.** -> sect313')],
    216: [("str",
          '+ [Completed the Lore-circle of Solaris.] **Completed the Lore-circle of Solaris.** -> sect244\n'
          '+ [Launch a surprise attack on these unsuspecting creatures.] **Launch a surprise attack on these unsuspecting creatures.** -> sect295',
          '// P3: Solaris gate 244 (Invis+Hunt+Path per lorecrcl)\n'
          '+ {b7_has_solaris() == 1} [Completed the Lore-circle of Solaris.] **Completed the Lore-circle of Solaris.** -> sect244\n'
          '+ [Launch a surprise attack on these unsuspecting creatures.] **Launch a surprise attack on these unsuspecting creatures.** -> sect295')],
    230: [("str",
          '+ [Try to open the locked door.] **Try to open the locked door.** -> sect66',
          '// P3: swallow Sabito dose (one full dose per 43; consumed)\n'
          '~ b7_has_sabito = 0\n'
          '**Swallowed Sabito (underwater breathing).**\n'
          '+ [Try to open the locked door.] **Try to open the locked door.** -> sect66')],
    279: [("str",
          '+ [Leave the vault by the left tunnel.] **Leave the vault by the left tunnel.** -> sect298',
          '// P3: Nexus-hauled Sword take (same vault blade as 182/224; 2-cap swaps)\n'
          '-> b7_offer_weapon(Sword) ->\n'
          '+ [Leave the vault by the left tunnel.] **Leave the vault by the left tunnel.** -> sect298')],
}


def generic_pass(errors):
    """Run Curing tick + healing-post generic sweeps over all chunks."""
    gen_curing, gen_heal = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        # Curing tick after every healing(0) (non-combat sections only)
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b7_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any(("-> " + v) in k for v in OFFER_VERBS_B7):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b7_curing_tick(0)", 1)
                gen_curing.append(sid)
        # Healing-post win-only (all verbs; 212 single post after 2nd fight)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B7,
            exclude=(), skip_markers=("offer_healing_potion",
                                      "offer_laumspur_potion",
                                      "offer_b7_laumspur8_drink"),
            errors=errors, err_label="healing-post"))
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    print(f"p3: generic healing-post knots={sorted(gen_heal)} count={len(gen_heal)}")
    return gen_curing, gen_heal


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    # Rules requirements
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b7_curing_tick", "function b7_require_meal",
                 "function b7_has_solaris", "function b7_heat_safe",
                 "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ===",
                 "function b7_drink_laumspur8",
                 "=== offer_b7_laumspur8_drink ===",
                 "function b7_remove_one_pack_item"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules patch first")
    # Adgana audit: pre-offer in all 6 combat variants; checks on win + non-win
    # P7: win x6 via check (+redundant clear) + evaded x5 + timeout x1 + trapped x1
    # via check (129 resolved-combat); dead x6 keep clear; +1 check-fn +2 wizards.
    n_pre = rules.count("b7_adgana_doses = b7_adgana_doses - 1")
    n_chk = rules.count("~ b7_adgana_check()")
    n_clr = rules.count("~ b7_adgana_active = 0")
    if n_pre != 6:
        errors.append(f"rules Adgana pre-offer blocks {n_pre}x (want 6x, one per combat variant)")
    if n_chk != 13:
        errors.append(f"rules Adgana win-checks {n_chk}x (want 13x: win6+evade5/timeout1/trapped1 P7)")
    if n_clr != 15:
        errors.append(f"rules Adgana clears {n_clr}x (want 15x: win-redundant6+dead6+check-fn1+wizards2 P7)")
    # Generic sweeps
    generic_pass(errors)
    # Verifications (re-read after sweeps)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Post-state totals (state-independent: hold on rerun too)
    n_tick = sum(1 for k in tables.values() if "b7_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer_b7_laumspur8_drink" in k)
    if n_tick != 311:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 311)")
    if n_post != 39:
        errors.append(f"healing-post post-state {n_post} knots (want 39)")
    # No overlap: tick xor post per knot
    for sid, k in tables.items():
        if "b7_curing_tick(0)" in k and "offer_b7_laumspur8_drink" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
    # Explicit spot checks
    for sid, need in ((5, "b7_require_meal()"),
                      (5, "ate5 == 2"),
                      (18, "b7_has_wine == 0 and b7_has_water == 1"),
                      (59, "b7_is_primate() == 0"),
                      (60, "{b7_has_sabito == 1}"),
                      (90, "b7_heat_safe() == 1"),
                      (104, "{ b7_has_disc(Nexus) == 0:"),
                      (131, "b7_remove_one_pack_item()"),
                      (158, "_p158b = b7_remove_one_pack_item()"),
                      (184, "{b7_has_sabito == 1}"),
                      (216, "b7_has_solaris() == 1"),
                      (230, "~ b7_has_sabito = 0"),
                      (279, "-> b7_offer_weapon(Sword) ->")):
        if need not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 pattern missing ({need})")
    # Stale patterns gone
    if "require_meal(0)" in tables.get(5, ""):
        errors.append("sect5 stale require_meal(0) still present")
    if "~ temp _p131 = remove_one_pack_item()" in tables.get(131, ""):
        errors.append("sect131 stale toolkit loss still present")
    if "~ temp _p158a = remove_one_pack_item()" in tables.get(158, ""):
        errors.append("sect158 stale toolkit loss still present")
    # Lorestone restores intact (118 P1 + 250/267 P2, verified not added here)
    for sid in (118, 250, 267):
        if "lw_end = lw_end_max" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Lorestone restore missing")
    # Curing sample + heal-post win-only shape (no timeout/evaded in gate)
    if "b7_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    if 8 in tables:
        k8 = tables[8]
        h_idx = k8.find("offer healing+laumspur+laumspur8 post-combat")
        if h_idx < 0:
            errors.append("sect8 heal-post missing")
        elif '"timeout"' in k8[h_idx:h_idx + 600] or '"evaded"' in k8[h_idx:h_idx + 600]:
            errors.append("sect8 heal gate not win-only (want win-only)")
    # 212 single post after sequential x2
    if tables.get(212, "").count("offer_b7_laumspur8_drink") != 1:
        errors.append("sect212 want exactly 1 heal-post (after 2nd fight)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p3: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
