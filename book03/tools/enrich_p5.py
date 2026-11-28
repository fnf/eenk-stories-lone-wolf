#!/usr/bin/env python3
"""P5 choice-UI enrichment for Book 3 draft (idempotent, stdlib only).

Converts P4 v1 auto-takes to take/leave + swap UI (existing offer_* knots
+ new offer_pack_slots), builds sledge-salvage pickers (119/223) and
crush-2 picker (16), and offers Alether before every combat until drunk.
No book sentences embedded. Match patterns avoid prose (P4 markers + Ink
code context).

Workflow (draft is regenerable, enrich passes are deterministic):
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    python tools/p3_toolkit_patch.py
    python tools/enrich_p3.py
    python tools/p4_toolkit_patch.py
    python tools/enrich_p4.py
    python tools/p5_toolkit_patch.py
    python tools/enrich_p5.py
    <inklecate> build/full/book03_full.ink

Idempotent: knots already containing `// P5-DONE:` skip explicit ops;
generic Alether pass skips knots containing `-> offer_alether ->`.
(P4 wrote `// P5:` deferral notes; P5's own marker is `// P5-DONE:`.)
Fails loudly (exit 1) if any expected draft pattern is missing.

Requires toolkit.ink P5 (offer_alether/offer_pack_slots + new swaps)
before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import STYLE_SHORT, explicit_split_pass, report_missing, sweep_offer_before_combat, todo_counts

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P5-DONE:"

# Each op: ("str", old, new) exact-once.
PATCHES = {
    4: [("str",
         "// P4: auto BoneSword+BlueDisc v1\n// P5: keep either/both offer\n~ add_weapon(BoneSword)\n~ add_special(BlueDisc)",
         "// P4: auto BoneSword+BlueDisc v1\n// P5-DONE: either/both offers (BoneSword Weapon, +1 ignored v1)\n-> offer_weapon(BoneSword) ->\n-> offer_special(BlueDisc) ->")],
    16: [("str",
          "// P4: crush 2 pack items/meals deterministic\n// P5: player chooses which 2\n~ remove_two_backpack_items_or_meals()",
          "// P4: crush 2 pack items/meals deterministic\n"
          "// P5-DONE: crush-2 picker (must discard up to 2, no-Backpack skip)\n"
          "~ temp crushed16 = 0\n"
          "{ has_backpack == 0:\n"
          "    -> done16\n"
          "}\n"
          "- (crush16)\n"
          "{ crushed16 >= 2:\n"
          "    -> done16\n"
          "}\n"
          "{ LIST_COUNT(pack) == 0 and meals == 0:\n"
          "    -> done16\n"
          "}\n"
          "**Crushed {crushed16}/2. Pack {pack} Meals {meals}.**\n"
          "+ {pack ? Rope} [Discard Rope] **Discard Rope** ->\n"
          "    ~ pack -= Rope\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Furs} [Discard Furs] **Discard Furs** ->\n"
          "    ~ pack -= Furs\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Tent} [Discard Tent] **Discard Tent** ->\n"
          "    ~ pack -= Tent\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Potion} [Discard Potion] **Discard Potion** ->\n"
          "    ~ pack -= Potion\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Key} [Discard Key] **Discard Key** ->\n"
          "    ~ pack -= Key\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Flask} [Discard Flask] **Discard Flask** ->\n"
          "    ~ pack -= Flask\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Scroll} [Discard Scroll] **Discard Scroll** ->\n"
          "    ~ pack -= Scroll\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Gem} [Discard Gem] **Discard Gem** ->\n"
          "    ~ pack -= Gem\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Amulet} [Discard Amulet] **Discard Amulet** ->\n"
          "    ~ pack -= Amulet\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Herbs} [Discard Herbs] **Discard Herbs** ->\n"
          "    ~ pack -= Herbs\n"
          "    ~ laumspur = 0\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Tinderbox} [Discard Tinderbox] **Discard Tinderbox** ->\n"
          "    ~ pack -= Tinderbox\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? CrystalStar} [Discard CrystalStar] **Discard CrystalStar** ->\n"
          "    ~ pack -= CrystalStar\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? Torch} [Discard Torch] **Discard Torch** ->\n"
          "    ~ pack -= Torch\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? GoldenKey} [Discard GoldenKey] **Discard GoldenKey** ->\n"
          "    ~ pack -= GoldenKey\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? SilverKey} [Discard SilverKey] **Discard SilverKey** ->\n"
          "    ~ pack -= SilverKey\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? VordakGem} [Discard VordakGem] **Discard VordakGem** ->\n"
          "    ~ pack -= VordakGem\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? VordakGem2} [Discard VordakGem2] **Discard VordakGem2** ->\n"
          "    ~ pack -= VordakGem2\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? HealingPotion} [Discard HealingPotion] **Discard HealingPotion** ->\n"
          "    ~ pack -= HealingPotion\n"
          "    ~ healing_potion = 0\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? OrangePotion} [Discard OrangePotion] **Discard OrangePotion** ->\n"
          "    ~ pack -= OrangePotion\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? LaumspurPotion} [Discard LaumspurPotion] **Discard LaumspurPotion** ->\n"
          "    ~ pack -= LaumspurPotion\n"
          "    ~ laumspur_potion = 0\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? GraveweedPotion} [Discard GraveweedPotion] **Discard GraveweedPotion** ->\n"
          "    ~ pack -= GraveweedPotion\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? GallowbrushPotion} [Discard GallowbrushPotion] **Discard GallowbrushPotion** ->\n"
          "    ~ pack -= GallowbrushPotion\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {pack ? AletherPotion} [Discard AletherPotion] **Discard AletherPotion** ->\n"
          "    ~ pack -= AletherPotion\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "+ {meals > 0} [Discard Meal] **Discard Meal** ->\n"
          "    ~ meals = meals - 1\n"
          "    ~ crushed16 = crushed16 + 1\n"
          "    -> crush16\n"
          "- (done16)")],
    25: [("str",
          "// P4: auto BlueTriangle v1\n// P5: take/leave offer\n~ add_special(BlueTriangle)",
          "// P4: auto BlueTriangle v1\n// P5-DONE: offer_special\n-> offer_special(BlueTriangle) ->")],
    26: [("str",
          "// P4: auto weapons v1 (capacity-gated)\n// P5: pick/swap UI\n~ add_weapon(BoneSword)\n~ add_weapon(Dagger)\n~ add_weapon(Mace)",
          "// P4: auto weapons v1 (capacity-gated)\n// P5-DONE: 3 weapon offers (swap UI)\n-> offer_weapon(BoneSword) ->\n-> offer_weapon(Dagger) ->\n-> offer_weapon(Mace) ->")],
    38: [("str",
          "// P4: Backpack if none + Rope2\n// P5: take/leave Rope offer\n{ has_backpack == 0:\n    ~ gain_backpack()\n}\n~ add_pack_slots(Rope, 2)",
          "// P4: Backpack if none + Rope2\n// P5-DONE: Rope2 offer (Take-if-fits + Leave v1)\n{ has_backpack == 0:\n    ~ gain_backpack()\n}\n-> offer_pack_slots(Rope, 2) ->")],
    59: [("str",
          "// P4: auto BlueTriangle v1\n// P5: take/leave offer\n~ add_special(BlueTriangle)",
          "// P4: auto BlueTriangle v1\n// P5-DONE: offer_special\n-> offer_special(BlueTriangle) ->")],
    102: [("str",
           "// P4: auto Effigy v1\n// P5: take/leave offer\n~ add_special(Effigy)",
           "// P4: auto Effigy v1\n// P5-DONE: offer_special\n-> offer_special(Effigy) ->")],
    119: [("str",
           "// P4: sledge salvage deferred (multi-slot + choice UI)\n// P5: offer meals<=5/Furs2/Tent3/Rope2, 8-slot cap",
           "// P4: sledge salvage deferred (multi-slot + choice UI)\n"
           "// P5-DONE: salvage picker (Meals<=5/Furs2/Tent3/Rope2, 8-slot cap, Done->branch)\n"
           "~ temp took119_meals = 0\n"
           "~ temp took119_furs = 0\n"
           "~ temp took119_tent = 0\n"
           "~ temp took119_rope = 0\n"
           "- (salvage119)\n"
           "{ has_backpack == 0:\n"
           "    -> done119\n"
           "}\n"
           "**Pack {pack_slots_used()}/8 Meals {meals}.**\n"
           "+ {took119_meals < 5 and pack_slots_used() < 8} [Take Meal] **Take Meal** ->\n"
           "    ~ add_meals_partial(1)\n"
           "    ~ took119_meals = took119_meals + 1\n"
           "    **Took Meal. Meals: {meals}.**\n"
           "    -> salvage119\n"
           "+ {took119_furs == 0 and not (pack ? Furs) and pack_slots_used() + 2 <= 8} [Take Furs (2)] **Take Furs (2)** ->\n"
           "    ~ add_pack_slots(Furs, 2)\n"
           "    ~ took119_furs = 1\n"
           "    **Took Furs. Pack: {pack}.**\n"
           "    -> salvage119\n"
           "+ {took119_tent == 0 and not (pack ? Tent) and pack_slots_used() + 3 <= 8} [Take Tent (3)] **Take Tent (3)** ->\n"
           "    ~ add_pack_slots(Tent, 3)\n"
           "    ~ took119_tent = 1\n"
           "    **Took Tent. Pack: {pack}.**\n"
           "    -> salvage119\n"
           "+ {took119_rope == 0 and not (pack ? Rope) and pack_slots_used() + 2 <= 8} [Take Rope (2)] **Take Rope (2)** ->\n"
           "    ~ add_pack_slots(Rope, 2)\n"
           "    ~ took119_rope = 1\n"
           "    **Took Rope. Pack: {pack}.**\n"
           "    -> salvage119\n"
           "+ [Done] **Done** -> done119\n"
           "- (done119)")],
    218: [("str",
           "// P4: auto Diamond v1\n// P5: offer_special\n~ add_special(Diamond)",
           "// P4: auto Diamond v1\n// P5-DONE: offer_special\n-> offer_special(Diamond) ->")],
    223: [("str",
           "// P4: multi-pick v1-skip (variable meals + multi-slot)\n// P5: meals-stepper 1-5 + Tent3/Furs2/Rope2",
           "// P4: multi-pick v1-skip (variable meals + multi-slot)\n"
           "// P5-DONE: salvage picker (Meals<=5/Tent3/Furs2/Rope2, 8-slot cap, Done->branch)\n"
           "~ temp took223_meals = 0\n"
           "~ temp took223_furs = 0\n"
           "~ temp took223_tent = 0\n"
           "~ temp took223_rope = 0\n"
           "- (salvage223)\n"
           "{ has_backpack == 0:\n"
           "    -> done223\n"
           "}\n"
           "**Pack {pack_slots_used()}/8 Meals {meals}.**\n"
           "+ {took223_meals < 5 and pack_slots_used() < 8} [Take Meal] **Take Meal** ->\n"
           "    ~ add_meals_partial(1)\n"
           "    ~ took223_meals = took223_meals + 1\n"
           "    **Took Meal. Meals: {meals}.**\n"
           "    -> salvage223\n"
           "+ {took223_tent == 0 and not (pack ? Tent) and pack_slots_used() + 3 <= 8} [Take Tent (3)] **Take Tent (3)** ->\n"
           "    ~ add_pack_slots(Tent, 3)\n"
           "    ~ took223_tent = 1\n"
           "    **Took Tent. Pack: {pack}.**\n"
           "    -> salvage223\n"
           "+ {took223_furs == 0 and not (pack ? Furs) and pack_slots_used() + 2 <= 8} [Take Furs (2)] **Take Furs (2)** ->\n"
           "    ~ add_pack_slots(Furs, 2)\n"
           "    ~ took223_furs = 1\n"
           "    **Took Furs. Pack: {pack}.**\n"
           "    -> salvage223\n"
           "+ {took223_rope == 0 and not (pack ? Rope) and pack_slots_used() + 2 <= 8} [Take Rope (2)] **Take Rope (2)** ->\n"
           "    ~ add_pack_slots(Rope, 2)\n"
           "    ~ took223_rope = 1\n"
           "    **Took Rope. Pack: {pack}.**\n"
           "    -> salvage223\n"
           "+ [Done] **Done** -> done223\n"
           "- (done223)")],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (10 choice-UI)
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              style=STYLE_SHORT, no_marker_msg="sect{sid}: patched but no P5-DONE marker (bug)",
                              draft_hint="run draft_book03.py first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: generic Alether before every combat call (shared sweep).
    # Variants: combat, combat_capped, combat_capped_carry, combat_drain,
    # combat_surprise, combat_javek, combat_ally. Offer before EACH call
    # until drunk (Keep in fight1 re-offers in fight2; timeout clears).
    gen_patched = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        did = sweep_offer_before_combat(
            knots, spans, "-> offer_alether ->",
            "// P5-DONE: offer Alether pre-combat",
            ("combat_capped_carry(", "combat_capped(", "combat_drain(", "combat_surprise(", "combat_javek(", "combat_ally(", "combat("))
        gen_patched.extend(did)
        if did:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: generic Alether knots={sorted(gen_patched)} count={len(gen_patched)}")
    # Remaining P4 deferral notes (standalone // P5: should be gone)
    standalone = 0
    for fname in CHUNKS:
        for line in read_text(FULL / fname).splitlines():
            s = line.strip()
            if s.startswith("// P5:") and "P5-DONE" not in s:
                standalone += 1
                print(f"  leftover: {fname}: {s[:100]}")
    print(f"p5: standalone // P5: deferrals remaining: {standalone} (want 0)")
    # TODO check (should stay 0)
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
