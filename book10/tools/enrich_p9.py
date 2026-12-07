#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud fixes) for Book 10 (idempotent, stdlib only).

Fixes P1/P2 deferred strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes / 0-divert loud). Section numbers, stat
numbers and Ink code templates only. Match patterns avoid prose (Ink
code context + divert targets + P1/P2/P3/P5 markers).

Bow strict (held+arrow, open fallbacks, no invented diverts):
- 8->131, 22->293, 26->147, 52->109, 59->76, 67->119, 121->36,
  153->131, 155->96, 213->147, 283->131, 319->36, 329->70 upgraded
  to held+arrow (raw "If you have a Bow", arrows required to fire;
  59/121/283/319 P2 held-only, rest P2 ungated).
- 131->344 gated >=2 (raw 2-archer volley, 344 plural shot; 166/251 open).
Arrow erases (all-Bow inbound, 0-safe b10_use_arrow, B9-P9 parity):
- 36 (121+319), 131 (8+153+283), 147 (26+213) multi all-Bow;
  70 (329), 76 (59), 96 (155), 109 (52), 119 (67), 293 (22) sole;
  344 (131 Fire, 2-shot honest). 16/44/66/284 P1 already consume.
Labels (<=85, no section numbers, core-action honest, distinct):
- Fire-your-Bow 8/26/52/59/67/121/153/155/213/283/319/329 +
  22 globe kept + 131 Fire-at-men kept.
Loud END value (flavor kept + actual END, 0 divert):
- 15/26/34/64/77/99/121/134/135/192/208/210/213/215/228/233/
  236/253/254/257/261/283/309/310/316/340. 29 P3 already loud.
Danger: P5 7 legs verified preserved, no new free-choice deaths.
Readability: no new prose, labels <=85, P2 splits kept.
Loop: no new loops (218 Bullseyes max8 preserved).

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P9:` skip explicit ops.
Fails loudly (exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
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

MARKER = "// P9:"

BOW1 = "{b10_bow_held() == 1 and b10_arrows >= 1}"
BOW2 = "{b10_bow_held() == 1 and b10_arrows >= 2}"


def loud_end(n):
    return ("// P9: loud END value (flavor kept)\n"
            "**Lost %d END. (END: {lw_end})**\n" % n)


def loss_insert(n):
    old = ("~ lw_end = lw_end - %d\n~ check_death()\n{lw_dead:\n"
           "    -> game_over\n}\n" % n)
    new = old + loud_end(n)
    return (old, new)


def erase1(sid, note):
    old = None
    new = ("// P9: arrow erase entry (%s; 0-safe)\n" % note
           + "~ temp fired%d = b10_use_arrow()\n" % sid
           + "{ fired%d == 1:\n" % sid
           + "    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n"
           + "}\n")
    return new


PATCHES = {
    8: [("str",
          "+ [Use it.] **Use it.** -> sect131",
          "// P9: Bow strict held+arrow + label verb (166/251 open)\n"
          "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect131")],
    15: [("str",) + loss_insert(1)],
    22: [("str",
          "+ [Fire an Arrow at one of the globes.] **Fire an Arrow at one of the globes.** -> sect293",
          "// P9: Bow strict held+arrow (199 open, label kept)\n"
          "+ " + BOW1 + " [Fire an Arrow at one of the globes.] **Fire an Arrow at one of the globes.** -> sect293")],
    26: [("str",) + loss_insert(1),
         ("str",
          "+ [Use it.] **Use it.** -> sect147",
          "// P9: Bow strict held+arrow + label verb (174 open)\n"
          "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect147")],
    34: [("str",) + loss_insert(2)],
    36: [("str",
          "+ [Run forward to search the body.] **Run forward to search the body.** -> sect296",
          erase1(36, "all-Bow inbound 121+319")
          + "+ [Run forward to search the body.] **Run forward to search the body.** -> sect296")],
    52: [("str",
          "+ [Use it.] **Use it.** -> sect109",
          "// P9: Bow strict held+arrow + label verb (320/136 open)\n"
          "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect109")],
    59: [("str",
          "+ {b10_bow_held() == 1} [Use it.] **Use it.** -> sect76",
          "// P9: Bow strict held+arrow + label verb (311 open)\n"
          "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect76")],
    64: [("str",) + loss_insert(5)],
    67: [("str",
          "+ [Use it.] **Use it.** -> sect119",
          "// P9: Bow strict held+arrow + label verb (315 open)\n"
          "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect119")],
    70: [("str",
          "// P1: verified plain <=2->336 <=7->349 else->195 (boring silent)",
          erase1(70, "sole 329 Bow inbound")
          + "// P1: verified plain <=2->336 <=7->349 else->195 (boring silent)")],
    76: [("str",
          "// P1: immune-both (win->34)",
          erase1(76, "sole 59 Bow inbound")
          + "// P1: immune-both (win->34)")],
    77: [("str",) + loss_insert(5)],
    96: [("str",
          "// P1: verified plain <=7->9 else->272 (boring silent)",
          erase1(96, "sole 155 Bow inbound")
          + "// P1: verified plain <=7->9 else->272 (boring silent)")],
    99: [("str",) + loss_insert(4)],
    109: [("str",
          "// P1: verified plain + bow-noop arrow-flavor (win->162)",
          erase1(109, "sole 52 Bow inbound")
          + "// P1: verified plain + bow-noop arrow-flavor (win->162)")],
    119: [("str",
          "// P1: verified plain + bow-noop arrow-flavor (win->84)",
          erase1(119, "sole 67 Bow inbound")
          + "// P1: verified plain + bow-noop arrow-flavor (win->84)")],
    121: [("str",) + loss_insert(2),
          ("str",
           "+ {b10_bow_held() == 1} [Use it.] **Use it.** -> sect36",
           "// P9: Bow strict held+arrow + label verb (277/155 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect36")],
    131: [("str",
           "+ [Fire at these men.] **Fire at these men.** -> sect344",
           erase1(131, "all-Bow inbound 8+153+283")
           + "// P9: Bow strict >=2 + label kept (166/251 open)\n"
           "+ " + BOW2 + " [Fire at these men.] **Fire at these men.** -> sect344")],
    134: [("str",) + loss_insert(3)],
    135: [("str",) + loss_insert(3)],
    147: [("str",
           "+ [The Sommerswerd.] **The Sommerswerd.** -> sect286",
           erase1(147, "all-Bow inbound 26+213")
           + "+ [The Sommerswerd.] **The Sommerswerd.** -> sect286")],
    153: [("str",
           "+ [Use it.] **Use it.** -> sect131",
           "// P9: Bow strict held+arrow + label verb (166/251 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect131")],
    155: [("str",
           "+ [Use it.] **Use it.** -> sect96",
           "// P9: Bow strict held+arrow + label verb (73 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect96")],
    192: [("str",) + loss_insert(3)],
    208: [("str",) + loss_insert(2)],
    210: [("str",) + loss_insert(2)],
    213: [("str",) + loss_insert(5),
          ("str",
           "+ [Use it.] **Use it.** -> sect147",
           "// P9: Bow strict held+arrow + label verb (174 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect147")],
    215: [("str",) + loss_insert(2)],
    228: [("str",) + loss_insert(2)],
    233: [("str",
           "    ~ lw_end = lw_end - 3\n    ~ check_death()\n    **Strained: -3 END.**",
           "    ~ lw_end = lw_end - 3\n    ~ check_death()\n"
           "    // P9: loud END value (flavor kept)\n"
           "    **Strained: Lost 3 END. (END: {lw_end})**")],
    236: [("str",) + loss_insert(8)],
    253: [("str",) + loss_insert(5)],
    254: [("str",) + loss_insert(6)],
    257: [("str",) + loss_insert(6)],
    261: [("str",) + loss_insert(12)],
    283: [("str",) + loss_insert(3),
          ("str",
           "+ {b10_bow_held() == 1} [Use it.] **Use it.** -> sect131",
           "// P9: Bow strict held+arrow + label verb (166/251 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect131")],
    293: [("str",
           "// P1: verified plain <=7->149 else->164 (boring silent)",
           erase1(293, "sole 22 Bow inbound")
           + "// P1: verified plain <=7->149 else->164 (boring silent)")],
    309: [("str",) + loss_insert(2)],
    310: [("str",) + loss_insert(8)],
    316: [("str",) + loss_insert(4)],
    319: [("str",
           "+ {b10_bow_held() == 1} [Use it.] **Use it.** -> sect36",
           "// P9: Bow strict held+arrow + label verb (155 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect36")],
    329: [("str",
           "+ [Use it.] **Use it.** -> sect70",
           "// P9: Bow strict held+arrow + label verb (187 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect70")],
    340: [("str",) + loss_insert(4)],
    344: [("str",
           "// P1: verified plain + bow-noop + evade-noop (win->271)",
           "// P9: arrow erase entry (sole 131 Fire inbound; 2-shot honest, 0-safe)\n"
           "~ temp f344a = b10_use_arrow()\n"
           "~ temp f344b = b10_use_arrow()\n"
           "{ f344a == 1 and f344b == 1:\n"
           "    **Fired 2 Arrows. Arrows: {b10_arrows}.**\n"
           "}\n"
           "{ f344a == 0 or f344b == 0:\n"
           "    **Fired Arrows. Arrows: {b10_arrows}.**\n"
           "}\n"
           + "// P1: verified plain + bow-noop + evade-noop (win->271)")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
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
    # Bow strict verify (held+arrow + divert preserved).
    for sid, tgt in ((8, 131), (22, 293), (26, 147), (52, 109), (59, 76),
                     (67, 119), (121, 36), (153, 131), (155, 96),
                     (213, 147), (283, 131), (319, 36), (329, 70)):
        k = tables.get(sid, "")
        if "b10_bow_held() == 1 and b10_arrows >= 1" not in k:
            errors.append(f"sect{sid} Bow strict held+arrow missing (->sect{tgt})")
        if f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    k131 = tables.get(131, "")
    if "b10_bow_held() == 1 and b10_arrows >= 2" not in k131:
        errors.append("sect131 Bow >=2 gate missing (->sect344)")
    if "[Fire at these men.]" not in k131:
        errors.append("sect131 Fire label missing")
    for sid in (8, 26, 52, 59, 67, 121, 153, 155, 213, 283, 319, 329):
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing")
    if "[Fire an Arrow at one of the globes.]" not in tables.get(22, ""):
        errors.append("sect22 globe Fire label missing")
    # No remaining vague Bow labels (held-only or ungated Use-it to Bow targets).
    for sid, k in sorted(tables.items()):
        if re.search(r"\+\s*\{b10_bow_held\(\) == 1\}\s*\[Use it\.\]", k):
            errors.append(f"sect{sid} vague Bow [Use it.] remains")
    # Arrow erase verify (0-safe + loud).
    for sid, tmp in ((36, "fired36"), (70, "fired70"), (76, "fired76"),
                     (96, "fired96"), (109, "fired109"), (119, "fired119"),
                     (131, "fired131"), (147, "fired147"), (293, "fired293")):
        k = tables.get(sid, "")
        if "b10_use_arrow()" not in k:
            errors.append(f"sect{sid} arrow erase missing b10_use_arrow()")
        if "Fired 1 Arrow. Arrows:" not in k:
            errors.append(f"sect{sid} arrow loud missing Fired 1 Arrow")
        if tmp not in k:
            errors.append(f"sect{sid} arrow temp {tmp} missing")
    k344 = tables.get(344, "")
    if "f344a == 1 and f344b == 1" not in k344:
        errors.append("sect344 2-shot honest loud missing")
    if k344.count("b10_use_arrow()") != 2:
        errors.append(f"sect344 arrow erases {k344.count('b10_use_arrow()')} (want 2x)")
    # RNT arrow preserved (P1 16/44/66/284).
    for sid, tmp in ((16, "fired16"), (44, "fired44"), (66, "fired66"), (284, "fired284")):
        k = tables.get(sid, "")
        if "b10_use_arrow()" not in k or tmp not in k:
            errors.append(f"sect{sid} RNT arrow erase missing (P9 must preserve)")
    # Loud END verify (value + divert/choice preserved).
    loud_expect = {15: (1, 50), 26: (1, None), 34: (2, 101), 64: (5, 290),
                   77: (5, 117), 99: (4, 301), 121: (2, None), 134: (3, None),
                   135: (3, 50), 192: (3, 205), 208: (2, None), 210: (2, None),
                   213: (5, None), 215: (2, 50), 228: (2, None), 233: (3, 188),
                   236: (8, 165), 253: (5, 318), 254: (6, None), 257: (6, None),
                   261: (12, 203), 283: (3, None), 309: (2, 226), 310: (8, 321),
                   316: (4, None), 340: (4, 294)}
    for sid, (n, div) in sorted(loud_expect.items()):
        k = tables.get(sid, "")
        if sid == 233:
            if "Strained: Lost 3 END. (END:" not in k:
                errors.append("sect233 loud Strained Lost 3 END missing")
        elif "Lost %d END. (END:" % n not in k:
            errors.append(f"sect{sid} loud Lost {n} END missing")
        if div is not None and f"-> sect{div}" not in k:
            errors.append(f"sect{sid} divert {div} missing (no-divert rule)")
    # 29 already loud (P3 Blanket), preserved.
    if "Lost 1 END. (END:" not in tables.get(29, ""):
        errors.append("sect29 P3 loud missing (P9 must preserve)")
    # Danger preserved (P5 7 legs) + notices.
    for sid, tgt in ((114, 189), (190, 63), (190, 347), (221, 207),
                     (246, 343), (316, 63), (316, 347)):
        if sid in tables and f"-> sect{tgt}" not in tables[sid]:
            errors.append(f"sect{sid} danger divert {tgt} missing (P9 must preserve)")
    for sid in (114, 190, 221, 246, 316):
        if "(Danger!)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} danger suffix missing (P9 must preserve)")
    for sid, frag in ((71, "without the Sommerswerd or a Bullwhip"),
                      (228, "without the Sommerswerd or a Bullwhip"),
                      (256, "without a Bullwhip, Firesphere, Torch and Tinderbox, or Lantern")):
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} notice missing '{frag}'")
    # Label audit for touched sids (<=85, no sect numbers, distinct).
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
    print(f"p9: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
