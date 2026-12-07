#!/usr/bin/env python3
"""P17 R2 (takes + torch guards + stash/honest audit) for Book 10.

Explicit fix (1 sid, source-proven vs sect*.htm div.maintext):
- 296 takes Sword/Dagger/Bow/Blanket/Quiver+3Arrows + 16 Lune + Leave
  loud + ->155 (draft listed items but emitted zero takes, P2 missed
  sid; 271 armoury pattern: b10_offer_weapon Sword/Dagger +
  b10_offer_bow + Blanket pack-gated + Quiver+Arrows Special + Lune
  side-pouch; distinct-types only, no dup).

Torch guards audit (0-patch, source-proven clean):
- 256 Bullwhip gate 168 + light gate 248 via has_light()
  (Firesphere|Lantern|Torch+Tinderbox) + 24 open + notice loud.
- 145 takes Bullwhip/Torch/Tinderbox/Bottle + 36 Lune (light takes,
  no consume in 256).
- 277 takes Broadsword/Axe + Bottle/Torch/Blanket + 3 Meals (Torch
  take, no consume in 256).
Stash audit (0-patch): stash_all/restore_all defined B9-pattern,
unused (0 calls in sections; no mass-confiscation in B10, 340 covers
all pocket Specials+net).
Honest audit: 265/340 pack loss counts loud + 218 stakes/tie/win/loss
loud + 235 RNT thresholds/diverts preserved.
Priority audit: 340 player-choice (one Special of your choice), not
priority-ordered (correct per source).
Swap audit: 271 distinct-types only (LIST no-dup + 2-cap, P2 kept),
no 2-for-1 swap needed (no full-prize sid like B09-5).
Arrows audit: 10 honest erases preserved (P16) + Quiver takes 271+11
+ 296+3 loud.
Bulk-Left audit: takes Leave loud (145/277/271/296 + 276 Laumwort),
no silent-skip when full.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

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
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks
RULES = BOOK10 / "rules.ink"

MARKER = "// P17:"

PATCHES = {
    296: [("str",
           "-> sect155",
           "// P17: takes Sword/Dagger/Bow/Blanket/Quiver+3Arrows + 16 Lune (->155 kept)\n"
           "-> b10_offer_weapon(Sword) ->\n"
           "-> b10_offer_weapon(Dagger) ->\n"
           "-> b10_offer_bow ->\n"
           "+ { has_backpack == 1 and pack_used() < 8 and b10_has_blanket == 0 } [Take Blanket.] **Take Blanket.**\n"
           "    ~ b10_has_blanket = 1\n"
           "    **Took Blanket (Backpack).**\n"
           "+ [Leave it.] **Leave it.**\n"
           "    **Left it.**\n"
           "-\n"
           "+ { b10_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
           "    ~ b10_has_quiver = 1\n"
           "    ~ b10_arrows = b10_arrows + 3\n"
           "    **Took Quiver + 3 Arrows (Special). Arrows: {b10_arrows}.**\n"
           "+ [Leave it.] **Leave it.**\n"
           "    **Left it.**\n"
           "-\n"
           "~ b10_lune = b10_lune + 16\n"
           "**Took 16 Lune (side pouch). Lune: {b10_lune}.**\n"
           "-> sect155")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P17 marker (bug)",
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
    rules = read_text(RULES) if RULES.exists() else ""
    # Explicit verify: 296 takes + loud + divert.
    k296 = tables.get(296, "")
    for frag in ("b10_offer_weapon(Sword)", "b10_offer_weapon(Dagger)",
                 "b10_offer_bow", "b10_has_blanket = 1",
                 "b10_has_quiver = 1", "b10_arrows = b10_arrows + 3",
                 "b10_lune = b10_lune + 16"):
        if frag not in k296:
            errors.append(f"sect296 take {frag} missing")
    for frag in ("Took Blanket (Backpack).", "Took Quiver + 3 Arrows (Special).",
                 "Took 16 Lune (side pouch).", "Left it."):
        if frag not in k296:
            errors.append(f"sect296 loud {frag} missing")
    if "-> sect155" not in k296:
        errors.append("sect296 divert 155 missing (no-divert rule)")
    # Torch guards audit (256 gates + notice + diverts + no consume).
    k256 = tables.get(256, "")
    if "b10_has_bullwhip == 1" not in k256:
        errors.append("sect256 Bullwhip gate missing")
    if "b10_has_light() == 1" not in k256:
        errors.append("sect256 light gate missing")
    for d in (168, 248, 24):
        if f"-> sect{d}" not in k256:
            errors.append(f"sect256 divert {d} missing")
    if "without a Bullwhip, Firesphere, Torch and Tinderbox, or Lantern" not in k256:
        errors.append("sect256 notice missing")
    if "pack -= Torch" in k256 or "pack -= Tinderbox" in k256:
        errors.append("sect256 unexpected torch consume (want no-consume, light via has_light)")
    if "function b10_has_light" not in rules:
        errors.append("rules.ink b10_has_light missing")
    if "function b10_has_light" in rules:
        light_body = rules.split("function b10_has_light")[1].split("=== function ")[0]
        for frag in ("Firesphere", "b10_has_lantern", "Torch", "Tinderbox"):
            if frag not in light_body:
                errors.append(f"rules.ink b10_has_light missing {frag}")
    # 145/277 takes audit (light takes, no consume).
    k145 = tables.get(145, "")
    for frag in ("b10_has_bullwhip = 1", "offer_pack(Torch)", "offer_pack(Tinderbox)",
                 "b10_has_bottle = 1", "b10_lune = b10_lune + 36"):
        if frag not in k145:
            errors.append(f"sect145 take {frag} missing")
    if "-> sect75" not in k145:
        errors.append("sect145 divert 75 missing")
    k277 = tables.get(277, "")
    for frag in ("b10_offer_weapon(Broadsword)", "b10_offer_weapon(Axe)",
                 "offer_pack(Torch)", "b10_has_blanket = 1", "take_meals(3)"):
        if frag not in k277:
            errors.append(f"sect277 take {frag} missing")
    if "-> sect155" not in k277:
        errors.append("sect277 divert 155 missing")
    # Stash/restore unused audit (defined, 0 calls).
    for frag in ("function b10_stash_all", "function b10_restore_all"):
        if frag not in rules:
            errors.append(f"rules.ink {frag} missing (want provided-unused)")
    joined = "".join(tables.values())
    for frag in ("b10_stash_all()", "b10_restore_all()"):
        if frag in joined:
            errors.append(f"sections unexpected {frag} call (want 0, no mass-confiscation)")
    # Honest audit (265/340 counts + 218 stakes + 235 RNT).
    for sid in (265, 340):
        if "Lost {" not in tables.get(sid, ""):
            errors.append(f"sect{sid} pack loss count loud missing")
    k218 = tables.get(218, "")
    for frag in ("Stakes:", "Staked", "won +24 Lune", "tie, stake returned",
                 "lost stake", "Double zero! Automatic win",
                 "Opponent Bullseyes", "Left the game."):
        if frag not in k218:
            errors.append(f"sect218 honest loud {frag} missing (P17 must preserve P16)")
    k235 = tables.get(235, "")
    if "roll <= 5" not in k235:
        errors.append("sect235 threshold roll <= 5 missing")
    for d in (182, 279):
        if f"-> sect{d}" not in k235:
            errors.append(f"sect235 divert {d} missing")
    # Priority audit (340 player-choice, not priority-ordered).
    k340 = tables.get(340, "")
    if k340.count("[Lose ") < 30 or "[No Special Item.]" not in k340:
        errors.append("sect340 player-choice stepper missing (P17 must preserve)")
    # Swap audit (271 distinct-types only, no swap).
    k271 = tables.get(271, "")
    for frag in ("b10_offer_weapon(Sword)", "b10_offer_weapon(Dagger)",
                 "b10_offer_bow", "b10_offer_weapon(Axe)",
                 "b10_offer_weapon(Mace)", "b10_offer_weapon(Broadsword)",
                 "b10_has_quiver = 1", "b10_arrows = b10_arrows + 11",
                 "take_meals(4)", "b10_lune = b10_lune + 16"):
        if frag not in k271:
            errors.append(f"sect271 take {frag} missing (distinct-types only)")
    if "-> sect186" not in k271:
        errors.append("sect271 divert 186 missing")
    # Arrows audit (10 honest + Quiver takes).
    for sid in (36, 70, 76, 96, 109, 119, 131, 147, 293):
        if "b10_use_arrow()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} honest arrow missing (P17 must preserve P16)")
    if tables.get(344, "").count("b10_use_arrow()") != 2:
        errors.append("sect344 2-shot missing (P17 must preserve P16)")
    for sid in (16, 44, 66, 284):
        if "b10_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow remains (P17 must preserve P16 removal)")
    if "Took Quiver + 11 Arrows" not in k271 or "Took Quiver + 3 Arrows" not in k296:
        errors.append("sect271/296 Quiver+Arrows loud missing")
    # Bulk-Left audit (takes Leave loud).
    for sid in (145, 277, 271, 296, 276):
        if "Left it." not in tables.get(sid, ""):
            errors.append(f"sect{sid} Leave loud missing")
    # P16 preserved (arrow honesty notes + 218 opp dice).
    for sid in (16, 44, 66, 284):
        if "arrow honesty" not in tables.get(sid, ""):
            errors.append(f"sect{sid} P16 note missing (P17 must preserve)")
    if "o218a1" not in k218 or "o218b2" not in k218:
        errors.append("sect218 opp dice missing (P17 must preserve P16)")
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
