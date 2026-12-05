#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud fixes) for Book 9 (idempotent, stdlib only).

Fixes P1/P2 deferred strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes / 0-divert loud). Section numbers, stat
numbers and Ink code templates only. Match patterns avoid prose (Ink
code context + divert targets + P1/P2/P3/P5 markers).

Bow strict (held+arrow, open fallbacks, no invented diverts):
- 11->171, 15->216, 120->12, 179->99, 314->183, 338->22 upgraded
  from held-only to held+arrow (raw "If you have a Bow", arrows
  required to fire; 12/237 P2 already strict).
Arrow erases (sole-inbound, 0-safe b9_use_arrow, B8-P9 parity):
- 12 (sole 120 Bow inbound, first shot), 171 (sole 11 Bow inbound,
  missed shot), 183 (sole 314 Bow inbound). 22/99/184/216/229 P1/P2
  already consume.
Labels (<=85, no section numbers, core-action honest, distinct):
- Fire-your-Bow 11/15/120/179/314/338 + have-no 179 + Animal noun 222.
Loud END value (flavor kept + actual END, 0 divert):
- 48/59/61/64/89/111/119-pre/162/182-pre/191-pre/203/210/227/264/
  266/283/291-branch/297/309-pre/317/319/332. 16/47/93 strained,
  11/63/175/218/247/252 meals, 72 cost, 75/88/146/150 heals P2/P3
  already loud.
Danger: P5 5 legs verified preserved, no new free-choice deaths.
Readability: no new prose, labels <=85, P2 splits kept.
Loop: no new loops (331 shop + riddles + combo max4 preserved).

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
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks

MARKER = "// P9:"

BOW = "{b9_bow_held() == 1 and b9_arrows >= 1}"


def loud_end(n):
    return ("// P9: loud END value (flavor kept)\n"
            "**Lost %d END. (END: {lw_end})**\n" % n)


def loss_block(n, nxt):
    old = ("~ lw_end = lw_end - %d\n~ check_death()\n{lw_dead:\n"
           "    -> game_over\n}\n%s" % (n, nxt))
    new = ("~ lw_end = lw_end - %d\n~ check_death()\n{lw_dead:\n"
           "    -> game_over\n}\n%s%s" % (n, loud_end(n), nxt))
    return (old, new)


PATCHES = {
    11: [("str",
          "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect171",
          "// P9: Bow strict held+arrow + label verb (56/349 open)\n"
          "+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect171")],
    12: [("str",
          "// P2: Bow+Arrow gate 229 (57 let-escape open)",
          "// P9: arrow erase entry (sole 120 Bow inbound; first shot)\n"
          "~ temp fired12 = b9_use_arrow()\n"
          "{ fired12 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b9_arrows}.**\n"
          "}\n"
          "// P2: Bow+Arrow gate 229 (57 let-escape open)")],
    15: [("str",
          "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect216",
          "// P9: Bow strict held+arrow + label verb (325/348 open)\n"
          "+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect216")],
    48: [("str",) + loss_block(5, "-> sect128")],
    59: [("str",) + loss_block(2, "-> sect179")],
    61: [("str",) + loss_block(3, "-> sect301")],
    64: [("str",) + loss_block(5, "-> sect305")],
    89: [("str",) + loss_block(4, "-> sect131")],
    111: [("str",) + loss_block(3, "// P2: Div+Primate gate 262 (45/63 open)")],
    119: [("str",) + loss_block(3, '-> combat("Drunken Mercenaries", 18, 30, 1, 0, 0) ->')],
    120: [("str",
           "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect12",
           "// P9: Bow strict held+arrow + label verb (285/63 open)\n"
           "+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect12")],
    162: [("str",) + loss_block(2, "-> sect227")],
    171: [("str",
           "// P2: light gate 33 + Fireseed gate 106 (224 dark open)",
           "// P9: arrow erase entry (sole 11 Bow inbound; missed shot)\n"
           "~ temp fired171 = b9_use_arrow()\n"
           "{ fired171 == 1:\n"
           "    **Fired 1 Arrow. Arrows: {b9_arrows}.**\n"
           "}\n"
           "// P2: light gate 33 + Fireseed gate 106 (224 dark open)")],
    179: [("str",
           "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect99",
           "// P9: Bow strict held+arrow + label verb (249 open)\n"
           "+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect99"),
          ("str",
           "+ [Do not wish to use it.] **Do not wish to use it.** -> sect249",
           "// P9: label have-no honesty (forced fallback)\n"
           "+ [Do not have a Bow or do not wish to use it.] **Do not have a Bow or do not wish to use it.** -> sect249")],
    182: [("str",) + loss_block(3, "~ b9_unarmed_rounds = 4")],
    183: [("str",
           "ringing ever louder in your ears.\n-> sect293",
           "ringing ever louder in your ears.\n"
           "// P9: arrow erase entry (sole 314 Bow inbound)\n"
           "~ temp fired183 = b9_use_arrow()\n"
           "{ fired183 == 1:\n"
           "    **Fired 1 Arrow. Arrows: {b9_arrows}.**\n"
           "}\n"
           "-> sect293")],
    191: [("str",) + loss_block(6, "~ temp delta191 = -4")],
    203: [("str",) + loss_block(3, "-> sect301")],
    210: [("str",) + loss_block(5, "// P5: entry notice (Ring/Vashna required, 0 divert)")],
    222: [("str",
           "+ {b9_has_disc(AnimalControl)} [Use it.] **Use it.** -> sect15",
           "// P9: label noun (Animal gate, 296 open)\n"
           "+ {b9_has_disc(AnimalControl)} [Use Animal Control.] **Use Animal Control.** -> sect15")],
    227: [("str",) + loss_block(2, "-> sect142")],
    264: [("str",) + loss_block(3, "-> sect307")],
    266: [("str",) + loss_block(1, "-> sect39")],
    283: [("str",) + loss_block(4, "-> sect130")],
    291: [("str",
           "- else:\n    ~ lw_end = lw_end - 8\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n}",
           "- else:\n    ~ lw_end = lw_end - 8\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n"
           "    // P9: loud END value (spores, flavor kept)\n"
           "    **Lost 8 END. (END: {lw_end})**\n}")],
    297: [("str",) + loss_block(1, "-> sect131")],
    309: [("str",) + loss_block(8, "~ temp delta309 = 2")],
    314: [("str",
           "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect183",
           "// P9: Bow strict held+arrow + label verb (244/escape open)\n"
           "+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect183")],
    317: [("str",) + loss_block(4, "-> sect157")],
    319: [("str",) + loss_block(1, "-> sect162")],
    332: [("str",) + loss_block(2, "-> sect173")],
    338: [("str",
           "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect22",
           "// P9: Bow strict held+arrow + label verb (104/254 open)\n"
           "+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect22")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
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
    # Bow strict verify (held+arrow + verb label + divert preserved).
    for sid, tgt in ((11, 171), (15, 216), (120, 12), (179, 99),
                     (314, 183), (338, 22)):
        k = tables.get(sid, "")
        want = "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d" % (BOW, tgt)
        if want not in k:
            errors.append(f"sect{sid} Bow strict choice missing (->sect{tgt})")
    if "[Do not have a Bow or do not wish to use it.]" not in tables.get(179, ""):
        errors.append("sect179 have-no fallback label missing")
    if "[Use Animal Control.]" not in tables.get(222, ""):
        errors.append("sect222 Animal Control label missing")
    # No remaining vague Bow labels.
    for sid, k in sorted(tables.items()):
        if re.search(r"\+\s*\{b9_bow_held\(\) == 1\}\s*\[Use it\.\]", k):
            errors.append(f"sect{sid} vague Bow [Use it.] remains")
    # Arrow erase verify (0-safe + loud).
    for sid, tmp in ((12, "fired12"), (171, "fired171"), (183, "fired183")):
        k = tables.get(sid, "")
        if "b9_use_arrow()" not in k:
            errors.append(f"sect{sid} arrow erase missing b9_use_arrow()")
        if "Fired 1 Arrow. Arrows:" not in k:
            errors.append(f"sect{sid} arrow loud missing Fired 1 Arrow")
        if tmp not in k:
            errors.append(f"sect{sid} arrow temp {tmp} missing")
    # Loud END verify (value + divert preserved).
    loud_expect = {48: (5, 128), 59: (2, 179), 61: (3, 301), 64: (5, 305),
                   89: (4, 131), 111: (3, None), 119: (3, None),
                   162: (2, 227), 182: (3, None), 191: (6, None),
                   203: (3, 301), 210: (5, None), 227: (2, 142),
                   264: (3, 307), 266: (1, 39), 283: (4, 130),
                   291: (8, 233), 297: (1, 131), 309: (8, None),
                   317: (4, 157), 319: (1, 162), 332: (2, 173)}
    for sid, (n, div) in sorted(loud_expect.items()):
        k = tables.get(sid, "")
        if "Lost %d END. (END:" % n not in k:
            errors.append(f"sect{sid} loud Lost {n} END missing")
        if div is not None and f"-> sect{div}" not in k:
            errors.append(f"sect{sid} divert {div} missing (no-divert rule)")
    # Danger preserved (P5 5 legs) + notices.
    for sid, tgt in ((55, 211), (108, 340), (272, 340), (278, 44), (288, 211)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P9 must preserve)")
    for sid, frag in ((210, "without a Psychic Ring or the Dagger of Vashna"),
                      (307, "without the Sommerswerd"),
                      (324, "without the Sommerswerd")):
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
