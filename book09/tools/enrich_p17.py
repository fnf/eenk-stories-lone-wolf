#!/usr/bin/env python3
"""P17 review round 2 (R2) for Book 9: win-back, restore, loud, labels.

Fixes from Dec 4 R2 audits (section numbers only, no prose):
- 204 stake choice + wager stash (was auto Special-first, no win-back)
- 50 win-back restore (was missing), 302 clear wager (lose)
- 14/33/194/219 Torch only if no Firesphere/Lantern + Tinderbox (was unconditional)
- 201/273 Backpack fallback honest empty (was false Stolen)
- 235 honest 2/1/0 count (was always 2)
- 261 dropspec priority Ring-first canonical (was Invitation-first)
- 177 arrows last (was before Broadsword, strand on Bow-swap)
- 13/58 arrows last + gated on Bow + Left when no Bow (was early unconditional)
- 5 prize swap 2-for-1 when full (was room-gated only, full stuck)
- 71 Return vague -> Return to the avenue
- Bulk Left loud when full: 13/58/155/172/190/265 (was silent-skip)
- Rules (direct): restore_all/nonweapon/weaponlike OR-merge all VARs +
  additive counts + wager stash funcs (b9_stash_wager_*/restore/clear).

Idempotent: knots containing `// P17:` skip explicit ops.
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

MARKER = "// P17:"

PATCHES = {}

# Torch guard (14/33/194/219): same old/new.
_TORCH_OLD = """{ pack ? Torch:
    ~ pack -= Torch
    **Torch burnt out.**
}"""
_TORCH_NEW = """// P17: Torch only if no Firesphere/Lantern (was unconditional erase)
{ pack ? Torch and pack ? Tinderbox and not (special ? Firesphere) and b9_has_lantern == 0:
    ~ pack -= Torch
    **Torch burnt out.**
}"""
for _sid in (14, 33, 194, 219):
    PATCHES[_sid] = [("str", _TORCH_OLD, _TORCH_NEW)]

# 201 fallback honest.
PATCHES[201] = [("str",
"""{ stole201 == 0:
    ~ temp _p201 = b9_remove_one_pack_item()
    **Stolen: Backpack Item.**
}""",
"""// P17: honest empty-pack (was false Stolen)
{ stole201 == 0:
    ~ temp _p201 = b9_remove_one_pack_item()
    { _p201 == 1:
        **Stolen: Backpack Item.**
    }
    { _p201 == 0:
        **Nothing to steal (pack empty).**
    }
}""")]

# 273 fallback honest.
PATCHES[273] = [("str",
"""{ stole273 == 0:
    ~ temp _p273 = b9_remove_one_pack_item()
    **Stolen: Backpack Item.**
}""",
"""// P17: honest empty-pack (was false Stolen)
{ stole273 == 0:
    ~ temp _p273 = b9_remove_one_pack_item()
    { _p273 == 1:
        **Stolen: Backpack Item.**
    }
    { _p273 == 0:
        **Nothing to steal (pack empty).**
    }
}""")]

# 235 honest count.
PATCHES[235] = [("str",
"""~ temp _s235a = b9_remove_one_pack_item()
~ temp _s235b = b9_remove_one_pack_item()
**Stolen: 2 Backpack Items. Pack: {pack_used()}/8.**""",
"""// P17: honest 2/1/0 count (was always 2)
~ temp _s235a = b9_remove_one_pack_item()
~ temp _s235b = b9_remove_one_pack_item()
{ _s235a == 1 and _s235b == 1:
    **Stolen: 2 Backpack Items. Pack: {pack_used()}/8.**
}
{ (_s235a + _s235b) == 1:
    **Stolen: 1 Backpack Item. Pack: {pack_used()}/8.**
}
{ _s235a == 0 and _s235b == 0:
    **Nothing to steal (pack empty).**
}""")]

# 50 win-back.
PATCHES[50] = [("str",
"+ [Talk to the tavern owner.] **Talk to the tavern owner.** -> sect268",
"""// P17: win-back restore (was missing, C1)
~ temp _rw50 = b9_restore_wager()
{ _rw50 == 1:
    **Returned staked items.**
}
+ [Talk to the tavern owner.] **Talk to the tavern owner.** -> sect268""")]

# 302 clear.
PATCHES[302] = [("str",
"+ [Talk to Guyuk the tavern owner.] **Talk to Guyuk the tavern owner.** -> sect268",
"""// P17: clear wager lose (silent, forfeit already loud at 204)
~ b9_clear_wager()
+ [Talk to Guyuk the tavern owner.] **Talk to Guyuk the tavern owner.** -> sect268""")]

# 71 label.
PATCHES[71] = [("str",
"+ [Return.] **Return.** -> sect175",
"""// P17: expand vague Return (was 1-word)
+ [Return to the avenue.] **Return to the avenue.** -> sect175""")]

# 5 swaps.
PATCHES[5] = [("str",
"+ [Done.] **Done.** -> prize5_done",
"""// P17: swap 2-for-1 when full (was room-gated only, full 8/8 stuck)
+ {took5 < 2 and b9_has_bowl == 0 and has_backpack == 1 and pack_used() >= 8} [Swap 2 for Silver Bowl.] **Swap 2 for Silver Bowl.** ->
    ~ temp _sw5b1 = b9_remove_one_pack_item()
    ~ temp _sw5b2 = b9_remove_one_pack_item()
    ~ b9_has_bowl = 1
    ~ took5 = took5 + 1
    **Swapped 2 for Silver Bowl (Backpack).**
    -> prize5
+ {took5 < 2 and b9_has_golddust == 0 and has_backpack == 1 and pack_used() >= 8} [Swap 2 for Vial of Gold Dust.] **Swap 2 for Vial of Gold Dust.** ->
    ~ temp _sw5g1 = b9_remove_one_pack_item()
    ~ temp _sw5g2 = b9_remove_one_pack_item()
    ~ b9_has_golddust = 1
    ~ took5 = took5 + 1
    **Swapped 2 for Vial of Gold Dust (Backpack).**
    -> prize5
+ {took5 < 2 and b9_has_altarcloth == 0 and has_backpack == 1 and pack_used() >= 8} [Swap 2 for Altar Cloth.] **Swap 2 for Altar Cloth.** ->
    ~ temp _sw5a1 = b9_remove_one_pack_item()
    ~ temp _sw5a2 = b9_remove_one_pack_item()
    ~ b9_has_altarcloth = 1
    ~ took5 = took5 + 1
    **Swapped 2 for Altar Cloth (Backpack).**
    -> prize5
+ {took5 < 2 and b9_has_scroll_honour == 0 and has_backpack == 1 and pack_used() >= 8} [Swap 2 for Scroll of Honour.] **Swap 2 for Scroll of Honour.** ->
    ~ temp _sw5s1 = b9_remove_one_pack_item()
    ~ temp _sw5s2 = b9_remove_one_pack_item()
    ~ b9_has_scroll_honour = 1
    ~ took5 = took5 + 1
    **Swapped 2 for Scroll of Honour (Backpack).**
    -> prize5
+ {took5 < 2 and b9_has_anklets == 0 and has_backpack == 1 and pack_used() >= 8} [Swap 2 for Jadin Anklets.] **Swap 2 for Jadin Anklets.** ->
    ~ temp _sw5j1 = b9_remove_one_pack_item()
    ~ temp _sw5j2 = b9_remove_one_pack_item()
    ~ b9_has_anklets = 1
    ~ took5 = took5 + 1
    **Swapped 2 for Jadin Anklets (Backpack).**
    -> prize5
+ [Done.] **Done.** -> prize5_done""")]

# 177 arrows last (keep P16 marker).
PATCHES[177] = [("str",
"""// P16: arrows gated on Bow (was unconditional +6)
{ b9_has_bow == 1:
    ~ b9_arrows = b9_arrows + 6
    **Took 6 Arrows. Arrows: {b9_arrows}.**
}
-> b9_offer_weapon(Broadsword) ->
-> b9_offer_weapon(Warhammer) ->
-> sect197""",
"""-> b9_offer_weapon(Broadsword) ->
-> b9_offer_weapon(Warhammer) ->
// P16: arrows gated on Bow (was unconditional +6)
// P17: arrows last (was before Broadsword, stranded on Bow-swap)
{ b9_has_bow == 1:
    ~ b9_arrows = b9_arrows + 6
    **Took 6 Arrows. Arrows: {b9_arrows}.**
}
-> sect197""")]

# 204 rework.
_OLD204 = """// P2: forfeit stake (1 Special else 3 Backpack) + riddle ages 50->50 else->302
{ b9_has_psychic_ring == 1 or b9_fireseeds > 0 or b9_has_invitation == 1 or b9_has_receipt == 1 or b9_has_vashna == 1 or LIST_COUNT(special) > 0:
    // P16: single-forfeit + generic LIST leg (was multi-remove, Map-missing)
    ~ temp forf204 = b9_remove_one_special()
    **Forfeited staked Special Item.**
- else:
    ~ temp _f204a = b9_remove_one_pack_item()
    ~ temp _f204b = b9_remove_one_pack_item()
    ~ temp _f204c = b9_remove_one_pack_item()
    **Forfeited 3 staked Backpack Items.**
}
+ [Answer 50.] **Answer 50.** -> sect50
+ [Answer 40.] **Answer 40.** -> wrong204
+ [Answer 60.] **Answer 60.** -> wrong204
+ [Answer 30.] **Answer 30.** -> wrong204
+ [Cannot answer.] **Cannot answer.** -> sect302
- (wrong204)
**Wrong answer.**
-> sect302"""

_NEW204 = """// P2: forfeit stake (1 Special else 3 Backpack) + riddle ages 50->50 else->302
// P16: single-forfeit + generic LIST leg (was multi-remove, Map-missing)
// P17: stake choice + wager stash (was auto Special-first, no win-back)
~ temp has_spec204 = 0
{ b9_has_psychic_ring == 1 or b9_fireseeds > 0 or b9_has_invitation == 1 or b9_has_receipt == 1 or b9_has_vashna == 1 or LIST_COUNT(special) > 0:
    ~ has_spec204 = 1
}
~ temp has_pack3_204 = 0
{ pack_used() >= 3:
    ~ has_pack3_204 = 1
}
{ has_spec204 == 1 and has_pack3_204 == 0:
    ~ temp _st204s = b9_stash_wager_special()
    { _st204s == 1:
        **Forfeited staked Special Item.**
    }
    { _st204s == 0:
        **Nothing to forfeit (empty).**
    }
    -> riddle204
}
{ has_spec204 == 0:
    ~ temp _st204a = b9_stash_wager_pack()
    ~ temp _st204b = b9_stash_wager_pack()
    ~ temp _st204c = b9_stash_wager_pack()
    { (_st204a + _st204b + _st204c) == 3:
        **Forfeited 3 staked Backpack Items.**
    }
    { (_st204a + _st204b + _st204c) > 0 and (_st204a + _st204b + _st204c) < 3:
        **Forfeited staked Backpack Items.**
    }
    { (_st204a + _st204b + _st204c) == 0:
        **Nothing to forfeit (empty).**
    }
    -> riddle204
}
+ {has_spec204 == 1 and has_pack3_204 == 1} [Stake 1 Special Item.] **Stake 1 Special Item.** -> stake_spec204
+ {has_spec204 == 1 and has_pack3_204 == 1} [Stake 3 Backpack Items.] **Stake 3 Backpack Items.** -> stake_pack204
- (stake_spec204)
~ temp _ss204 = b9_stash_wager_special()
{ _ss204 == 1:
    **Forfeited staked Special Item.**
}
{ _ss204 == 0:
    **Nothing to forfeit (empty).**
}
-> riddle204
- (stake_pack204)
~ temp _sp204a = b9_stash_wager_pack()
~ temp _sp204b = b9_stash_wager_pack()
~ temp _sp204c = b9_stash_wager_pack()
{ (_sp204a + _sp204b + _sp204c) == 3:
    **Forfeited 3 staked Backpack Items.**
}
{ (_sp204a + _sp204b + _sp204c) > 0 and (_sp204a + _sp204b + _sp204c) < 3:
    **Forfeited staked Backpack Items.**
}
{ (_sp204a + _sp204b + _sp204c) == 0:
    **Nothing to forfeit (empty).**
}
-> riddle204
- (riddle204)
+ [Answer 50.] **Answer 50.** -> sect50
+ [Answer 40.] **Answer 40.** -> wrong204
+ [Answer 60.] **Answer 60.** -> wrong204
+ [Answer 30.] **Answer 30.** -> wrong204
+ [Cannot answer.] **Cannot answer.** -> sect302
- (wrong204)
**Wrong answer.**
-> sect302"""

PATCHES[204] = [("str", _OLD204, _NEW204)]

# 261 priority align.
_OLD261SPEC = """- (dropspec261)
~ temp dropped261 = 0
{ b9_has_invitation == 1:
    ~ b9_has_invitation = 0
    ~ dropped261 = 1
    **Dropped Invitation.**
}
{ dropped261 == 0 and b9_has_receipt == 1:
    ~ b9_has_receipt = 0
    ~ dropped261 = 1
    **Dropped Receipt.**
}
{ dropped261 == 0 and b9_has_psychic_ring == 1:
    ~ b9_has_psychic_ring = 0
    ~ dropped261 = 1
    **Dropped Psychic Ring.**
}
{ dropped261 == 0 and b9_fireseeds > 0:
    ~ b9_fireseeds = b9_fireseeds - 1
    ~ dropped261 = 1
    **Dropped Fireseed. Left: {b9_fireseeds}.**
}
{ dropped261 == 0 and b9_has_vashna == 1:
    ~ b9_has_vashna = 0
    ~ dropped261 = 1
    **Dropped Dagger of Vashna.**
}
{ dropped261 == 0 and special ? Firesphere:
    ~ special -= Firesphere
    ~ dropped261 = 1
    **Dropped Firesphere.**
}
{ dropped261 == 0 and special ? Map:
    ~ special -= Map
    ~ dropped261 = 1
    **Dropped Map.**
}
{ dropped261 == 0 and special ? Shield:
    ~ special -= Shield
    ~ dropped261 = 1
    **Dropped Shield.**
}
{ dropped261 == 0 and special ? Sommerswerd:
    ~ special -= Sommerswerd
    ~ dropped261 = 1
    **Dropped Sommerswerd.**
}
{ dropped261 == 0 and special ? MagicSpear:
    ~ special -= MagicSpear
    ~ dropped261 = 1
    **Dropped Magic Spear.**
}
{ dropped261 == 0 and LIST_COUNT(special) > 0:
    ~ temp _d261s = b9_remove_one_special()
    ~ dropped261 = 1
    **Dropped Special Item.**
}
-> sect280"""

_NEW261SPEC = """- (dropspec261)
~ temp dropped261 = 0
// P17: dropspec Ring-first canonical (was Invitation-first, 201/273 parity)
{ b9_has_psychic_ring == 1:
    ~ b9_has_psychic_ring = 0
    ~ dropped261 = 1
    **Dropped Psychic Ring.**
}
{ dropped261 == 0 and b9_fireseeds > 0:
    ~ b9_fireseeds = b9_fireseeds - 1
    ~ dropped261 = 1
    **Dropped Fireseed. Left: {b9_fireseeds}.**
}
{ dropped261 == 0 and b9_has_invitation == 1:
    ~ b9_has_invitation = 0
    ~ dropped261 = 1
    **Dropped Invitation.**
}
{ dropped261 == 0 and b9_has_receipt == 1:
    ~ b9_has_receipt = 0
    ~ dropped261 = 1
    **Dropped Receipt.**
}
{ dropped261 == 0 and b9_has_vashna == 1:
    ~ b9_has_vashna = 0
    ~ dropped261 = 1
    **Dropped Dagger of Vashna.**
}
{ dropped261 == 0 and special ? Map:
    ~ special -= Map
    ~ dropped261 = 1
    **Dropped Map.**
}
{ dropped261 == 0 and special ? Shield:
    ~ special -= Shield
    ~ dropped261 = 1
    **Dropped Shield.**
}
{ dropped261 == 0 and special ? Sommerswerd:
    ~ special -= Sommerswerd
    ~ dropped261 = 1
    **Dropped Sommerswerd.**
}
{ dropped261 == 0 and special ? MagicSpear:
    ~ special -= MagicSpear
    ~ dropped261 = 1
    **Dropped Magic Spear.**
}
{ dropped261 == 0 and special ? Firesphere:
    ~ special -= Firesphere
    ~ dropped261 = 1
    **Dropped Firesphere.**
}
{ dropped261 == 0 and LIST_COUNT(special) > 0:
    ~ temp _d261s = b9_remove_one_special()
    ~ dropped261 = 1
    **Dropped Special Item.**
}
-> sect280"""

PATCHES[261] = [("str", _OLD261SPEC, _NEW261SPEC)]

# 13 arrows last + gated + Left.
PATCHES[13] = [("str",
"""-> b9_offer_bow ->
~ b9_arrows = b9_arrows + 3
**Took 3 Arrows. Arrows: {b9_arrows}.**
{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:
    ~ b9_has_blanket = 1
    **Took Blanket (Backpack).**
}
-> b9_offer_weapon(Spear) ->
-> sect181""",
"""-> b9_offer_bow ->
{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:
    ~ b9_has_blanket = 1
    **Took Blanket (Backpack).**
}
// P17: Left Blanket when full (was silent-skip)
{ has_backpack == 1 and pack_used() >= 8 and b9_has_blanket == 0:
    **Left Blanket (pack full).**
}
-> b9_offer_weapon(Spear) ->
// P17: arrows last + gated on Bow (was early unconditional, strand risk)
{ b9_has_bow == 1:
    ~ b9_arrows = b9_arrows + 3
    **Took 3 Arrows. Arrows: {b9_arrows}.**
}
{ b9_has_bow == 0:
    **Left 3 Arrows (no Bow).**
}
-> sect181""")]

# 58 arrows last + gated + Lefts.
PATCHES[58] = [("str",
"""-> b9_offer_bow ->
-> offer_pack(Flask) ->
~ b9_arrows = b9_arrows + 6
**Took 6 Arrows. Arrows: {b9_arrows}.**
{ b9_has_quiver == 0:
    ~ b9_has_quiver = 1
    **Took Quiver (Special).**
}
-> b9_offer_weapon(Broadsword) ->
{ has_backpack == 1 and pack_used() < 8 and b9_has_lantern == 0:
    ~ b9_has_lantern = 1
    **Took Lantern (Backpack).**
}
-> b9_offer_weapon(Dagger) ->
-> sect124""",
"""-> b9_offer_bow ->
-> offer_pack(Flask) ->
{ b9_has_quiver == 0:
    ~ b9_has_quiver = 1
    **Took Quiver (Special).**
}
-> b9_offer_weapon(Broadsword) ->
{ has_backpack == 1 and pack_used() < 8 and b9_has_lantern == 0:
    ~ b9_has_lantern = 1
    **Took Lantern (Backpack).**
}
// P17: Left Lantern when full (was silent-skip)
{ has_backpack == 1 and pack_used() >= 8 and b9_has_lantern == 0:
    **Left Lantern (pack full).**
}
-> b9_offer_weapon(Dagger) ->
// P17: arrows last + gated on Bow (was early unconditional, strand risk)
{ b9_has_bow == 1:
    ~ b9_arrows = b9_arrows + 6
    **Took 6 Arrows. Arrows: {b9_arrows}.**
}
{ b9_has_bow == 0:
    **Left 6 Arrows (no Bow).**
}
-> sect124"""),
("str",
"""{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:
    ~ b9_has_blanket = 1
    **Took Blanket (Backpack).**
}
-> b9_offer_weapon(Mace) ->""",
"""{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:
    ~ b9_has_blanket = 1
    **Took Blanket (Backpack).**
}
// P17: Left Blanket when full (was silent-skip)
{ has_backpack == 1 and pack_used() >= 8 and b9_has_blanket == 0:
    **Left Blanket (pack full).**
}
-> b9_offer_weapon(Mace) ->""")]

# 155 Lefts.
PATCHES[155] = [
("str",
"""{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:
    ~ b9_has_blanket = 1
    **Took Blanket (Backpack).**
}
{ has_backpack == 1 and pack_used() < 8 and b9_has_bluepills == 0:""",
"""{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:
    ~ b9_has_blanket = 1
    **Took Blanket (Backpack).**
}
// P17: Left Blanket when full (was silent-skip)
{ has_backpack == 1 and pack_used() >= 8 and b9_has_blanket == 0:
    **Left Blanket (pack full).**
}
{ has_backpack == 1 and pack_used() < 8 and b9_has_bluepills == 0:"""),
("str",
"""{ has_backpack == 1 and pack_used() < 8 and b9_has_bluepills == 0:
    ~ b9_has_bluepills = 1
    **Took Vial of Blue Pills (Backpack).**
}""",
"""{ has_backpack == 1 and pack_used() < 8 and b9_has_bluepills == 0:
    ~ b9_has_bluepills = 1
    **Took Vial of Blue Pills (Backpack).**
}
// P17: Left Blue Pills when full (was silent-skip)
{ has_backpack == 1 and pack_used() >= 8 and b9_has_bluepills == 0:
    **Left Vial of Blue Pills (pack full).**
}""")]

# 172 Lefts (7).
def _left155_172(var, took, left):
    old = """{ has_backpack == 1 and pack_used() < 8 and %s == 0:
    ~ %s = 1
    **%s.**
}""" % (var, var, took)
    new = """{ has_backpack == 1 and pack_used() < 8 and %s == 0:
    ~ %s = 1
    **%s.**
}
// P17: Left %s when full (was silent-skip)
{ has_backpack == 1 and pack_used() >= 8 and %s == 0:
    **%s.**
}""" % (var, var, took, left, var, left)
    return ("str", old, new)

PATCHES[172] = [
_left155_172("b9_has_candlestick", "Took Silver Candlestick (Backpack)", "Left Silver Candlestick (pack full)"),
_left155_172("b9_has_lantern", "Took Lantern (Backpack)", "Left Lantern (pack full)"),
_left155_172("b9_has_whistle", "Took Brass Whistle (Backpack)", "Left Brass Whistle (pack full)"),
_left155_172("b9_has_blanket", "Took Blanket (Backpack)", "Left Blanket (pack full)"),
_left155_172("b9_has_goblet", "Took Silver Goblet (Backpack)", "Left Silver Goblet (pack full)"),
_left155_172("b9_has_jacket", "Took Silk Jacket (Backpack)", "Left Silk Jacket (pack full)"),
_left155_172("b9_has_decanter", "Took Crystal Decanter (Backpack)", "Left Crystal Decanter (pack full)"),
]

# 190 Lefts (3).
PATCHES[190] = [
_left155_172("b9_has_lantern", "Took Lantern (Backpack)", "Left Lantern (pack full)"),
_left155_172("b9_has_blanket", "Took Blanket (Backpack)", "Left Blanket (pack full)"),
_left155_172("b9_has_comb", "Took Comb (Backpack)", "Left Comb (pack full)"),
]

# 265 Lefts (3).
PATCHES[265] = [
_left155_172("b9_has_comb", "Took Comb (Backpack)", "Left Comb (pack full)"),
_left155_172("b9_has_lantern", "Took Lantern (Backpack)", "Left Lantern (pack full)"),
_left155_172("b9_has_blanket", "Took Blanket (Backpack)", "Left Blanket (pack full)"),
]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P17 marker (bug)",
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
    k204 = tables.get(204, "")
    if "b9_stash_wager_special()" not in k204 or "Stake 1 Special Item." not in k204:
        errors.append("sect204 wager choice missing")
    if "riddle204" not in k204 or "stake_spec204" not in k204:
        errors.append("sect204 riddle gathers missing")
    for d in (50, 302):
        if f"-> sect{d}" not in k204:
            errors.append(f"sect204 divert {d} missing")
    if "b9_restore_wager()" not in tables.get(50, ""):
        errors.append("sect50 restore missing")
    if "b9_clear_wager()" not in tables.get(302, ""):
        errors.append("sect302 clear missing")
    for sid in (14, 33, 194, 219):
        k = tables.get(sid, "")
        if "not (special ? Firesphere)" not in k or "b9_has_lantern == 0" not in k:
            errors.append(f"sect{sid} Torch guard missing")
    for sid, tag in ((201, "201"), (273, "273")):
        k = tables.get(sid, "")
        if "Nothing to steal (pack empty)." not in k:
            errors.append(f"sect{sid} honest empty missing")
    if "Nothing to steal (pack empty)." not in tables.get(235, ""):
        errors.append("sect235 honest count missing")
    k261 = tables.get(261, "")
    if "Dropped Psychic Ring." not in k261:
        errors.append("sect261 Ring leg missing")
    # Ring must precede Invitation (canonical).
    if k261.find("Dropped Psychic Ring.") > k261.find("Dropped Invitation."):
        errors.append("sect261 priority not Ring-first")
    k177 = tables.get(177, "")
    if k177.find("Took 6 Arrows") < k177.find("Broadsword"):
        errors.append("sect177 arrows not last")
    for sid in (13, 58):
        k = tables.get(sid, "")
        if "{ b9_has_bow == 1:" not in k or "Left" not in k or "Arrows (no Bow)" not in k:
            errors.append(f"sect{sid} arrows gated missing")
    k5 = tables.get(5, "")
    if "Swap 2 for Silver Bowl." not in k5 or "Swapped 2 for" not in k5:
        errors.append("sect5 swap missing")
    if "Return to the avenue." not in tables.get(71, ""):
        errors.append("sect71 avenue label missing")
    for sid in (13, 58, 155, 172, 190, 265):
        if "Left" not in tables.get(sid, "") or "(pack full)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Left loud missing")
    for need in ("function b9_stash_wager_special", "function b9_stash_wager_pack",
                 "function b9_restore_wager", "function b9_clear_wager",
                 "OR-merge all VARs", "OR-merge Bow/Quiver/Vashna"):
        if need not in rules:
            errors.append(f"rules.ink P17 missing {need}")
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
    print(f"p17: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p17: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
