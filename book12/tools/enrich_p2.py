#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 12 draft (idempotent, stdlib only).

Clears all 84 TODO instances across 73 sids (mech-item54/mech-meal8/
mech-gold3/nav-mech5/1-link-other10/evade-deferred4) + 11 extras + sect317 armoury (R2)
(Somm pre-choice 22/83/104/170/342, bow-loss/pre-shot 5/231/259/264,
Zejar consume 238, footnote note 220, armoury 317) = 85 patch keys: discipline/
rank/item/Kika/Gold/Medal declinable gates, pack/special/weapon/bow
takes with limits (Weapons2 incl Bow, Pack8 incl Meals/Gnallia/VAR
slots, Special12 pocket-flag abstract, Gold50 pouch, Kika side-pouch
+ sect61 stake), wearables (159/63), Adgana dose (145), Helshezag take
(240), Crystal Explosive/Black Cube/Black Key chains, meal gate
STRUCTURE only (Hunt6/plain2 classification; eat/starve consumption,
Curing tick and heal offers are P3), Somm-use pre-choice restructures
(22/67/83/104/170/291/342), bow loss + arrow pre-shots, splits 94/166.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + TODOs).

Requires book12/rules.ink P2 extensions (multi-slot pack_used, Kika/
stake/Gnallia + pocket/wearable VARs, b12_bonus_wearables, b12_weapons_
total, b12_add_gnallia, b12_offer_weapon/bow) before inklecate. Bare
**bold**; fix_bold_cond guards later. No new roll_rnt knots (expects
locked 40) and no new combat calls (expects locked 65).

Idempotent: knots with // P2: skipped (explicit); splits skip on
// P2: split long. Fails loudly (exit 1) if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"


def _meal_hunt(sid, note):
    return ("// P2: meal structure wild Hunt-exempt (eat/starve logic P3) (%s)\n" % note
            + "~ temp meal%d_hunt = 0\n" % sid
            + "{ b12_has_disc(Huntmastery):\n"
            + "    ~ meal%d_hunt = 1\n" % sid
            + "}\n")


def _meal_plain(sid, note):
    return ("// P2: meal structure plain Hunt-barred (eat/starve logic P3) (%s)\n" % note
            + "~ temp meal%d_plain = 1\n" % sid)


def _tl_pack(var, label):
    return ("+ { has_backpack == 1 and pack_used() < 8 and " + var + " == 0 } "
            + "[Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Backpack).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _tl_special(var, label):
    return ("+ { " + var + " == 0 } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Special).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _forced_special(sid, var, label):
    return ("~ temp had%d = %s\n" % (sid, var)
            + "{ had%d == 0:\n" % sid
            + "    ~ %s = 1\n" % var
            + "    **Took %s (Special).**\n" % label
            + "}\n"
            + "{ had%d == 1:\n" % sid
            + "    **Already have %s (Special).**\n" % label
            + "}\n")


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _kika_gain(n):
    return ("~ b12_kika = b12_kika + %d\n" % n
            + "**Took %d Kika. Kika: {b12_kika}.**\n" % n)


def _offers(weapons):
    return "".join("-> b12_offer_weapon(%s) ->\n" % w for w in weapons)


def _quiver_take():
    return ("+ { b12_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
            + "    ~ b12_has_quiver = 1\n"
            + "    **Took Quiver (Special).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _arrows_take(sid, n, quiver_gate=True):
    if n >= 6:
        sp = ("    ~ temp sp%d = 6 - b12_arrows\n" % sid
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n"
              + "    { sp%d > 6:\n" % sid
              + "        ~ sp%d = 6\n" % sid
              + "    }\n")
    else:
        sp = ("    ~ temp sp%d = %d\n" % (sid, n)
              + "    { b12_arrows + sp%d > 6:\n" % sid
              + "        ~ sp%d = 6 - b12_arrows\n" % sid
              + "    }\n"
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n")
    cond = "{ b12_has_quiver == 1 }" if quiver_gate else "{ b12_arrows < 6 }"
    extra = "" if quiver_gate else "    ~ b12_has_quiver = 1\n"
    return ("+ " + cond + " [Take Arrows.] **Take Arrows.**\n"
            + sp
            + "    ~ b12_arrows = b12_arrows + sp%d\n" % sid
            + extra
            + "    **Took {sp%d} Arrows. Arrows: {b12_arrows}.**\n" % sid
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _meal_partial_take(sid):
    return ("+ { has_backpack == 1 and pack_used() < 8 } [Take 1 Meal.] **Take 1 Meal.**\n"
            + "    ~ temp got%d = add_meals_partial(1)\n" % sid
            + "    { got%d > 0:\n" % sid
            + "        **Took {got%d} Meals. Meals: {meals}.**\n" % sid
            + "    }\n"
            + "    { got%d == 0:\n" % sid
            + "        **No room for Meal. Pack full or no Backpack.**\n"
            + "    }\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _somm_pre(sid, target):
    return ("// P2: Somm-use pre-choice (possess+wish ->sect%d else fight; post-combat Use choice removed)\n" % target
            + "+ { has_sommerswerd() == 1 } [Use the Sommerswerd.] **Use the Sommerswerd.** -> sect%d\n" % target
            + "+ [Fight.] **Fight.** ->\n"
            + "    -> fight%dx\n" % sid
            + "- (fight%dx)\n" % sid)


def _somm_post_removal(target, win_target):
    return ("regex",
            r"\+ \[[^\n]*?-> sect%d\n\+ \[[^\n]*?-> sect%d\n" % (target, win_target),
            "-> sect%d\n" % win_target)


def _preshot(sid, n):
    if n == 1:
        return ("~ temp fired%d = b12_use_arrow()\n" % sid
                + "{ fired%d == 1:\n" % sid
                + "    **Fired 1 Arrow. Arrows: {b12_arrows}.**\n"
                + "}\n")
    return ("~ temp fired%da = b12_use_arrow()\n" % sid
            + "~ temp fired%db = b12_use_arrow()\n" % sid
            + "~ temp fired%d = fired%da + fired%db\n" % (sid, sid, sid)
            + "{ fired%d > 0:\n" % sid
            + "    **Fired {fired%d} Arrows. Arrows: {b12_arrows}.**\n" % sid
            + "}\n")


PATCHES = {
    5: [("str",
         "// P1: unarmed R1 + timed <=4->232 else->148 win_branch (Bow loss P2-deferred)\n",
         "// P2: bow-loss + 1 arrow pre-shot (arrow shattered, Bow deleted)\n"
         + _preshot(5, 1)
         + "~ temp had5 = b12_has_bow\n"
         + "{ had5 == 1:\n"
         + "    ~ b12_has_bow = 0\n"
         + "    **Lost Bow.**\n"
         + "}\n"
         + "// P1: unarmed R1 + timed <=4->232 else->148 win_branch (Bow loss P2-deferred)\n")],
    10: [("str",
          "// TODO(mech-item)\n",
          "// P2: Huntmastery+Principalin gate 127 (301 open, declinable)\n"),
         _gate(127, "b12_has_disc(Huntmastery) and b12_is_principalin() == 1"),
         ("str", "+ {b12_has_disc(Huntmastery) and b12_is_principalin() == 1} [The Magnakai Discipline of Huntmastery.] **The Magnakai Discipline of Huntmastery.** -> sect127",
          "+ {b12_has_disc(Huntmastery) and b12_is_principalin() == 1} [The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.] **The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.** -> sect127")],
    19: [("str",
          "// TODO(mech-item)\n",
          "// P2: terminal no txn (wrong-name death, -> game_over kept)\n")],
    22: [("str",
          "// P1: missing-draft combat 17/22 ev-anytime (ev->96 win->349; Use-choice kept post, restructure P2)\n",
          _somm_pre(22, 247)
          + "// P1: missing-draft combat 17/22 ev-anytime (ev->96 win->349; Use-choice kept post, restructure P2)\n"),
         _somm_post_removal(247, 349)],
    29: [("str",
          "// TODO(mech-item)\n",
          "// P2: PsiScreen+Scion gate 141 (291 open, declinable)\n"),
         _gate(141, "b12_has_disc(PsiScreen) and b12_is_scion() == 1"),
         ("str", "+ {b12_has_disc(PsiScreen) and b12_is_scion() == 1} [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect141",
          "+ {b12_has_disc(PsiScreen) and b12_is_scion() == 1} [The Magnakai Discipline of Psi-screen and have reached the rank of Scion.] **The Magnakai Discipline of Psi-screen and have reached the rank of Scion.** -> sect141")],
    36: [("str",
          "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          _meal_hunt(36, "single ->10 kept"))],
    40: [("str",
          "// TODO(mech-item)\n",
          "// P2: terminal FP (Cube/Explosive destruction narrated, -> game_over kept)\n")],
    43: [("str",
          "// TODO(mech-item)\n",
          "// P2: Kika bribe pay half (INT floor remaining, single ->346 kept)\n"
          + "~ b12_kika = INT(b12_kika / 2)\n"
          + "**Paid half Kika. Kika: {b12_kika}.**\n")],
    44: [("str",
          "// TODO(1-link-other)\n",
          "// P2: -6 kept as coded (single ->55 kept)\n")],
    52: [("str",
          "// TODO(mech-item)\n",
          "// P2: takes Sword(Short Sword dup)/Dagger offers + Rope pack + 20 Kika (single ->297 kept)\n"
          + _offers(["Sword", "Dagger"])
          + _kika_gain(20)
          + "+ { has_backpack == 1 and pack_used() < 8 and pack ? Rope == 0 } [Take Rope.] **Take Rope.**\n"
          + "    ~ add_pack(Rope)\n"
          + "    **Took Rope (Backpack).**\n"
          + "+ [Leave it.] **Leave it.**\n"
          + "    **Left it.**\n"
          + "-\n")],
    # R5/tunnel-sweep (book12) CRASH FIX: sect61 stake branch formerly ended
    # ->-> (tunnel return) in a normal-divert knot (sole entry sect184
    # `-> sect61`, no tunnel frame) -- inkcpp_cl pop_frame crash (B21 R2 /
    # B29 R5 class). This branch is the stepper LOOP, not an exit: no "-"
    # gather follows the weave (bet legs divert sect265/225), so plain
    # fallthrough would fall off the knot end. Loop to stake61 gather
    # (shop-loop pattern) to re-present choices with updated stake.
    61: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: Kika stake stepper (min 10 player-chosen, deducted here; fighter legs gated stake>=10 (R1); settles 265 double-credit / 225 erase)\n"
          + "- (stake61)\n"
          + "+ { b12_kika >= 10 } [Stake 10 more Kika.] **Stake 10 more Kika.** ->\n"
          + "    ~ b12_kika = b12_kika - 10\n"
          + "    ~ b12_stake = b12_stake + 10\n"
          + "    **Staked {b12_stake} Kika. Kika: {b12_kika}.**\n"
          + "    -> stake61\n"),
         ("str",
          "+ [Bet on the orange-skinned reptilian fighter.] **Bet on the orange-skinned reptilian fighter.** -> sect265\n",
          "+ {b12_stake >= 10} [Bet on the orange-skinned reptilian fighter.] **Bet on the orange-skinned reptilian fighter.** -> sect265\n"),
         ("str",
          "+ [Bet on the blue-skinned humanoid.] **Bet on the blue-skinned humanoid.** -> sect225\n",
          "+ {b12_stake >= 10} [Bet on the blue-skinned humanoid.] **Bet on the blue-skinned humanoid.** -> sect225\n")],
    63: [("str",
          "// TODO(mech-item)\n",
          "// P2: Kagonite Chainmail worn auto (take choice at sect317; +3 CS wearables, +1 END/max here, stacks under armour; single ->188 kept)\n"
          + "{ b12_has_kagonite == 0:\n"
          + "    ~ b12_has_kagonite = 1\n"
          + "    ~ lw_end = lw_end + 1\n"
          + "    ~ lw_end_max = lw_end_max + 1\n"
          + "    **Wearing Kagonite Chainmail. +3 CS +1 END.**\n"
          + "}\n")],
    67: [("str",
          "// TODO(mech-item)\n",
          _somm_pre(67, 208))],
    69: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP (Crystal Explosive consumed at sect76 use site; terminal -> game_over kept)\n")],
    76: [("str",
          "// TODO(mech-item)\n",
          "// P2: CrystalExplosive gate+consume on use choice (210 open, declinable)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect69\n",
          "+ { b12_has_crystal_explosive == 1 } [Use the Crystal Explosive.] **Use the Crystal Explosive.** ->\n"
          + "    ~ b12_has_crystal_explosive = 0\n"
          + "    **Used Crystal Explosive (Special).**\n"
          + "    -> sect69\n")],
    79: [("str",
          "// TODO(mech-item)\n",
          "// P2: takes Sword/Dagger/Bow offers + Quiver + 4 Arrows (cap6) + 30 Kika; armour footnote5 FP no record/no END bonus (single ->200 kept)\n"
          + _offers(["Sword", "Dagger"])
          + "-> b12_offer_bow ->\n"
          + _quiver_take()
          + _arrows_take(79, 4)
          + _kika_gain(30))],
    83: [("str",
          "// P1: ignore LW losses R1-2 (win->228; Somm-use post-choice kept, restructure P2)\n",
          _somm_pre(83, 208)
          + "// P1: ignore LW losses R1-2 (win->228; Somm-use post-choice kept, restructure P2)\n"),
         _somm_post_removal(208, 228)],
    93: [("str",
          "// TODO(mech-item)\n",
          "// P2: Gnallia Meals take partial <=10 (pack slots; +2 END eat logic P3; single ->303 kept)\n"
          + "+ { has_backpack == 1 and pack_used() < 8 and b12_gnallia_meals == 0 } [Take Gnallia Meals.] **Take Gnallia Meals.**\n"
          + "    ~ temp got93 = b12_add_gnallia(10)\n"
          + "    { got93 > 0:\n"
          + "        **Took {got93} Gnallia Meals (+2 END each). Gnallia: {b12_gnallia_meals}.**\n"
          + "    }\n"
          + "    { got93 == 0:\n"
          + "        **No room for Gnallia Meals. Pack full or no Backpack.**\n"
          + "    }\n"
          + "+ [Leave it.] **Leave it.**\n"
          + "    **Left it.**\n"
          + "-\n")],
    94: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn in-sid (CrystalExplosive gift lives in sect166; single ->166 kept)\n")],
    95: [("str",
          "// TODO(mech-item)\n",
          "// P2: BlackCube gate 40 (320 open, declinable)\n"),
         _gate(40, "b12_has_black_cube == 1")],
    104: [("str",
          "// P1: Helshezag +5 if held (+perm R2+) (win->164; Somm-use post-choice kept P2)\n",
          _somm_pre(104, 208)
          + "// P1: Helshezag +5 if held (+perm R2+) (win->164; Somm-use post-choice kept P2)\n"),
         _somm_post_removal(208, 164)],
    112: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn (mount mention only; single ->36 kept)\n")],
    119: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; 274/347 both open)\n")],
    126: [("str",
          "// TODO(mech-gold)\n",
          "// P2: no GC spend coded (bribe rejected narratively, capture ->250 kept; gold gate lives at sect314)\n")],
    128: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; 274/39 both open)\n")],
    130: [("str",
          "// TODO(nav-mech)\n",
          "// P2: BlackKey gate 278 (29 open, declinable)\n"),
         _gate(278, "b12_has_black_key == 1")],
    134: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn in-sid (stake settles 225/265; single ->326 kept)\n")],
    137: [("str",
          "// TODO(mech-meal)\n",
          _meal_hunt(137, "single ->165 kept"))],
    138: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn in-sid (shard mention; 261/168 choices kept open)\n")],
    139: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes Spear/Dagger/Axe offers + Tobacco/Wine/Pipe/IronKey pack + 60 Kika + 1 Meal partial (single ->257 kept)\n"
          + _offers(["Spear", "Dagger", "Axe"])
          + _tl_pack("b12_has_tobacco", "Tobacco")
          + _tl_pack("b12_has_wine", "Wine")
          + _tl_pack("b12_has_pipe", "Pipe")
          + _tl_pack("b12_has_iron_key", "Iron Key")
          + _kika_gain(60)
          + _meal_partial_take(139))],
    142: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP no txn (adjective mention only; 24/115 choices kept)\n")],
    144: [("str",
          "// TODO(mech-meal)\n",
          _meal_plain(144, "locked cabin, choices kept"))],
    145: [("str",
          "// TODO(mech-item)\n",
          "// P2: Adgana dose take+use choice (+6/+3 CS next combat via b12_adgana_bonus; addiction roll gated on taken)\n"
          + "+ [Take the Dose and use it before your next combat.] **Take the Dose and use it before your next combat.**\n"
          + "    ~ b12_has_adgana = 1\n"
          + "    ~ b12_adgana_bonus = 6\n"
          + "    { b12_adgana_ever_used == 1:\n"
          + "        ~ b12_adgana_bonus = 3\n"
          + "    }\n"
          + "    **Took Dose of Adgana (Special pocket). Next combat +{b12_adgana_bonus} CS.**\n"
          + "+ [Leave the dose.] **Leave the dose.**\n"
          + "    **Left it.**\n"
          + "-\n"),
         ("str",
          "{ roll <= addict145:",
          "{ b12_has_adgana == 1:\n"
          + "    ~ b12_adgana_ever_used = 1\n"
          + "}\n"
          + "{ b12_has_adgana == 1 and roll <= addict145:")],
    154: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn (robe disguise worn, no Action Chart record in-sid; single ->235 kept)\n")],
    157: [("str",
          "// TODO(mech-meal)\n",
          _meal_hunt(157, "choices kept"))],
    159: [("str",
          "// TODO(mech-item)\n",
          "// P2: Bronin Vest (not with Chainmail) + Silver Bracers takes worn Special (+CS wearables, +1 END/max at take; single ->262 kept)\n"
          + "+ { b12_has_bronin == 0 and special ? Chainmail == 0 } [Take Bronin Vest.] **Take Bronin Vest.**\n"
          + "    ~ b12_has_bronin = 1\n"
          + "    ~ lw_end = lw_end + 1\n"
          + "    ~ lw_end_max = lw_end_max + 1\n"
          + "    **Took Bronin Vest (Special, worn). +3 CS +1 END.**\n"
          + "+ [Leave it.] **Leave it.**\n"
          + "    **Left it.**\n"
          + "-\n"
          + "+ { b12_has_bracers == 0 } [Take Silver Bracers.] **Take Silver Bracers.**\n"
          + "    ~ b12_has_bracers = 1\n"
          + "    ~ lw_end = lw_end + 1\n"
          + "    ~ lw_end_max = lw_end_max + 1\n"
          + "    **Took Silver Bracers (Special, worn). +2 CS +1 END.**\n"
          + "+ [Leave it.] **Leave it.**\n"
          + "    **Left it.**\n"
          + "-\n")],
    162: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Kika bribe gate 43 (27 combat open, declinable)\n"),
         _gate(43, "b12_kika > 0")],
    166: [("str",
          "// TODO(mech-item)\n",
          "// P2: CrystalExplosive forced Special take + Somm gate 282 (229 open, declinable)\n"
          + _forced_special(166, "b12_has_crystal_explosive", "Crystal Explosive\n".replace("\n", ""))),
         _gate(282, "has_sommerswerd() == 1")],
    170: [("str",
          "// P1: immune-both (win->280; Somm-use post-choice kept P2)\n",
          _somm_pre(170, 208)
          + "// P1: immune-both (win->280; Somm-use post-choice kept P2)\n"),
         _somm_post_removal(208, 280)],
    172: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn beyond P1 fall loss (single ->222 kept)\n")],
    174: [("str",
          "// TODO(mech-meal)\n",
          _meal_hunt(174, "choices kept"))],
    179: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Black Cube take (Backpack 1 slot; hazard carried to sect95/40; single ->263 kept)\n"
          + _tl_pack("b12_has_black_cube", "Black Cube"))],
    184: [("str",
          "// TODO(mech-item)\n// TODO(nav-mech)\n",
          "// P2: Kika>=10 bet gate 61 (254 open, declinable)\n"),
         _gate(61, "b12_kika >= 10")],
    187: [("str",
          "// TODO(mech-item)\n",
          "// P2: Zejar-dulaga take Special in Quiver (discard 1 Arrow in favour if at 6; 54/29 choices kept)\n"
          + "+ { b12_has_zejar == 0 } [Take Zejar-dulaga.] **Take Zejar-dulaga.**\n"
          + "    ~ b12_has_zejar = 1\n"
          + "    { b12_arrows >= 6:\n"
          + "        ~ b12_arrows = b12_arrows - 1\n"
          + "        **Took Zejar-dulaga (Special, Quiver). Discarded 1 Arrow in favour.**\n"
          + "    - else:\n"
          + "        **Took Zejar-dulaga (Special, Quiver).**\n"
          + "    }\n"
          + "+ [Leave it.] **Leave it.**\n"
          + "    **Left it.**\n"
          + "-\n")],
    188: [("str",
          "// TODO(mech-item)\n",
          "// P2: Curing-or-Principalin gate 145 (201 open, declinable)\n"),
         _gate(145, "b12_has_disc(Curing) or b12_is_principalin() == 1"),
         ("str",
          "+ {b12_has_disc(Curing) or b12_is_principalin() == 1} [The Magnakai Discipline of Curing or have reached the Kai rank of Principalin or.] **The Magnakai Discipline of Curing or have reached the Kai rank of Principalin or.** -> sect145",
          "+ {b12_has_disc(Curing) or b12_is_principalin() == 1} [The Magnakai Discipline of Curing or have reached the Kai rank of Principalin.] **The Magnakai Discipline of Curing or have reached the Kai rank of Principalin.** -> sect145")],
    200: [("str",
          "// TODO(mech-item)\n",
          "// P2: PsiSurge+Principalin gate 17 + Invisibility+Scion gate 167 (314 open, declinable)\n"),
         _gate(17, "b12_has_disc(PsiSurge) and b12_is_principalin() == 1"),
         _gate(167, "b12_has_disc(Invisibility) and b12_is_scion() == 1"),
         ("str", "+ {b12_has_disc(PsiSurge) and b12_is_principalin() == 1} [The Magnakai Discipline of Psi-surge.] **The Magnakai Discipline of Psi-surge.** -> sect17",
          "+ {b12_has_disc(PsiSurge) and b12_is_principalin() == 1} [The Magnakai Discipline of Psi-surge and have reached the rank of Principalin.] **The Magnakai Discipline of Psi-surge and have reached the rank of Principalin.** -> sect17"),
         ("str", "+ {b12_has_disc(Invisibility) and b12_is_scion() == 1} [The Magnakai Discipline of Invisibility.] **The Magnakai Discipline of Invisibility.** -> sect167",
          "+ {b12_has_disc(Invisibility) and b12_is_scion() == 1} [The Magnakai Discipline of Invisibility and have reached the rank of Scion.] **The Magnakai Discipline of Invisibility and have reached the rank of Scion.** -> sect167")],
    201: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn (herb pouch cast aside, never slotted; single ->274 kept)\n")],
    202: [("str",
          "// TODO(mech-item)\n",
          "// P2: Kika bribe erase all (295/328 choices kept)\n"
          + "~ temp lost202 = b12_kika\n"
          + "~ b12_kika = 0\n"
          + "**Paid {lost202} Kika. Kika: {b12_kika}.**\n")],
    206: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn beyond P1 Rope+1 check (Rope retained, RNT kept)\n")],
    220: [("str",
          "}\n-> sect280\n",
          "}\n"
          + "// P2: footnote6 route note (unreachable-route erratum; no divert invented, -2 kept, ->280 kept)\n"
          + "-> sect280\n")],
    221: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Kika bribe gate 108 (281 open, declinable; no deduction stated at sect108)\n"),
         _gate(108, "b12_kika > 0")],
    225: [("str",
          "// TODO(1-link-other)\n",
          "// P2: Kika stake lost (deducted at sect61, erase stake here; single ->134 kept)\n"
          + "~ temp lost225 = b12_stake\n"
          + "~ b12_stake = 0\n"
          + "**Lost {lost225} Kika staked. Kika: {b12_kika}.**\n")],
    228: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: takes Dagger/Sword/Axe offers (Short Sword dup Sword) + 40 Kika + Blanket/BlackKey pack (single ->280 kept)\n"
          + _offers(["Dagger", "Sword", "Axe"])
          + _kika_gain(40)
          + _tl_pack("b12_has_blanket", "Blanket")
          + _tl_pack("b12_has_black_key", "Black Key"))],
    229: [("str",
          "// TODO(mech-item)\n",
          "// P2: Golden Amulet forced Special take (overcap-allowed in source, pocket abstract; single ->325 kept)\n"
          + _forced_special(229, "b12_has_golden_amulet", "Golden Amulet"))],
    230: [("str",
          "// TODO(mech-item)\n",
          "// P2: no txn in-sid (Vashna/Helshezag possession route mods are P1-coded; ->78 kept)\n")],
    231: [("str",
          "// P1: verified plain (win->182)\n",
          "// P2: 1 arrow pre-shot (leader drops)\n"
          + _preshot(231, 1)
          + "// P1: verified plain (win->182)\n")],
    232: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; 274/347 both open)\n")],
    235: [("str",
          "// TODO(mech-item)\n",
          "// P2: Green Mask forced Special take (overcap-allowed in source, pocket abstract; single ->293 kept)\n"
          + _forced_special(235, "b12_has_green_mask", "Green Mask"))],
    238: [("str",
          "-> sect50\n",
          "// P2: Zejar-dulaga consumed on use (0-safe; single ->50 kept)\n"
          + "{ b12_has_zejar == 1:\n"
          + "    ~ b12_has_zejar = 0\n"
          + "    **Used Zejar-dulaga (Special).**\n"
          + "}\n"
          + "-> sect50\n")],
    240: [("str",
          "// TODO(mech-item)\n",
          "// P2: Helshezag optional Special take (discard-in-favour abstracted pocket; Bow gate on Use-it choice)\n"
          + _tl_special("b12_has_helshezag", "Helshezag")),
         _gate(310, "b12_bow_held() == 1 and b12_arrows > 0")],
    245: [("str",
          "// TODO(mech-item)\n",
          "// P2: Bow lost (erase Bow, arrows retained unusable; single ->268 kept)\n"
          + "~ temp had245 = b12_has_bow\n"
          + "{ had245 == 1:\n"
          + "    ~ b12_has_bow = 0\n"
          + "    **Lost Bow.**\n"
          + "}\n"
          + "{ had245 == 0:\n"
          + "    **No Bow to lose.**\n"
          + "}\n")],
    246: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Black Key take (Backpack 1 slot; gate lives at sect130; single ->130 kept)\n"
          + _tl_pack("b12_has_black_key", "Black Key"))],
    258: [("str",
          "// TODO(mech-item)\n~ lw_end = lw_end - 8\n",
          "// P2: ring-reduced loss -8 else -3 if Psychic/Grey ring held (Vet flags 0-safe P4; ->176 kept)\n"
          + "~ temp loss258 = 8\n"
          + "{ b12_has_psychic_ring == 1 or b12_has_grey_ring == 1:\n"
          + "    ~ loss258 = 3\n"
          + "}\n"
          + "~ lw_end = lw_end - loss258\n"
          + "**Lost {loss258} END. (END: {lw_end})**\n")],
    259: [("str",
          "// P1: unarmed R1-2 unless Hunt + timed <=3->272 else->155 win_branch\n",
          "// P2: 2 arrows pre-shot (gunner kill + deflect)\n"
          + _preshot(259, 2)
          + "// P1: unarmed R1-2 unless Hunt + timed <=3->272 else->155 win_branch\n")],
    264: [("str",
          "// P1: psychic x2 (win->153)\n",
          "// P2: 1 arrow pre-shot (non-vital hit, Bow kept)\n"
          + _preshot(264, 1)
          + "// P1: psychic x2 (win->153)\n")],
    265: [("str",
          "// TODO(mech-item)\n",
          "// P2: Kika stake win double-credit (stake deducted at sect61; single ->134 kept)\n"
          + "~ temp won265 = b12_stake * 2\n"
          + "~ b12_kika = b12_kika + won265\n"
          + "~ b12_stake = 0\n"
          + "**Won {won265} Kika. Kika: {b12_kika}.**\n")],
    271: [("str",
          "// TODO(mech-meal)\n// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(1-link-other)\n",  # Dec 11: +mech-gold (shared-draft list para)
          "// P2: takes Sword/Axe/Broadsword/Dagger/Mace offers + Bow + Quiver/6Arrows + 400 Kika, then meal structure wild (single ->200 kept)\n"
          + _offers(["Sword", "Axe", "Broadsword"])
          + "-> b12_offer_bow ->\n"
          + _quiver_take()
          + _arrows_take(271, 6)
          + _offers(["Dagger", "Mace"])
          + _kika_gain(400)
          + _meal_hunt(271, "after takes, single ->200 kept"))],
    282: [("str",
          "// TODO(mech-item)\n",
          "// P2: Korlinium Scabbard forced Special take (cap-exempt in source, pocket abstract; single ->229 kept)\n"
          + _forced_special(282, "b12_has_scabbard", "Korlinium Scabbard"))],
    283: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: free elect kept (no combat in-sid; 104/242 both open)\n")],
    284: [("str",
          "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          _meal_hunt(284, "single ->146 kept"))],
    291: [("str",
          "// TODO(mech-item)\n",
          _somm_pre(291, 208))],
    342: [("str",
          "// P1: Helshezag +5 if held (+perm R2+) (win->106; Somm-use post-choice kept P2)\n",
          _somm_pre(342, 208)
          + "// P1: Helshezag +5 if held (+perm R2+) (win->106; Somm-use post-choice kept P2)\n"),
         _somm_post_removal(208, 106)],
    300: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn (equipment check flavour only; single ->196 kept)\n")],
    307: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn beyond P1 psychic combat (single/win kept)\n")],
    310: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: 1 arrow fired at Death Knight + takes Spear/Axe/Dagger offers + 60 Kika + Wine/Tobacco/Pipe/IronKey pack + 1 Meal partial (single ->257 kept)\n"
          + _preshot(310, 1)
          + _offers(["Spear", "Axe", "Dagger"])
          + _kika_gain(60)
          + _tl_pack("b12_has_wine", "Wine")
          + _tl_pack("b12_has_tobacco", "Tobacco")
          + _tl_pack("b12_has_pipe", "Pipe")
          + _tl_pack("b12_has_iron_key", "Iron Key")
          + _meal_partial_take(310))],
    308: [("str",
          "+ [Take either or both of the Backpack Items, or leave them undisturbed.] **Take either or both of the Backpack Items, or leave them undisturbed.** -> sect263\n",
          "// P2: search offers Key+Cube on the non-Divination leg (R3; Divination leg ->179 Cube offer kept)\n"
          + "+ [Take either or both of the Backpack Items, or leave them undisturbed.] **Take either or both of the Backpack Items, or leave them undisturbed.**\n"
          + "-\n"
          + _tl_pack("b12_has_black_key", "Black Key")
          + _tl_pack("b12_has_black_cube", "Black Cube")
          + "-> sect263\n")],
    314: [("str",
          "// TODO(nav-mech)\n",
          "// P2: three bribe gates (Kika>0 ->202 / Gold>0 ->126 / Medal ->269; no raw fallback, all gated honest)\n"),
         _gate(202, "b12_kika > 0"),
         _gate(126, "gold > 0"),
         _gate(269, "b12_has_medal == 1"),
         ("str", "+ {b12_kika > 0} [Offer them as a bribe.] **Offer them as a bribe.** -> sect202",
          "+ {b12_kika > 0} [Offer your Kika as a bribe.] **Offer your Kika as a bribe.** -> sect202"),
         ("str", "+ {gold > 0} [Offer them as a bribe (2).] **Offer them as a bribe (2).** -> sect126",
          "+ {gold > 0} [Offer your Gold Crowns as a bribe.] **Offer your Gold Crowns as a bribe.** -> sect126"),
         ("str", "+ {b12_has_medal == 1} [Offer that as a bribe.] **Offer that as a bribe.** -> sect269",
          "+ {b12_has_medal == 1} [Offer your Medal as a bribe.] **Offer your Medal as a bribe.** -> sect269")],
    317: [("str",
          "+ [Take this magical chainmail vest.] **Take this magical chainmail vest.** -> sect63\n",
          "// P2: armoury takes (R2: raw UL room; Sword/Axe/Dagger offers + Bow + 4 Arrows cap6 + Rope/Herbs pack; Herbs inert souvenir, B12 Laumspur is Potion-only per equipmnt; vest choices kept; R3 arrows take sets quiver (raw UL lists Bow+4 Arrows, no Quiver item))\n"
          + _offers(["Sword", "Axe", "Dagger"])
          + "-> b12_offer_bow ->\n"
          + _arrows_take(317, 4, quiver_gate=False)
          + "+ { has_backpack == 1 and pack_used() < 8 and pack ? Rope == 0 } [Take Rope.] **Take Rope.**\n"
          + "    ~ add_pack(Rope)\n"
          + "    **Took Rope (Backpack).**\n"
          + "+ [Leave it.] **Leave it.**\n"
          + "    **Left it.**\n"
          + "-\n"
          + "+ { has_backpack == 1 and pack_used() < 8 and pack ? Herbs == 0 } [Take Pouch of Herbs.] **Take Pouch of Herbs.**\n"
          + "    ~ add_pack(Herbs)\n"
          + "    **Took Pouch of Herbs (Backpack).**\n"
          + "+ [Leave it.] **Leave it.**\n"
          + "    **Left it.**\n"
          + "-\n"
          + "+ [Take this magical chainmail vest.] **Take this magical chainmail vest.** -> sect63\n")],
    320: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn (name-knowledge choice pair kept open honest; 138/19 kept)\n")],
    322: [("str",
          "// TODO(mech-item)\n",
          "// P2: takes Sword(3 swords dup)/Dagger offers + 40 Kika + Pipe/Whip pack (single ->297 kept)\n"
          + _offers(["Sword", "Dagger"])
          + _kika_gain(40)
          + _tl_pack("b12_has_pipe", "Pipe")
          + _tl_pack("b12_has_whip", "Whip"))],
    333: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn beyond coded -4 (single ->36 kept)\n")],
    334: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn beyond P1 RNT (enemy arrow flavour; RNT kept)\n")],
    336: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP (Bow-drop flavour for hand combat, Bow retained B11-105 parity; single ->175 kept)\n")],
    338: [("str",
          "// TODO(mech-meal)\n",
          _meal_plain(338, "locked cabin, choices kept"))],
    339: [("str",
          "// TODO(mech-item)\n",
          "// P2: FP no txn (envelope untracked at acquisition sect229 Gold-Only marking; single ->241 kept)\n")],
    350: [("str",
          "// TODO(mech-item)\n",
          "// P2: CrystalExplosive consumed if held before END (terminal, single ->END kept)\n"
          + "~ temp had350 = b12_has_crystal_explosive\n"
          + "{ had350 == 1:\n"
          + "    ~ b12_has_crystal_explosive = 0\n"
          + "    **Used Crystal Explosive (Special).**\n"
          + "}\n")],
}


def split_pass(errors):
    """Split 94 (cut after blk4) and 166 (cut after blk4) into pages <=40 wrapped."""
    targets = {94: (4,), 166: (4,)}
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
            new_knot = "".join(lines)
            if sid == 94 and "-> sect166" not in new_knot:
                errors.append("sect94 split broke divert 166")
                continue
            if sid == 166 and ("-> sect282" not in new_knot or "-> sect229" not in new_knot):
                errors.append("sect166 split broke diverts 282/229")
                continue
            knots[sid] = new_knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    return patched, skipped


# Dec 11: shared-draft <ul> list paras (draft.py __list__) add new TODO
# categories at list sects (detect_flags over li text). Consume each with a
# neutral marker op: list prose is now printed by draft, txns unchanged
# (all pre-list coding kept; no new txn at these sects for these cats).
PATCHES.setdefault(52, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(79, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(139, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(228, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(310, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(317, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))
PATCHES.setdefault(322, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 12 first (then enrich_p1)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(patches, set(patched) | set(skipped), errors)
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in ((10, "b12_is_principalin"), (29, "b12_is_scion"),
                        (95, "b12_has_black_cube"), (130, "b12_has_black_key"),
                        (162, "b12_kika > 0"), (184, "b12_kika >= 10"),
                        (221, "b12_kika > 0"), (314, "b12_has_medal"),
                        (314, "gold > 0"), (314, "Offer your Medal as a bribe."),
                        (308, "Took Black Key (Backpack)."), (308, "Took Black Cube (Backpack)."),
                        (317, "b12_has_quiver = 1"), (188, "b12_has_disc(Curing)"),
                        (200, "b12_has_disc(PsiSurge)"), (200, "b12_has_disc(Invisibility)"),
                        (240, "b12_has_helshezag"), (240, "b12_bow_held"),
                        (166, "b12_has_crystal_explosive"), (166, "has_sommerswerd"),
                        (76, "b12_has_crystal_explosive = 0"),
                        (145, "b12_adgana_bonus"), (145, "b12_has_adgana == 1 and roll"),
                        (61, "b12_stake"), (61, "stake61"),
                        (265, "b12_stake * 2"), (225, "lost225"),
                        (43, "INT(b12_kika / 2)"), (202, "b12_kika = 0"),
                        (258, "b12_has_psychic_ring"), (246, "b12_has_black_key"),
                        (179, "b12_has_black_cube"), (93, "b12_add_gnallia"),
                        (159, "b12_has_bronin"), (159, "b12_has_bracers"),
                        (63, "b12_has_kagonite"), (187, "b12_has_zejar"),
                        (238, "b12_has_zejar = 0"), (229, "b12_has_golden_amulet"),
                        (235, "b12_has_green_mask"), (282, "b12_has_scabbard"),
                        (245, "b12_has_bow = 0"), (310, "b12_use_arrow"),
                        (5, "b12_has_bow = 0"), (231, "b12_use_arrow"),
                        (259, "fired259"), (264, "b12_use_arrow"),
                        (52, "b12_offer_weapon"), (52, "b12_kika = b12_kika + 20"),
                        (79, "b12_offer_bow"), (79, "b12_has_quiver"),
                        (271, "b12_offer_bow"), (271, "b12_kika = b12_kika + 400"),
                        (139, "b12_has_tobacco"), (228, "b12_has_blanket"),
                        (322, "b12_has_whip"), (350, "b12_has_crystal_explosive = 0"),
                        (36, "meal36_hunt"), (137, "meal137_hunt"),
                        (144, "meal144_plain"), (338, "meal338_plain"),
                        (271, "meal271_hunt"),
                        (22, "fight22"), (67, "fight67"), (83, "fight83"),
                        (104, "fight104"), (170, "fight170"),
                        (291, "fight291"), (342, "fight342"),
                        (94, "split long"), (166, "split long"),
                        (220, "footnote6"),
                        (317, "b12_offer_weapon(Sword)"), (317, "b12_offer_bow"),
                        (317, "Took Pouch of Herbs (Backpack)."),
                        (317, "Took Rope (Backpack)."),
                        (10, "rank of Principalin"), (29, "rank of Scion"),
                        (200, "rank of Principalin"), (200, "rank of Scion")):
        _txt = _tables.get(_sid, "")
        if _need not in _txt:
            # R1 supersede: P3 replaces the P2 meal-structure temps with
            # b12_require_meal()/b12_require_meal_plain() logic calls.
            if _need.startswith("meal") and ("b12_require_meal(" in _txt or "b12_require_meal_plain(" in _txt):
                continue
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    for _sid in (22, 83, 104, 170, 342):
        if "+ [Use it.]" in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} stale post-combat Use choice still present")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if sum(counts.values()) != 0:
        errors.append(f"P2 TODO remaining {sum(counts.values())} (want 0)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
