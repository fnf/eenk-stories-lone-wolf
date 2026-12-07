#!/usr/bin/env python3
"""P16 R1 (logic fixes + label honesty) for Book 10 (idempotent).

Explicit fixes (5 sids, source-proven vs sect*.htm div.maintext):
- 16/44/66 arrow honesty (enemy archer/sniper fires at you, you dodge
  via RNT Hunt+3 <=2->264 <=5->121 else->319; no player Bow use in
  source; P1 coded invented b10_use_arrow+Fired, removed; 121/319 Bow
  gates to 36 already consume honestly, no double-count).
- 284 arrow honesty (arrows fly at you, you survive via RNT
  Animal/Hunt+3 <=4->236 else->183; no player Bow use in source; P1
  invented b10_use_arrow+Fired, removed).
- 218 wager opp double-0 (anyone double-nought wins automatically;
  P2 coded player double-0 auto-win only, opp sums hid dice; track 4
  opp dice o218a1/a2/b1/b2, player-first win else opp double-0
  auto-loss loud; 6 rolls + Lune-first + tie-push + exit29 kept).

Pack edges audit (0-patch, source-proven clean):
- 265 lose3 slots 4-6 + halve pouch + ->294 (order-simplified LIST
  unordered 0-safe loud, positional abstracted).
- 340 lose4 slots 2/3/5/7 + lose1 Special player-choice + halve pouch
  + -4 + ->294 (0-safe, Sommerswerd exempt, nothing-net).
Roll-aware audit (0-patch, 0 RNT in 340 source; player-choice stepper
33-branch + net correct, not roll-ordered).
Bow strict audit (14 held+arrow + 131>=2 + Fire verbs + open fallbacks).
Arrow honest audit (10 remain: 36/70/76/96/109/119/131/147/293 single
+ 344 2-shot, 0-safe + Fired loud; 16/44/66/284 removed).
Labels audit (<=85, no sect numbers, distinct per knot).

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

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
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks
RULES = BOOK10 / "rules.ink"

MARKER = "// P16:"

PATCHES = {
    16: [("str",
          "// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n"
          "~ temp fired16 = b10_use_arrow()\n"
          "{ fired16 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n"
          "}\n"
          "~ temp roll = roll_rnt()\n",
          "// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n"
          "// P16: arrow honesty (enemy fires, you dodge; no player Bow use, removed invented b10_use_arrow+Fired)\n"
          "~ temp roll = roll_rnt()\n")],
    44: [("str",
          "// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n"
          "~ temp fired44 = b10_use_arrow()\n"
          "{ fired44 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n"
          "}\n"
          "~ temp roll = roll_rnt()\n",
          "// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n"
          "// P16: arrow honesty (enemy fires, you dodge; no player Bow use, removed invented b10_use_arrow+Fired)\n"
          "~ temp roll = roll_rnt()\n")],
    66: [("str",
          "// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n"
          "~ temp fired66 = b10_use_arrow()\n"
          "{ fired66 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n"
          "}\n"
          "~ temp roll = roll_rnt()\n",
          "// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n"
          "// P16: arrow honesty (enemy fires, you dodge; no player Bow use, removed invented b10_use_arrow+Fired)\n"
          "~ temp roll = roll_rnt()\n")],
    284: [("str",
           "// P1: Animal/Hunt+3 + arrow 0-safe <=4->236 else->183 (boring silent)\n"
           "~ temp fired284 = b10_use_arrow()\n"
           "{ fired284 == 1:\n"
           "    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n"
           "}\n"
           "~ temp roll = roll_rnt()\n",
           "// P1: Animal/Hunt+3 + arrow 0-safe <=4->236 else->183 (boring silent)\n"
           "// P16: arrow honesty (arrows fly at you, you survive; no player Bow use, removed invented b10_use_arrow+Fired)\n"
           "~ temp roll = roll_rnt()\n")],
    218: [("str",
           "    ~ y218a = roll_rnt()\n"
           "    ~ y218b = roll_rnt()\n"
           "    ~ you218 = y218a + y218b\n"
           "    ~ opp218a = roll_rnt() + roll_rnt()\n"
           "    ~ opp218b = roll_rnt() + roll_rnt()\n",
           "    // P16: opp dice tracked (anyone double-0 wins; player-first, else opp auto-loss)\n"
           "    ~ y218a = roll_rnt()\n"
           "    ~ y218b = roll_rnt()\n"
           "    ~ you218 = y218a + y218b\n"
           "    ~ temp o218a1 = roll_rnt()\n"
           "    ~ temp o218a2 = roll_rnt()\n"
           "    ~ temp o218b1 = roll_rnt()\n"
           "    ~ temp o218b2 = roll_rnt()\n"
           "    ~ opp218a = o218a1 + o218a2\n"
           "    ~ opp218b = o218b1 + o218b2\n"),
          ("str",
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
           "    }\n",
           "    { y218a == 0 and y218b == 0:\n"
           "        ~ b10_lune = b10_lune + 24\n"
           "        **Double zero! Automatic win: +24 Lune. Lune: {b10_lune}.**\n"
           "    - else:\n"
           "        { (o218a1 == 0 and o218a2 == 0) or (o218b1 == 0 and o218b2 == 0):\n"
           "            **Opponent Bullseyes ({opp218a}/{opp218b})! Automatic loss: lost stake.**\n"
           "        - else:\n"
           "            { you218 > best218:\n"
           "                ~ b10_lune = b10_lune + 24\n"
           "                **You {you218} vs {opp218a}/{opp218b}: won +24 Lune. Lune: {b10_lune}.**\n"
           "            - else:\n"
           "                { you218 == best218:\n"
           "                    { staked_lune218 == 1:\n"
           "                        ~ b10_lune = b10_lune + 12\n"
           "                    - else:\n"
           "                        ~ gold = gold + 3\n"
           "                    }\n"
           "                    **You {you218} vs {opp218a}/{opp218b}: tie, stake returned.**\n"
           "                - else:\n"
           "                    **You {you218} vs {opp218a}/{opp218b}: lost stake.**\n"
           "                }\n"
           "            }\n"
           "        }\n"
           "    }\n")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P16 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Explicit verify: 16/44/66/284 no arrow, Hunt/RNT preserved.
    for sid in (16, 44, 66):
        k = tables.get(sid, "")
        if "b10_use_arrow()" in k:
            errors.append(f"sect{sid} arrow remains (want removed, no player Bow use)")
        if f"fired{sid}" in k:
            errors.append(f"sect{sid} fired temp remains (want removed)")
        if "Fired 1 Arrow" in k:
            errors.append(f"sect{sid} Fired loud remains (want removed)")
        if "arrow honesty" not in k:
            errors.append(f"sect{sid} P16 honesty note missing")
        if "b10_has_disc(Huntmastery)" not in k or "roll = roll + 3" not in k:
            errors.append(f"sect{sid} Hunt+3 missing (P16 must preserve)")
        for frag in ("roll <= 2", "roll <= 5"):
            if frag not in k:
                errors.append(f"sect{sid} threshold {frag} missing")
        for d in (264, 121, 319):
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
        if "// silent RNT" not in k:
            errors.append(f"sect{sid} silent marker missing")
        if "You pick" in k:
            errors.append(f"sect{sid} unexpected You pick (boring should be silent)")
    k284 = tables.get(284, "")
    if "b10_use_arrow()" in k284 or "fired284" in k284 or "Fired 1 Arrow" in k284:
        errors.append("sect284 arrow remains (want removed, no player Bow use)")
    if "arrow honesty" not in k284:
        errors.append("sect284 P16 honesty note missing")
    if "b10_has_disc(AnimalControl)" not in k284 or "b10_has_disc(Huntmastery)" not in k284:
        errors.append("sect284 Animal/Hunt gate missing")
    if "roll <= 4" not in k284:
        errors.append("sect284 threshold roll <= 4 missing")
    for d in (236, 183):
        if f"-> sect{d}" not in k284:
            errors.append(f"sect284 divert {d} missing")
    # 218 verify: 6 rolls + Lune-first + tie-push + double-0 both + exit29.
    k218 = tables.get(218, "")
    if k218.count("roll_rnt()") != 6:
        errors.append(f"sect218 roll_rnt count {k218.count('roll_rnt()')} (want 6x)")
    for frag in ("o218a1", "o218a2", "o218b1", "o218b2",
                 "opp218a = o218a1 + o218a2", "opp218b = o218b1 + o218b2"):
        if frag not in k218:
            errors.append(f"sect218 opp dice {frag} missing")
    if "(o218a1 == 0 and o218a2 == 0) or (o218b1 == 0 and o218b2 == 0)" not in k218:
        errors.append("sect218 opp double-0 gate missing")
    if "Opponent Bullseyes" not in k218 or "Automatic loss" not in k218:
        errors.append("sect218 opp double-0 auto-loss loud missing")
    if "Double zero! Automatic win" not in k218:
        errors.append("sect218 player double-0 auto-win missing (P16 must preserve)")
    if "Staked 12 Lune" not in k218 or "Staked 3 Gold Crowns" not in k218:
        errors.append("sect218 stake loud missing")
    if "tie, stake returned" not in k218:
        errors.append("sect218 tie-push missing")
    if "won +24 Lune" not in k218:
        errors.append("sect218 win +24 Lune missing")
    if "-> sect29" not in k218:
        errors.append("sect218 divert 29 missing (no-divert rule)")
    if "b10_lune >= 12 or gold >= 3" not in k218:
        errors.append("sect218 Lune-first gate missing")
    # Pack edges audit (265 lose3 + 340 lose4 0-safe + halve + loud + divert).
    for sid, n in ((265, 3), (340, 4)):
        k = tables.get(sid, "")
        if k.count("b10_remove_one_pack_item()") != n:
            errors.append(f"sect{sid} pack removes {k.count('b10_remove_one_pack_item()')} (want {n}x)")
        if "Lost {" not in k and "Backpack Items" not in k:
            errors.append(f"sect{sid} pack loss loud missing")
        if "~ gold = gold / 2" not in k:
            errors.append(f"sect{sid} pouch halve missing")
        if "-> sect294" not in k:
            errors.append(f"sect{sid} divert 294 missing")
    # Roll-aware audit (340 0 RNT, player-choice stepper + exempt + net).
    k340 = tables.get(340, "")
    if "roll_rnt()" in k340:
        errors.append("sect340 unexpected RNT (want 0, player-choice not roll-ordered)")
    if "LIST_COUNT(special)" not in k340:
        errors.append("sect340 Special count missing")
    if "special ? Sommerswerd" not in k340:
        errors.append("sect340 Sommerswerd exempt missing")
    if "[No Special Item.]" not in k340 or "No Special Item to lose." not in k340:
        errors.append("sect340 nothing-net missing")
    if k340.count("[Lose ") < 30:
        errors.append(f"sect340 Lose legs {k340.count('[Lose ')} (want >=30 player-choice)")
    # Bow strict preserved (P9 14 + 131>=2).
    for sid in (8, 22, 26, 52, 59, 67, 121, 153, 155, 213, 283, 319, 329):
        if "b10_bow_held() == 1 and b10_arrows >= 1" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow strict missing (P16 must preserve P9)")
    if "b10_bow_held() == 1 and b10_arrows >= 2" not in tables.get(131, ""):
        errors.append("sect131 Bow >=2 missing (P16 must preserve P9)")
    # Arrow honest 10 preserved (single 9 + 344 2-shot).
    for sid in (36, 70, 76, 96, 109, 119, 131, 147, 293):
        k = tables.get(sid, "")
        if "b10_use_arrow()" not in k or "Fired 1 Arrow. Arrows:" not in k:
            errors.append(f"sect{sid} honest arrow erase missing (P16 must preserve)")
    k344 = tables.get(344, "")
    if k344.count("b10_use_arrow()") != 2 or "Fired 2 Arrows" not in k344:
        errors.append("sect344 2-shot honest missing (P16 must preserve)")
    # P9/P10/P11 preserved spot-checks.
    if "Lost 2 END. (END:" not in tables.get(121, ""):
        errors.append("sect121 loud END missing (P16 must preserve P9)")
    if "+ {b10_has_disc(PsiSurge)} [Use Psi-surge.]" not in tables.get(107, ""):
        errors.append("sect107 Psi-surge missing (P16 must preserve P10)")
    if "[Use a Rope.]" not in tables.get(62, ""):
        errors.append("sect62 Rope noun missing (P16 must preserve P11)")
    # Danger/notices preserved.
    for sid, tgt in ((114, 189), (190, 63), (190, 347), (221, 207),
                     (246, 343), (316, 63), (316, 347)):
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} danger divert {tgt} missing (P16 must preserve)")
    for sid in (114, 190, 221, 246, 316):
        if "(Danger!)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} danger suffix missing")
    for sid, frag in ((71, "without the Sommerswerd or a Bullwhip"),
                      (228, "without the Sommerswerd or a Bullwhip"),
                      (256, "without a Bullwhip, Firesphere, Torch and Tinderbox, or Lantern")):
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} notice missing")
    # Label audit for touched sids.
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
