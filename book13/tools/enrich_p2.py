#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 13 draft (idempotent, stdlib only).

Clears all 127 TODO instances across 86 sids (mech-item63/1-link-other31/
mech-meal12/mech-gold11/evade-deferred7/nav-mech2/immunity1-sect277) + 3
Somm possession-gate extras (159/222/290) = 89 patch keys: discipline/item/
gold gates with open fallback legs, Cener loot takes (Dagger offers +
Robe/Mask + Lune-equivalent Gold), weapon/bow/quiver/arrow takes (cap6, P9 correction),
Copper/Gold Key + Map/Restrainer/Jar/Mirror/Tobacco/Bowl takes, robe/mask
erase/wear, lose-two-pack-item losses (63/249/329), backpack+meals erase
(147), bow loss (221), potion one-or-more tunnel (234/341; R2 dose top-up rules-side), riddle diverts
(48->146 correct/26 wrong, 158+227->15 correct, cannot-answer fallbacks
311/132 kept), basic meal structures (Grand Huntmastery-exempt
b13_require_meal; P3 upgrades variants), sect277 cloud immunity +
sect259 explicit restore8 basic (P3 heal sweep revisits), splits
1/260/286/309.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + TODOs).

Requires book13/rules.ink P2 extensions (multi-slot pack_used with
pack_cap=10, item toggles/doses, b13_offer_weapon/bow, b13_require_meal,
b13_lose_one_pack_item, b13_offer_potions) before inklecate. Bare
**bold**; fix_bold_cond guards later. No new roll_rnt knots (expects
locked 35) and no new combat calls (expects locked 51).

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
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"


def _meal_code(sid):
    return ("~ temp ate%d = b13_require_meal()\n" % sid
            + "{ ate%d == 2:\n" % sid
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ ate%d == 1:\n" % sid
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate%d == 0:\n" % sid
            + "    {\"\"}**Starved. Lost {b13_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _tl_pack(var, label, slots=1):
    if slots == 1:
        cond = "has_backpack == 1 and pack_used() < pack_cap and " + var + " == 0"
    else:
        cond = ("has_backpack == 1 and pack_used() + %d <= pack_cap and " % slots
                + var + " == 0")
    return ("+ { " + cond + " } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Backpack).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _alether_topup():
    # R3: sect66 Alether dose tops up an existing jar dose (graph path
    # 234->271->290->199->101->66; no cycle back to 66, so no farm risk).
    # Pack slot charged only when starting from 0 doses; +1 dose per visit.
    return ("+ { has_backpack == 1 and (b13_dose_alether > 0 or pack_used() < pack_cap) } [Take Potion of Alether.] **Take Potion of Alether.**\n"
            + "    ~ b13_dose_alether = b13_dose_alether + 1\n"
            + "    **Took 1 dose of Potion of Alether. Alether: {b13_dose_alether}.**\n"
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


def _forced_special(sid, var, label):
    return ("~ temp had%d = %s\n" % (sid, var)
            + "{ had%d == 0:\n" % sid
            + "    ~ %s = 1\n" % var
            + "    **Took %s (Special).**\n" % label
            + "}\n"
            + "{ had%d == 1:\n" % sid
            + "    **Already have %s (Special).**\n" % label
            + "}\n")


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _gold_gain(n):
    # R1: print ACTUAL delta after the 50-cap (add_gold caps silently).
    return ("~ temp goldbefore13 = gold\n"
            + "~ add_gold(%d)\n" % n
            + "**Took {gold - goldbefore13} Gold Crowns. Gold: {gold}.**\n")


def _offers(weapons):
    return "".join("-> b13_offer_weapon(%s) ->\n" % w for w in weapons)


def _quiver_take():
    return ("+ { b13_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
            + "    ~ b13_has_quiver = 1\n"
            + "    **Took Quiver (Special).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _arrows_take(sid, n, quiver_gate=True):
    if n >= 6:
        sp = ("    ~ temp sp%d = 6 - b13_arrows\n" % sid
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n"
              + "    { sp%d > 6:\n" % sid
              + "        ~ sp%d = 6\n" % sid
              + "    }\n")
    else:
        sp = ("    ~ temp sp%d = %d\n" % (sid, n)
              + "    { b13_arrows + sp%d > 6:\n" % sid
              + "        ~ sp%d = 6 - b13_arrows\n" % sid
              + "    }\n"
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n")
    cond = "{ b13_has_quiver == 1 }" if quiver_gate else "{ b13_arrows < 6 }"
    extra = ("" if quiver_gate else
             "    { b13_has_quiver == 0:\n"
             "        {\"\"}**Took Quiver (Special).**\n"
             "    }\n"
             "    ~ b13_has_quiver = 1\n")
    return ("+ " + cond + " [Take Arrows.] **Take Arrows.**\n"
            + sp
            + "    ~ b13_arrows = b13_arrows + sp%d\n" % sid
            + extra
            + "    **Took {sp%d} Arrows. Arrows: {b13_arrows}.**\n" % sid
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _meal_partial_take(sid, n):
    return ("+ { has_backpack == 1 and pack_used() < pack_cap } [Take Meals.] **Take Meals.**\n"
            + "    ~ temp got%d = add_meals_partial(%d)\n" % (sid, n)
            + "    { got%d > 0:\n" % sid
            + "        **Took {got%d} Meals. Meals: {meals}.**\n" % sid
            + "    }\n"
            + "    { got%d == 0:\n" % sid
            + "        **No room for Meals. Pack full or no Backpack.**\n"
            + "    }\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _rope_take():
    return ("+ { has_backpack == 1 and pack_used() < pack_cap and pack ? Rope == 0 } [Take Rope.] **Take Rope.**\n"
            + "    ~ add_pack(Rope)\n"
            + "    **Took Rope (Backpack).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _lose_two(sid):
    # R1: each loss prints its item name (fn sets b13_lost_item); count print dropped.
    return ("// P2: lose two Backpack items (R1 named loud losses via b13_lose_one_pack_item; single divert kept)\n"
            + "~ temp lost%da = b13_lose_one_pack_item()\n" % sid
            + "{ lost%da == 1:\n" % sid
            + "    {\"\"}**Lost {b13_lost_item} (Backpack).**\n"
            + "}\n"
            + "~ temp lost%db = b13_lose_one_pack_item()\n" % sid
            + "{ lost%db == 1:\n" % sid
            + "    {\"\"}**Lost {b13_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ lost%da == 0 and lost%db == 0:\n" % (sid, sid)
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _robe_mask_erase(sid):
    # R1: carried OR worn counts as possessed; erase clears both (sect220).
    return ("{ b13_has_cener_robe == 1 or b13_has_worn_robe == 1:\n"
            + "    ~ b13_has_cener_robe = 0\n"
            + "    ~ b13_has_worn_robe = 0\n"
            + "    {\"\"}**Lost Cener Robe.**\n"
            + "}\n"
            + "{ b13_has_cener_mask == 1 or b13_has_worn_mask == 1:\n"
            + "    ~ b13_has_cener_mask = 0\n"
            + "    ~ b13_has_worn_mask = 0\n"
            + "    {\"\"}**Lost Cener Mask.**\n"
            + "}\n")


def _wear_convert():
    # R1 sect292: erase from Backpack list, note in margin as worn (raw parenthetical).
    return ("~ b13_has_cener_robe = 0\n"
            + "~ b13_has_cener_mask = 0\n"
            + "~ b13_has_worn_robe = 1\n"
            + "~ b13_has_worn_mask = 1\n"
            + "**Now wearing the Cener Robe and Cener Mask (margin, not Backpack).**\n")


def _wear_grant():
    # R1 sects77/304: take and put on Robe+Mask, record in margin (worn, no Backpack
    # discard per raw); any carried copies convert to worn.
    return ("~ b13_has_cener_robe = 0\n"
            + "~ b13_has_cener_mask = 0\n"
            + "~ b13_has_worn_robe = 1\n"
            + "~ b13_has_worn_mask = 1\n"
            + "**Took and wore the Cener Robe and Cener Mask (worn, not Backpack).**\n")


def _cener_loot(gold, mask=True, sword=False, jar=False):
    s = _offers(["Dagger"] + (["Sword"] if sword else []))
    s += _tl_pack("b13_has_cener_robe", "Cener Robe", slots=2)
    if mask:
        s += _tl_pack("b13_has_cener_mask", "Cener Mask")
    s += _gold_gain(gold)
    if jar:
        s += _tl_pack("b13_has_jar_berries", "Jar of Black Berries")
    return s


def _supply_takes(sid):
    # 227/340 list: 2 Arrows / food 2 Meals / 2 Daggers / 1 Sword / Mirror / Rope
    return (_arrows_take(sid, 2, quiver_gate=False)
            + _meal_partial_take(sid, 2)
            + _offers(["Dagger", "Sword"])
            + _tl_pack("b13_has_mirror", "Mirror")
            + _rope_take())


PATCHES = {
    1: [],
    4: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
         "// P2: takes Dagger/Sword offers + Cener Robe(2 slots)/Mask + 4 Gold Crowns (single ->178 kept)\n"
         + _cener_loot(4, mask=True, sword=True))],
    18: [("str", "// TODO(mech-item)\n",
          "// P2: Copper Key take (Backpack Item; single ->200 kept)\n"
          + _tl_pack("b13_has_copper_key", "Copper Key"))],
    21: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes Dagger/Sword/Broadsword/Bow offers + Quiver + 4 Arrows cap6 (R1: Dagger offer restored, raw list; single ->255 kept)\n"
          + _offers(["Dagger", "Sword", "Broadsword"])
          + "-> b13_offer_bow ->\n"
          + _quiver_take()
          + _arrows_take(21, 4, quiver_gate=False))],
    29: [("str", "// TODO(mech-item)\n",
          "// P2: FP weapon flavour (weapon take-hold narration; Grand Huntmastery RNT coded P1, no txn)\n")],
    48: [("str", "// TODO(mech-gold)\n// TODO(1-link-other)\n",
          "// P2: gold FP no amount (riddle guardian flavour; no GC txn) + riddle answers 146 correct / 26 wrong (fn4/6), cannot ->311 kept\n"),
         ("str", "-> sect311\n",
          "+ [Answer 146.] **Answer 146.** -> sect146\n"
          + "+ [Answer 26.] **Answer 26.** -> sect26\n"
          + "+ [Cannot answer.] **Cannot answer.** -> sect311\n")],
    51: [("str", "// TODO(1-link-other)\n",
          "// P2: -6 kept as coded (single ->135 kept)\n")],
    53: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    58: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Jar of Black Berries take (Backpack Item; single ->306 kept)\n"
          + _tl_pack("b13_has_jar_berries", "Jar of Black Berries"))],
    60: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    63: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          _lose_two(63))],
    66: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes Potion of Alether (1 dose, R3 top-up) + 1 Meal partial + Dagger offer (single ->214 kept)\n"
          + _alether_topup()
          + _meal_partial_take(66, 1)
          + _offers(["Dagger"]))],
    73: [("str", "// TODO(mech-item)\n",
          "// P2: FP weapon flavour (Arch Druid scenario weapon narration; single ->259 kept)\n")],
    76: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->230 kept)\n"
          + _meal_code(76))],
    77: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Cener Robe/Mask taken and worn in margin, no Backpack discard (R1 grant, was print-only; single ->158 kept)\n"
          + _wear_grant())],
    83: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->75 kept)\n"
          + _meal_code(83))],
    85: [("str", "// TODO(mech-gold)\n",
          "// P2: gold FP no amount (no GC txn)\n"),
         _gate(342, "b13_has_gm(GrandHuntmastery) == 1")],
    87: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->230 kept)\n"
          + _meal_code(87))],
    95: [("str", "// TODO(nav-mech)\n",
          "// P2: nav gates Map->341 / GoldKey->234 (179 neither open, declinable)\n"),
         _gate(341, "b13_has_map_mogaruith == 1"),
         _gate(234, "b13_has_gold_key == 1")],
    97: [("str", "// TODO(mech-item)\n",
          "// P2: FP weapon flavour (Grand Pathsmanship + Arch Druid scenario narration; single ->259 kept)\n")],
    106: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->94 kept)\n"
          + _meal_code(106))],
    111: [("str", "// TODO(1-link-other)\n",
          "// P2: -6 kept as coded (single ->93 kept)\n")],
    116: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (Kai-screen/Grand Nexus are P1 RNT mods; no item txn)\n")],
    117: [("str", "// TODO(mech-gold)\n",
          "// P2: gold FP no amount (no GC txn)\n"),
         _gate(44, "b13_has_gm(KaiScreen) == 1")],
    121: [("str", "// TODO(mech-item)\n",
          "// P2: Restrainer take (Special Item; single ->308 kept)\n"
          + _tl_special("b13_has_restrainer", "Restrainer"))],
    133: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->230 kept)\n"
          + _meal_code(133))],
    135: [("str", "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; fight 25 / evade 279 both open, no gate stated)\n")],
    145: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: FP no txn beyond coded -3 (enemy arrows flavour; single ->230 kept)\n")],
    146: [("str", "// TODO(mech-item)\n",
          "// P2: Map of Mogaruith forced Special take (box contents; single ->335 kept)\n"
          + _forced_special(146, "b13_has_map_mogaruith", "Map of Mogaruith"))],
    147: [("str", "// TODO(mech-item)\n",
          "// P2: erase all Backpack Items and Meals (weapons/arrows/quiver kept; R1 worn margin Robe/Mask kept - not Backpack Items; combat coded P1)\n"
          + "~ pack = ()\n"
          + "~ meals = 0\n"
          + "~ laumspur = 0\n"
          + "~ healing_potion = 0\n"
          + "~ laumspur_potion = 0\n"
          + "~ red_laumspur = 0\n"
          + "~ b13_has_cener_robe = 0\n"
          + "~ b13_has_cener_mask = 0\n"
          + "~ b13_has_copper_key = 0\n"
          + "~ b13_has_mirror = 0\n"
          + "~ b13_has_jar_berries = 0\n"
          + "~ b13_has_tobacco = 0\n"
          + "~ b13_has_copper_bowl = 0\n"
          + "~ b13_dose_alether = 0\n"
          + "~ b13_dose_gallowbrush = 0\n"
          + "~ b13_dose_sabito = 0\n"
          + "~ b13_dose_laumwort = 0\n"
          + "~ b13_dose_oede = 0\n"
          + "**Erased all Backpack Items and Meals.**\n")],
    152: [("str", "// TODO(1-link-other)\n",
          "// P2: -8 kept as coded (single ->301 kept)\n")],
    158: [("str", "// TODO(mech-gold)\n// TODO(1-link-other)\n",
          "// P2: gold FP no amount (gold door/box flavour; no GC txn) + riddle word answer ->15 correct (fn3), cannot ->132 kept\n"),
         ("str", "-> sect132\n",
          "+ [Speak the answer.] **Speak the answer.** -> sect15\n"
          + "+ [Cannot answer.] **Cannot answer.** -> sect132\n")],
    160: [("str", "// TODO(mech-item)\n",
          "// P2: Cener Mask+Robe possession gate 292 (193 open, declinable)\n"),
         _gate(292, "(b13_has_cener_mask == 1 or b13_has_worn_mask == 1) and (b13_has_cener_robe == 1 or b13_has_worn_robe == 1)")],
    168: [("str", "// TODO(mech-item)\n",
          "// P2: FP weapon flavour (steeling/weapon narration; single ->283 kept)\n")],
    169: [("str", "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; fight 313 / escape portal 204 both open, no gate stated)\n")],
    173: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (short transit narration; single ->338 kept)\n")],
    181: [("str", "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; fight 313 / escape portal 204 both open, no gate stated)\n")],
    183: [("str", "// TODO(mech-item)\n",
          "// P2: FP weapons flavour (dive 52 / fight 258 choices kept open)\n")],
    198: [("str", "// TODO(mech-meal)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants)\n"
          + _meal_code(198)),
         _gate(67, "b13_has_gm(Telegnosis) == 1")],
    209: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->230 kept)\n"
          + _meal_code(209))],
    213: [("str", "// TODO(mech-item)\n",
          "// P2: Kai-screen gate 107 (272 open, declinable)\n"),
         _gate(107, "b13_has_gm(KaiScreen) == 1")],
    215: [("str", "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; fight 25 / evade 279 both open, no gate stated)\n")],
    217: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->230 kept)\n"
          + _meal_code(217))],
    220: [("str", "// TODO(mech-item)\n",
          "// P2: Cener Robe/Mask erased if held (RNT coded P1)\n"
          + _robe_mask_erase(220))],
    221: [("str", "// TODO(mech-item)\n",
          "// P2: Bow lost if held before P1 combat (had-guarded)\n"
          + "~ temp had221 = b13_has_bow\n"
          + "{ had221 == 1:\n"
          + "    ~ b13_has_bow = 0\n"
          + "    {\"\"}**Lost Bow.**\n"
          + "}\n")],
    223: [("str", "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; fight 313 / escape portal 204 both open, no gate stated)\n")],
    227: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes 2 Arrows/2 Meals/Daggers(1 offer)/Sword/Mirror/Rope + gold FP no amount + riddle word answer ->15 correct (fn3), cannot ->132 kept\n"
          + _supply_takes(227)),
         ("str", "-> sect132\n",
          "+ [Speak the answer.] **Speak the answer.** -> sect15\n"
          + "+ [Cannot answer.] **Cannot answer.** -> sect132\n")],
    234: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP no amount (potion-stock flavour; no GC txn) + potion take-one tunnel (Laumspur5/Alether4/Gallow2/Sabito2/Laumwort3/Oede1 doses, each 1 Backpack slot)\n"
          + "-> b13_offer_potions ->\n")],
    235: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    239: [("str", "// TODO(mech-item)\n",
          "// P2: takes 1 Meal partial + Copper Key (Backpack Item; single ->347 kept)\n"
          + _meal_partial_take(239, 1)
          + _tl_pack("b13_has_copper_key", "Copper Key"))],
    240: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP no amount (ornate gold flavour; no GC txn)\n"),
         _gate(173, "b13_has_gm(Telegnosis) == 1")],
    246: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->94 kept)\n"
          + _meal_code(246))],
    249: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          _lose_two(249))],
    250: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    253: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2) + 5 Gold Crowns + Jar of Black Berries (Backpack)\n"
          + _cener_loot(5, mask=False, jar=True)),
         _gate(58, "b13_has_gm(KaiAlchemy) == 1")],
    254: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->230 kept)\n"
          + _meal_code(254))],
    257: [("str", "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; evade 180 / fight 202 both open, no gate stated)\n")],
    259: [("str", "// TODO(mech-item)\n",
          "// P2: explicit restore 8 END coded basic (condition flavour unresolved, 0-safe cap; P3 heal sweep revisits; single ->50 kept)\n"
          + "~ lw_end = lw_end + 8\n"
          + "{ lw_end > lw_end_max:\n"
          + "    ~ lw_end = lw_end_max\n"
          + "}\n"
          + "{lw_dead:\n"
          + "    -> game_over\n"
          + "}\n"
          + "{lw_dead == 0:\n"
          + "    {\"\"}**Restored 8 ENDURANCE. (END: {lw_end})**\n"
          + "}\n")],
    260: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (route choices 228/309 kept open; travel narration only)\n")],
    264: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    277: [("str", "// TODO(immunity)\n// TODO(mech-item)\n",
          "// P2: cloud immunity flag set (Backpack consumable taken per narration, no named item consumed 0-safe; single ->79 kept)\n"
          + "~ b13_cloud_immune = 1\n"
          + "**Immune to the cloud.**\n")],
    286: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP no amount (no GC txn) + Copper Key take (Backpack Item)\n"
          + _tl_pack("b13_has_copper_key", "Copper Key")),
         _gate(44, "b13_has_gm(KaiScreen) == 1")],
    287: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP no amount (no GC txn) + Gold Key take record (Special Item; single ->222 kept)\n"
          + _tl_special("b13_has_gold_key", "Gold Key"))],
    289: [("str", "// TODO(mech-item)\n",
          "// P2: Kai-screen gate 107 (272 open, declinable)\n"),
         _gate(107, "b13_has_gm(KaiScreen) == 1")],
    292: [("str", "// TODO(mech-item)\n",
          "// P2: R1 Robe/Mask erased from Backpack list, margin-noted as worn (raw parenthetical; choices 122/210 kept open)\n"
          + _wear_convert())],
    297: [("str", "// TODO(mech-item)\n",
          "// P2: Restrainer take record (Special Item; single ->308 kept)\n"
          + _tl_special("b13_has_restrainer", "Restrainer"))],
    304: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Cener Robe/Mask taken and worn in margin, no Backpack discard (R1 grant, was print-only; single ->126 kept)\n"
          + _wear_grant())],
    305: [("str", "// TODO(mech-item)\n",
          "// P2: FP weapon flavour (weapon take-hold narration; Grand Huntmastery RNT coded P1, no txn)\n")],
    316: [("str", "// TODO(1-link-other)\n",
          "// P2: -6 kept as coded (single ->54 kept)\n")],
    317: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    319: [("str", "// TODO(mech-item)\n",
          "// P2: takes Sword/Dagger offers + 4 Gold Crowns (16 Lune equiv) + Tobacco/Rope/Copper Bowl (Backpack; R1 Sword offer restored, raw list)\n"
          + _offers(["Sword", "Dagger"])
          + _gold_gain(4)
          + _tl_pack("b13_has_tobacco", "Pouch of Tobacco")
          + _rope_take()
          + _tl_pack("b13_has_copper_bowl", "Copper Bowl"))],
    320: [("str", "// TODO(mech-item)\n",
          "// P2: FP weapon flavour (Arch Druid scenario weapon narration; single ->259 kept)\n")],
    321: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (terminal death narration, -> game_over kept)\n")],
    322: [("str", "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; fight 25 / evade 279 both open, no gate stated)\n")],
    326: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: FP no txn (Brotherhood spell shield + retained Pathsmanship flavour; single ->230 kept)\n")],
    329: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          _lose_two(329))],
    330: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (Backpack flavour; plain RNT coded P1)\n")],
    332: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->118 kept)\n"
          + _meal_code(332))],
    334: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    340: [("str", "// TODO(mech-item)\n",
          "// P2: takes 2 Arrows/2 Meals/Daggers(1 offer)/Sword/Mirror/Rope (single ->158 kept)\n"
          + _supply_takes(340))],
    341: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP no amount (potion-stock flavour; no GC txn) + potion take-one tunnel (Laumspur5/Alether4/Gallow2/Sabito2/Laumwort3/Oede1 doses, each 1 Backpack slot)\n"
          + "-> b13_offer_potions ->\n")],
    343: [("str", "// TODO(1-link-other)\n",
          "// P2: -6 kept as coded (single ->117 kept)\n")],
    344: [("str", "// TODO(1-link-other)\n",
          "// P2: -10 kept as coded (single ->135 kept)\n")],
    346: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: meal structure wild Grand Huntmastery-exempt basic (b13_require_meal; P3 upgrades variants; single ->230 kept)\n"
          + _meal_code(346))],
    347: [("str", "// TODO(nav-mech)\n",
          "// P2: Copper Key nav gate 102 (261 open, declinable)\n"),
         _gate(102, "b13_has_copper_key == 1")],
    348: [("str", "// TODO(mech-item)\n",
          "// P2: Kai-screen gate 107 (272 open, declinable)\n"),
         _gate(107, "b13_has_gm(KaiScreen) == 1")],
    349: [("str", "// TODO(mech-item)\n",
          "// P2: takes Dagger offer + Cener Robe(2)/Mask + 5 Gold Crowns (20 Lune equiv; single ->10 kept)\n"
          + _cener_loot(5))],
    159: [("str", "=== sect159 ===\n",
          "=== sect159 ===\n// P2: Somm possession gate 322 (123 open, declinable)\n"),
         _gate(322, "has_sommerswerd() == 1")],
    222: [("str", "=== sect222 ===\n",
          "=== sect222 ===\n// P2: Somm possession gate 61 (188 open, declinable)\n"),
         _gate(61, "has_sommerswerd() == 1")],
    290: [("str", "=== sect290 ===\n",
          "=== sect290 ===\n// P2: Somm possession gate 199 (316 open, declinable)\n"),
         _gate(199, "has_sommerswerd() == 1")],
}


def split_pass(errors):
    """Split 1/260/286/309 into pages <=40 wrapped (cut block per sid)."""
    targets = {1: (2,), 260: (4,), 286: (4,), 309: (2,)}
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
            if sid == 1 and "-> sect260" not in new_knot:
                errors.append("sect1 split broke divert 260")
                continue
            if sid == 260 and ("-> sect228" not in new_knot or "-> sect309" not in new_knot):
                errors.append("sect260 split broke diverts 228/309")
                continue
            if sid == 286 and ("-> sect44" not in new_knot or "-> sect298" not in new_knot):
                errors.append("sect286 split broke diverts 44/298")
                continue
            if sid == 309 and "-> sect284" not in new_knot:
                errors.append("sect309 split broke divert 284")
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


# Dec 11: shared-draft <ul> list paras (draft.py __list__) add new TODO
# categories at list sects (detect_flags over li text). Consume each with a
# neutral marker op: list prose is now printed by draft, txns unchanged
# (all pre-list coding kept; no new txn at these sects for these cats).
PATCHES.setdefault(4, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(60, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(235, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(250, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(253, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(264, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(317, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(319, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(334, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(349, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 13 first (then enrich_p1)")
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
    for _sid, _need in ((48, "Answer 146."), (48, "-> sect146"), (48, "-> sect26"),
                        (48, "sect311"), (158, "-> sect15"), (158, "sect132"),
                        (227, "-> sect15"), (227, "sect132"),
                        (95, "b13_has_map_mogaruith"), (95, "b13_has_gold_key"),
                        (347, "b13_has_copper_key"),
                        (160, "b13_has_cener_mask"), (160, "b13_has_cener_robe"),
                        (85, "GrandHuntmastery"), (117, "KaiScreen"),
                        (213, "KaiScreen"), (289, "KaiScreen"), (348, "KaiScreen"),
                        (198, "b13_require_meal()"), (198, "Telegnosis"),
                        (240, "Telegnosis"), (253, "KaiAlchemy"),
                        (286, "KaiScreen"), (286, "b13_has_copper_key"),
                        (159, "has_sommerswerd"), (222, "has_sommerswerd"),
                        (290, "has_sommerswerd"),
                        (4, "b13_offer_weapon(Dagger)"), (4, "b13_has_cener_robe"),
                        (4, "add_gold(4)"), (53, "add_gold(5)"),
                        (21, "b13_offer_bow"), (21, "b13_has_quiver"),
                        (66, "b13_dose_alether"), (147, "pack = ()"),
                        (63, "b13_lose_one_pack_item"), (249, "lost249"),
                        (329, "lost329"), (220, "b13_has_cener_robe = 0"),
                        (292, "b13_has_cener_mask = 0"), (221, "b13_has_bow = 0"),
                        (234, "b13_offer_potions"), (341, "b13_offer_potions"),
                        (146, "b13_has_map_mogaruith"), (287, "b13_has_gold_key"),
                        (121, "b13_has_restrainer"), (297, "b13_has_restrainer"),
                        (58, "b13_has_jar_berries"), (253, "b13_has_jar_berries"),
                        (319, "b13_has_tobacco"), (319, "b13_has_copper_bowl"), (21, "b13_offer_weapon(Dagger)"),
                        (319, "b13_offer_weapon(Sword)"), (77, "b13_has_worn_robe = 1"),
                        (304, "b13_has_worn_mask = 1"), (292, "b13_has_worn_robe = 1"),
                        (319, "add_gold(4)"), (227, "b13_has_mirror"),
                        (340, "b13_has_mirror"), (277, "b13_cloud_immune = 1"),
                        (259, "lw_end = lw_end + 8"),
                        (76, "b13_require_meal()"), (83, "b13_require_meal()"),
                        (87, "b13_require_meal()"), (106, "b13_require_meal()"),
                        (133, "b13_require_meal()"), (209, "b13_require_meal()"),
                        (217, "b13_require_meal()"), (246, "b13_require_meal()"),
                        (254, "b13_require_meal()"), (332, "b13_require_meal()"),
                        (346, "b13_require_meal()"),
                        (1, "split long"), (260, "split long"),
                        (286, "split long"), (309, "split long")):
        _txt = _tables.get(_sid, "")
        if _need not in _txt:
            # P3 supersede allowance: basic meal structures may be replaced
            # by upgraded require-meal variants (B12 precedent).
            if _need.startswith("b13_require_meal") and "require_meal" in _txt:
                continue
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if sum(counts.values()) != 0:
        errors.append(f"P2 TODO remaining {sum(counts.values())} (want 0)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
