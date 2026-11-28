#!/usr/bin/env python3
"""P6 mechanics-gap enrichment for Book 1 draft (idempotent, stdlib only).

Closes final-review gaps on top of draft+p2..p5: weapon offer, pack
gate, ground-eat starvation guard, theft pack-or-meal, Torch-only
penalty revert, Soap decor note, potion dedup. No book sentences
embedded. Match patterns avoid prose (code context + regex).

Workflow:
    python tools/draft_book01.py
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    python tools/enrich_p5.py
    python tools/enrich_p6.py
    <inklecate> build/full/book01_full.ink

Idempotent: knots already containing `// P6:` skip explicit ops;
generic potion pass skips knots containing `// P6:`.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_knot_tables, save_knot_table, read_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import COMBAT_VERBS_B1, HEALING_GATED_1, HEALING_UNGATED_1, STYLE_SHORT, explicit_table_pass, has_combat_call, healing_post_insert, report_missing, todo_counts, upgrade_legacy_healing

HERE = Path(__file__).resolve().parent
BOOK01 = HERE.parent
FULL = BOOK01 / "build" / "full"
TOOLKIT = BOOK01.parent / "engine" / "toolkit.ink"  # Wave 3: shared engine
RULES = BOOK01 / "rules.ink"  # Wave 3: per-book rules (verifications span both)


MARKER = "// P6:"

# Explicit per-section ops. Each op: ("str", old, new) or ("regex", pat, repl).
PATCHES = {
    # 197: Short Sword offer as Sword after gold pickup.
    197: [("str",
           "// P4: pickup +6 auto\n~ add_gold(6)",
           "// P4: pickup +6 auto\n~ add_gold(6)\n"
           "// P6: offer Short Sword as Sword\n-> offer_weapon(Sword) ->")],
    # 247: gate 159 branch on pack content, keep 220 fallback open.
    247: [("str",
           "// P3: plain 2-choice 159/220 verified (pack gate optional P4 polish)",
           "// P3: plain 2-choice 159/220 verified (pack gate optional P4 polish)\n"
           "// P6: gate 159 on backpack+pack_used, 220 fallback open"),
          ("regex",
           r"\+ ([^\n]*?-> sect159)",
           r"+ {has_backpack == 1 and pack_used() > 0} \1")],
    # 184: ground-eat if offer took 0 and starved (skip require_meal once).
    # P7: _p6_ate is dead (set, never read); kept for byte-identical
    # stability. Ground-eat branch needs no state; removal would churn
    # sect184 bytes with zero semantic gain, so document-only.
    184: [("str",
           "-> offer_meals(4) ->\n~ require_meal(1)",
           "~ temp _p6_pre = meals\n"
           "-> offer_meals(4) ->\n"
           "// P6: ground-eat if offer took 0 and starved (skip require_meal once)\n"
           "{ meals == 0 and _p6_pre == 0 and laumspur == 0 and not has_disc(Hunting):\n"
           "    ~ temp _p6_ate = 1\n"
           "- else:\n"
           "    ~ require_meal(1)\n"
           "}")],
    # 144: theft via toolkit helper pack-or-meal-else-weapon; wound-first kept.
    144: [("str",
           "// P4: theft 1-pack-else-1-weapon deterministic\n"
           "{ LIST_COUNT(pack) > 0:\n"
           "    ~ remove_one_pack_item()\n"
           "- else:\n"
           "    { LIST_COUNT(weapons) > 0:\n"
           "        ~ remove_one_weapon()\n"
           "    }\n"
           "}",
           "// P6: theft via helper pack-or-meal-else-weapon; wound-first ordering preserved\n"
           "~ remove_one_backpack_item_or_meal()")],
    # 170: revert penalty to Torch-only literal clause (light-up conjunct
    # stays in prose/P4 comment).
    170: [("str",
           "{ not (pack ? Torch and pack ? Tinderbox):\n    ~ lw_cs = lw_cs - 3",
           "// P6: penalty Torch-only per literal clause; light-up conjunct in prose\n"
           "{ not (pack ? Torch):\n    ~ lw_cs = lw_cs - 3"),
          ("str",
           "{ not (pack ? Torch and pack ? Tinderbox):\n    ~ lw_cs = lw_cs + 3",
           "{ not (pack ? Torch):\n    ~ lw_cs = lw_cs + 3")],
    # 315: Soap flavor no-op.
    315: [("str",
           "// P4: pickup +6 auto\n~ add_gold(6)",
           "// P4: pickup +6 auto\n~ add_gold(6)\n// P6: Soap decor no state")],
    # 260: suppress global unarmed around manual -4 (manual covers armed+unarmed).
    260: [("str",
           "// P2: CS -4 unarmed whole-fight spanning both foes; WS bonus suppressed\n~ temp had_ws_w = 0",
           "// P2: CS -4 unarmed whole-fight spanning both foes; WS bonus suppressed\n"
           "// P6: suppress global unarmed (manual -4 covers armed+unarmed)\n"
           "~ suppress_unarmed = 1\n~ temp had_ws_w = 0"),
          ("str",
           "~ lw_cs = lw_cs + 4\n{ had_ws_w == 1:",
           "~ lw_cs = lw_cs + 4\n~ suppress_unarmed = 0\n{ had_ws_w == 1:")],
}


def main():
    errors = []
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        if not p.exists():
            print(f"ERROR: missing {p} (run draft first)", file=sys.stderr)
            return 1
    data = load_knot_tables(FULL, CHUNKS)
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    patched, skipped = explicit_table_pass(
        data, CHUNKS, PATCHES, MARKER, errors, style=STYLE_SHORT,
        no_marker_msg="sect{sid}: patched but no P6 marker",
        save=lambda fname, head, spans, knots: save_knot_table(FULL, fname, head, spans, knots))
    # Phase B: verifications (requires P6 toolkit: helper + unarmed + capped sig)
    tk = (read_text(TOOLKIT) if TOOLKIT.exists() else "") + chr(10) + (read_text(RULES) if RULES.exists() else "")
    if "remove_one_backpack_item_or_meal" not in tk:
        errors.append("toolkit missing remove_one_backpack_item_or_meal; 144 helper patch requires P6 toolkit")
    if "unarmed_penalty" not in tk:
        errors.append("toolkit missing unarmed_penalty(); 260 suppress patch requires P6 toolkit")
    # 260: manual -4 + suppress flag must both be present
    found260 = False
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 260 in knots:
            k = knots[260]
            found260 = True
            if "lw_cs = lw_cs - 4" not in k or "had_ws_w" not in k:
                errors.append("sect260 manual -4 spanning missing")
            if "suppress_unarmed = 1" not in k or "suppress_unarmed = 0" not in k:
                errors.append("sect260 suppress_unarmed wrapper missing")
    if not found260:
        errors.append("sect260 knot missing for verification")
    # 144: must use helper (not inline)
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 144 in knots:
            if "remove_one_backpack_item_or_meal()" not in knots[144]:
                errors.append("sect144 helper call missing")
    # 231/339 combat_capped intact
    if "combat_capped(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds)" not in tk:
        errors.append("toolkit combat_capped signature drifted; verify 231/339 calls")
    for vsid in (231, 339):
        found = False
        for fname in CHUNKS:
            _, _, knots = data[fname]
            if vsid in knots:
                found = True
                if "combat_capped(" not in knots[vsid]:
                    errors.append(f"sect{vsid} combat_capped missing")
        if not found:
            errors.append(f"sect{vsid} knot missing for verification")
    # Phase C: P8 offer-before-each (supersedes P6 first-only dedup).
    # Potion lasts one combat (cleared per combat); Keep in fight1 must
    # re-offer in fight2. offer_potion early-returns when active/empty,
    # so offering before each combat is free and correct. This phase is
    # now verify-only: legacy first-only markers pass through, fresh
    # regens keep P5 multi-offers. No deletion.
    gen_patched = []
    multi_offer = []
    for fname in CHUNKS:
        _, _, knots = data[fname]
        for sid in knots:
            n = knots[sid].count("-> offer_potion ->")
            if n >= 2:
                multi_offer.append(sid)
    # Phase D: generic healing-post win-only (shared templates + helpers).
    # P7: gate to win-only + dead guard; ungated P6 offer would fire on
    # evaded/timeout/dead. Intended semantic fix, 29-knot diff. Fresh
    # inserts use gated template; ungated knots upgrade once (idempotent).
    gen_heal = []
    gen_heal_upg = []
    for fname in CHUNKS:
        head, spans, knots = data[fname]
        dirty = False
        for sid, _s, _e in spans:
            knot = knots[sid]
            if not has_combat_call(knot, COMBAT_VERBS_B1):
                continue
            if "(P7 win-only)" in knot and "offer_healing_potion" in knot:
                continue
            if HEALING_UNGATED_1 in knot:
                n = knot.count(HEALING_UNGATED_1)
                if n != 1:
                    errors.append(f"sect{sid} healing-post ungated found {n}x (want 1x)")
                    continue
                knots[sid], _st = upgrade_legacy_healing(knot)
                gen_heal_upg.append(sid)
                dirty = True
                continue
            if "offer_healing_potion" in knot:
                continue
            newk, changed = healing_post_insert(knot, HEALING_GATED_1)
            if changed:
                knots[sid] = newk
                gen_heal.append(sid)
                dirty = True
        if dirty:
            save_knot_table(FULL, fname, head, spans, knots)
            data[fname] = (head, spans, knots)
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: potion offer-before-each multi={sorted(multi_offer)} legacy-dedup={sorted(gen_patched)} (P8: no deletion)")
    print(f"p6: generic healing-post knots={sorted(gen_heal)} upgraded={sorted(gen_heal_upg)}")
    print("p6: verified 231/339 capped intact, 260 suppress+manual, 144 helper")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
