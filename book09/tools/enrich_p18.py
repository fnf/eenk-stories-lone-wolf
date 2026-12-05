#!/usr/bin/env python3
"""P18 review round 3 (R3) for Book 9: steal-restore, gates, RNT, labels.

Fixes from Dec 4 R3 audits (section numbers only, no prose):
- 201/273 stash stolen Special/Pack for 155 win-back (was delete-only)
- 155 restore stolen before fixed loot (was missing)
- 240 Invitation gate for 136 (was ungated, 193 parity)
- 346 clear Backpack + container on full discard (was missing)
- 314 RNT only on escape (was pre-roll before Bow/combat)
- 253 core-action verb (was leftover-conditional 44ch)
- 237 Fire verb (was noun, Bow parity)
- Rules (direct): stolen stash VARs + stash/restore funcs + Tutelary WM gate.

Idempotent: knots containing `// P18:` skip explicit ops.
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

MARKER = "// P18:"

PATCHES = {}

# 240 Invitation gate (193 parity).
PATCHES[240] = [("str",
"+ [Show it to him.] **Show it to him.** -> sect136",
"""// P18: Invitation gate (was ungated, 193 parity)
+ {b9_has_invitation == 1} [Show the Invitation to him.] **Show the Invitation to him.** -> sect136""")]

# 253 core-action verb (strip conditional-wish prefix).
PATCHES[253] = [("str",
"+ [You either try to enter the barracks unseen.] **You either try to enter the barracks unseen.** -> sect68",
"""// P18: core-action verb (was leftover-conditional 44ch)
+ [Enter the barracks unseen.] **Enter the barracks unseen.** -> sect68""")]

# 237 Fire verb (Bow parity).
PATCHES[237] = [("str",
"+ {b9_bow_held() == 1 and b9_arrows >= 2} [A Bow and at least two Arrows.] **A Bow and at least two Arrows.** -> sect184",
"""// P18: Fire verb (was noun, Bow parity)
+ {b9_bow_held() == 1 and b9_arrows >= 2} [Fire your Bow.] **Fire your Bow.** -> sect184""")]

# 346 full-discard clear (329->346 sole inbound).
PATCHES[346] = [("str",
"""// P2: Div gate 298 (41 open)
+ {b9_has_disc(Divination)}""",
"""// P18: clear full-discard (was missing, 329->346 retains)
~ pack = ()
~ meals = 0
~ b9_has_lantern = 0
~ b9_has_blanket = 0
~ b9_has_comb = 0
~ b9_has_mirror = 0
~ b9_has_whistle = 0
~ b9_has_candlestick = 0
~ b9_has_goblet = 0
~ b9_has_jacket = 0
~ b9_has_decanter = 0
~ b9_has_bowl = 0
~ b9_has_golddust = 0
~ b9_has_altarcloth = 0
~ b9_has_scroll_honour = 0
~ b9_has_anklets = 0
~ b9_has_bluepills = 0
~ b9_sabito_doses = 0
~ b9_has_boza = 0
~ has_backpack = 0
**Discarded Backpack and contents.**
// P2: Div gate 298 (41 open)
+ {b9_has_disc(Divination)}""")]
# 155 restore stolen before fixed loot.
PATCHES[155] = [("str",
"""// P2: loot Dagger/2Meals/28Lune/Blanket/BluePills + Curing gate 29
-> b9_offer_weapon(Dagger) ->""",
"""// P2: loot Dagger/2Meals/28Lune/Blanket/BluePills + Curing gate 29
// P18: restore stolen (was missing, 201/273 win-back)
~ temp _rs155 = b9_restore_stolen()
{ _rs155 == 1:
    **Recovered stolen item.**
}
-> b9_offer_weapon(Dagger) ->""")]

# 314 RNT only on escape (was pre-roll).
_OLD314 = """// P1: bow-gated 183 + fight 244 + escape roll 0-3->293 else->257 (boring silent)
~ temp roll314 = roll_rnt()
// silent RNT (boring turn-to, no stakes text)
// P9: Bow strict held+arrow + label verb (244/escape open)
+ {b9_bow_held() == 1 and b9_arrows >= 1} [Fire your Bow.] **Fire your Bow.** -> sect183
+ [Draw a hand weapon and prepare for combat.] **Draw a hand weapon and prepare for combat.** -> sect244
+ {roll314 <= 3} [If the number you have picked is 0\u20133.] **If the number you have picked is 0\u20133.** -> sect293
+ {roll314 > 3} [If it is 4\u20139.] **If it is 4\u20139.** -> sect257"""

_NEW314 = """// P1: bow-gated 183 + fight 244 + escape roll 0-3->293 else->257 (boring silent)
// P18: roll only on escape (was pre-roll, consumed RNG on Bow/combat)
// P9: Bow strict held+arrow + label verb (244/escape open)
+ {b9_bow_held() == 1 and b9_arrows >= 1} [Fire your Bow.] **Fire your Bow.** -> sect183
+ [Draw a hand weapon and prepare for combat.] **Draw a hand weapon and prepare for combat.** -> sect244
+ [Try to escape.] **Try to escape.** -> escape314
- (escape314)
~ temp roll314 = roll_rnt()
// silent RNT (boring turn-to, no stakes text)
+ {roll314 <= 3} [If the number you have picked is 0\u20133.] **If the number you have picked is 0\u20133.** -> sect293
+ {roll314 > 3} [If it is 4\u20139.] **If it is 4\u20139.** -> sect257"""
PATCHES[314] = [("str", _OLD314, _NEW314)]


# 201/273 stash: regex global replacements (indent-preserving).
STASH_RES = [
    (r"(^[ \t]*)~ b9_has_psychic_ring = 0", r"\1~ b9_has_psychic_ring = 0\n\1~ b9_stolen_ring = 1"),
    (r"(^[ \t]*)~ b9_fireseeds = 0", r"\1~ b9_stolen_fireseeds = b9_fireseeds\n\1~ b9_fireseeds = 0"),
    (r"(^[ \t]*)~ b9_has_invitation = 0", r"\1~ b9_has_invitation = 0\n\1~ b9_stolen_invitation = 1"),
    (r"(^[ \t]*)~ b9_has_receipt = 0", r"\1~ b9_has_receipt = 0\n\1~ b9_stolen_receipt = 1"),
    (r"(^[ \t]*)~ b9_has_vashna = 0", r"\1~ b9_has_vashna = 0\n\1~ b9_stolen_vashna = 1"),
]
_SPECIAL_LIST = ["Map", "Shield", "Sommerswerd", "MagicSpear", "Firesphere",
    "Crystal", "Medallion", "WhitePass", "RedPass", "Ring", "Statuette",
    "Orb", "Cloak", "Pendant", "Helmet", "Chainmail", "Ticket", "Seal",
    "OrnateKey", "GlowingCrystal", "Diamond", "BlueDisc", "BlueTriangle",
    "Effigy", "Bracelet", "SilverHelm", "Waistcoat"]
for _sp in _SPECIAL_LIST:
    STASH_RES.append(
        (rf"(^[ \t]*)~ special -= {_sp}", rf"\1~ special -= {_sp}\n\1~ b9_stolen_special += {_sp}"))


def patch_stolen_stash(errors):
    """Global stash insertions for 201/273 (replace-all, indent-preserving)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        if not p.exists():
            continue
        text = read_text(p)
        head, spans = split_knots(text)
        # Build sid->(start,end) map
        table = {}
        for sid, s, e in spans:
            table[sid] = (s, e)
        dirty = False
        # Process in reverse offset order to keep spans valid (single write per file)
        for sid in (201, 273):
            if sid not in table:
                continue
            s, e = table[sid]
            knot = text[s:e]
            if MARKER in knot:
                skipped.append(sid)
                continue
            orig = knot
            # Pack fallback: stash instead of delete (same 1/0 return).
            knot = knot.replace("b9_remove_one_pack_item()", "b9_stash_stolen_pack()")
            # Special stash (global).
            for pat, repl in STASH_RES:
                knot = re.sub(pat, repl, knot, flags=re.M)
            # Marker: prepend to first P16 line.
            if "// P16:" in knot:
                knot = knot.replace("// P16:", "// P18: stash stolen for 155 restore (was delete-only)\n// P16:", 1)
            else:
                errors.append(f"sect{sid} P16 anchor missing for P18 marker")
                continue
            if knot == orig:
                errors.append(f"sect{sid} stash no-op (patterns missed)")
                continue
            if MARKER not in knot:
                errors.append(f"sect{sid}: patched but no P18 marker (bug)")
                continue
            # Splice back (adjust subsequent spans in same file)
            text = text[:s] + knot + text[e:]
            # Re-split to refresh offsets for next sid in same file (201/273 different files, but safe)
            _, spans = split_knots(text)
            table = {}
            for _sid, _s, _e in spans:
                table[_sid] = (_s, _e)
            dirty = True
            patched.append(sid)
        if dirty:
            write_text(p, text)
    return patched, skipped


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P18 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        return 1
    patched, skipped = res
    p2, s2 = patch_stolen_stash(errors)
    patched = patched + p2
    skipped = skipped + s2
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    # Verify.
    for sid in (201, 273):
        k = tables.get(sid, "")
        if "b9_stash_stolen_pack()" not in k:
            errors.append(f"sect{sid} pack stash missing")
        if "b9_stolen_special +=" not in k:
            errors.append(f"sect{sid} special stash missing")
        if "b9_stolen_ring = 1" not in k and "b9_stolen_invitation = 1" not in k:
            errors.append(f"sect{sid} flag stash missing")
    if "b9_restore_stolen()" not in tables.get(155, ""):
        errors.append("sect155 restore missing")
    if "Recovered stolen item." not in tables.get(155, ""):
        errors.append("sect155 loud missing")
    k240 = tables.get(240, "")
    if "b9_has_invitation == 1" not in k240 or "Show the Invitation" not in k240:
        errors.append("sect240 gate missing")
    for d in (136, 279, 343):
        if f"-> sect{d}" not in k240:
            errors.append(f"sect240 divert {d} missing")
    k346 = tables.get(346, "")
    if "has_backpack = 0" not in k346 or "Discarded Backpack" not in k346:
        errors.append("sect346 clear missing")
    if "pack = ()" not in k346 or "meals = 0" not in k346:
        errors.append("sect346 pack/meals missing")
    k314 = tables.get(314, "")
    if "escape314" not in k314 or "Try to escape." not in k314:
        errors.append("sect314 escape missing")
    if k314.count("roll314 = roll_rnt()") != 1:
        errors.append("sect314 roll count wrong")
    # Pre-roll must be gone from top (roll after escape gather).
    if "escape314" in k314:
        pre = k314.split("escape314")[0]
        if "roll314 = roll_rnt()" in pre:
            errors.append("sect314 pre-roll still present")
    for d in (183, 244, 293, 257):
        if f"-> sect{d}" not in k314:
            errors.append(f"sect314 divert {d} missing")
    if "Enter the barracks unseen." not in tables.get(253, ""):
        errors.append("sect253 label missing")
    k237 = tables.get(237, "")
    if "[Fire your Bow.]" not in k237:
        errors.append("sect237 label missing")
    if "b9_stash_stolen_pack()" not in rules or "b9_restore_stolen()" not in rules:
        errors.append("rules stolen funcs missing")
    if "b9_stolen_special" not in rules:
        errors.append("rules stolen VARs missing")
    if "b9_has_disc(Weaponmastery) == 1" not in rules:
        errors.append("rules WM gate missing")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1
    print(f"P18 done: patched={sorted(patched)} skipped={sorted(skipped)}")
    # Missing/divert sanity (info only, no prose).
    report_missing(PATCHES, set(tables.keys()), [])
    print(f"TODO remaining: {todo_counts(FULL, CHUNKS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
