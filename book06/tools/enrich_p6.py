#!/usr/bin/env python3
"""P6 ills/small + review1 (END-revert/labels/Bow-honesty) for Book 6 (idempotent).

Ills: 23 small-figure placements (14 unique small1-14.png, reused) via
figure-position insertion (para-count, prose-free) + PNG copy to build/full.
20 large ills (ill1-20) already via draft figure capture; map.png skipped v1
(B1-5 parity). Cover EPUB 480x800 via draft; package_media packs 20+14+cover+thumb.

Review1 (P5 leftovers, minimal generic-safe):
- 212: Helmet/Chainmail/Waistcoat give reverts auto-END via b6_remove_* (+prints).
- 76/98: Sword sell labels per source (Short Sword folded, +1GC generosity noted).
- 98: BoneSword sell + Bow-swap (9th, parity with b6_offer_buy_weapon).
- Bow: field legs honesty (A Bow -> Fire Bow (with Arrow); fallbacks No Bow or Arrows).
- WM pretty deferred (no string-concat precedent, cosmetic; raw WMAxe kept).
- Danger/notice/bold verify only (P5 PASS, no re-patch).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book06/rules.ink P6 (b6_remove_helmet/chainmail/waistcoat) before inklecate.

Idempotent: knots already containing `// P6:` skip explicit ops; small pass
skips knots containing small IMAGE. Fails loudly (exit 1) if any pattern missing.

P8: small_pass skips === header (was prose, off-by-one 23 placements).

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import filecmp
import shutil
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK06 = HERE.parent
FULL = BOOK06 / "build" / "full"
CHUNKS = book_paths(BOOK06).chunks
RULES = BOOK06 / "rules.ink"

MARKER = "// P6:"

# Small figures: sid -> (small file, fig_after Kth prose para, source-verified).
# K counts non-code ink prose lines (Signpost/RNT remnants after figure, so K stable).
SMALL_MAP = {
    1: ("small8.png", 5),
    5: ("small3.png", 3),
    6: ("small4.png", 4),
    15: ("small2.png", 1),
    73: ("small11.png", 1),
    79: ("small12.png", 1),
    87: ("small2.png", 1),
    119: ("small13.png", 2),
    125: ("small10.png", 1),
    126: ("small14.png", 1),
    135: ("small12.png", 1),
    139: ("small1.png", 1),
    144: ("small8.png", 2),
    167: ("small10.png", 1),
    202: ("small8.png", 1),
    204: ("small9.png", 2),
    211: ("small5.png", 2),
    230: ("small13.png", 3),
    247: ("small11.png", 1),
    251: ("small8.png", 2),
    256: ("small10.png", 1),
    300: ("small6.png", 1),
    341: ("small7.png", 1),
}

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P6:`.
PATCHES = {
    212: [
        ("str",
         "+ {special ? Helmet} [Give Helmet (1/2)] **Give Helmet (1/2).** ->\n    ~ special -= Helmet\n    **Gave Helmet (1/2).**\n    -> s212pick2",
         "// P6: Helmet give reverts +2END (1/2, Veteran auto-END parity)\n"
         "+ {special ? Helmet} [Give Helmet (1/2)] **Give Helmet (1/2).** ->\n"
         "    ~ b6_remove_helmet()\n"
         "    **Gave Helmet (1/2, -2 END).**\n"
         "    -> s212pick2"),
        ("str",
         "+ {special ? Chainmail} [Give Chainmail (1/2)] **Give Chainmail (1/2).** ->\n    ~ special -= Chainmail\n    **Gave Chainmail (1/2).**\n    -> s212pick2",
         "// P6: Chainmail give reverts +4END (1/2, Veteran auto-END parity)\n"
         "+ {special ? Chainmail} [Give Chainmail (1/2)] **Give Chainmail (1/2).** ->\n"
         "    ~ b6_remove_chainmail()\n"
         "    **Gave Chainmail (1/2, -4 END).**\n"
         "    -> s212pick2"),
        ("str",
         "+ {special ? Waistcoat} [Give Waistcoat (1/2)] **Give Waistcoat (1/2).** ->\n    ~ special -= Waistcoat\n    **Gave Waistcoat (1/2).**\n    -> s212pick2",
         "// P6: Waistcoat give reverts +2END (1/2, b6_add_waistcoat inverse)\n"
         "+ {special ? Waistcoat} [Give Waistcoat (1/2)] **Give Waistcoat (1/2).** ->\n"
         "    ~ b6_remove_waistcoat()\n"
         "    **Gave Waistcoat (1/2, -2 END).**\n"
         "    -> s212pick2"),
        ("str",
         "+ {special ? Helmet} [Give Helmet (2/2)] **Give Helmet (2/2).** ->\n    ~ special -= Helmet\n    **Gave Helmet (2/2).**\n    -> sect39",
         "// P6: Helmet give reverts +2END (2/2)\n"
         "+ {special ? Helmet} [Give Helmet (2/2)] **Give Helmet (2/2).** ->\n"
         "    ~ b6_remove_helmet()\n"
         "    **Gave Helmet (2/2, -2 END).**\n"
         "    -> sect39"),
        ("str",
         "+ {special ? Chainmail} [Give Chainmail (2/2)] **Give Chainmail (2/2).** ->\n    ~ special -= Chainmail\n    **Gave Chainmail (2/2).**\n    -> sect39",
         "// P6: Chainmail give reverts +4END (2/2)\n"
         "+ {special ? Chainmail} [Give Chainmail (2/2)] **Give Chainmail (2/2).** ->\n"
         "    ~ b6_remove_chainmail()\n"
         "    **Gave Chainmail (2/2, -4 END).**\n"
         "    -> sect39"),
        ("str",
         "+ {special ? Waistcoat} [Give Waistcoat (2/2)] **Give Waistcoat (2/2).** ->\n    ~ special -= Waistcoat\n    **Gave Waistcoat (2/2).**\n    -> sect39",
         "// P6: Waistcoat give reverts +2END (2/2)\n"
         "+ {special ? Waistcoat} [Give Waistcoat (2/2)] **Give Waistcoat (2/2).** ->\n"
         "    ~ b6_remove_waistcoat()\n"
         "    **Gave Waistcoat (2/2, -2 END).**\n"
         "    -> sect39"),
    ],
    76: [("str",
          "+ {weapons ? Sword} [Sell Sword (3GC)] **Sell Sword (3GC)** ->\n    ~ drop_weapon(Sword)\n    ~ add_gold(3)\n    **Sold Sword for 3GC. Pouch: {gold}.**\n    -> s76sell",
          "// P6: Sword sell covers Short Sword per source (Short 2GC vs Sword 3GC, paid as Sword +1GC generosity, no Short item)\n"
          "+ {weapons ? Sword} [Sell Sword or Short Sword (3GC)] **Sell Sword or Short Sword (3GC)** ->\n"
          "    ~ drop_weapon(Sword)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Sword for 3GC. Pouch: {gold}.**\n"
          "    -> s76sell")],
    98: [("str",
          "+ {weapons ? Sword} [Sell Sword (3GC)] **Sell Sword (3GC)** ->\n    ~ drop_weapon(Sword)\n    ~ add_gold(3)\n    **Sold Sword for 3GC. Pouch: {gold}.**\n    -> s98sell",
          "// P6: Sword sell covers Short Sword per source (Short buy3-1=2GC vs Sword buy4-1=3GC, +1GC generosity)\n"
          "+ {weapons ? Sword} [Sell Sword or Short Sword (3GC)] **Sell Sword or Short Sword (3GC)** ->\n"
          "    ~ drop_weapon(Sword)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Sword for 3GC. Pouch: {gold}.**\n"
          "    -> s98sell"),
         ("str",
          "+ {b6_has_bow == 1} [Sell Bow (6GC)] **Sell Bow (6GC)** ->",
          "// P6: BoneSword sell via Sword parity (B3 carry, no source price, buy4-1=3GC)\n"
          "+ {weapons ? BoneSword} [Sell BoneSword (3GC)] **Sell BoneSword (3GC)** ->\n"
          "    ~ drop_weapon(BoneSword)\n"
          "    ~ add_gold(3)\n"
          "    **Sold BoneSword for 3GC. Pouch: {gold}.**\n"
          "    -> s98sell\n"
          "+ {b6_has_bow == 1} [Sell Bow (6GC)] **Sell Bow (6GC)** ->"),
         ("str",
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Broadsword} [Buy Bow, swap Broadsword (7GC)] **Buy Bow, swap Broadsword (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Broadsword)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Broadsword.**\n"
          "    -> s98arrows\n"
          "+ [Skip Bow] **Skip Bow.** -> s98arrows",
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Broadsword} [Buy Bow, swap Broadsword (7GC)] **Buy Bow, swap Broadsword (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Broadsword)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Broadsword.**\n"
          "    -> s98arrows\n"
          "// P6: BoneSword Bow-swap (9th, parity with b6_offer_buy_weapon)\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? BoneSword} [Buy Bow, swap BoneSword (7GC)] **Buy Bow, swap BoneSword (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(BoneSword)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped BoneSword.**\n"
          "    -> s98arrows\n"
          "+ [Skip Bow] **Skip Bow.** -> s98arrows"),
         ("str",
          "// P5: Bow-aware buys (total<2 + swap-Bow via b6_offer_buy_weapon)\n-> b6_offer_buy_weapon(Broadsword, 7) ->",
          "// P6: pre-sell loop (P11 sell-before-buy, broke-with-gear can fund buys; mirrors s98sell + BoneSword)\n"
          "- (s98sell_pre)\n"
          "+ {weapons ? Broadsword} [Sell Broadsword (6GC)] **Sell Broadsword (6GC)** ->\n"
          "    ~ drop_weapon(Broadsword)\n"
          "    ~ add_gold(6)\n"
          "    **Sold Broadsword for 6GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? Dagger} [Sell Dagger (1GC)] **Sell Dagger (1GC)** ->\n"
          "    ~ drop_weapon(Dagger)\n"
          "    ~ add_gold(1)\n"
          "    **Sold Dagger for 1GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? Warhammer} [Sell Warhammer (5GC)] **Sell Warhammer (5GC)** ->\n"
          "    ~ drop_weapon(Warhammer)\n"
          "    ~ b6_has_bronin = 0\n"
          "    ~ add_gold(5)\n"
          "    **Sold Warhammer for 5GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? Spear} [Sell Spear (4GC)] **Sell Spear (4GC)** ->\n"
          "    ~ drop_weapon(Spear)\n"
          "    ~ add_gold(4)\n"
          "    **Sold Spear for 4GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? Mace} [Sell Mace (3GC)] **Sell Mace (3GC)** ->\n"
          "    ~ drop_weapon(Mace)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Mace for 3GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? Axe} [Sell Axe (2GC)] **Sell Axe (2GC)** ->\n"
          "    ~ drop_weapon(Axe)\n"
          "    ~ add_gold(2)\n"
          "    **Sold Axe for 2GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? Quarterstaff} [Sell Quarterstaff (2GC)] **Sell Quarterstaff (2GC)** ->\n"
          "    ~ drop_weapon(Quarterstaff)\n"
          "    ~ add_gold(2)\n"
          "    **Sold Quarterstaff for 2GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? Sword} [Sell Sword or Short Sword (3GC)] **Sell Sword or Short Sword (3GC)** ->\n"
          "    ~ drop_weapon(Sword)\n"
          "    ~ add_gold(3)\n"
          "    **Sold Sword for 3GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {weapons ? BoneSword} [Sell BoneSword (3GC)] **Sell BoneSword (3GC)** ->\n"
          "    ~ drop_weapon(BoneSword)\n"
          "    ~ add_gold(3)\n"
          "    **Sold BoneSword for 3GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {b6_has_bow == 1} [Sell Bow (6GC)] **Sell Bow (6GC)** ->\n"
          "    ~ b6_has_bow = 0\n"
          "    ~ add_gold(6)\n"
          "    **Sold Bow for 6GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ {b6_arrows >= 4} [Sell 4 Arrows (1GC)] **Sell 4 Arrows (1GC)** ->\n"
          "    ~ b6_arrows = b6_arrows - 4\n"
          "    ~ add_gold(1)\n"
          "    **Sold 4 Arrows for 1GC. Pouch: {gold}.**\n"
          "    -> s98sell_pre\n"
          "+ [Done selling - buy weapons] **Done selling - buy weapons.** -> s98buys\n"
          "- (s98buys)\n"
          "// P5: Bow-aware buys (total<2 + swap-Bow via b6_offer_buy_weapon)\n-> b6_offer_buy_weapon(Broadsword, 7) ->")],
    85: [("str",
          "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect178",
          "// P6: Bow+Arrow honesty (178 field shot needs Arrow per equipmnt)\n"
          "+ {b6_bow_held() == 1 and b6_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect178"),
         ("str",
          "+ [Mount your horse and give chase.] **Mount your horse and give chase.** -> sect39",
          "// P6: fallback honesty (P9: align to 153)\n"
          "+ [No Bow or Arrows, mount and give chase.] **No Bow or Arrows, mount and give chase.** -> sect39")],
    153: [("str",
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect178",
           "// P6: Bow+Arrow honesty (178 field shot needs Arrow)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect178"),
          ("str",
           "+ [Do not have a Bow and have to mount your horse and give chase.] **Do not have a Bow and have to mount your horse and give chase.** -> sect39",
           "// P6: fallback honesty (covers Bow-no-Arrow too)\n"
           "+ [No Bow or Arrows, mount and give chase.] **No Bow or Arrows, mount and give chase.** -> sect39")],
    162: [("str",
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect198",
           "// P6: Bow+Arrow honesty (198 field shot needs Arrow)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect198"),
          ("str",
           "+ [Do not have a Bow.] **Do not have a Bow.** -> sect343",
           "// P6: fallback honesty (covers Bow-no-Arrow too)\n"
           "+ [No Bow or Arrows.] **No Bow or Arrows.** -> sect343")],
    278: [("str",
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect198",
           "// P6: Bow+Arrow honesty (198 field shot needs Arrow)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [Fire Bow (with Arrow).] **Fire Bow (with Arrow).** -> sect198"),
          ("str",
           "+ [Do not have a Bow.] **Do not have a Bow.** -> sect343",
           "// P6: fallback honesty (covers Bow-no-Arrow too)\n"
           "+ [No Bow or Arrows.] **No Bow or Arrows.** -> sect343")],
    224: [("str",
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [Use it.] **Use it.** -> sect170",
           "// P6: Bow+Arrow honesty (170 field shot needs Arrow)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [Use Bow (with Arrow).] **Use Bow (with Arrow).** -> sect170")],
    132: [("str",
           "+ [Do not wish to, agree to his proposal.] **Do not wish to, agree to his proposal.** -> sect176",
           "// P6: typo fix (P9: cannot-or-wish per source)\n"
           "+ [Cannot or do not wish to agree to his proposal.] **Cannot or do not wish to agree to his proposal.** -> sect176")],
    148: [("str",
           "+ [Do not wish to, agree to his proposal.] **Do not wish to, agree to his proposal.** -> sect176",
           "// P6: typo fix (P9: cannot-or-wish per source)\n"
           "+ [Cannot or do not wish to agree to his proposal.] **Cannot or do not wish to agree to his proposal.** -> sect176")],
    341: [("str",
           "+ {b6_has_disc(Invisibility) and b6_has_disc(Huntmastery) and b6_has_disc(Pathsmanship)} [You possess the Magnakai Disciplines of Invisibility, Huntmastery, and Pathsmanship).] **You possess the Magnakai Disciplines of Invisibility, Huntmastery, and Pathsmanship).** -> sect131",
           "// P6: Solaris label shorten (P9: stray paren fixed, matches 169)\n"
           "+ {b6_has_disc(Invisibility) and b6_has_disc(Huntmastery) and b6_has_disc(Pathsmanship)} [You possess Invisibility, Huntmastery, and Pathsmanship.] **You possess Invisibility, Huntmastery, and Pathsmanship.** -> sect131")],
    245: [("str",
           "    ~ b6_wager = 10\n    -> riddle245",
           "    // P6: wager loud (P9)\n    ~ b6_wager = 10\n    **Wager noted: 10GC.**\n    -> riddle245"),
         ("str",
           "    ~ b6_wager = 5\n    -> riddle245",
           "    ~ b6_wager = 5\n    **Wager noted: 5GC.**\n    -> riddle245"),
         ("str",
           "    ~ b6_wager = 1\n    -> riddle245",
           "    ~ b6_wager = 1\n    **Wager noted: 1GC.**\n    -> riddle245"),
         ("str",
           "+ {gold == 0} [No gold to wager] **No gold to wager.** ->\n    ~ b6_wager = 0\n    -> riddle245",
           "+ {gold == 0} [No gold to wager] **No gold to wager.** ->\n    ~ b6_wager = 0\n    **No wager (broke).**\n    -> riddle245")],
    9: [
         ("str",
          "+ [Do not wish to pay so large a sum and wish to try to ride past them.] **Do not wish to pay so large a sum and wish to try to ride past them.** -> sect261",
          "// P6: label core-action (P10 ride-past)\n"
          "+ [Ride past them without paying.] **Ride past them without paying.** -> sect261"),
         ("str",
          "+ [Refuse politely their offer and attempt to enter the town by the north gate.] **Refuse politely their offer and attempt to enter the town by the north gate.** -> sect137",
          "// P6: label core-action (P10 north-gate)\n"
          "+ [Enter by the north gate.] **Enter by the north gate.** -> sect137"),
    ],
    137: [
         ("str",
          "+ [Do not wish to pay the tax and wish to try to ride past the guard.] **Do not wish to pay the tax and wish to try to ride past the guard.** -> sect115",
          "// P6: label core-action (P10 ride-past)\n"
          "+ [Ride past the guard without paying.] **Ride past the guard without paying.** -> sect115"),
    ],
    86: [
         ("str",
          "+ [Do not wish to ask them anything and would rather leave.] **Do not wish to ask them anything and would rather leave.** -> sect70",
          "// P6: label core-action (P10 leave)\n"
          "+ [Leave without asking.] **Leave without asking.** -> sect70"),
    ],
    73: [
         ("str",
          "+ [Do not wish to help the man.] **Do not wish to help the man.** -> sect191",
          "// P6: label verb (P10 leave-man)\n"
          "+ [Leave the man.] **Leave the man.** -> sect191"),
    ],
    45: [
         ("str",
          "+ [Do not wish to part with your Silver Bow.] **Do not wish to part with your Silver Bow.** -> sect148",
          "// P6: label verb (P10 keep-bow)\n"
          "+ [Keep the Silver Bow.] **Keep the Silver Bow.** -> sect148"),
    ],
    199: [
         ("str",
          "+ [Do not wish to gamble.] **Do not wish to gamble.** -> sect253",
          "// P6: label verb (P10 decline-gamble)\n"
          "+ [Decline to gamble.] **Decline to gamble.** -> sect253"),
    ],
    133: [
         ("str",
          "+ [Ask the Ogrons if you can use one of their pontoons to row across to the Hell-hole.] **Ask the Ogrons if you can use one of their pontoons to row across to the Hell-hole.** -> sect179",
          "// P6: label shorten 83c (P10 pontoon)\n"
          "+ [Ask to borrow a pontoon to cross.] **Ask to borrow a pontoon to cross.** -> sect179"),
    ],
    332: [
         ("str",
          "+ {gold == 0} [Do not have any Gold Crowns.] **Do not have any Gold Crowns.** -> sect91",
          "// P6: label shorten (P10 broke)\n"
          "+ {gold == 0} [Have no Gold Crowns.] **Have no Gold Crowns.** -> sect91"),
         ("str",
          "+ {gold >= 1 and (b6_has_disc(Pathsmanship) or b6_has_disc(Divination))} [Otherwise, if you possess the Magnakai Discipline of Pathsmanship or Divination.] **Otherwise, if you possess the Magnakai Discipline of Pathsmanship or Divination.** -> sect346",
          "// P6: label core-action 80c (P10 path-div)\n"
          "+ {gold >= 1 and (b6_has_disc(Pathsmanship) or b6_has_disc(Divination))} [Use Pathsmanship or Divination.] **Use Pathsmanship or Divination.** -> sect346"),
    ],
    125: [
         ("str",
          "+ [Ignore them and would rather take a seat elsewhere and order some food.] **Ignore them and would rather take a seat elsewhere and order some food.** -> sect172",
          "// P6: label core-action (P10 seat; P11 needs 5GC)\n"
          "+ {gold >= 5} [Take a seat elsewhere and order food.] **Take a seat elsewhere and order food.** -> sect172"),
    ],
    127: [
         ("str",
          "+ [Ever visited a hut on Raider's Road in a previous Lone Wolf adventure.] **Ever visited a hut on Raider's Road in a previous Lone Wolf adventure.** -> sect233",
          "// P6: label verb (P10 visited)\n"
          "+ [Have visited the Raider's Road hut before.] **Have visited the Raider's Road hut before.** -> sect233"),
         ("str",
          "+ [Never been to this place.] **Never been to this place.** -> sect6",
          "// P6: label verb (P10 never-visited)\n"
          "+ [Have never visited it.] **Have never visited it.** -> sect6"),
    ],
    210: [
         ("str",
          "+ [Decline Cyrilus suggestion and continue your journey to Varetta.] **Decline Cyrilus suggestion and continue your journey to Varetta.** -> sect134",
          "// P6: typo possessive + shorten (P10 cyrilus)\n"
          "+ [Decline Cyrilus's suggestion and continue to Varetta.] **Decline Cyrilus's suggestion and continue to Varetta.** -> sect134"),
    ],
    102: [
         ("str",
          "+ [Do not wish to buy a ticket—or cannot afford to—.] **Do not wish to buy a ticket—or cannot afford to—.** -> sect68",
          "// P6: label em-dash fix (P10 skip-ticket)\n"
          "+ [Skip ticket (or cannot afford).] **Skip ticket (or cannot afford).** -> sect68"),
    ],
    60: [
         ("str",
          "To begin the tournament.\n-> sect340",
          "// P6: fragment fix (P10 proceed)\n"
          "Proceed to the range to begin the tournament.\n-> sect340"),
    ],
    214: [
         ("str",
          "To begin the tournament.\n-> sect340",
          "// P6: fragment fix (P10 proceed)\n"
          "Proceed to the range to begin the tournament.\n-> sect340"),
    ],
    124: [
         ("str",
          "+ {special ? Ticket} [Purchased a Riverboat Ticket for the riverboat at Soren.] **Purchased a Riverboat Ticket for the riverboat at Soren.** -> sect59",
          "// P6: label verb (P11 show-ticket)\n"
          "+ {special ? Ticket} [Show Riverboat Ticket.] **Show Riverboat Ticket.** -> sect59"),
         ("str",
          "+ {special ? Ticket == 0} [Do not have a Riverboat Ticket.] **Do not have a Riverboat Ticket.** -> sect290",
          "// P6: label verb (P11 have-no)\n"
          "+ {special ? Ticket == 0} [Have no Riverboat Ticket.] **Have no Riverboat Ticket.** -> sect290")
    ],
    141: [
         ("str",
          "+ {b6_bow_held() == 1} [A Bow.] **A Bow.** -> sect340",
          "// P6: label verb (P11 use-bow)\n"
          "+ {b6_bow_held() == 1} [Use Bow.] **Use Bow.** -> sect340"),
         ("str",
          "+ {b6_bow_held() == 0} [Do not have a Bow.] **Do not have a Bow.** -> sect18",
          "// P6: label verb (P11 have-no)\n"
          "+ {b6_bow_held() == 0} [Have no Bow.] **Have no Bow.** -> sect18")
    ],
    188: [
         ("str",
          "+ [A Silver Brooch.] **A Silver Brooch.** -> sect31",
          "// P6: gate+label (P11 show-brooch, was ungated noun)\n"
          "+ {b6_has_silverbrooch == 1} [Show Silver Brooch.] **Show Silver Brooch.** -> sect31"),
         ("str",
          "+ [Do not have this Special Item.] **Do not have this Special Item.** -> sect14",
          "// P6: gate+label (P11 have-no)\n"
          "+ {b6_has_silverbrooch == 0} [Have no Silver Brooch.] **Have no Silver Brooch.** -> sect14")
    ],
    230: [
         ("str",
          "+ [Order some food.] **Order some food.** -> sect172",
          "// P6: needs 5GC (P11 172)\n"
          "+ {gold >= 5} [Order some food.] **Order some food.** -> sect172"),
         ("str",
          "+ [Go to the bar and enquire about a room for the night.] **Go to the bar and enquire about a room for the night.** -> sect232",
          "// P6: needs 3GC + broke->91 cards (P11, was softlock-free clamp)\n"
          "+ {gold >= 3} [Go to the bar and enquire about a room for the night.] **Go to the bar and enquire about a room for the night.** -> sect232\n"
          "+ {gold < 3} [Play cards to raise cash.] **Play cards to raise cash.** -> sect91")
    ],
    232: [
         ("str",
          "+ [Take a seat and order some food.] **Take a seat and order some food.** -> sect328",
          "// P6: 328 needs 2GC + hungry fallback (P11, was clamp-free + softlock)\n"
          "+ {gold >= 2} [Take a seat and order some food.] **Take a seat and order some food.** -> sect328\n"
          "+ {gold < 2 and meals == 0} [Head to room hungry (-3 END).] **Head to room hungry (-3 END).** ->\n"
          "    ~ lw_end = lw_end - 3\n"
          "    **No Meal: -3 END.**\n"
          "    ~ check_death()\n"
          "    { lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "    -> sect219")
    ],
    249: [
         ("str",
          "+ {b6_has_map_tekaro == 1} [A Map of Tekaro.] **A Map of Tekaro.** -> sect235",
          "// P6: label verb (P11 use-map)\n"
          "+ {b6_has_map_tekaro == 1} [Use Map of Tekaro.] **Use Map of Tekaro.** -> sect235")
    ],
    253: [
         ("str",
          "+ {gold < 3} [Do not have enough Gold Crowns to pay for a room.] **Do not have enough Gold Crowns to pay for a room.** -> sect54",
          "// P6: label action (P11 have-no)\n"
          "+ {gold < 3} [Have no Gold for room.] **Have no Gold for room.** -> sect54")
    ],
    260: [
         ("str",
          "+ [Take a seat elsewhere, and order some food.] **Take a seat elsewhere, and order some food.** -> sect172",
          "// P6: needs 5GC (P11 172 feast+room)\n"
          "+ {gold >= 5} [Take a seat elsewhere, and order some food.] **Take a seat elsewhere, and order some food.** -> sect172")
    ],
    346: [
         ("str",
          "+ [Go to the bar and ask about a room for the night.] **Go to the bar and ask about a room for the night.** -> sect232",
          "// P6: needs 3GC (P11 232 room)\n"
          "+ {gold >= 3} [Go to the bar and ask about a room for the night.] **Go to the bar and ask about a room for the night.** -> sect232"),
         ("str",
          "+ [Take a seat and order some food.] **Take a seat and order some food.** -> sect172",
          "// P6: needs 5GC (P11 172 feast+room)\n"
          "+ {gold >= 5} [Take a seat and order some food.] **Take a seat and order some food.** -> sect172")
    ],
    284: [
         ("str",
          "Firstly, decide how many Gold Crowns you wish to stake on the event and note this sum in the margin of your Action Chart —there is a maximum bet of 10 Gold Crowns. Next, pick a number from the Random Number Table and note this as well. Pick another number from the Random Number Table and add 3 to it.",
          "// P6: typo em-dash spacing (P11)\n"
          "Firstly, decide how many Gold Crowns you wish to stake on the event and note this sum in the margin of your Action Chart — there is a maximum bet of 10 Gold Crowns. Next, pick a number from the Random Number Table and note this as well. Pick another number from the Random Number Table and add 3 to it."),
    ],
}


def small_pass(errors):
    """Insert small IMAGE at figure position (para-count) + copy PNGs. Returns (patched, skipped)."""
    # Copy small PNGs first (idempotent overwrite).
    import json as _json
    import os as _os
    cfg = _json.loads((BOOK06 / "book.json").read_text(encoding="utf-8"))
    mat_env = _os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    src_dir = mat / cfg["materials_dir"] / cfg["source_subdir"]
    copied, missing = [], []
    for i in range(1, 15):
        name = f"small{i}.png"
        src = src_dir / name
        dst = FULL / name
        if not src.exists():
            # Fallback: repo Materials symlink
            alt = HERE.parents[1] / "Materials" / cfg["materials_dir"] / cfg["source_subdir"] / name
            if alt.exists():
                src = alt
            else:
                missing.append(name)
                continue
        try:
            if not dst.exists() or not filecmp.cmp(src, dst, shallow=False):  # P10: no mtime churn
                shutil.copy2(src, dst)
            copied.append(name)
        except Exception as e:
            errors.append(f"small copy {name} failed: {e}")
    if missing:
        errors.append(f"small PNGs missing in {src_dir}: {missing}")

    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, (small_file, k) in sorted(SMALL_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if f"# IMAGE: {small_file}" in knot:
                skipped.append(sid)
                continue
            # Para-count insertion: Kth non-code prose line.
            lines = knot.splitlines(keepends=True)
            prose_idx = []  # line indices that are prose
            for idx, ln in enumerate(lines):
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):  # P8: skip === header (was off-by-one, counted header as prose)
                    continue
                prose_idx.append(idx)
            if len(prose_idx) < k:
                errors.append(f"sect{sid} small insert want {k} prose, got {len(prose_idx)}")
                continue
            insert_at = prose_idx[k - 1] + 1
            marker_line = f"// P6: small illustration {small_file} (figure position, reuse)\n"
            image_line = f"# IMAGE: {small_file}\n"
            lines.insert(insert_at, marker_line + image_line)
            knots[sid] = "".join(lines)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped, copied


def main():
    errors = []
    # Phase A: explicit PATCHES.
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 06 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: small ills.
    s_patched, s_skipped, copied = small_pass(errors)
    # Phase C: verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Rules requirements.
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b6_remove_helmet", "function b6_remove_chainmail",
                 "function b6_remove_waistcoat"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P6 rules patch first")
    # 212 END-revert verify.
    k212 = tables.get(212, "")
    for fn in ("b6_remove_helmet()", "b6_remove_chainmail()", "b6_remove_waistcoat()"):
        if k212.count(fn) != 2:
            errors.append(f"sect212 {fn} want 2x (pick1+pick2), got {k212.count(fn)}x")
    for tag in ("-2 END", "-4 END"):
        if tag not in k212:
            errors.append(f"sect212 END print {tag} missing")
    if "s212pick1" not in k212 or "s212pick2" not in k212:
        errors.append("sect212 picker stitches missing")
    # 76/98 labels verify.
    if "Sell Sword or Short Sword (3GC)" not in tables.get(76, ""):
        errors.append("sect76 Short Sword honesty label missing")
    k98 = tables.get(98, "")
    if "Sell Sword or Short Sword (3GC)" not in k98:
        errors.append("sect98 Short Sword honesty label missing")
    if "Sell BoneSword (3GC)" not in k98:
        errors.append("sect98 BoneSword sell missing")
    if "Buy Bow, swap BoneSword (7GC)" not in k98:
        errors.append("sect98 BoneSword Bow-swap missing")
    # Bow honesty verify.
    for sid in (85, 153, 162, 278):
        if "Fire Bow (with Arrow)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow honesty label missing")
    if "Use Bow (with Arrow)" not in tables.get(224, ""):
        errors.append("sect224 Bow honesty label missing")
    for sid in (153, 162, 278):
        if "No Bow or Arrows" not in tables.get(sid, ""):
            errors.append(f"sect{sid} fallback honesty label missing")
    # 141 tourney Bow-only kept (no Arrow gate).
    k141 = tables.get(141, "")
    if "b6_bow_held() == 1" not in k141 or "b6_arrows" in k141:
        errors.append("sect141 tourney Bow-only gate drift (want Bow-only, no arrows)")
    # Small verify: 23 placements, 14 unique.
    small_hits = []
    for sid in SMALL_MAP:
        if sid in tables and "# IMAGE: small" in tables[sid]:
            small_hits.append(sid)
    if len(small_hits) != 23:
        errors.append(f"small placements want 23, got {len(small_hits)} missing={sorted(set(SMALL_MAP) - set(small_hits))}")
    uniq = set()
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small"):
                uniq.add(s.split(":", 1)[1].strip())
    if len(uniq) != 14:
        errors.append(f"small unique want 14, got {len(uniq)}: {sorted(uniq)}")
    # Large ills still 20.
    illn = sum(1 for _sid, txt in tables.items() for ln in txt.splitlines() if ln.strip().startswith("# IMAGE: ill"))
    if illn != 20:
        errors.append(f"large ills want 20, got {illn}")
    # Danger/notice still present (P5, no re-patch).
    # P10: full 15-key mirror of enrich_p5.DANGER_MAP (was 4, stale).
    for sid, tgt_raw in ((226, 242), (318, 349), (310, 323), (347, 161), (299, 161), (316, 161), (321, 257), (295, 257), (244, [218, 329]), (117, 52), (143, 52), (217, 311), (285, 192), (228, 84), (288, 84)):
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        if sid in tables and "(Danger!)" not in tables[sid]:
            errors.append(f"sect{sid} danger suffix missing (P5 drift)")
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
    if "**Warning: without the Sommerswerd" not in tables.get(295, ""):
        errors.append("sect295 sword notice missing (P5 drift)")
    if "**Warning: with the Jakan" not in tables.get(26, ""):
        errors.append("sect26 Jakan notice missing (P5 drift)")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: small patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/14")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
