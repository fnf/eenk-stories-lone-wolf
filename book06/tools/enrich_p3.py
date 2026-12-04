#!/usr/bin/env python3
"""P3 Alether/heal/meal + combat polish for Book 6 draft (idempotent, stdlib only).

Explicit knots (78/344 threshold, 92 win_branch_evade, 340 Jakan break-0,
212 2-specials picker, 146/191 Hunt meal via b6_require_meal, 144/166/17
B6-aware loss, 307/253 meal feedback) plus 3 generic sweeps: Curing tick
after every healing(0), Alether pre-combat before every combat call (all
8 B6 verbs incl threshold/win_branch_evade), healing-post win-only
(Healing+Laumspur+Rendalim+Taunor weakest-first). Section numbers, stat
numbers and Ink code templates only. Match patterns avoid prose (Ink code
context + divert targets + P1/P2 markers).

Requires book06/rules.ink P3 extensions (b6_curing_tick, b6_require_meal,
offer_b6_alether, drink/offer LaumspurPotion, b6_drink_rendalim/offer,
offer_b6_taunor_drink, b6_remove_one_pack_item, combat_threshold,
combat_win_branch_evade, b6_alether_active clears) before inklecate.
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots already containing `// P3:` skip explicit ops; generic
passes skip knots containing respective offers/ticks.
Fails loudly (exit 1) if any expected pattern is missing.

Wine/Mirror triage: take-only per source (40, no downstream use), counted
in pack_used + removable via b6_remove_one_pack_item, no drink offer.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_offer_before_combat, sweep_healing_posts

HERE = Path(__file__).resolve().parent
BOOK06 = HERE.parent
FULL = BOOK06 / "build" / "full"
CHUNKS = book_paths(BOOK06).chunks
RULES = BOOK06 / "rules.ink"

MARKER = "// P3:"

# B6 combat verbs: sweep_offer_before_combat takes bare suffixes (it
# prepends "-> "), sweep_healing_posts takes divert prefixes.
OFFER_VERBS_B6 = ("combat_threshold(", "combat_win_branch_evade(",
                  "combat_win_branch(", "combat_rnt_trap(",
                  "combat_capped(", "combat_surprise(",
                  "combat_temp(", "combat(")
HEAL_VERBS_B6 = tuple("-> " + v for v in OFFER_VERBS_B6)

ALETHER_OFFER = "-> offer_b6_alether ->"
ALETHER_MARKER = "// P3: offer Alether pre-combat"

# Weakest-first: Healing +4, Laumspur +4, Rendalim +6, Taunor +6.
HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing+laumspur+rendalim+taunor post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_healing_potion ->\n"
    "-> offer_laumspur_potion ->\n"
    "-> offer_b6_rendalim ->\n"
    "-> offer_b6_taunor_drink ->\n"
    "}"
)

# 92 handled explicitly (indented branch); 26 TARGET bout never heals real END (P9). Generic sweeps skip both.
HEAL_EXCLUDE = (92, 26)
ALETHER_EXCLUDE_NOTE = (92,)  # enforced via post-check (sweep has no exclude param)

# 212 picker: toolkit 27 + B6 7 (Cess/Ring/Brooch/Key/Whistle/Varetta/Silverbow).
TOOLKIT_SPECIALS_212 = ["Map", "Crystal", "Medallion", "WhitePass", "RedPass",
    "Ring", "Statuette", "Orb", "Cloak", "Pendant", "Helmet", "Chainmail",
    "MagicSpear", "Sommerswerd", "Ticket", "Seal", "Shield", "OrnateKey",
    "GlowingCrystal", "Diamond", "BlueDisc", "BlueTriangle", "Effigy",
    "Bracelet", "Firesphere", "SilverHelm", "Waistcoat"]
B6_SPECIALS_212 = [
    ("b6_has_cess == 1", "b6_has_cess = 0", "Cess"),
    ("b6_has_rubyring == 1", "b6_has_rubyring = 0", "Ruby Ring"),
    ("b6_has_silverbrooch == 1", "b6_has_silverbrooch = 0", "Silver Brooch"),
    ("b6_has_small_key == 1", "b6_has_small_key = 0", "Small Silver Key"),
    ("b6_has_whistle == 1", "b6_has_whistle = 0", "Brass Whistle"),
    ("b6_has_varetta_map == 1", "b6_has_varetta_map = 0", "Map of Varetta"),
    ("b6_has_silverbow == 1", "b6_has_silverbow = 0", "Silver Bow"),
]

def _build_212_picker():
    # Two-step erase-immediately picker (pick1 erases 1, pick2 erases 1 more).
    # Fuzz-safe: all gates are pack/special (not disc), extra_divs covers sect39.
    lines = []
    lines.append("// P3: horse payment picker (Silver auto + 20GC vs 2-Specials choice)")
    lines.append("{ b6_212_silver == 1:")
    lines.append("    ~ b6_has_silverbow = 0")
    lines.append("    ~ b6_212_silver = 0")
    lines.append('    **Gave Silver Bow for horse.**')
    lines.append("    -> sect39")
    lines.append("}")
    lines.append("+ {gold >= 20} [Pay 20 Gold Crowns] **Pay 20 Gold Crowns.** ->")
    lines.append("    ~ add_gold(0 - 20)")
    lines.append('    **Paid 20GC for horse. Pouch: {gold}.**')
    lines.append("    -> sect39")
    lines.append("+ {b6_count_specials() >= 2} [Pay 2 Special Items] **Pay 2 Special Items.** -> s212pick1")
    lines.append("- (s212pick1)")
    lines.append("// P3: pick first Special to give (1/2)")
    for sp in TOOLKIT_SPECIALS_212:
        lines.append(f"+ {{special ? {sp}}} [Give {sp} (1/2)] **Give {sp} (1/2).** ->")
        lines.append(f"    ~ special -= {sp}")
        lines.append(f'    **Gave {sp} (1/2).**')
        lines.append("    -> s212pick2")
    for cond, erase, label in B6_SPECIALS_212:
        lines.append(f"+ {{{cond}}} [Give {label} (1/2)] **Give {label} (1/2).** ->")
        lines.append(f"    ~ {erase}")
        lines.append(f'    **Gave {label} (1/2).**')
        lines.append("    -> s212pick2")
    lines.append("- (s212pick2)")
    lines.append("// P3: pick second Special to give (2/2)")
    for sp in TOOLKIT_SPECIALS_212:
        lines.append(f"+ {{special ? {sp}}} [Give {sp} (2/2)] **Give {sp} (2/2).** ->")
        lines.append(f"    ~ special -= {sp}")
        lines.append(f'    **Gave {sp} (2/2).**')
        lines.append("    -> sect39")
    for cond, erase, label in B6_SPECIALS_212:
        lines.append(f"+ {{{cond}}} [Give {label} (2/2)] **Give {label} (2/2).** ->")
        lines.append(f"    ~ {erase}")
        lines.append(f'    **Gave {label} (2/2).**')
        lines.append("    -> sect39")
    return "\n".join(lines) + "\n"

PICKER_212 = _build_212_picker()

PATCHES = {
    78: [("str",
          '// P2: threshold-11 approx END19 (30-11) win->180 (accurate early-stop P3; P8: keep P1 marker)\n-> combat("Roark", 24, 19, 0, 0, 0) ->',
          '// P2: threshold-11 approx END19 (30-11) win->180 (accurate early-stop P3; P8: keep P1 marker)\n'
          'If you reduce Roarks ENDURANCE to 11 points or less, do not continue the combat.\n'
          '// P3: threshold-11 early-stop (win when foe<=11) win->180; P11 prose\n'
          '-> combat_threshold("Roark", 24, 30, 0, 0, 0, 11) ->')],
    344: [("str",
          '// P2: threshold-25 approx END25 (50-25) win->310 (accurate early-stop P3; P8: keep P1 marker)\n~ b6_psi_immune = 1\n-> combat("Dakomyd", 25, 25, 0, 0, 1) ->',
          '// P2: threshold-25 approx END25 (50-25) win->310 (accurate early-stop P3; P8: keep P1 marker)\n'
          'If you reduce its ENDURANCE to 25 or less, do not continue combat.\n'
          '// P3: threshold-25 early-stop (win when foe<=25) win->310; P11 prose\n'
          '~ b6_psi_immune = 1\n'
          '-> combat_threshold("Dakomyd", 25, 50, 0, 0, 1, 25) ->')],
    92: [("str",
          '// P2: pirate capped3 (ev pre-choice + win_branch 3: <=3->77 slow->215; P8: keep P1 marker)\n'
          '+ [Evade combat at any time] **Evade combat at any time.** -> sect286\n'
          '+ [Stand and fight] **Stand and fight.** ->\n'
          '    -> combat_win_branch("Deldenian River Pirate", 17, 23, 0, 3) ->\n'
          '    ~ end_section_healing(1)\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '    {\n'
          '    - combat_result == "dead":\n'
          '        -> game_over\n'
          '    - combat_result == "win":\n'
          '        { b6_win_rounds <= 3:\n'
          '            -> sect77\n'
          '        - else:\n'
          '            -> sect215\n'
          '        }\n'
          '    }\n'
          '    -> sect77',
          '// P2: pirate capped3 (ev pre-choice + win_branch 3: <=3->77 slow->215; P8: keep P1 marker)\n'
          '// P3: win_branch_evade mid-evade (pre-choice kept for 0-round evade, mid-evade ->286, win<=3->77 slow->215) + Alether pre + heal-post win-only\n'
          '+ [Evade combat at any time] **Evade combat at any time.** -> sect286\n'
          '+ [Stand and fight] **Stand and fight.** ->\n'
          '    // P3: offer Alether pre-combat\n'
          '    -> offer_b6_alether ->\n'
          '    -> combat_win_branch_evade("Deldenian River Pirate", 17, 23, 0, 3, 1, 0) ->\n'
          '    ~ end_section_healing(1)\n'
          '    // P3: offer healing+laumspur+rendalim+taunor post-combat (win-only)\n'
          '    {combat_result == "win" and lw_dead == 0:\n'
          '    -> offer_healing_potion ->\n'
          '    -> offer_laumspur_potion ->\n'
          '    -> offer_b6_rendalim ->\n'
          '    -> offer_b6_taunor_drink ->\n'
          '    }\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '    {\n'
          '    - combat_result == "dead":\n'
          '        -> game_over\n'
          '    - combat_result == "evaded":\n'
          '        -> sect286\n'
          '    - combat_result == "win":\n'
          '        { b6_win_rounds <= 3:\n'
          '            -> sect77\n'
          '        - else:\n'
          '            -> sect215\n'
          '        }\n'
          '    }\n'
          '    -> sect77')],
    212: [("str",
          '// P2: horse payment (Silver-Bow vs 20GC vs 2 Specials deferred passthrough)\n'
          '{ b6_212_silver == 1:\n'
          '    ~ b6_has_silverbow = 0\n'
          '    ~ b6_212_silver = 0\n'
          '    **Gave Silver Bow for horse.**\n'
          '    -> sect39\n'
          '}\n'
          '{ gold >= 20:\n'
          '    ~ add_gold(0 - 20)\n'
          '    **Paid 20GC for horse. Pouch: {gold}.**\n'
          '    -> sect39\n'
          '}\n'
          '**Kept bargain (specials-payment deferred).**\n'
          '-> sect39',
          None)],  # placeholder, replaced below with PICKER_212
    146: [("str",
          '// P2: meal (Hunt free, else Meal or -3)\n'
          '~ temp ate146 = 0\n'
          '{ b6_has_disc(Huntmastery):\n'
          '    ~ ate146 = 2\n'
          '}\n'
          '{ ate146 == 0 and meals > 0:\n'
          '    ~ meals = meals - 1\n'
          '    ~ ate146 = 1\n'
          '}\n'
          '{ ate146 == 0:\n'
          '    ~ lw_end = lw_end - 3\n'
          '    ~ check_death()\n'
          '}\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '**Meal check done.**',
          '// P2: meal (Hunt free, else Meal or -3)\n'
          '// P3: meal via b6_require_meal (Hunt first, unconditional wild) + feedback\n'
          '~ temp ate146 = b6_require_meal(1)\n'
          '{ ate146 == 2:\n'
          '    **Huntmastery sustains you (no Meal needed).**\n'
          '}\n'
          '{ ate146 == 1:\n'
          '    **Ate 1 Meal. Meals: {meals}.**\n'
          '}\n'
          '{ ate146 == 0:\n'
          '    **No Meal: -3 END.**\n'
          '}\n'
          '~ check_death()\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}')],
    191: [("str",
          '// P2: meal (Hunt free, else Meal or -3)\n'
          '~ temp ate191 = 0\n'
          '{ b6_has_disc(Huntmastery):\n'
          '    ~ ate191 = 2\n'
          '}\n'
          '{ ate191 == 0 and meals > 0:\n'
          '    ~ meals = meals - 1\n'
          '    ~ ate191 = 1\n'
          '}\n'
          '{ ate191 == 0:\n'
          '    ~ lw_end = lw_end - 3\n'
          '    ~ check_death()\n'
          '}\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '**Meal check done.**',
          '// P2: meal (Hunt free, else Meal or -3)\n'
          '// P3: meal via b6_require_meal (Hunt first, unconditional wild) + feedback\n'
          '~ temp ate191 = b6_require_meal(1)\n'
          '{ ate191 == 2:\n'
          '    **Huntmastery sustains you (no Meal needed).**\n'
          '}\n'
          '{ ate191 == 1:\n'
          '    **Ate 1 Meal. Meals: {meals}.**\n'
          '}\n'
          '{ ate191 == 0:\n'
          '    **No Meal: -3 END.**\n'
          '}\n'
          '~ check_death()\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}')],
    144: [("str",
          '// P2: theft lose 1 Backpack item/Meal (P11 empty-guard; B6-aware via P3)\n'
          '~ temp lost144 = remove_one_pack_item()',
          '// P2: theft lose 1 Backpack item/Meal (P11 empty-guard; B6-aware via P3)\n'
          '// P3: B6-aware loss (toolkit + Wine/Mirror/Maps/Taunor/Rendalim/Alether)\n'
          '~ temp lost144 = b6_remove_one_pack_item()')],
    166: [("str",
          '// P2: fall lose 2 Backpack items/Meals (P11 empty-guard; B6-aware via P3)\n'
          '~ temp lost166 = 0\n'
          '~ temp r1 = remove_one_pack_item()',
          '// P2: fall lose 2 Backpack items/Meals (P11 empty-guard; B6-aware via P3)\n'
          '// P3: B6-aware loss (toolkit + Wine/Mirror/Maps/Taunor/Rendalim/Alether)\n'
          '~ temp lost166 = 0\n'
          '~ temp r1 = b6_remove_one_pack_item()'),
          ("str",
          '~ temp r2 = remove_one_pack_item()',
          '~ temp r2 = b6_remove_one_pack_item()')],
    17: [("str",
          '+ {gold < 2 and (LIST_COUNT(pack) > 0 or LIST_COUNT(weapons) > 0)} [Barter item for dormitory] **Barter item for dormitory** ->\n'
          '    ~ remove_one_backpack_item_or_meal()',
          '// P3: B6-aware barter (pack VARs included; P9: Meal qualifies per footnote; P11: Bow counts)\n'
          '+ {gold < 2 and (pack_used() > 0 or LIST_COUNT(weapons) > 0 or b6_has_bow == 1)} [Barter item for dormitory] **Barter item for dormitory** ->\n'
          '    ~ b6_remove_one_backpack_item_or_meal()'),
         ("str",
          '+ {gold < 2 and LIST_COUNT(pack) == 0 and LIST_COUNT(weapons) == 0} [Beg for shelter] **Beg for shelter.** -> sect144',
          '+ {gold < 2 and pack_used() == 0 and LIST_COUNT(weapons) == 0 and b6_has_bow == 0} [Beg for shelter] **Beg for shelter.** -> sect144')],
    307: [("str",
          '// P2: bread 2GC=1 Meal any number + eat or -3 (city, no Hunt; P10: pack gate, no gold waste)',
          '// P2: bread 2GC=1 Meal any number + eat or -3 (city, no Hunt; P10: pack gate, no gold waste)\n'
          '// P3: starve feedback (city, Hunt barred per source)'),
         ("str",
          '~ lw_end = lw_end - 3\n'
          '~ check_death()\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect279',
          '~ lw_end = lw_end - 3\n'
          '**No Meal: -3 END.**\n'
          '~ check_death()\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect279')],
    253: [
          ("str",
          '{ ate253 == 0 and gold >= 1:\n'
          '    ~ add_gold(0 - 1)\n'
          '    ~ ate253 = 2\n'
          '    **Bought 1 Meal (1GC). Pouch: {gold}.**\n'
          '}\n'
          '{ ate253 == 0:\n'
          '    ~ lw_end = lw_end - 3\n'
          '    ~ check_death()\n'
          '}\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '// P2: meal auto (Backpack>buy1GC>starve-3, no Hunt) + lodging 3GC gated (54 broke-only P9)',
          '// P3: meal Buy-vs-Starve choice (P11, was forced buy; starve-to-save-lodging 35)\n'
          '{ ate253 == 1:\n'
          '    -> s253meal_done\n'
          '}\n'
          '- (s253meal_choice)\n'
          '+ {gold >= 1} [Buy 1 Meal (1GC)] **Buy 1 Meal (1GC)** ->\n'
          '    ~ add_gold(0 - 1)\n'
          '    **Bought 1 Meal (1GC). Pouch: {gold}.**\n'
          '    -> s253meal_done\n'
          '+ [Starve (-3 END)] **Starve (-3 END)** ->\n'
          '    ~ lw_end = lw_end - 3\n'
          '    **No Meal: -3 END.**\n'
          '    ~ check_death()\n'
          '    { lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '    -> s253meal_done\n'
          '- (s253meal_done)\n'
          '{ lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '// P2: meal auto (Backpack>buy1GC>starve-3, no Hunt) + lodging 3GC gated (54 broke-only P9)\n'
          '// P3: starve feedback (city inn, Hunt barred per source)')],
}

# Fix 212 placeholder (PICKER_212 built above)
PATCHES[212] = [("str",
          '// P2: horse payment (Silver-Bow vs 20GC vs 2 Specials deferred passthrough)\n'
          '{ b6_212_silver == 1:\n'
          '    ~ b6_has_silverbow = 0\n'
          '    ~ b6_212_silver = 0\n'
          '    **Gave Silver Bow for horse.**\n'
          '    -> sect39\n'
          '}\n'
          '{ gold >= 20:\n'
          '    ~ add_gold(0 - 20)\n'
          '    **Paid 20GC for horse. Pouch: {gold}.**\n'
          '    -> sect39\n'
          '}\n'
          '**Kept bargain (specials-payment deferred).**\n'
          '-> sect39',
          '// P2: horse payment (Silver-Bow vs 20GC vs 2 Specials deferred passthrough)\n' + PICKER_212.rstrip("\n"))]

# Silent-boring RNT (Dec 4): 340 boring silent (no You-pick, roll + diverts only; Jakan break loud kept).
# Fix 340 quoting: P2 emits bare **You pick (guarded later by fix_bold_cond; P11 dead-duplicate removed)
# Our PATCHES[340] old mistakenly wrapped in double quotes; correct below.
PATCHES[340] = [("str",
          '// P1: 3-dice sum Bow+3 <=7->103 else->26 (boring silent)\n'
          '~ b6_use_arrow()\n'
          '~ b6_use_arrow()\n'
          '~ b6_use_arrow()\n'
          '~ temp roll1 = roll_rnt()\n'
          '~ temp roll2 = roll_rnt()\n'
          '~ temp roll3 = roll_rnt()\n'
          '~ temp roll = roll1 + roll2 + roll3\n'
          '~ roll = roll + b6_bow_bonus()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 7:\n'
          '    -> sect103\n'
          '- else:\n'
          '    -> sect26\n'
          '}',
          '// P1: 3-dice sum Bow+3 <=7->103 else->26 (boring silent)\n'
          '// P3: Jakan break-0 (any 0 breaks borrowed Jakan, fail to 103)\n'
          '~ b6_use_arrow()\n'
          '~ b6_use_arrow()\n'
          '~ b6_use_arrow()\n'
          '~ temp roll1 = roll_rnt()\n'
          '~ temp roll2 = roll_rnt()\n'
          '~ temp roll3 = roll_rnt()\n'
          '~ temp roll = roll1 + roll2 + roll3\n'
          '~ roll = roll + b6_bow_bonus()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{ b6_has_jakan == 1 and b6_jakan_broken == 0 and (roll1 == 0 or roll2 == 0 or roll3 == 0):\n'
          '    ~ b6_has_jakan = 0\n'
          '    ~ b6_jakan_broken = 1\n'
          '    ~ b6_borrowed_bow = 0\n'
          '    ~ b6_tourney_mod = 0\n'
          '    **Jakan broke!**\n'
          '    -> sect103\n'
          '}\n'
          '{roll <= 7:\n'
          '    -> sect103\n'
          '- else:\n'
          '    -> sect26\n'
          '}')]


def generic_pass(errors):
    """Run Curing tick + Alether + healing-post generic sweeps over all chunks."""
    gen_curing, gen_alether, gen_heal = [], [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        # Curing tick after every healing(0) (non-combat sections only)
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b6_curing_tick" not in k:
                # exactly 1x expected (322 heal0 each, no overlap)
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b6_curing_tick(0)", 1)
                gen_curing.append(sid)
        # Alether before every combat (all 8 verbs); 92 excluded (explicit indented)
        # sweep_offer_before_combat has no exclude param: temporarily stash 92
        stashed92 = None
        for sid, _s, _e in spans:
            if sid == 92:
                stashed92 = (sid, knots[sid])
                # replace with no-combat placeholder so sweep skips
                knots[sid] = knots[sid].replace("-> combat_", "-> COMBATSTASH_")
        gen_alether.extend(sweep_offer_before_combat(
            knots, spans, ALETHER_OFFER, ALETHER_MARKER, OFFER_VERBS_B6))
        if stashed92 is not None:
            sid92, orig92 = stashed92
            # restore 92 (explicit patch already has Alether; sweep must not have touched)
            # knots[92] currently has stashed placeholder; restore orig (which post-explicit has P3)
            # If explicit patch not yet applied (first run order: explicit before generic),
            # orig92 is already post-explicit (since explicit rewrites file before generic).
            # So just restore orig92.
            knots[sid92] = orig92
        # Healing-post win-only (all verbs, 92 excluded)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B6,
            exclude=HEAL_EXCLUDE, errors=errors, err_label="healing-post"))
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    print(f"p3: generic Alether knots={sorted(gen_alether)} count={len(gen_alether)}")
    print(f"p3: generic healing-post knots={sorted(gen_heal)} count={len(gen_heal)}")
    return gen_curing, gen_alether, gen_heal


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 06 first")
    if res is None:
        return 1
    patched, skipped = res
    # Rules requirements
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b6_curing_tick", "function b6_require_meal",
                 "=== offer_b6_alether ===", "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ===", "=== offer_b6_rendalim ===",
                 "=== offer_b6_taunor_drink ===", "function b6_remove_one_pack_item",
                 "=== combat_threshold(", "=== combat_win_branch_evade(",
                 "b6_alether_active = 0 // P3"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules patch first")
    # Generic sweeps
    gen_curing, gen_alether, gen_heal = generic_pass(errors)
    # Verifications (re-read after sweeps)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # 78/344 threshold verbs
    for sid, want in ((78, 'combat_threshold("Roark", 24, 30, 0, 0, 0, 11)'),
                      (344, 'combat_threshold("Dakomyd", 25, 50, 0, 0, 1, 25)')):
        if sid in tables and want not in tables[sid]:
            errors.append(f"sect{sid} threshold call missing ({want})")
    # 92 evade legs (pre-choice + mid-evade) + win_branch_evade + heal-post
    if 92 in tables:
        k92 = tables[92]
        if "combat_win_branch_evade(" not in k92:
            errors.append("sect92 win_branch_evade missing")
        if k92.count("-> sect286") < 2:
            errors.append("sect92 want 2 evade legs to 286 (pre + mid)")
        if 'combat_result == "evaded"' not in k92:
            errors.append("sect92 mid-evade leg missing")
        if "offer_b6_alether" not in k92:
            errors.append("sect92 Alether pre missing")
        if "offer_b6_rendalim" not in k92:
            errors.append("sect92 heal-post missing")
    # 340 break
    if 340 in tables:
        k340 = tables[340]
        if "b6_jakan_broken = 1" not in k340 or "Jakan broke" not in k340:
            errors.append("sect340 Jakan break-0 missing")
    # 212 picker
    if 212 in tables:
        k212 = tables[212]
        if "s212pick1" not in k212 or "s212pick2" not in k212:
            errors.append("sect212 picker stitches missing")
        if "b6_count_specials() >= 2" not in k212:
            errors.append("sect212 specials gate missing")
        if "specials-payment deferred" in k212:
            errors.append("sect212 deferred passthrough still present")
    # 146/191 Hunt meal
    for sid in (146, 191):
        if sid in tables and "b6_require_meal(1)" not in tables[sid]:
            errors.append(f"sect{sid} b6_require_meal missing")
    # Curing sample
    if 1 in tables and "b6_curing_tick(0)" not in tables[1]:
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Alether before combat (not before RNT): 26 TARGET has Alether before trap
    if 26 in tables:
        k26 = tables[26]
        if ALETHER_OFFER in k26:
            a_idx = k26.find(ALETHER_OFFER)
            c_idx = k26.find("-> combat_rnt_trap(")
            if not (a_idx < c_idx):
                errors.append("sect26 Alether misordered (want Alether->combat)")
        else:
            errors.append("sect26 Alether pre missing")
    # Healing-post win-only (no timeout in gate)
    if 78 in tables:
        k78 = tables[78]
        h_idx = k78.find("heal-post")
        if h_idx >= 0 and '"timeout"' in k78[h_idx:h_idx+600]:
            errors.append("sect78 heal gate includes timeout (want win-only)")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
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
