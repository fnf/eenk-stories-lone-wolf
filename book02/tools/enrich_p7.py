#!/usr/bin/env python3
"""P7 review-round enrichment for Book 2 draft (idempotent, stdlib only).

Fixes audit HIGHs + quest leaks on top of draft+p2..p6:
- 36/145 Laumspur gate + consume (poison chain)
- 290 footnote meal w0 (Hunting branch free lunch)
- 134 Spear forced branch (bluff->survival inverted)
- 232 Seal gate (bluff)
- 246 White/Red forced branch + 142/263 WhitePass/RedPass grants
- undead doubles gated on Sommerswerd (5/17/30/66/128/237; 306 knockout kept)
- 346 meal-after offer (parity)
- 238 cart actual-profit clamp (50 cap divergence)

No book sentences embedded. Match patterns avoid prose (code context
+ regex label capture).

Workflow:
    python tools/draft_book02.py --force
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    python tools/enrich_p5.py
    python tools/p6_toolkit_patch.py
    python tools/enrich_p6.py
    python tools/p7_toolkit_patch.py
    python tools/enrich_p7.py
    <inklecate> build/full/book02_full.ink

Idempotent: knots already containing `// P7:` skip explicit ops.
Fails loudly (exit 1) if any expected pattern is missing.

Requires toolkit.ink P7 (WhitePass/RedPass/take_helpers) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_knot_tables, save_knot_table, read_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import STYLE_SHORT, explicit_table_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"
TOOLKIT = BOOK02.parent / "engine" / "toolkit.ink"  # Wave 3: shared engine
RULES = BOOK02 / "rules.ink"  # Wave 3: per-book rules (verifications span both)


MARKER = "// P7:"

PATCHES = {
    36: [("str",
          "+ [Some Laumspur.] **Some Laumspur.** -> sect145\n"
          "+ {has_disc(Healing)} [The Kai Discipline of Healing.] **The Kai Discipline of Healing.** -> sect210\n"
          "+ [Neither of the above.] **Neither of the above.** -> sect275\n",
          "// P7: 3-way partition (Laumspur have / Healing have / neither)\n"
          "+ {laumspur > 0} [Some Laumspur.] **Some Laumspur.** -> sect145\n"
          "+ {has_disc(Healing)} [The Kai Discipline of Healing.] **The Kai Discipline of Healing.** -> sect210\n"
          "+ {laumspur == 0 and not has_disc(Healing)} [Neither of the above.] **Neither of the above.** -> sect275\n")],
    145: [("str",
           "~ lw_end = lw_end - 5\n~ check_death()",
           "// P7: consume Laumspur (purge, no END restore)\n"
           "~ laumspur = laumspur - 1\n"
           "{ laumspur < 0:\n"
           "    ~ laumspur = 0\n"
           "}\n"
           "{ laumspur == 0:\n"
           "    ~ pack -= Herbs\n"
           "}\n"
           "~ lw_end = lw_end - 5\n~ check_death()")],
    290: [("str",
           "-> sect200\n",
           "// P7: footnote must-eat w0 (poisoned food replaced)\n"
           "~ require_meal(0)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "// P7: offer laumspur after meal\n"
           "-> offer_laumspur ->\n"
           "-> sect200\n")],
    134: [("regex",
           r"\+ [^\n]*?-> sect38\n\+ [^\n]*?-> sect304",
           "// P7: gated on MagicSpear have->38 else->304, no free choice\n"
           "{ special ? MagicSpear:\n"
           "    -> sect38\n"
           "- else:\n"
           "    -> sect304\n"
           "}")],
    232: [("regex",
           r"\+ ([^\n]*?-> sect223)",
           r"// P7: Seal gate on ->223" "\n"
           r"+ {special ? Seal} \1")],
    246: [("regex",
           r"\+ [^\n]*?-> sect170\n\+ [^\n]*?-> sect202\n\+ [^\n]*?-> sect327",
           "// P7: White/Red forced branch (Red->202, White->170, else->327)\n"
           "{ special ? RedPass:\n"
           "    -> sect202\n"
           "- else:\n"
           "    { special ? WhitePass:\n"
           "        -> sect170\n"
           "    - else:\n"
           "        -> sect327\n"
           "    }\n"
           "}")],
    142: [("str",
           "~ add_special(Pass)",
           "// P7: WhitePass split\n~ add_special(WhitePass)")],
    263: [("str",
           "~ add_special(Pass)",
           "// P7: RedPass split\n~ add_special(RedPass)")],
    # Undead doubles gated on Sword held (306 knockout kept unconditional).
    5: [("str",
         "~ double_eloss = 1",
         "// P7: undead double iff Sword held\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}")],
    17: [("str",
          "~ double_eloss = 1",
          "// P7: undead double iff Sword held\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}")],
    30: [("str",
          "~ double_eloss = 1",
          "// P7: undead double iff Sword held\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}")],
    66: [("str",
          "~ double_eloss = 1",
          "// P7: undead double iff Sword held\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}")],
    128: [("str",
           "~ double_eloss = 1",
           "// P7: undead double iff Sword held\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}")],
    237: [("str",
           "~ double_eloss = 1",
           "// P7: undead double iff Sword held\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}")],
    346: [("str",
           "// P4: room gate (deduct -1 at 280 entry)",
           "// P7: offer laumspur after meal\n-> offer_laumspur ->\n// P4: room gate (deduct -1 at 280 entry)")],
    238: [("str",
           "~ temp diff238 = 0",
           "// P7: cart actual-profit clamp (50 cap)\n~ temp diff238 = 0\n~ temp before238 = 0"),
          ("str",
           "    ~ gain238 = stake238 * 8\n"
           "    { cart_won + gain238 > 40:\n"
           "        ~ gain238 = 40 - cart_won\n"
           "    }\n"
           "    ~ cart_won = cart_won + gain238\n"
           "    ~ add_gold(gain238)",
           "    ~ gain238 = stake238 * 8\n"
           "    { cart_won + gain238 > 40:\n"
           "        ~ gain238 = 40 - cart_won\n"
           "    }\n"
           "    ~ before238 = gold\n"
           "    ~ add_gold(gain238)\n"
           "    ~ cart_won = cart_won + (gold - before238)"),
          ("str",
           "        ~ gain238 = stake238 * 5\n"
           "        { cart_won + gain238 > 40:\n"
           "            ~ gain238 = 40 - cart_won\n"
           "        }\n"
           "        ~ cart_won = cart_won + gain238\n"
           "        ~ add_gold(gain238)",
           "        ~ gain238 = stake238 * 5\n"
           "        { cart_won + gain238 > 40:\n"
           "            ~ gain238 = 40 - cart_won\n"
           "        }\n"
           "        ~ before238 = gold\n"
           "        ~ add_gold(gain238)\n"
           "        ~ cart_won = cart_won + (gold - before238)")],
}


def main():
    errors = []
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        if not p.exists():
            print(f"ERROR: missing {p} (run draft_book02.py first)", file=sys.stderr)
            return 1
    data = load_knot_tables(FULL, CHUNKS)
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    patched, skipped = explicit_table_pass(
        data, CHUNKS, PATCHES, MARKER, errors, style=STYLE_SHORT,
        no_marker_msg="sect{sid}: patched but no P7 marker",
        save=lambda fname, head, spans, knots: save_knot_table(FULL, fname, head, spans, knots))
    # Verifications (requires P7 toolkit)
    tk = (read_text(TOOLKIT) if TOOLKIT.exists() else "") + chr(10) + (read_text(RULES) if RULES.exists() else "")
    for need in ["WhitePass", "RedPass", "take_gold(n)", "take_special(s)"]:
        if need not in tk:
            errors.append(f"toolkit missing {need}; run p7_toolkit_patch.py first")
    if "Book02 P7: Sword wielded" not in tk:
        errors.append("toolkit missing Sword-WS guard; run p7_toolkit_patch.py first")
    # 306 knockout must stay unconditional (non-Sword double)
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 306 in knots:
            k = knots[306]
            if "special ? Sommerswerd" in k:
                errors.append("sect306 knockout wrongly Sword-gated (must stay unconditional)")
            if "~ double_eloss = 1" not in k:
                errors.append("sect306 knockout double missing")
    # 36 must be 3-way partitioned (no ungated Laumspur/Neither)
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 36 in knots and (36 in patched or 36 in skipped):
            k = knots[36]
            if "{laumspur > 0}" not in k or "{laumspur == 0 and not has_disc(Healing)}" not in k:
                errors.append("sect36 3-way partition missing")
    # 246 must be forced branch (no free Pass choices)
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 246 in knots and (246 in patched or 246 in skipped):
            k = knots[246]
            if "special ? RedPass" not in k or "special ? WhitePass" not in k:
                errors.append("sect246 White/Red forced branch missing")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p7: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p7: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
