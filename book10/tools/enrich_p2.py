#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 10 draft (idempotent, stdlib only).

Clears all 107 TODOs (mech-item63/mech-gold8/mech-meal10/nav-mech6/
1-link-other12/evade-deferred8): Magnakai-10 declinable gates + rank
(Principalin6/Mentora7) + Spirit circle, item/gold takes with Action
Chart limits (2 weapons incl Bow, 8 backpack incl meals, 50GC pouch +
Lune/Kika side-pouches, Special pocket flags), meal/Hunt/Laumwort,
Lune gambling loop (218), Kika/Lune takes, positional-loss
simplification (43/265/340), END costs (192/233-Nexus), Danarg/
Stornlands/Oede/coin honesty, Stornlands flag (65/222->200), split 1.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for labels, Ink context + diverts + TODOs).

Requires book10/rules.ink P2 extensions (pack multi-slot + b10 VARs +
meal helper + stash + offers + light helpers) before inklecate. Bare
**bold**; fix_bold_cond guards later. No new roll_rnt knots (expects
locked 27; 218 loop stays single-divert) and no new combat calls.

Idempotent: knots with `// P2:` skipped (explicit); splits skip on
`// P2: split long`. Fails loudly (exit 1) if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"


def _meal(note):
    return ("// P2: meal Hunt-forage else 1 else Laumwort+2 else -3 (%s)\n" % note
            + "~ temp ate = b10_require_meal()\n"
            + "{ ate == 2:\n"
            + "    **Foraged with Huntmastery. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate == 1:\n"
            + "    **Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate == 3:\n"
            + "    **Ate Laumwort (+2 END). Left: {b10_laumwort}.**\n"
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
                  "SilverHelm", "Waistcoat"]
_B10_SPECIAL = [("b10_has_bullwhip", "Bullwhip"),
                ("b10_has_medal", "Medal"),
                ("b10_has_signetring", "Signet Ring"),
                ("b10_has_blackkey", "Black Key"),
                ("b10_has_skeletonkey", "Skeleton Key"),
                ("b10_has_gorodonthorn", "Gorodons Horn"),
                ("b10_has_quiver", "Quiver")]


def _special_loss_stepper():
    out = []
    for s in _CANON_SPECIAL:
        out.append("+ { special ? " + s + " } [Lose " + s + ".] **Lose " + s + ".**\n"
                   + "    ~ special -= " + s + "\n"
                   + "    **Lost " + s + " (Special).**\n")
    for var, label in _B10_SPECIAL:
        out.append("+ { " + var + " == 1 } [Lose " + label + ".] **Lose " + label + ".**\n"
                   + "    ~ " + var + " = 0\n"
                   + "    **Lost " + label + " (Special).**\n")
    out.append("+ { losable340 == 0"
               + "".join(" and " + v + " == 0" for v, _ in _B10_SPECIAL)
               + " } [No Special Item.] **No Special Item.**\n"
               + "    **No Special Item to lose.**\n"
               + "-\n")
    return "".join(out)


PATCHES = {
    1: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (nav 176/308 kept)\n")],
    5: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->40 kept)\n")],
    7: [("str",
          "// TODO(mech-item)\n",
          "// P2: Spirit-circle gate 46 (111/287/152 guess open, declinable)\n"),
        _gate(46, "b10_has_spirit() == 1")],
    11: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: lose 1 Weapon (ordinary first, MagicSpear fallback; Sommerswerd kept)\n"
          "~ temp lost11 = b10_remove_one_weapon()\n"
          "{ lost11 == 1:\n"
          "    **Lost 1 Weapon. Weapons: {weapons}.**\n"
          "}\n"
          "{ lost11 == 0:\n"
          "    **No Weapon to lose.**\n"
          "}\n"
          "// P1:")],
    31: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free pre-combat elect 81/340 (no rounds/RNT, both open)\n")],
    32: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->301 kept)\n")],
    34: [("str",
          "// TODO(mech-item)\n",
          "// P2: -2 END kept as coded (->101 kept)\n")],
    39: [("str",
          "// TODO(mech-item)\n",
          "// P2: mount change 0 Chart delta (->250 kept)\n")],
    40: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->196 kept)\n")],
    43: [("str",
          "// TODO(mech-item)\n",
          "// P2: lose 1 Backpack Item (positional 2nd abstracted, order-simplified)\n"
          "~ temp lost43 = b10_remove_one_pack_item()\n"
          "{ lost43 == 1:\n"
          "    **Lost 1 Backpack Item. Pack: {pack}. Meals: {meals}.**\n"
          "}\n"
          "{ lost43 == 0:\n"
          "    **Pack already empty.**\n"
          "}\n")],
    48: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: no txn in-sid (RNT kept)\n// P1:")],
    50: [("str",
          "// TODO(mech-item)\n",
          "// P2: Divination gate 314 (89 open, declinable)\n"),
        _gate(314, "b10_has_disc(Divination)")],
    53: [("str",
          "// TODO(mech-item)\n",
          "// P2: password nav, no Chart delta (single ->94 kept)\n")],
    58: [("str",
          "// TODO(mech-item)\n",
          "// P2: Curing gate 276 (325 open, declinable)\n"),
        _gate(276, "b10_has_disc(Curing)")],
    59: [("str",
          "// TODO(mech-meal)\n",
          _meal("meal first, then Bow-gated 76 vs 311")),
        _gate(76, "b10_bow_held() == 1")],
    62: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Rope shortcut gate 48 (317 open, declinable)\n"),
        _gate(48, "pack ? Rope")],
    63: [("str",
          "// TODO(mech-item)\n",
          "// P2: fail-state terminal, no txn (-> game_over kept)\n")],
    65: [("str",
          "-> sect89",
          "// P2: Stornlands route flag set (306 honesty branch yes)\n"
          "~ b10_stornlands = 1\n"
          "-> sect89")],
    72: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid, Rope retained (single ->50 kept)\n")],
    75: [("str",
          "// TODO(mech-gold)\n",
          "// P2: Pathsmanship gate 102 (313/18 open, declinable); no gold txn in-sid\n"),
        _gate(102, "b10_has_disc(Pathsmanship)")],
    78: [("str",
          "// TODO(mech-item)\n",
          "// P2: Divination gate 14 declinable (coin 330/212 player honesty, no RNT: expects locked)\n"),
        _gate(14, "b10_has_disc(Divination)")],
    79: [("str",
          "// TODO(mech-item)\n",
          "// P2: Medal take (Special pocket, 115/247 kept)\n"
          + _tl_special("b10_has_medal", "Medal"))],
    80: [("regex",
          r"\+ (\[[^\n]*?-> sect260\n)",
          "// P2: Danarg-visited honesty (no grant sid; 260/114 both open)\n+ \\1")],
    89: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->200 kept)\n")],
    99: [("str",
          "// TODO(mech-item)\n",
          "// P2: -4 END kept as coded (->301 kept)\n")],
    113: [("str",
          "// TODO(mech-gold)\n// P1:",
          "// P2: no txn in-sid (entry check lives in 9, combat kept)\n// P1:")],
    117: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (58/3 kept)\n")],
    121: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Bow gate 36 declinable (277/155 open; -2 kept)\n"),
        _gate(36, "b10_bow_held() == 1")],
    123: [("str",
          "// TODO(mech-item)\n// TODO(nav-mech)\n",
          "// P2: Rope shortcut gate 48 (317 open, declinable)\n"),
        _gate(48, "pack ? Rope")],
    125: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->140 kept)\n")],
    130: [_gate_extra("Nexus gate 328 (142 Dagger-gated, 17 open)", 328, "b10_has_disc(Nexus)"),
          _gate_extra("Dagger-held gate 142 (17 open)", 142, "weapons ? Dagger")],
    139: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free pre-combat elect 180/316 (no rounds/RNT, both open)\n")],
    140: [("str",
          "// TODO(mech-meal)\n",
          _meal("meal first, then Hunt+Principalin-gated 12 vs 122/322")),
        _gate(12, "b10_has_disc(Huntmastery) and b10_is_principalin() == 1")],
    142: [("str",
          "// TODO(mech-item)\n",
          "// P2: lose ordinary Dagger if held (Vashna never lost) + Danarg honesty (260/114 both open)\n"
          "{ weapons ? Dagger:\n"
          "    ~ weapons -= Dagger\n"
          "    **Lost Dagger. Weapons: {weapons}.**\n"
          "- else:\n"
          "    **No Dagger to lose.**\n"
          "}\n")],
    145: [("str",
          "// TODO(mech-item)\n",
          "// P2: takes Bullwhip/Torch/Tinderbox/Bottle + 36 Lune (->75 kept)\n"
          + _tl_special("b10_has_bullwhip", "Bullwhip")
          + "-> offer_pack(Torch) ->\n"
          + "-> offer_pack(Tinderbox) ->\n"
          + _tl_pack("b10_has_bottle", "Bottle of Water")
          + "~ b10_lune = b10_lune + 36\n"
          + "**Took 36 Lune (side pouch). Lune: {b10_lune}.**\n")],
    146: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: take up to 5 Meals room-gated (->335 kept)\n"
          "-> take_meals(5) ->\n")],
    158: [("str",
          "// TODO(mech-item)\n",
          "// P2: Psi-screen gate 262 (64 open, declinable)\n"),
        _gate(262, "b10_has_disc(PsiScreen)")],
    159: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: lose Bullwhip if held + free elect 39/118\n"
          "{ b10_has_bullwhip == 1:\n"
          "    ~ b10_has_bullwhip = 0\n"
          "    **Lost Bullwhip (Special).**\n"
          "}\n"
          "{ b10_has_bullwhip == 0:\n"
          "    **No Bullwhip to lose.**\n"
          "}\n")],
    160: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->5 kept)\n")],
    166: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: no txn beyond RNT cost (P1 kept)\n// P1:")],
    175: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->295 kept"))],
    176: [("str",
          "// TODO(mech-item)\n",
          "// P2: take Signet Ring (Special, 12-max exempt; 232/75 kept)\n"
          "{ b10_has_signetring == 0:\n"
          "    ~ b10_has_signetring = 1\n"
          "    **Took Signet Ring (Special).**\n"
          "}\n")],
    177: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes Black Key + Dagger + 200 Kika (->285 kept)\n"
          + _tl_special("b10_has_blackkey", "Black Key")
          + "-> b10_offer_weapon(Dagger) ->\n"
          + "~ b10_kika = b10_kika + 200\n"
          + "**Took 200 Kika (side pouch, worth 20 GC). Kika: {b10_kika}.**\n")],
    184: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->301 kept)\n")],
    185: [("str",
          "// TODO(mech-item)\n",
          "// P2: Divination gate 302 declinable (159/198 open)\n"),
        _gate(302, "b10_has_disc(Divination)")],
    186: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->125 kept"))],
    192: [("regex",
          "// TODO\\(1-link-other\\)\n(.*\n)-> sect205",
          "// P2: -3 END (survival link ->205 kept)\n\\1~ lw_end = lw_end - 3\n"
          "~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect205")],
    198: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free pre-combat elect 39/118 (no rounds/RNT, both open)\n")],
    200: [("str",
          "// TODO(mech-item)\n",
          "// P2: Stornlands-flag gate 104 (flag from 65/222; 263 open, declinable)\n"),
        _gate(104, "b10_stornlands == 1")],
    204: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->295 kept"))],
    205: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->50 kept"))],
    210: [("str",
          "// TODO(nav-mech)\n",
          "// P2: lose 1 Weapon (ordinary first, MagicSpear fallback; Sommerswerd kept) + armed->128 else->41\n"
          "~ temp lost210 = b10_remove_one_weapon()\n"
          "{ lost210 == 1:\n"
          "    **Lost 1 Weapon. Weapons: {weapons}.**\n"
          "}\n"
          "{ lost210 == 0:\n"
          "    **No Weapon to lose.**\n"
          "}\n"),
        _gate(128, "b10_weapons_total() > 0 or has_sommerswerd() == 1")],
    212: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: no txn in-sid (RNT kept)\n// P1:")],
    214: [("str",
          "// TODO(mech-item)\n",
          "// P2: terminal, item ref is entry cond only (-> game_over kept)\n")],
    216: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: no txn in-sid (combat kept)\n// P1:")],
    217: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Gorodons Horn take (Special pocket; single ->144 kept)\n"
          + _tl_special("b10_has_gorodonthorn", "Gorodons Horn"))],
    218: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: Bullseyes loop (stake 12 Lune else 3 GC Lune-first, win +24 Lune, tie push, double-0 auto-win; exit->29 kept)\n"),
        ("str",
          "~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect29",
          "~ temp staked_lune218 = 0\n"
          "~ temp y218a = 0\n"
          "~ temp y218b = 0\n"
          "~ temp you218 = 0\n"
          "~ temp opp218a = 0\n"
          "~ temp opp218b = 0\n"
          "~ temp best218 = 0\n"
          "- (play218)\n"
          "**Stakes: 12 Lune or 3 Gold Crowns. Win 24 Lune. Pouch: {gold} GC, {b10_lune} Lune.**\n"
          "+ { b10_lune >= 12 or gold >= 3 } [Play a round.] **Play a round.**\n"
          "    { b10_lune >= 12:\n"
          "        ~ b10_lune = b10_lune - 12\n"
          "        ~ staked_lune218 = 1\n"
          "    - else:\n"
          "        ~ gold = gold - 3\n"
          "        ~ staked_lune218 = 0\n"
          "    }\n"
          "    { staked_lune218 == 1:\n"
          "        **Staked 12 Lune. Lune: {b10_lune}.**\n"
          "    - else:\n"
          "        **Staked 3 Gold Crowns. Pouch: {gold}.**\n"
          "    }\n"
          "    ~ y218a = roll_rnt()\n"
          "    ~ y218b = roll_rnt()\n"
          "    ~ you218 = y218a + y218b\n"
          "    ~ opp218a = roll_rnt() + roll_rnt()\n"
          "    ~ opp218b = roll_rnt() + roll_rnt()\n"
          "    ~ best218 = opp218a\n"
          "    { opp218b > best218:\n"
          "        ~ best218 = opp218b\n"
          "    }\n"
          "    { y218a == 0 and y218b == 0:\n"
          "        ~ b10_lune = b10_lune + 24\n"
          "        **Double zero! Automatic win: +24 Lune. Lune: {b10_lune}.**\n"
          "    - else:\n"
          "        { you218 > best218:\n"
          "            ~ b10_lune = b10_lune + 24\n"
          "            **You {you218} vs {opp218a}/{opp218b}: won +24 Lune. Lune: {b10_lune}.**\n"
          "        - else:\n"
          "            { you218 == best218:\n"
          "                { staked_lune218 == 1:\n"
          "                    ~ b10_lune = b10_lune + 12\n"
          "                - else:\n"
          "                    ~ gold = gold + 3\n"
          "                }\n"
          "                **You {you218} vs {opp218a}/{opp218b}: tie, stake returned.**\n"
          "            - else:\n"
          "                **You {you218} vs {opp218a}/{opp218b}: lost stake.**\n"
          "            }\n"
          "        }\n"
          "    }\n"
          "    -> play218\n"
          "+ [Leave the game.] **Leave the game.**\n"
          "    **Left the game.**\n"
          "    -> sect29\n")],
    219: [("regex",
          r"\+ (\[[^\n]*?-> sect260\n)",
          "// P2: Danarg-visited honesty (no grant sid; 260/114 both open)\n+ \\1")],
    221: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (138/207 kept)\n")],
    222: [("str",
          "-> sect89",
          "// P2: Stornlands route flag cleared (306 honesty branch no)\n"
          "~ b10_stornlands = 0\n"
          "-> sect89")],
    230: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid, ill13 kept (single ->100 kept)\n")],
    233: [("str",
          "// TODO(1-link-other)\n",
          ""),
        ("str",
          "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect188",
          "// P2: -3 END unless Nexus (survival link ->188 kept)\n"
          "{ b10_has_disc(Nexus):\n"
          "    **Resisted with Nexus.**\n"
          "- else:\n"
          "    ~ lw_end = lw_end - 3\n"
          "    ~ check_death()\n"
          "    **Strained: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect188")],
    236: [("str",
          "// TODO(1-link-other)\n",
          "// P2: -8 END kept as coded (survival link ->165 kept)\n")],
    238: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->196 kept)\n")],
    244: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid, ill14 kept (53/171 kept)\n")],
    246: [("str",
          "// TODO(mech-item)\n// TODO(nav-mech)\n",
          "// P2: Oede grows in-sid (eat->205 vs decline->343 free choice, no carry)\n")],
    250: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->242 kept"))],
    253: [("str",
          "// TODO(1-link-other)\n",
          "// P2: -5 END kept as coded (survival link ->318 kept)\n")],
    256: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Bullwhip gate 168 + light gate 248 incl Firesphere (24 open, declinable)\n"),
        _gate(168, "b10_has_bullwhip == 1"),
        _gate(248, "b10_has_light() == 1")],
    258: [("str",
          "// TODO(mech-gold)\n",
          "// P2: no txn in-sid (single ->42 kept)\n")],
    259: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->101 kept"))],
    261: [("str",
          "// TODO(1-link-other)\n",
          "// P2: -12 END kept as coded (survival link ->203 kept)\n")],
    262: [("str",
          "// TODO(mech-item)\n",
          "// P2: Psi-screen mention, no branch (single ->290 kept)\n")],
    265: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: lose 3 Backpack slots 4-6 (order-simplified) + halve pouch (->294 kept)\n"
          "~ temp r265a = b10_remove_one_pack_item()\n"
          "~ temp r265b = b10_remove_one_pack_item()\n"
          "~ temp r265c = b10_remove_one_pack_item()\n"
          "~ temp lost265 = r265a + r265b + r265c\n"
          "**Lost {lost265} Backpack Items. Pack: {pack}. Meals: {meals}.**\n"
          "~ gold = gold / 2\n"
          "**Lost half Belt Pouch (rounded down). Pouch: {gold}.**\n")],
    266: [("str",
          "// TODO(mech-item)\n",
          "// P2: Divination+Mentora gate 303 (71/175 open, declinable)\n"),
        _gate(303, "b10_has_disc(Divination) and b10_is_mentora() == 1")],
    267: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: no txn in-sid (RNT kept)\n// P1:")],
    268: [("str",
          "// TODO(mech-item)\n",
          "// P2: Curing gate 276 (325 open, declinable; take lives in 276)\n"),
        _gate(276, "b10_has_disc(Curing)")],
    271: [("str",
          "// TODO(mech-item)\n",
          "// P2: armoury takes weapons+Quiver/11Arrows + 4 Meals + 16 Lune (->186 kept)\n"
          "-> b10_offer_weapon(Sword) ->\n"
          "-> b10_offer_weapon(Dagger) ->\n"
          "-> b10_offer_bow ->\n"
          "-> b10_offer_weapon(Axe) ->\n"
          "-> b10_offer_weapon(Mace) ->\n"
          "-> b10_offer_weapon(Broadsword) ->\n"
          "+ { b10_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
          "    ~ b10_has_quiver = 1\n"
          "    ~ b10_arrows = b10_arrows + 11\n"
          "    **Took Quiver + 11 Arrows (Special). Arrows: {b10_arrows}.**\n"
          "+ [Leave it.] **Leave it.**\n"
          "    **Left it.**\n"
          "-\n"
          "-> take_meals(4) ->\n"
          "~ b10_lune = b10_lune + 16\n"
          "**Took 16 Lune (side pouch). Lune: {b10_lune}.**\n")],
    276: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Laumwort 3 doses take, 1 slot (meal-equiv +2 via b10_require_meal; ->325 kept)\n"
          "+ { has_backpack == 1 and pack_used() < 8 and b10_laumwort == 0 } [Take Laumwort.] **Take Laumwort.**\n"
          "    ~ b10_laumwort = 3\n"
          "    **Took Laumwort 3 doses (Backpack).**\n"
          "+ [Leave it.] **Leave it.**\n"
          "    **Left it.**\n"
          "-\n")],
    277: [("str",
          "// TODO(mech-item)\n",
          "// P2: takes Broadsword/Axe + Bottle/Torch/Blanket + 3 Meals (->155 kept)\n"
          "-> b10_offer_weapon(Broadsword) ->\n"
          "-> b10_offer_weapon(Axe) ->\n"
          + _tl_pack("b10_has_bottle", "Bottle of Water")
          + "-> offer_pack(Torch) ->\n"
          + _tl_pack("b10_has_blanket", "Blanket")
          + "-> take_meals(3) ->\n")],
    282: [("str",
          "// TODO(mech-gold)\n",
          "// P2: no txn in-sid (single ->231 kept)\n")],
    283: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Bow gate 131 declinable (166/251 open; -3 kept; mount 0 Chart delta)\n"),
        _gate(131, "b10_bow_held() == 1")],
    285: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Black-Key gate 80 + Skeleton-Key gate 219 (130 open; skeleton ungranted, fallbacks open)\n"),
        _gate(80, "b10_has_blackkey == 1"),
        _gate(219, "b10_has_skeletonkey == 1")],
    286: [("str",
          "// TODO(1-link-other)\n// P1:",
          "// P2: single-exit win->20 (END threshold + footnote auto-kill same-target)\n// P1:")],
    289: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->50 kept)\n")],
    301: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid, ill17 kept (single ->273 kept)\n")],
    302: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free pre-combat elect 39/118 (no rounds/RNT, both open)\n")],
    306: [("str",
          "// TODO(mech-gold)\n",
          "// P2: Stornlands memory honesty (65/222 both open; flag set downstream)\n")],
    310: [("str",
          "// TODO(1-link-other)\n",
          "// P2: -8 END kept as coded (survival link ->321 kept)\n")],
    313: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->291 kept"))],
    319: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Bow gate 36 declinable (155 open)\n"),
        _gate(36, "b10_bow_held() == 1")],
    323: [("str",
          "// TODO(mech-gold)\n",
          "// P2: no txn in-sid (single ->42 kept)\n")],
    327: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->25 kept)\n")],
    328: [("regex",
          r"\+ (\[[^\n]*?-> sect260\n)",
          "// P2: Danarg-visited honesty (no grant sid; 260/114 both open)\n+ \\1")],
    330: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: no txn in-sid (RNT kept)\n// P1:")],
    331: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->75 kept)\n")],
    335: [("str",
          "// TODO(mech-meal)\n",
          _meal("single ->125 kept"))],
    340: [("str",
          "// TODO(mech-item)\n",
          "// P2: lose 4 Backpack (order-simplified) + lose 1 Special (player choice, Sommerswerd exempt) + halve pouch (-4 kept below)\n"
          "~ temp r340a = b10_remove_one_pack_item()\n"
          "~ temp r340b = b10_remove_one_pack_item()\n"
          "~ temp r340c = b10_remove_one_pack_item()\n"
          "~ temp r340d = b10_remove_one_pack_item()\n"
          "~ temp lost340 = r340a + r340b + r340c + r340d\n"
          "**Lost {lost340} Backpack Items. Pack: {pack}. Meals: {meals}.**\n"
          "~ temp losable340 = LIST_COUNT(special)\n"
          "{ special ? Sommerswerd:\n"
          "    ~ losable340 = losable340 - 1\n"
          "}\n"
          + _special_loss_stepper()
          + "~ gold = gold / 2\n"
          + "**Lost half Belt Pouch (rounded down). Pouch: {gold}.**\n")],
    341: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (181/19 kept)\n")],
    342: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (single ->25 kept)\n")],
    346: [("str",
          "// TODO(mech-item)\n",
          "// P2: Divination gate 86 (158/290 open, declinable)\n"),
        _gate(86, "b10_has_disc(Divination)")],
    347: [("str",
          "// TODO(mech-item)\n",
          "// P2: death-end terminal, no txn (-> game_over kept)\n")],
    349: [("str",
          "// TODO(mech-item)\n// P1:",
          "// P2: no txn in-sid (combat kept)\n// P1:")],
    350: [("str",
          "// TODO(mech-item)\n",
          "// P2: book-end, no txn (-> END kept)\n")],
}


def split_pass(errors):
    """Continue-split 1 (3/4/6 cuts, 10 prose blocks -> 4 pages)."""
    targets = {1: (3, 4, 6)}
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
            if sid == 1 and not all(f"-> sect{t}" in new_knot for t in (176, 308)):
                errors.append("sect1 split broke diverts 176/308")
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
PATCHES.setdefault(145, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(271, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(296, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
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
    for _sid, _need in ((7, "b10_has_spirit"), (50, "b10_has_disc(Divination)"),
                        (59, "b10_require_meal"), (59, "b10_bow_held"),
                        (140, "b10_is_principalin"), (145, "b10_lune"),
                        (177, "b10_kika"), (218, "play218"), (218, "roll_rnt()"),
                        (271, "b10_arrows"), (276, "b10_laumwort"),
                        (265, "gold / 2"), (340, "special -="),
                        (340, "gold / 2"), (200, "b10_stornlands"),
                        (65, "b10_stornlands"), (222, "b10_stornlands"),
                        (256, "b10_has_light"), (285, "b10_has_blackkey"),
                        (130, "b10_has_disc(Nexus)"), (11, "b10_remove_one_weapon"),
                        (210, "b10_remove_one_weapon"), (233, "b10_has_disc(Nexus)"),
                        (192, "lw_end - 3"), (142, "weapons -= Dagger"),
                        (159, "b10_has_bullwhip = 0"), (266, "b10_is_mentora"),
                        (1, "split long"), (306, "Stornlands memory")):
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
