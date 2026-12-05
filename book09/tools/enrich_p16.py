#!/usr/bin/env python3
"""P16 review round 1 (R1) for Book 9: logic fixes + label honesty.

Fixes from Dec 4 review audits (section numbers only, no prose):
- 91 halve pack6 over-discard (6->2, want 6->3): 4th gate >2 -> >3.
- 201 roll-aware steal (deferred): roll first, 0-4 first / 5-9 second
  in canonical order, <2 Special -> Backpack per raw. Replaces
  order-simplified pre-roll steal. Keeps b9_stolen_roll + You-pick loud.
- 273 second-steal: >=2 -> second, ==1 -> first, else Backpack.
  Replaces order-simplified first-present.
- 261 dropspec generic Map-assume + duplicate divert + coin split:
  full Special priority (Map/Shield/Sword/Spear/others), remove 2nd
  -> sect280, split Drop-a-coin into Gold vs Lune player choice.
- 204 forfeit: single-steal flag (was multi-remove) + generic LIST leg.
  Fireseeds =0 kept (stake-all pouch, vs 261 drop-one intentional).
- 29 BluePills convert when full (net-zero 1->1 slot).
- 177 arrows gated on Bow (was unconditional +6).
- Labels: 145 Pay-for-room, 253 Pay-10-Lune, 237 have-no Bow,
  67 Throw-Fireseed / Use-Ring, 130/133 Use-Mirror, 173 Use-Rope.
- Rules (direct): b9_restore_weaponlike OR-merge (keep 177 rearm),
  b9_effective_cs MagicSpear -4 when forced unarmed, + helpers
  b9_special_count / b9_remove_one_special.

Idempotent: knots containing `// P16:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks
RULES = BOOK09 / "rules.ink"

MARKER = "// P16:"

# Canonical Special order for 201/273 (player-order simplified):
# 1 Ring, 2 Fireseeds, 3 Invitation, 4 Receipt, 5 Vashna,
# 6 Map, 7 Shield, 8 Sommerswerd, 9 MagicSpear, 10 Firesphere,
# 11-32 others (Crystal..Waistcoat in SpecialGear order).
FIRST_DETECT = """~ temp first{tag} = 0
{{ b9_has_psychic_ring == 1:
    ~ first{tag} = 1
}}
{{ first{tag} == 0 and b9_fireseeds > 0:
    ~ first{tag} = 2
}}
{{ first{tag} == 0 and b9_has_invitation == 1:
    ~ first{tag} = 3
}}
{{ first{tag} == 0 and b9_has_receipt == 1:
    ~ first{tag} = 4
}}
{{ first{tag} == 0 and b9_has_vashna == 1:
    ~ first{tag} = 5
}}
{{ first{tag} == 0 and special ? Map:
    ~ first{tag} = 6
}}
{{ first{tag} == 0 and special ? Shield:
    ~ first{tag} = 7
}}
{{ first{tag} == 0 and special ? Sommerswerd:
    ~ first{tag} = 8
}}
{{ first{tag} == 0 and special ? MagicSpear:
    ~ first{tag} = 9
}}
{{ first{tag} == 0 and special ? Firesphere:
    ~ first{tag} = 10
}}
{{ first{tag} == 0 and special ? Crystal:
    ~ first{tag} = 11
}}
{{ first{tag} == 0 and special ? Medallion:
    ~ first{tag} = 12
}}
{{ first{tag} == 0 and special ? WhitePass:
    ~ first{tag} = 13
}}
{{ first{tag} == 0 and special ? RedPass:
    ~ first{tag} = 14
}}
{{ first{tag} == 0 and special ? Ring:
    ~ first{tag} = 15
}}
{{ first{tag} == 0 and special ? Statuette:
    ~ first{tag} = 16
}}
{{ first{tag} == 0 and special ? Orb:
    ~ first{tag} = 17
}}
{{ first{tag} == 0 and special ? Cloak:
    ~ first{tag} = 18
}}
{{ first{tag} == 0 and special ? Pendant:
    ~ first{tag} = 19
}}
{{ first{tag} == 0 and special ? Helmet:
    ~ first{tag} = 20
}}
{{ first{tag} == 0 and special ? Chainmail:
    ~ first{tag} = 21
}}
{{ first{tag} == 0 and special ? Ticket:
    ~ first{tag} = 22
}}
{{ first{tag} == 0 and special ? Seal:
    ~ first{tag} = 23
}}
{{ first{tag} == 0 and special ? OrnateKey:
    ~ first{tag} = 24
}}
{{ first{tag} == 0 and special ? GlowingCrystal:
    ~ first{tag} = 25
}}
{{ first{tag} == 0 and special ? Diamond:
    ~ first{tag} = 26
}}
{{ first{tag} == 0 and special ? BlueDisc:
    ~ first{tag} = 27
}}
{{ first{tag} == 0 and special ? BlueTriangle:
    ~ first{tag} = 28
}}
{{ first{tag} == 0 and special ? Effigy:
    ~ first{tag} = 29
}}
{{ first{tag} == 0 and special ? Bracelet:
    ~ first{tag} = 30
}}
{{ first{tag} == 0 and special ? SilverHelm:
    ~ first{tag} = 31
}}
{{ first{tag} == 0 and special ? Waistcoat:
    ~ first{tag} = 32
}}"""

# First-steal chain (canonical order, specific loud).
FIRST_STEAL = """{{ b9_has_psychic_ring == 1:
    ~ b9_has_psychic_ring = 0
    ~ stole{tag} = 1
    **Stolen: Psychic Ring.**
}}
{{ stole{tag} == 0 and b9_fireseeds > 0:
    ~ b9_fireseeds = 0
    ~ stole{tag} = 1
    **Stolen: Fireseeds.**
}}
{{ stole{tag} == 0 and b9_has_invitation == 1:
    ~ b9_has_invitation = 0
    ~ stole{tag} = 1
    **Stolen: Invitation.**
}}
{{ stole{tag} == 0 and b9_has_receipt == 1:
    ~ b9_has_receipt = 0
    ~ stole{tag} = 1
    **Stolen: Receipt.**
}}
{{ stole{tag} == 0 and b9_has_vashna == 1:
    ~ b9_has_vashna = 0
    ~ stole{tag} = 1
    **Stolen: Dagger of Vashna.**
}}
{{ stole{tag} == 0 and special ? Map:
    ~ special -= Map
    ~ stole{tag} = 1
    **Stolen: Map.**
}}
{{ stole{tag} == 0 and special ? Shield:
    ~ special -= Shield
    ~ stole{tag} = 1
    **Stolen: Shield.**
}}
{{ stole{tag} == 0 and special ? Sommerswerd:
    ~ special -= Sommerswerd
    ~ stole{tag} = 1
    **Stolen: Sommerswerd.**
}}
{{ stole{tag} == 0 and special ? MagicSpear:
    ~ special -= MagicSpear
    ~ stole{tag} = 1
    **Stolen: Magic Spear.**
}}
{{ stole{tag} == 0 and special ? Firesphere:
    ~ special -= Firesphere
    ~ stole{tag} = 1
    **Stolen: Firesphere.**
}}
{{ stole{tag} == 0 and special ? Crystal:
    ~ special -= Crystal
    ~ stole{tag} = 1
    **Stolen: Crystal.**
}}
{{ stole{tag} == 0 and special ? Medallion:
    ~ special -= Medallion
    ~ stole{tag} = 1
    **Stolen: Medallion.**
}}
{{ stole{tag} == 0 and special ? WhitePass:
    ~ special -= WhitePass
    ~ stole{tag} = 1
    **Stolen: White Pass.**
}}
{{ stole{tag} == 0 and special ? RedPass:
    ~ special -= RedPass
    ~ stole{tag} = 1
    **Stolen: Red Pass.**
}}
{{ stole{tag} == 0 and special ? Ring:
    ~ special -= Ring
    ~ stole{tag} = 1
    **Stolen: Ring.**
}}
{{ stole{tag} == 0 and special ? Statuette:
    ~ special -= Statuette
    ~ stole{tag} = 1
    **Stolen: Statuette.**
}}
{{ stole{tag} == 0 and special ? Orb:
    ~ special -= Orb
    ~ stole{tag} = 1
    **Stolen: Orb.**
}}
{{ stole{tag} == 0 and special ? Cloak:
    ~ special -= Cloak
    ~ stole{tag} = 1
    **Stolen: Cloak.**
}}
{{ stole{tag} == 0 and special ? Pendant:
    ~ special -= Pendant
    ~ stole{tag} = 1
    **Stolen: Pendant.**
}}
{{ stole{tag} == 0 and special ? Helmet:
    ~ special -= Helmet
    ~ stole{tag} = 1
    **Stolen: Helmet.**
}}
{{ stole{tag} == 0 and special ? Chainmail:
    ~ special -= Chainmail
    ~ stole{tag} = 1
    **Stolen: Chainmail.**
}}
{{ stole{tag} == 0 and special ? Ticket:
    ~ special -= Ticket
    ~ stole{tag} = 1
    **Stolen: Ticket.**
}}
{{ stole{tag} == 0 and special ? Seal:
    ~ special -= Seal
    ~ stole{tag} = 1
    **Stolen: Seal.**
}}
{{ stole{tag} == 0 and special ? OrnateKey:
    ~ special -= OrnateKey
    ~ stole{tag} = 1
    **Stolen: Ornate Key.**
}}
{{ stole{tag} == 0 and special ? GlowingCrystal:
    ~ special -= GlowingCrystal
    ~ stole{tag} = 1
    **Stolen: Glowing Crystal.**
}}
{{ stole{tag} == 0 and special ? Diamond:
    ~ special -= Diamond
    ~ stole{tag} = 1
    **Stolen: Diamond.**
}}
{{ stole{tag} == 0 and special ? BlueDisc:
    ~ special -= BlueDisc
    ~ stole{tag} = 1
    **Stolen: Blue Disc.**
}}
{{ stole{tag} == 0 and special ? BlueTriangle:
    ~ special -= BlueTriangle
    ~ stole{tag} = 1
    **Stolen: Blue Triangle.**
}}
{{ stole{tag} == 0 and special ? Effigy:
    ~ special -= Effigy
    ~ stole{tag} = 1
    **Stolen: Effigy.**
}}
{{ stole{tag} == 0 and special ? Bracelet:
    ~ special -= Bracelet
    ~ stole{tag} = 1
    **Stolen: Bracelet.**
}}
{{ stole{tag} == 0 and special ? SilverHelm:
    ~ special -= SilverHelm
    ~ stole{tag} = 1
    **Stolen: Silver Helm.**
}}
{{ stole{tag} == 0 and special ? Waistcoat:
    ~ special -= Waistcoat
    ~ stole{tag} = 1
    **Stolen: Waistcoat.**
}}"""

# Second-steal chain (first<index guard, specific loud).
SECOND_STEAL = """{{ first{tag} < 2 and b9_fireseeds > 0 and stole{tag} == 0:
    ~ b9_fireseeds = 0
    ~ stole{tag} = 1
    **Stolen: Fireseeds.**
}}
{{ first{tag} < 3 and b9_has_invitation == 1 and stole{tag} == 0:
    ~ b9_has_invitation = 0
    ~ stole{tag} = 1
    **Stolen: Invitation.**
}}
{{ first{tag} < 4 and b9_has_receipt == 1 and stole{tag} == 0:
    ~ b9_has_receipt = 0
    ~ stole{tag} = 1
    **Stolen: Receipt.**
}}
{{ first{tag} < 5 and b9_has_vashna == 1 and stole{tag} == 0:
    ~ b9_has_vashna = 0
    ~ stole{tag} = 1
    **Stolen: Dagger of Vashna.**
}}
{{ first{tag} < 6 and special ? Map and stole{tag} == 0:
    ~ special -= Map
    ~ stole{tag} = 1
    **Stolen: Map.**
}}
{{ first{tag} < 7 and special ? Shield and stole{tag} == 0:
    ~ special -= Shield
    ~ stole{tag} = 1
    **Stolen: Shield.**
}}
{{ first{tag} < 8 and special ? Sommerswerd and stole{tag} == 0:
    ~ special -= Sommerswerd
    ~ stole{tag} = 1
    **Stolen: Sommerswerd.**
}}
{{ first{tag} < 9 and special ? MagicSpear and stole{tag} == 0:
    ~ special -= MagicSpear
    ~ stole{tag} = 1
    **Stolen: Magic Spear.**
}}
{{ first{tag} < 10 and special ? Firesphere and stole{tag} == 0:
    ~ special -= Firesphere
    ~ stole{tag} = 1
    **Stolen: Firesphere.**
}}
{{ first{tag} < 11 and special ? Crystal and stole{tag} == 0:
    ~ special -= Crystal
    ~ stole{tag} = 1
    **Stolen: Crystal.**
}}
{{ first{tag} < 12 and special ? Medallion and stole{tag} == 0:
    ~ special -= Medallion
    ~ stole{tag} = 1
    **Stolen: Medallion.**
}}
{{ first{tag} < 13 and special ? WhitePass and stole{tag} == 0:
    ~ special -= WhitePass
    ~ stole{tag} = 1
    **Stolen: White Pass.**
}}
{{ first{tag} < 14 and special ? RedPass and stole{tag} == 0:
    ~ special -= RedPass
    ~ stole{tag} = 1
    **Stolen: Red Pass.**
}}
{{ first{tag} < 15 and special ? Ring and stole{tag} == 0:
    ~ special -= Ring
    ~ stole{tag} = 1
    **Stolen: Ring.**
}}
{{ first{tag} < 16 and special ? Statuette and stole{tag} == 0:
    ~ special -= Statuette
    ~ stole{tag} = 1
    **Stolen: Statuette.**
}}
{{ first{tag} < 17 and special ? Orb and stole{tag} == 0:
    ~ special -= Orb
    ~ stole{tag} = 1
    **Stolen: Orb.**
}}
{{ first{tag} < 18 and special ? Cloak and stole{tag} == 0:
    ~ special -= Cloak
    ~ stole{tag} = 1
    **Stolen: Cloak.**
}}
{{ first{tag} < 19 and special ? Pendant and stole{tag} == 0:
    ~ special -= Pendant
    ~ stole{tag} = 1
    **Stolen: Pendant.**
}}
{{ first{tag} < 20 and special ? Helmet and stole{tag} == 0:
    ~ special -= Helmet
    ~ stole{tag} = 1
    **Stolen: Helmet.**
}}
{{ first{tag} < 21 and special ? Chainmail and stole{tag} == 0:
    ~ special -= Chainmail
    ~ stole{tag} = 1
    **Stolen: Chainmail.**
}}
{{ first{tag} < 22 and special ? Ticket and stole{tag} == 0:
    ~ special -= Ticket
    ~ stole{tag} = 1
    **Stolen: Ticket.**
}}
{{ first{tag} < 23 and special ? Seal and stole{tag} == 0:
    ~ special -= Seal
    ~ stole{tag} = 1
    **Stolen: Seal.**
}}
{{ first{tag} < 24 and special ? OrnateKey and stole{tag} == 0:
    ~ special -= OrnateKey
    ~ stole{tag} = 1
    **Stolen: Ornate Key.**
}}
{{ first{tag} < 25 and special ? GlowingCrystal and stole{tag} == 0:
    ~ special -= GlowingCrystal
    ~ stole{tag} = 1
    **Stolen: Glowing Crystal.**
}}
{{ first{tag} < 26 and special ? Diamond and stole{tag} == 0:
    ~ special -= Diamond
    ~ stole{tag} = 1
    **Stolen: Diamond.**
}}
{{ first{tag} < 27 and special ? BlueDisc and stole{tag} == 0:
    ~ special -= BlueDisc
    ~ stole{tag} = 1
    **Stolen: Blue Disc.**
}}
{{ first{tag} < 28 and special ? BlueTriangle and stole{tag} == 0:
    ~ special -= BlueTriangle
    ~ stole{tag} = 1
    **Stolen: Blue Triangle.**
}}
{{ first{tag} < 29 and special ? Effigy and stole{tag} == 0:
    ~ special -= Effigy
    ~ stole{tag} = 1
    **Stolen: Effigy.**
}}
{{ first{tag} < 30 and special ? Bracelet and stole{tag} == 0:
    ~ special -= Bracelet
    ~ stole{tag} = 1
    **Stolen: Bracelet.**
}}
{{ first{tag} < 31 and special ? SilverHelm and stole{tag} == 0:
    ~ special -= SilverHelm
    ~ stole{tag} = 1
    **Stolen: Silver Helm.**
}}
{{ first{tag} < 32 and special ? Waistcoat and stole{tag} == 0:
    ~ special -= Waistcoat
    ~ stole{tag} = 1
    **Stolen: Waistcoat.**
}}"""


def _first(tag):
    return FIRST_DETECT.format(tag=tag)


def _steal1(tag):
    return FIRST_STEAL.format(tag=tag)


def _steal2(tag):
    return SECOND_STEAL.format(tag=tag)


PATCHES = {
    29: [("str",
          "{ has_backpack == 1 and pack_used() < 8 and b9_sabito_doses == 0:",
          "// P16: BluePills convert when full (net-zero 1->1)\n{ has_backpack == 1 and (pack_used() < 8 or b9_has_bluepills == 1) and b9_sabito_doses == 0:")],
    67: [("str",
          "+ {b9_fireseeds > 0} [A Fireseed.] **A Fireseed.** -> sect16",
          "// P16: verb labels (Throw/Use, P9/P11 parity)\n+ {b9_fireseeds > 0} [Throw a Fireseed.] **Throw a Fireseed.** -> sect16"),
         ("str",
          "+ {b9_has_psychic_ring == 1} [A Psychic Ring.] **A Psychic Ring.** -> sect214",
          "+ {b9_has_psychic_ring == 1} [Use the Psychic Ring.] **Use the Psychic Ring.** -> sect214")],
    91: [("str",
          "{ pack_used() > 2:\n    ~ temp _h91c = b9_remove_one_pack_item()\n}\n{ pack_used() > 2:\n    ~ temp _h91d = b9_remove_one_pack_item()\n}",
          "// P16: pack6 fix (4th gate >3, 6->3 exact)\n{ pack_used() > 2:\n    ~ temp _h91c = b9_remove_one_pack_item()\n}\n{ pack_used() > 3:\n    ~ temp _h91d = b9_remove_one_pack_item()\n}")],
    130: [("str",
           "+ {b9_has_mirror == 1} [A Mirror.] **A Mirror.** -> sect237",
           "// P16: verb label (Use, P9/P11 parity)\n+ {b9_has_mirror == 1} [Use the Mirror.] **Use the Mirror.** -> sect237")],
    133: [("str",
           "+ {b9_has_mirror == 1} [A Mirror.] **A Mirror.** -> sect237",
           "// P16: verb label (Use, P9/P11 parity)\n+ {b9_has_mirror == 1} [Use the Mirror.] **Use the Mirror.** -> sect237")],
    145: [("str",
           "+ {b9_lune >= 12 or gold >= 3} [Do so.] **Do so.** -> pay145",
           "// P16: pay label verb (was vague Do-so)\n+ {b9_lune >= 12 or gold >= 3} [Pay for a room.] **Pay for a room.** -> pay145")],
    173: [("str",
           "+ {pack ? Rope} [A Rope.] **A Rope.** -> sect7",
           "// P16: verb label (Use, P9/P11 parity)\n+ {pack ? Rope} [Use a Rope.] **Use a Rope.** -> sect7")],
    177: [("str",
           "{ b9_has_quiver == 0:\n    ~ b9_has_quiver = 1\n    **Took Quiver (Special).**\n}\n~ b9_arrows = b9_arrows + 6\n**Took 6 Arrows. Arrows: {b9_arrows}.**",
           "{ b9_has_quiver == 0:\n    ~ b9_has_quiver = 1\n    **Took Quiver (Special).**\n}\n// P16: arrows gated on Bow (was unconditional +6)\n{ b9_has_bow == 1:\n    ~ b9_arrows = b9_arrows + 6\n    **Took 6 Arrows. Arrows: {b9_arrows}.**\n}")],
    237: [("str",
           "+ [Do not.] **Do not.** -> sect116",
           "// P16: have-no fallback (was vague Do-not)\n+ [Do not have a Bow and Arrows.] **Do not have a Bow and Arrows.** -> sect116")],
    253: [("str",
           "+ {b9_lune >= 10} [Do so.] **Do so.** -> pay253",
           "// P16: pay label verb (was vague Do-so)\n+ {b9_lune >= 10} [Pay 10 Lune.] **Pay 10 Lune.** -> pay253")],
}

# 201 roll-aware (built dynamically for readability).
_OLD201 = ("// P2: steal by roll201 (Special else Backpack, order simplified)\n"
           "~ temp stole201 = 0\n"
           "{ b9_has_psychic_ring == 1:\n"
           "    ~ b9_has_psychic_ring = 0\n"
           "    ~ stole201 = 1\n"
           "    **Stolen: Psychic Ring.**\n"
           "}\n"
           "{ stole201 == 0 and b9_fireseeds > 0:\n"
           "    ~ b9_fireseeds = 0\n"
           "    ~ stole201 = 1\n"
           "    **Stolen: Fireseeds.**\n"
           "}\n"
           "{ stole201 == 0 and b9_has_invitation == 1:\n"
           "    ~ b9_has_invitation = 0\n"
           "    ~ stole201 = 1\n"
           "    **Stolen: Invitation.**\n"
           "}\n"
           "{ stole201 == 0 and b9_has_receipt == 1:\n"
           "    ~ b9_has_receipt = 0\n"
           "    ~ stole201 = 1\n"
           "    **Stolen: Receipt.**\n"
           "}\n"
           "{ stole201 == 0 and b9_has_vashna == 1:\n"
           "    ~ b9_has_vashna = 0\n"
           "    ~ stole201 = 1\n"
           "    **Stolen: Dagger of Vashna.**\n"
           "}\n"
           "{ stole201 == 0 and special ? Firesphere:\n"
           "    ~ special -= Firesphere\n"
           "    ~ stole201 = 1\n"
           "    **Stolen: Firesphere.**\n"
           "}\n"
           "{ stole201 == 0 and LIST_COUNT(special) > 0:\n"
           "    ~ special -= Map\n"
           "    ~ stole201 = 1\n"
           "    **Stolen: Special Item.**\n"
           "}\n"
           "{ stole201 == 0:\n"
           "    ~ temp _p201 = b9_remove_one_pack_item()\n"
           "    **Stolen: Backpack Item.**\n"
           "}\n"
           "// P1: steal roll 0-4 first-Special else second-Special (loud, item P2)\n"
           "~ temp roll201 = roll_rnt()\n"
           "~ b9_stolen_roll = roll201\n"
           "**You pick {roll201}.**")

_NEW201 = ("// P16: roll-aware steal (0-4 first, 5-9 second, <2 -> Backpack per raw) + generic fix\n"
           "// P1: steal roll 0-4 first-Special else second-Special (loud, item P2)\n"
           "~ temp roll201 = roll_rnt()\n"
           "~ b9_stolen_roll = roll201\n"
           "**You pick {roll201}.**\n"
           "~ temp pick201 = roll201\n"

           "~ temp specc201 = b9_special_count()\n"
           "~ temp stole201 = 0\n"
           + _first("201") + "\n"
           "{ specc201 >= 2 and pick201 <= 4:\n"
           + _steal1("201") + "\n"
           "}\n"
           "{ specc201 >= 2 and pick201 >= 5 and stole201 == 0:\n"
           + _steal2("201") + "\n"
           "}\n"
           "{ stole201 == 0:\n"
           "    ~ temp _p201 = b9_remove_one_pack_item()\n"
           "    **Stolen: Backpack Item.**\n"
           "}")

PATCHES[201] = [("str", _OLD201, _NEW201)]

# 273 second-steal.
_OLD273 = ("// P2: steal 2nd Special else 1st else Backpack (order simplified)\n"
           "~ temp stole273 = 0\n"
           "{ b9_has_receipt == 1:\n"
           "    ~ b9_has_receipt = 0\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Receipt.**\n"
           "}\n"
           "{ stole273 == 0 and b9_has_invitation == 1:\n"
           "    ~ b9_has_invitation = 0\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Invitation.**\n"
           "}\n"
           "{ stole273 == 0 and b9_has_psychic_ring == 1:\n"
           "    ~ b9_has_psychic_ring = 0\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Psychic Ring.**\n"
           "}\n"
           "{ stole273 == 0 and b9_fireseeds > 0:\n"
           "    ~ b9_fireseeds = 0\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Fireseeds.**\n"
           "}\n"
           "{ stole273 == 0 and b9_has_vashna == 1:\n"
           "    ~ b9_has_vashna = 0\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Dagger of Vashna.**\n"
           "}\n"
           "// P12: Firesphere/Map steal legs (201 parity; else Backpack)\n"
           "{ stole273 == 0 and special ? Firesphere:\n"
           "    ~ special -= Firesphere\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Firesphere.**\n"
           "}\n"
           "{ stole273 == 0 and LIST_COUNT(special) > 0:\n"
           "    ~ special -= Map\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Special Item.**\n"
           "}\n"
           "{ stole273 == 0:\n"
           "    ~ temp _p273 = b9_remove_one_pack_item()\n"
           "    **Stolen: Backpack Item.**\n"
           "}")

_NEW273 = ("// P16: second-steal (>=2 second, ==1 first, else Backpack) + generic fix\n"
           "// P12: Firesphere/Map steal legs (201 parity; else Backpack)\n"
           "~ temp specc273 = b9_special_count()\n"
           "~ temp stole273 = 0\n"
           + _first("273") + "\n"
           "{ specc273 >= 2:\n"
           + _steal2("273") + "\n"
           "}\n"
           "{ specc273 == 1 and stole273 == 0:\n"
           + _steal1("273") + "\n"
           "}\n"
           "{ stole273 == 0:\n"
           "    ~ temp _p273 = b9_remove_one_pack_item()\n"
           "    **Stolen: Backpack Item.**\n"
           "}")

PATCHES[273] = [("str", _OLD273, _NEW273)]

# 204 forfeit single + generic.
_OLD204 = ("{ b9_has_psychic_ring == 1:\n"
           "        ~ b9_has_psychic_ring = 0\n"
           "    }\n"
           "    { b9_has_psychic_ring == 0 and b9_fireseeds > 0:\n"
           "        ~ b9_fireseeds = 0\n"
           "    }\n"
           "    { b9_has_psychic_ring == 0 and b9_fireseeds == 0 and b9_has_invitation == 1:\n"
           "        ~ b9_has_invitation = 0\n"
           "    }\n"
           "    { b9_has_psychic_ring == 0 and b9_fireseeds == 0 and b9_has_invitation == 0 and b9_has_receipt == 1:\n"
           "        ~ b9_has_receipt = 0\n"
           "    }\n"
           "    { b9_has_psychic_ring == 0 and b9_fireseeds == 0 and b9_has_invitation == 0 and b9_has_receipt == 0 and b9_has_vashna == 1:\n"
           "        ~ b9_has_vashna = 0\n"
           "    }\n"
           "    **Forfeited staked Special Item.**")

_NEW204 = ("// P16: single-forfeit + generic LIST leg (was multi-remove, Map-missing)\n"
           "    ~ temp forf204 = b9_remove_one_special()\n"
           "    **Forfeited staked Special Item.**")

PATCHES[204] = [("str", _OLD204, _NEW204)]

# 261 coin split + dropspec generic + duplicate divert.
PATCHES[261] = [
    ("str",
     "+ {gold > 0 or b9_lune > 0} [Drop a coin.] **Drop a coin.** -> dropcoin261",
     "// P16: coin split Gold-vs-Lune (was auto Gold-first)\n+ {gold > 0} [Drop a Gold Crown.] **Drop a Gold Crown.** -> dropgold261\n+ {b9_lune > 0} [Drop a Lune.] **Drop a Lune.** -> droplune261"),
    ("str",
     "- (dropcoin261)\n{ gold > 0:\n    ~ gold = gold - 1\n    **Dropped 1 Gold Crown. Gold: {gold}.**\n- else:\n    ~ b9_lune = b9_lune - 1\n    **Dropped 1 Lune. Lune: {b9_lune}.**\n}\n-> sect280",
     "- (dropgold261)\n~ gold = gold - 1\n**Dropped 1 Gold Crown. Gold: {gold}.**\n-> sect280\n- (droplune261)\n~ b9_lune = b9_lune - 1\n**Dropped 1 Lune. Lune: {b9_lune}.**\n-> sect280"),
    ("str",
     "{ dropped261 == 0 and LIST_COUNT(special) > 0:\n    ~ special -= Map\n    ~ dropped261 = 1\n    **Dropped Special Item.**\n}\n-> sect280\n-> sect280",
     "{ dropped261 == 0 and special ? Map:\n    ~ special -= Map\n    ~ dropped261 = 1\n    **Dropped Map.**\n}\n{ dropped261 == 0 and special ? Shield:\n    ~ special -= Shield\n    ~ dropped261 = 1\n    **Dropped Shield.**\n}\n{ dropped261 == 0 and special ? Sommerswerd:\n    ~ special -= Sommerswerd\n    ~ dropped261 = 1\n    **Dropped Sommerswerd.**\n}\n{ dropped261 == 0 and special ? MagicSpear:\n    ~ special -= MagicSpear\n    ~ dropped261 = 1\n    **Dropped Magic Spear.**\n}\n{ dropped261 == 0 and LIST_COUNT(special) > 0:\n    ~ temp _d261s = b9_remove_one_special()\n    ~ dropped261 = 1\n    **Dropped Special Item.**\n}\n-> sect280"),
]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P16 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    # Verify.
    if "(pack_used() < 8 or b9_has_bluepills == 1)" not in tables.get(29, ""):
        errors.append("sect29 BluePills full-pack guard missing")
    if "Throw a Fireseed." not in tables.get(67, ""):
        errors.append("sect67 Throw label missing")
    if "Use the Psychic Ring." not in tables.get(67, ""):
        errors.append("sect67 Ring label missing")
    k91 = tables.get(91, "")
    if "{ pack_used() > 3:" not in k91:
        errors.append("sect91 >3 fix missing")
    if "-> sect73" not in k91 or "-> sect246" not in k91:
        errors.append("sect91 RNT diverts missing")
    if "Use the Mirror." not in tables.get(130, ""):
        errors.append("sect130 Mirror label missing")
    if "Use the Mirror." not in tables.get(133, ""):
        errors.append("sect133 Mirror label missing")
    if "Pay for a room." not in tables.get(145, ""):
        errors.append("sect145 pay label missing")
    if "Use a Rope." not in tables.get(173, ""):
        errors.append("sect173 Rope label missing")
    k177 = tables.get(177, "")
    if "{ b9_has_bow == 1:" not in k177 or "Took 6 Arrows" not in k177:
        errors.append("sect177 Bow-gated arrows missing")
    k201 = tables.get(201, "")
    if "b9_special_count()" not in k201 or "first201" not in k201:
        errors.append("sect201 roll-aware missing")
    if k201.find("roll_rnt()") > k201.find("b9_remove_one_pack_item") and "roll_rnt()" in k201:
        errors.append("sect201 roll must precede steal (roll-aware)")
    if "b9_stolen_roll" not in k201 or "You pick" not in k201:
        errors.append("sect201 loud roll missing")
    for d in (62, 334):
        if f"-> sect{d}" not in k201:
            errors.append(f"sect201 divert {d} missing")
    k204 = tables.get(204, "")
    if "b9_remove_one_special()" not in k204:
        errors.append("sect204 generic forfeit missing")
    if "Forfeited staked Special" not in k204:
        errors.append("sect204 Forfeited loud missing")
    if "Do not have a Bow and Arrows." not in tables.get(237, ""):
        errors.append("sect237 have-no label missing")
    if "Pay 10 Lune." not in tables.get(253, ""):
        errors.append("sect253 pay label missing")
    k261 = tables.get(261, "")
    if "Drop a Gold Crown." not in k261 or "Drop a Lune." not in k261:
        errors.append("sect261 coin split missing")
    if "dropgold261" not in k261 or "droplune261" not in k261:
        errors.append("sect261 coin gathers missing")
    if "Dropped Map." not in k261 or "Dropped Shield." not in k261:
        errors.append("sect261 generic Special fix missing")
    if "-> sect280\n-> sect280" in k261:
        errors.append("sect261 duplicate divert still present")
    k273 = tables.get(273, "")
    if "b9_special_count()" not in k273 or "first273" not in k273:
        errors.append("sect273 second-steal missing")
    for d in (94, 334):
        if f"-> sect{d}" not in k273:
            errors.append(f"sect273 divert {d} missing")
    for need in ("function b9_special_count", "function b9_remove_one_special",
                 "OR-merge Bow/Quiver", "special ? MagicSpear"):
        if need not in rules:
            errors.append(f"rules.ink P16 missing {need}")
    # Label audit touched sids.
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append(f"sect{sid} label has digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p16: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p16: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
