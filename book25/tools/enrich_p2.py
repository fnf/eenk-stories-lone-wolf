#!/usr/bin/env python3
"""P2 gates/takes/meals/RNT enrichment for Book 25 draft (idempotent).

Re-derived for B25 from B25 source maintext + Rules (Dec 11; see
decisions.log p2-*). B24 P2 method mirrored (TODO->comment/code at the
TODO anchor, visibility gates with open fallback kept, deterministic
losses, survivor prints, readability splits); every sect number,
amount and band below is B25-censused from Materials XHTML maintext
(25totw sect files + discplnz/imprvdsc/levels/equipmnt/gamerulz),
never copied from B24. B25-only mechanisms coded fresh: rank gates
(Guardian sects87/223x2/304, Defender-or-higher sect20, Sentinel-or-
higher sect238, Superior sects91/139; ruling D >= semantics), Duadon
previous-adventure gates sects49/67/132/294/325 on the P3-written
b25_visited_duadon flag, Kai Weapon asterisk lifecycle (sect49 sets
b25_kai_weapon_asterisk, sects341/294/132/229 clear, sect153 gates),
R1 review (Dec 11): sect312 explosion -3 END coded loss (was prose-only); GW-with-Bow RNT mods sects161/198/272 require GWM-with-Bow proficiency (b25_gwm_bow()) not mere GWM+Bow held; sect251 -2 END loss moved before the forced meal and sect296 -3 END loss before the forfeit tunnel (source para order); sect30 source <ul> item list printed (takes remain P2 FP); hurl181 pool +Flute, "Hurled" print fix; label sweep: gated [Use it.] legs named, possess-claiming complements made honest,
discipline gates incl. Sixth-Sense audit (Divination is automatic;
sect96 is the only warning-choice sect and stays open), forfeit-a-
discipline tunnels sects185/296, jar dose tunnels sects79/130/163/234,
Kraan Pipe take sect246 / discard sect213, Dargorse Buds take sect202 /
positional dump sects141/292, Iron Key snap sect273, Black Amulet
hurl/explosion consumes sects212/289/40, Gnallia meals sect12, forced
meals x7 (GH-exempt sects83/95/154/240 + no-exemption sects129/251/
340), deterministic untodoed losses sects10/13/52/102/156/258 + Meals
gain sect262 (empties the P1 mech_untodoed/nodigit debts), Gold Crown
loot sects101/330 (+2 GC each; ruling B: NO shops anywhere), RNT
bands+mods for all 44 sects (16 draft rolls verified partition-exact
except parity sects128/151 corrected here; 28 hand-only sects coded;
rank mods sects47/318), readability split sect282.
Clears every P2-owned TODO category except the documented P5
deferrals: immunity 7 (sects84/140/172/183/187/222/319) + temp-mods 5
(sects140/172/187/222/312) + evade-rounds 7 (sects84/97/190/207/265/
279/324). Bow firing gates/spends and danger routing are P4 (Bow
wish-legs kept open); Kai Weapon named combat triggers, Kai-screen
combat conditions and other combat specials are P5. Wizard-created state (discipline toggles, b25_visited_duadon, Kai
Weapon type) is read here and written by P3 (see rules.ink header).
Requires book25/rules.ink P2(B25) additions. Bare **bold**; the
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
BOOK25 = HERE.parent
FULL = BOOK25 / "build" / "full"
CHUNKS = book_paths(BOOK25).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_EVADE = "// TODO(evade-deferred)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_NAV = "// TODO(nav-mech)\n"

GH = "b25_has_gm(GrandHuntmastery) == 1"
GN = "b25_has_gm(GrandNexus) == 1"
ASSIM = "b25_has_gm(Assimilance) == 1"
PATHMAN = "b25_has_gm(GrandPathsmanship) == 1"
KAICH = "b25_has_gm(KaiAlchemy) == 1"
MAGI = "b25_has_gm(MagiMagic) == 1"
KAISURGE = "b25_has_gm(KaiSurge) == 1"
KAISCREEN = "b25_has_gm(KaiScreen) == 1"
ANIMAL = "b25_has_gm(AnimalMastery) == 1"
DELIV = "b25_has_gm(Deliverance) == 1"
GWM = "b25_has_gm(GrandWeaponmastery) == 1"
TELE = "b25_has_gm(Telegnosis) == 1"
ELEM = "b25_has_elementalism == 1"
BARD = "b25_has_bardsmanship == 1"
HERB = "b25_has_herbmastery == 1"
SUP = "b25_is_superior() == 1"
SENT = "b25_is_sentinel() == 1"
DEF = "b25_is_defender() == 1"
GUA = "b25_is_guardian() == 1"
GWBOW = "b25_gwm_bow() == 1 and b25_has_bow == 1"  # R1(B25): source "Grand Weaponmastery with a Bow" = GWM-with-Bow proficiency (b25_gwm_bow helper), + Bow held for the shot; was GWM-any-weapon + Bow held (over-credited)
GWMKAI = "b25_gwm_with_kai_type() == 1"
DAGGER_SPIKE = "weapons ? Dagger or b25_has_spike == 1"
ROPE = "b25_has_rope == 1"
IRON = "b25_has_iron_key == 1"
COPPER = "b25_has_copper_key == 1"
PIPE = "b25_has_kraan_pipe == 1"
BUDS = "b25_has_dargorse_buds == 1"
BLACKAM = "b25_has_black_amulet == 1"
DUADON = "b25_visited_duadon == 1"
AST0 = "b25_kai_weapon_asterisk == 0"
AST1 = "b25_kai_weapon_asterisk == 1"
END20 = "lw_end <= 20"
END25 = "lw_end <= 25"
END15 = "lw_end <= 15"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b25_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b25_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _meal_code_forced(sid):
    # sects129/251/340: source states unable to use GH in this instance.
    t = "ate%d" % sid
    return ("~ temp %s = b25_require_meal_forced()\n" % t
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b25_last_starve} END. (END: {lw_end})**\n"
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


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _hdr(sid, comment):
    return ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P2: %s\n" % (sid, comment))


def _forced_special(var, label):
    return ("{ " + var + " == 0:\n"
            + "    ~ " + var + " = 1\n"
            + "    {\"\"}**Recorded " + label + " (Special Item).**\n"
            + "}\n")


def _meal_gain(sid, n):
    return ("~ temp mg%d = add_meals_partial(%d)\n" % (sid, n)
            + "{ mg%d > 0:\n" % sid
            + "    {\"\"}**Gained {mg%d} Meals. Meals: {meals}.**\n" % sid
            + "}\n"
            + "{ mg%d == 0:\n" % sid
            + "    {\"\"}**No pack space for Meals. Meals: {meals}.**\n"
            + "}\n")


def _lose_one_loud(sid, suf=""):
    return ("~ temp got%d%s = b25_lose_one_pack_item()\n" % (sid, suf)
            + "{ got%d%s == 1:\n" % (sid, suf)
            + "    {\"\"}**Lost {b25_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ got%d%s == 0:\n" % (sid, suf)
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _lose_last_loud(sid):
    return ("~ temp gotl%d = b25_lose_last_pack_item()\n" % sid
            + "{ gotl%d == 1:\n" % sid
            + "    {\"\"}**Lost {b25_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ gotl%d == 0:\n" % sid
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _indent(block, ind="    "):
    return "".join(ind + ln + "\n" for ln in block.splitlines())


def _erase_toggle(sid, var, label):
    # conditional consume: fires only if held (discard / hurl / snap).
    t = "er%d" % sid
    return ("~ temp %s = %s\n" % (t, var)
            + "~ %s = 0\n" % var
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Used up the %s.**\n" % label
            + "}\n")


def _asterisk_set():
    return ("~ b25_kai_weapon_asterisk = 1\n"
            + "{\"\"}**Placed an asterisk beside your Kai Weapon (Kai Weapon lost).**\n")


def _asterisk_clear():
    return ("{ b25_kai_weapon_asterisk == 1:\n"
            + "    ~ b25_kai_weapon_asterisk = 0\n"
            + "    {\"\"}**Erased the asterisk beside your Kai Weapon (Kai Weapon recovered).**\n"
            + "}\n")


def _rnt_code(sid, mods, bands, note):
    out = ("// P2: RNT band coded (%s)\n" % note
           + "~ temp roll%d = roll_rnt()\n" % sid)
    for cond, delta in mods:
        sign = "+" if delta >= 0 else "-"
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


def _rnt_rank(sid, baseline, rankname, bands, note):
    # +1 per Kai rank level above baseline (sect47 above Superior=6,
    # sect318 above Sentinel=7); floor at 0 for lower ranks.
    out = ("// P2: RNT band coded (%s; +%s per rank level above %d)\n"
           % (note, note, baseline)
           + "~ temp roll%d = roll_rnt()\n" % sid
           + "{ b25_rank_level > %d:\n" % baseline
           + "    ~ roll%d = roll%d + (b25_rank_level - %d)\n" % (sid, sid, baseline)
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


def _tunnel_pack(sid, pairs, leave_label="Leave them"):
    out = "// P2: take tunnel coded below (optional record sentence; pack-space gated; leave returns to knot flow)\n"
    out += "- (take%d)\n" % sid
    for var, label in pairs:
        out += ("+ { %s } [Take %s.] **Take %s.** ->\n" % (_pack_cond(var), label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Backpack Item).**\n" % label
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "    ->->\n"
            + "-\n")
    return out


def _tunnel_special(sid, pairs, leave_label="Leave them"):
    out = "// P2: take tunnel coded below (optional record-as-Special sentence; leave returns to knot flow)\n"
    out += "- (take%d)\n" % sid
    for var, label in pairs:
        out += ("+ { %s == 0 } [Take %s.] **Take %s.** ->\n" % (var, label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Special Item).**\n" % label
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "    ->->\n"
            + "-\n")
    return out


def _tunnel_jars(sid, pairs):
    # pairs: (dose VAR, label). A jar takes 1 pack slot (b25_jar_slots)
    # and holds 2 doses; dose effects are the rules helpers (anytime use).
    out = "// P2: jar curative tunnel coded below (sufficient-for-2-doses sentence; 1 slot per jar while doses remain)\n"
    out += "- (take%d)\n" % sid
    for var, label in pairs:
        out += ("+ { pack_used() < pack_cap and %s == 0 } [Take %s (2 doses).] **Take %s (2 doses).** ->\n"
                % (var, label, label)
                + "    ~ %s = %s + 2\n" % (var, var)
                + "    **Took %s (2 doses, Backpack). Doses: {%s}.**\n" % (label, var)
                + "    -> take%d\n" % sid)
    out += ("+ [Take none of the curatives.] **Take none of the curatives.** ->\n"
            + "    ->->\n"
            + "-\n")
    return out


def _tunnel_laumspur(sid):
    flag = "b25_took%d_decanter" % sid
    out = "// P2: Laumspur decanter tunnel coded below (crystal-decanter sentence; 2 doses in 1 pack space)\n"
    out += "- (take%d)\n" % sid
    out += ("+ { %s == 0 and (laumspur > 0 or pack_used() < pack_cap) } [Take the Decanter (2 doses).] **Take the Decanter (2 doses).** ->\n" % flag
            + "    ~ %s = 1\n" % flag
            + "    ~ temp lg%d = laumspur\n" % sid
            + "    ~ add_laumspur(2)\n"
            + "    **Took the Decanter. Gained {laumspur - lg%d} of 2 Potions of Laumspur. Herbs: {laumspur} doses.**\n" % sid
            + "    -> take%d\n" % sid)
    out += ("+ [Leave the Decanter.] **Leave the Decanter.** ->\n"
            + "    ->->\n"
            + "-\n")
    return out


def _tunnel_gnallia(sid):
    out = "// P2: Gnallia take coded below (sufficient-for-5-Meals record-in-Meals-section sentence; each eaten Gnallia Meal restores +2 END via the meal helpers)\n"
    out += "- (take%d)\n" % sid
    out += ("+ { b25_gnallia_meals == 0 and pack_used() < pack_cap } [Keep some Gnallia (up to 5 Meals).] **Keep some Gnallia (up to 5 Meals).** ->\n"
            + "    ~ temp gn%d = pack_cap - pack_used()\n" % sid
            + "    { gn%d > 5:\n" % sid
            + "        ~ gn%d = 5\n" % sid
            + "    }\n"
            + "    ~ b25_gnallia_meals = gn%d\n" % sid
            + "    **Recorded {gn%d} Gnallia Meals. Gnallia: {b25_gnallia_meals}.**\n" % sid
            + "    -> take%d\n" % sid)
    out += ("+ [Keep none of the Gnallia.] **Keep none of the Gnallia.** ->\n"
            + "    ->->\n"
            + "-\n")
    return out


def _tunnel_loot(sid, pack_pairs, special_pairs, packlist_pairs, weapons,
                 arrows_n, meals_n, gc_n, leave_label, note):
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
    for tok, label in packlist_pairs:
        out += ("+ { has_backpack == 1 and pack_used() < pack_cap and pack ? %s == 0 } [Take %s.] **Take %s.** ->\n"
                % (tok, label, label)
                + "    ~ add_pack(%s)\n" % tok
                + "    **Took %s (Backpack Item).**\n" % label
                + "    -> take%d\n" % sid)
    for tok, label in weapons:
        out += ("+ { weapons ? %s == 0 and b25_weapons_total() < 2 } [Take %s.] **Take %s.** ->\n"
                % (tok, label, label)
                + "    ~ add_weapon(%s)\n" % tok
                + "    **Took %s (Weapon). Weapons: {weapons}.**\n" % label
                + "    -> take%d\n" % sid)
    if arrows_n:
        flag = "b25_took%d_arrows" % sid
        out += ("+ { %s == 0 } [Take %d Arrows.] **Take %d Arrows.** ->\n" % (flag, arrows_n, arrows_n)
                + "    ~ %s = 1\n" % flag
                + "    { b25_has_quiver == 0:\n"
                + "        ~ b25_has_quiver = 1\n"
                + "        **Took Quiver (Special Item).**\n"
                + "    }\n"
                + "    ~ b25_arrows = b25_arrows + %d\n" % arrows_n
                + "    **Took %d Arrows. Arrows: {b25_arrows}.**\n" % arrows_n
                + "    -> take%d\n" % sid)
    if meals_n:
        flag = "b25_took%d_meals" % sid
        out += ("+ { %s == 0 and pack_used() < pack_cap } [Take food for %d Meal(s).] **Take food for %d Meal(s).** ->\n"
                % (flag, meals_n, meals_n)
                + "    ~ %s = 1\n" % flag
                + "    ~ temp mg%d = add_meals_partial(%d)\n" % (sid, meals_n)
                + "    **Gained {mg%d} Meals. Meals: {meals}.**\n" % sid
                + "    -> take%d\n" % sid)
    if gc_n:
        flag = "b25_took%d_gc" % sid
        out += ("+ { %s == 0 and gold < 50 } [Take %d Gold Crowns.] **Take %d Gold Crowns.** ->\n"
                % (flag, gc_n, gc_n)
                + "    ~ %s = 1\n" % flag
                + "    ~ temp gc%d = b25_gain_gold(%d)\n" % (sid, gc_n)
                + "    **Took {gc%d} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n" % sid
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "    ->->\n"
            + "-\n")
    return out


def _forfeit(sid):
    discs = (("GrandWeaponmastery", "Grand Weaponmastery", ""), ("AnimalMastery", "Animal Mastery", ""),
             ("Deliverance", "Deliverance", ""), ("Assimilance", "Assimilance", ""),
             ("GrandHuntmastery", "Grand Huntmastery", ""), ("GrandPathsmanship", "Grand Pathsmanship", ""),
             ("KaiSurge", "Kai-surge", ""), ("KaiScreen", "Kai-screen", ""),
             ("GrandNexus", "Grand Nexus", ""), ("Telegnosis", "Telegnosis", ""),
             ("MagiMagic", "Magi-magic", ""), ("KaiAlchemy", "Kai-alchemy", ""),
             ("Astrology", "Astrology", "    ~ b25_has_astrology = 0\n"),
             ("Herbmastery", "Herbmastery", "    ~ b25_has_herbmastery = 0\n"),
             ("Elementalism", "Elementalism", "    ~ b25_has_elementalism = 0\n"),
             ("Bardsmanship", "Bardsmanship", "    ~ b25_has_bardsmanship = 0\n"))
    out = ("// P2: discipline forfeit coded below (forfeit-the-use-of-one-Discipline sentence; player choice tunnel removes it from grand_master for the rest of this mission; rank level is attainment and is unchanged)\n"
           + "- (forfeit%d)\n" % sid)
    for tok, lab, extra in discs:
        out += ("+ { grand_master ? %s } [Forfeit %s.] **Forfeit %s.** ->\n" % (tok, lab, lab)
                + "    ~ grand_master -= %s\n" % tok
                + "    ~ b25_forfeited_disc = \"%s\"\n" % lab
                + extra
                + "    **Forfeited the use of %s for the rest of this mission.**\n" % lab
                + "    ->->\n")
    out += "-\n"
    return out


def _buds_dump(sid):
    # Tip the Dargorse Buds out + erase the items in the 2nd and 3rd
    # Backpack slots. The hybrid toggle pack records no chart order, so
    # slots 2+3 are coded as deterministic first-held x2 (B16/B19 ruling).
    t = "bd%d" % sid
    out = ("// P2: Dargorse Buds dump coded below (tip-the-buds-out + 2nd/3rd-slot items fall from the pack sentence; slots coded as deterministic first-held x2 -- hybrid toggle pack records no chart order)\n"
           + "~ temp %s = b25_has_dargorse_buds\n" % t
           + "~ b25_has_dargorse_buds = 0\n"
           + "{ %s == 1:\n" % t
           + "    {\"\"}**Tipped out the Dargorse Buds (Backpack Item).**\n"
           + "}\n")
    out += _lose_one_loud(sid, "a") + _lose_one_loud(sid, "b")
    return out


def _hurl181():
    out = ("// P2: hurl-one-item coded below (retrieve-an-item-and-hurl-it sentence; player-choice tunnel over the Backpack pool: B25 toggles/jars, generic pack tokens, Laumspur, carried Meals; Gnallia is Meals-section, not a Backpack Item, and is not offered)\n"
           + "- (hurl181)\n")
    toggles = (("b25_has_iron_key", "Iron Key"), ("b25_has_copper_key", "Copper Key"),
               ("b25_has_kraan_pipe", "Kraan Pipe"), ("b25_has_dargorse_buds", "Dargorse Buds"),
               ("b25_has_finglas_potion", "Potion of Finglas"),
               ("b25_has_rope", "Rope"), ("b25_has_flute", "Flute"),  # R1(B25): Flute pool completion (was missing: Flute-only holder soft-locked)
               ("b25_has_tinderbox", "Tinderbox"),
               ("b25_has_pewter_goblet", "Pewter Goblet"), ("b25_has_spike", "Spike"))
    for var, label in toggles:
        out += ("+ { %s == 1 } [Hurl the %s.] **Hurl the %s.** ->\n" % (var, label, label)
                + "    ~ %s = 0\n" % var
                + "    **Hurled the %s at the pillars. Lost %s (Backpack).**\n" % (label, label)
                + "    ->->\n")
    jars = (("b25_obhanthor_doses", "Jar of Obhanthor"), ("b25_venell_doses", "Vial of Venell"),
            ("b25_satchwort_doses", "Jar of Satchwort"), ("b25_tortwich_doses", "Vial of Tortwich"))
    for var, label in jars:
        out += ("+ { %s > 0 } [Hurl the %s.] **Hurl the %s.** ->\n" % (var, label, label)
                + "    ~ %s = 0\n" % var
                + "    **Hurled the %s at the pillars. Lost %s (Backpack).**\n" % (label, label)
                + "    ->->\n")
    # R2(B25): generic pack tokens pruned to Torch -- the only generic LIST
    # token with a B25 setter (add_pack sects109/333); the clone list's other
    # 22 tokens are 0-setter dead legs (Rope/Tinderbox generic legs also
    # duplicated the live toggle legs above). Herbs rides the Laumspur choice.
    for tok in ("Torch",):
        out += ("+ { pack ? %s } [Hurl the %s (Backpack).] **Hurl the %s (Backpack).** ->\n" % (tok, tok, tok)
                + "    ~ pack -= %s\n" % tok
                + "    **Hurled the %s at the pillars. Lost %s (Backpack).**\n" % (tok, tok)
                + "    ->->\n")
    out += ("+ { laumspur > 0 } [Hurl the Laumspur doses.] **Hurl the Laumspur doses.** ->\n"
            + "    ~ laumspur = 0\n"
            + "    { pack ? Herbs:\n"
            + "        ~ pack -= Herbs\n"
            + "    }\n"
            + "    **Hurled the Laumspur at the pillars. Lost Laumspur (Backpack).**\n"
            + "    ->->\n")
    out += ("+ { meals > 0 } [Hurl a Meal.] **Hurl a Meal.** ->\n"
            + "    ~ meals = meals - 1\n"
            + "    **Hurled a Meal at the pillars. Lost Meal (Backpack).**\n"
            + "    ->->\n")
    out += "-\n"
    return out


def _meal_comment(sid, extra=""):
    return ("// P2: meal structure GrandHuntmastery-exempt basic coded below (b25_require_meal%s)\n" % extra
            + _meal_code(sid))


def _meal_forced_comment(sid, extra=""):
    return ("// P2: meal structure NO Grand Huntmastery exemption coded below (b25_require_meal_forced; source states unable-to-use-GH in this instance%s)\n" % extra
            + _meal_code_forced(sid))


WATCHTOWER_NOTE = "watchtower loot sentence (Iron Key, Sword, Halberd (Spear), food for 1 Meal, 2 Gold Crowns, 2 Arrows; Halberd recorded as Spear token)"
PATCHES = {
    1: [("str", T_ITEM + T_LINK,
         "// P2: Platinum Amulet forced record coded below (record-as-Special-worn sentence; cap-exempt per source parenthetical, excluded from special_count); 1-link consumed here\n"
         + _forced_special("b25_has_platinum_amulet", "Platinum Amulet"))],
    7: [("str", T_LINK,
         "// P2: FP (draft -2 END already coded and kept -- survivor print below)\n")],
    8: [("str", T_LINK,
         _fp("lockpick success / throne-chair chamber-entry narrative bridge; single exit kept"))],
    9: [_hdr(9, "Bardsmanship gate coded below (possess leg ->246 gated (toggle); do-not ->165 kept open)"),
        _gate(246, BARD)],
    10: [_hdr(10, "Curing cost -2 END coded below (use-of-Curing-costs-2 sentence; P1 mech_untodoed/nodigit debt emptied)"),
         ("str", "-> sect313\n",
          "// P2: Curing -2 END coded loss below (source costs-2-ENDURANCE sentence)\n" + _loss(2) + "-> sect313\n")],
    12: [("str", T_ITEM, _tunnel_gnallia(12))],
    13: [_hdr(13, "Curing/Deliverance wake cost -3 END coded below (P1 mech_untodoed debt emptied; draft roll bands <=4 ->171 else ->320 verified partition-exact at census)"),
         ("str", "~ temp roll = roll_rnt()\n",
          "// P2: wake cost -3 END coded loss below (source costs-3-ENDURANCE sentence)\n" + _loss(3) + "~ temp roll = roll_rnt()\n")],
    14: [("str", T_ITEM + T_LINK,
          "// P2: Iron Key take coded below (optional record sentence); 1-link consumed here\n"
          + _tunnel_pack(14, (("b25_has_iron_key", "Iron Key"),), "Leave the Iron Key"))],
    18: [_hdr(18, "Deliverance gate coded below (possess leg ->138 gated; do-not ->275 kept open)"),
         _gate(138, DELIV)],
    20: [_hdr(20, "discipline gates coded below (Assimilance leg ->58 gated / Kai-alchemy wish leg ->205 gated / Elementalism+Defender-or-higher leg ->326 gated; yet-to-attain ->111 kept open)"),
         _gate(58, ASSIM), _gate(205, KAICH), _gate(326, ELEM + " and " + DEF)],
    21: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(21, [(GH, 2), (GN, 1)], [(5, 151), (None, 251)], "GH+2 GN+1"))],
    23: [("str", T_LINK,
          "// P2: FP (draft cursed-crown -5 END already coded and kept -- survivor print below)\n")],
    26: [("str", T_ITEM,
          _fp("crystal-rod hurl is the found-enemy-rod staging (glass-shrapnel wounds; no player pack txn); draft -2 END survivor print below"))],
    27: [("str", T_GOLD + T_LINK,
          _fp("gold keyword is lockplate scenery (effort lockpick narrative; no pouch txn); single exit kept"))],
    29: [("str", T_NAV,
          "// P2: wish-to-use gates coded below (Kai-alchemy leg ->270 gated / Rope leg ->133 gated; neither-or-decline ->52 kept open)\n"),
         _gate(270, KAICH), _gate(133, ROPE)],
    30: [("str", T_ITEM,
          _fp("alarm-bell / tunnel-hook weapon scenery narrative (no player item txn coded; R1: source <ul> list printed below, takes remain FP per P2 ruling); single exit kept")),
         ("str", "Among the items are the following weapons and equipment:\n",
          "Among the items are the following weapons and equipment:\n"
          "// P2: source loot list printed (draft captures <p> only; R1 restore, sect333 form)\n"
          "Quiver, Rope, 3 Arrows, Bow, Sword, Axe, Spear, Leather Tunic, Blanket (this item occupies 2 places in a Backpack).\n")],
    33: [("str", T_ITEM,
          _fp("Lightning Hand spell dest flavour (Kai-alchemy leg from sect150; unconditional spell narrative, no txn here)"))],
    34: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(34, [(KAISCREEN, 4), (GH, 2)], [(5, 346), (None, 224)], "KaiScreen+4 GH+2"))],
    35: [("str", T_ITEM,
          "// P2: Telegnosis gate coded below (possess leg ->107 gated; do-not ->174 kept open)\n"),
         _gate(107, TELE)],
    36: [("str", T_LINK,
          "// P2: FP (draft -1 END already coded and kept -- survivor print below)\n")],
    37: [_hdr(37, "Kai-alchemy gate coded below (possess leg ->78 gated; do-not ->329 kept open; draft wall-fall -1 END survivor print below)"),
         _gate(78, KAICH)],
    38: [("str", T_LINK,
          "// P2: FP (unreachable Shield dest, source fn7 equivalent to sect301; draft -2 END already coded -- survivor print below)\n")],
    40: [("str", T_LINK,
          "// P2: Black Amulet explosion consume coded below (grasp-the-amulet explosion sentence; amulet destroyed, toggle erased if held; draft -15 END survivor print below)\n"
          + _erase_toggle(40, "b25_has_black_amulet", "Black Amulet"))],
    41: [_hdr(41, "Telegnosis gate coded below (possess leg ->107 gated; do-not ->174 kept open)"),
         _gate(107, TELE)],
    44: [("str", T_ITEM,
          "// P2: wish-to-use gates coded below (Kai-alchemy-again leg ->278 gated / Magi-magic leg ->301 gated; choose-not ->328 kept open)\n"),
         _gate(278, KAICH), _gate(301, MAGI)],
    45: [_hdr(45, "wish-to-use gate coded below (Elementalism leg ->331 gated (toggle); Bow leg ->99 kept open for P4; neither ->181 kept open)"),
         _gate(331, ELEM)],
    46: [("str", T_LINK,
          _fp("parapet bolt-dodge narrative bridge (no txn; single forward exit kept)"))],
    47: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_rank(47, 6, "Superior", [(5, 154), (None, 283)], "+1/rank-above-Superior"))],
    48: [_hdr(48, "Grand Nexus gate coded below (possess leg ->217 gated; do-not ->188 kept open)"),
         _gate(217, GN)],
    49: [("str", T_ITEM,
          "// P2: Kai Weapon asterisk coded below (place-an-asterisk sentence: Kai Weapon lost) + Duadon gate coded below (visited-Duadon leg ->255 gated on b25_visited_duadon (P3 wizard-set); not ->136 kept open)\n"
          + _asterisk_set()),
         _gate(255, DUADON)],
    50: [("str", T_ITEM,
          _fp("boarding-cage return narrative (no item txn sentence); single forward exit kept"))],
    51: [_hdr(51, "Kai-surge-or-Kai-screen gate coded below (either-Discipline leg ->226 gated / neither leg ->197 gated to neither-held; B24 sect140 neither-gate precedent)"),
         _gate(226, KAISURGE + " or " + KAISCREEN),
         _gate(197, "b25_has_gm(KaiSurge) == 0 and b25_has_gm(KaiScreen) == 0")],
    52: [_hdr(52, "Huntmastery effort cost -3 END coded below (physical-effort-costs sentence; P1 mech_untodoed debt emptied)"),
         ("str", "-> sect295\n",
          "// P2: effort -3 END coded loss below (source costs-3-ENDURANCE sentence)\n" + _loss(3) + "-> sect295\n")],
    53: [("str", T_ITEM + T_LINK,
          "// P2: Laumspur decanter take coded below (tincture-of-Laumspur 2-dose sentence); 1-link consumed here\n"
          + _tunnel_laumspur(53))],
    54: [("str", T_LINK,
          "// P2: FP (draft -2 END already coded and kept -- survivor print below)\n")],
    55: [("str", T_NAV,
          "// P2: key wish-to-use gates coded below (Iron Key leg ->273 gated / Copper Key leg ->176 gated; choose-not ->241 kept open)\n"),
         _gate(273, IRON), _gate(176, COPPER)],
    56: [_hdr(56, "Kai-screen gate coded below (possess leg ->185 gated; do-not ->296 kept open)"),
         _gate(185, KAISCREEN)],
    57: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(57, [(GN, 3), (DAGGER_SPIKE, 1)], [(4, 322), (None, 27)], "GN+3 Spike/Dagger+1"))],
    59: [("str", T_LINK,
          _fp("Kai-screen psychic-wall success narrative bridge (no txn coded in source); single forward exit kept"))],
    60: [("str", T_GOLD,
          _fp("gold keyword is the gold-plated brooch disc (no pouch txn)\n")),
         ("str", T_ITEM,
          "// P2: Wolf Brooch forced record coded below (pocket-the-brooch record-as-Special sentence; no mechanical reader in B25)\n"
          + _forced_special("b25_has_wolf_brooch", "Wolf Brooch")),
         _gate(147, GN)],
    62: [_hdr(62, "wish-to-use gates coded below (Kai-alchemy leg ->146 gated / Magi-magic leg ->72 gated; choose-not ->228 kept open)"),
         _gate(146, KAICH), _gate(72, MAGI)],
    65: [("str", T_LINK,
          _fp("Shield spell dest flavour (Magi-magic leg from sect248; unconditional narrative, no txn here)"))],
    66: [("str", T_ITEM,
          _fp("Lantern / Bone Dice are room scenery (corpse-hiding narrative; no take/record sentence)"))],
    67: [("str", T_ITEM,
          "// P2: Duadon gate coded below (visited-Duadon leg ->255 gated on b25_visited_duadon (P3 wizard-set); not ->136 kept open)\n"),
         _gate(255, DUADON)],
    69: [("str", T_LINK,
          _fp("Invisible Fist spell dest flavour (Magi-magic leg from sect167; unconditional narrative, no txn here)"))],
    71: [_hdr(71, "wish-to-use gates coded below (Kai-alchemy leg ->31 gated / Magi-magic leg ->311 gated; Bow leg ->277 kept open for P4; neither ->64 kept open)"),
         _gate(31, KAICH), _gate(311, MAGI)],
    73: [("str", T_ITEM,
          _fp("Urgaroh crystal-rod fight narrative (enemy weapon scenery; draft roll bands <=4 ->24 / <=8 ->344 / else ->227 verified at census)"))],
    74: [("str", T_ITEM,
          "// P2: Kai-screen gate coded below (possess leg ->164 gated; do-not ->314 kept open)\n"),
         _gate(164, KAISCREEN)],
    75: [("str", T_LINK,
          _fp("storm-wait / ridge-descent narrative bridge; single forward exit kept"))],
    79: [("str", T_ITEM + T_LINK,
          "// P2: Obhanthor jar take coded below (sufficient-Obhanthor-for-2-doses sentence); 1-link consumed here\n"
          + _tunnel_jars(79, (("b25_obhanthor_doses", "Jar of Obhanthor"),)))],
    80: [("str", T_ITEM,
          "// P2: Telegnosis gate coded below (possess leg ->298 gated; do-not ->42 kept open; draft claw-rake -2 END survivor print below)\n"),
         _gate(298, TELE)],
    81: [_hdr(81, "Herbmastery gate coded below (possess leg ->202 gated (toggle); do-not ->179 kept open)"),
         _gate(202, HERB)],
    83: [("str", T_MEAL + T_LINK,
          _meal_comment(83, "; 1-link consumed by meal"))],
    85: [("str", T_ITEM,
          _fp("Iron Key use narrative (insert-and-twist sentence; source states no erase -- key retained, no txn coded here)"))],
    87: [_hdr(87, "Guardian rank gate coded below (Grand Huntmastery+Guardian leg ->186 gated; yet-to-attain ->29 kept open)"),
         _gate(186, GH + " and " + GUA)],
    88: [("str", T_LINK,
          "// P2: FP (Psi-screen flavour dest; draft -5 END already coded and kept -- survivor print below)\n")],
    89: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(89, [(GH, 1), (END20, -1)], [(3, 288), (None, 19)], "GH+1 END<=20-1"))],
    91: [_hdr(91, "Superior rank gate coded below (Animal Mastery+Superior-or-higher leg ->348 gated; yet-to-attain ->173 kept open)"),
         _gate(348, ANIMAL + " and " + SUP)],
    92: [("str", T_ITEM,
          _fp("weapon-staging scenery narrative (no item txn sentence; RNT bands coded below)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(92, [(GWM, 1)], [(5, 175), (8, 80), (None, 182)], "GW+1"))],
    93: [("str", T_LINK,
          _fp("Iron Key use narrative (insert-and-twist sentence; source states no erase -- key retained)"))],
    95: [("str", T_MEAL + T_LINK,
          _meal_comment(95, "; 1-link consumed by meal"))],
    100: [("str", T_ITEM,
          "// P2: Telegnosis gate coded below (possess leg ->298 gated; do-not ->42 kept open)\n"),
         _gate(298, TELE)],
    101: [_hdr(101, "watchtower loot coded below (discover-the-following-items sentence; Gold Crown loot +2 coded here, ruling B)"),
         ("str", "discover the following items:",
          "discover the following items:\n// P2: source loot list printed (draft captures <p> only)\nIron Key, Sword, Halberd (Spear), enough food for 1 Meal, 2 Gold Crowns, 2 Arrows."),
         ("str", "-> sect315\n",
          _tunnel_loot(101, (("b25_has_iron_key", "Iron Key"),), (), (),
                       (("Sword", "Sword"), ("Spear", "Halberd (Spear)")),
                       2, 1, 2, "Leave the rest", WATCHTOWER_NOTE) + "-> sect315\n")],
    102: [_hdr(102, "Curing wake cost -1 END coded below (P1 mech_untodoed/nodigit debt emptied; draft roll bands <=4 ->86 else ->320 verified partition-exact at census)"),
          ("str", "~ temp roll = roll_rnt()\n",
           "// P2: Curing -1 END coded loss below (source costs-1-ENDURANCE sentence)\n" + _loss(1) + "~ temp roll = roll_rnt()\n")],
    103: [("str", T_ITEM,
          "// P2: Backpack fire damage coded below (erase-first-and-last-Backpack-items sentence; deterministic first-held + last-held pool coding -- hybrid toggle pack records no chart order); Kai-alchemy gate coded below (possess leg ->221 gated; do-not ->144 kept open; draft wall-fall -1 END survivor print below)\n"
          + _lose_one_loud(103, "a") + _lose_last_loud(103)),
         _gate(221, KAICH)],
    105: [("str", T_GOLD,
          _fp("gold keyword is sphere/flame prose (rescue narrative; no pouch txn)\n")),
         ("str", T_ITEM,
          _fp("Lone Wolf sphere-rescue narrative (puzzle destination; no item txn)"))],
    106: [("str", T_ITEM + T_LINK,
          _fp("storm-wait narrative bridge (no txn); single forward exit kept"))],
    108: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(108, [(GN, 3), (DAGGER_SPIKE, 1)], [(5, 82), (None, 8)], "GN+3 Spike/Dagger+1"))],
    109: [("str", "reveals the following items which may be of some use during your mission:",
          "reveals the following items which may be of some use during your mission:\n// P2: source loot list printed (draft captures <p> only)\n3 Arrows, 2 Swords, 1 Axe, 1 Dagger, Rope, Tinderbox, Copper Key, Torch."),
         ("str", T_ITEM,
          _tunnel_loot(109, (("b25_has_copper_key", "Copper Key"), ("b25_has_rope", "Rope"),
                              ("b25_has_tinderbox", "Tinderbox")),
                       (("b25_has_black_amulet", "Black Amulet"),),
                       (("Torch", "Torch"),),
                       (("Sword", "Sword"), ("Axe", "Axe"), ("Dagger", "Dagger")),
                       3, 0, 0, "Leave the rest",
                       "packs-and-pockets loot sentence + Black Amulet hollow sentence (2 Swords recorded as one Sword token)"))],
    111: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(111, [(GH, 1)], [(5, 211), (None, 244)], "GH+1"))],
    112: [("str", T_LINK,
          "// P2: FP (draft -1 END already coded and kept -- survivor print below)\n")],
    113: [_hdr(113, "Telegnosis gate coded below (possess leg ->107 gated; do-not ->174 kept open)"),
         _gate(107, TELE)],
    115: [_hdr(115, "Grand Pathsmanship gate coded below (possess leg ->286 gated; do-not ->34 kept open)"),
         _gate(286, PATHMAN)],
    116: [("str", T_ITEM + T_LINK,
          "// P2: Laumspur decanter take coded below (tincture-of-Laumspur 2-dose sentence); 1-link consumed here\n"
          + _tunnel_laumspur(116))],
    118: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
           _rnt_code(118, [(ASSIM, 2)], [(6, 91), (None, 256)], "Assimilance+2"))],
    121: [("str", T_ITEM,
          _fp("Invisible Fist spell dest flavour (Magi-magic leg from sect150; unconditional narrative, no txn here)"))],
    122: [("str", T_ITEM,
          "// P2: Black Amulet take coded below (hollow amulet sentence, alternate find to sect109; optional special tunnel)\n"
          + _tunnel_special(122, (("b25_has_black_amulet", "Black Amulet"),), "Leave the Black Amulet"))],
    123: [("str", T_LINK,
          _fp("Deliverance wake narrative (source states no END cost at this dest, unlike sects10/13/102); single forward exit kept"))],
    125: [("str", T_NAV,
          "// P2: Copper Key wish-to-use gate coded below (Use-it leg ->338 gated; choose-not ->271 kept open)\n"),
         _gate(338, COPPER)],
    126: [_hdr(126, "Deliverance gate coded below (possess leg ->13 gated; do-not ->102 kept open)"),
         _gate(13, DELIV)],
    128: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (even -3 / odd -5 per source pick sentence; overlap knot: draft roll kept, hand band is the parity loss)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(5, 3))],
    129: [("str", T_MEAL,
          _meal_forced_comment(129))],
    130: [("str", T_ITEM + T_LINK,
          "// P2: Tortwich vial take coded below (sufficient-Tortwich-for-2-doses sentence); 1-link consumed here\n"
          + _tunnel_jars(130, (("b25_tortwich_doses", "Vial of Tortwich"),)))],
    131: [("str", T_ITEM,
          _fp("mess-hall search / tunnel-exit navigation choices (loot is coded at dest sect333)"))],
    132: [("str", T_ITEM,
          "// P2: Kai Weapon recovery coded below (find-your-weapon sentence clears the asterisk if set) + Duadon gate coded below (visited-Duadon leg ->255 gated; not ->136 kept open)\n"
          + _asterisk_clear()),
         _gate(255, DUADON)],
    133: [("str", T_ITEM,
          _fp("Rope lasso/climb use narrative (source states no Rope loss -- retained; no txn coded here)"))],
    134: [("str", T_ITEM,
          _fp("crystal rod discharge-failure narrative (enemy weapon scenery; draft roll bands <=5 ->193 / <=8 ->26 / else ->323 verified at census)"))],
    135: [_hdr(135, "wish-to-use gates coded below (Elementalism leg ->331 gated (toggle) / Kai-alchemy leg ->349 gated; Bow leg ->99 kept open for P4; neither ->181 kept open)"),
         _gate(331, ELEM), _gate(349, KAICH)],
    136: [_hdr(136, "Kai-screen gate coded below (possess leg ->309 gated; do-not ->88 kept open)"),
         _gate(309, KAISCREEN)],
    138: [("str", T_LINK,
          "// P2: FP (draft Deliverance-venom -2 END already coded and kept -- survivor print below)\n")],
    139: [("str", T_ITEM,
          "// P2: Superior rank gate coded below (Bardsmanship+Superior leg ->259 gated (toggle); do-not-possess ->213 kept open; Kraan Pipe discard at dest sect213)\n"),
         _gate(259, BARD + " and " + SUP)],
    140: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    141: [("str", T_ITEM, _buds_dump(141))],
    142: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(142, [(GH, 2)], [(5, 346), (None, 224)], "GH+2"))],
    144: [("str", T_ITEM,
          _fp("wall-fall narrative (Rope +1 RNT mod coded below; no item txn here)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(144, [(GH, 2), (ROPE, 1)], [(5, 249), (None, 94)], "GH+2 Rope+1"))],
    145: [_hdr(145, "Kai-screen gate coded below (possess leg ->185 gated; do-not ->296 kept open)"),
         _gate(185, KAISCREEN)],
    148: [("str", T_ITEM,
          _fp("crossing scenery narrative (no item txn; RNT bands coded below)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(148, [(GWM, 1)], [(5, 175), (8, 80), (None, 182)], "GW+1"))],
    149: [("str", T_LINK,
          _fp("Assimilance mist spell dest flavour (Guardian leg from sect223; unconditional narrative, no txn here)"))],
    150: [("str", T_ITEM,
          "// P2: wish-to-use gates coded below (Elementalism leg ->210 gated (toggle) / Kai-alchemy leg ->33 gated / Magi-magic leg ->121 gated; Bow leg ->274 kept open for P4; choose-not ->236 kept open)\n"),
         _gate(210, ELEM), _gate(33, KAICH), _gate(121, MAGI)],
    151: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -3 / even -5 per source pick sentence, reversed vs sect128; overlap knot: draft roll kept, hand band is the parity loss)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(3, 5))],
    152: [_hdr(152, "Telegnosis gate coded below (possess leg ->107 gated; do-not ->174 kept open)"),
         _gate(107, TELE)],
    153: [("str", T_NAV,
          "// P2: Kai Weapon possession gate coded below (asterisk flag: 0 = possessed leg ->225 gated / 1 = lost leg ->341 gated; flag is system state, both legs gated)\n"),
         _gate(225, AST0), _gate(341, AST1)],
    154: [("str", T_MEAL + T_LINK,
          _meal_comment(154, "; 1-link consumed by meal"))],
    155: [("str", T_LINK,
          "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    156: [_hdr(156, "Black Amulet burn -1 END coded below before the draft roll (P1 mech_untodoed debt emptied; draft bands <=3 ->289 / <=6 ->40 / else ->212 verified partition-exact at census)"),
          ("str", "~ temp roll = roll_rnt()\n",
           "// P2: amulet burn -1 END coded loss below (source lose-1-ENDURANCE sentence before the pick)\n" + _loss(1) + "~ temp roll = roll_rnt()\n")],
    159: [("str", T_NAV,
          "// P2: wish-to-use gates coded below (Kai-alchemy leg ->270 gated / Rope leg ->133 gated; neither-or-decline ->52 kept open; draft wall-fall -1 END survivor print below)\n"),
         _gate(270, KAICH), _gate(133, ROPE)],
    161: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(161, [(GWBOW, 5)], [(4, 276), (7, 158), (None, 317)], "GW-with-Bow+5"))],
    162: [("str", T_NAV,
          "// P2: Iron Key wish-to-use gate coded below (Use-it leg ->85 gated; choose-not ->32 kept open)\n"),
         _gate(85, IRON)],
    163: [("str", T_ITEM + T_LINK,
          "// P2: Obhanthor + Satchwort jar takes coded below (2-doses-of-each sentence); 1-link consumed here\n"
          + _tunnel_jars(163, (("b25_obhanthor_doses", "Jar of Obhanthor"),
                               ("b25_satchwort_doses", "Jar of Satchwort"))))],
    164: [("str", T_LINK,
          "// P2: FP (draft Kai-screen success -1 END already coded and kept -- survivor print below)\n")],
    165: [("str", T_LINK,
          _fp("Kraan Pipe discard narrative (pipe was never recorded at this leg; no txn to code)"))],
    167: [("str", T_ITEM,
          "// P2: wish-to-use gates coded below (Kai-alchemy leg ->245 gated / Magi-magic leg ->69 gated; Bow leg ->272 kept open for P4; neither ->208 kept open)\n"),
         _gate(245, KAICH), _gate(69, MAGI)],
    169: [_hdr(169, "Kai-alchemy gate coded below (possess leg ->122 gated; do-not ->233 kept open)"),
         _gate(122, KAICH)],
    172: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    173: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(173, [(ANIMAL, 3)], [(4, 237), (None, 39)], "AnimalMastery+3"))],
    175: [("str", T_ITEM,
          _fp("thrown-blade / crystal-rod narrative staging (no take/erase sentence in source; combat follows at dests)"))],
    176: [("str", T_ITEM,
          _fp("Copper Key pocketed after use (source explicitly retains the key; no txn coded here)"))],
    177: [_hdr(177, "Herbmastery gate coded below (possess leg ->234 gated (toggle); do-not ->130 kept open)"),
         _gate(234, HERB)],
    178: [("str", T_ITEM,
          _fp("Divination telepathy attempt narrative (futile attempt, then the pick; draft roll bands <=3 ->204 / <=6 ->7 / else ->238 verified at census)"))],
    179: [("str", T_LINK,
          "// P2: FP (draft bud-irritant -2 END already coded and kept -- survivor print below)\n")],
    181: [("str", T_ITEM,
          "// P2: hurl-one-item coded below (retrieve-an-item-from-your-Backpack-and-hurl sentence; 1-link consumed here)\n"
          + _hurl181())],
    182: [("str", T_ITEM,
          "// P2: Telegnosis gate coded below (possess leg ->298 gated; do-not ->42 kept open)\n"),
         _gate(298, TELE)],
    185: [("str", T_LINK,
          "// P2: discipline forfeit coded below (forfeit-one-Discipline sentence; Kai-screen crumples but no END loss at this dest)\n"
          + _forfeit(185))],
    187: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    188: [_hdr(188, "wish-to-use gates coded below (Elementalism leg ->47 gated (toggle) / Kai-alchemy leg ->127 gated; choose-not ->235 kept open)"),
         _gate(47, ELEM), _gate(127, KAICH)],
    191: [("str", T_LINK,
          "// P2: FP (draft no-Kai-screen -3 END already coded and kept -- survivor print below)\n")],
    193: [("str", T_ITEM,
          _fp("crystal rod hurl/detonation narrative (found-rod staging vs enemy troops; no pack txn sentence)"))],
    194: [("str", T_ITEM,
          "// P2: Kai-alchemy gate coded below (possess leg ->221 gated; do-not ->144 kept open; draft wall-fall -1 END survivor print below)\n"),
         _gate(221, KAICH)],
    198: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(198, [(GWBOW, 5)], [(4, 276), (7, 158), (None, 317)], "GW-with-Bow+5"))],
    199: [_hdr(199, "Grand Pathsmanship gate coded below (possess leg ->286 gated; do-not ->34 kept open)"),
         _gate(286, PATHMAN)],
    200: [("str", T_NAV,
          "// P2: Dargorse Buds possession gate coded below (possess leg ->230 gated; do-not-possess ->41 kept open)\n"),
         _gate(230, BUDS)],
    202: [("str", T_ITEM + T_LINK,
          "// P2: Dargorse Buds take coded below (gather-enough-for-one-dose record-as-Backpack sentence); 1-link consumed here\n"
          + _tunnel_pack(202, (("b25_has_dargorse_buds", "Dargorse Buds"),), "Leave the Dargorse Buds"))],
    204: [("str", T_LINK,
          "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    205: [("str", T_LINK,
          _fp("Mind Charm spell dest flavour (Kai-alchemy wish leg from sect20; unconditional narrative, no txn here)"))],
    208: [("str", T_ITEM,
          _fp("Kai Weapon hurl staging (throw-the-Kai-Weapon narrative; RNT bands coded below, no erase sentence)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(208, [(GWM, 2), (GH, 1)], [(5, 175), (8, 80), (None, 182)], "GW+2 GH+1"))],
    209: [("str", T_ITEM,
          "// P2: Potion of Finglas take coded below (wish-to-keep record-as-Backpack sentence; swallow restores 7 END via b25_drink_finglas)\n"
          + _tunnel_pack(209, (("b25_has_finglas_potion", "Potion of Finglas"),), "Leave the Potion of Finglas"))],
    210: [("str", T_ITEM,
          _fp("elemental updraft spell dest flavour (Elementalism wish leg from sect150; unconditional narrative, no txn here)"))],
    212: [_hdr(212, "Black Amulet hurl consume coded below (hurl-the-amulet-at-the-corpse sentence; toggle erased if held; draft -2 END survivor print below)"),
         ("str", "-> sect187\n",
          "// P2: amulet hurl consume coded below (conditional erase if held)\n"
          + _erase_toggle(212, "b25_has_black_amulet", "Black Amulet") + "-> sect187\n")],
    213: [("str", T_ITEM,
          "// P2: Kraan Pipe discard coded below (discard-the-pipe sentence before the Kraan combat; conditional erase if held)\n"
          + _erase_toggle(213, "b25_has_kraan_pipe", "Kraan Pipe"))],
    214: [("str", T_LINK,
          _fp("Invisible Shield spell dest flavour (Kai-alchemy leg from sect248; unconditional narrative, no txn here)"))],
    218: [("str", T_LINK,
          _fp("easier-lockpick narrative bridge (no txn); single forward exit kept"))],
    220: [_hdr(220, "wish-to-use gates coded below (Kai-alchemy leg ->291 gated / Magi-magic leg ->117 gated; Bow leg ->198 kept open for P4; neither ->16 kept open)"),
         _gate(291, KAICH), _gate(117, MAGI)],
    222: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    223: [_hdr(223, "Guardian rank gates coded below (Assimilance+Guardian leg ->149 gated / Kai-surge+Guardian leg ->4 gated; yet-to-attain ->25 kept open)"),
         _gate(149, ASSIM + " and " + GUA), _gate(4, KAISURGE + " and " + GUA)],
    224: [_hdr(224, "wish-to-use gates coded below (Kai-alchemy leg ->324 gated / Magi-magic leg ->190 gated; Bow leg ->207 kept open for P4; neither ->279 kept open)"),
         _gate(324, KAICH), _gate(190, MAGI)],
    228: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(228, [(ASSIM, 2), (GH, 1)], [(5, 155), (None, 18)], "Assimilance+2 GH+1"))],
    229: [("str", "=== sect229 ===\n~ end_section_healing(0)\n",
          "=== sect229 ===\n// P2: Kai Weapon speedy recovery coded below (retrieve-it-speedily sentence clears the asterisk if set)\n~ end_section_healing(0)\n"
          + _asterisk_clear())],
    230: [("str", T_ITEM,
          "// P2: Animal Mastery gate coded below (possess leg ->318 gated; do-not ->292 kept open; buds dump at dest sect292)\n"),
         _gate(318, ANIMAL)],
    232: [("str", T_EVADE,
          _fp("try-to-evade-the-swarm narrative branch choice (no combat evade txn in source; stand-and-defend leg ->68 kept)"))],
    233: [("str", T_LINK,
          _fp("alcove-retreat narrative bridge (no txn); single forward exit kept"))],
    234: [("str", T_ITEM + T_LINK,
          "// P2: Venell + Tortwich vial takes coded below (2-doses-of-each sentence); 1-link consumed here\n"
          + _tunnel_jars(234, (("b25_venell_doses", "Vial of Venell"),
                               ("b25_tortwich_doses", "Vial of Tortwich"))))],
    235: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(235, [(GH, 1), (END25, -1)], [(3, 336), (7, 103), (None, 194)], "GH+1 END<=25-1"))],
    236: [("str", T_ITEM,
          _fp("Lone Wolf wind-gust spell dest flavour (choose-not leg from sect150; unconditional narrative, no txn here)"))],
    238: [("str", T_ITEM,
          "// P2: Sentinel rank gate coded below (Grand Weaponmastery+Sentinel-or-higher leg ->229 gated; yet-to-attain ->334 search kept open; no asterisk is placed on the speedy-recovery leg)\n"),
         _gate(229, GWM + " and " + SENT)],
    240: [("str", T_MEAL + T_LINK,
          _meal_comment(240, "; 1-link consumed by meal"))],
    241: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(241, [(GH, 2), (END25, -2)], [(3, 297), (8, 316), (None, 114)], "GH+2 END<=25-2"))],
    243: [_hdr(243, "Black Amulet gate coded below (possess leg ->156 gated; do-not-possess ->222 kept open)"),
         _gate(156, BLACKAM)],
    245: [("str", T_LINK,
          _fp("Lightning Hand spell dest flavour (Kai-alchemy leg from sect167; unconditional narrative, no txn here)"))],
    246: [("str", T_ITEM + T_LINK,
          "// P2: Kraan Pipe take coded below (wish-to-keep record-as-Backpack sentence); 1-link consumed here\n"
          + _tunnel_pack(246, (("b25_has_kraan_pipe", "Kraan Pipe"),), "Leave the Kraan Pipe"))],
    247: [_hdr(247, "Assimilance gate coded below (possess leg ->113 gated; do-not ->76 kept open)"),
         _gate(113, ASSIM)],
    248: [("str", T_ITEM,
          "// P2: wish-to-use gates coded below (Kai-alchemy leg ->214 gated / Magi-magic leg ->65 gated; choose-not ->112 kept open)\n"),
         _gate(214, KAICH), _gate(65, MAGI)],
    251: [("str", T_MEAL,
          _meal_forced_comment(251, "; R1: draft petrified-forest -2 END loss moved BEFORE the meal below (source para order: lava loss narrated first, meal second)")),
         ("regex", r" *~ lw_end = lw_end - 2\n *~ check_death\(\)\n *\{lw_dead:\n *-> game_over\n *\}\n", ""),
         ("str", "~ temp ate251 = b25_require_meal_forced()\n",
          "// P2: lava -2 END coded loss below, BEFORE the forced meal (R1 reorder; source order)\n" + _loss(2) + "~ temp ate251 = b25_require_meal_forced()\n")],
    252: [_hdr(252, "Telegnosis gate coded below (possess leg ->107 gated; do-not ->174 kept open)"),
         _gate(107, TELE)],
    254: [("str", T_LINK,
          "// P2: FP (draft -1 END already coded and kept -- survivor print below)\n")],
    258: [_hdr(258, "dust-blast loss -2 END coded below before the draft roll (P1 mech_untodoed debt emptied; draft bands <=4 ->15 else ->159 verified partition-exact at census)"),
          ("str", "~ temp roll = roll_rnt()\n",
           "// P2: dust blast -2 END coded loss below (source lose-2-ENDURANCE sentence)\n" + _loss(2) + "~ temp roll = roll_rnt()\n")],
    260: [("str", T_ITEM,
          "// P2: wish-to-use gates coded below (Magi-magic leg ->347 gated / Kai-alchemy leg ->44 gated; Bow leg ->248 kept open for P4; neither ->145 kept open)\n"),
         _gate(347, MAGI), _gate(44, KAICH)],
    261: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(261, [(ASSIM, 2)], [(6, 91), (None, 256)], "Assimilance+2"))],
    262: [_hdr(262, "meal gather + Herbmastery gate coded below (sufficient-for-2-Meals gather sentence empties the P1 mech_untodoed debt as a gain)"),
         ("str", "+ [Herbmastery.] **Herbmastery.** -> sect163\n",
          "// P2: +2 Meals gain coded below (gather-scraps sentence)\n" + _meal_gain(262, 2) + "+ [Herbmastery.] **Herbmastery.** -> sect163\n"),
         _gate(163, HERB)],
    263: [_hdr(263, "Grand Pathsmanship gate coded below (possess leg ->345 gated; do-not ->168 kept open)"),
         _gate(345, PATHMAN)],
    264: [("str", T_ITEM,
          _fp("lockpick narrative (no item txn; GH RNT mod coded below)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(264, [(GH, 1)], [(3, 128), (6, 54), (None, 36)], "GH+1"))],
    266: [("str", T_LINK,
          _fp("skeletal-warrior aftermath narrative bridge (no txn); single forward exit kept"))],
    272: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(272, [(GWBOW, 5)], [(5, 92), (None, 280)], "GW-with-Bow+5"))],
    273: [("str", T_ITEM,
          "// P2: Iron Key snap coded below (brittle-shank-snaps sentence; key broken in the lock, toggle erased if held)\n"
          + _erase_toggle(273, "b25_has_iron_key", "Iron Key")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(273, [(GH, 2), (END25, -2)], [(3, 297), (8, 316), (None, 114)], "GH+2 END<=25-2"))],
    274: [("str", T_ITEM,
          "// P2: FP firing spans deferred P4 (Bow-shot / Lone Wolf orb-deflection narrative dest; no spend, no Bow gate coded at P2 per bow scope, leg kept open)\n")],
    275: [("str", T_LINK,
          "// P2: FP (draft non-Deliverance venom -5 END already coded and kept -- survivor print below)\n")],
    278: [("str", T_LINK,
          _fp("Counterspell dest flavour (Kai-alchemy-again leg from sect44; unconditional narrative, no txn here)"))],
    280: [("str", T_ITEM,
          "// P2: Telegnosis gate coded below (possess leg ->298 gated; do-not ->42 kept open)\n"),
         _gate(298, TELE)],
    281: [_hdr(281, "Telegnosis gate coded below (possess leg ->107 gated; do-not ->174 kept open)"),
         _gate(107, TELE)],
    283: [_hdr(283, "Kai-alchemy gate coded below (possess leg ->221 gated; do-not ->144 kept open; draft wall-fall -1 END survivor print below)"),
         _gate(221, KAICH)],
    286: [_hdr(286, "Kai-screen gate coded below (possess leg ->319 gated; do-not ->142 kept open)"),
         _gate(319, KAISCREEN)],
    287: [_hdr(287, "Kai-screen gate coded below (possess leg ->185 gated; do-not ->296 kept open)"),
         _gate(185, KAISCREEN)],
    289: [_hdr(289, "Black Amulet hurl consume coded below (hurl-the-amulet-away sentence; toggle erased if held; draft -2 END survivor print below)"),
         ("str", "-> sect172\n",
          "// P2: amulet hurl consume coded below (conditional erase if held)\n"
          + _erase_toggle(289, "b25_has_black_amulet", "Black Amulet") + "-> sect172\n")],
    290: [("str", T_ITEM,
          _fp("hall search / tunnel-exit navigation choices (loot is coded at dest sect333)"))],
    292: [("str", T_ITEM, _buds_dump(292))],
    294: [("str", T_ITEM,
          "// P2: Kai Weapon recovery coded below (find-your-lost-weapon sentence clears the asterisk if set; hand-gash -1 END is draft-coded, survivor print below) + Duadon gate coded below (visited-Duadon leg ->255 gated; not ->136 kept open)\n"
          + _asterisk_clear()),
         _gate(255, DUADON)],
    296: [("str", T_LINK,
          "// P2: discipline forfeit coded below (forfeit-one-Discipline sentence; R1: psychic-fire -3 END coded loss moved BEFORE the tunnel below per source order)\n"
          + _forfeit(296)),
         ("regex", r" *~ lw_end = lw_end - 3\n *~ check_death\(\)\n *\{lw_dead:\n *-> game_over\n *\}\n", ""),
         ("str", "- (forfeit296)\n",
          "// P2: psychic-fire -3 END coded loss below, BEFORE the forfeit tunnel (R1 reorder; source order)\n" + _loss(3) + "- (forfeit296)\n")],
    298: [("str", T_ITEM,
          _fp("Telegnosis shaft-break revelation dest flavour (unconditional narrative, no txn here)"))],
    299: [_hdr(299, "wish-to-use gates coded below (Kai-alchemy leg ->146 gated / Magi-magic leg ->72 gated; choose-not ->228 kept open)"),
         _gate(146, KAICH), _gate(72, MAGI)],
    301: [("str", T_LINK,
          "// P2: FP (draft Shield -4 END already coded and kept -- survivor print below)\n")],
    302: [("str", T_ITEM,
          "// P2: Copper Key take coded below (wooden-chest contents record sentence, optional tunnel; Copper Key recorded as Backpack)\n"
          + _tunnel_pack(302, (("b25_has_copper_key", "Copper Key"),), "Leave the Copper Key")),
         _gate(169, TELE)],
    304: [_hdr(304, "Guardian rank gate coded below (Elementalism+Guardian leg ->170 gated (toggle); yet-to-attain ->258 kept open)"),
         _gate(170, ELEM + " and " + GUA)],
    305: [("str", T_NAV,
          "// P2: Iron Key wish-to-use gate coded below (Use-it leg ->93 gated; choose-not ->203 kept open)\n"),
         _gate(93, IRON)],
    307: [_hdr(307, "Deliverance gate coded below (possess leg ->123 gated; do-not ->10 kept open)"),
         _gate(123, DELIV)],
    309: [("str", T_LINK,
          "// P2: FP (draft Kai-screen -3 END already coded and kept -- survivor print below)\n")],
    312: [("str", "As you scramble to rise, you hear the iron door squeak open",
          "// P2: R1 explosion -3 END coded loss below (source lose-3-ENDURANCE sentence in para 1; prose-only at P2/P5 -- R1 fix, death check before the blindness combat)\n" + _loss(3) + "As you scramble to rise, you hear the iron door squeak open")],
    313: [("str", T_LINK,
          _fp("Lone Wolf wake narrative bridge (dest of the sect10 Curing cost; no txn here)"))],
    314: [("str", T_LINK,
          "// P2: FP (draft Psi-screen -4 END already coded and kept -- survivor print below)\n")],
    318: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_rank(318, 7, "Sentinel", [(4, 141), (7, 247), (None, 152)], "+1/rank-above-Sentinel"))],
    319: [_hdr(319, "wish-to-use gates coded below (Kai-alchemy leg ->324 gated / Magi-magic leg ->190 gated; Bow leg ->207 kept open for P4; neither ->279 kept open; immunity marker above is P5-owned and KEPT)"),
         _gate(324, KAICH), _gate(190, MAGI)],
    320: [("str", T_ITEM,
          _fp("approach narrative (no item txn; RNT mods coded below)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(320, [(ASSIM, 2), (GH, 1), (END15, -2)], [(3, 137), (6, 254), (None, 46)], "Assimilance+2 GH+1 END<=15-2"))],
    321: [_hdr(321, "Deliverance gate coded below (possess leg ->138 gated; do-not ->275 kept open)"),
         _gate(138, DELIV)],
    323: [("str", T_ITEM,
          _fp("terminal crystal-staff explosion narrative (no txn); -> game_over kept"))],
    325: [("str", T_ITEM,
          "// P2: Duadon gate coded below (visited-Duadon leg ->255 gated on b25_visited_duadon (P3 wizard-set); not ->136 kept open)\n"),
         _gate(255, DUADON)],
    328: [("str", T_LINK,
          "// P2: FP (draft -2 END already coded and kept -- survivor print below)\n")],
    329: [("str", T_ITEM,
          _fp("climb narrative (Rope +1 RNT mod coded below; no item txn here)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(329, [(GH, 2), (ROPE, 1)], [(4, 249), (None, 94)], "GH+2 Rope+1"))],
    330: [_hdr(330, "watchtower loot coded below (discover-the-following-items sentence; Gold Crown loot +2 coded here, ruling B)"),
         ("str", "discover the following items:",
          "discover the following items:\n// P2: source loot list printed (draft captures <p> only)\nIron Key, Sword, Halberd (Spear), enough food for 1 Meal, 2 Gold Crowns, 2 Arrows."),
         ("str", "-> sect315\n",
          _tunnel_loot(330, (("b25_has_iron_key", "Iron Key"),), (), (),
                       (("Sword", "Sword"), ("Spear", "Halberd (Spear)")),
                       2, 1, 2, "Leave the rest", WATCHTOWER_NOTE) + "-> sect315\n")],
    333: [("str", "uncovers the following items that may be of some use during your mission:",
          "uncovers the following items that may be of some use during your mission:\n// P2: source loot list printed (draft captures <p> only)\nEnough food for 2 Meals, 3 Arrows, 2 Swords, Axe, Dagger, Candlestick, Pewter Goblet, Dining Fork, Bottle of Wine, Torch."),
         ("str", T_ITEM + T_LINK,
          "// P2: mess-hall loot coded below (keep-any-of-the-above sentence; Candlestick/Dining Fork/Bottle of Wine are unrepresentable flavour loot with no mechanical use in source -- no txn coded for those three); 1-link consumed here\n"
          + _tunnel_loot(333, (("b25_has_pewter_goblet", "Pewter Goblet"),), (),
                         (("Torch", "Torch"),),
                         (("Sword", "Sword"), ("Axe", "Axe"), ("Dagger", "Dagger")),
                         3, 2, 0, "Leave the rest",
                         "mess-hall loot sentence (2 Swords recorded as one Sword token)"))],
    334: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(334, [(TELE, 2), (PATHMAN, 1)], [(4, 49), (8, 294), (None, 132)], "Telegnosis+2 GrandPathsmanship+1"))],
    338: [("str", T_GOLD + T_LINK,
          _fp("gold keyword is the copper lockplate (no pouch txn); single forward exit kept"))],
    339: [("str", T_ITEM,
          _fp("corpse-propped-door / trophy-hall narrative bridge (no take/record sentence)"))],
    340: [("str", T_MEAL + T_LINK,
          _meal_forced_comment(340, "; 1-link consumed by meal"))],
    341: [("str", T_ITEM,
          "// P2: Kai Weapon recovery coded below (find-your-lost-Kai-Weapon sentence erases the asterisk)\n"
          + _asterisk_clear())],
    342: [("str", T_GOLD + T_LINK,
          _fp("gold keyword is the copper lockplate (no pouch txn); single forward exit kept"))],
    345: [("str", T_NAV,
          "// P2: Kraan Pipe possession gate coded below (possess leg ->139 gated; do-not-possess ->71 kept open)\n"),
         _gate(139, PIPE)],
    346: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(346, [(GH, 3), (GWMKAI, 1)], [(3, 61), (6, 265), (None, 97)], "GH+3 GW-with-KaiWeapon-type+1"))],
    347: [("str", T_ITEM,
          "// P2: Kai-screen gate coded below (possess leg ->185 gated; do-not ->296 kept open)\n"),
         _gate(185, KAISCREEN)],
    349: [("str", T_LINK,
          "// P2: FP (draft Counterspell-backfire -2 END already coded and kept -- survivor print below)\n")],
}

# Survivor prints for draft-coded fixed END losses (amounts unchanged;
# print block mirrors the _loss shape, B24 P2 pattern).
SURVIVOR_LOSS = {7: 2, 23: 5, 26: 2, 36: 1, 37: 1, 38: 2, 40: 15, 54: 2,
                 80: 2, 88: 5, 103: 1, 112: 1, 138: 2, 155: 3, 159: 1,
                 164: 1, 179: 2, 191: 3, 194: 1, 204: 3, 212: 2,  # R1: 251 -2 and 296 -3 removed here (explicit _loss before meal/forfeit above)
                 254: 1, 275: 5, 283: 1, 289: 2, 294: 1, 301: 4,
                 309: 3, 314: 4, 328: 2, 349: 2}
for _sid, _n in SURVIVOR_LOSS.items():
    _pat = (r" *~ lw_end = lw_end - %d\n *~ check_death\(\)\n"
            r" *\{lw_dead:\n *-> game_over\n *\}\n" % _n)
    _block = ("// P2: survivor print (amount as drafted)\n"
              "{lw_dead == 0:\n"
              "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n"
              "}\n" % _n)
    if _sid not in PATCHES:
        PATCHES[_sid] = [_hdr(_sid, "survivor print coded below (amount as drafted)")]
    PATCHES[_sid].append(("regex", _pat, r"\g<0>" + _block))


# R1 review (Dec 11): choice-label honesty sweep.
#  (a) gated draft "[Use it.]" legs -> named after their gate condition;
#  (c) ungated complements claiming "(do) not possess" this Discipline/
#      Backpack Item/Special Item -> "<gated sibling label> or choose not
#      to use it/them." (possess-but-decline also lands on these legs);
#      garbled "[Do not presses this Discipline.]" included;
#  rank-gated complements "[Yet to attain ...]" -> explicit rank labels;
#  sect153 asterisk partition labels -> full possession sentences.
# Sect96 Sixth-Sense leg kept (P2 ruling verified: Sixth Sense is a basic
# discipline, has_disc always true for a GM -- both legs always offered).
R1_USE_MAP = (("b25_has_gm(KaiAlchemy) == 1", "Kai-alchemy"),
              ("b25_has_gm(MagiMagic) == 1", "Magi-magic"),
              ("b25_has_elementalism == 1", "Elementalism"),
              ("b25_has_iron_key == 1", "the Iron Key"),
              ("b25_has_copper_key == 1", "the Copper Key"),
              ("b25_has_rope == 1", "the Rope"))
R1_RANK_LABELS = {
    20: "Not of Defender rank or higher, or choose not to use Elementalism.",
    87: "Not of Guardian rank, or choose not to use Grand Huntmastery.",
    91: "Not of Superior rank or higher, or choose not to use Animal Mastery.",
    223: "Not of Guardian rank, or choose not to use either Discipline.",
    238: "Not of Sentinel rank or higher, or choose not to use Grand Weaponmastery.",
    304: "Not of Guardian rank, or choose not to use Elementalism.",
}
R1_USE_RE = re.compile(r"^\+ \{([^}]*)\} \[Use it(?: \(\d\))?\.")
R1_COMP_RE = re.compile(r"^\+ \[Do not (?:possess|presses) this (?:Discipline|Backpack Item|Special Item)(?:\.| or )")
R1_YET_RE = re.compile(r"^\+ \[Yet to attain[^\]]*\]")
R1_COMP_TXT_RE = re.compile(r"Do not (?:possess|presses) this (?:Discipline|Backpack Item|Special Item)\.")

# R2(B25): bare complements left by the R1 sweep ([Do not.] / [Not.] /
# [Nor a Bow, or ...] / [Choose not to use it|them|...]) are renamed from
# the preceding sibling choice labels in the same choice block.
R2_GENERIC_LABELS = {"Do not.", "Not.", "Choose not to use it.",
                     "Choose not to use them.", "Choose not to use any of them.",
                     "Choose not to use either of them."}
R2_GENERIC_RE = re.compile(
    r"\[(?:Do not\.|Not\.|Nor a [^\]]*|Choose not to use (?:it|them|any of them|either of them)\.)\]")


R2_USEIT_LABELS = {201: "Choose not to use your Bow.", 211: "Choose not to use your Bow."}
R2_ITBLOCK_LABELS = {168: "Choose not to use Kai-alchemy or Magi-magic or your Bow."}
# ^ all-ungated Use-it block at P2 (discipline gates arrive at P5, bow at P4)
# ^ ungated [Use it.] bow-wish siblings (gated Fire-your-Bow at P4, dests
# sects161/268); the referent is not derivable at P2 from the label alone.


R3_DONOT_LABELS = {253: "Cover them without searching them."}
R3_LABEL_RENAMES = {
    43: ("Continue.", "Do not examine it; continue on."),
    124: ("Continue.", "Do not examine it; continue on."),
    215: ("Avoid them.", "Avoid the flying creatures."),
    295: ("Avoid them.", "Avoid the flying creatures."),
    335: ("Avoid them.", "Avoid the flying creatures."),
    327: ("Attack them.", "Attack the bandits."),
}


def _r2_is_generic(label):
    return (label in R2_GENERIC_LABELS or label == "Use neither of them."
            or label.startswith(("Nor a ", "Nor either of these Disciplines",
                                 "Nor any of these Disciplines")))


def _r2_stem(label):
    s = label.rstrip(".")
    for pre in ("The Discipline of ", "Use ", "Fire "):
        if s.startswith(pre):
            return s[len(pre):]
    return s


def _r1_rename_pass(errors):
    """Rename draft choice labels per R1 sweep classes above (idempotent)."""
    patched = []
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, knot in knots.items():
            lines = knot.splitlines(keepends=True)
            changed = False
            prev_gated = None
            block = []  # R2: preceding simple (-> sectN) sibling labels in this choice block
            for i, ln in enumerate(lines):
                if ln.startswith("+ "):
                    _gm2 = re.search(r"\[([^\]]*)\]", ln)
                    _lab2 = _gm2.group(1) if _gm2 else None
                    if _lab2 is not None and not _r2_is_generic(_lab2) \
                            and not R1_COMP_RE.match(ln) and not R1_YET_RE.match(ln):
                        if re.search(r"-> sect\d+\s*$", ln.strip()):
                            _blab = _lab2
                            _mu0 = R1_USE_RE.match(ln)  # R1 Use-it siblings: store the renamed form
                            if _mu0:
                                for _frag0, _nm0 in R1_USE_MAP:
                                    if _frag0 in _mu0.group(1):
                                        _blab = "Use %s." % _nm0
                                        break
                            block.append(_blab)
                        else:
                            block = []  # tunnel/choice-body line: not a simple sibling
                elif ln.strip() == "" or (not ln[0].isspace() and not ln.startswith(("//", "#"))):
                    block = []
                if ln.startswith("+ ") and not R1_COMP_RE.match(ln) and not R1_YET_RE.match(ln):
                    # Track preceding choice label (gated at P2 for most
                    # complements; sect255 sibling gates only at P5).
                    # R1 fix: complement/Yet lines must NOT become their
                    # own sibling (prev updates from the line itself).
                    gm = re.search(r"\[([^\]]*)\]", ln)
                    if gm and not gm.group(1).startswith("Take ") and not _r2_is_generic(gm.group(1)):
                        prev_gated = gm.group(1).rstrip(".")
                if sid == 153 and "b25_kai_weapon_asterisk == 0" in ln and "Your Kai Weapon." in ln:
                    lines[i] = ln.replace("Your Kai Weapon.", "You possess your Kai Weapon.")
                    changed = True
                    continue
                if sid == 153 and "b25_kai_weapon_asterisk == 1" in ln and "[Do not.]" in ln:
                    lines[i] = ln.replace("Do not.", "You have lost your Kai Weapon.")
                    changed = True
                    continue
                _r3 = R3_LABEL_RENAMES.get(sid)
                if _r3 and ln.startswith("+ ") and "[%s]" % _r3[0] in ln:
                    lines[i] = ln.replace("[%s]" % _r3[0], "[%s]" % _r3[1]).replace(
                        "**%s**" % _r3[0], "**%s**" % _r3[1])
                    changed = True
                    continue
                _gm3 = re.search(r"\[([^\]]*)\]", ln)
                if _gm3 and _r2_is_generic(_gm3.group(1)):
                    _oldlab = _gm3.group(1)
                    if not block:
                        errors.append(f"sect{sid} R2 rename: generic complement {_oldlab!r} without sibling block")
                        continue
                    if block == ["Use it."] and sid in R2_USEIT_LABELS:
                        _newlab = R2_USEIT_LABELS[sid]
                    elif block == ["Use it."]:
                        errors.append(f"sect{sid} R2 rename: unresolved Use-it sibling for {_oldlab!r}")
                        continue
                    elif any(_b.startswith("Ever visited") for _b in block):
                        _newlab = "Have not visited Duadon."
                    elif len(block) == 1 and block[0].split(" ", 1)[0] in ("Attempt", "Search"):
                        if sid in R3_DONOT_LABELS:
                            _newlab = R3_DONOT_LABELS[sid]
                        else:
                            _sib = block[0].rstrip(".")
                            _newlab = "Do not " + _sib[0].lower() + _sib[1:] + "."
                    else:
                        if any(_b.split(" ", 1)[0] in ("Attempt", "Search") for _b in block):
                            errors.append(f"sect{sid} R2 rename: action sibling in multi-block for {_oldlab!r}")
                            continue
                        _stems = [_r2_stem(_b) for _b in block]
                        # R2: a surviving it-stem is necessarily an ungated
                        # Use-it sibling (gated ones were R1-mapped above or
                        # errored) -- in B25 those are the P4 bow legs.
                        if all(re.fullmatch(r"it( \(\d+\))?", _s) for _s in _stems):
                            if sid not in R2_ITBLOCK_LABELS:
                                errors.append(f"sect{sid} R2 rename: all-Use-it block without dict entry")
                                continue
                            _newlab = R2_ITBLOCK_LABELS[sid]
                            lines[i] = ln.replace("[%s]" % _oldlab, "[%s]" % _newlab).replace("**%s**" % _oldlab, "**%s**" % _newlab)
                            changed = True
                            continue
                        _stems = ["your Bow" if re.fullmatch(r"it( \(\d+\))?", _s) else _s for _s in _stems]
                        _newlab = "Choose not to use %s." % " or ".join(_stems)
                    if len(_newlab) > 85:
                        errors.append(f"sect{sid} R2 rename: derived label too long ({len(_newlab)}): {_newlab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % _oldlab, "[%s]" % _newlab).replace(
                        "**%s**" % _oldlab, "**%s**" % _newlab)
                    changed = True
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
                    lines[i] = re.sub(r"Use it(?: \(\d\))?\.", "Use %s." % name, ln)
                    changed = True
                    continue
                if R1_COMP_RE.match(ln):
                    if prev_gated is None:
                        errors.append(f"sect{sid} R1 rename: complement without gated sibling")
                        continue
                    pron = "them" if prev_gated.endswith("Buds") else "it"
                    _base = prev_gated
                    if len(_base) + 26 > 85 and " and have " in _base:
                        _base = _base.split(" and have ")[0]  # R1: rank-clause sibling label too long (sect139)
                    newlab = "%s or choose not to use %s." % (_base, pron)
                    lines[i] = R1_COMP_TXT_RE.sub(newlab, ln)
                    changed = True
                    continue
                if R1_YET_RE.match(ln):
                    if sid not in R1_RANK_LABELS:
                        errors.append(f"sect{sid} R1 rename: Yet-to-attain outside rank dict")
                        continue
                    lab = R1_RANK_LABELS[sid]
                    nl = re.sub(r"\[Yet to attain[^\]]*\]", "[%s]" % lab, ln)
                    nl = re.sub(r"\*\*Yet to attain[^\]]*\*\*", "**%s**" % lab, nl)
                    lines[i] = nl
                    changed = True
                    continue
            if changed:
                knots[sid] = "".join(lines)
                patched.append(sid)
                dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    for fname in CHUNKS:
        _t = read_text(FULL / fname)
        for _nm, _rx in (("Use-it", R1_USE_RE), ("possess-complement", R1_COMP_RE)):
            for _m in _rx.finditer(_t, re.M):
                errors.append(f"R1 rename residue {_nm}: {_m.group(0)[:80]!r}")
        for _m in re.finditer(r"^\+ \[Yet to attain", _t, re.M):
            errors.append("R1 rename residue Yet-to-attain")
        for _m in R2_GENERIC_RE.finditer(_t):
            errors.append(f"R2 rename residue generic complement: {_m.group(0)[:80]!r}")
    return patched


def split_pass(errors):
    """Split long sects into pages (cut block per sid, B24 P2 pattern)."""
    targets = {282: (2,)}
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
            if heal_idx is None:
                errors.append(f"sect{sid} missing healing anchor for split")
                continue
            prose_idxs = []
            for i in range(heal_idx + 1, len(lines)):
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


def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 25 first (then enrich_p1)")
    if res is None:
        return 1
    patched, skipped = res
    report_missing(patches, set(patched) | set(skipped), errors)
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    rn = _r1_rename_pass(errors)
    print(f"p2-r1-rename: patched={rn}")
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in ((49, "b25_kai_weapon_asterisk = 1"),
                        (341, "b25_kai_weapon_asterisk = 0"),
                        (153, "b25_kai_weapon_asterisk == 0"),
                        (153, "b25_kai_weapon_asterisk == 1"),
                        (49, "b25_visited_duadon == 1"),
                        (87, "b25_is_guardian()"),
                        (223, "b25_is_guardian()"),
                        (304, "b25_is_guardian()"),
                        (20, "b25_is_defender()"),
                        (91, "b25_is_superior()"),
                        (139, "b25_is_superior()"),
                        (238, "b25_is_sentinel()"),
                        (47, "b25_rank_level - 6"),
                        (318, "b25_rank_level - 7"),
                        (185, "forfeit185"),
                        (296, "forfeit296"),
                        (101, "b25_gain_gold(2)"),
                        (330, "b25_gain_gold(2)"),
                        (14, "b25_has_iron_key = 1"),
                        (273, "b25_has_iron_key = 0"),
                        (302, "b25_has_copper_key = 1"),
                        (246, "b25_has_kraan_pipe = 1"),
                        (213, "b25_has_kraan_pipe = 0"),
                        (345, "b25_has_kraan_pipe == 1"),
                        (202, "b25_has_dargorse_buds = 1"),
                        (141, "b25_has_dargorse_buds = 0"),
                        (292, "b25_has_dargorse_buds = 0"),
                        (79, "b25_obhanthor_doses = b25_obhanthor_doses + 2"),
                        (234, "b25_venell_doses = b25_venell_doses + 2"),
                        (163, "b25_satchwort_doses = b25_satchwort_doses + 2"),
                        (1, "b25_has_platinum_amulet = 1"),
                        (60, "b25_has_wolf_brooch = 1"),
                        (243, "b25_has_black_amulet == 1"),
                        (12, "b25_gnallia_meals = gn12"),
                        (83, "b25_require_meal()"),
                        (95, "b25_require_meal()"),
                        (129, "b25_require_meal_forced()"),
                        (251, "b25_require_meal_forced()"),
                        (340, "b25_require_meal_forced()"),
                        (10, "lw_end = lw_end - 2"),
                        (13, "lw_end = lw_end - 3"),
                        (52, "lw_end = lw_end - 3"),
                        (102, "lw_end = lw_end - 1"),
                        (156, "lw_end = lw_end - 1"),
                        (258, "lw_end = lw_end - 2"),
                        (262, "add_meals_partial(2)"),
                        (128, "roll == 1"),
                        (151, "roll == 1"),
                        (161, "b25_has_bow == 1"),
                        (346, "b25_gwm_with_kai_type()"),
                        (181, "hurl181"),
                        (103, "b25_lose_last_pack_item()"),
                        (53, "add_laumspur(2)"),
                        (209, "b25_has_finglas_potion = 1")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B24 pattern): in-pipeline p2 sees the P5-owned
    # TODOs; a final-chunk standalone rerun sees fewer/0.
    _deferred = {"immunity": 7, "temp-mods": 5, "evade-rounds": 7}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only deferred immunity7/temp-mods5/evade-rounds7, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
