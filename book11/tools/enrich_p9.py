#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud/arrow/Rod/END-first) for Book 11 (idempotent).

Fixes P1/P2 deferred strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes / 0-divert loud). Section numbers, stat
numbers and Ink code templates only. Match patterns avoid prose (Ink
code context + divert targets + P1/P2/P3/P5 markers).

Bow strict (held+arrow, open fallbacks, no invented diverts):
- 59->339, 92->296, 135->256, 158->77, 184->72, 271->322, 281->193,
  294->46 gated held+arrow (raw "If you have a Bow", arrows required
  to fire; P2 ungated; 294->46 is the Bow death-trap, gated not danger).
- 141->284, 200->32 upgraded held-only to held+arrow (P2 held-only).
- 339->91 gated held-only (raw "cover him with your Bow"; 91 draws but
  never fires, no erase, no arrow requirement).
Arrow erases (sole-Bow inbound, 0-safe b11_use_arrow, B10-P9 parity):
- 339 (59), 296 (92), 256 (135), 77 (158), 72 (184), 46 (294 death-trap,
  single honest minimum though raw fells three). 32 is an aim hub (no
  fire; RNT targets 76/151/333 already consume via P1). 91 draws but
  does not fire (no erase). P1 RNT erases 76/151/193/284/322/333 kept.
Labels (<=85, no section numbers, core-action honest, distinct):
- Fire-your-Bow 59/92/135/141/158/184/271/281/294 + 200 kept
  "Fire at the warrior." + Rope noun 134 "Use a Rope." (gate context).
Loud END value (flavor kept + actual END, 0 divert):
- 30/60/81/83/86/102/120/146/169/174/191/201/208/216/242/269/293/310/
  344. P3 already loud: 118/217/313/234 + RNT 299/332.
END-first paper order: 146 loss moved before Fungi takes (raw loses 4
first; P2 took before lossing).
Rod destroy: 191 clears b11_has_rod (raw drops red-hot remains; chain
280-gated post-P10 so unconditional is honest) + loud.
Danger: P5 3 legs verified preserved, no new free-choice deaths (294/46
is Bow-gated, gated-skip parity).
Readability: no new prose, labels <=85, P2 splits kept.
Loop: no new loops.

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P9:` skip explicit ops.
Fails loudly (exit 1) if missing.

"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK11 = HERE.parent
FULL = BOOK11 / "build" / "full"
CHUNKS = book_paths(BOOK11).chunks

MARKER = "// P9:"

BOW1 = "{b11_bow_held() == 1 and b11_arrows >= 1}"


def loud_end(n):
    return ("// P9: loud END value (flavor kept)\n"
            "**Lost %d END. (END: {lw_end})**\n" % n)


def loss_insert(n):
    old = ("~ lw_end = lw_end - %d\n~ check_death()\n{lw_dead:\n"
           "    -> game_over\n}\n" % n)
    new = old + loud_end(n)
    return (old, new)


def erase1(sid, note):
    return ("// P9: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b11_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b11_arrows}.**\n"
            + "}\n")


PATCHES = {
    30: [("str",) + loss_insert(5)],
    46: [("str",
          "-> game_over",
          erase1(46, "sole 294 Bow inbound (death-trap, single honest)")
          + "-> game_over")],
    59: [("str",
          "+ [Use it.] **Use it.** -> sect339",
          "// P9: Bow strict held+arrow + label verb (218 open)\n"
          "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect339")],
    60: [("str",) + loss_insert(2)],
    72: [("str",
          "// P1: MB-only + bow-noop (win->56)",
          erase1(72, "sole 184 Bow inbound")
          + "// P1: MB-only + bow-noop (win->56)")],
    77: [("str",
          "// P1: -3 R1-2 unless Hunt MB-only (win->201)",
          erase1(77, "sole 158 Bow inbound")
          + "// P1: -3 R1-2 unless Hunt MB-only (win->201)")],
    81: [("str",) + loss_insert(5)],
    83: [("str",) + loss_insert(2)],
    86: [("str",) + loss_insert(2)],
    92: [("str",
          "+ [Use it.] **Use it.** -> sect296",
          "// P9: Bow strict held+arrow + label verb (155 open)\n"
          "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect296")],
    102: [("str",) + loss_insert(3)],
    120: [("str",) + loss_insert(5)],
    134: [("str",
           "+ {pack ? Rope} [Use it.] **Use it.** -> sect198",
           "// P9: label noun (Rope gate)\n"
           "+ {pack ? Rope} [Use a Rope.] **Use a Rope.** -> sect198")],
    135: [("str",
           "+ [Use it.] **Use it.** -> sect256",
           "// P9: Bow strict held+arrow + label verb (75/301 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect256")],
    141: [("str",
           "+ {b11_bow_held() == 1} [Use it.] **Use it.** -> sect284",
           "// P9: Bow strict held+arrow + label verb (257/60 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect284")],
    146: [("str",
           "// P2: Baylons Bough Fungi take (Backpack 1 slot, -4 kept, ->82 kept)",
           "// P9: END-first paper order (raw loses 4 before Fungi take)\n"
           "~ lw_end = lw_end - 4\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "**Lost 4 END. (END: {lw_end})**\n"
           "// P2: Baylons Bough Fungi take (Backpack 1 slot, -4 kept, ->82 kept)"),
          ("str",
           "-\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect82",
           "-\n-> sect82")],
    158: [("str",
           "+ [Use it.] **Use it.** -> sect77",
           "// P9: Bow strict held+arrow + label verb (226/335 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect77")],
    169: [("str",) + loss_insert(10)],
    174: [("str",) + loss_insert(1)],
    184: [("str",
           "+ [Use it.] **Use it.** -> sect72",
           "// P9: Bow strict held+arrow + label verb (225 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect72")],
    191: [("str",
           "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n",
           "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
           "// P9: Rod destroyed + loud END value (flavor kept; 280-gated chain)\n// R1: gate Lost Rod on prior had191\n~ temp had191 = b11_has_rod\n~ b11_has_rod = 0\n{ had191 == 1:\n    **Lost Silver Rod (destroyed).**\n}\n"
           "**Lost 3 END. (END: {lw_end})**\n")],
    200: [("str",
           "+ {b11_bow_held() == 1} [Fire at the warrior.] **Fire at the warrior.** -> sect32",
           "// P9: Bow strict held+arrow (274/136 open, label kept)\n"
           "+ " + BOW1 + " [Fire at the warrior.] **Fire at the warrior.** -> sect32")],
    201: [("str",) + loss_insert(3)],
    208: [("str",) + loss_insert(3)],
    216: [("str",) + loss_insert(10)],
    242: [("str",) + loss_insert(4)],
    256: [("str",
           "// P1: -2 R1 unless Hunt (win->203)",
           erase1(256, "sole 135 Bow inbound")
           + "// P1: -2 R1 unless Hunt (win->203)")],
    269: [("str",) + loss_insert(4)],
    271: [("str",
           "+ [Use it.] **Use it.** -> sect322",
           "// P9: Bow strict held+arrow + label verb (31 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect322")],
    281: [("str",
           "+ [Use it.] **Use it.** -> sect193",
           "// P9: Bow strict held+arrow + label verb (62 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect193")],
    293: [("str",) + loss_insert(2)],
    294: [("str",
           "+ [Use it.] **Use it.** -> sect46",
           "// P9: Bow strict held+arrow + label verb (278/94 open; death-trap gated)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect46")],
    296: [("str",
           "-> sect289",
           erase1(296, "sole 92 Bow inbound")
           + "-> sect289")],
    310: [("str",) + loss_insert(7)],
    339: [("str",
           "+ [Stay where you are and cover him with your Bow.] **Stay where you are and cover him with your Bow.** -> sect91",
           erase1(339, "sole 59 Bow inbound")
           + "// P9: Bow cover held-only (178 open, label kept; 91 draws no fire)\n"
           "+ {b11_bow_held() == 1} [Stay where you are and cover him with your Bow.] **Stay where you are and cover him with your Bow.** -> sect91")],
    344: [("str",) + loss_insert(10)],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 11 first")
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
    for sid, tgt in ((59, 339), (92, 296), (135, 256), (141, 284),
                     (158, 77), (184, 72), (200, 32), (271, 322),
                     (281, 193), (294, 46)):
        k = tables.get(sid, "")
        if "b11_bow_held() == 1 and b11_arrows >= 1" not in k:
            errors.append(f"sect{sid} Bow strict held+arrow missing (->sect{tgt})")
        if f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    for sid in (59, 92, 135, 141, 158, 184, 271, 281, 294):
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb label missing")
    if "[Fire at the warrior.]" not in tables.get(200, ""):
        errors.append("sect200 Fire warrior label missing")
    if "+ {b11_bow_held() == 1} [Stay where you are and cover him with your Bow.]" not in tables.get(339, ""):
        errors.append("sect339 Bow cover held-only gate missing")
    if "[Use a Rope.]" not in tables.get(134, ""):
        errors.append("sect134 Rope noun label missing")
    # No remaining vague Bow labels (held-only or ungated Use-it to Bow targets).
    for sid, k in sorted(tables.items()):
        if re.search(r"\+\s*\{b11_bow_held\(\) == 1\}\s*\[Use it\.\]", k):
            errors.append(f"sect{sid} vague Bow [Use it.] remains")
    for sid in (59, 92, 135, 141, 158, 184, 271, 281, 294):
        if "[Use it.]" in tables.get(sid, ""):
            errors.append(f"sect{sid} [Use it.] remains (want Fire verb)")
    # Arrow erase verify (0-safe + loud).
    for sid, tmp in ((46, "fired46"), (72, "fired72"), (77, "fired77"),
                     (256, "fired256"), (296, "fired296"), (339, "fired339")):
        k = tables.get(sid, "")
        if "b11_use_arrow()" not in k:
            errors.append(f"sect{sid} arrow erase missing b11_use_arrow()")
        if "Fired 1 Arrow. Arrows:" not in k:
            errors.append(f"sect{sid} arrow loud missing Fired 1 Arrow")
        if tmp not in k:
            errors.append(f"sect{sid} arrow temp {tmp} missing")
    # RNT arrow preserved (P1 76/151/193/284/322/333).
    for sid, tmp in ((76, "fired76"), (151, "fired151"), (193, "fired193"),
                     (284, "fired284"), (322, "fired322"), (333, "fired333")):
        k = tables.get(sid, "")
        if "b11_use_arrow()" not in k or tmp not in k:
            errors.append(f"sect{sid} RNT arrow erase missing (P9 must preserve)")
    # 32 hub has no erase (aim only, RNT targets consume).
    if "b11_use_arrow()" in tables.get(32, ""):
        errors.append("sect32 unexpected arrow erase (aim hub, RNT targets consume)")
    # 91 has no erase (draws but never fires).
    if "b11_use_arrow()" in tables.get(91, ""):
        errors.append("sect91 unexpected arrow erase (draws, no fire)")
    # Loud END verify (value + divert/choice preserved).
    loud_expect = {30: (5, 175), 60: (2, None), 81: (5, None), 83: (2, None),
                   86: (2, None), 102: (3, 23), 120: (5, 350), 146: (4, 82),
                   169: (10, 25), 174: (1, 23), 191: (3, 184), 201: (3, None),
                   208: (3, 228), 216: (10, 25), 242: (4, 87), 269: (4, 87),
                   293: (2, 314), 310: (7, 329), 344: (10, 25)}
    for sid, (n, div) in sorted(loud_expect.items()):
        k = tables.get(sid, "")
        if "Lost %d END. (END:" % n not in k:
            errors.append(f"sect{sid} loud Lost {n} END missing")
        if div is not None and f"-> sect{div}" not in k:
            errors.append(f"sect{sid} divert {div} missing (no-divert rule)")
    # 146 END-first order (loss before takes).
    k146 = tables.get(146, "")
    if k146.find("Lost 4 END") > k146.find("[Take Baylons Bough Fungi.]"):
        errors.append("sect146 END-first order wrong (loss must precede takes)")
    # 191 Rod destroy.
    k191 = tables.get(191, "")
    if "~ b11_has_rod = 0" not in k191:
        errors.append("sect191 Rod destroy missing")
    if "Lost Silver Rod (destroyed)." not in k191:
        errors.append("sect191 Rod destroy loud missing")
    # P3 loud preserved (118/217/313/234 + RNT 299/332).
    for sid, n in ((118, 5), (217, 3), (313, 3), (234, 6)):
        if "Lost %d END. (END:" % n not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 loud missing (P9 must preserve)")
    # Danger preserved (P5 3 legs) + notice.
    for sid, tgt in ((67, 98), (126, 236), (132, 98)):
        if sid in tables and f"-> sect{tgt}" not in tables[sid]:
            errors.append(f"sect{sid} danger divert {tgt} missing (P9 must preserve)")
    for sid in (67, 126, 132):
        if "(Danger!)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} danger suffix missing (P9 must preserve)")
    if "without Laumspur" not in tables.get(234, ""):
        errors.append("sect234 notice missing 'without Laumspur'")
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
