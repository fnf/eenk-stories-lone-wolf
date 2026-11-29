#!/usr/bin/env python3
"""P3 gate enrichment for Book 3 draft (idempotent, stdlib only).

Applies hand-verified item/gold/meal gates + disc fixes + single-divert
verification on top of the auto-draft + P2. This script contains only
section numbers, stat numbers and Ink code templates. No book sentences
are embedded. Match patterns avoid prose (regex captures preserve
generated labels without embedding them).

Workflow (draft is regenerable, enrich passes are deterministic):
    python tools/draft_book03.py
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    python tools/p3_toolkit_patch.py
    python tools/enrich_p3.py
    <inklecate> build/full/book03_full.ink

Idempotent: knots already containing a `// P3:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Requires toolkit.ink P3 extensions (BoneSword, GraveweedPotion,
GallowbrushPotion, OrnateKey, GlowingCrystal, Diamond, BlueDisc,
BlueTriangle, Effigy, Bracelet) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P3:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P3:` marker comment (mechanics note, no prose).
# Regex ops capture generated labels via group instead of embedding prose.
PATCHES = {
    # A. Item gates (gate one branch, leave fallback free).
    15: [("regex",
          r"// TODO\(nav-mech\)\n(\+ [^\n]*?-> sect185\n)\+ ([^\n]*?-> sect86)",
          r"// P3: Dagger-or-BoneSword gate 86, MoM 185 + 323 free"
          r"\n\1+ {weapons ? Dagger or weapons ? BoneSword} \2")],
    44: [("regex",
          r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect79)\n\+ ([^\n]*?-> sect157)",
          r"// P3: Graveweed gate 79 + Gallowbrush gate 157, 270 free"
          r"\n+ {pack ? GraveweedPotion} \1"
          r"\n+ {pack ? GallowbrushPotion} \2")],
    45: [("regex",
          r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect303)",
          r"// P3: OrnateKey gate 303, 15 free"
          r"\n+ {special ? OrnateKey} \1")],
    50: [("regex",
          r"// TODO\(mech-item\)\n\+ ([^\n]*?-> sect139)",
          r"// TODO(mech-item)"
          r"\n// P3: GlowingCrystal gate 139, 189 free (pickup -> P4)"
          r"\n+ {special ? GlowingCrystal} \1")],
    349: [("regex",
           r"// TODO\(mech-item\)\n\+ ([^\n]*?-> sect139)",
           r"// TODO(mech-item)"
           r"\n// P3: GlowingCrystal gate 139, 97 free (pickup -> P4)"
           r"\n+ {special ? GlowingCrystal} \1")],
    97: [("regex",
          r"\+ ([^\n]*?-> sect24)\n\+ ([^\n]*?-> sect152)",
          r"// P3: Diamond gate 24 + gold>=1 gate 152, 208 free"
          r"\n+ {special ? Diamond} \1"
          r"\n+ {gold >= 1} \2")],
    104: [("regex",
           r"\+ ([^\n]*?-> sect135)",
           r"// P3: BlueDisc gate 135, 330 free"
           r"\n+ {special ? BlueDisc} \1")],
    169: [("regex",
           r"\+ ([^\n]*?-> sect41)",
           r"// P3: BlueTriangle gate 41, 265 free"
           r"\n+ {special ? BlueTriangle} \1")],
    344: [("regex",
           r"\+ ([^\n]*?-> sect41)",
           r"// P3: BlueTriangle gate 41, 147 free"
           r"\n+ {special ? BlueTriangle} \1")],
    173: [("regex",
           r"// TODO\(mech-item\)\n\+ ([^\n]*?-> sect34)",
           r"// TODO(mech-item)"
           r"\n// P3: Effigy gate 34 + Sword gate 164, 200 free"
           r"\n+ {special ? Effigy} \1"),
         ("regex",
           r"\n\+ ([^\n]*?-> sect164)",
           r"\n+ {has_sommerswerd() == 1} \1")],
    192: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect267)",
           r"// P3: GlowingCrystal gate 267, 44 free"
           r"\n+ {special ? GlowingCrystal} \1")],
    229: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect46)",
           r"// P3: Firesphere dual-check gate 46 (Pack or Special future-proof), 88 free"
           r"\n+ {pack ? Firesphere or special ? Firesphere} \1")],
    67: [("regex",
          r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect328)",
          r"// P3: Rope gate 328, 166 free"
          r"\n+ {pack ? Rope} \1")],
    92: [("regex",
          r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect133)",
          r"// P3: Rope gate 133, 297 free"
          r"\n+ {pack ? Rope} \1")],
    247: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect118)",
           r"// P3: Rope gate 118, 30 free"
           r"\n+ {pack ? Rope} \1")],
    330: [("regex",
           r"// TODO\(mech-gold\)\n// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect100)",
           r"// P3: Rope gate 100, 148/61 free (gold FP bracelet flavor, no GC txn)"
           r"\n+ {pack ? Rope} \1")],
    244: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect150)",
           r"// P3: armed gate 150 (weapons>0 or Sword), 306 free"
           r"\n+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1} \1")],
    277: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect142)",
           r"// P3: armed gate 142 (weapons>0 or Sword), 32 free"
           r"\n+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1} \1")],
    139: [("regex",
           r"// TODO\(mech-item\)\n// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect116)",
           r"// TODO(mech-item)"
           r"\n// P3: LaumspurPotion gate 116 (RED concentrated only), 239 free (pickup at 233 -> P4)"
           r"\n+ {pack ? LaumspurPotion} \1")],
    # B. Gold/meal gates.
    181: [("regex",
           r"// TODO\(mech-gold\)\n// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect152)",
           r"// P3: gold>=1 gate 152 (deduct at 152 P2), 208/189 free"
           r"\n+ {gold >= 1} \1")],
    155: [("str",
           "// TODO(mech-meal)\n// TODO(mech-item)\n// P2:",
           "// TODO(mech-item)\n"
           "// P3: meal w1 ridge outdoors (Hunting valid) before RNT\n"
           "~ require_meal(1)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "// P2:")],
    237: [("str",
           "// TODO(mech-meal)\n",
           "// P3: meal w0 fortress indoors\n"
           "~ require_meal(0)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n")],
    294: [("str",
           "// TODO(mech-meal)\n-> sect106\n",
           "// P3: 2 meals w0 indoors (2x require_meal or -6)\n"
           "~ require_meal(0)\n"
           "~ require_meal(0)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "-> sect106\n")],
    # C. Disc fixes (also clear trailing).
    171: [("str",
           "// TODO(trailing)\n{has_disc(SixthSense):",
           "// P3: SixthSense OR Weaponskill 311/10 verified\n"
           "{has_disc(SixthSense) or has_disc(Weaponskill):")],
    289: [("str",
           "// TODO(trailing)\n{has_disc(AnimalKinship):",
           "// P3: AnimalKinship OR 6+ discs (Aspirant+) 156/10 verified\n"
           "{has_disc(AnimalKinship) or LIST_COUNT(disciplines) >= 6:")],
    # D. Singles/restore (keep mech-item where present).
    157: [("str",
           "// TODO(1-link-other)",
           "// P3: restore +6 capped ->301 verified (Gallowbrush loss -> P4)\n"
           "~ lw_end = lw_end + 6\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}")],
    59: [("str",
          "// TODO(1-link-other)",
          "// P3: single divert 235 verified (BlueTriangle pickup -> P4)")],
    62: [("str",
          "// TODO(1-link-other)",
          "// P3: single divert 167 verified (cold -3 kept)")],
    71: [("str",
          "// TODO(1-link-other)",
          "// P3: single divert 320 verified")],
    77: [("str",
          "// TODO(trailing)\n// TODO(1-link-other)",
          "// P3: single divert 10 verified (vapour -1 kept, trailing covered)")],
    101: [("str",
           "// TODO(1-link-other)",
           "// P3: single divert 235 verified")],
    116: [("str",
           "// TODO(1-link-other)",
           "// P3: single divert 97 verified (Doomstone+Laumspur loss x2 -> P4, single-inbound from 139)")],
    156: [("str",
           "// TODO(mech-item)\n// TODO(trailing)\n// TODO(1-link-other)",
           "// TODO(mech-item)\n"
           "// P3: single divert 10 verified (Gallowbrush pickup -> P4, trailing covered)")],
    177: [("str",
           "// TODO(mech-item)\n// TODO(trailing)\n// TODO(1-link-other)",
           "// TODO(mech-item)\n"
           "// P3: single divert 10 verified (Graveweed pickup -> P4, trailing covered)")],
    217: [("str",
           "// TODO(1-link-other)",
           "// P3: single divert 154 verified (blast -10 kept)")],
    218: [("str",
           "// TODO(1-link-other)",
           "// P3: single divert 52 verified (Diamond pickup -> P4)")],
    233: [("str",
           "// TODO(mech-item)\n// TODO(trailing)\n// TODO(1-link-other)",
           "// TODO(mech-item)\n"
           "// P3: single divert 10 verified (Laumspur pickup -> P4, NO restore here, trailing covered)")],
    249: [("str",
           "// TODO(1-link-other)",
           "// P3: single divert 104 verified")],
    295: [("str",
           "// TODO(1-link-other)",
           "// P3: single divert 132 verified (Firesphere pickup -> P4, NO meal restore)")],
    311: [("str",
           "// TODO(mech-item)\n// TODO(trailing)\n// TODO(1-link-other)",
           "// TODO(mech-item)\n"
           "// P3: single divert 10 verified (Alether pickup -> P4, trailing covered)")],
    # E. Verify-only flawless/trailing/memory.
    32: [("str",
          "// TODO(nav-mech)",
          "// P3: flawless-split lost->66 else->25 verified")],
    123: [("str",
           "// TODO(nav-mech)",
           "// P3: flawless-split lost->66 else->174 verified")],
    147: [("str",
           "// TODO(nav-mech)",
           "// P3: flawless-split lost->66 else->84 verified")],
    180: [("str",
           "// TODO(nav-mech)",
           "// P3: flawless-split lost->129 else->70 verified (Fenor P2 kept)")],
    259: [("str",
           "// TODO(nav-mech)",
           "// P3: flawless-split lost->129 else->151 verified")],
    150: [("str",
           "// TODO(nav-mech)",
           "// P3: P2-gates verified (Sword>Fire>weapon>escape, oil -2 kept)")],
    90: [("str",
          "// TODO(trailing)",
          "// P3: Healing divert 233/10 verified")],
    225: [("str",
           "// TODO(trailing)",
           "// P3: free choice 54/10 verified")],
    250: [("str",
           "// TODO(trailing)",
           "// P3: player-memory question 77/10 verified, both branches free")],
    268: [("str",
           "// TODO(trailing)",
           "// P3: player-memory question 177/10 verified, both branches free")],
    210: [("str",
           "// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(trailing)",
           "// TODO(mech-item)\n"
           "// P3: choices 316/236/215 verified (bracelet Special, no GC txn, gold FP; BoneSword+bracelet -> P4)")],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft_book03.py first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p3: patched_count={len(patched)} skipped_count={len(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
