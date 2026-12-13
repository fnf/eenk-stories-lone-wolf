#!/usr/bin/env python3
"""P2 gates/takes/meals/RNT enrichment for Book 26 draft (idempotent).

Re-derived for B26 from B26 source maintext + Rules (Dec 11; see
decisions.log p2-*). B25 P2 method mirrored (TODO->comment/code at
the TODO anchor, visibility gates with open fallback kept,
deterministic losses, survivor prints, readability splits); every
sect number, amount and band below is B26-censused from Materials
XHTML maintext (26tfobm sect files + discplnz/imprvdsc/levels/
equipmnt/gamerulz), never copied from B25. B26-only mechanisms
coded fresh: rank gates with printed semantics per ruling D
(Sun Knight exact ==10 at sects11/103/118/134/170/194/221/258,
"or higher" >= legs, compound Bow+Magi-magic+Grand Guardian+
sects32/228/243/251, three-way sect153, pure-rank sect206),
Bronze portal sub-gates (Telegnosis270, Bronze Disc53/260, disc
recorded sect139), Sun-crystal sect1 counted Special with
discard-if-max, Drodarin Bag of Holding sect330 capacity ruling
(p2-bag), positional erases sect186/235, choice erases sects41/
103/165, implied-loot tunnels sects73/167 (p2-loot-implied),
forced GH-exempt meals x4 (sects37/290/315/332, all -3 starve;
no no-exemption meal exists in B26), deterministic losses
(combat-adjacent x13 coded before combat blocks + sect74 Curing
-2; draft-coded losses kept FP) and restores sects63/190/315,
Laumspur potion doses +4 (sect73 gain) and Ashexa doses sects
206/77, RNT bands+mods for all 68 sects (17 draft rolls verified
partition-exact bare; sects15/38 draft rolls gain END mods;
44 hand-only + sect13 coded; parity sects48/158/262 + picked-
number sect44 rebuilt on the draft loud rolls; rank mods
sects184/268; sect166 "10 or higher" band needs bare-unreachable
mix-skip -- see qa_config header (QA-GATE ruling)), readability splits
sects1/197. Clears every P2-owned TODO category; deferred to P5:
immunity 19 + evade-deferred 7 + evade-rounds 1 + temp-mods 1.
Bow firing gates/spends (incl. sect146 2-Arrows erase and the
Bow wish-legs sects22/154/161/212/222/273) are P4 (legs kept open
here); Magnara wish-leg sect118 and all Kai Weapon named triggers
are P5; wizard-created state (grand_master, b26_gwm, Kai Weapon,
Bow/Flute/Rope kit toggles, pouch) is read here and written by P3.
Requires book26/rules.ink P2(B26) additions. Bare **bold**; the
fix_bold_cond pass guards later. Idempotent: knots with // P2:
skipped (explicit); split skips on // P2: split long. Fails loudly
(exit 1) if a pattern is missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK26 = HERE.parent
FULL = BOOK26 / "build" / "full"
CHUNKS = book_paths(BOOK26).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_NAV = "// TODO(nav-mech)\n"

GH = "b26_has_gm(GrandHuntmastery) == 1"
GN = "b26_has_gm(GrandNexus) == 1"
ASSIM = "b26_has_gm(Assimilance) == 1"
PATHMAN = "b26_has_gm(GrandPathsmanship) == 1"
KAICH = "b26_has_gm(KaiAlchemy) == 1"
MAGI = "b26_has_gm(MagiMagic) == 1"
KAISURGE = "b26_has_gm(KaiSurge) == 1"
KAISCREEN = "b26_has_gm(KaiScreen) == 1"
ANIMAL = "b26_has_gm(AnimalMastery) == 1"
DELIV = "b26_has_gm(Deliverance) == 1"
TELE = "b26_has_gm(Telegnosis) == 1"
ELEM = "b26_has_gm(Elementalism) == 1"
BARD = "b26_has_gm(Bardsmanship) == 1"
HERB = "b26_has_gm(Herbmastery) == 1"
SUP = "b26_is_superior() == 1"
DEF = "b26_is_defender() == 1"
GUA = "b26_is_guardian() == 1"
SUN = "b26_is_sun_knight() == 1"
BOW = "b26_has_bow == 1"
BOWMAGIGUA = BOW + " and " + MAGI + " and " + GUA
GWBOW = "b26_gwm_bow() == 1 and b26_has_bow == 1"
GWKAI = "b26_gwm_with_kai_type() == 1"
ROPE = "b26_has_rope == 1"
TINDER = "b26_has_tinderbox == 1"
DISC = "b26_has_bronze_disc == 1"
VINEGAR = "b26_has_vinegar == 1"
PHOS = "b26_has_phosphor_bomb == 1"
FLUTE = "b26_has_flute == 1"
ASSIM_LT9 = ASSIM + " and b26_rank_level < 9"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b26_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b26_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _loss(n):
    return ("~ lw_end = lw_end - %d\n" % n
            + "~ check_death()\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n" % n
            + "}\n")


def _restore_code(sid, n):
    return ("~ temp rh%d = lw_end + %d\n" % (sid, n)
            + "{ rh%d > lw_end_max:\n" % sid
            + "    ~ rh%d = lw_end_max\n" % sid
            + "}\n"
            + "~ temp rhd%d = rh%d - lw_end\n" % (sid, sid)
            + "~ lw_end = rh%d\n" % sid
            + "{ rhd%d > 0:\n" % sid
            + "    {\"\"}**Restored {rhd%d} ENDURANCE. (END: {lw_end})**\n" % sid
            + "}\n")


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _hdr(sid, comment):
    return ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P2: %s\n" % (sid, comment))


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _forced_special(var, label):
    return ("{ " + var + " == 0:\n"
            + "    ~ " + var + " = 1\n"
            + "    {\"\"}**Recorded " + label + " (Special Item).**\n"
            + "}\n")


def _indent(block, ind="    "):
    return "".join(ind + ln + "\n" for ln in block.splitlines())


def _rnt_code(sid, mods, bands, note):
    out = ("// P2: RNT band coded (%s)\n" % note
           + "~ temp roll%d = roll_rnt()\n" % sid)
    for cond, delta in mods:
        sign = "+" if delta >= 0 else "-"
        if cond is None:
            out += "~ roll%d = roll%d %s %d\n" % (sid, sid, sign, abs(delta))
        else:
            out += ("{ %s:\n" % cond
                    + "    ~ roll%d = roll%d %s %d\n" % (sid, sid, sign, abs(delta))
                    + "}\n")
    out += "{\n"
    for lim, tgt in bands:
        if lim is None:
            out += "- else:\n"
        else:
            out += "- roll%d <= %d:\n" % (sid, lim)
        out += "    -> sect%d\n" % tgt
    out += "}\n"
    return out


def _rnt_rank(sid, baseline, bands, note):
    # +1 per Kai rank level above baseline (sects184/268: above
    # Grand Sentinel = 7); floor at 0 for lower ranks.
    out = ("// P2: RNT band coded (%s; +1 per rank level above %d)\n"
           % (note, baseline)
           + "~ temp roll%d = roll_rnt()\n" % sid
           + "{ b26_rank_level > %d:\n" % baseline
           + "    ~ roll%d = roll%d + (b26_rank_level - %d)\n" % (sid, sid, baseline)
           + "}\n")
    out += "{\n"
    for lim, tgt in bands:
        if lim is None:
            out += "- else:\n"
        else:
            out += "- roll%d <= %d:\n" % (sid, lim)
        out += "    -> sect%d\n" % tgt
    out += "}\n"
    return out


def _parity_loss(odd_n, even_n):
    odd = "(roll == 1 or roll == 3 or roll == 5 or roll == 7 or roll == 9)"
    return ("{ %s:\n" % odd
            + _indent(_loss(odd_n))
            + "- else:\n"
            + _indent(_loss(even_n))
            + "}\n")


def _pack_cond(var):
    return "has_backpack == 1 and pack_used() < pack_cap and %s == 0" % var


# R5/tunnel-sweep (book26): exit branches in _tunnel_pack/_tunnel_loot/
# _tunnel_ashexa/_tunnel_warhammer/_tunnel73/_tunnel330 formerly ended
# ->-> (bare tunnel return) in sect knots entered by normal divert --
# inkcpp_cl pops an empty frame stack and crashes (B21 R2/B29 R5 class).
# Exit branches now fall through their "-" gather to the continuation
# below (next sect divert/weave/meal stitch; no stitch to skip, and no
# affected sect/gather is tunnel-called). _tunnel_lose_choice quota
# guard (lost_count >= n) formerly ->-> on loop-back to loseNN; it now
# diverts to the new loseNN_done gather after the weave (plain deletion
# would re-present choices past quota), and its leave leg falls through
# that gather. p6 locks chunk ->-> count == 0. Legit rules.ink tunnels
# untouched. (The // continuation line after loseNN_done preserves
# sect41 fallthrough-divert distance for pending-window parsers.)
def _tunnel_pack(sid, pairs, leave_label="Take nothing more and leave"):
    out = "// P2: take tunnel coded below (optional record sentence; pack-space gated; leave returns to knot flow)\n"
    out += "- (take%d)\n" % sid
    for var, label in pairs:
        out += ("+ { %s } [Take %s.] **Take %s.** ->\n" % (_pack_cond(var), label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Backpack Item).**\n" % label
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "-\n")
    return out


def _tunnel_loot(sid, pack_pairs, special_pairs, weapons,
                 bow, arrows_n, meals_n, leave_label, note):
    out = "// P2: loot tunnel coded below (%s; take-any sentence with pack/weapon-cap gates inside)\n" % note
    out += "- (take%d)\n" % sid
    for var, label in pack_pairs:
        out += ("+ { %s } [Take %s.] **Take %s.** ->\n" % (_pack_cond(var), label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Backpack Item).**\n" % label
                + "    -> take%d\n" % sid)
    for var, label in special_pairs:
        out += ("+ { %s == 0 } [Take %s.] **Take %s.** ->\n" % (var, label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Special Item).**\n" % label
                + "    -> take%d\n" % sid)
    for tok, label in weapons:
        out += ("+ { weapons ? %s == 0 and b26_weapons_total() < 2 } [Take %s.] **Take %s.** ->\n"
                % (tok, label, label)
                + "    ~ add_weapon(%s)\n" % tok
                + "    **Took %s (Weapon). Weapons: {weapons}.**\n" % label
                + "    -> take%d\n" % sid)
    if bow:
        out += ("+ { b26_has_bow == 0 and b26_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->\n"
                + "    ~ b26_has_bow = 1\n"
                + "    **Took Bow (Weapon).**\n"
                + "    -> take%d\n" % sid)
    if arrows_n:
        flag = "b26_took%d_arrows" % sid
        out += ("+ { %s == 0 } [Take %d %s.] **Take %d %s.** ->\n" % (flag, arrows_n, "Arrow" if arrows_n == 1 else "Arrows", arrows_n, "Arrow" if arrows_n == 1 else "Arrows")
                + "    ~ %s = 1\n" % flag
                + "    { b26_has_quiver == 0:\n"
                + "        ~ b26_has_quiver = 1\n"
                + "        **Took Quiver (Special Item).**\n"
                + "    }\n"
                + "    ~ b26_arrows = b26_arrows + %d\n" % arrows_n
                + "    **Took %d %s. Arrows: {b26_arrows}.**\n" % (arrows_n, "Arrow" if arrows_n == 1 else "Arrows")
                + "    -> take%d\n" % sid)
    if meals_n:
        flag = "b26_took%d_meals" % sid
        out += ("+ { %s == 0 and pack_used() < pack_cap } [Take food for %d Meal(s).] **Take food for %d Meal(s).** ->\n"
                % (flag, meals_n, meals_n)
                + "    ~ %s = 1\n" % flag
                + "    ~ temp mg%d = add_meals_partial(%d)\n" % (sid, meals_n)
                + "    **Gained {mg%d} Meals. Meals: {meals}.**\n" % sid
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "-\n")
    return out


_LOSE_POOL = (("b26_has_tinderbox", "Tinderbox"),
              ("b26_has_vinegar", "Jug of Vinegar"),
              ("b26_has_phosphor_bomb", "Phosphor Bomb"),
              ("b26_has_copper_key", "Copper Key"),
              ("b26_has_rope", "Rope"),
              ("b26_has_flute", "Flute"),
              ("b26_has_bor_brew", "Bottle of Bor Brew"),
              ("b26_has_bag_of_holding", "Drodarin Bag of Holding"))


def _tunnel_lose_choice(sid, n, leave_always, note):
    # Player-choice Backpack erase tunnel (sects41/103 lose-one,
    # sect165 lose-two): loop until n lost or leave chosen.
    # Forced sects41/103 gate the leave leg on pool-empty via
    # b26_has_losable_pack_item(); sect165 wording is conditional
    # ("if you possess any") so its leave leg always shows.
    out = ("// P2: choice erase coded below (%s; player-choice tunnel over the Backpack pool)\n" % note
           + "~ b26_lost_count = 0\n"
           + "- (lose%d)\n" % sid
           + "{ b26_lost_count >= %d:\n" % n
           + "    -> lose%d_done\n" % sid
           + "}\n")
    for var, label in _LOSE_POOL:
        out += ("+ { %s == 1 } [Lose the %s.] **Lose the %s.** ->\n" % (var, label, label)
                + "    ~ %s = 0\n" % var)
        if var == "b26_has_bag_of_holding":
            out += ("    // R3: cap revert only; over-capacity persists until attrition (gains gated) -- no invented excess loss\n" + "    ~ pack_cap = pack_cap - 5\n")
        out += ("    ~ b26_lost_count = b26_lost_count + 1\n"
                + "    **Lost %s (Backpack).**\n" % label
                + "    -> lose%d\n" % sid)
    out += ("+ { b26_laumspur_potions > 0 } [Lose the Potions of Laumspur.] **Lose the Potions of Laumspur.** ->\n"
            + "    ~ b26_laumspur_potions = 0\n"
            + "    ~ b26_lost_count = b26_lost_count + 1\n"
            + "    **Lost Potions of Laumspur (Backpack).**\n"
            + "    -> lose%d\n" % sid)
    out += ("+ { b26_ashexa_doses > 0 } [Lose the Ashexa Potions.] **Lose the Ashexa Potions.** ->\n"
            + "    ~ b26_ashexa_doses = 0\n"
            + "    ~ b26_lost_count = b26_lost_count + 1\n"
            + "    **Lost Ashexa Potions (Backpack).**\n"
            + "    -> lose%d\n" % sid)
    out += ("+ { LIST_COUNT(pack) > 0 } [Lose a Backpack Item.] **Lose a Backpack Item.** ->\n"
            + "    ~ temp gl%d = remove_one_pack_item()\n" % sid
            + "    ~ b26_lost_count = b26_lost_count + 1\n"
            + "    **Lost Backpack Item.**\n"
            + "    -> lose%d\n" % sid)
    out += ("+ { meals > 0 } [Lose a Meal.] **Lose a Meal.** ->\n"
            + "    ~ meals = meals - 1\n"
            + "    ~ b26_lost_count = b26_lost_count + 1\n"
            + "    **Lost Meal (Backpack).**\n"
            + "    -> lose%d\n" % sid)
    if leave_always:
        cond = ""
    else:
        cond = "{ b26_has_losable_pack_item() == 0 } "
    out += ("+ %s[Lose no more items.] **Lose no more items.** ->\n" % cond
            + "- (lose%d_done)\n" % sid
            + "// P2: lose-choice quota met or leave chosen; knot continuation below\n")
    return out


def _lose_last_loud(sid, suf=""):
    return ("~ temp gotl%d%s = b26_lose_last_pack_item()\n" % (sid, suf)
            + "{ gotl%d%s == 1:\n" % (sid, suf)
            + "    {\"\"}**Lost {b26_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ gotl%d%s == 0:\n" % (sid, suf)
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _lose_weapon_loud(sid):
    return ("~ temp gotw%d = b26_lose_one_weapon()\n" % sid
            + "{ gotw%d == 1:\n" % sid
            + "    {\"\"}**Lost {b26_lost_item} (Weapon).**\n"
            + "}\n"
            + "{ gotw%d == 0:\n" % sid
            + "    {\"\"}**No Weapon to lose.**\n"
            + "}\n")


def _tunnel_ashexa(sid, leave_label):
    out = ("// P2: Ashexa pick coded below (enough-for-2-potions sentence; optional pick, 1 pack slot while doses remain)\n"
           + "- (take%d)\n" % sid)
    out += ("+ { b26_ashexa_doses == 0 and pack_used() < pack_cap } [Pick some Ashexa (enough for 2 potions).] **Pick some Ashexa (enough for 2 potions).** ->\n"
            + "    ~ b26_ashexa_doses = 2\n"
            + "    **Picked Ashexa, enough for 2 potions. Ashexa doses: {b26_ashexa_doses}.**\n"
            + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "-\n")
    return out


def _tunnel_warhammer(sid):
    var = "b26_has_andarin_warhammer"
    out = ("// P2: Andarin Warhammer keep coded below (if-you-wish-to-keep record-as-Special sentence; +5 CS alternative Kai Weapon, combat reader P5)\n"
           + "- (take%d)\n" % sid)
    out += ("+ { %s == 0 } [Keep the Andarin Warhammer.] **Keep the Andarin Warhammer.** ->\n" % var
            + "    ~ %s = 1\n" % var
            + "    **Took Andarin Warhammer (Special Item).**\n"
            + "    -> take%d\n" % sid)
    out += ("+ [Leave the Warhammer.] **Leave the Warhammer.** ->\n"
            + "-\n")
    return out


def _tunnel73():
    out = ("// P2: farmhouse finds coded below (discover-items list with NO keep/record sentence in source -- implied-loot ruling p2-loot-implied: optional takes mirroring the sect144 keep tunnel; Vinegar is the sole source for the sect95 gate)\n"
           + "- (take73)\n")
    out += ("+ { b26_took73_meals == 0 and pack_used() < pack_cap } [Take food for 2 Meals.] **Take food for 2 Meals.** ->\n"
            + "    ~ b26_took73_meals = 1\n"
            + "    ~ temp mg73 = add_meals_partial(2)\n"
            + "    **Gained {mg73} Meals. Meals: {meals}.**\n"
            + "    -> take73\n")
    out += ("+ { %s } [Take the Jug of Vinegar.] **Take the Jug of Vinegar.** ->\n" % _pack_cond("b26_has_vinegar")
            + "    ~ b26_has_vinegar = 1\n"
            + "    **Took Jug of Vinegar (Backpack Item).**\n"
            + "    -> take73\n")
    out += ("+ { b26_took73_laumspur == 0 and (b26_laumspur_potions > 0 or pack_used() < pack_cap) } [Take the 2 Potions of Laumspur.] **Take the 2 Potions of Laumspur.** ->\n"
            + "    ~ b26_took73_laumspur = 1\n"
            + "    ~ b26_laumspur_potions = b26_laumspur_potions + 2\n"
            + "    **Took 2 Potions of Laumspur. Laumspur potions: {b26_laumspur_potions} doses.**\n"
            + "    -> take73\n")
    out += ("+ [Leave the rest.] **Leave the rest.** ->\n"
            + "-\n")
    return out


def _tunnel330():
    out = ("// P2: treasure loot coded below (take-and-keep-any sentence; Vest Special worn +2 CS, Bag Backpack +5 capacity per p2-bag ruling, Sunderer Special +5 alternative Kai Weapon)\n"
           + "- (take330)\n")
    out += ("+ { b26_has_korlinium_vest == 0 } [Take the Korlinium Chainmail Vest.] **Take the Korlinium Chainmail Vest.** ->\n"
            + "    ~ b26_has_korlinium_vest = 1\n"
            + "    ~ b26_vest_worn = 1\n"
            + "    **Took Korlinium Chainmail Vest (Special Item, worn).**\n"
            + "    -> take330\n")
    out += ("+ { %s } [Take the Drodarin Bag of Holding.] **Take the Drodarin Bag of Holding.** ->\n" % _pack_cond("b26_has_bag_of_holding")
            + "    ~ b26_has_bag_of_holding = 1\n"
            + "    ~ pack_cap = pack_cap + 5\n"
            + "    **Took Drodarin Bag of Holding (Backpack Item). Backpack capacity increased by 5.**\n"
            + "    -> take330\n")
    out += ("+ { b26_has_sunderer == 0 } [Take Sunderer.] **Take Sunderer.** ->\n"
            + "    ~ b26_has_sunderer = 1\n"
            + "    **Took Sunderer (Special Item).**\n"
            + "    -> take330\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _crystal1():
    return ("// P2: Sun-crystal forced record coded below (record-as-Special sentence; COUNTED against cap 12 with discard-if-max per source print -- not cap-exempt); 1-link consumed here\n"
            + "{ b26_has_sun_crystal == 0:\n"
            + "    ~ temp crystal_ok = 0\n"
            + "    { b26_special_count() < 12:\n"
            + "        ~ crystal_ok = 1\n"
            + "    }\n"
            + "    { b26_special_count() >= 12:\n"
            + "        ~ temp disc1 = b26_lose_one_special()\n"
            + "        { disc1 == 1:\n"
            + "            ~ crystal_ok = 1\n"
            + "            {\"\"}**Discarded {b26_lost_item} (Special Item) in favour of the Sun-crystal.**\n"
            + "        }\n"
            + "        { disc1 == 0:\n"
            + "            {\"\"}**Special Items at maximum: discard another Special Item for the Sun-crystal.**\n"
            + "        }\n"
            + "    }\n"
            + "    { crystal_ok == 1:\n"
            + "        ~ b26_has_sun_crystal = 1\n"
            + "        {\"\"}**Recorded Sun-crystal (Special Item).**\n"
            + "    }\n"
            + "}\n")


def _combat_loss(sid, n):
    return [_hdr(sid, "deterministic wound loss -%d END coded below (lose-%d-ENDURANCE sentence before the combat block; B26 combat-adjacent wound-loss form)" % (n, n)),
            ("regex", r'(?m)^(\*\*[^\n]*COMBAT SKILL[^\n]*\n)',
             "// P2: wound loss -%d END coded below (source lose-%d-ENDURANCE sentence)\n" % (n, n) + _loss(n) + r"\1")]


def _bare_verified(sid):
    return _hdr(sid, "draft silent RNT bands verified partition-exact at census (bare rolls 0-9, no modifiers in source)")


PATCHES = {
    1: [("str", T_ITEM + T_LINK, _crystal1())],
    2: [("str", T_ITEM, _fp("warhammer grab fails in source -- many before you tried and failed; no take/record sentence, actual keeps coded at sects110/341"))],
    3: [("str", T_LINK, "// P2: FP (draft -4 END already coded and kept)\n")],
    6: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
         _rnt_code(6, [("lw_end > 20", 2), (GH, 1)], [(6, 97), (None, 75)], "END>20+2 GH+1"))],
    7: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
         _rnt_code(7, [(GH, 2), (ASSIM, 1)], [(6, 44), (8, 262), (None, 30)], "GH+2 Assim+1"))],
    9: [_bare_verified(9)],
    11: [_hdr(11, "discipline gates coded below (Kai-alchemy+Sun Knight leg ->34 gated / Elementalism leg ->229 gated; yet-to-attain ->338 kept open)"),
         _gate(34, KAICH + " and " + SUN), _gate(229, ELEM)],
    12: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(12, [(ASSIM, 2), (GH, 1)], [(6, 177), (None, 228)], "Assim+2 GH+1"))],
    13: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(13, [], [(4, 239), (7, 317), (None, 291)], "bare"))],
    14: [_bare_verified(14)],
    15: [("str", "~ temp roll = roll_rnt()\n",
          "// P2: RNT END mod coded below (END>=20 -1 silent-RNT modifier prose verified in source; draft bands kept)\n"
          + "~ temp roll = roll_rnt()\n"
          + "{ lw_end >= 20:\n"
          + "    ~ roll = roll - 1\n"
          + "}\n")],
    16: [_hdr(16, "Deliverance gate coded below (possess leg ->54 gated; do-not ->193 kept open)"),
         _gate(54, DELIV)],
    17: [_hdr(17, "Kai-alchemy gate coded below (possess leg ->76 gated; do-not ->180 kept open)"),
         _gate(76, KAICH)],
    19: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(19, [(GH, 2), (ASSIM, 1)], [(6, 44), (8, 262), (None, 30)], "GH+2 Assim+1"))],
    20: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(20, [("lw_end > 24", 2)], [(4, 93), (None, 343)], "END>24+2"))],
    22: [_hdr(22, "wish-to-use gates coded below (Kai-alchemy leg ->335 gated / Magi-magic leg ->72 gated; Bow leg ->256 kept open for P4; neither ->214 kept open)"),
         _gate(335, KAICH), _gate(72, MAGI)],
    23: [("str", T_ITEM, _fp("Tinderbox grip narrative at destination (source states no erase -- retained after use per source-literal ruling p2-noerase)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(23, [(GH, 2)], [(3, 289), (None, 175)], "GH+2"))],
    28: [_bare_verified(28)],
    29: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(29, [(GH, 1), (ASSIM, 2)], [(5, 94), (None, 297)], "GH+1 Assim+2"))],
    30: [_hdr(30, "Grand Pathsmanship gate coded below (possess leg ->223 gated; do-not ->166 kept open)"),
         _gate(223, PATHMAN)],
    32: [_hdr(32, "wish-to-use gates coded below (Bow+Magi-magic+Grand Guardian-or-higher leg ->259 gated full compound / Kai-alchemy leg ->184 gated / Elementalism leg ->278 gated; decline ->45 kept open)"),
         _gate(259, BOWMAGIGUA), _gate(184, KAICH), _gate(278, ELEM)],
    34: [("str", T_LINK, _fp("Brotherhood Spell Strength dest flavour (Kai-alchemy leg from sects11/103; unconditional spell narrative, no txn here)"))],
    35: [("str", T_ITEM, "// P2: Telegnosis gate coded below (possess leg ->157 gated; do-not ->12 kept open)\n"),
         _gate(157, TELE)],
    36: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(36, [(ASSIM, 3), (GH, 2), (KAISCREEN, 1)], [(1, 104), (7, 168), (None, 185)], "Assim+3 GH+2 KaiScreen+1"))],
    37: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: loot take coded below (serviceable Sword + 1 Arrow keep sentence) + GH-exempt meal coded below (unless-Grand-Huntmastery eat-or-lose-3 sentence); 1-link consumed by loot/meal\n"
          + _tunnel_loot(37, (), (), (("Sword", "Sword"),), False, 1, 0, "Take nothing more and leave", "sect37 find sentence (1 Arrow + Sword)")
          + _meal_code(37))],
    38: [_hdr(38, "RNT END mods coded below (END<=20 -1 / END>=30 +1; draft bands verified) + Sun-crystal deflect narrative FP"),
         ("str", T_ITEM, _fp("Sun-crystal hurl/deflect narrative (no erase sentence in source -- retained per p2-noerase)")),
         ("str", "~ temp roll = roll_rnt()\n",
          "// P2: RNT END mods coded below (source END<=20 -1 / END>=30 +1 modifier sentences; draft bands kept)\n"
          + "~ temp roll = roll_rnt()\n"
          + "{ lw_end <= 20:\n"
          + "    ~ roll = roll - 1\n"
          + "}\n"
          + "{ lw_end >= 30:\n"
          + "    ~ roll = roll + 1\n"
          + "}\n")],
    41: [("str", T_ITEM + T_LINK,
          _tunnel_lose_choice(41, 1, False, "arrow-damaged item: erase any 1 Backpack item of your choosing sentence; 1-link consumed here"))],
    42: [_hdr(42, "Grand Nexus gate coded below (possess leg ->182 gated; do-not ->69 kept open)"),
         _gate(182, GN)],
    43: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(43, [(GH, 2), ("lw_end <= 10", -1)], [(4, 8), (None, 226)], "GH+2 END<=10-1"))],
    44: [("str", T_HAND, "// P2: picked-number END loss coded below (lose the number picked, 0 counts as 10)\n"),
         ("str", '**You pick {roll}.**\n',
          '**You pick {roll}.**\n'
          + "~ temp loss44 = roll\n"
          + "{ loss44 == 0:\n"
          + "    ~ loss44 = 10\n"
          + "}\n"
          + _loss(0).replace("lw_end = lw_end - 0", "lw_end = lw_end - loss44").replace("**Lost 0 ENDURANCE.", "**Lost {loss44} ENDURANCE."))],
    48: [("str", T_HAND, "// P2: parity END loss coded below (odd -2 / even -3)\n"),
         ("str", '**You pick {roll}.**\n',
          '**You pick {roll}.**\n' + _parity_loss(2, 3))],
    49: [("str", T_LINK, "// P2: FP (draft -4 END already coded and kept)\n")],
    51: [("str", T_NAV, "// P2: Tinderbox gate coded below (possess leg ->23 gated; do-not ->243 kept open)\n"),
         _gate(23, TINDER)],
    52: [_hdr(52, "wish-to-use gates coded below (Kai-alchemy leg ->61 gated / Magi-magic leg ->188 gated / Elementalism leg ->20 gated; choose-not ->274 kept open)"),
         _gate(61, KAICH), _gate(188, MAGI), _gate(20, ELEM)],
    53: [_hdr(53, "Bronze Disc gate coded below (possess leg ->21 gated; do-not ->281 kept open; portal sub-gate per p1-graph)"),
         _gate(21, DISC)],
    54: [("str", T_LINK, "// P2: FP (draft -2 END already coded and kept; immunity TODO above stays P5-owned)\n")],
    55: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(55, [(GH, 1)], [(4, 92), (None, 122)], "GH+1"))],
    62: [("str", T_LINK, _fp("camouflage escape narrative bridge; single forward exit kept"))],
    63: [_hdr(63, "restore +3 END coded below (korlinium tunnel revitalizing restore-3 sentence; P1 mech_untodoed/nodigit debt emptied) + Kai-alchemy gate coded below (possess leg ->101 gated; do-not ->247 kept open)"),
         ("regex", r"~ end_section_healing\(0\)\n",
          "~ end_section_healing(0)\n// P2: restore +3 END coded below (source restore-3-ENDURANCE sentence)\n" + _restore_code(63, 3)),
         _gate(101, KAICH)],
    65: [("str", T_ITEM, _fp("Agarashi dispatch/shock-wave narrative bridge (no item txn sentence); single forward exit kept"))],
    68: [_hdr(68, "rank gate coded below (Deliverance+Grand Defender-or-higher leg ->138 gated; yet-to-attain ->308 kept open)"),
         _gate(138, DELIV + " and " + DEF)],
    69: [_hdr(69, "rank gate coded below (Elementalism+Grand Master Superior-or-higher leg ->326 gated; yet-to-attain ->235 kept open; draft -3 END already coded)"),
         _gate(326, ELEM + " and " + SUP)],
    70: [("str", T_LINK, "// P2: FP (draft -3 END already coded and kept)\n")],
    71: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(71, [(ASSIM, 2), (GH, 1)], [(4, 334), (None, 251)], "Assim+2 GH+1"))],
    72: [("str", T_LINK, _fp("Gloar power-word dest flavour (Magi-magic leg from sect22; unconditional spell narrative, no txn here)"))],
    73: [("regex", r"~ end_section_healing\(0\)\n",
          "~ end_section_healing(0)\n"
          + "// P2: farmhouse finds coded below (2 Meals gather empties the P1 mech_untodoed/nodigit debt; Candle untracked scenery -- no record sentence/reader)\n"
          + _tunnel73())],
    74: [("str", T_ITEM,
          "// P2: Curing cost -2 END coded below (healing-of-Leomin costs-2-ENDURANCE sentence) + Sun-crystal hurl narrative FP (no erase sentence in source -- retained per p2-noerase; artefact assumed pocketed by unconditional prose, no possession gate coded)\n"
          + _loss(2))],
    75: [("str", T_ITEM, _fp("shield-spell vapour dest flavour (Elementalism leg family; unconditional spell narrative, no txn here)"))],
    77: [("str", T_ITEM + T_LINK,
          "// P2: Ashexa keep coded below (may-keep-some-Ashexa enough-for-2-potions sentence; GD+ route drinks Ashexa alone +5 via b26_drink_ashexa -- no Laumspur needed here); 1-link consumed here\n"
          + _tunnel_ashexa(77, "Keep no Ashexa"))],
    78: [("str", T_LINK, _fp("Kai-surge volley dest flavour (sect289 rank leg; unconditional narrative, no txn here)"))],
    79: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(79, [(GH, 2), (ASSIM, 1)], [(5, 44), (8, 262), (None, 30)], "GH+2 Assim+1"))],
    81: [_bare_verified(81)],
    83: [_hdr(83, "wish-to-use rank gates coded below (Elementalism+Grand Defender-or-higher leg ->276 gated / Assimilance+Grand Guardian-or-higher leg ->155 gated; shared complement ->128 kept open)"),
         _gate(276, ELEM + " and " + DEF), _gate(155, ASSIM + " and " + GUA)],
    84: [("str", T_ITEM, _fp("Phosphor Bomb hurl narrative (source states no erase -- retained after use per p2-noerase; failure/success consumes not coded)"))],
    85: [("str", T_LINK, "// P2: FP (draft -1 END already coded and kept)\n")],
    87: [("str", T_ITEM, _fp("Gloar power-word dest flavour (Magi-magic leg from sect242; unconditional spell narrative, no txn here)"))],
    94: [_hdr(94, "Kai-alchemy gate coded below (possess leg ->76 gated; do-not ->180 kept open; draft -5 END already coded)"),
         _gate(76, KAICH)],
    95: [_hdr(95, "Vinegar gate coded below (possess leg ->187 gated; do-not ->26 kept open)"),
         _gate(187, VINEGAR)],
    97: [("str", T_ITEM, _fp("icy-bolt frostbite narrative bridge (draft -4 END already coded; no item txn)"))],
    98: [("str", T_LINK, "// P2: FP (draft -3 END already coded and kept)\n")],
    99: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(99, [(GH, 2), (ASSIM, 1)], [(1, 44), (3, 262), (None, 30)], "GH+2 Assim+1"))],
    100: [_hdr(100, "wish-to-use gates coded below (Kai-alchemy leg ->96 gated / Elementalism leg ->10 gated / Kai-surge leg ->176 gated; choose-not ->328 kept open)"),
         _gate(96, KAICH), _gate(10, ELEM), _gate(176, KAISURGE)],
    101: [("str", T_LINK, _fp("Spell Sense Evil dest flavour (Kai-alchemy leg from sect63; unconditional spell narrative, no txn here)"))],
    103: [("str", T_ITEM, _tunnel_lose_choice(103, 1, False, "lose-one-item sentence: erase 1 Backpack item of your own choice before the reef legs")),
         _gate(229, ELEM), _gate(34, KAICH + " and " + SUN)],
    105: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(105, [(GH, 2)], [(5, 289), (None, 175)], "GH+2"))],
    106: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(106, [(GH, 2), (ASSIM, 1)], [(6, 44), (8, 262), (None, 30)], "GH+2 Assim+1"))],
    107: [("str", T_LINK, "// P2: FP (draft -1 END already coded and kept)\n")],
    109: [("str", T_ITEM, _fp("princes/runestone narrative staging before combat (no item txn; temp-mods TODO above stays P5-owned)"))],
    110: [("str", T_ITEM + T_LINK,
          "// P2: Andarin Warhammer keep coded below (lift-from-tomb if-you-wish-to-keep record-as-Special sentence); 1-link consumed here\n"
          + _tunnel_warhammer(110))],
    112: [("str", T_ITEM, _fp("steamspider carcass/river cavern narrative (no item txn)")),
         _bare_verified(112)],
    114: [("str", T_LINK, "// P2: FP (draft -2 END already coded and kept)\n")],
    116: [_hdr(116, "wish-to-use gates coded below (Kai-alchemy leg ->303 gated / Magi-magic leg ->269 gated / Elementalism leg ->287 gated; choose-not ->43 kept open)"),
         _gate(303, KAICH), _gate(269, MAGI), _gate(287, ELEM)],
    118: [("str", T_NAV, "// P2: rank gate coded below (Kai-alchemy+Sun Knight leg ->341 gated; Magnara wish leg ->299 kept open for P5 named-trigger coding; do-not-possess-Magnara ->2 kept open)\n"),
          _gate(341, KAICH + " and " + SUN)],
    120: [("str", T_LINK, "// P2: FP (draft -3 END already coded and kept)\n")],
    121: [("str", T_ITEM, _fp("Sun-crystal hit/implosion narrative (no item txn; crystal retained per p2-noerase)")),
         _bare_verified(121)],
    124: [("str", T_LINK, _fp("missile-hit fall narrative bridge (no END amount stated in source); single forward exit kept"))],
    126: [("str", T_ITEM, _fp("shield-spell steam dest flavour (Magi-magic leg family from sect161; unconditional spell narrative, no txn here)"))],
    125: [("str", T_LINK, "// P2: FP (draft -8 END already coded and kept -- survived-if route stays draft-coded for P4 danger census)\n")],
    129: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(129, [(GH, 2), ("lw_end <= 20", -2)], [(3, 333), (7, 296), (None, 124)], "GH+2 END<=20-2"))],
    134: [_hdr(134, "rank gate coded below (Kai-alchemy+Sun Knight leg ->344 gated; yet-to-attain ->117 kept open)"),
         _gate(344, KAICH + " and " + SUN)],
    137: [("str", T_LINK, _fp("reef survival without injury narrative bridge; single forward exit kept"))],
    139: [_hdr(139, "Bronze Disc forced record coded below (slip-into-pocket record-as-Special sentence; need-not-discard if at maximum -- toggle set regardless, still counted); Shovel/Pick in the store untracked (no record sentence)"),
         ("regex", r"~ end_section_healing\(0\)\n",
          "~ end_section_healing(0)\n// P2: Bronze Disc forced record coded below (source record-as-Special sentence with need-not-discard exception)\n" + _forced_special("b26_has_bronze_disc", "Bronze Disc"))],
    141: [("str", T_LINK, _fp("fireball vault-approach narrative bridge; single forward exit kept"))],
    144: [("str", T_ITEM + T_LINK,
           "// P2: loot tunnel coded below (keep-any-of-the-above-items sentence; Copper Key loot-only -- no key gate anywhere, do not invent; Bor Brew bottle untracked here -- fill coded optional at sect217); 1-link consumed here\n"
           + _tunnel_loot(144, (("b26_has_copper_key", "Copper Key"),), (),
                          (("Sword", "Sword"), ("Axe", "Axe"), ("Spear", "Spear"), ("Dagger", "Dagger")),
                          True, 3, 2, "Take nothing more and leave", "sect144 search list"))],
    145: [("str", T_ITEM, "// P2: Animal Mastery gate coded below (possess leg ->169 gated; do-not ->4 kept open)\n"),
          _gate(169, ANIMAL)],
    146: [("str", T_ITEM, _fp("Bow-twice volley before combat: explicit 2-Arrows erase DEFERRED to P4 bow-spend coding (no arrow spend coded at P2 per bow-deferral ruling)"))],
    147: [("str", T_LINK, "// P2: FP (Zaxx/Nexus destination narrative; draft carries no loss here -- immunity TODO above stays P5-owned)\n")],
    151: [("str", T_LINK, "// P2: FP (draft -4 END already coded and kept)\n")],
    153: [_hdr(153, "three-way gates coded below (Assimilance+Grand Guardian-or-higher ->115 gated / Assimilance below that rank ->309 gated / no Assimilance ->347 kept open)"),
         _gate(115, ASSIM + " and " + GUA), _gate(309, ASSIM_LT9)],
    154: [("str", T_ITEM, "// P2: wish-to-use gates coded below (Kai-alchemy leg ->310 gated / Magi-magic leg ->195 gated; Bow leg ->211 kept open for P4; neither ->50 kept open)\n"),
          _gate(310, KAICH), _gate(195, MAGI)],
    155: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(155, [(None, 2)], [(3, 47), (None, 162)], "Assimilance-unconditional+2"))],
    158: [("str", T_ITEM, _fp("crystal runestone key failure narrative (unconditional absence prose -- NOT the Copper Key item, no txn coded)")),
         ("str", T_HAND, "// P2: parity END loss coded below (odd -1 / even -2; no survived-if clause in source, death routing via check_death in loss code)\n"),
         ("str", '**You pick {roll}.**\n',
          '**You pick {roll}.**\n' + _parity_loss(1, 2))],
    159: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(159, [(GH, 2), (ASSIM, 1)], [(3, 44), (6, 262), (None, 30)], "GH+2 Assim+1"))],
    160: [("str", T_LINK, _fp("obelisk cavern narrative bridge; single forward exit kept"))],
    161: [_hdr(161, "wish-to-use gates coded below (Kai-alchemy leg ->339 gated / Magi-magic leg ->233 gated; Bow leg ->102 kept open for P4; choose-not ->29 kept open)"),
         _gate(339, KAICH), _gate(233, MAGI)],
    164: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(164, [(GWBOW, 5)], [(7, 25), (None, 237)], "GWM-with-Bow+5"))],
    165: [("str", T_ITEM + T_LINK,
           "// P2: erases coded below (erase-2-Arrows sentence + erase any 2 Backpack items of your choice if you possess any); 1-link consumed here\n"
           + "~ temp ar165 = b26_arrows\n"
           + "{ ar165 >= 2:\n"
           + "    ~ b26_arrows = b26_arrows - 2\n"
           + "    {\"\"}**Lost 2 Arrows. Arrows: {b26_arrows}.**\n"
           + "}\n"
           + "{ ar165 == 1:\n"
           + "    ~ b26_arrows = 0\n"
           + "    {\"\"}**Lost 1 Arrow. Arrows: {b26_arrows}.**\n"
           + "}\n"
           + _tunnel_lose_choice(165, 2, True, "erase any 2 items of your choice from Backpack Items (if you possess any)"))],
    166: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(166, [(GH, 2)], [(6, 239), (9, 317), (None, 291)], "GH+2; top band 10-or-higher reachable only on modified total (qa mix-skip)"))],
    167: [("str", T_ITEM, _tunnel_loot(167, (("b26_has_tinderbox", "Tinderbox"),), (),
                                      (("Sword", "Sword"), ("Axe", "Axe"), ("Dagger", "Dagger")),
                                      True, 3, 0, "Take nothing more and leave", "sect167 slain-minions search list; NO keep sentence in source -- implied-loot ruling p2-loot-implied"))],
    168: [_hdr(168, "wish-to-use gates coded below (Kai-alchemy leg ->207 gated / Magi-magic leg ->346 gated; choose-not ->127 kept open)"),
         _gate(207, KAICH), _gate(346, MAGI)],
    169: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(169, [(GH, 1)], [(4, 92), (None, 122)], "GH+1"))],
    170: [_hdr(170, "rank gate coded below (Telegnosis+Sun Knight leg ->218 gated; yet-to-attain ->36 kept open)"),
         _gate(218, TELE + " and " + SUN)],
    171: [("str", T_LINK, "// P2: FP (draft -2 END already coded and kept)\n")],
    172: [("str", T_LINK, "// P2: FP (draft -8 END already coded and kept)\n")],
    173: [("str", T_ITEM, _fp("Nexus heat-withstand automatic narrative (no possession gate in source; evade TODO below stays P5-owned)"))],
    174: [("str", T_ITEM, _fp("wasp-fight aftermath/Leomin commendation narrative (no item txn)"))],
    177: [_hdr(177, "Kai-screen gate coded below (possess leg ->32 gated; do-not ->342 kept open)"),
         _gate(32, KAISCREEN)],
    178: [_bare_verified(178)],
    180: [("str", T_ITEM, _fp("rope descent narrative staging (Rope +1 RNT mod coded below; no rope take/erase sentence here)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(180, [(ROPE, 1), (GH, 2)], [(3, 275), (None, 191)], "Rope+1 GH+2"))],
    182: [("str", T_ITEM, "// P2: rank gate coded below (Elementalism+Grand Master Superior-or-higher leg ->326 gated; yet-to-attain ->235 kept open)\n"),
          _gate(326, ELEM + " and " + SUP)],
    184: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_rank(184, 7, [(7, 348), (None, 39)], "+1/rank-above-Grand-Sentinel"))],
    186: [("str", T_ITEM + T_LINK,
           "// P2: positional erase coded below (erase the last Backpack item sentence; deterministic last-held per lose-pool ruling, hybrid pack records no chart order); 1-link consumed here\n"
           + _lose_last_loud(186))],
    187: [("str", T_ITEM, _fp("Vinegar hurl narrative (no erase sentence at sect187; failure-branch erase coded at sect298, success at sect152 retained per p2-noerase)")),
         _bare_verified(187)],
    188: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(188, [("lw_end > 24", 3), (GH, 1)], [(3, 234), (None, 306)], "END>24+3 GH+1"))],
    189: [_hdr(189, "wish-to-use gates coded below (Kai-alchemy leg ->284 gated / Magi-magic leg ->219 gated / Elementalism leg ->6 gated; choose-not ->305 kept open)"),
         _gate(284, KAICH), _gate(219, MAGI), _gate(6, ELEM)],
    190: [("str", T_ITEM,
           "// P2: restore +5 END coded below (Throne halo restore-5-ENDURANCE sentence on entering the chamber)\n"
           + _restore_code(190, 5))],
    192: [("str", T_ITEM, _fp("plasma-ball beast narrative staging (no item txn; GWM-with-Kai-type RNT mod coded below)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(192, [(GWKAI, 3)], [(5, 125), (None, 311)], "GWM-with-Kai-type+3"))],
    193: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(193, [("lw_end >= 25", 1), ("lw_end <= 10", -2)], [(4, 249), (None, 48)], "END>=25+1 END<=10-2"))],
    194: [_hdr(194, "rank gate coded below (Bardsmanship+Sun Knight leg ->295 gated; yet-to-attain ->83 kept open)"),
         _gate(295, BARD + " and " + SUN)],
    197: [("str", T_LINK, _fp("audience narrative bridge (bloodstone on the King's chain is scenery here -- your Bloodstone is given/recorded at sect323); single forward exit kept; readability split below"))],
    199: [("str", T_LINK, "// P2: FP (draft -4 END already coded and kept -- survived-if route stays draft-coded for P4 danger census)\n")],
    201: [("str", T_ITEM, _fp("wasp swarm/pathsmanship dest narrative (automatic discipline prose, no txn)"))],
    202: [("str", T_ITEM, _fp("Boradon deck-view narrative bridge (no item txn)"))],
    204: [_hdr(204, "Grand Nexus gate coded below (possess leg ->147 gated; do-not ->16 kept open)"),
         _gate(147, GN)],
    206: [("str", T_ITEM, "// P2: Ashexa pick coded below (wish-to-pick enough-for-2-potions sentence; with-Laumspur +5-in-addition route via b26_drink_ashexa_with_laumspur) + pure-rank gate coded below (Grand Defender-or-higher ->77 gated; yet-to-attain ->221 kept open; gate is rank-only, Herbmastery gate sits at predecessor sect290)\n"
           + _tunnel_ashexa(206, "Pick no Ashexa")),
         _gate(77, DEF)],
    209: [("str", T_ITEM, "// P2: wish-to-use gates coded below (Kai-screen leg ->224 gated / Bardsmanship leg ->133 gated; shared complement ->46 kept open)\n"),
          _gate(224, KAISCREEN), _gate(133, BARD)],
    211: [("str", T_LINK, _fp("Bow shot dest narrative (Arrow spend DEFERRED to P4 bow coding; single forward exit kept)"))],
    212: [_hdr(212, "wish-to-use gates coded below (Kai-alchemy leg ->7 gated / Magi-magic leg ->106 gated; Bow leg ->19 kept open for P4; neither ->325 kept open)"),
         _gate(7, KAICH), _gate(106, MAGI)],
    214: [("str", T_LINK, _fp("marksman narrative bridge (no player txn); single forward exit kept"))],
    217: [("str", T_ITEM, "// P2: Bor Brew fill coded below (fill-an-empty-bottle optional take sentence, = 1 Backpack Item; no END effect stated)\n" + _tunnel_pack(217, (("b26_has_bor_brew", "Bottle of Bor Brew"),), "Leave the Bor Brew")),
         ("str", T_LINK, "// P2: FP (1-link consumed by the Bor Brew take above; single forward exit kept)\n")],
    219: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(219, [("lw_end > 20", 3), (GH, 1)], [(4, 151), (None, 126)], "END>20+3 GH+1"))],
    221: [("str", T_ITEM, "// P2: rank gate coded below (Grand Nexus+Sun Knight leg ->327 gated; yet-to-attain ->241 kept open)\n"),
          _gate(327, GN + " and " + SUN)],
    222: [_hdr(222, "wish-to-use gate coded below (Kai-alchemy leg ->215 gated; Bow leg ->146 kept open for P4; neither ->108 kept open)"),
         _gate(215, KAICH)],
    223: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(223, [(GH, 2), ("lw_end <= 16", -2)], [(4, 13), (None, 141)], "GH+2 END<=16-2"))],
    227: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(227, [(GH, 4)], [(5, 59), (None, 288)], "GH+4"))],
    228: [_hdr(228, "wish-to-use gates coded below (Bow+Magi-magic+Grand Guardian-or-higher leg ->164 gated full compound / Kai-alchemy leg ->268 gated / Elementalism leg ->81 gated; decline ->293 kept open)"),
         _gate(164, BOWMAGIGUA), _gate(268, KAICH), _gate(81, ELEM)],
    229: [("str", T_LINK, _fp("Elementalism reef-steer dest flavour (sects11/103 leg; unconditional spell narrative, no txn here)"))],
    230: [_hdr(230, "Kai-alchemy gate coded below (possess leg ->64 gated; do-not ->257 kept open)"),
         _gate(64, KAICH)],
    232: [("str", T_LINK, _fp("implosion-collapse narrative bridge; single forward exit kept"))],
    233: [("str", T_ITEM, _fp("Invisible Fist dest flavour (Magi-magic leg from sect161; unconditional spell narrative, no txn here)"))],
    235: [("str", T_ITEM + T_LINK,
           "// P2: positional erases coded below (erase last two Backpack items + erase one Weapon + erase any Arrows sentences; Backpack slots deterministic last-held x2 and Weapon first-held -- hybrid pack records no chart order / source names no Weapon); 1-link consumed here\n"
           + _lose_last_loud(235, "a") + _lose_last_loud(235, "b") + _lose_weapon_loud(235)
           + "~ temp ar235 = b26_arrows\n"
           + "~ b26_arrows = 0\n"
           + "{ ar235 > 0:\n"
           + "    {\"\"}**Lost {ar235} Arrows. Arrows: 0.**\n"
           + "}\n")],
    238: [("str", T_ITEM + T_LINK,
           "// P2: armoury loot tunnel coded below (take-whatever-you-wish sentence; Quiver counts as Special when taken in addition -- coded as counted Special toggle); 1-link consumed here\n"
           + _tunnel_loot(238, (), (("b26_has_quiver", "Quiver"),),
                          (("Warhammer", "Warhammer"), ("Quarterstaff", "Quarterstaff"), ("Spear", "Spear"), ("Axe", "Axe")),
                          True, 6, 0, "Take nothing more and leave", "sect238 regimental armoury list"))],
    239: [("str", T_LINK, "// P2: FP (draft -8 END already coded and kept -- survived-if route stays draft-coded for P4 danger census)\n")],
    240: [("str", T_ITEM, _fp("Rimoah counsel narrative bridge (no item txn)"))],
    242: [("str", T_ITEM, "// P2: wish-to-use gates coded below (Kai-alchemy leg ->264 gated / Magi-magic leg ->87 gated; choose-not ->158 kept open)\n"),
          _gate(264, KAICH), _gate(87, MAGI)],
    243: [("str", T_NAV, "// P2: rank gate coded below (Bow+Magi-magic+Grand Guardian-or-higher leg ->337 gated full compound; yet-to-attain ->105 kept open)\n"),
          _gate(337, BOWMAGIGUA)],
    247: [_hdr(247, "Grand Pathsmanship gate coded below (possess leg ->140 gated; do-not ->14 kept open)"),
         _gate(140, PATHMAN)],
    250: [_hdr(250, "wish-to-use gates coded below (Phosphor Bomb leg ->84 gated / Assimilance+Grand Guardian-or-higher leg ->216 gated; complement ->28 kept open)"),
         _gate(84, PHOS), _gate(216, ASSIM + " and " + GUA)],
    251: [_hdr(251, "wish-to-use gates coded below (Bow+Magi-magic+Grand Guardian-or-higher leg ->164 gated full compound / Kai-alchemy leg ->268 gated / Elementalism leg ->81 gated; decline ->293 kept open)"),
         _gate(164, BOWMAGIGUA), _gate(268, KAICH), _gate(81, ELEM)],
    252: [("str", T_LINK, "// P2: FP (draft -3 END already coded and kept)\n")],
    253: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(253, [(ASSIM, 3)], [(5, 267), (None, 313)], "Assim+3"))],
    255: [("str", T_LINK, _fp("detangle/spring-to-feet narrative bridge; single forward exit kept"))],
    256: [("str", T_LINK, _fp("Bow shot dest narrative (Arrow spend DEFERRED to P4 bow coding; single forward exit kept)"))],
    258: [("str", T_ITEM, "// P2: rank gate coded below (Grand Pathsmanship+Sun Knight leg ->201 gated; yet-to-attain ->33 kept open)\n"),
          _gate(201, PATHMAN + " and " + SUN)],
    259: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(259, [(GWBOW, 5)], [(6, 119), (None, 18)], "GWM-with-Bow+5"))],
    260: [_hdr(260, "Bronze Disc gate coded below (possess leg ->21 gated; do-not ->90 kept open; portal sub-gate per p1-graph)"),
         _gate(21, DISC)],
    261: [_bare_verified(261)],
    262: [("str", T_HAND, "// P2: parity END loss coded below (even -2 / odd -4)\n"),
         ("str", '**You pick {roll}.**\n',
          '**You pick {roll}.**\n' + _parity_loss(4, 2))],
    263: [("str", T_ITEM, _fp("Nexus thaw automatic narrative dest (no possession gate in source, no END amount stated, no txn here)"))],
    264: [("str", T_ITEM, _fp("Brotherhood Spell Strength dest flavour (Kai-alchemy leg from sect242; unconditional spell narrative, no txn here)"))],
    265: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(265, [("b26_has_gm(Elementalism) == 1 or b26_has_gm(GrandHuntmastery) == 1", 1)],
                     [(2, 329), (6, 172), (None, 49)], "Elementalism-or-GH+1 (single +1 if either possessed)"))],
    266: [_hdr(266, "Animal Mastery gate coded below (possess leg ->169 gated; do-not ->4 kept open)"),
         _gate(169, ANIMAL)],
    267: [_hdr(267, "rank gate coded below (Kai-screen+Grand Guardian-or-higher leg ->5 gated; yet-to-attain ->179 kept open)"),
         _gate(5, KAISCREEN + " and " + GUA)],
    268: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_rank(268, 7, [(8, 196), (None, 142)], "+1/rank-above-Grand-Sentinel"))],
    269: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(269, [("lw_end > 25", 3), (GH, 1)], [(2, 31), (None, 143)], "END>25+3 GH+1"))],
    270: [_hdr(270, "Telegnosis gate coded below (possess leg ->53 gated; do-not ->260 kept open; bronze portal sub-gate)"),
         _gate(53, TELE)],
    272: [("str", T_ITEM, _fp("Rimoah warning/unstable-lair narrative staging (no item txn)")),
         _bare_verified(272)],
    273: [_hdr(273, "wish-to-use gates coded below (Kai-alchemy leg ->203 gated / Magi-magic leg ->148 gated; Bow leg ->304 kept open for P4; neither ->192 kept open)"),
         _gate(203, KAICH), _gate(148, MAGI)],
    274: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(274, [(GH, 2), ("lw_end <= 16", -1)], [(5, 89), (None, 156)], "GH+2 END<=16-1"))],
    276: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(276, [(ASSIM, 2)], [(6, 47), (None, 248)], "Assim+2"))],
    277: [_hdr(277, "rank gate coded below (Assimilance+Grand Master Superior-or-higher leg ->66 gated; yet-to-attain ->163 kept open)"),
         _gate(66, ASSIM + " and " + SUP)],
    278: [_bare_verified(278)],
    279: [("str", T_LINK, _fp("crawl-out-of-fire narrative bridge; single forward exit kept"))],
    280: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(280, [(GH, 2), ("lw_end <= 20", -2)], [(3, 333), (7, 296), (None, 124)], "GH+2 END<=20-2"))],
    283: [("str", T_GOLD, _fp("tomb-lid scenery (gold keyword is golden tomb dressing; B26 census: zero sect gold amounts anywhere, no pouch txn)"))],
    284: [("str", T_ITEM, _fp("Counterspell dest flavour (Kai-alchemy leg from sect189; unconditional spell narrative, no txn here)"))],
    285: [_bare_verified(285)],
    287: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(287, [("lw_end > 25", 2)], [(3, 183), (None, 57)], "END>25+2"))],
    289: [_hdr(289, "rank gate coded below (Kai-surge+Grand Guardian-or-higher leg ->78 gated; yet-to-attain ->316 kept open)"),
         _gate(78, KAISURGE + " and " + GUA)],
    290: [("str", T_MEAL, "// P2: GH-exempt meal coded below (unless-Grand-Huntmastery eat-or-lose-3 sentence, before the Herbmastery choice)\n" + _meal_code(290)),
         _gate(206, HERB)],
    291: [("str", T_LINK, _fp("missed-salvo crawl narrative bridge; single forward exit kept"))],
    295: [_hdr(295, "musical instrument gate coded below (possess leg ->145 gated on the Flute toggle -- equipmnt kit instrument; do-not ->15 kept open)"),
         _gate(145, FLUTE)],
    296: [("str", T_LINK, "// P2: FP (draft -1 END already coded and kept)\n")],
    297: [_hdr(297, "Kai-alchemy gate coded below (possess leg ->76 gated; do-not ->180 kept open)"),
         _gate(76, KAICH)],
    298: [("str", T_ITEM,
           "// P2: Vinegar erase coded below (failure-branch erase-this-item sentence as the jug splashes into the river; success branch sect152 states no erase)\n"
           + "~ temp er298 = b26_has_vinegar\n"
           + "~ b26_has_vinegar = 0\n"
           + "{ er298 == 1:\n"
           + "    {\"\"}**Lost Jug of Vinegar (Backpack).**\n"
           + "}\n")],
    300: [_bare_verified(300)],
    301: [_bare_verified(301)],
    305: [("str", T_LINK, "// P2: FP (draft -4 END already coded and kept)\n")],
    309: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(309, [(GH, 2)], [(3, 186), (None, 62)], "GH+2"))],
    310: [_bare_verified(310)],
    311: [_hdr(311, "Grand Pathsmanship gate coded below (possess leg ->223 gated; do-not ->166 kept open; draft -2 END already coded)"),
         _gate(223, PATHMAN)],
    312: [("str", T_ITEM, _fp("wrong-combination trap narrative (portal already resolved at sect281; no item txn)"))],
    314: [("str", T_ITEM, _fp("Nexus thaw automatic narrative dest (no possession gate in source, no txn here)"))],
    315: [("str", T_MEAL + T_LINK,
           "// P2: restore +5 END coded below (Throne healing rays sentence, prose order first) + GH-exempt meal coded below (unless-Grand-Huntmastery sentence follows); 1-link consumed by restore/meal\n"
           + _restore_code(315, 5) + _meal_code(315))],
    317: [("str", T_LINK, "// P2: FP (draft -3 END already coded and kept)\n")],
    318: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(318, [(GH, 2)], [(3, 286), (7, 120), (None, 85)], "GH+2"))],
    319: [_hdr(319, "rank gate coded below (Deliverance+Grand Defender-or-higher leg ->138 gated; yet-to-attain ->308 kept open)"),
         _gate(138, DELIV + " and " + DEF)],
    320: [("str", T_ITEM, _fp("shield hiding narrative bridge (no item txn)"))],
    322: [("str", T_ITEM, _fp("Sun-crystal hurl/implosion narrative (no erase sentence in source -- retained per p2-noerase)")),
         _bare_verified(322)],
    323: [("str", T_ITEM,
           "// P2: Bloodstone forced record coded below (King gives you the Andarin Bloodstone, record-as-Special-on-chain sentence; need-not-discard if at maximum -- toggle set regardless, still counted)\n"
           + _forced_special("b26_has_bloodstone", "Andarin Bloodstone"))],
    325: [("str", T_ITEM, _fp("plasma-ball beast narrative staging (no item txn; RNT bands coded below)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(325, [(GH, 2), (ASSIM, 1)], [(4, 44), (7, 262), (None, 30)], "GH+2 Assim+1"))],
    326: [("str", T_ITEM, _fp("Elementalism douse-flames dest flavour (sects69/182 rank legs; unconditional spell narrative, no txn here)"))],
    330: [("str", T_ITEM + T_LINK,
           "// P2: treasure takes coded below (take-and-keep-any sentence; see _tunnel330 classification ruling p2-bag); 1-link consumed here\n"
           + _tunnel330())],
    331: [("str", T_ITEM, _fp("Sun-crystal deflect narrative (no erase sentence in source -- retained per p2-noerase)")),
         _bare_verified(331)],
    332: [("str", T_MEAL + T_ITEM + T_LINK,
           "// P2: loot take coded below (serviceable Sword + 1 Arrow keep sentence) + GH-exempt meal coded below (unless-Grand-Huntmastery eat-or-lose-3 sentence); 1-link consumed by loot/meal\n"
           + _tunnel_loot(332, (), (), (("Sword", "Sword"),), False, 1, 0, "Take nothing more and leave", "sect332 find sentence (1 Arrow + Sword)")
           + _meal_code(332))],
    333: [("str", T_LINK, "// P2: FP (draft -3 END already coded and kept)\n")],
    334: [_hdr(334, "Kai-screen gate coded below (possess leg ->32 gated; do-not ->342 kept open)"),
         _gate(32, KAISCREEN)],
    335: [("str", T_LINK, _fp("Lightning Hand dest flavour (Kai-alchemy leg from sect22; unconditional spell narrative, no txn here)"))],
    336: [_hdr(336, "Grand Pathsmanship gate coded below (possess leg ->223 gated; do-not ->166 kept open)"),
         _gate(223, PATHMAN)],
    337: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(337, [(GH, 2)], [(4, 289), (None, 175)], "GH+2"))],
    338: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(338, [("lw_end >= 25", 1), ("lw_end <= 12", -2)],
                     [(3, 199), (7, 171), (None, 137)], "END>=25+1 END<=12-2"))],
    339: [("str", T_ITEM, _fp("Lightning Hand dest flavour (Kai-alchemy leg from sect161; unconditional spell narrative, no txn here)"))],
    341: [("str", T_ITEM + T_LINK,
           "// P2: Andarin Warhammer keep coded below (take-hold-of-warhammer if-you-wish-to-keep record-as-Special sentence); 1-link consumed here\n"
           + _tunnel_warhammer(341))],
    344: [_hdr(344, "Grand Nexus gate coded below (possess leg ->227 gated; do-not ->173 kept open)"),
         _gate(227, GN)],
    345: [("str", T_ITEM, "// P2: Phosphor Bomb take coded below (wish-to-keep record-as-Backpack-Item sentence)\n" + _tunnel_pack(345, (("b26_has_phosphor_bomb", "Phosphor Bomb"),), "Leave the Phosphor Bomb"))],
    347: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(347, [(GH, 2)], [(6, 186), (None, 62)], "GH+2"))],
    349: [("str", T_LINK, _fp("healing-skills staunch-blood flavour (no numeric END effect stated -- no amount invented); single forward exit kept"))],
    350: [("str", T_ITEM,
           "// P2: Bloodstone erase coded below (return-the-Bloodstone erase-from-chart sentence)\n"
           + "{ b26_has_bloodstone == 1:\n"
           + "    ~ b26_has_bloodstone = 0\n"
           + "    {\"\"}**Returned the Andarin Bloodstone. Erased Andarin Bloodstone (Special Item).**\n"
           + "}\n")],
}

# Combat-adjacent deterministic wound losses: prose lose-N sentence
# precedes the combat block but draft left it uncoded (combat knots).
for _sid, _n in ((8, 3), (24, 3), (25, 3), (31, 2), (89, 4), (91, 1),
                 (93, 3), (111, 3), (183, 2), (196, 3), (234, 4),
                 (293, 4), (342, 3)):
    PATCHES[_sid] = _combat_loss(_sid, _n)


def split_pass(errors):
    """Split long sects into pages (cut block per sid, B25 P2 pattern)."""
    targets = {1: (4,), 109: (3,), 197: (6,)}
    patched, skipped = [], []

    def is_code(stripped):
        if not stripped:
            return True
        return stripped.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "==="))

    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, cuts in targets.items():
            if sid not in knots:
                continue
            knot = knots[sid]
            if SPLIT_MARKER in knot:
                skipped.append(sid)
                continue
            lines = knot.splitlines(keepends=True)
            heal_idx = None
            for i, ln in enumerate(lines):
                if ln.strip() == "~ end_section_healing(0)":
                    heal_idx = i
                    break
            anchor_before = False
            if heal_idx is None:
                # R3: sect109 is a combat knot (healing(1) post-combat);
                # anchor on its first IMAGE line (prose before it).
                for i, ln in enumerate(lines):
                    if ln.strip().startswith("# IMAGE"):
                        heal_idx = i - 1
                        anchor_before = True
                        break
            if heal_idx is None:
                errors.append(f"sect{sid} missing healing anchor for split")
                continue
            prose_idxs = []
            # R3: IMAGE fallback cuts among prose BEFORE the anchor.
            _rng = range(0, heal_idx + 1) if anchor_before else range(heal_idx + 1, len(lines))
            for i in _rng:
                if not is_code(lines[i].strip()):
                    prose_idxs.append(i)
            if len(prose_idxs) < max(cuts):
                errors.append(f"sect{sid} missing prose for split (want {max(cuts)})")
                continue
            for n, cut in enumerate(sorted(cuts, reverse=True)):
                cont = f"cont{sid}{n}"
                insert = (f"{SPLIT_MARKER} (Continue paging, 0 sect diverts)\n"
                          f"+ [Continue.] **Continue.**<br> -> {cont}\n"
                          f"- ({cont})\n")
                lines.insert(prose_idxs[cut - 1] + 1, insert)
            knots[sid] = "".join(lines)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    return patched, skipped


# R1 review (Dec 11): choice-label honesty sweep (B25 R1/R2/R3 method
# adapted to B26 conditions/labels).
#  (a) gated "[Use it.]" / generic-ability legs -> named after their
#      gate condition (numeric "(n)" suffixes dropped once named);
#  (b) bare complements ([Do not.] / [Choose not to ...] / [Nor ...])
#      renamed from the preceding sibling labels in the same block;
#  (c) "[Do not possess ...]" complements -> "Do not use <stem>."
#      (possess-but-decline also lands on these legs, so a flat
#      non-possession claim would be false when the gate is held);
#  (d) pronoun combat pair at evade-deferred sects: the creature is
#      unnamed in-game (dest sects212/273 are discipline-choice
#      knots with no combat() name), so "the creature" replaces
#      "this creature" / "it".
# Ungated bow wish legs ([Use it.] at FIRE_SOURCE sects22/154/161/
# 212/222/273) are NOT touched here: P4 gates them to [Fire your
# Bow.]. In sibling blocks their stem resolves to "your Bow".
R1_USE_MAP = (("b26_has_gm(KaiAlchemy) == 1", "Kai-alchemy"),
              ("b26_has_gm(MagiMagic) == 1", "Magi-magic"),
              ("b26_has_gm(Elementalism) == 1", "Elementalism"),
              ("b26_has_gm(Assimilance) == 1", "Assimilance"),
              ("b26_has_gm(KaiSurge) == 1", "Kai-surge"),
              ("b26_has_gm(KaiScreen) == 1", "Kai-screen"),
              ("b26_has_gm(Bardsmanship) == 1", "Bardsmanship"),
              ('b26_kai_weapon == "Magnara"', "your Kai Weapon Magnara"),
              ("b26_has_phosphor_bomb == 1", "the Phosphor Bomb"))
R1_USE_RE = re.compile(r"^\+\s*\{([^}]*)\}\s*\[(?:Use it(?: \(\d+\))?|Use your ability|Use this ability(?: \(\d+\))?|Use your Discipline)\.")
R1_POSSESS_RE = re.compile(r"^\+\s*\[Do not possess ([^\]]+)\.\]")
R1_GENERIC_LABELS = {"Do not.", "Choose not to.", "Choose not to use it.",
                     "Choose not to use them.",
                     "Choose not to use any of them.",
                     "Choose not to use either of them.",
                     "Nor either of these skills, or if you choose not to use any of them.",
                     "Nor either of these skills, or if you choose not to use them.",
                     "Nor this Grand Master Discipline, or if you choose not to use either."}
R1_ATTACK_SECTS = {59, 86, 173, 245, 257, 288}
R1_EVADE_SECTS = {59, 173, 245, 288}


def _r1_stem(label):
    s = label.rstrip(".")
    for pre in ("The Discipline of ", "Use ", "Fire "):
        if s.startswith(pre):
            s = s[len(pre):]
            break
    if re.fullmatch(r"it( \(\d+\))?", s):
        return "your Bow"
    if s.startswith(("A ", "An ", "The ")):
        art, rest = s.split(" ", 1)
        s = art.lower() + " " + rest
    return s


def _r1_generic_new(sid, block, errors, oldlab):
    """Derive an honest complement label from sibling block labels."""
    if not block:
        errors.append(f"sect{sid} R1 rename: generic complement {oldlab!r} without sibling block")
        return None
    if len(block) == 1:
        sib = block[0]
        if sib.split(" ", 1)[0] in ("Attempt", "Search", "Accept", "Try"):
            stem = sib.rstrip(".")
            return "Do not " + stem[0].lower() + stem[1:] + "."
        return "Choose not to use %s." % _r1_stem(sib)
    if any(b.split(" ", 1)[0] in ("Attempt", "Search", "Accept", "Try")
           for b in block):
        errors.append(f"sect{sid} R1 rename: action sibling in multi-block for {oldlab!r}")
        return None
    return "Choose not to use %s." % " or ".join(_r1_stem(b) for b in block)



# R2 explicit sect-scoped renames (audit C verified in built ink): ungated
# "Yet to attain..." complements x18 -> sibling-derived "Do not use..."
# (sect153 gated variant kept: true for its choosers); compound-leg
# fragments at sects32/228/251/243 named from their gates; sect83
# "(2)" survivor; sect194 garbled possess fragment. Sect206 complement
# derives from dest sect77 gather tunnel (not drink).
R2_YET_REQ = "Yet to attain the required level of Kai Mastery."
R2_YET_THIS = "Yet to attain this level of Kai Mastery."
# R3 note: enrich_p4 COMPOUND_OLD matches the post-rename labels
# for sects32/228/251 below -- p4 is a downstream consumer of these
# wordings; renaming here must keep the p4 ops in sync (fail-loud).
R2_LABELS = {
    11: {R2_YET_REQ: "Do not use Elementalism or Kai-alchemy."},
    103: {R2_YET_REQ: "Do not use Elementalism or Kai-alchemy."},
    83: {R2_YET_REQ: "Do not use Elementalism or Assimilance.",
         "Use this ability (2).": "Use Assimilance."},
    194: {R2_YET_THIS: "Do not use Bardsmanship.",
          "If your possess Bardsmanship and have attained the Kai rank of Sun Knight.":
              "Bardsmanship and have attained the Kai rank of Sun Knight."},
    250: {R2_YET_REQ: "Do not use the Phosphor Bomb or Assimilance."},
    68: {R2_YET_THIS: "Do not use Deliverance."},
    319: {R2_YET_THIS: "Do not use Deliverance."},
    69: {R2_YET_THIS: "Do not use Elementalism."},
    182: {R2_YET_THIS: "Do not use Elementalism."},
    134: {R2_YET_THIS: "Do not use Kai-alchemy."},
    170: {R2_YET_THIS: "Do not use Telegnosis."},
    221: {R2_YET_THIS: "Do not use Grand Nexus."},
    258: {R2_YET_THIS: "Do not use Grand Pathsmanship."},
    267: {R2_YET_THIS: "Do not use Kai-screen."},
    277: {R2_YET_THIS: "Do not use Assimilance."},
    289: {R2_YET_THIS: "Do not use Kai-surge."},
    206: {R2_YET_THIS: "Do not go on to gather Ashexa."},
    243: {"Yet to attain this level of Kai Grand Mastery.":
              "Do not use Magi-magic with your Bow.",
          "And have reached the rank of Kai Grand Guardian or higher.":
              "Use Magi-magic with your Bow as a Kai Grand Guardian or higher."},
    32: {"And have reached the rank of Kai Grand Guardian (or higher).":
             "Fire your Bow with Magi-magic as a Kai Grand Guardian or higher.",
         "Decide not to use any of them.":
             "Choose not to use your Bow or Kai-alchemy or Elementalism."},
    228: {"And have reached the rank of Kai Grand Guardian (or higher).":
              "Fire your Bow with Magi-magic as a Kai Grand Guardian or higher.",
          "Decide not to use any of them.":
              "Choose not to use your Bow or Kai-alchemy or Elementalism."},
    251: {"And have reached the rank of Kai Grand Guardian (or higher).":
              "Fire your Bow with Magi-magic as a Kai Grand Guardian or higher.",
          "Decide not to use any of them.":
              "Choose not to use your Bow or Kai-alchemy or Elementalism."},
}

def _r1_rename_pass(errors):
    """Rename draft choice labels per R1+R2 sweep classes (idempotent)."""
    patched = []
    _r2_found = set()
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, knot in knots.items():
            lines = knot.splitlines(keepends=True)
            changed = False
            block = []
            for i, ln in enumerate(lines):
                if not ln.startswith("+ "):
                    if ln.strip() == "" or (not ln[0].isspace()
                                            and not ln.startswith("//")):
                        block = []
                    continue
                gm = re.search(r"\[([^\]]*)\]", ln)
                lab = gm.group(1) if gm else None
                simple = (lab is not None and re.search(
                    r"-> sect\d+\s*$", ln.strip()) is not None)
                if lab is not None and sid in R2_LABELS and lab in R2_LABELS[sid]:
                    newlab = R2_LABELS[sid][lab]
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R2 rename: label too long: {newlab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab).replace(
                        "**%s**" % lab, "**%s**" % newlab)
                    changed = True
                    _r2_found.add((sid, lab))
                    if simple:
                        block.append(newlab)
                    continue
                mu = R1_USE_RE.match(ln)
                if mu:
                    cond = mu.group(1)
                    name = None
                    for frag, nm in R1_USE_MAP:
                        if frag in cond:
                            name = nm
                            break
                    if name is None:
                        errors.append(f"sect{sid} R1 rename: unmapped Use-it cond {cond!r}")
                        continue
                    newlab = "Use %s." % name
                    lines[i] = re.sub(r"\[(?:Use it(?: \(\d+\))?|Use your ability|Use this ability(?: \(\d+\))?|Use your Discipline)\.\]",
                                      "[%s]" % newlab, ln)
                    lines[i] = re.sub(r"\*\*(?:Use it(?: \(\d+\))?|Use your ability|Use this ability(?: \(\d+\))?|Use your Discipline)\.\*\*",
                                      "**%s**" % newlab, lines[i])
                    changed = True
                    if simple:
                        block.append(newlab)
                    continue
                pm = R1_POSSESS_RE.match(ln)
                if pm:
                    obj = pm.group(1)
                    if obj.startswith("this "):
                        if not block:
                            errors.append(f"sect{sid} R1 rename: possess complement {obj!r} without sibling block")
                            continue
                        newlab = "Do not use %s." % _r1_stem(block[-1])
                    else:
                        newlab = "Do not use %s." % obj
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: possess label too long ({len(newlab)}): {newlab!r}")
                        continue
                    lines[i] = ln.replace("Do not possess %s." % obj, newlab)
                    changed = True
                    continue
                if lab in R1_GENERIC_LABELS:
                    newlab = _r1_generic_new(sid, block, errors, lab)
                    if newlab is None:
                        continue
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: derived label too long: {newlab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab).replace(
                        "**%s**" % lab, "**%s**" % newlab)
                    changed = True
                    continue
                if sid in R1_ATTACK_SECTS and lab == "Attack this creature.":
                    lines[i] = ln.replace("Attack this creature.",
                                          "Attack the creature.")
                    changed = True
                    if simple:
                        block.append("Attack the creature.")
                    continue
                if sid in R1_EVADE_SECTS and lab == "Attempt to evade it.":
                    lines[i] = ln.replace("Attempt to evade it.",
                                          "Attempt to evade the creature.")
                    changed = True
                    if simple:
                        block.append("Attempt to evade the creature.")
                    continue
                if simple:
                    block.append(lab)
                else:
                    block = []
            if sid in R2_LABELS:
                _ktext = "".join(lines)
                for _old, _new in R2_LABELS[sid].items():
                    if _old not in _ktext and _new not in _ktext:
                        errors.append(f"sect{sid} R2 rename: neither old nor new label present ({_old!r})")
            if changed:
                knots[sid] = "".join(lines)
                patched.append(sid)
                dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    return patched


def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 26 first (then enrich_p1)")
    if res is None:
        return 1
    patched, skipped = res
    report_missing(patches, set(patched) | set(skipped), errors)
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    _rn = _r1_rename_pass(errors)
    print(f"p2-r1rename: patched={sorted(_rn)}")
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in ((1, "b26_has_sun_crystal = 1"),
                        (1, "b26_lose_one_special()"),
                        (139, "b26_has_bronze_disc = 1"),
                        (51, "b26_has_tinderbox == 1"),
                        (53, "b26_has_bronze_disc == 1"),
                        (260, "b26_has_bronze_disc == 1"),
                        (95, "b26_has_vinegar == 1"),
                        (250, "b26_has_phosphor_bomb == 1"),
                        (298, "b26_has_vinegar = 0"),
                        (350, "b26_has_bloodstone = 0"),
                        (323, "b26_has_bloodstone = 1"),
                        (330, "b26_has_bag_of_holding = 1"),
                        (330, "pack_cap = pack_cap + 5"),
                        (330, "b26_vest_worn = 1"),
                        (11, "b26_is_sun_knight()"),
                        (68, "b26_is_defender()"),
                        (83, "b26_is_guardian()"),
                        (206, "b26_is_defender()"),
                        (153, "b26_rank_level < 9"),
                        (270, "b26_has_gm(Telegnosis) == 1"),
                        (32, ("b26_has_bow == 1", "b26_bow_held() == 1")),  # dual-stage: P4 tightens the sect32 compound to strict bow terms
                        (37, "b26_require_meal()"),
                        (290, "b26_require_meal()"),
                        (315, "b26_require_meal()"),
                        (332, "b26_require_meal()"),
                        (63, "~ temp rh63 = lw_end + 3"),
                        (190, "~ temp rh190 = lw_end + 5"),
                        (315, "~ temp rh315 = lw_end + 5"),
                        (74, "lw_end = lw_end - 2"),
                        (8, "lw_end = lw_end - 3"),
                        (91, "lw_end = lw_end - 1"),
                        (73, "b26_laumspur_potions = b26_laumspur_potions + 2"),
                        (206, "b26_ashexa_doses = 2"),
                        (77, "b26_ashexa_doses = 2"),
                        (44, "loss44 == 0"),
                        (48, "roll == 1"),
                        (262, "roll == 1"),
                        (15, "lw_end >= 20"),
                        (38, "lw_end >= 30"),
                        (164, "b26_gwm_bow()"),
                        (192, "b26_gwm_with_kai_type()"),
                        (184, "b26_rank_level - 7"),
                        (268, "b26_rank_level - 7"),
                        (166, "roll166 <= 9"),
                        (186, "b26_lose_last_pack_item()"),
                        (235, "b26_lose_one_weapon()"),
                        (165, "b26_lost_count"),
                        (41, "lose41"),
                        (103, "lose103"),
                        (1, "// P2: split long"),
                        (197, "// P2: split long")):
        if isinstance(_need, tuple):
            if not any(_n in _tables.get(_sid, "") for _n in _need):
                errors.append(f"sect{_sid} P2 gate missing ({_need})")
        elif _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B25 pattern): in-pipeline p2 sees the P5-owned
    # TODOs; a final-chunk standalone rerun sees fewer/0.
    _deferred = {"immunity": 19, "evade-deferred": 7, "evade-rounds": 1, "temp-mods": 1}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only deferred immunity19/evade-deferred7/evade-rounds1/temp-mods1, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
