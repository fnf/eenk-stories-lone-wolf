#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 6 draft (idempotent, stdlib only)."""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK06 = HERE.parent
FULL = BOOK06 / "build" / "full"
CHUNKS = book_paths(BOOK06).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

PATCHES = {
    1: [("regex",
         r"\+ \[([^\n]*?-> sect308\n)",
         "+ {b6_has_disc(Pathsmanship)} [\\1"),
        ("str",
         "// TODO(mech-gold)\n",
         "// P2: Path gate 308 (gold FP, no amount)\n")],
    2: [("str",
         "// TODO(mech-item)\n",
         "// P2: potion shop Laumspur5/Gallow2/Alether4/Graveweed4/Rendalim7 (Backpack, 1 dose/buy; P8: Laumspur multi, others single; P11: effects + Graveweed warning)\n"
         "Potion of Laumspur restores 4 ENDURANCE points. Gallowbrush sends you to sleep. Alether adds 2 to COMBAT SKILL for one combat. Rendalims Elixir restores 6 ENDURANCE points. Graveweed is a deadly poison.\n"
         "**Warning: Graveweed kills if swallowed - buy only if you know its use.**\n"
         "+ {gold >= 5 and has_backpack == 1 and (pack ? LaumspurPotion or pack_used() < 8)} [Buy Laumspur (5GC)] **Buy Laumspur (5GC)** ->\n"
         "    ~ add_gold(0 - 5)\n"
         "    ~ add_laumspur_potion(1)\n"
         "    **Bought Laumspur. Pouch: {gold}.**\n"
         "    -> sect2\n"
         "+ {gold >= 2 and has_backpack == 1 and pack_used() < 8 and pack ? GallowbrushPotion == 0} [Buy Gallowbrush (2GC)] **Buy Gallowbrush (2GC)** ->\n"
         "    ~ add_gold(0 - 2)\n"
         "    ~ add_pack(GallowbrushPotion)\n"
         "    **Bought Gallowbrush. Pouch: {gold}.**\n"
         "    -> sect2\n"
         "+ {gold >= 4 and has_backpack == 1 and pack_used() < 8 and pack ? AletherPotion == 0} [Buy Alether (4GC)] **Buy Alether (4GC)** ->\n"
         "    ~ add_gold(0 - 4)\n"
         "    ~ add_pack(AletherPotion)\n"
         "    **Bought Alether. Pouch: {gold}.**\n"
         "    -> sect2\n"
         "+ {gold >= 4 and has_backpack == 1 and pack_used() < 8 and pack ? GraveweedPotion == 0} [Buy Graveweed (4GC)] **Buy Graveweed (4GC)** ->\n"
         "    ~ add_gold(0 - 4)\n"
         "    ~ add_pack(GraveweedPotion)\n"
         "    **Bought Graveweed. Pouch: {gold}.**\n"
         "    -> sect2\n"
         "+ {gold >= 7 and has_backpack == 1 and pack_used() < 8} [Buy Rendalim (7GC)] **Buy Rendalim (7GC)** ->\n"
         "    ~ add_gold(0 - 7)\n"
         "    ~ b6_rendalim_n = b6_rendalim_n + 1\n"
         "    **Bought Rendalim. Pouch: {gold}.**\n"
         "    -> sect2\n")],
    3: [("str",
         "// TODO(mech-item)\n",
         "// P2: optional Torch\n-> offer_pack(Torch) ->\n")],
    4: [("str",
         "// TODO(mech-item)\n",
         "// P2: strands consume 1 Weapon (Sword fallback per footnote; P9: Bronin clear; P11: Bow loss + unarmed msg)\n"
         "~ temp _w4 = remove_one_weapon()\n"
         "{ weapons ? Warhammer == 0:\n"
         "    ~ b6_has_bronin = 0\n"
         "}\n"
         "{ _w4 == 0 and has_sommerswerd() == 1:\n"
         "    ~ special -= Sommerswerd\n"
         "    **Sommerswerd consumed.**\n"
         "}\n"
         "{ _w4 == 0 and has_sommerswerd() == 0 and b6_has_bow == 1:\n"
         "    ~ b6_has_bow = 0\n"
         "    **Bow consumed. Bow: {b6_has_bow}.**\n"
         "}\n"
         "{ _w4 == 0 and has_sommerswerd() == 0 and b6_has_bow == 0:\n"
         "    **No weapon to consume (bare hands).**\n"
         "}\n"
         "{ _w4 == 1:\n"
         "    **Weapon consumed. Weapons: {weapons}.**\n"
         "}\n")],
    8: [("str",
         "// TODO(mech-gold)\n// TODO(mech-item)\n",
         "// P2: Chanda loot 10GC + Laumspur1 + Varetta Map (Special; P11 declinable)\n"
         "-> take_gold(10) ->\n"
         "-> offer_laumspur_potion_pickup(1) ->\n"
         "+ {b6_has_varetta_map == 0} [Take Map of Varetta.] **Take Map of Varetta.** ->\n"
         "    ~ b6_has_varetta_map = 1\n"
         "    **Took Map of Varetta (Special).**\n"
         "    -> s8after\n"
         "+ [Leave the map.] **Leave the map.** -> s8after\n"
         "- (s8after)\n")],
    9: [("regex",
         r"\+ \[([^\n]*?)-> sect332\n",
         "// P2: bribe 10GC gated+pay (261/137 free)\n+ {gold >= 10} [\\1->\n    ~ add_gold(0 - 10)\n    **Paid 10GC. Pouch: {gold}.**\n    -> sect332\n"),
        ("str",
         "// TODO(mech-gold)\n",
         "")],
    10: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect82",
          "// P2: ticket buy Luyen10/Rhem15/Eula20 (Special Ticket, dest FP downstream)\n"
          "+ {gold >= 10} [Ticket to Luyen (10GC)] **Ticket to Luyen (10GC)** ->\n"
          "    ~ add_gold(0 - 10)\n"
          "    ~ add_special(Ticket)\n"
          "    **Paid 10GC. Pouch: {gold}.**\n"
          "    -> sect82\n"
          "+ {gold >= 15} [Ticket to Rhem (15GC)] **Ticket to Rhem (15GC)** ->\n"
          "    ~ add_gold(0 - 15)\n"
          "    ~ add_special(Ticket)\n"
          "    **Paid 15GC. Pouch: {gold}.**\n"
          "    -> sect82\n"
          "+ {gold >= 20} [Ticket to Eula (20GC)] **Ticket to Eula (20GC)** ->\n"
          "    ~ add_gold(0 - 20)\n"
          "    ~ add_special(Ticket)\n"
          "    **Paid 20GC. Pouch: {gold}.**\n"
          "    -> sect82\n"
          "+ [Leave without buying] **Leave without buying.** -> sect68\n")],
    11: [("str",
          "// TODO(mech-gold)\n",
          "// P2: FP lore, no txn\n")],
    16: [("str",
          "// TODO(mech-item)\n",
          "// P2: ensure Varetta Map (Special, dup-safe; P8: loud if new)\n{ b6_has_varetta_map == 0:\n    ~ b6_has_varetta_map = 1\n    **Took Map of Varetta (Special).**\n}\n")],
    17: [("regex",
          r"\+ \[([^\n]*?)-> sect144\n",
          "// P2: rooms 2/3/5 gated + barter fallback to dorm\n+ {gold >= 2} [\\1->\n    ~ add_gold(0 - 2)\n    **Paid 2GC.**\n    -> sect144\n"),
         ("regex",
          r"\+ \[([^\n]*?)-> sect202\n",
          "+ {gold >= 3} [\\1->\n    ~ add_gold(0 - 3)\n    **Paid 3GC.**\n    -> sect202\n"),
         ("regex",
          r"\+ \[([^\n]*?)-> sect251\n",
          "+ {gold >= 5} [\\1->\n    ~ add_gold(0 - 5)\n    **Paid 5GC.**\n    -> sect251\n"
          "+ {gold < 2 and (LIST_COUNT(pack) > 0 or LIST_COUNT(weapons) > 0)} [Barter item for dormitory] **Barter item for dormitory** ->\n"
          "    ~ remove_one_backpack_item_or_meal()\n"
          "    **Bartered for dorm.**\n"
          "    -> sect144\n"
          "+ {gold < 2 and LIST_COUNT(pack) == 0 and LIST_COUNT(weapons) == 0} [Beg for shelter] **Beg for shelter.** -> sect144\n"),
         ("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "")],
    19: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP nav, no txn\n")],
    20: [("str",
          "// TODO(mech-item)\n",
          "// P2: arrow spent (P10: loud)\n~ b6_use_arrow()\n**Fired 1 Arrow. Arrows: {b6_arrows}.\n")],
    24: [("regex",
          r"\+ \[([^\n]*?-> sect276\n)",
          "// P2: Nexus/Rope gates (338 free)\n+ {b6_has_disc(Nexus)} [\\1"),
         ("regex",
          r"\+ \[([^\n]*?-> sect101\n)",
          "+ {pack ? Rope} [\\1"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    27: [("regex",
          r"\+ \[([^\n]*?)-> sect304\n",
          "// P2: Cess 3GC gated+pay (304 takes token, no recharge)\n+ {gold >= 3} [\\1->\n    ~ add_gold(0 - 3)\n    **Paid 3GC. Pouch: {gold}.**\n    -> sect304\n"),
         ("str",
          "// TODO(mech-gold)\n",
          "")],
    30: [("regex",
          r"\+ \[([^\n]*?)-> sect230\n",
          "// P2: ale 8GC gated+pay (159 free)\n+ {gold >= 8} [\\1->\n    ~ add_gold(0 - 8)\n    **Paid 8GC. Pouch: {gold}.**\n    -> sect230\n"),
         ("str",
          "// TODO(mech-gold)\n",
          "")],
    35: [("str",
          "// TODO(mech-item)\n",
          "// P2: rats ruin all Meals\n~ meals = 0\n**Rats ruined all Meals. Meals: {meals}.**\n")],
    40: [("str",
          "// TODO(mech-gold)\n",
          "// P2: grave loot 27GC + Wine + Mirror (Backpack, offers P10 declinable; source may-take)\n"
          "-> take_gold(27) ->\n"
          "- (s40wine)\n"
          "+ {has_backpack == 1 and pack_used() < 8 and b6_has_wine == 0} [Take the Bottle of Wine.] **Take the Bottle of Wine.** ->\n"
          "    ~ b6_has_wine = 1\n"
          "    **Took Wine.**\n"
          "    -> s40mirror\n"
          "+ [Leave the Wine.] **Leave the Wine.** -> s40mirror\n"
          "- (s40mirror)\n"
          "+ {has_backpack == 1 and pack_used() < 8 and b6_has_mirror == 0} [Take the Mirror.] **Take the Mirror.** ->\n"
          "    ~ b6_has_mirror = 1\n"
          "    **Took Mirror.**\n"
          "    -> sect191\n"
          "+ [Leave the Mirror.] **Leave the Mirror.** -> sect191\n")],
    48: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: tube loot 5GC + Tekaro Map offer (Backpack, P10 declinable)\n"
          "-> take_gold(5) ->\n"
          "+ {b6_has_map_tekaro == 0 and has_backpack == 1 and pack_used() < 8} [Keep the Map of Tekaro.] **Keep the Map of Tekaro.** ->\n"
          "    ~ b6_has_map_tekaro = 1\n"
          "    **Took Map of Tekaro (Backpack).**\n"
          "    -> s48after\n"
          "+ [Leave the map.] **Leave the map.** -> s48after\n"
          "- (s48after)\n")],
    49: [("str",
          "// TODO(mech-item)\n",
          "// P2: surrender Cess (guard destroys card; P8: loud)\n~ b6_has_cess = 0\n**Lost Cess (guard destroyed).**\n")],
    50: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: lose wager set at 245 (P11 broke-silent)\n~ add_gold(0 - b6_wager)\n{ b6_wager > 0:\n**Lost wager. Pouch: {gold}.**\n}\n~ b6_wager = 0\n")],
    54: [("str",
          "// TODO(mech-item)\n",
          "// P2: END loss already correct\n")],
    55: [("str",
          "// TODO(nav-mech)\n",
          "// P2: FP nav (bribe terms at 9)\n")],
    60: [("str",
          "// TODO(1-link-other)\n",
          "// P2: borrowed Durenese bow, no penalty (return at 103/183; P10: loud)\n~ b6_borrowed_bow = 1\n~ b6_tourney_mod = 0\n**Borrowed Durenese bow (tourney, return after).**\n")],
    62: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gamble win +wager (set at 245, never deducted; P10: Won parity, broke-silent)\n"
          "{ b6_wager > 0:\n"
          "    ~ add_gold(b6_wager)\n"
          "    **Won wager: {b6_wager}GC. Pouch: {gold}.**\n"
          "}\n"
          "~ b6_wager = 0\n")],
    65: [("str",
          "// TODO(mech-item)\n",
          "// P2: Taunor Water +6 via offer (search 24/return 338 kept)\n-> b6_offer_taunor ->\n")],
    68: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP nav, no txn\n")],
    76: [("regex",
          r"// TODO\(mech-gold\)\n(?:// TODO\(mech-item\)\n)?\+ \[[^\n]*?-> sect336\n\+ \[[^\n]*?-> sect138\n",  # Dec 11: shared-draft list para adds mech-item TODO between (B06 sect76 12-item <ul>)
          "// P2: sell gear loop (Short Sword via Sword; plain Bow only; Ring10/Brooch7; P11 BoneSword3) + 2GC gate to stay\n"
          "- (s76sell)\n"
          "+ {weapons ? Sword} [Sell Sword (3GC)] **Sell Sword (3GC)** ->\n"
          "    ~ drop_weapon(Sword)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Sword for 3GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? Dagger} [Sell Dagger (1GC)] **Sell Dagger (1GC)** ->\n"
          "    ~ drop_weapon(Dagger)\n"
          "    ~ add_gold(1)\n"
          "    **Sold Dagger for 1GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? Broadsword} [Sell Broadsword (6GC)] **Sell Broadsword (6GC)** ->\n"
          "    ~ drop_weapon(Broadsword)\n"
          "    ~ add_gold(6)\n"
          "    **Sold Broadsword for 6GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? Mace} [Sell Mace (3GC)] **Sell Mace (3GC)** ->\n"
          "    ~ drop_weapon(Mace)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Mace for 3GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? Warhammer} [Sell Warhammer (5GC)] **Sell Warhammer (5GC)** ->\n"
          "    ~ drop_weapon(Warhammer)\n"
          "    ~ b6_has_bronin = 0\n"
          "    ~ add_gold(5)\n"
          "    **Sold Warhammer for 5GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? Spear} [Sell Spear (4GC)] **Sell Spear (4GC)** ->\n"
          "    ~ drop_weapon(Spear)\n"
          "    ~ add_gold(4)\n"
          "    **Sold Spear for 4GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? Axe} [Sell Axe (2GC)] **Sell Axe (2GC)** ->\n"
          "    ~ drop_weapon(Axe)\n"
          "    ~ add_gold(2)\n"
          "    **Sold Axe for 2GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? Quarterstaff} [Sell Quarterstaff (2GC)] **Sell Quarterstaff (2GC)** ->\n"
          "    ~ drop_weapon(Quarterstaff)\n"
          "    ~ add_gold(2)\n"
          "    **Sold Quarterstaff for 2GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {weapons ? BoneSword} [Sell BoneSword (3GC)] **Sell BoneSword (3GC)** ->\n    ~ drop_weapon(BoneSword)\n    ~ add_gold(3)\n    **Sold BoneSword for 3GC. Pouch: {gold}.**\n    -> s76sell\n+ {b6_has_bow == 1} [Sell Bow (5GC)] **Sell Bow (5GC)** ->\n"
          "    ~ b6_has_bow = 0\n"
          "    ~ add_gold(5)\n"
          "    **Sold Bow for 5GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {b6_has_rubyring == 1} [Sell Ruby Ring (10GC)] **Sell Ruby Ring (10GC)** ->\n"
          "    ~ b6_has_rubyring = 0\n"
          "    ~ add_gold(10)\n"
          "    **Sold Ruby Ring for 10GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {b6_has_silverbrooch == 1} [Sell Silver Brooch (7GC)] **Sell Silver Brooch (7GC)** ->\n"
          "    ~ b6_has_silverbrooch = 0\n"
          "    ~ add_gold(7)\n"
          "    **Sold Silver Brooch for 7GC. Pouch: {gold}.**\n"
          "    -> s76sell\n"
          "+ {gold >= 2} [Done - stay the night] **Done - stay the night.** -> sect336\n"
          "+ [Take your chances with the city watch] **Take your chances with the city watch.** -> sect138\n")],
    88: [("str",
          "// TODO(mech-gold)\n",
          "// P2: loot 5GC\n-> take_gold(5) ->\n")],
    96: [("regex",
          r"\+ \[([^\n]*?-> sect49\n)",
          "// P2: Cess gate (Special from 160/304)\n+ {b6_has_cess == 1} [\\1"),
         ("regex",
          r"\+ \[([^\n]*?-> sect221\n)",
          "+ {b6_has_cess == 0} [\\1"),
         ("str",
          "// TODO(mech-gold)\n",
          "")],
    98: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect275",
          "// P2: weapon shop buy+sell + arrows 2-for-1/4-for-1 (Short Sword via Sword)\n"
          "-> offer_buy_weapon(Broadsword, 7) ->\n"
          "-> offer_buy_weapon(Dagger, 2) ->\n"
          "-> offer_buy_weapon(Warhammer, 6) ->\n"
          "-> offer_buy_weapon(Spear, 5) ->\n"
          "-> offer_buy_weapon(Mace, 4) ->\n"
          "-> offer_buy_weapon(Axe, 3) ->\n"
          "-> offer_buy_weapon(Quarterstaff, 3) ->\n"
          "-> offer_buy_weapon(Sword, 4) ->\n"
          "+ {gold >= 7 and b6_bow_held() == 0} [Buy Bow (7GC)] **Buy Bow (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow.**\n"
          "    -> s98arrows\n"
          "+ [Skip Bow] **Skip Bow.** -> s98arrows\n"
          "- (s98arrows)\n"
          "+ {gold >= 1 and b6_arrows <= 4} [Buy 2 Arrows (1GC)] **Buy 2 Arrows (1GC)** ->\n"
          "    ~ add_gold(0 - 1)\n"
          "    ~ b6_arrows = b6_arrows + 2\n"
          "    **Bought 2 Arrows. Arrows: {b6_arrows}. Pouch: {gold}.**\n"
          "    -> s98arrows\n"
          "+ [Done with arrows] **Done with arrows.** -> s98sell\n"
          "- (s98sell)\n"
          "+ {weapons ? Broadsword} [Sell Broadsword (6GC)] **Sell Broadsword (6GC)** ->\n"
          "    ~ drop_weapon(Broadsword)\n"
          "    ~ add_gold(6)\n"
          "    **Sold Broadsword for 6GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {weapons ? Dagger} [Sell Dagger (1GC)] **Sell Dagger (1GC)** ->\n"
          "    ~ drop_weapon(Dagger)\n"
          "    ~ add_gold(1)\n"
          "    **Sold Dagger for 1GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {weapons ? Warhammer} [Sell Warhammer (5GC)] **Sell Warhammer (5GC)** ->\n"
          "    ~ drop_weapon(Warhammer)\n"
          "    ~ b6_has_bronin = 0\n"
          "    ~ add_gold(5)\n"
          "    **Sold Warhammer for 5GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {weapons ? Spear} [Sell Spear (4GC)] **Sell Spear (4GC)** ->\n"
          "    ~ drop_weapon(Spear)\n"
          "    ~ add_gold(4)\n"
          "    **Sold Spear for 4GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {weapons ? Mace} [Sell Mace (3GC)] **Sell Mace (3GC)** ->\n"
          "    ~ drop_weapon(Mace)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Mace for 3GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {weapons ? Axe} [Sell Axe (2GC)] **Sell Axe (2GC)** ->\n"
          "    ~ drop_weapon(Axe)\n"
          "    ~ add_gold(2)\n"
          "    **Sold Axe for 2GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {weapons ? Quarterstaff} [Sell Quarterstaff (2GC)] **Sell Quarterstaff (2GC)** ->\n"
          "    ~ drop_weapon(Quarterstaff)\n"
          "    ~ add_gold(2)\n"
          "    **Sold Quarterstaff for 2GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {weapons ? Sword} [Sell Sword (3GC)] **Sell Sword (3GC)** ->\n"
          "    ~ drop_weapon(Sword)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Sword for 3GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {b6_has_bow == 1} [Sell Bow (6GC)] **Sell Bow (6GC)** ->\n"
          "    ~ b6_has_bow = 0\n"
          "    ~ add_gold(6)\n"
          "    **Sold Bow for 6GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {b6_arrows >= 4} [Sell 4 Arrows (1GC)] **Sell 4 Arrows (1GC)** ->\n"
          "    ~ b6_arrows = b6_arrows - 4\n"
          "    ~ add_gold(1)\n"
          "    **Sold 4 Arrows for 1GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ [Leave the shop] **Leave the shop.** -> sect275\n")],
    101: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP (RNT P1 kept, rope gated at 24)\n")],
    106: [("str",
           "// TODO(mech-item)\n",
           "// P2: Taunor Water +6 via offer (search 24/return 338 kept)\n-> b6_offer_taunor ->\n")],
    109: [("str",
           "// TODO(mech-item)\n",
           "// P2: Map of Tekaro offer (Backpack, dup guard, P10 declinable)\n"
           "+ {b6_has_map_tekaro == 0 and has_backpack == 1 and pack_used() < 8} [Keep the Map of Tekaro.] **Keep the Map of Tekaro.** ->\n"
           "    ~ b6_has_map_tekaro = 1\n"
           "    **Took Map of Tekaro (Backpack).**\n"
           "    -> sect70\n"
           "+ [Leave the map.] **Leave the map.** -> sect70\n")],
    111: [("str",
           "// TODO(mech-item)\n-> sect77",
           "// P2: Laumspur pouch +4 drink now or store (P8: Laumspur pickup, was Healing alias; P9: swallow print)\n"
           "+ [Swallow the Laumspur now (+4)] **Swallow the Laumspur now (+4).** ->\n"
           "    ~ lw_end = lw_end + 4\n"
           "    { lw_end > lw_end_max:\n"
           "        ~ lw_end = lw_end_max\n"
           "    }\n"
           "    **Restored to {lw_end}/{lw_end_max}.**\n"
           "    -> sect77\n"
           "+ [Place it in your Backpack] **Place it in your Backpack.** ->\n"
           "    -> offer_laumspur_potion_pickup(1) ->\n"
           "    -> sect77\n")],
    112: [("str",
           "// TODO(mech-item)\n",
           "// P2: Taunor Water +6 via offer (search 24/return 338 kept)\n-> b6_offer_taunor ->\n")],
    113: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: gamble loss -wager (set at 245; item FP; P8: Lost wager parity; P11 broke-silent)\n~ add_gold(0 - b6_wager)\n{ b6_wager > 0:\n**Lost wager. Pouch: {gold}.**\n}\n~ b6_wager = 0\n")],
    119: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP lore, no txn\n")],
    123: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect100",
           "// P2: Alether handfuls 3GC, max 3, 1 slot each (swallow P4)\n"
           "- (s123buy)\n"
           "+ {gold >= 3 and b6_alether < 3 and has_backpack == 1 and pack_used() < 8} [Buy Alether handful (3GC)] **Buy Alether handful (3GC)** ->\n"
           "    ~ add_gold(0 - 3)\n"
           "    ~ b6_alether = b6_alether + 1\n"
           "    **Alether handfuls: {b6_alether}.**\n"
           "    -> s123buy\n"
           "+ [Remount and leave.] **Remount and leave.** -> sect100\n")],
    132: [("regex",
           r"\+ \[([^\n]*?-> sect212\n)",
           "// P2: gate Agree on 2 Specials or 20GC (payment at 212; Decline free)\n+ {gold >= 20 or b6_count_specials() >= 2} [\\1"),
          ("str",
           "// TODO(mech-gold)\n",
           "")],
    134: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP toll (Cyrilus brother free; refreshments free downstream)\n")],
    135: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP (gift interrupted at 333, 0GC moves)\n")],
    137: [("regex",
           r"\+ \[([^\n]*?)-> sect332\n",
           "// P2: levy 3GC gated+pay (115 free)\n+ {gold >= 3} [\\1->\n    ~ add_gold(0 - 3)\n    **Paid 3GC. Pouch: {gold}.**\n    -> sect332\n"),
          ("str",
           "// TODO(mech-gold)\n",
           "")],
139: [("str",
         "// TODO(mech-gold)\n// TODO(mech-item)\n",
         "// P2: dead woman loot 11GC + Axe/Dagger + Silver Brooch (Special, mandatory)\n"
         "~ b6_has_silverbrooch = 1\n"
         "**Took Silver Brooch (Special).**\n"
         "-> take_gold(11) ->\n"
         "-> offer_weapon(Axe) ->\n"
         "-> offer_weapon(Dagger) ->\n")],
    141: [("regex",
           r"\+ \[([^\n]*?-> sect340\n)",
           "// P2: fee 2GC + Bow gate (340 own/borrowed, 18 need bow)\n+ {b6_bow_held() == 1} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect18\n)",
           "+ {b6_bow_held() == 0} [\\1"),
          ("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "-> take_gold(-2) ->\n")],
    144: [("str",
           "// TODO(mech-item)\n",
           "// P2: theft lose 1 Backpack item/Meal (P11 empty-guard; B6-aware via P3)\n"
           "~ temp lost144 = remove_one_pack_item()\n"
           "{ lost144 == 0 and meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "    ~ lost144 = 1\n"
           "}\n"
           "{ lost144 == 1:\n**Theft: lost 1 Backpack item/Meal.**\n}\n")],
    145: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect289",
           "// P2: snatch pouch 12GC + Ruby Ring (Special, optional)\n"
           "-> take_gold(12) ->\n"
           "+ [Take Ruby Ring] **Take Ruby Ring.** ->\n"
           "    ~ b6_has_rubyring = 1\n"
           "    **Took Ruby Ring (Special).**\n"
           "    -> sect289\n"
           "+ [Leave Ruby Ring] **Leave Ruby Ring.** -> sect289\n")],
    146: [("str",
           "// TODO(mech-meal)\n",
           "// P2: meal (Hunt free, else Meal or -3)\n"
           "~ temp ate146 = 0\n"
           "{ b6_has_disc(Huntmastery):\n"
           "    ~ ate146 = 2\n"
           "}\n"
           "{ ate146 == 0 and meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "    ~ ate146 = 1\n"
           "}\n"
           "{ ate146 == 0:\n"
           "    ~ lw_end = lw_end - 3\n"
           "    ~ check_death()\n"
           "}\n"
           "{ lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "**Meal check done.**\n")],
    148: [("regex",
           r"\+ \[([^\n]*?-> sect212\n)",
           "// P2: gate Agree on 2 Specials or 20GC (payment at 212; Decline free)\n+ {gold >= 20 or b6_count_specials() >= 2} [\\1"),
          ("str",
           "// TODO(mech-gold)\n",
           "")],
    149: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP goblets (poison at 228/136/84)\n")],
    157: [("str",
           "// TODO(mech-item)\n",
           "// P2: food +1 + up to 2 Meals\n"
           "~ lw_end = lw_end + 1\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}\n"
           "**Ate: +1 END.**\n"
           "-> offer_meals(2) ->\n")],
    158: [("str",
           "// TODO(mech-item)\n",
           "// P2: Small Silver Key (Special, mandatory) + cellar loot (Quarterstaff/Meals3/Mace/Whistle-offer/Rope/Sword; P10 whistle declinable; P11 list)\n"
         "You find a Quarterstaff, enough bread for 3 Meals, a Mace, a Brass Whistle, a Rope, and a Sword.\n"
           "~ b6_has_small_key = 1\n"
           "**Took Small Silver Key (Special, pocket).**\n"
           "-> offer_weapon(Quarterstaff) ->\n"
           "-> offer_meals(3) ->\n"
           "-> offer_weapon(Mace) ->\n"
           "+ {b6_has_whistle == 0} [Take the Brass Whistle.] **Take the Brass Whistle.** ->\n"
           "    ~ b6_has_whistle = 1\n"
           "    **Took Brass Whistle (Special).**\n"
           "    -> s158whistle\n"
           "+ [Leave the whistle.] **Leave the whistle.** -> s158whistle\n"
           "- (s158whistle)\n"
           "-> offer_pack(Rope) ->\n"
           "-> offer_weapon(Sword) ->\n")],
    160: [("str",
           "// TODO(mech-item)\n",
           "// P2: Cess (Special, day-pass)\n~ b6_has_cess = 1\n**Took Cess (Special).**\n")],
    165: [("regex",
           r"\+ \[([^\n]*?)-> sect16\n",
           "// P2: Map 5GC gated+pay (flag set at 16; 262 free)\n+ {gold >= 5} [\\1->\n    ~ add_gold(0 - 5)\n    **Paid 5GC. Pouch: {gold}.**\n    -> sect16\n"),
          ("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "")],
    166: [("str",
           "// TODO(mech-item)\n",
           "// P2: fall lose 2 Backpack items/Meals (P11 empty-guard; B6-aware via P3)\n"
           "~ temp lost166 = 0\n"
           "~ temp r1 = remove_one_pack_item()\n"
           "{ r1 == 1:\n"
           "    ~ lost166 = lost166 + 1\n"
           "}\n"
           "{ r1 == 0 and meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "    ~ lost166 = lost166 + 1\n"
           "}\n"
           "~ temp r2 = remove_one_pack_item()\n"
           "{ r2 == 1:\n"
           "    ~ lost166 = lost166 + 1\n"
           "}\n"
           "{ r2 == 0 and meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "    ~ lost166 = lost166 + 1\n"
           "}\n"
           "{ lost166 > 0:\n**Lost Backpack items in fall.**\n}\n")],
    172: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: mandatory feast 2GC + room 3GC (iron key flavor; P11 broke->91 cards)\n{ gold < 5:\n    -> sect91\n}\n-> take_gold(-2) ->\n-> take_gold(-3) ->\n")],
    175: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP map consult flavor, no gate\n")],
    190: [("str",
           "// TODO(mech-item)\n",
           "// P2: Taunor Water +6 via offer (search 24/return 338 kept)\n-> b6_offer_taunor ->\n")],
    191: [("str",
           "// TODO(mech-meal)\n",
           "// P2: meal (Hunt free, else Meal or -3)\n"
           "~ temp ate191 = 0\n"
           "{ b6_has_disc(Huntmastery):\n"
           "    ~ ate191 = 2\n"
           "}\n"
           "{ ate191 == 0 and meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "    ~ ate191 = 1\n"
           "}\n"
           "{ ate191 == 0:\n"
           "    ~ lw_end = lw_end - 3\n"
           "    ~ check_death()\n"
           "}\n"
           "{ lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "**Meal check done.**\n")],
    193: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP pickup (flag set at 16)\n")],
    200: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP tomb (key assumed, no no-key fallback in book; erasure at 293)\n")],
    202: [("str",
           "// TODO(mech-item)\n",
           "// P2: rest +1 (payment at 17)\n~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n**Rested: +1 END.**\n")],
    204: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP promise (1000GC unpaid flavor)\n")],
    207: [("str",
           "// TODO(mech-item)\n",
           "// P2: Bronin Warhammer via offer (+1 flag)\n-> b6_offer_bronin ->\n")],
    208: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP flask/rapier flavor (P1 combat kept)\n")],
    211: [("regex",
           r"// TODO\(mech-gold\)\n// TODO\(nav-mech\)\n\+ \[[^\n]*?-> sect17\n\+ \[[^\n]*?-> sect104\n",
           "// P2: Map possession gate (auto, not choice)\n{ b6_has_varetta_map == 1:\n    -> sect17\n- else:\n    -> sect104\n}\n")],
    212: [("str",
           "// TODO(mech-item)\n",
           "// P2: horse payment (Silver-Bow vs 20GC vs 2 Specials deferred passthrough)\n"
           "{ b6_212_silver == 1:\n"
           "    ~ b6_has_silverbow = 0\n"
           "    ~ b6_212_silver = 0\n"
           "    **Gave Silver Bow for horse.**\n"
           "    -> sect39\n"
           "}\n"
           "{ gold >= 20:\n"
           "    ~ add_gold(0 - 20)\n"
           "    **Paid 20GC for horse. Pouch: {gold}.**\n"
           "    -> sect39\n"
           "}\n"
           "**Kept bargain (specials-payment deferred).**\n")],
    213: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP goblets (poison at 288/61/84)\n")],
219: [("regex",
           r"// TODO\(mech-gold\)\n\+ \[[^\n]*?-> sect301\n\+ \[[^\n]*?-> sect78\n",
           "// P2: Bow check (301 own/borrowed else 78)\n{ b6_bow_held() == 1:\n    -> sect301\n- else:\n    -> sect78\n}\n")],
    220: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect73",
           "// P2: Vynar donation optional 1/5 (item FP)\n"
           "+ {gold >= 1} [Donate 1 Gold Crown] **Donate 1 Gold Crown.** ->\n"
           "    ~ add_gold(0 - 1)\n"
           "    **Donated 1 Gold Crown. Pouch: {gold}.**\n"
           "    -> sect73\n"
           "+ {gold >= 5} [Donate 5 Gold Crowns] **Donate 5 Gold Crowns.** ->\n"
           "    ~ add_gold(0 - 5)\n"
           "    **Donated 5 Gold Crowns. Pouch: {gold}.**\n"
           "    -> sect73\n"
           "+ [Leave without donating] **Leave without donating.** -> sect73\n")],
    221: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP admit, no mech\n")],
    223: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: lose wager set at 245 (item FP; P11 broke-silent)\n~ add_gold(0 - b6_wager)\n{ b6_wager > 0:\n**Lost wager. Pouch: {gold}.**\n}\n~ b6_wager = 0\n")],
    224: [("regex",
           r"\+ \[([^\n]*?-> sect170\n)",
           "// P2: Bow gate 170 (92/286 free; evade-deferred FP, no combat here)\n+ {b6_bow_held() == 1} [\\1"),
          ("str",
           "// TODO(mech-item)\n// TODO(evade-deferred)\n",
           "")],
    230: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP lore, no txn\n")],
    232: [("regex",
           r"\+ \[([^\n]*?)-> sect219\n",
           "// P2: room 3GC mandatory + eat Backpack in room vs order at 328\n+ {meals > 0} [\\1->\n    ~ meals = meals - 1\n    **Ate 1 Meal. Meals: {meals}.**\n    -> sect219\n"),
          ("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P11: broke->91 cards\n{ gold < 3:\n    -> sect91\n}\n-> take_gold(-3) ->\n")],
    233: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP callback, no mech\n")],
    235: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP consult (gate at 249)\n")],
    245: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: wager 10/5/1/0 (stake, never deducted) + riddle 4-way\n"
           "~ b6_wager = 0\n"
           "- (stake245)\n"
           "+ {gold >= 10} [Wager 10GC] **Wager 10GC.** ->\n"
           "    ~ b6_wager = 10\n"
           "    -> riddle245\n"
           "+ {gold >= 5} [Wager 5GC] **Wager 5GC.** ->\n"
           "    ~ b6_wager = 5\n"
           "    -> riddle245\n"
           "+ {gold >= 1} [Wager 1GC] **Wager 1GC.** ->\n"
           "    ~ b6_wager = 1\n"
           "    -> riddle245\n"
           "+ {gold == 0} [No gold to wager] **No gold to wager.** ->\n"
           "    ~ b6_wager = 0\n"
           "    -> riddle245\n"
           "- (riddle245)\n")],
    246: [("str",
           "// TODO(mech-item)\n",
           "// P2: Taunor Water +6 via offer\n-> b6_offer_taunor ->\n")],
    247: [("regex",
           r"\+ \[([^\n]*?-> sect206\n)",
           "// P2: Div gate 206 (13/102 free)\n+ {b6_has_disc(Divination)} [\\1"),
          ("str",
           "// TODO(mech-item)\n",
           "")],
    248: [("regex",
           r"\+ \[([^\n]*?-> sect322\n)",
           "// P2: Invis gate 322 (201 free)\n+ {b6_has_disc(Invisibility)} [\\1"),
          ("str",
           "// TODO(mech-item)\n",
           "")],
    249: [("regex",
           r"\+ \[([^\n]*?-> sect235\n)",
           "// P2: Tekaro Map gate 235 (269/318/339 free)\n+ {b6_has_map_tekaro == 1} [\\1"),
          ("str",
           "// TODO(nav-mech)\n",
           "")],
    251: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: rest +3 (5GC prepaid at 17; P8: loud)\n~ lw_end = lw_end + 3\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n**Rested: +3 END.**\n")],
    253: [("regex",
           r"\+ \[([^\n]*?)-> sect35\n",
           "// P2: meal auto (Backpack>buy1GC>starve-3, no Hunt) + lodging 3GC gated (54 broke-only P9)\n+ {gold >= 3} [\\1->\n    ~ add_gold(0 - 3)\n    **Paid 3GC lodging. Pouch: {gold}.**\n    -> sect35\n"),
         ("regex",
          r"\+ \[([^\n]*?)-> sect54\n",
          "+ {gold < 3} [\\1-> sect54\n"),
          ("str",
           "// TODO(mech-meal)\n// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(nav-mech)\n",
           "~ temp ate253 = 0\n"
           "{ meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "    ~ ate253 = 1\n"
           "    **Ate 1 Meal. Meals: {meals}.**\n"
           "}\n"
           "{ ate253 == 0 and gold >= 1:\n"
           "    ~ add_gold(0 - 1)\n"
           "    ~ ate253 = 2\n"
           "    **Bought 1 Meal (1GC). Pouch: {gold}.**\n"
           "}\n"
           "{ ate253 == 0:\n"
           "    ~ lw_end = lw_end - 3\n"
           "    ~ check_death()\n"
           "}\n"
           "{ lw_dead:\n"
           "    -> game_over\n"
           "}\n")],
    255: [("str",
           "// TODO(evade-deferred)\n",
           "// P2: FP pre-combat branch (no combat here)\n")],
    258: [("regex",
           r"\+ \[([^\n]*?-> sect283\n)",
           "// P2: Div/Hunt gates 283/164 (97 free; declinable)\n+ {b6_has_disc(Divination)} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect164\n)",
           "+ {b6_has_disc(Huntmastery)} [\\1"),
          ("str",
           "// TODO(mech-gold)\n",
           "")],
    275: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect231",
           "// P2: map shop Sommerlund5/Tekaro4/Luyen3 (Backpack, any subset)\n"
           "- (s275buy)\n"
           "+ {gold >= 5 and b6_has_map_sommerlund == 0 and has_backpack == 1 and pack_used() < 8} [Buy Sommerlund Map (5GC)] **Buy Sommerlund Map (5GC)** ->\n"
           "    ~ add_gold(0 - 5)\n"
           "    ~ b6_has_map_sommerlund = 1\n"
           "    **Bought Sommerlund Map.**\n"
           "    -> s275buy\n"
           "+ {gold >= 4 and b6_has_map_tekaro == 0 and has_backpack == 1 and pack_used() < 8} [Buy Tekaro Map (4GC)] **Buy Tekaro Map (4GC)** ->\n"
           "    ~ add_gold(0 - 4)\n"
           "    ~ b6_has_map_tekaro = 1\n"
           "    **Bought Tekaro Map.**\n"
           "    -> s275buy\n"
           "+ {gold >= 3 and b6_has_map_luyen == 0 and has_backpack == 1 and pack_used() < 8} [Buy Luyen Map (3GC)] **Buy Luyen Map (3GC)** ->\n"
           "    ~ add_gold(0 - 3)\n"
           "    ~ b6_has_map_luyen = 1\n"
           "    **Bought Luyen Map.**\n"
           "    -> s275buy\n"
           "+ [Done] **Done.** -> sect231\n")],
    276: [("str",
           "// TODO(mech-item)\n",
           "// P2: Bronin Warhammer via offer (+1 flag, Nexus path)\n-> b6_offer_bronin ->\n")],
    293: [("str",
           "// TODO(mech-item)\n",
           "// P2: grasp Lorestone, kill Dakomyd, erase Small Silver Key\n~ b6_has_small_key = 0\n~ b6_has_lorestone = 1\n**Grasped Lorestone. Key erased.**\n")],
298: [("regex",
           r"// TODO\(mech-item\)\n// P1: Jakan flag[^\n]*\n~ b6_has_jakan = 1\n~ b6_has_bow = 1\n~ temp roll = roll_rnt\(\)\n.*You pick \{roll\}.*\n-> sect340",
           "// P1: Jakan flag (CS-2 + break-0 deferred P2 tourney; dummy RNT kept P1)\n"
           "// P2: Jakan borrowed (CS-2 tourney, break-0 at 26; dummy removed, expects 24->22; P8: keep P1 marker)\n~ b6_has_jakan = 1\n~ b6_jakan_broken = 0\n~ b6_borrowed_bow = 1\n~ b6_tourney_mod = -2\n**Borrowed Jakan (-2 tourney, 0 breaks).**\n-> sect340")],
    299: [("regex",
           r"\+ \[([^\n]*?-> sect114\n)",
           "// P2: Hunt gate 114 + pay-all gate 161 (gold>=1) + fight 282 free\n+ {b6_has_disc(Huntmastery)} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect161\n)",
           "+ {gold >= 1} [\\1"),
          ("str",
           "// TODO(nav-mech)\n",
           "")],
    300: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: FP nav, no txn\n")],
    304: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: take Cess (Special, 3GC paid at 27)\n~ b6_has_cess = 1\n**Took Cess (Special).**\n")],
    307: [("str",
           "// TODO(mech-meal)\n// TODO(mech-gold)\n// TODO(mech-item)\n-> sect279",
           "// P2: bread 2GC=1 Meal any number + eat or -3 (city, no Hunt; P10: pack gate, no gold waste)\n"
           "- (s307buy)\n"
           "+ {gold >= 2 and has_backpack == 1 and pack_used() < 8} [Buy 1 Meal (2GC)] **Buy 1 Meal (2GC)** ->\n"
           "    ~ add_gold(0 - 2)\n"
           "    ~ add_meals_partial(1)\n"
           "    **Bought 1 Meal (2GC). Pouch: {gold}. Meals: {meals}.**\n"
           "    -> s307buy\n"
           "+ [Done buying] **Done buying.** -> s307meal\n"
           "- (s307meal)\n"
           "{ meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "    **Ate 1 Meal. Meals: {meals}.**\n"
           "    -> sect279\n"
           "}\n"
           "~ lw_end = lw_end - 3\n"
           "~ check_death()\n"
           "{ lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "-> sect279\n")],
    316: [("regex",
           r"\+ \[([^\n]*?-> sect114\n)",
           "// P2: Hunt gate 114 + pay-all gate 161 (gold>=1) + fight 282 free\n+ {b6_has_disc(Huntmastery)} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect161\n)",
           "+ {gold >= 1} [\\1"),
          ("str",
           "// TODO(nav-mech)\n",
           "")],
    322: [("regex",
           r"\+ \[([^\n]*?)-> sect332\n",
           "// P2: toll 10GC gated+pay (evade 72 free; evade-deferred FP)\n+ {gold >= 10} [\\1->\n    ~ add_gold(0 - 10)\n    **Paid 10GC. Pouch: {gold}.**\n    -> sect332\n"),
          ("str",
           "// TODO(mech-gold)\n// TODO(evade-deferred)\n",
           "")],
    328: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: feast 2GC (item FP; P11 broke skip to room hungry)\n{ gold < 2:\n    ~ lw_end = lw_end - 3\n    **No Meal: -3 END.**\n    ~ check_death()\n    { lw_dead:\n        -> game_over\n    }\n    -> sect219\n}\n-> take_gold(-2) ->\n")],
    333: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP interrupted (0GC moves)\n")],
    339: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[[^\n]*?-> sect80\n\+ \[[^\n]*?-> sect90\n",
           "// P2: light auto (Firesphere OR Torch+Tinderbox ->80 else ->90)\n{ special ? Firesphere or (pack ? Torch and pack ? Tinderbox):\n    -> sect80\n- else:\n    -> sect90\n}\n")],
    344: [("str",
           "// TODO(1-link-other)\n// P1: immune-both (threshold-25 deferred P2, win->310)\n~ b6_psi_immune = 1\n-> combat(\"Dakomyd\", 25, 50, 0, 0, 1) ->",
           "// P1: immune-both (threshold-25 deferred P2, win->310)\n"
           "// P2: threshold-25 approx END25 (50-25) win->310 (accurate early-stop P3; P8: keep P1 marker)\n~ b6_psi_immune = 1\n-> combat(\"Dakomyd\", 25, 25, 0, 0, 1) ->")],
    347: [("regex",
           r"\+ \[([^\n]*?-> sect114\n)",
           "// P2: Hunt gate 114 + pay-all 161 + fight 282 free (P11 pay-all gold>=1 twin parity)\n+ {b6_has_disc(Huntmastery)} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect161\n)",
           "// P11: pay-all needs gold (twin 299/316 parity)\n+ {gold >= 1} [\\1"),
          ("str",
           "// TODO(nav-mech)\n",
           "")],
    348: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP hammer lost (Rope kept, no pack change)\n")],
    78: [("str",
          "// TODO(1-link-other)\n// P1: verified (threshold-11 deferred P2, win->180)\n-> combat(\"Roark\", 24, 30, 0, 0, 0) ->",
          "// P1: verified (threshold-11 deferred P2, win->180)\n"
          "// P2: threshold-11 approx END19 (30-11) win->180 (accurate early-stop P3; P8: keep P1 marker)\n-> combat(\"Roark\", 24, 19, 0, 0, 0) ->")],
    92: [("regex",
          r"// TODO\(capped3\)\n// P1: capped3 deferred[^\n]*\n\+ \[[^\n]*?-> sect286\n\+ \[[^\n]*?-> sect77\n\+ \[[^\n]*?-> sect215\n",
          "// P1: capped3 deferred (ev->286 win<=3->77 slow->215; needs win_branch+evade)\n"
          "// P2: pirate capped3 (ev pre-choice + win_branch 3: <=3->77 slow->215; P8: keep P1 marker)\n"
          "+ [Evade combat at any time] **Evade combat at any time.** -> sect286\n"
          "+ [Stand and fight] **Stand and fight.** ->\n"
          "    -> combat_win_branch(\"Deldenian River Pirate\", 17, 23, 0, 3) ->\n"
          "    ~ end_section_healing(1)\n"
          "    ~ check_death()\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "    {\n"
          "    - combat_result == \"dead\":\n"
          "        -> game_over\n"
          "    - combat_result == \"win\":\n"
          "        { b6_win_rounds <= 3:\n"
          "            -> sect77\n"
          "        - else:\n"
          "            -> sect215\n"
          "        }\n"
          "    }\n"
          "    -> sect77\n")],
    252: [("regex",
           r"// P1: Silver Bow prize[^\n]*\n~ b6_has_silverbow = 1\n~ b6_has_bow = 1\n~ temp roll = roll_rnt\(\)\n.*You pick \{roll\}.*\n-> sect33",
           "// P1: Silver Bow prize +3 future Bow RNT (single->33; dummy RNT kept P1, remove P2)\n"
           "// P2: Silver Bow prize +3 (stacks WM+3=+6; dummy removed, expects 24->22; return borrowed; P8: keep P1 marker + Took)\n~ b6_has_silverbow = 1\n~ b6_has_jakan = 0\n~ b6_borrowed_bow = 0\n~ b6_tourney_mod = 0\n**Took Silver Bow (Special, +3 Bow RNT).**\n-> sect33")],
    284: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP item (bet RNT P1 kept)\n")],
    5: [("regex",
         r"\+ \[([^\n]*?-> sect141\n)",
         "// P2: tourney fee 2GC gate (pay at 141; 210 free)\n+ {gold >= 2} [\\1")],
    266: [("str",
           "-> sect93",
           "// P2: ale +1 (capped; P9: loud)\n~ lw_end = lw_end + 1\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n**Drank ale: +1 END.**\n-> sect93")],
    315: [("str",
           "-> sect332",
           "// P2: Mindforce -4 (no Psi-screen branch from 67)\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect332")],
    174: [("str",
           "// TODO(1-link-other)\n",
           "// P2: -5 already correct\n")],
    214: [("str",
           "// TODO(1-link-other)\n",
           "// P2: borrowed bone bow -4CS tourney (return at 103/183; P10: loud)\n~ b6_borrowed_bow = 1\n~ b6_tourney_mod = -4\n**Borrowed bone bow (-4 tourney, return after).**\n")],
    222: [("str",
           "// TODO(1-link-other)\n",
           "// P2: -12 already correct\n")],
    313: [("str",
           "// TODO(1-link-other)\n",
           "// P2: -8 already correct\n")],
26: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP arrows (not erased per source; Jakan-0 trap P1 kept)\n"),
         ("str",
          "~ lw_end = b6_saved_end\n~ lw_end_max = b6_saved_max\n",
          "~ lw_end = b6_saved_end\n~ lw_end_max = b6_saved_max\n~ b6_tourney_mod = 0\n")],
    37: [("str",
          "// TODO(mech-item)\n// P1: verified (ev->279 win->8; pre-12 deferred P2)\n-> combat(\"Chanda the Taxidermist\", 17, 24, 1, 0, 0) ->",
          "// P2: pre-12 acid (ev->279 win->8)\n~ lw_end = lw_end - 12\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P1: verified (ev->279 win->8; pre-12 deferred P2)\n-> combat(\"Chanda the Taxidermist\", 17, 24, 1, 0, 0) ->")],
    72: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP (RNT P1 kept)\n")],
    124: [("regex",
           r"\+ \[([^\n]*?-> sect59\n)",
           "// P2: Riverboat Ticket gate (Special from 10)\n+ {special ? Ticket} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect290\n)",
           "+ {special ? Ticket == 0} [\\1"),
          ("str",
           "// TODO(nav-mech)\n",
           "")],
    129: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP death (disarm moot, game_over)\n")],
    136: [("str",
           "// TODO(mech-item)\n",
           "// P2: FP lore (gallowbrush aroma, no txn)\n")],
    290: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP lore (gold-hungry flavor, no txn)\n")],
    317: [("str",
           "// TODO(mech-gold)\n",
           "// P2: FP armor (black-and-gold flavor; RNT P1 kept)\n")],
    332: [("regex",
           r"\+ \[([^\n]*?-> sect91\n)",
           "// P2: broke91 (gold==0) + Path/Div346 (gold>=1) + food172/bar232 (P11 5/3, was 1)\n+ {gold == 0} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect346\n)",
           "+ {gold >= 1 and (b6_has_disc(Pathsmanship) or b6_has_disc(Divination))} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect172\n)",
           "+ {gold >= 5} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect232\n)",
           "+ {gold >= 3} [\\1"),
          ("str",
           "// TODO(nav-mech)\n",
           "")],
    164: [("str",
           '-> combat_temp("Armoured Assassin", 24, 26, 0, 0, 0, delta164, 99) ->',
           "// P2: pre-2 grazed\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
           '-> combat_temp("Armoured Assassin", 24, 26, 0, 0, 0, delta164, 99) ->')],
    282: [("str",
           '-> combat("Backstabbers", 18, 25, 0, 0, 0) ->',
           "// P2: pre-1 grazed\n~ lw_end = lw_end - 1\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
           '-> combat("Backstabbers", 18, 25, 0, 0, 0) ->')],
    45: [("regex",
          r"\+ \[([^\n]*?)-> sect212\n",
          "// P2: Silver Bow gate (set 212 flag; 148 free)\n+ {b6_has_silverbow == 1} [\\1->\n    ~ b6_212_silver = 1\n    -> sect212\n")],
    103: [("str",
           "-> sect33",
           "// P2: return borrowed bow (leave owned; P10: loud if borrowed)\n{ b6_borrowed_bow == 1 or b6_has_jakan == 1:\n    **Returned borrowed bow.**\n}\n~ b6_borrowed_bow = 0\n~ b6_has_jakan = 0\n~ b6_tourney_mod = 0\n-> sect33")],
    183: [("str",
           "-> sect33",
           "// P2: return borrowed bow (leave owned; P10: loud if borrowed)\n{ b6_borrowed_bow == 1 or b6_has_jakan == 1:\n    **Returned borrowed bow.**\n}\n~ b6_borrowed_bow = 0\n~ b6_has_jakan = 0\n~ b6_tourney_mod = 0\n-> sect33")],
    335: [("str",
           "-> sect33",
           "// P2: Jakan broke (clear borrowed; P10: loud)\n**Jakan broke! Tournament lost.**\n~ b6_has_jakan = 0\n~ b6_jakan_broken = 1\n~ b6_borrowed_bow = 0\n~ b6_tourney_mod = 0\n-> sect33")],
    18: [("regex",
          r"\+ \[([^\n]*?-> sect205\n)",
          "// P2: Hunt gate 205 (298/214/60 free)\n+ {b6_has_disc(Huntmastery)} [\\1")],
    22: [("regex",
          r"\+ \[([^\n]*?-> sect41\n)",
          "// P2: Div gate 41 (151/289 free)\n+ {b6_has_disc(Divination)} [\\1")],
    39: [("regex",
          r"\+ \[([^\n]*?-> sect117\n)",
          "// P2: Path gate 117 (143/241 free)\n+ {b6_has_disc(Pathsmanship)} [\\1")],
    63: [("regex",
          r"\+ \[([^\n]*?-> sect162\n)",
          "// P2: Hunt gate 162 (278 free; declinable, fuzz-safe)\n+ {b6_has_disc(Huntmastery)} [\\1")],
    67: [("regex",
          r"\+ \[([^\n]*?-> sect255\n)",
          "// P2: PsiScreen gate 255 (315 free; declinable)\n+ {b6_has_disc(PsiScreen)} [\\1")],
    73: [("regex",
          r"\+ \[([^\n]*?-> sect173\n)",
          "// P2: Curing gate 173 (337/191 free)\n+ {b6_has_disc(Curing)} [\\1")],
    89: [("regex",
          r"\+ \[([^\n]*?-> sect7\n)",
          "// P2: Div gate 7 (258 free; declinable)\n+ {b6_has_disc(Divination)} [\\1")],
    94: [("regex",
          r"\+ \[([^\n]*?-> sect208\n)",
          "// P2: Div/Hunt OR gate 208 (37 free; declinable)\n+ {b6_has_disc(Divination) or b6_has_disc(Huntmastery)} [\\1")],
    171: [("str",
           "~ lw_end = lw_end - 1\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect249",
           "// P2: Nexus negates cold -1\n{ b6_has_disc(Nexus) == 0:\n    ~ lw_end = lw_end - 1\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n}\n-> sect249")],
    228: [("regex",
           r"\+ \[([^\n]*?-> sect136\n)",
           "// P2: Curing gate 136 (84 free; declinable)\n+ {b6_has_disc(Curing)} [\\1")],
    259: [("regex",
           r"\+ \[([^\n]*?-> sect186\n)",
           "// P2: Nexus/PsiSurge OR gate 186 (156 free; declinable)\n+ {b6_has_disc(Nexus) or b6_has_disc(PsiSurge)} [\\1")],
    262: [("regex",
           r"\+ \[([^\n]*?-> sect58\n)",
           "// P2: Div gate 58 (116/105 free)\n+ {b6_has_disc(Divination)} [\\1")],
    272: [("regex",
           r"\+ \[([^\n]*?-> sect250\n)",
           "// P2: Curing gate 250 (342/100 free)\n+ {b6_has_disc(Curing)} [\\1")],
    280: [("regex",
           r"\+ \[([^\n]*?-> sect42\n)",
           "// P2: Curing optional 42 (70 free)\n+ {b6_has_disc(Curing)} [\\1")],
    286: [("regex",
           r"\+ \[([^\n]*?-> sect314\n)",
           "// P2: Hunt gate 314 (142 free; declinable)\n+ {b6_has_disc(Huntmastery)} [\\1")],
    288: [("regex",
           r"\+ \[([^\n]*?-> sect61\n)",
           "// P2: Curing gate 61 (84 free; declinable)\n+ {b6_has_disc(Curing)} [\\1")],
    305: [("regex",
           r"\+ \[([^\n]*?-> sect122\n)",
           "// P2: Div gate 122 (217/169 free)\n+ {b6_has_disc(Divination)} [\\1")],
    306: [("str",
           "~ lw_end = lw_end - 1\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect249",
           "// P2: Nexus negates cold -1\n{ b6_has_disc(Nexus) == 0:\n    ~ lw_end = lw_end - 1\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n}\n-> sect249")],
    32: [("regex",
           r"\+ \[([^\n]*?-> sect4\n)",
           "// P2: Draw needs weapon/Bow/Sword (P11, 318 parity)\n+ {LIST_COUNT(weapons) > 0 or b6_has_bow == 1 or has_sommerswerd() == 1} [\\1")],
    318: [("regex",
           r"\+ \[([^\n]*?-> sect32\n)",
           "// P2: Animal gate 32 (349/4 free; P11 Draw needs weapon/Bow/Sword)\n+ {b6_has_disc(AnimalControl)} [\\1"),
          ("regex",
           r"\+ \[([^\n]*?-> sect4\n)",
           "// P11: Draw needs weapon/Bow/Sword\n+ {LIST_COUNT(weapons) > 0 or b6_has_bow == 1 or has_sommerswerd() == 1} [\\1")],
    320: [("regex",
           r"\+ \[([^\n]*?-> sect195\n)",
           "// P2: Path/Div OR gate 195 (226/127 free)\n+ {b6_has_disc(Pathsmanship) or b6_has_disc(Divination)} [\\1")],
    324: [("regex",
           r"\+ \[([^\n]*?-> sect208\n)",
           "// P2: Div/Hunt OR gate 208 (37 free; declinable)\n+ {b6_has_disc(Divination) or b6_has_disc(Huntmastery)} [\\1")],
    326: [("regex",
           r"\+ \[([^\n]*?-> sect216\n)",
           "// P2: Curing gate 216 (46 free; declinable)\n+ {b6_has_disc(Curing)} [\\1")],
    341: [("regex",
           r"\+ \[([^\n]*?-> sect131\n)",
           "// P2: Solaris circle gate 131 (44 free; declinable)\n+ {b6_has_disc(Invisibility) and b6_has_disc(Huntmastery) and b6_has_disc(Pathsmanship)} [\\1")],
    13: [("regex",
           r"\+ \[[^\n]*?-> sect56\n",
           "// P2: Bow gate 56 (P9; needs Bow+Arrow per source)\n+ {b6_bow_held() == 1 and b6_arrows > 0} [Use Bow (with Arrow).] **Use Bow (with Arrow).** -> sect56\n")],
    74: [("regex",
           r"\+ \[[^\n]*?-> sect20\n",
           "// P2: Bow gate 20 (P9; ambush needs Bow+Arrow per source)\n+ {b6_bow_held() == 1 and b6_arrows > 0} [Ambush them as they ride past (Bow with Arrow).] **Ambush them as they ride past (Bow with Arrow).** -> sect20\n")],
    169: [("regex",
           r"\+ \[[^\n]*?-> sect65\n",
           "// P2: Fire circle gate 65 (WM+Hunt per source; P9; stray paren fixed)\n+ {b6_has_disc(Weaponmastery) and b6_has_disc(Huntmastery)} [You possess Weaponmastery and Huntmastery.] **You possess Weaponmastery and Huntmastery.** -> sect65\n")],
    196: [("regex",
           r"\+ \[[^\n]*?-> sect20\n",
           "// P2: Bow gate 20 (P9; ambush needs Bow+Arrow per source)\n+ {b6_bow_held() == 1 and b6_arrows > 0} [Ambush them as they ride past (Bow with Arrow).] **Ambush them as they ride past (Bow with Arrow).** -> sect20\n")],
    227: [("regex",
           r"\+ \[[^\n]*?-> sect20\n",
           "// P2: Bow gate 20 (P9; open fire needs Bow+Arrow per source)\n+ {b6_bow_held() == 1 and b6_arrows > 0} [Open fire as they rush past (Bow with Arrow).] **Open fire as they rush past (Bow with Arrow).** -> sect20\n")],
    273: [("regex",
           r"\+ \[([^\n]*?)-> sect304\n",
           "// P2: Cess 3GC gated+pay (P9; mirrors 27)\n+ {gold >= 3} [\\1->\n    ~ add_gold(0 - 3)\n    **Paid 3GC. Pouch: {gold}.**\n    -> sect304\n")],
    330: [("regex",
           r"\+ \[[^\n]*?-> sect20\n",
           "// P2: Bow gate 20 (P9; ambush needs Bow+Arrow per source)\n+ {b6_bow_held() == 1 and b6_arrows > 0} [Ambush them as they ride past (Bow with Arrow).] **Ambush them as they ride past (Bow with Arrow).** -> sect20\n")],
    334: [("regex",
           r"\+ \[[^\n]*?-> sect209\n",
           "// P2: Bow gate 209 (P9; needs Bow+Arrow per source)\n+ {b6_bow_held() == 1 and b6_arrows > 0} [Use Bow (with Arrow).] **Use Bow (with Arrow).** -> sect209\n")],
}


def split_pass(errors):
    """Continue-split sect1 (after 3rd prose, 6 paras 3+3, B2-350 pattern)."""
    targets = {1: 3}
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
        for sid, nprose in targets.items():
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
                    if len(prose_idxs) >= nprose:
                        break
            if len(prose_idxs) < nprose:
                errors.append(f"sect{sid} missing prose for split (want {nprose})")
                continue
            cont = f"cont{sid}"
            insert = (f"{SPLIT_MARKER} (Continue paging, 0 sect diverts)\n"
                      f"+ [Continue.] **Continue.**<br> -> {cont}\n"
                      f"- ({cont})\n")
            lines.insert(prose_idxs[nprose - 1] + 1, insert)
            new_knot = "".join(lines)
            if sid == 1 and not all(f"-> sect{t}" in new_knot for t in (308, 137, 225)):
                errors.append("sect1 split broke diverts 308/137/225")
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
PATCHES.setdefault(2, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 06 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p2: patched={len(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    # P10: Bow6/169 gate verify (P9 fragile-regex guard; gates must persist).
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid in (13, 74, 196, 227, 330, 334):
        if "b6_bow_held() == 1 and b6_arrows > 0" not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} Bow+Arrow gate missing (P9 drift)")
    _k169 = _tables.get(169, "")
    if "b6_has_disc(Weaponmastery)" not in _k169 or "b6_has_disc(Huntmastery)" not in _k169:
        errors.append("sect169 Fire gate missing (P9 drift)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
