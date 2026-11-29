#!/usr/bin/env python3
"""P4 inventory enrichment for Book 3 draft (idempotent, stdlib only).

Applies hand-verified inventory mechanics on top of auto-draft + P2/P3:
meal attrition, gold FP/wager, auto-take v1, losses, quest handoffs
(Firesphere/SilverHelm/Bracelet/Crystal/Key/Diamond/Disc/Triangle/Effigy),
potions (Graveweed/Gallowbrush/Red/Alether), multi-slot (Rope2/Furs2/Tent3),
backpack loss/recover/crush. Choice UI for optional/multi-pick deferred to P5
(marked `// P5:`). Contains only section numbers, stat numbers and Ink code
templates. No book sentences embedded. Match patterns avoid prose
(TODO markers + header anchors + regex label capture).

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    python tools/p3_toolkit_patch.py
    python tools/enrich_p3.py
    python tools/p4_toolkit_patch.py
    python tools/enrich_p4.py
    <inklecate> build/full/book03_full.ink

Idempotent: knots already containing `// P4:` skipped.
Fails loudly (exit 1) if expected draft pattern missing.

Requires toolkit.ink P4 (Firesphere Special, SilverHelm/Waistcoat,
Furs/Tent/AletherPotion, multi-slot, offer_special, just_ate, etc).

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, inbound_map_files, assert_single_inbound, assert_multi_inbound, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import STYLE_DEBUG, explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P4:"


MEAL_GUARD = ("~ check_death()\n"
              "{lw_dead:\n"
              "    -> game_over\n"
              "}")

PATCHES = {
    1: [("str", "// TODO(mech-item)", "// P4: FP map (route choice, no txn)")],
    3: [("str", "// TODO(mech-item)", "// P4: FP here (Key txn at 280)")],
    4: [("str",
         "// TODO(mech-item)",
         "// P4: auto BoneSword+BlueDisc v1\n"
         "// P5: keep either/both offer\n"
         "~ add_weapon(BoneSword)\n"
         "~ add_special(BlueDisc)")],
    7: [("str", "// TODO(mech-item)", "// P4: FP (regex hit, no txn)")],
    8: [("str", "// TODO(mech-item)", "// P4: FP oil (flag P2, sledge meal)")],
    10: [("str",
          "// TODO(mech-item)",
          "// P4: auto Backpack recover (idempotent)\n"
          "~ gain_backpack()")],
    12: [("str",
          "// TODO(mech-item)",
          "// P4: issue Rope2+Furs2+3 meals, evening -1\n"
          "~ add_pack_slots(Rope, 2)\n"
          "~ add_pack_slots(Furs, 2)\n"
          "~ add_meals_partial(3)\n"
          "~ meals = meals - 1")],
    16: [("str",
          "// TODO(mech-item)",
          "// P4: crush 2 pack items/meals deterministic\n"
          "// P5: player chooses which 2\n"
          "~ remove_two_backpack_items_or_meals()")],
    18: [("str",
          "// TODO(mech-item)",
          "// P4: lose wielded weapon (-3 kept below)\n"
          "~ lose_wielded_weapon()")],
    21: [("str",
          "// TODO(mech-meal)",
          "// P4: fall -2 + scant -1 flat (no pack txn)\n"
          "~ lw_end = lw_end - 3\n" + MEAL_GUARD),
         ("str",
          "// TODO(mech-item)",
          "// P4: FP item (guides rope scenery)")],
    25: [("str",
          "// TODO(mech-item)",
          "// P4: auto BlueTriangle v1\n"
          "// P5: take/leave offer\n"
          "~ add_special(BlueTriangle)")],
    26: [("str",
          "// TODO(mech-gold)",
          "// P4: FP gold (bracelet flavor, no GC)"),
         ("str",
          "// TODO(mech-item)",
          "// P4: auto weapons v1 (capacity-gated)\n"
          "// P5: pick/swap UI\n"
          "~ add_weapon(BoneSword)\n"
          "~ add_weapon(Dagger)\n"
          "~ add_weapon(Mace)"),
         ("regex",
          r"\+ ([^\n]*?)-> sect187",
          r"// P4: bracelet via stitch (->187 multi-in)\n"
          r"+ \1-> take26b\n"
          r"- (take26b)\n"
          r"~ add_special(Bracelet)\n"
          r"-> sect187")],
    34: [("str", "// TODO(mech-item)", "// P4: FP map (refused, no txn)")],
    38: [("str",
          "// TODO(mech-item)",
          "// P4: Backpack if none + Rope2\n"
          "// P5: take/leave Rope offer\n"
          "{ has_backpack == 0:\n"
          "    ~ gain_backpack()\n"
          "}\n"
          "~ add_pack_slots(Rope, 2)")],
    40: [("str", "// TODO(mech-item)", "// P4: FP crystal (scenery)")],
    41: [("str", "// TODO(mech-item)", "// P4: FP (explicit keep, no erase)")],
    42: [("str", "// TODO(mech-gold)", "// P4: FP gold (flavor, no txn)")],
    43: [("str",
          "// TODO(mech-meal)",
          "// P4: scant -1 flat (no pack txn)\n"
          "~ lw_end = lw_end - 1\n" + MEAL_GUARD)],
    46: [("str", "// TODO(mech-item)", "// P4: FP Firesphere (retrieve, no net)")],
    49: [("str",
          "// TODO(mech-gold)",
          "// P4: FP gold (kept, no txn)"),
         ("str",
          "// TODO(mech-item)",
          "// P4: lose Backpack+contents (weapons/gold/special kept)\n"
          "~ lose_backpack()")],
    50: [("str", "// TODO(mech-item)", "// P4: FP crystal (gate P3, no txn)")],
    52: [("str", "// TODO(mech-item)", "// P4: FP crystal (creature, no txn)")],
    56: [("str", "// TODO(mech-item)", "// P4: FP pendant (NPC, no txn)")],
    58: [("str", "// TODO(mech-item)", "// P4: FP crystal (flavor)")],
    59: [("str",
          "// TODO(mech-item)",
          "// P4: auto BlueTriangle v1\n"
          "// P5: take/leave offer\n"
          "~ add_special(BlueTriangle)")],
    72: [("str", "// TODO(mech-item)", "// P4: FP Firesphere (carry-gate, no txn)")],
    79: [("str",
          "// TODO(mech-item)",
          "// P4: erase Graveweed + herb-meal heal +6 capped\n"
          "~ pack -= GraveweedPotion\n"
          "~ lw_end = lw_end + 6\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}")],
    91: [("str", "// TODO(mech-item)", "// P4: FP oil (flag P2)")],
    102: [("str",
           "// TODO(mech-item)",
           "// P4: auto Effigy v1\n"
           "// P5: take/leave offer\n"
           "~ add_special(Effigy)")],
    105: [("str", "// TODO(mech-item)", "// P4: FP crystal (scenery)")],
    116: [("str",
           "// TODO(mech-item)",
           "// P4: discard Doomstone + empty Red vial (single-in 139)\n"
           "~ special -= GlowingCrystal\n"
           "~ pack -= LaumspurPotion\n"
           "~ laumspur_potion = 0")],
    117: [("str",
           "// TODO(mech-meal)",
           "// P4: FP meal (sledge breakfast, no pack txn)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP crystal (flavor)")],
    118: [("str", "// TODO(mech-item)", "// P4: FP rope (use, no loss)")],
    119: [("str",
           "// TODO(mech-item)",
           "// P4: sledge salvage deferred (multi-slot + choice UI)\n"
           "// P5: offer meals<=5/Furs2/Tent3/Rope2, 8-slot cap")],
    121: [("str",
           "// TODO(mech-meal)",
           "// P4: auto -1 poor-meal (not require_meal)\n"
           "~ lw_end = lw_end - 1\n" + MEAL_GUARD),
          ("str", "// TODO(mech-item)", "// P4: FP item")],
    122: [("str", "// TODO(mech-item)", "// P4: FP item (scenery)")],
    129: [("str", "// TODO(mech-item)", "// P4: FP item (P2 cold -3 kept)")],
    132: [("str",
           "// TODO(mech-item)",
           "// P4: hunger unless just-ate (295/309), w0 caverns\n"
           "{ just_ate == 1:\n"
           "    ~ just_ate = 0\n"
           "- else:\n"
           "    ~ require_meal(0)\n"
           "    ~ check_death()\n"
           "    {lw_dead:\n"
           "        -> game_over\n"
           "    }\n"
           "}")],
    135: [("str", "// TODO(mech-gold)", "// P4: FP gold (bracelets on others)")],
    139: [("str", "// TODO(mech-item)", "// P4: FP item (Red-gate P3, no txn)")],
    143: [("str", "// TODO(mech-item)", "// P4: FP item (death-leaf)")],
    151: [("str", "// TODO(mech-item)", "// P4: FP item (P2 oil-route kept)")],
    152: [("str", "// TODO(mech-gold)", "// P4: wager P2-done (stake spend-then-compare)")],
    155: [("str", "// TODO(mech-item)", "// P4: FP item (meal w1 P3, ridge)")],
    156: [("str",
           "// TODO(mech-item)",
           "// P4: offer Gallowbrush 1-vial\n"
           "-> offer_pack(GallowbrushPotion) ->")],
    157: [("str",
           "// TODO(mech-item)",
           "// P4: erase Gallowbrush (P3 +6 kept)\n"
           "~ pack -= GallowbrushPotion")],
    173: [("str", "// TODO(mech-item)", "// P4: FP item (gates P3)")],
    177: [("str",
           "// TODO(mech-item)",
           "// P4: offer Graveweed 1-vial\n"
           "-> offer_pack(GraveweedPotion) ->")],
    179: [("str", "// TODO(mech-item)", "// P4: FP item (furs disguise, not inv)")],
    188: [("str", "// TODO(mech-item)", "// P4: FP item (waist-rope scenery)")],
    193: [("str", "// TODO(mech-item)", "// P4: FP item (-2 kept)")],
    195: [("str", "// TODO(mech-item)", "// P4: FP item (party rope, no erase)")],
    196: [("str",
           "// TODO(mech-item)",
           "// P4: disarm all (Specials kept, -2 kept)\n"
           "~ weapons = ()")],
    201: [("str", "// TODO(mech-item)", "// P4: FP item (retrieve=keep)")],
    204: [("str", "// TODO(mech-item)", "// P4: FP item (pile-torch scenario)")],
    210: [("str",
           "// TODO(mech-item)",
           "// P4: offer BoneSword entry\n"
           "-> offer_weapon(BoneSword) ->"),
          ("regex",
           r"\+ ([^\n]*?)-> sect236",
           r"// P4: bracelet stitch (Take only, ->236 multi-in)\n"
           r"+ \1-> take210\n"
           r"- (take210)\n"
           r"~ add_special(Bracelet)\n"
           r"-> sect236")],
    213: [("str", "// TODO(mech-item)", "// P4: FP item (Sword-save narrative)")],
    216: [("str", "// TODO(mech-item)", "// P4: FP item (enemy gear scenery)")],
    218: [("str",
           "// TODO(mech-item)",
           "// P4: auto Diamond v1\n"
           "// P5: offer_special\n"
           "~ add_special(Diamond)")],
    223: [("str",
           "// TODO(mech-item)",
           "// P4: multi-pick v1-skip (variable meals + multi-slot)\n"
           "// P5: meals-stepper 1-5 + Tent3/Furs2/Rope2")],
    226: [("str",
           "// TODO(mech-meal)",
           "// P4: auto -1 poor-meal (not require_meal)\n"
           "~ lw_end = lw_end - 1\n" + MEAL_GUARD)],
    228: [("str", "// TODO(mech-item)", "// P4: FP item (levitate scenery)")],
    231: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (bracelets Special, no GC)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: bracelet via stitch (Take only)"),
          ("regex",
           r"\+ ([^\n]*?)-> sect187",
           r"+ \1-> take231\n"
           r"- (take231)\n"
           r"~ add_special(Bracelet)\n"
           r"-> sect187")],
    233: [("str",
           "// TODO(mech-item)",
           "// P4: offer Red Laumspur 1-dose +5 (no restore here)\n"
           "-> offer_laumspur_potion_pickup(1) ->")],
    235: [("str", "// TODO(mech-item)", "// P4: FP item (hall scenery)")],
    236: [("str", "// TODO(mech-gold)", "// P4: FP gold (bracelet at 210/316 take)")],
    238: [("str", "// TODO(mech-item)", "// P4: FP item (expedition scenery)")],
    240: [("str", "// TODO(mech-item)", "// P4: FP item (crevasse scenery)")],
    252: [("str", "// TODO(mech-item)", "// P4: FP (NPC rings/map, no txn)")],
    258: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (Bracelet Special discard, END P2 kept)"),
          ("str",
           "-> sect63",
           "~ special -= Bracelet\n"
           "-> sect63")],
    265: [("str", "// TODO(mech-item)", "// P4: FP (combat only)")],
    267: [("str",
           "// TODO(mech-item)",
           "// P4: auto-loss Doomstone (gated inbound)\n"
           "~ special -= GlowingCrystal")],
    271: [("str", "// TODO(mech-item)", "// P4: FP (NPC backpack)")],
    272: [("str", "// TODO(mech-item)", "// P4: FP (P2 gate+RNT kept)")],
    280: [("str",
           "// TODO(mech-item)",
           "// P4: offer OrnateKey (END-1 kept below)"),
          ("str",
           "-> sect344",
           "-> offer_special(OrnateKey) ->\n"
           "-> sect344")],
    282: [("str",
           "// TODO(mech-item)",
           "// P4: Spear+BlueDisc offers (independent)\n"
           "-> offer_weapon(Spear) ->\n"
           "-> offer_special(BlueDisc) ->")],
    295: [("str",
           "// TODO(mech-item)",
           "// P4: Firesphere offer + ate flag (no restore)\n"
           "-> offer_special(Firesphere) ->\n"
           "~ just_ate = 1")],
    296: [("str", "// TODO(mech-item)", "// P4: FP (capped combat only)")],
    298: [("str",
           "// TODO(mech-item)",
           "// P4: offer BlueTriangle\n"
           "-> offer_special(BlueTriangle) ->")],
    301: [("str", "// TODO(mech-item)", "// P4: FP (herbs NPC)")],
    303: [("str",
           "// TODO(mech-item)",
           "// P4: Key consumed in lock (all branches)\n"
           "~ special -= OrnateKey")],
    305: [("str", "// TODO(mech-item)", "// P4: FP (routing, oil at 8)")],
    308: [("str",
           "// TODO(mech-item)",
           "// P4: SilverHelm auto (discard Helmet, +2CS)\n"
           "~ add_silverhelm()")],
    309: [("str",
           "// TODO(mech-item)",
           "// P4: dual Special + ate flag (no restore)\n"
           "-> offer_special(BlueTriangle) ->\n"
           "-> offer_special(Firesphere) ->\n"
           "~ just_ate = 1")],
    310: [("str", "// TODO(mech-item)", "// P4: FP retain (use != consume)")],
    311: [("str",
           "// TODO(mech-item)",
           "// P4: Alether pickup 1-vial (use P5)\n"
           "-> offer_pack(AletherPotion) ->")],
    316: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (flavor, no GC)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: bracelet via stitch (Take only)"),
          ("regex",
           r"\+ ([^\n]*?)-> sect236",
           r"+ \1-> take316\n"
           r"- (take316)\n"
           r"~ add_special(Bracelet)\n"
           r"-> sect236")],
    318: [("str", "// TODO(mech-item)", "// P4: FP (torch not kept)")],
    319: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (spent at 152 P2)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP item (NPC bone sword)")],
    321: [("str",
           "// TODO(mech-item)",
           "// P4: offer BlueTriangle\n"
           "-> offer_special(BlueTriangle) ->")],
    328: [("str", "// TODO(mech-item)", "// P4: FP Rope retained")],
    331: [("str",
           "// TODO(mech-meal)",
           "// P4: meal w0 + frostbite -4 unless Healing\n"
           "~ require_meal(0)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "{ has_disc(Healing) == 0:\n"
           "    ~ lw_end = lw_end - 4\n"
           "    ~ check_death()\n"
           "    {lw_dead:\n"
           "        -> game_over\n"
           "    }\n"
           "}")],
    334: [("str",
           "// TODO(mech-item)",
           "// P4: offer GlowingCrystal\n"
           "-> offer_special(GlowingCrystal) ->")],
    340: [("str",
           "// TODO(mech-item)",
           "// P4: auto +6 capped (eaten, no inventory)\n"
           "~ lw_end = lw_end + 6\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}")],
    341: [("str", "// TODO(mech-item)", "// P4: FP (lore)")],
    342: [("str", "// TODO(mech-item)", "// P4: FP (Tracking info)")],
    346: [("str", "// TODO(mech-item)", "// P4: FP (RNT kept)")],
    349: [("str", "// TODO(mech-item)", "// P4: FP (gate P3)")],
    350: [("str", "// TODO(mech-item)", "// P4: FP terminal")],
}


def main():
    errors = []
    patched, skipped = [], []
    inbound = inbound_map_files(FULL, CHUNKS)
    for tgt, src in [(116, 139), (280, 3)]:
        assert_single_inbound(inbound, tgt, src, errors)
    for tgt in [187, 236]:
        assert_multi_inbound(inbound, tgt, errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              style=STYLE_DEBUG, flags=re.M, no_marker_msg="sect{sid}: no P4 marker after patch",
                              draft_hint="run draft first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p4: patched={len(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    p5 = set()
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _, spans = split_knots(text)
        for sid, s, e in spans:
            if "// P5:" in text[s:e] or "(P5:" in text[s:e]:
                p5.add(sid)
    print(f"p4: P5-deferred: {sorted(p5)}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
