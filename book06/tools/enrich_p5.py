#!/usr/bin/env python3
"""P5 sword/danger/Continue + Bow/Quiver/arrow strict for Book 6 (idempotent).

Sword: 295 gating (Sword->321 requires Sword, Attack->257 requires no Sword,
Flee->182 free, per source) + entry notice + 321/270 verify (no patch).
Bow: field legs gate on Bow+Arrow (162/278/85/153/224/219), 141 tourney
Bow-only verify, 340 no-erase (provides 3), 301 erase 1.
Shops: 98 weapon buys to b6_offer_buy_weapon + Bow total cap + 8 swaps,
139/158 offer_weapon to b6_offer_weapon, 76 verify plain-Bow-only.
Quiver: 212 picker + Quiver options (counts via b6_count_specials P5).
Danger: 4 suffixes (226/242, 318/349, 310/323, 347/161 free-choice death).
Notices: 295 sword + 26 Jakan trap. Readability: verify PASS (no splits).
Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book06/rules.ink P5 (b6_weapons_total, b6_can_take_bow,
b6_has_arrows, b6_offer_weapon, b6_offer_buy_weapon, Quiver counts).

Idempotent: knots already containing `// P5:` skip explicit ops; danger
pass skips knots already containing the danger tag.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re,
                    DANGER_TAG as DANGER)

HERE = Path(__file__).resolve().parent
BOOK06 = HERE.parent
FULL = BOOK06 / "build" / "full"
CHUNKS = book_paths(BOOK06).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). P9: +299/316 twins, 321/295 altar, 244x2 bridge, 117/143 ride-back, 217 stand, 285 lair, 228/288 wine.
DANGER_MAP = {226: 242, 318: 349, 310: 323, 347: 161, 299: 161, 316: 161, 321: 257, 295: 257, 244: [218, 329], 117: 52, 143: 52, 217: 311, 285: 192, 228: 84, 288: 84}

# Warnings (mechanics wording only, not book prose; B5 parity).
WARN_SWORD = "**Warning: without the Sommerswerd the attack is fatal.**"
WARN_TRAP = "**Warning: with the Jakan a 0 ends the contest even if winning.**"

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
PATCHES = {
    299: [("str",
           "+ {gold >= 1} [Hand over all your Gold Crowns without offering any resistance to the robbers.] **Hand over all your Gold Crowns without offering any resistance to the robbers.** -> sect161",
           "// P5: shorten to 347 twin (fits Danger 85; P9)\n+ {gold >= 1} [Hand over all your Gold Crowns without offering any resistance.] **Hand over all your Gold Crowns without offering any resistance.** -> sect161")],
    295: [("str",
           "+ [The Sommerswerd.] **The Sommerswerd.** -> sect321\n+ [Attack the leader.] **Attack the leader.** -> sect257\n+ [Turn and flee.] **Turn and flee.** -> sect182",
           "// P5: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P5: Sword->321 requires Sword, Attack->257 requires no Sword, Flee free (per source; P11 Raise verb)\n"
           "+ {has_sommerswerd() == 1} [Raise the Sommerswerd.] **Raise the Sommerswerd.** -> sect321\n"
           "+ {has_sommerswerd() == 0} [Attack the leader.] **Attack the leader.** -> sect257\n"
           "+ [Turn and flee.] **Turn and flee.** -> sect182")],
    162: [("str",
           "+ [A Bow.] **A Bow.** -> sect198\n+ [Do not have a Bow.] **Do not have a Bow.** -> sect343",
           "// P5: Bow+Arrow gate (field shot needs Quiver+Arrow per equipmnt; fallback covers no Bow/arrows, label kept)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect198\n"
           "+ [Do not have a Bow.] **Do not have a Bow.** -> sect343")],
    278: [("str",
           "+ [A Bow.] **A Bow.** -> sect198\n+ [Do not have a Bow.] **Do not have a Bow.** -> sect343",
           "// P5: Bow+Arrow gate (field shot needs Quiver+Arrow per equipmnt; fallback covers no Bow/arrows, label kept)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect198\n"
           "+ [Do not have a Bow.] **Do not have a Bow.** -> sect343")],
    85: [("str",
          "+ [A Bow.] **A Bow.** -> sect178\n+ [Mount your horse and give chase.] **Mount your horse and give chase.** -> sect39",
          "// P5: Bow+Arrow gate (178 field shot needs Arrow; fallback covers no Bow/arrows)\n"
          "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect178\n"
          "+ [Mount your horse and give chase.] **Mount your horse and give chase.** -> sect39")],
    153: [("str",
           "+ [A Bow.] **A Bow.** -> sect178",
           "// P5: Bow+Arrow gate (178 field shot needs Arrow)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [A Bow.] **A Bow.** -> sect178")],
    224: [("str",
           "+ {b6_bow_held() == 1} [Use it.] **Use it.** -> sect170",
           "// P5: Bow+Arrow gate (170 field shot needs Arrow; 92/286 free kept)\n"
           "+ {b6_bow_held() == 1 and b6_arrows > 0} [Use it.] **Use it.** -> sect170")],
    219: [("str",
           "// P2: Bow check (301 own/borrowed else 78)\n{ b6_bow_held() == 1:\n    -> sect301\n- else:\n    -> sect78\n}",
           "// P2: Bow check (301 own/borrowed else 78)\n"
           "// P5: Bow+Arrow check (301 field shot needs Arrow per equipmnt)\n"
           "{ b6_bow_held() == 1 and b6_arrows > 0:\n"
           "    -> sect301\n"
           "- else:\n"
           "    -> sect78\n"
           "}")],
    # Silent-boring RNT (Dec 4): 340 boring silent (P1/P3 markers carry boring silent).
    340: [("str",
           "// P1: 3-dice sum Bow+3 <=7->103 else->26 (boring silent)\n// P3: Jakan break-0 (any 0 breaks borrowed Jakan, fail to 103)\n~ b6_use_arrow()\n~ b6_use_arrow()\n~ b6_use_arrow()\n",
           "// P1: 3-dice sum Bow+3 <=7->103 else->26 (boring silent)\n"
           "// P3: Jakan break-0 (any 0 breaks borrowed Jakan, fail to 103)\n"
           "// P5: no erase (tourney provides 3 per source; P1 erases removed)\n")],
    301: [("str",
           "Trembling with pain and fury, he staggers to his feet and demands his cloak from the innkeeper before stumbling into the night with a welter of threats and curses.\n-> sect281",
           "Trembling with pain and fury, he staggers to his feet and demands his cloak from the innkeeper before stumbling into the night with a welter of threats and curses.\n"
           "// P5: erase 1 Arrow (field shot per equipmnt; P10: loud)\n"
           "~ b6_use_arrow()\n"
           "**Fired 1 Arrow. Arrows: {b6_arrows}.**\n"
           "-> sect281")],
    209: [("str",
           "-> sect344",
           "// P5: erase 1 Arrow (field shot per equipmnt; P10: 209 Bow-only via 334 gate)\n"
           "~ b6_use_arrow()\n"
           "**Fired 1 Arrow. Arrows: {b6_arrows}.**\n"
           "-> sect344")],
    26: [("str",
          "~ temp trap = -1\n{ b6_has_jakan == 1 and b6_jakan_broken == 0:\n    ~ trap = 0\n}\n// P3: offer Alether pre-combat",
          "~ temp trap = -1\n"
          "{ b6_has_jakan == 1 and b6_jakan_broken == 0:\n"
          "    ~ trap = 0\n"
          "}\n"
          "// P5: trap notice (Jakan 0 ends contest even on win; 0 divert)\n"
          "{ b6_has_jakan == 1 and b6_jakan_broken == 0:\n"
          "    " + WARN_TRAP + "\n"
          "}\n"
          "// P3: offer Alether pre-combat")],
    98: [("str",
          "// P2: weapon shop buy+sell + arrows 2-for-1/4-for-1 (Short Sword via Sword)\n-> offer_buy_weapon(Broadsword, 7) ->\n-> offer_buy_weapon(Dagger, 2) ->\n-> offer_buy_weapon(Warhammer, 6) ->\n-> offer_buy_weapon(Spear, 5) ->\n-> offer_buy_weapon(Mace, 4) ->\n-> offer_buy_weapon(Axe, 3) ->\n-> offer_buy_weapon(Quarterstaff, 3) ->\n-> offer_buy_weapon(Sword, 4) ->",
          "// P2: weapon shop buy+sell + arrows 2-for-1/4-for-1 (Short Sword via Sword)\n"
          "// P5: Bow-aware buys (total<2 + swap-Bow via b6_offer_buy_weapon)\n"
          "-> b6_offer_buy_weapon(Broadsword, 7) ->\n"
          "-> b6_offer_buy_weapon(Dagger, 2) ->\n"
          "-> b6_offer_buy_weapon(Warhammer, 6) ->\n"
          "-> b6_offer_buy_weapon(Spear, 5) ->\n"
          "-> b6_offer_buy_weapon(Mace, 4) ->\n"
          "-> b6_offer_buy_weapon(Axe, 3) ->\n"
          "-> b6_offer_buy_weapon(Quarterstaff, 3) ->\n"
          "-> b6_offer_buy_weapon(Sword, 4) ->"),
         ("str",
          "+ {gold >= 7 and b6_bow_held() == 0} [Buy Bow (7GC)] **Buy Bow (7GC)** ->\n    ~ add_gold(0 - 7)\n    ~ b6_has_bow = 1\n    **Bought Bow.**\n    -> s98arrows\n+ [Skip Bow] **Skip Bow.** -> s98arrows",
          "// P5: Bow total cap (counts to 2) + 8 swaps when at cap\n"
          "+ {gold >= 7 and b6_can_take_bow() == 1} [Buy Bow (7GC)] **Buy Bow (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Axe} [Buy Bow, swap Axe (7GC)] **Buy Bow, swap Axe (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Axe)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Axe.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Sword} [Buy Bow, swap Sword (7GC)] **Buy Bow, swap Sword (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Sword)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Sword.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Dagger} [Buy Bow, swap Dagger (7GC)] **Buy Bow, swap Dagger (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Dagger)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Dagger.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Mace} [Buy Bow, swap Mace (7GC)] **Buy Bow, swap Mace (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Mace)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Mace.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Quarterstaff} [Buy Bow, swap Quarterstaff (7GC)] **Buy Bow, swap Quarterstaff (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Quarterstaff)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Quarterstaff.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Spear} [Buy Bow, swap Spear (7GC)] **Buy Bow, swap Spear (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Spear)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Spear.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Warhammer} [Buy Bow, swap Warhammer (7GC)] **Buy Bow, swap Warhammer (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Warhammer)\n"
          "    ~ b6_has_bronin = 0\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Warhammer.**\n"
          "    -> s98arrows\n"
          "+ {gold >= 7 and b6_bow_held() == 0 and b6_weapons_total() >= 2 and weapons ? Broadsword} [Buy Bow, swap Broadsword (7GC)] **Buy Bow, swap Broadsword (7GC)** ->\n"
          "    ~ add_gold(0 - 7)\n"
          "    ~ drop_weapon(Broadsword)\n"
          "    ~ b6_has_bow = 1\n"
          "    **Bought Bow, swapped Broadsword.**\n"
          "    -> s98arrows\n"
          "+ [Skip Bow] **Skip Bow.** -> s98arrows")],
    139: [("str",
           "-> offer_weapon(Axe) ->\n-> offer_weapon(Dagger) ->",
           "// P5: Bow-aware takes (total<2 + swap-Bow)\n"
           "-> b6_offer_weapon(Axe) ->\n"
           "-> b6_offer_weapon(Dagger) ->")],
    158: [("str",
           "-> offer_weapon(Quarterstaff) ->",
           "// P5: Bow-aware takes (total<2 + swap-Bow)\n"
           "-> b6_offer_weapon(Quarterstaff) ->"),
          ("str",
           "-> offer_weapon(Mace) ->",
           "-> b6_offer_weapon(Mace) ->"),
          ("str",
           "-> offer_weapon(Sword) ->\n-> sect175",
           "-> b6_offer_weapon(Sword) ->\n-> sect175")],
    212: [("str",
           "+ {b6_has_silverbow == 1} [Give Silver Bow (1/2)] **Give Silver Bow (1/2).** ->\n    ~ b6_has_silverbow = 0\n    **Gave Silver Bow (1/2).**\n    -> s212pick2\n- (s212pick2)",
           "+ {b6_has_silverbow == 1} [Give Silver Bow (1/2)] **Give Silver Bow (1/2).** ->\n"
           "    ~ b6_has_silverbow = 0\n"
           "    **Gave Silver Bow (1/2).**\n"
           "    -> s212pick2\n"
           "// P5: Quiver counts as 1 Special (clear arrows on give)\n"
           "+ {b6_has_quiver == 1} [Give Quiver (1/2)] **Give Quiver (1/2).** ->\n"
           "    ~ b6_has_quiver = 0\n"
           "    ~ b6_arrows = 0\n"
           "    **Gave Quiver (1/2).**\n"
           "    -> s212pick2\n"
           "- (s212pick2)"),
          ("str",
           "+ {b6_has_silverbow == 1} [Give Silver Bow (2/2)] **Give Silver Bow (2/2).** ->\n    ~ b6_has_silverbow = 0\n    **Gave Silver Bow (2/2).**\n    -> sect39",
           "+ {b6_has_silverbow == 1} [Give Silver Bow (2/2)] **Give Silver Bow (2/2).** ->\n"
           "    ~ b6_has_silverbow = 0\n"
           "    **Gave Silver Bow (2/2).**\n"
           "    -> sect39\n"
           "// P5: Quiver counts as 1 Special (clear arrows on give)\n"
           "+ {b6_has_quiver == 1} [Give Quiver (2/2)] **Give Quiver (2/2).** ->\n"
           "    ~ b6_has_quiver = 0\n"
           "    ~ b6_arrows = 0\n"
           "    **Gave Quiver (2/2).**\n"
           "    -> sect39")],
}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B5-P5 shape; P9: list targets for 244)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, tgt_raw in sorted(DANGER_MAP.items()):
            tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
            if sid not in knots:
                continue
            knot = knots[sid]
            # P10: per-leg skip (coarse MARKER+DANGER skipped partial 244; repair remaining legs).
            _all = True
            for _t in tgts:
                if not re.search(r"\+.*\(Danger!\).*-> sect%d" % _t, knot):
                    _all = False
                    break
            if _all:
                skipped.append(sid)
                continue
            ok = True
            for tgt in tgts:
                if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, knot):
                    continue  # P10: leg already dangered, no dup marker.
                pat = danger_choice_re(tgt, indented=True)  # P10: indented-tolerant (B3 precedent).
                m = pat.search(knot)
                if not m:
                    errors.append(f"sect{sid} missing choice ->sect{tgt}")
                    ok = False
                    break
                prefix, lab1 = m.group(1), m.group(2)
                new_label = add_danger(lab1)
                if len(new_label) > 85:
                    errors.append(f"sect{sid} danger label exceeds 85")
                    ok = False
                    break
                marker_line = f"// P5: danger suffix (->sect{tgt} death)\n"
                old_line = m.group(0)
                new_line = danger_choice_line(prefix, new_label, tgt)
                knot = knot.replace(old_line, marker_line + new_line, 1)
            if not ok:
                continue
            knots[sid] = knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def main():
    errors = []
    # Phase A: explicit PATCHES.
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 06 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes.
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # 295 gating.
    k = tables.get(295, "")
    if "has_sommerswerd() == 1" not in k or "has_sommerswerd() == 0" not in k:
        errors.append("sect295 Sword gating missing")
    if WARN_SWORD not in k:
        errors.append("sect295 entry notice missing")
    if "-> sect321" not in k or "-> sect257" not in k or "-> sect182" not in k:
        errors.append("sect295 divert targets 321/257/182 missing")
    # 321 compat: inbound only from 295 (sword-gated).
    inbound321 = []
    for sid, txt in tables.items():
        if sid == 321:
            continue
        # crude inbound: look for -> sect321 in code (strip comments).
        for ln in txt.splitlines():
            code = ln.split("//")[0]
            if "-> sect321" in code:
                inbound321.append(sid)
                break
    if inbound321 != [295]:
        errors.append(f"sect321 inbound want [295] got {sorted(inbound321)}")
    # 270 undead-double verify.
    k270 = tables.get(270, "")
    if "double_eloss = 1" not in k270 or "has_sommerswerd() == 1" not in k270:
        errors.append("sect270 undead-double Sword-gate missing")
    # Bow gates verify.
    for sid in (162, 278, 85, 153, 224):
        if "b6_arrows > 0" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow+Arrow gate missing")
    if "b6_arrows > 0" not in tables.get(219, ""):
        errors.append("sect219 Bow+Arrow check missing")
    # 340 no-erase verify (no use_arrow left).
    k340 = tables.get(340, "")
    if "b6_use_arrow()" in k340:
        errors.append("sect340 still erases arrows (want none, tourney provides)")
    if "b6_bow_bonus()" not in k340:
        errors.append("sect340 bow bonus missing")
    # 301 erase verify.
    if "b6_use_arrow()" not in tables.get(301, ""):
        errors.append("sect301 arrow erase missing")
    # 209 erase verify (P10: field shot via 334 Bow+Arrow gate).
    if "b6_use_arrow()" not in tables.get(209, ""):
        errors.append("sect209 arrow erase missing")
    # Arrow loud verify (P10: every erase prints).
    for _sid in (20, 56, 95, 170, 178, 209, 243, 268, 301):
        if "Fired 1 Arrow" not in tables.get(_sid, ""):
            errors.append(f"sect{_sid} arrow loud missing")
    # 98/139/158 wrapper verify.
    if "b6_offer_buy_weapon" not in tables.get(98, ""):
        errors.append("sect98 B6 buy wrapper missing")
    if "b6_can_take_bow" not in tables.get(98, ""):
        errors.append("sect98 Bow cap missing")
    for sid in (139, 158):
        if "b6_offer_weapon" not in tables.get(sid, ""):
            errors.append(f"sect{sid} B6 offer wrapper missing")
    # 212 Quiver verify.
    k212 = tables.get(212, "")
    if "Give Quiver (1/2)" not in k212 or "Give Quiver (2/2)" not in k212:
        errors.append("sect212 Quiver picker missing")
    # 26 trap notice.
    if WARN_TRAP not in tables.get(26, ""):
        errors.append("sect26 trap notice missing")
    # Danger verify (P10: per-leg, 244 has 2).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    # Readability verify (no over-long; splits not needed P5 beyond P2 sect1).
    # Mirror qa_full knot_wrapped (P2 split marker + Continue paging).
    long_knots = []
    for sid, txt in tables.items():
        lines = txt.splitlines()
        has_split = ('// P2: split long' in txt) or ('// P5: split long' in txt)
        if has_split:
            pages = []
            cur = 0
            for ln in lines:
                s = ln.strip()
                if s.startswith('+ [Continue'):
                    pages.append(cur)
                    cur = 0
                    continue
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):  # P10: bare ** pre-fix_bold is code
                    continue
                cur += len(s) + 1
            pages.append(cur)
            chars = max(pages) if pages else 0
            wrapped = chars / 60.0
        else:
            chars = 0
            for ln in lines:
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):  # P10: bare ** pre-fix_bold is code
                    continue
                chars += len(s) + 1
            wrapped = chars / 60.0
        if wrapped > 40:
            long_knots.append((sid, round(wrapped, 1)))
    if long_knots:
        errors.append(f"readability over-long (want none P5): {long_knots[:10]}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
