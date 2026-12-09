#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 11 draft (idempotent, stdlib only).

Clears all 89 TODO instances across 70 sids (mech-item54/mech-meal8/mech-gold5/1-link-other13/
nav-mech3/trailing3/evade-deferred3) + 2 Baylon extras + 3 Fireseed =75 keys: Magnakai declinable gates + rank
(Scion8) + item/bow/light gates, takes with Action Chart limits (2
weapons incl Bow, 8 backpack incl Meals/Senara, 50GC pouch, Special
pocket flags), meals Hunt/plain + Senara+3, positional-loss
simplification (73/179/338), END costs/restores kept or coded
(101/119/238/261), Backpack loss (198), Baylon-visited flag
(66/154/253->298 evade gate), split 58. Section numbers, stat numbers
and Ink code templates only. Match patterns avoid prose (Ink context +
diverts + TODOs).

Requires book11/rules.ink P2 extensions (pack multi-slot + b11 VARs +
meal/light/remove/stash/offers helpers) before inklecate. Bare **bold**;
fix_bold_cond guards later. No new roll_rnt knots (expects locked 29)
and no new combat calls (298 reuses combat with ev param).

Idempotent: knots with // P2: skipped (explicit); splits skip on
// P2: split long. Fails loudly (exit 1) if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK11 = HERE.parent
FULL = BOOK11 / "build" / "full"
CHUNKS = book_paths(BOOK11).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"


def _meal(note):
    return ("// P2: meal Hunt else 1 else Senara+3 else -3 (%s)\n" % note
            + "~ temp ate = b11_require_meal()\n"
            + "{ ate == 2:\n"
            + "    **Foraged with Huntmastery. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate == 1:\n"
            + "    **Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate == 3:\n"
            + "    **Ate Senara (+3 END). Left: {b11_senara_meals}.**\n"
            + "}\n"
            + "{ ate == 0:\n"
            + "    **No Meal: -3 END.**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _meal_plain(note):
    return ("// P2: meal plain 1 else Senara+3 else -3 no-Hunt (%s)\n" % note
            + "~ temp ate = b11_require_meal_plain()\n"
            + "{ ate == 1:\n"
            + "    **Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate == 3:\n"
            + "    **Ate Senara (+3 END). Left: {b11_senara_meals}.**\n"
            + "}\n"
            + "{ ate == 0:\n"
            + "    **No Meal: -3 END.**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _tl_pack(var, label):
    return ("+ { has_backpack == 1 and pack_used() < 8 and " + var + " == 0 } "
            + "[Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Backpack).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _tl_special(var, label):
    return ("+ { " + var + " == 0 } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Special).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _gate_extra(note, target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            "// P2: " + note + "\n+ {" + cond + "} \\1")


_CANON_SPECIAL = ["Map", "Crystal", "Medallion", "WhitePass", "RedPass",
                  "Ring", "Statuette", "Orb", "Cloak", "Pendant", "Helmet",
                  "Chainmail", "MagicSpear", "Ticket", "Seal", "Shield",
                  "OrnateKey", "GlowingCrystal", "Diamond", "BlueDisc",
                  "BlueTriangle", "Effigy", "Bracelet", "Firesphere",
                  "SilverHelm", "Waistcoat", "Sommerswerd"]
_B11_SPECIAL = [("b11_has_ironheart", "Ironheart Broadsword"),
                ("b11_has_charm", "Ookor Charm"),
                ("b11_has_rod", "Silver Rod"),
                ("b11_has_seal", "Obsidian Seal"),
                ("b11_has_quiver", "Quiver"),
                ("b11_has_psychic_ring", "Psychic Ring"),
                ("b11_has_grey_ring", "Grey Crystal Ring")]


def _special_loss_stepper():
    out = []
    for s in _CANON_SPECIAL:
        out.append("+ { special ? " + s + " } [Lose " + s + ".] **Lose " + s + ".**\n"
                   + "    ~ special -= " + s + "\n"
                   + "    **Lost " + s + " (Special).**\n")
    for var, label in _B11_SPECIAL:
        out.append("+ { " + var + " == 1 } [Lose " + label + ".] **Lose " + label + ".**\n"
                   + "    ~ " + var + " = 0\n"
                   + "    **Lost " + label + " (Special).**\n")
    out.append("+ { b11_fireseeds > 0 } [Lose Fireseed.] **Lose Fireseed.**\n"
               + "    ~ b11_fireseeds = b11_fireseeds - 1\n"
               + "    **Lost Fireseed (Special). Left: {b11_fireseeds}.**\n")
    out.append("+ { losable338 == 0"
               + "".join(" and " + v + " == 0" for v, _ in _B11_SPECIAL)
               + " and b11_fireseeds == 0"
               + " } [No Special Item.] **No Special Item.**\n"
               + "    **No Special Item to lose.**\n"
               + "-\n")
    return "".join(out)


PATCHES = {
    1: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (RNT cost kept, single ->20 kept)\n")],
    5: [("str",
          "// TODO(mech-item)\n",
          "// P2: take up to 3 Meals optional room-gated (RNT kept) + R3 optional\n+ { has_backpack == 1 and pack_used() < 8 } [Take 3 Meals.] **Take 3 Meals.**\n    ~ temp got5 = add_meals_partial(3)\n    { got5 > 0:\n        **Took {got5} Meals. Meals: {meals}.**\n    }\n    { got5 == 0:\n        **No room for Meals. Pack full or no Backpack.**\n    }\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n")],
    7: [("str",
          "// TODO(mech-item)\n",
          "// P2: Ironheart Broadsword take (Special pocket, single ->251 kept)\n"
          + _tl_special("b11_has_ironheart", "Ironheart Broadsword"))],
    18: [("str",
          "// TODO(mech-item)\n",
          "// P2: Ookor Charm take (Special pocket, single ->117 kept)\n"
          + _tl_special("b11_has_charm", "Ookor Charm"))],
    28: [("str",
          "// TODO(mech-item)\n",
          "// P2: Curing gate 129 (180 open, declinable)\n"),
        _gate(129, "b11_has_disc(Curing)")],
    35: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->222 kept"))],
    36: [("str",
          "// TODO(mech-item)\n",
          "// P2: Khetu Spores take (Backpack 1 slot, single ->247 kept)\n"
          + _tl_pack("b11_has_khetu", "Khetu Spores"))],
    50: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (170/340/219 kept)\n")],
    53: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (herbs FP, 28/115 kept)\n")],
    58: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (crystal FP, single ->250 kept)\n")],
    66: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: no txn in-sid (gold-blade FP, flask lives in 261; 261/323 kept) + Baylon-visited set\n~ b11_baylon_visited = 1\n")],
    73: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: halve Meals + lose 2 Backpack (positional 2nd/4th order-simplified, ->138 kept)\n~ meals = INT(meals / 2)\n~ b11_senara_meals = INT(b11_senara_meals / 2)\n**Lost half Meals. Meals: {meals}. Senara: {b11_senara_meals}.**\n~ temp r73a = b11_remove_one_pack_item()\n~ temp r73b = b11_remove_one_pack_item()\n~ temp lost73 = r73a + r73b\n**Lost {lost73} Backpack Items. Pack: {pack}. Meals: {meals}.**\n")],
    74: [("str",
          "// TODO(mech-meal)\n// TODO(mech-item)\n",
          "// P2: Haina take + meal plain no-Hunt (single ->117 kept)\n"
          + _tl_pack("b11_has_haina", "Haina")
          + _meal_plain("single ->117 kept"))],
    80: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: no txn in-sid (gold-tube FP, takes live in 267; 267/121 kept)\n")],
    87: [("str",
          "// TODO(mech-item)\n",
          "// P2: lose Obsidian Seal if held (single ->207 kept)\n{ b11_has_seal == 1:\n    ~ b11_has_seal = 0\n    **Lost Obsidian Seal (Special).**\n}\n{ b11_has_seal == 0:\n    **No Obsidian Seal to lose.**\n}\n")],
    98: [("str",
          "// TODO(mech-item)\n",
          "// P2: terminal no txn (weapon-take FP, -> game_over kept)\n")],
    101: [("str",
          "// TODO(mech-gold)\n// TODO(1-link-other)\n",
          "// P2: restore END full (gold-glimmer FP, single ->90 kept)\n~ lw_end = lw_end_max\n**Restored END to full. (END: {lw_end})**\n")],
    105: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn (arrow consumed in 322, Bow-drop flavor for hand combat, combat kept)\n")],
    114: [("str",
          "// TODO(mech-item)\n",
          "// P2: Divination/Pathsmanship gate 150 (63 open, declinable)\n"),
        _gate(150, "b11_has_disc(Divination) or b11_has_disc(Pathsmanship)")],
    119: [("str",
          "// TODO(mech-item)\n",
          "// P2: +3 END + take 0/1 Senara meal +3EP optional (single ->139 kept) + R2 optional\n~ lw_end = lw_end + 3\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n**Restored 3 END. (END: {lw_end})**\n+ { has_backpack == 1 and pack_used() < 8 } [Take 1 Senara Meal.] **Take 1 Senara Meal.**\n    ~ temp got119 = b11_add_senara(1)\n    { got119 == 1:\n        **Took 1 Senara Meal (+3EP). Senara: {b11_senara_meals}.**\n    }\n    { got119 == 0:\n        **No room for Senara Meal. Pack full or no Backpack.**\n    }\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n")],
    120: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn beyond P1 pre-5 (ring FP enemy Power Ring, combat kept)\n")],
    121: [("str",
          "// TODO(mech-item)\n",
          "// P2: Khetu Spores take (Backpack 1 slot, single ->185 kept)\n"
          + _tl_pack("b11_has_khetu", "Khetu Spores"))],
    123: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (rope-ladder FP, single ->237 kept)\n")],
    126: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 61 incl Firesphere (313/236 open, declinable)\n"),
        _gate(61, "b11_has_light() == 1")],
    129: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: take Senara fill free slots +3EP each optional (100-meal source, ->115 kept) + R2 optional\n+ { has_backpack == 1 and pack_used() < 8 } [Take Senara Meals.] **Take Senara Meals.**\n    ~ temp got129 = b11_add_senara(8)\n    { got129 > 0:\n        **Took {got129} Senara Meals (+3EP). Senara: {b11_senara_meals}.**\n    }\n    { got129 == 0:\n        **No room for Senara Meals. Pack full or no Backpack.**\n    }\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n")],
    134: [("str",
          "// TODO(mech-item)\n// TODO(nav-mech)\n",
          "// P2: Rope gate 198 (43 open, declinable)\n"),
        _gate(198, "pack ? Rope")],
    138: [("str",
          "// TODO(mech-meal)\n// TODO(mech-item)\n",
          _meal("map-check FP, RNT kept"))],
    141: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Bow gate 284 (257/60 open, free elect)\n"),
        _gate(284, "b11_bow_held() == 1")],
    143: [("str",
          "// TODO(mech-meal)\n// TODO(mech-item)\n",
          _meal_plain("Backpack-word FP, single ->117 kept"))],
    144: [("str",
          "// TODO(mech-item)\n",
          "// P2: return Ironheart Broadsword if held (single ->173 kept)\n{ b11_has_ironheart == 1:\n    ~ b11_has_ironheart = 0\n    **Returned Ironheart Broadsword (Special).**\n}\n{ b11_has_ironheart == 0:\n    **No Ironheart Broadsword to return.**\n}\n")],
    146: [("str",
          "// TODO(mech-item)\n",
          "// P2: Baylons Bough Fungi take (Backpack 1 slot, -4 kept, ->82 kept)\n"
          + _tl_pack("b11_has_fungi", "Baylons Bough Fungi"))],
    169: [("str",
          "// TODO(trailing)\n// TODO(1-link-other)\n",
          "// P2: -10 kept as coded (survival link ->25 kept)\n")],
    170: [("str",
          "// TODO(mech-meal)\n",
          "// P2: Curing gate 78 (119/231 open, declinable; meal deferred to 119/231, no txn in-sid)\n"),
        _gate(78, "b11_has_disc(Curing)")],
    177: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Silver Rod take (Special pocket, ->334 kept)\n"
          + _tl_special("b11_has_rod", "Silver Rod"))],
    179: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: lose 3 Backpack (positional 3rd/4th/5th order-simplified, ->138 kept)\n~ temp r179a = b11_remove_one_pack_item()\n~ temp r179b = b11_remove_one_pack_item()\n~ temp r179c = b11_remove_one_pack_item()\n~ temp lost179 = r179a + r179b + r179c\n**Lost {lost179} Backpack Items. Pack: {pack}. Meals: {meals}.**\n")],
    180: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (herbs FP, single ->115 kept)\n")],
    182: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (273/176/10 kept)\n")],
    183: [("str",
          "// TODO(mech-item)\n",
          "// P2: Divination gate 235 (292 open, declinable)\n"),
        _gate(235, "b11_has_disc(Divination)")],
    198: [("str",
          "// TODO(mech-item)\n",
          "// P2: lose Backpack + contents incl Meals/Senara/B11 pack VARs until replaced (RNT kept)\n// R1: also clear toolkit laumspur/healing/red (Vet No-Pack parity)\n~ has_backpack = 0\n~ pack = ()\n~ meals = 0\n~ b11_senara_meals = 0\n~ b11_has_khetu = 0\n~ b11_has_haina = 0\n~ b11_has_fungi = 0\n~ b11_has_conch = 0\n~ b11_has_lantern = 0\n~ b11_flask_doses = 0\n~ laumspur_potion = 0\n~ healing_potion = 0\n~ laumspur = 0\n~ red_laumspur = 0\n**Lost Backpack and contents. Pack empty.**\n")],
    200: [("str",
          "// TODO(mech-item)\n",
          "// P2: Bow gate 32 (274/136 open, declinable)\n"),
        _gate(32, "b11_bow_held() == 1")],
    203: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes Spear/Sword/Axe + 3 Meals optional + Conch Shell (->153 kept) + R3 optional\n-> b11_offer_weapon(Spear) ->\n-> b11_offer_weapon(Sword) ->\n-> b11_offer_weapon(Axe) ->\n+ { has_backpack == 1 and pack_used() < 8 } [Take 3 Meals.] **Take 3 Meals.**\n    ~ temp got203 = add_meals_partial(3)\n    { got203 > 0:\n        **Took {got203} Meals. Meals: {meals}.**\n    }\n    { got203 == 0:\n        **No room for Meals. Pack full or no Backpack.**\n    }\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n"
          + _tl_pack("b11_has_conch", "Conch Shell"))],
    210: [("str",
          "// TODO(mech-item)\n",
          "// P2: Obsidian Seal take forced (Special pocket, single ->211 kept) + R2 forced (raw Take+discard, no Leave)\n"
          + "~ temp had210 = b11_has_seal\n{ had210 == 0:\n    ~ b11_has_seal = 1\n    **Took Obsidian Seal (Special).**\n}\n{ had210 == 1:\n    **Already have Obsidian Seal (Special).**\n}\n")],
    216: [("str",
          "// TODO(trailing)\n// TODO(1-link-other)\n",
          "// P2: -10 kept as coded (survival link ->25 kept)\n")],
    231: [("str",
          "// TODO(mech-item)\n",
          _meal_plain("170 branch, then Sword take")
          + "-> b11_offer_weapon(Sword) ->\n")],
    233: [("str",
          "// TODO(mech-item)\n",
          "// P2: Map take (Special, single ->238 kept)\n-> take_special(Map) ->\n")],
    238: [("str",
          "// TODO(1-link-other)\n",
          "// P2: restore END full (rest, single ->210 kept)\n~ lw_end = lw_end_max\n**Restored END to full. (END: {lw_end})**\n")],
    244: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn (Rope retained for +1, RNT kept)\n")],
    245: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->264 kept"))],
    246: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Divination/Huntmastery/Pathsmanship gate 213 (298/55 open, declinable)\n"),
        ("regex",
          r"\+ \[[^\n]*?-> sect213\n",
          "// R1: triple label Divination+Hunt+Path (gate already triple)\n+ {b11_has_disc(Divination) or b11_has_disc(Huntmastery) or b11_has_disc(Pathsmanship)} [Divination, Huntmastery, or Pathsmanship.] **Divination, Huntmastery, or Pathsmanship.** -> sect213\n")],
    250: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (map FP, 288/345 kept)\n")],
    253: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (154/66/27 kept) + Baylon-visited set\n~ b11_baylon_visited = 1\n")],
    254: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->114 kept)\n")],
    260: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 177 incl Firesphere (334 open, declinable)\n"),
        _gate(177, "b11_has_light() == 1")],
    261: [("str",
          "// TODO(mech-item)\n",
          "// P2: +4 END drunk + Silver Flask 2 doses take (Backpack 1 slot, ->323 kept)\n~ lw_end = lw_end + 4\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n**Restored 4 END. (END: {lw_end})**\n+ { has_backpack == 1 and pack_used() < 8 and b11_flask_doses == 0 } [Take Silver Flask.] **Take Silver Flask.**\n    ~ b11_flask_doses = 2\n    **Took Silver Flask 2 doses (Backpack).**\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n")],
    264: [("str",
          "// TODO(mech-gold)\n",
          "// P2: Pathsmanship+Scion gate 305 (gold-skin FP, 132 open, declinable)\n"),
        _gate(305, "b11_has_disc(Pathsmanship) and b11_is_scion() == 1")],
    267: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes Sword/Spear/Mace/Dagger/Quarterstaff + Bow + Quiver/6Arrows + Backpack (Short Sword dup Sword, ->285 kept)\n-> b11_offer_weapon(Sword) ->\n-> b11_offer_weapon(Spear) ->\n-> b11_offer_weapon(Mace) ->\n-> b11_offer_weapon(Dagger) ->\n-> b11_offer_weapon(Quarterstaff) ->\n-> b11_offer_bow ->\n+ { b11_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n    ~ b11_has_quiver = 1\n    **Took Quiver (Special).**\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n+ { b11_has_quiver == 1 } [Take 6 Arrows.] **Take 6 Arrows.**\n    ~ temp sp267 = 6 - b11_arrows\n    { sp267 < 0:\n        ~ sp267 = 0\n    }\n    { sp267 > 6:\n        ~ sp267 = 6\n    }\n    ~ b11_arrows = b11_arrows + sp267\n    **Took {sp267} Arrows. Arrows: {b11_arrows}.**\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n+ { has_backpack == 0 } [Take Backpack.] **Take Backpack.**\n    ~ has_backpack = 1\n    **Took Backpack.**\n+ [Leave it.] **Leave it.**\n    **Left it.**\n-\n")],
    268: [("str",
          "// TODO(mech-item)\n",
          "// P2: Psi-screen gate 174 (102 open, declinable)\n"),
        _gate(174, "b11_has_disc(PsiScreen)")],
    270: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn beyond P1 mind mods (rings/shield/sword FP, combat kept)\n")],
    276: [("str",
          "// TODO(mech-meal)\n// TODO(mech-item)\n",
          _meal("map-check FP, RNT kept"))],
    277: [("str",
          "// TODO(mech-item)\n",
          "// P2: consume Laumspur if held for cure + Khetu Spores take (Backpack, ->247 kept)\n// R1: decrement + pack-= only when 0 (mirror drink_laumspur, single-dose safe)\n{ laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    { laumspur_potion == 0:\n        ~ pack -= LaumspurPotion\n    }\n    **Used Laumspur Potion to cure.**\n}\n"
          + _tl_pack("b11_has_khetu", "Khetu Spores"))],
    282: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (273/176/10 kept)\n")],
    283: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free elect 135/343 (no rounds/RNT, both open)\n")],
    306: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (enemy sword-drop FP, single ->237 kept)\n")],
    310: [("str",
          "// TODO(1-link-other)\n",
          "// P2: -7 kept as coded (survival link ->329 kept)\n")],
    314: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (crystal FP, single ->80 kept)\n")],
    317: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: no txn in-sid (gold-inlay FP, single ->93 kept)\n")],
    334: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->112 kept"))],
    337: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->86 kept)\n")],
    338: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: lose 1 Special player-choice Sommerswerd-losable + lose 2 Backpack 1st/3rd order-simplified (->138 kept) + R2 Somm losable + R3 Fireseed losable (raw no exempt list)\n~ temp losable338 = LIST_COUNT(special)\n"
          + _special_loss_stepper()
          + "~ temp r338a = b11_remove_one_pack_item()\n~ temp r338b = b11_remove_one_pack_item()\n~ temp lost338 = r338a + r338b\n**Lost {lost338} Backpack Items. Pack: {pack}. Meals: {meals}.**\n")],
    344: [("str",
          "// TODO(trailing)\n// TODO(1-link-other)\n",
          "// P2: -10 kept as coded (survival link ->25 kept)\n")],
    154: [("str",
          "-> sect27",
          "// P2: Baylon-visited set (single ->27 kept)\n~ b11_baylon_visited = 1\n-> sect27")],
    298: [("str",
          '-> combat("Octagtah", 12, 43, 1, 0, 0) ->',
          "// P2: Baylon-visited gates evade (ev->166 if not visited, else no-evade)\n~ temp ev298 = 1\n{ b11_baylon_visited == 1:\n    ~ ev298 = 0\n}\n-> combat(\"Octagtah\", 12, 43, ev298, 0, 0) ->")],
    2: [("str",
          "-> sect34",
          "// P2: consume 1 Fireseed (272/331 throw, 0-safe)\n// R1: Vet-carry only, no New kit, no in-book take\n~ b11_fireseeds = b11_fireseeds - 1\n{ b11_fireseeds < 0:\n    ~ b11_fireseeds = 0\n}\n**Lost Fireseed. Left: {b11_fireseeds}.**\n-> sect34")],
    272: [("str",
          "+ [Throw it.] **Throw it.** -> sect2",
          "// P2: Fireseed gate 2 (103/298 open, declinable)\n// R1: possession-gated Throw a Fireseed\n+ {b11_has_fireseed() == 1} [Throw a Fireseed.] **Throw a Fireseed.** -> sect2")],
    331: [("str",
          "+ [Throw it.] **Throw it.** -> sect2",
          "// P2: Fireseed gate 2 (298/187 open, declinable)\n// R1: possession-gated Throw a Fireseed\n+ {b11_has_fireseed() == 1} [Throw a Fireseed.] **Throw a Fireseed.** -> sect2")],
}


def split_pass(errors):
    """Continue-split 58 (4/8 cuts, 11 prose blocks -> 3 pages)."""
    targets = {58: (4, 8)}
    patched, skipped = [], []

    def is_code(stripped):
        if not stripped:
            return True
        return stripped.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "==="))

    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, cuts in targets.items():
            if sid not in knots:
                continue
            knot = knots[sid]
            if SPLIT_MARKER in knot:
                skipped.append(sid)
                continue
            lines = knot.splitlines(keepends=True)
            heal_idx = None
            for i, ln in enumerate(lines):
                if ln.strip() == "~ end_section_healing(0)":
                    heal_idx = i
                    break
            if heal_idx is None:
                errors.append(f"sect{sid} missing healing anchor for split")
                continue
            prose_idxs = []
            for i in range(heal_idx + 1, len(lines)):
                if not is_code(lines[i].strip()):
                    prose_idxs.append(i)
            if len(prose_idxs) < max(cuts):
                errors.append(f"sect{sid} missing prose for split (want {max(cuts)})")
                continue
            for n, cut in enumerate(sorted(cuts, reverse=True)):
                cont = f"cont{sid}{n}"
                insert = (f"{SPLIT_MARKER} (Continue paging, 0 sect diverts)\n"
                          f"+ [Continue.] **Continue.**<br> -> {cont}\n"
                          f"- ({cont})\n")
                lines.insert(prose_idxs[cut - 1] + 1, insert)
            new_knot = "".join(lines)
            if sid == 58 and "-> sect250" not in new_knot:
                errors.append("sect58 split broke divert 250")
                continue
            knots[sid] = new_knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    return patched, skipped


def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 11 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(patches, set(patched) | set(skipped), errors)
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in ((28, "b11_has_disc(Curing)"), (114, "b11_has_disc(Divination)"),
                        (134, "pack ? Rope"), (126, "b11_has_light"),
                        (260, "b11_has_light"), (141, "b11_bow_held"),
                        (200, "b11_bow_held"), (246, "b11_has_disc(Divination)"),
                        (264, "b11_is_scion"), (268, "b11_has_disc(PsiScreen)"),
                        (183, "b11_has_disc(Divination)"), (170, "b11_has_disc(Curing)"),
                        (35, "b11_require_meal"), (74, "b11_require_meal_plain"),
                        (143, "b11_require_meal_plain"), (138, "b11_require_meal"),
                        (245, "b11_require_meal"), (276, "b11_require_meal"),
                        (334, "b11_require_meal"), (231, "b11_require_meal_plain"),
                        (5, "Take 3 Meals."), (203, "b11_offer_weapon"),
                        (267, "b11_offer_bow"), (267, "b11_arrows"),
                        (7, "b11_has_ironheart"), (144, "b11_has_ironheart = 0"),
                        (18, "b11_has_charm"), (177, "b11_has_rod"),
                        (210, "b11_has_seal"), (87, "b11_has_seal = 0"),
                        (36, "b11_has_khetu"), (146, "b11_has_fungi"),
                        (74, "b11_has_haina"), (203, "b11_has_conch"),
                        (119, "b11_add_senara"), (129, "b11_add_senara"),
                        (261, "b11_flask_doses"), (101, "lw_end_max"),
                        (238, "lw_end_max"), (73, "b11_remove_one_pack_item"),
                        (179, "b11_remove_one_pack_item"), (338, "b11_remove_one_pack_item"),
                        (338, "special -="), (198, "has_backpack = 0"),
                        (66, "b11_baylon_visited"), (253, "b11_baylon_visited"),
                        (154, "b11_baylon_visited"), (298, "b11_baylon_visited"),
                        (298, "ev298"), (58, "split long"),
                        (272, "b11_has_fireseed"), (331, "b11_has_fireseed"),
                        (2, "b11_fireseeds = b11_fireseeds - 1")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
