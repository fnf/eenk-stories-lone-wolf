#!/usr/bin/env python3
"""P5 combat + combat-adjacent offers for Book 28 (idempotent).

Re-derived for B28 from B28 source XHTML maintext/footnotes +
equipmnt/discplnz frontmatter (Dec 12; see decisions.log p5-*).
Mechanism mirrors book27/tools/enrich_p5.py at HEAD (sect-side
setters immediately before each combat call, cleared at every clone
exit by b28_clear_combat_flags, fail-loud source census) with every
sect number/stat/digit B28-censused. Combat base stats (CS/END) are
the P1-locked census and are NOT changed here (call args verified
exact per sect below). P2/P3/P4 pre-combat blocks sit before the
combat calls and are preserved untouched: P5 setters are inserted
at the call line (after any P4 onset spend, which stays above its
setter), so P2 pre-combat losses (sects17/18/243/262), P4 spends
(sects73/186/276) and the P4 notice all stay in place.

Combat calls: plain combat() x27 only (0 combat_* variants asserted
-- MC parser counts plain forms, B27 chunk shape). Evade parameters
x0 bookwide in combat27 (allow_evade=0 / evade_rounds=0 at all 27
calls asserted; no evade tunnels).

Psychic immunity verdict (census below): NO immunity family is
proven in B28. Draft immune_mb args are 0 x27; source maintext
"immune" hits x0 bookwide; mindblast words in combat27 x0;
kai-surge/kai-blast/psi-surge/psi-screen words in combat27 x0.
Sect254 "psychic" wording is a one-off pre-combat narrative attack
(the opening sentence precedes the labelled block; the printed
enemy is the remaining confederates) -- it confers no immunity
parameter and blocks no player psychic form, so immune_mb stays 0
at sect254 and every psychic toggle stays open there (ruling
p5-immunity). No b28_kai_immune / no-psychic setter is carried
(lean clone: no inert readers).

Temp CS mods (draft TODO(temp-mods) x12 consumed; flat
b28_combat_cs_mod setter immediately before the call, cleared at
every clone exit):
- add-digit x10 {63:+3, 77:+3, 143:+3, 179:+3, 72:+1, 82:+1,
  106:+1, 115:+1, 174:+1, 224:+1} (source sentences censused below).
- verb-only sect39: reduce-by-4 flat setter -4 (source sentence
  censused below: reduce word + digit 4 before combat-skill phrase;
  P1 add-digit regex missed the reduce form, digit derived here).
- verb-only sect200: conditional +3 (Elementalism or Grand Nexus
  held) flat setter (source sentence censused below), kept distinct
  from the sect200 Valiance named trigger in the same knot.

Ignore-enemy-loss rounds x2 sects18(=2)/243(=1) (source sentences
censused below): sect-side b28_ignore_eloss_rounds setter before
the call + clone reader (eloss forced 0 while round<=setter; B26
form). Cleared at every clone exit. These sects also carry P2
pre-combat losses (sect18 -4 / sect243 -2) which stay above the
setter untouched.

Kai Weapon named triggers only (ruling C; equipmnt totals coded as
the extra over the +5 base via b28_kai_named_delta sect-side
conditional blocks keyed on the chosen-weapon name VAR set by the
P3 wizard; possession-gated in the reader, so the delta is 0 while
the weapon is stolen/not held):
- Magnara (Axe, equipmnt total +8) extra +3 x1 sect76 (trapdoor
  sentence names Magnara or Illuminatus; Illuminatus total +7 would
  be +2 but carries no named trigger in B28 maintext outside FN7-9,
  asserted below -- the sect76 delta block keys on Magnara only).
- Valiance (Sword, equipmnt total +8) extra +3 x1 sect200 (sect
  print names the trigger for this combat).
- The other eight Kai Weapons have 0 B28 sect maintext hits outside
  the FN7-9 blocks (asserted fail-loud): never-trigger here.
  Non-named Kai Weapons get the standard +5 base only.

FN7/FN8/FN9 footnotes (sects71/136/254; identical text/structure):
optional judgement form -- the player MAY decide the bonuses apply.
Coded as an enemy-CS conditional setter block before each call:
if the named weapon is held AND (Illuminatus -> +2 / Kaistar -> +2 /
Valiance with Kai-alchemy or Magi-magic -> +3), the foe CS rises by
that digit for this combat only (b28_foe_cs_mod, read in the clone
ratio as ecs+mod; cleared at exits). The damaged-weapon deduct
sentence carries no digit (no damage state/digit exists anywhere
in B28 source/chunks -- asserted) and no "appropriate penalty"
number is printed, so it is coded as a logged no-op judgement
(no invented digit; see p5-immunity). Reachability note: sect139
(parents sect260) dominates sects71/136/254/200 in the chunk
graph (every path from sect1 passes sect139, which erases the Kai
Weapon; restore only at sects12/128 downstream of sects136/71/254
wins), so the held-weapon precondition is graph-unreachable today
and the FN blocks are inert by possession state -- they still code
the printed judgement form fail-loud (see p5-tempmisc).

Steal-interval (sects172/225 "without your Kai Weapon" combats):
the Kai term (base+named) requires b28_kai_weapon != "" AND
b28_kai_weapon_loss == 0, where the sect-side loss setter (sects
172/225, before the call) forces the term to 0 for that combat
only (possession VAR itself is NOT erased -- the pockets narrate a
dropped weapon wrestled back, vs the sect139 steal which erases).
Cleared at every clone exit. Weaponmastery +2 and the unarmed
cancel are likewise suppressed while the loss flag is set.

Sect106 loss: the source sentence says the Kai Weapon cannot be
retrieved until the combat is over -- same one-combat loss form
(setter before the call, cleared at exit; possession VAR held).

Kirusami/Angsei item readers (sect237 P4 digits, held-item terms
in b28_effective_cs / clone ratio): Kirusami held +1 player CS
(b28_has_kirusami); Angsei worn -2 enemy CS (b28_has_angsei, read
as a -2 foe-term in the clone ratio). Both are possession-state
readers in the P5 region (no sect-side setter).

Drink-offer tunnel (post-combat; B27 offer form adapted): the
win exit tunnels to b28_offer_potions, a looping gather (x3
choices) offering Laumspur (+4 via b28_drink_laumspur_potion) and
Klorva (+6 via b28_drink_klorva) with full-END loud guards at
entry and loop top (helpers carry full/dead/no-dose guards; the
tunnel mirrors them so a full-END win never silently consumes).
Timing evidence: sect87 print + equipmnt print both say Laumspur
is swallowed AFTER combat (and "cannot be used immediately prior
to a combat"); Klorva prints ("restores 6") carry no timing word
-- post-combat offer for both, B27 form, logged p5-offers.
Administer sects297/120 (P2 consumption) untouched.

Combat-onset bow spends sects77/174 (P4-deferred): loud 0-safe
b28_use_arrow spend (P4 erase_block form, amount 1) inserted
immediately before the combat calls, after the existing narrative
and before the P5 setters (call-line head order: spend block, then
temp/named setters, then the call). P4-stage zero-spend pin in
enrich_p4 amended to the dual-stage tolerant form (0 at P4 stage,
exactly the P5 spend post-P5; B27 precedent).

Psychic/weaponmastery basics (discplnz/equipmnt; B27 clone toggle
form): Kai-surge +8 (cost 1/round, END>6 gate) toggle-on-if-held,
GM Mindblast +4 free exclusive, retained Psi-surge +4 stacking
(cost 2/round in the clone), retained Mindblast +2 fallback.
Retain digits per B27 reader (frontmatter carries no retained
numeric except the toolkit Mindblast +2 form via effective_cs;
the clone's b28_bonus_psychic mirrors B26/B27 exactly). Retained
Weaponmastery prints no numeric term in B28 frontmatter
(proficiency + bare-handed no-loss only -- the cancel lives in
b28_effective_cs); Grand Weaponmastery +5 with a mastered melee
weapon held (weapons LIST mastered type or Kai type via
b28_gwm_with_kai_type, P3 helper). Improved surge/screen tiers
stay flags-only per ruling D (0 combat readers, asserted).
Deliverance +20 at END<=8 once per adventure (discplnz; B27 form;
b28_deliverance_used cleared at creation resets via the P5 pass
into the enrich_p3 reset template -- reset-union audit stays
green).

rules.ink: the P0/P2 combat stub between // P5 COMBAT markers is
replaced with the lean B28 clone: b28_clear_combat_flags,
psychic helpers, weaponmastery helpers, b28_effective_cs (Kai
base/named possession+loss gated + combat_cs_mod + Kirusami term
+ unarmed cancel), b28_foe_term (Angsei -2 + FN foe mod), the
post-combat b28_offer_potions tunnel, and the single combat()
clone carrying ignore-eloss reader + win recording. Splice is
END-after-BEGIN (R2 form) with marker exactly-once asserts.
P2/P3/P4 regions untouched except the enrich_p3 reset-template
amendment (P5 combat-state clears, B27 P5 form) which keeps the
P3 reset-union audit green on post-P5 rules.ink.

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B26/B27 norm); the rules section regenerates byte-identically
between its markers. Fails loudly (exit 1) if any anchor/census
drifts. TODO at P5: temp-mods12 consumed -> 0.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK28 = HERE.parent
FULL = BOOK28 / "build" / "full"
CHUNKS = book_paths(BOOK28).chunks
RULES = BOOK28 / "rules.ink"

MARKER = "// P5:"
RULES_BEGIN = "// P5 COMBAT BEGIN"
RULES_END = "// P5 COMBAT END"

# ---------------------------------------------------------------- combat
# (name, ecs, eend) per sect. CS/END are the P1-locked census
# (enrich_p1 EXPECTED_COMBAT_STATS); enemy names are the draft call
# names (game data). Draft tails are (cs, end, 0, 0, 0) x27.
COMBAT_CALLS = {
    17: ("Nahba Worm", 45, 40),
    18: ("Chagarashi", 42, 38),
    39: ("Bhanarian Signalman", 30, 32),
    50: ("Imperial Guard Captain", 46, 42),
    54: ("Bhanarian Assault Troops", 47, 42),
    63: ("Bhanarian Cavalry Command", 48, 50),
    71: ("Tomb Robbers (with Kai Weapon)", 52, 48),
    72: ("Chagarashi", 44, 40),
    76: ("Yansi Trapdoor (magically sealed)", 50, 25),
    77: ("Bhanarian Cavalry Command", 48, 50),
    82: ("Krakalla", 50, 48),
    106: ("Krakalla", 50, 48),
    115: ("Chagarashi", 44, 40),
    135: ("Chagarashi Leader", 42, 38),
    136: ("Tomb Robbers (with Kai Weapon)", 48, 48),
    143: ("Bhanarian Cavalry Command", 50, 50),
    148: ("Javaian Bandit", 28, 28),
    172: ("Tomb Robber", 30, 35),
    174: ("Chagarashi", 44, 40),
    179: ("Bhanarian Cavalry Command", 48, 50),
    200: ("Brumalghasts", 57, 50),
    224: ("Chagarashi", 44, 40),
    225: ("Tomb Robber", 30, 35),
    243: ("Chagarashi", 42, 38),
    254: ("Tomb Robbers (with Kai Weapon)", 44, 48),
    262: ("Nahba Worm", 45, 40),
    292: ("Krakalla", 50, 48),
}
COMBAT_SECTS = sorted(COMBAT_CALLS)

TEMP_ADD = {63: 3, 77: 3, 143: 3, 179: 3,
            72: 1, 82: 1, 106: 1, 115: 1, 174: 1, 224: 1}
TEMP_REDUCE = {39: -4}          # verb-only: reduce-by-4 sentence
TEMP_COND = {200: 3}            # verb-only: Elementalism/GN +3
TEMP_SECTS = sorted(list(TEMP_ADD) + list(TEMP_REDUCE) + list(TEMP_COND))

IGNORE_ELOSS = {18: 2, 243: 1}  # first-N-rounds enemy-loss ignore
KNIFE_LOSS = [106, 172, 225]    # one-combat Kai-weapon loss setters
ONSET_SPEND = [77, 174]         # P4-deferred combat-onset spends

MAGNARA = [76]                  # named delta +3 (equipmnt total +8)
VALIANCE = [200]                # named delta +3 (equipmnt total +8)
FN_SECTS = [71, 136, 254]       # FN7/FN8/FN9 foe-CS judgement blocks
PSYCHIC254 = 254                # narrative-only; immune_mb stays 0

TEMP_NOTE = ("// P5: temp-mods consumed -- %s coded below "
             "(b28_combat_cs_mod settter before the call, cleared at exit)\n")


def _named_block(name, delta):
    return ('{ b28_kai_weapon == "%s":\n'
            '    ~ b28_kai_named_delta = %d\n'
            '}\n') % (name, delta)


MAGNARA_BLOCK = _named_block("Magnara", 3)
VALIANCE_BLOCK = _named_block("Valiance", 3)


def _fn_block():
    """FN7-9 judgement foe-CS block (identical at sects71/136/254).

    Digits from footnote censused tokens [2,3,2]: Illuminatus +2,
    Valiance-with-Kai-alchemy-or-Magi-magic +3, Kaistar +2, applied
    to the FOE CS (b28_foe_cs_mod) only while the named weapon is
    held. The damaged-weapon deduct sentence carries no digit and
    is a logged no-op (no setter emitted for it)."""
    return (
        "{ b28_kai_weapon != \"\":\n"
        "    { b28_kai_weapon == \"Illuminatus\":\n"
        "        ~ b28_foe_cs_mod = 2\n"
        "    }\n"
        "    { b28_kai_weapon == \"Kaistar\":\n"
        "        ~ b28_foe_cs_mod = 2\n"
        "    }\n"
        "    { b28_kai_weapon == \"Valiance\" and (b28_has_gm(KaiAlchemy) == 1 or b28_has_gm(MagiMagic) == 1):\n"
        "        ~ b28_foe_cs_mod = 3\n"
        "    }\n"
        "}\n"
    )


FN_BLOCK = _fn_block()


def _spend_block(sid):
    """P4 loud 0-safe amount-1 onset spend (erase_block form)."""
    return ("// P5: combat-onset arrow spend (P4-deferred release narrated "
            "in this knot; 0-safe, amount 1)\n"
            + "~ temp fired%d = b28_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    {\"\"}**Fired 1 Arrow. Arrows: {b28_arrows}.**\n"
            + "}\n"
            + "{ fired%d == 0:\n" % sid
            + "    {\"\"}**Arrow not fired (no Bow or no Arrows). Arrows: {b28_arrows}.**\n"
            + "}\n")


def _setters_for(sid):
    """Sect-side setter lines for sid (each ends with newline)."""
    out = []
    if sid in ONSET_SPEND:
        out.append(_spend_block(sid))
    if sid in TEMP_ADD:
        out.append("~ b28_combat_cs_mod = %d\n" % TEMP_ADD[sid])
    if sid in TEMP_REDUCE:
        out.append("~ b28_combat_cs_mod = %d\n" % TEMP_REDUCE[sid])
    if sid in TEMP_COND:
        out.append("{ b28_has_gm(Elementalism) == 1 or b28_has_gm(GrandNexus) == 1:\n"
                   "    ~ b28_combat_cs_mod = %d\n"
                   "}\n" % TEMP_COND[sid])
    if sid in IGNORE_ELOSS:
        out.append("~ b28_ignore_eloss_rounds = %d\n" % IGNORE_ELOSS[sid])
    if sid in KNIFE_LOSS:
        out.append("~ b28_kai_weapon_loss = 1\n")
    if sid in MAGNARA:
        out.append(MAGNARA_BLOCK)
    if sid in VALIANCE:
        out.append(VALIANCE_BLOCK)
    if sid in FN_SECTS:
        out.append(FN_BLOCK)
    return out


def _special_notes(sid):
    notes = []
    if sid in ONSET_SPEND:
        notes.append("// P5: combat-onset arrow spend (P4-deferred; loud 0-safe block below before the call)\n")
    if sid in TEMP_ADD:
        notes.append(TEMP_NOTE % ("add +%d" % TEMP_ADD[sid]))
    if sid in TEMP_REDUCE:
        notes.append(TEMP_NOTE % ("reduce %d (verb-only sentence digit censused at P5)" % TEMP_REDUCE[sid]))
    if sid in TEMP_COND:
        notes.append(TEMP_NOTE % ("conditional +%d Elementalism/GrandNexus (verb-only sentence digit censused at P5)" % TEMP_COND[sid]))
    if sid in IGNORE_ELOSS:
        notes.append("// P5: ignore enemy ENDURANCE loss first %d round(s) (b28_ignore_eloss_rounds setter below, cleared at exit)\n" % IGNORE_ELOSS[sid])
    if sid in KNIFE_LOSS:
        notes.append("// P5: fight without Kai Weapon this combat (one-combat loss setter below; possession VAR held, cleared at exit)\n")
    if sid in MAGNARA:
        notes.append("// P5: Magnara named trigger set below (equipmnt total +8, extra +3 over base; possession-gated in reader)\n")
    if sid in VALIANCE:
        notes.append("// P5: Valiance named trigger set below (equipmnt total +8, extra +3 over base; possession-gated in reader)\n")
    if sid in FN_SECTS:
        notes.append("// P5: FN judgement foe-CS block below (Illuminatus +2 / Kaistar +2 / Valiance+Kai-alchemy-or-Magi-magic +3 on foe CS while held; damaged-weapon deduct sentence digitless no-op per p5-immunity)\n")
    if sid == PSYCHIC254:
        notes.append("// P5: sect254 psychic opening is narrative-only (immune_mb stays 0; no psychic form blocked)\n")
    return notes


def _call_line(name, cs, end):
    return '-> combat("%s", %d, %d, 0, 0, 0) ->' % (name, cs, end)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end) in sorted(COMBAT_CALLS.items()):
        if sid in TEMP_ADD:
            add(sid, ("str", "// TODO(temp-mods)\n",
                      TEMP_NOTE % ("add +%d" % TEMP_ADD[sid])))
        elif sid in TEMP_REDUCE:
            add(sid, ("str", "// TODO(temp-mods)\n",
                      TEMP_NOTE % ("reduce %d (verb-only sentence digit censused at P5)" % TEMP_REDUCE[sid])))
        elif sid in TEMP_COND:
            add(sid, ("str", "// TODO(temp-mods)\n",
                      TEMP_NOTE % ("conditional +%d Elementalism/GrandNexus (verb-only sentence digit censused at P5)" % TEMP_COND[sid])))
        head = ""
        for note in _special_notes(sid):
            head += note
        if not head:
            head = "// P5: combat call verified (plain form; no sect-side specials)\n"
        for setter in _setters_for(sid):
            head += setter
        old_call = _call_line(name, cs, end)
        add(sid, ("str", old_call, head + old_call))
    return patches


PATCHES = build_patches()

# ---------------------------------------------------------------- rules
# Generated combat section (between markers in rules.ink). This is the
# book-local clone replacing the P0 stub; no engine edit.
COMBAT_SECTION = r'''// ---------- P5(B28): combat clone (replaces the P0 stub) ----------
// Lean B28 clone mirroring the B27 pattern (sect-side setters before
// the call, b28_clear_combat_flags at every exit). B28-live readers
// only: flat CS mod (b28_combat_cs_mod setter: add-digit x10,
// verb-only sect39 -4 / sect200 conditional +3), ignore-enemy-loss
// rounds (b28_ignore_eloss_rounds setter sects18=2/243=1), one-combat
// Kai-weapon loss (b28_kai_weapon_loss setter sects106/172/225),
// named Kai deltas over the +5 base (b28_kai_named_delta setters:
// Magnara +3 sect76, Valiance +3 sect200; possession+loss gated),
// FN7-9 judgement foe-CS mod (b28_foe_cs_mod setter sects71/136/254:
// Illuminatus +2 / Kaistar +2 / Valiance+Kai-alchemy-or-Magi-magic
// +3 on foe CS while held), Kirusami held +1 player CS / Angsei
// worn -2 foe CS (sect237 census, possession terms below), Grand
// Weaponmastery +5 / retained bare-handed cancel (no retained
// numeric term in B28 frontmatter), Kai-surge toggle +8 / GM
// Mindblast +4 / retained Psi-surge +4 / retained Mindblast +2
// (B27 priority form; NO immunity family proven in B28 -- immune_mb
// stays 0 at every call, every psychic form stays open), Deliverance
// +20 once per adventure, and the post-combat potion offer tunnel
// (Laumspur after-combat print; Klorva B27-offer form).

VAR b28_kai_named_delta = 0 // P5(B28): named Kai Weapon trigger extra over the +5 base (Magnara +3 sect76 / Valiance +3 sect200; sect-side conditional setters, cleared at combat exits)
VAR b28_combat_cs_mod = 0 // P5(B28): sect-side flat CS mod this combat (add-digit x10 / sect39 -4 / sect200 conditional +3; cleared at combat exits)
VAR b28_foe_cs_mod = 0 // P5(B28): sect-side foe CS mod this combat (FN7-9 judgement blocks sects71/136/254; cleared at combat exits)
VAR b28_ignore_eloss_rounds = 0 // P5(B28): enemy ENDURANCE losses ignored for the first N rounds (sects18=2/243=1; cleared at combat exits)
VAR b28_kai_weapon_loss = 0 // P5(B28): Kai Weapon unavailable this combat (sect-side setters sects106/172/225; possession VAR held; cleared at combat exits)
VAR b28_kai_surge = 0 // P5(B28): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at combat exits)
VAR b28_kai_bonus = 8 // P5(B28): Kai-surge CS bonus (discplnz +8)
VAR b28_kai_cost = 1 // P5(B28): Kai-surge ENDURANCE cost per round (discplnz 1)
VAR b28_deliverance_used = 0 // P5(B28): Deliverance +20 emergency heal spent this adventure (discplnz; B27 once-per-adventure form; cleared at creation resets)

=== function b28_clear_combat_flags() ===
// Clears every per-combat setter at every clone exit. NOT cleared
// here (by design): b28_deliverance_used (adventure-standing;
// cleared at creation resets).
~ b28_kai_named_delta = 0
~ b28_combat_cs_mod = 0
~ b28_foe_cs_mod = 0
~ b28_ignore_eloss_rounds = 0
~ b28_kai_weapon_loss = 0
~ b28_kai_surge = 0
~ b28_kai_bonus = 8
~ b28_kai_cost = 1
~ return 1

=== function b28_kai_active(immune_mb) ===
// Kai-surge +8 toggle: GM KaiSurge held (toggle set at clone entry),
// END>6. No B28 immunity family blocks any psychic form
// (immune_mb is 0 at every call; postal form kept for B27 parity).
{ b28_kai_surge == 0:
    ~ return 0
}
{ b28_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b28_psi_active(immune_mb) ===
// Retained Psi-surge (+4, cost 2/round in the clone): stacks with
// Kai-surge; when Kai-surge is inactive the GM Mindblast fallback
// (+4 free) keeps precedence (B27 form). No immunity form blocks it
// in B28.
{ lw_end <= 6:
    ~ return 0
}
{ b28_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b28_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b28_bonus_psychic(immune_mb) ===
// Priority (B27 clone form): Kai-surge toggle +8 AND retained
// Psi-surge +4 stack; else GM Kai-surge Mindblast +4 free (lesser
// form, exclusive with Kai-surge); else retained Psi-surge +4;
// else retained Mindblast +2 free (all Grand Masters retain the
// basic discipline). Surges need END>6; immune_mb (0 at every B28
// call) would block Mindblast forms only.
~ temp base = 0
{ b28_kai_active(immune_mb) == 1:
    ~ base = base + b28_kai_bonus
    { b28_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b28_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ base = 4
}
{ base == 0 and b28_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0:
    ~ base = 2
}
~ return base

=== function b28_kai_term() ===
// Kai Weapon term: +5 base while possessed (b28_kai_weapon != "")
// plus the sect-side named delta, whole term 0 while the one-combat
// loss flag is set (sects106/172/225) -- possession VAR itself is
// held throughout, only the combat term is suppressed. Floored at 0
// (delta max(0) form: setters only ever add, the floor guards the
// term invariant).
~ temp kai_term = 0
{ b28_kai_weapon != "" and b28_kai_weapon_loss == 0:
    ~ kai_term = 5 + b28_kai_named_delta
    { kai_term < 0:
        ~ kai_term = 0
    }
}
~ return kai_term

=== function b28_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in the
// weapons LIST, or the Kai Weapon TYPE mastered
// (b28_gwm_with_kai_type, P3 helper). Bone Sword counts as a Sword
// type (toolkit WS rule; B27 gwm form). Suppressed while the Kai
// weapon is one-combat-lost (the type-mastery leg reads the held
// weapon; LIST legs stand on their own).
{ weapons ? Axe and b28_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b28_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b28_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b28_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b28_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b28_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b28_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b28_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b28_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b28_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b28_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b28_kai_weapon_loss == 0 and b28_gwm_with_kai_type() == 1:
    ~ return 1
}
~ return 0

=== function b28_bonus_weaponmastery() ===
// Weaponskill terms (B28 frontmatter governs): basic Weaponskill
// is retained proficiency (no numeric term printed in B28
// discplnz -- the toolkit bonus_weaponskill +2 is inert here:
// disciplines LIST empty at wizard sync, B27 evidence form); the
// retained term is the unarmed-penalty cancel only (in
// b28_effective_cs). Grand Weaponmastery +5 with a mastered melee
// weapon held (discplnz / equipmnt). Suppressed entirely while the
// Kai weapon is one-combat-lost (sects106/172/225 fight without
// the Kai Weapon: no GWM type term, no weaponskill term).
{ b28_kai_weapon_loss == 1:
    ~ return 0
}
{ b28_has_gm(GrandWeaponmastery) == 1 and b28_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b28_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms are inert
// 0 in B28: disciplines LIST empty at wizard sync, no Shield/Silver
// grants; unarmed -4 applies when the weapons LIST is empty) plus
// the B28-live terms below. Kai Weapon term (possession + loss
// gated, see b28_kai_term) plus the sect-side flat combat_cs_mod,
// plus Kirusami held +1 (sect237 print, b28_has_kirusami). The held
// Kai weapon (or retained Weaponmastery) cancels the toolkit
// unarmed -4 (exactly one +4: Kai cancel only without retained
// Weaponmastery, retained cancel otherwise -- B27 form; both
// suppressed while the Kai weapon is one-combat-lost).
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b28_bonus_weaponmastery()
~ cs = cs + b28_bonus_psychic(immune_mb)
~ cs = cs + b28_kai_term()
{ b28_combat_cs_mod != 0:
    ~ cs = cs + b28_combat_cs_mod
}
{ b28_has_kirusami == 1 and b28_kai_weapon_loss == 0:
    ~ cs = cs + 1
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and b28_kai_weapon_loss == 0:
    { b28_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { b28_kai_weapon != "" and b28_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== function b28_foe_term() ===
// Foe CS term for the clone ratio: Angsei worn -2 (sect237 print,
// b28_has_angsei; cap-exempt worn Special) plus the sect-side
// FN7-9 judgement foe mod (sects71/136/254). No floor: printed
// digits only.
~ temp foe_term = b28_foe_cs_mod
{ b28_has_angsei == 1:
    ~ foe_term = foe_term - 2
}
~ return foe_term

=== b28_offer_potions ===
// Post-combat offer (win exits tunnel here): Laumspur doses (+4 END
// each via b28_drink_laumspur_potion; sect87 + equipmnt prints:
// swallowed after combat) and Klorva doses (+6 END each via
// b28_drink_klorva; B27 offer form). Guards mirror at entry and
// loop top (dead / full END / no Laumspur AND no Klorva doses);
// helpers carry the same guards, so a full-END win never silently
// consumes. Single looping gather, 3 choices.
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b28_laumspur_potions <= 0 and b28_klorva_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b28_laumspur_potions <= 0 and b28_klorva_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur doses {b28_laumspur_potions}, Klorva doses {b28_klorva_doses}.**
+ { b28_laumspur_potions > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b28_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b28_klorva_doses > 0 } [Drink Klorva.] **Drink Klorva.** ->
    ~ temp kl_before = lw_end
    ~ b28_drink_klorva()
    {""}**Drank Klorva (+{lw_end - kl_before} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Foe CS is
// ecs + b28_foe_term() (Angsei -2 / FN foe mod). Round counting:
// round increments at loop top (R1: win_rounds recorder removed,
// B28 has 0 win-in-N-rounds legs in source census).
{ lw_dead == 1:
    ~ b28_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b28_kai_surge = 0
// Surge reset at entry (named-delta/combat_cs_mod/foe_cs_mod/
// ignore-eloss/kai-loss setters deliberately NOT reset here --
// their sect-side setters run before this call).
{ b28_has_gm(KaiSurge) == 1:
    ~ b28_kai_surge = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ cs_now = b28_effective_cs(immune_mb)
~ ratio = b28_effective_cs(immune_mb) - (ecs + b28_foe_term())
~ kai_now = b28_kai_active(immune_mb)
~ psi_now = b28_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b28_ignore_eloss_rounds > 0 and round <= b28_ignore_eloss_rounds:
    ~ eloss = 0
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ kai_loss = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss = b28_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b28_has_gm(Deliverance) == 1 and b28_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b28_deliverance_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Deliverance +20 (END {lw_end}).**
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs + b28_foe_term()} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**You fall! Foe -{eloss}.**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b28_clear_combat_flags()
    ~ combat_result = "win"
    -> b28_offer_potions ->
    ->->
}
{ lw_dead == 1:
    ~ b28_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b28_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
'''


def rules_pass(errors):
    """Generate/replace the P5 combat section in rules.ink.

    First run swaps the exact region between the P5 COMBAT markers
    (END searched after BEGIN, R2 form); later runs regenerate
    between the markers byte-identically. Marker exactly-once
    asserted by the caller audits."""
    if not RULES.exists():
        errors.append("rules.ink missing")
        return ""
    text = read_text(RULES)
    if text.count(RULES_BEGIN) != 1 or text.count(RULES_END) != 1:
        errors.append("rules.ink P5 COMBAT markers want exactly-once x1 "
                      "(BEGIN=%d END=%d)" % (text.count(RULES_BEGIN),
                                             text.count(RULES_END)))
        return text
    section = RULES_BEGIN + "\n" + COMBAT_SECTION + RULES_END + "\n"
    i = text.index(RULES_BEGIN)
    # R2: END-after-BEGIN fail-loud (was ValueError) and newline-
    # tolerant END consumption (\r\n or \n or EOF; was +1 assumed).
    _ei = text.find(RULES_END, i)
    if _ei < 0:
        errors.append("rules.ink P5 COMBAT END not after BEGIN")
        return text
    j = _ei + len(RULES_END)
    if text[j:j + 2] == "\r\n":
        j += 2
    elif text[j:j + 1] == "\n":
        j += 1
    text = text[:i] + section + text[j:]
    write_text(RULES, text)
    return text


def source_dir():
    """Materials subdir holding sect*.htm (B27 P5 pattern)."""
    cfg = json.loads((BOOK28 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def maintext_of(src_dir, sid):
    """Stripped maintext of one source sect."""
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        return ""
    txt = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
    seg = txt[m.end():] if m else txt
    for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                r"<footer>"):
        mm = re.search(pat, seg, re.I)
        if mm:
            seg = seg[:mm.start()]
    return _strip_tags(seg)


def footnote_of(src_dir, sid):
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        return ""
    txt = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<section id="footnotes"[^>]*>(.*?)</section>', txt,
                  re.S | re.I)
    return _strip_tags(m.group(1)) if m else ""


def source_sects_with(src_dir, needle):
    return [n for n in range(1, 301)
            if needle in maintext_of(src_dir, n).lower()]


def source_combat_stats(src_dir):
    """{sid: (CS, END)} parsed from the labelled p.combat blocks."""
    out = {}
    for sid in range(1, 301):
        p = src_dir / ("sect%d.htm" % sid)
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8", errors="ignore")
        for bm in re.finditer(r'<p class="combat"[^>]*>(.*?)</p>', s,
                              flags=re.S | re.I):
            plain = _strip_tags(bm.group(1))
            cs = re.search(r"COMBAT\s*SKILL[^0-9]*(\d+)", plain, re.I)
            en = re.search(r"ENDURANCE[^0-9]*(\d+)", plain, re.I)
            if cs and en:
                out[sid] = (int(cs.group(1)), int(en.group(1)))
    return out


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 28 first (then enrich_p1..p4)")
    if res is None:
        return 1
    patched, skipped = res
    _missing = report_missing(PATCHES, set(patched) | set(skipped), errors)
    if _missing:
        errors.append("p5: sections not in draft: %s" % (_missing,))
    rules = rules_pass(errors)

    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    all_chunks = "\n".join(tables[s] for s in sorted(tables))

    def err(cond, msg):
        if not cond:
            errors.append(msg)

    print(f"p5: patched={sorted(patched)} skipped={sorted(skipped)}")

    # ---- rules.ink P5 additions -------------------------------------
    err(rules.count(RULES_BEGIN) == 1 and rules.count(RULES_END) == 1,
        "rules.ink P5 COMBAT markers want exactly-once x1")
    p5_region = ""
    if RULES_BEGIN in rules and RULES_END in rules:
        _b5 = rules.index(RULES_BEGIN)
        p5_region = rules[_b5:rules.index(RULES_END, _b5)]
    err(bool(p5_region), "rules.ink P5 region missing")
    for var in ("b28_kai_named_delta", "b28_combat_cs_mod", "b28_foe_cs_mod",
                "b28_ignore_eloss_rounds", "b28_kai_weapon_loss",
                "b28_kai_surge", "b28_deliverance_used"):
        err(rules.count("VAR %s = " % var) == 1,
            "rules.ink VAR %s want x1, got %d" % (var, rules.count("VAR %s = " % var)))
    err(rules.count("=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===") == 1,
        "rules.ink combat knot want x1 (stub replaced)")
    err(rules.count('~ combat_result = "win"\n->->') == 0,
        "rules.ink P0/P2 stub must be gone")
    err(rules.count("=== function b28_clear_combat_flags() ===") == 1
        and rules.count("=== function b28_effective_cs(immune_mb) ===") == 1
        and rules.count("=== function b28_kai_term() ===") == 1
        and rules.count("=== function b28_foe_term() ===") == 1
        and rules.count("=== b28_offer_potions ===") == 1,
        "rules.ink P5 helpers want x1 each")
    clr = ""
    if "=== function b28_clear_combat_flags() ===" in rules:
        _ci = rules.index("=== function b28_clear_combat_flags() ===")
        _cj = rules.find("=== function b28_kai_active", _ci)
        clr = rules[_ci:_cj if _cj >= 0 else len(rules)]
    for var in ("b28_kai_named_delta", "b28_combat_cs_mod", "b28_foe_cs_mod",
                "b28_ignore_eloss_rounds", "b28_kai_weapon_loss", "b28_kai_surge"):
        err(("~ %s = 0" % var) in clr,
            "rules.ink clear_combat_flags missing ~ %s = 0" % var)
    err("~ b28_deliverance_used = 0" not in clr,
        "rules.ink clear_combat_flags must NOT clear deliverance")
    err("b28_win_rounds" not in rules,
        "rules.ink b28_win_rounds must be absent (R1 dead VAR: 0 readers, 0 win-rounds legs)")
    err(rules.count("~ b28_clear_combat_flags()") == 4,
        "rules.ink clear calls want x4 (dead-entry + win/dead/evaded exits), got %d"
        % rules.count("~ b28_clear_combat_flags()"))
    err("~ kai_term = 5 + b28_kai_named_delta" in p5_region,
        "rules.ink Kai-term reader missing (named-delta form)")
    err('b28_kai_weapon != "" and b28_kai_weapon_loss == 0' in p5_region,
        "rules.ink Kai-term possession+loss gate missing")
    err("b28_imp_kai_surge" not in p5_region and "b28_imp_kai_screen" not in p5_region,
        "rules.ink P5 region improved surge/screen flags want 0 readers (flags-only per ruling D)")
    err("=== combat_win_branch" not in rules and "=== combat_temp" not in rules
        and "=== combat_threshold" not in rules and "=== combat_capped" not in rules
        and "=== combat_surprise" not in rules and "=== combat_rnt_trap" not in rules,
        "rules.ink variant knots want 0 (lean clone; 0 chunk callers asserted below)")
    err(rules.count("-> b28_offer_potions ->") == 1,
        "rules.ink potion win-exit offer want x1, got %d"
        % rules.count("-> b28_offer_potions ->"))
    err("b28_drink_laumspur_potion()" in p5_region and "b28_drink_klorva()" in p5_region,
        "rules.ink offer tunnel must call both P2 drink helpers")
    err(rules.count("b28_drink_laumspur_potion()") == 2 and rules.count("b28_drink_klorva()") == 2,
        "rules.ink drink helper definitions+calls want x2 each (def + tunnel caller), got %d/%d"
        % (rules.count("b28_drink_laumspur_potion()"), rules.count("b28_drink_klorva()")))
    err("b28_has_kirusami == 1" in p5_region and "b28_has_angsei == 1" in p5_region,
        "rules.ink Kirusami/Angsei readers missing")
    err("b28_ignore_eloss_rounds > 0 and round <= b28_ignore_eloss_rounds" in p5_region,
        "rules.ink ignore-eloss reader missing")

    # ---- chunk audits: setters / calls / shapes ---------------------
    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    for sid, n in sorted(TEMP_ADD.items()):
        err(setter_sids("~ b28_combat_cs_mod = %d" % n) and sid in setter_sids("~ b28_combat_cs_mod = %d" % n),
            "sect%d temp setter +%d drift" % (sid, n))
    err(setter_sids("~ b28_combat_cs_mod = 3") == [s for s in TEMP_ADD if TEMP_ADD[s] == 3] + [200],
        "combat_cs_mod=3 setters census drift (x4 add-digit + sect200 conditional block)")
    err(setter_sids("~ b28_combat_cs_mod = 1") == [s for s in TEMP_ADD if TEMP_ADD[s] == 1],
        "combat_cs_mod=1 setters want add-digit x6, got %s" % setter_sids("~ b28_combat_cs_mod = 1"))
    err(setter_sids("~ b28_combat_cs_mod = -4") == [39],
        "combat_cs_mod=-4 setter want [39], got %s" % setter_sids("~ b28_combat_cs_mod = -4"))
    err(all_chunks.count("~ b28_combat_cs_mod =") == 12,
        "temp-mod setters bookwide want x12, got %d" % all_chunks.count("~ b28_combat_cs_mod ="))
    err(setter_sids("b28_has_gm(Elementalism) == 1 or b28_has_gm(GrandNexus) == 1") == [200],
        "sect200 conditional temp gate drift")
    err(setter_sids("~ b28_ignore_eloss_rounds = 2") == [18]
        and setter_sids("~ b28_ignore_eloss_rounds = 1") == [243],
        "ignore-eloss setters want {18:2, 243:1}")
    err(setter_sids("~ b28_kai_weapon_loss = 1") == KNIFE_LOSS,
        "kai-loss setters want %s, got %s" % (KNIFE_LOSS, setter_sids("~ b28_kai_weapon_loss = 1")))
    err(setter_sids('{ b28_kai_weapon == "Magnara":') == MAGNARA,
        "Magnara named block want %s" % MAGNARA)
    err(setter_sids('{ b28_kai_weapon == "Valiance":') == VALIANCE,
        "Valiance named block want %s" % VALIANCE)
    err(setter_sids('~ b28_foe_cs_mod = 2') == FN_SECTS,
        "FN foe +2 blocks want %s" % FN_SECTS)
    err(setter_sids('~ b28_foe_cs_mod = 3') == FN_SECTS,
        "FN foe +3 (Valiance conditional) blocks want %s" % FN_SECTS)
    err(all_chunks.count("~ b28_kai_named_delta =") == 2,
        "named-delta setters bookwide want x2 (Magnara76 + Valiance200), got %d"
        % all_chunks.count("~ b28_kai_named_delta ="))
    # Setters must precede the combat call in their knot; onset spend
    # must precede its setters (P4 narrative order held).
    for sid in COMBAT_SECTS:
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        err(0 <= call_at, "sect%d combat call missing" % sid)
        for setter in _setters_for(sid):
            first = setter.strip().splitlines()[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call" % (sid, first[:40]))
        if sid in ONSET_SPEND:
            spend_at = knot.find("~ temp fired%d = b28_use_arrow()" % sid)
            mod_at = knot.find("~ b28_combat_cs_mod =")
            err(0 <= spend_at < mod_at < call_at,
                "sect%d onset spend must precede temp setter and call" % sid)
            err(knot.count("b28_use_arrow()") == 1,
                "sect%d onset spend want x1, got %d" % (sid, knot.count("b28_use_arrow()")))
    err(setter_sids("b28_use_arrow()") == sorted(ONSET_SPEND + [73, 186, 276]),
        "b28_use_arrow call sites want P5 onset x2 + P4 x3, got %s" % setter_sids("b28_use_arrow()"))
    # Combat call tuples exact (stats P1-locked; evade/immune all 0).
    call_re = re.compile(r'-> combat\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\) ->')
    for sid, (name, cs, end) in sorted(COMBAT_CALLS.items()):
        knot = tables.get(sid, "")
        found = call_re.findall(knot)
        err(len(found) == 1, "sect%d combat calls want x1 got %d" % (sid, len(found)))
        if found:
            g = found[0]
            err((g[0], int(g[1]), int(g[2]), int(g[3]), int(g[4]), int(g[5]))
                == (name, cs, end, 0, 0, 0),
                "sect%d combat tuple drift %s want (,%d,%d,0,0,0)" % (sid, g, cs, end))
    err("-> combat_temp(" not in all_chunks and "-> combat_threshold(" not in all_chunks
        and "-> combat_win_branch(" not in all_chunks and "-> combat_capped(" not in all_chunks
        and "-> combat_surprise(" not in all_chunks and "-> combat_rnt_trap(" not in all_chunks,
        "B28 chunks combat_* variant callers want 0 (all B28 shapes plain combat())")
    err(all_chunks.count("-> combat(") == len(COMBAT_SECTS),
        "chunk plain combat() calls want x%d, got %d" % (len(COMBAT_SECTS), all_chunks.count("-> combat(")))
    # P2 pre-combat losses held (ordering: loss block before call).
    loss_frag = {17: "~ lw_end = lw_end - 3", 18: "~ lw_end = lw_end - 4",
                 243: "~ lw_end = lw_end - 2", 262: "~ lw_end = lw_end - 3"}
    for sid, frag in sorted(loss_frag.items()):
        knot = tables.get(sid, "")
        err(0 <= knot.find(frag) < knot.find("-> combat("),
            "sect%d P2 pre-combat loss must precede the combat call" % sid)
    # Steal/restore held (P2-coded; P5 reader only, no recode).
    err("~ b28_kai_weapon_lost = was139" in tables.get(139, "")
        and '~ b28_kai_weapon = ""' in tables.get(139, ""),
        "sect139 steal form drift (want stash+erase held)")
    for sid in (12, 128):
        err("~ b28_kai_weapon = b28_kai_weapon_lost" in tables.get(sid, ""),
            "sect%d restore form drift (want stash-restore held)" % sid)
    # Administer sects held (P2 consumption; offer tunnel only).
    err("~ b28_laumspur_potions = b28_laumspur_potions - 1" in tables.get(297, ""),
        "sect297 administer drift")
    err("~ b28_klorva_doses = b28_klorva_doses - 1" in tables.get(120, ""),
        "sect120 administer drift")

    # ---- TODO consumption -------------------------------------------
    counts = todo_counts(FULL, CHUNKS)
    err(sum(counts.values()) == 0,
        "TODO total want 0 after P5, got %s" % dict(counts))
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")

    # ---- source census (fail-loud) ----------------------------------
    src = source_dir()
    want_stats = {s: (v[1], v[2]) for s, v in COMBAT_CALLS.items()}
    got_stats = source_combat_stats(src)
    err(got_stats == want_stats,
        "source combat CS/END census drift: got %s want %s" % (sorted(got_stats.items()), sorted(want_stats.items())))

    def want_sects(needle, want, label):
        got = source_sects_with(src, needle)
        err(got == want, "%s: got %s want %s" % (label, got, want))

    # Temp add-digit sentences x10 (exact digit per sect).
    for sid, n in sorted(TEMP_ADD.items()):
        t = maintext_of(src, sid).lower()
        err(("add %d to your combat skill" % n) in t,
            "sect%d add-%d temp sentence missing" % (sid, n))
    err({s: n for s, n in TEMP_ADD.items()} == {63: 3, 77: 3, 143: 3, 179: 3,
                                                72: 1, 82: 1, 106: 1, 115: 1, 174: 1, 224: 1},
        "temp add-digit census drift")
    # Verb-only sect39 reduce-by-4 / sect200 conditional +3.
    err("reduce your combat skill by 4" in maintext_of(src, 39).lower(),
        "sect39 reduce-by-4 sentence missing")
    t200 = maintext_of(src, 200).lower()
    err("increase your combat skill by 3" in t200
        and "elementalism" in t200 and "grand nexus" in t200,
        "sect200 conditional +3 sentence (Elementalism/GN) missing")
    # Ignore-eloss sentences.
    err("first two rounds" in maintext_of(src, 18).lower(),
        "sect18 ignore-first-two-rounds sentence missing")
    err("first round of combat" in maintext_of(src, 243).lower()
        and "first two rounds" not in maintext_of(src, 243).lower(),
        "sect243 ignore-first-round sentence missing")
    # Kai-loss sentences.
    for sid in (172, 225):
        err("without your kai weapon" in maintext_of(src, sid).lower(),
            "sect%d without-Kai-Weapon sentence missing" % sid)
    err("unable to retrieve your kai weapon until the combat is over"
        in maintext_of(src, 106).lower(),
        "sect106 Kai-loss sentence missing")
    # Named triggers (unique sect homes).
    want_sects("magnara", MAGNARA, "Magnara census")
    want_sects("valiance", VALIANCE, "Valiance census (maintext; FN blocks separate)")
    # Psychic/immunity census: no family proven.
    want_sects("immune", [], "immune-word census (want none)")
    want_sects("mindblast", [188, 231], "Mindblast census (noncombat only)")
    want_sects("kai-surge", [25, 38, 109, 127, 146, 147, 198, 209, 287, 296],
               "Kai-surge census (noncombat-27 only)")
    want_sects("psi-surge", [], "Psi-surge census (want none in maintext)")
    want_sects("psychic", [25, 28, 80, 147, 188, 198, 219, 230, 231, 254, 294],
               "Psychic census (combat27 only sect254)")
    evade_in_combat = [s for s in COMBAT_SECTS
                       if "evade" in maintext_of(src, s).lower()
                       or "flee" in maintext_of(src, s).lower()]
    err(evade_in_combat == [],
        "combat27 evade/flee source hits want [], got %s" % evade_in_combat)
    # FN7-9 footnote blocks: digit tokens [2,3,2] + name words, no
    # endurance/psychic words; damaged sentence digitless.
    for sid, fn in ((71, 7), (136, 8), (254, 9)):
        fntext = footnote_of(src, sid)
        low = fntext.lower()
        toks = re.findall(r"\b\d+\b", fntext)
        err(toks == [str(fn), "2", "3", "2"],
            "sect%d FN%d digit tokens want [fn,2,3,2], got %s" % (sid, fn, toks))
        for nm in ("illuminatus", "kaistar", "valiance"):
            err(nm in low, "sect%d FN%d missing name %s" % (sid, fn, nm))
        err("endurance" not in low and "psychic" not in low and "mindblast" not in low,
            "sect%d FN%d unexpected endurance/psychic word" % (sid, fn))
        err("damaged during vampirium" in low,
            "sect%d FN%d damaged sentence missing" % (sid, fn))
    # Damaged-weapon state: no B28 sect codes a Kai-weapon damage
    # digit/state (deduct sentence is digitless judgement; logged).
    dmg_sects = [s for s in range(1, 301)
                 if "kai weapon" in maintext_of(src, s).lower()
                 and "damag" in maintext_of(src, s).lower()]
    # sect138 hit = flash-burn player damage (digit is an END loss,
    # no Kai-weapon damage digit/state): digitless no-op stands.
    err(dmg_sects == [138],
        "B28 maintext kai-weapon+damag census want [138] flash-burn only, got %s" % dmg_sects)
    # Sect237 item digits (Kirusami add-1 / Angsei deduct-2).
    t237 = maintext_of(src, 237).lower()
    err("add 1 to your combat skill" in t237 and "deduct 2" in t237,
        "sect237 Kirusami+1/Angsei-2 sentences missing")
    err("~ b28_has_kirusami = 1" in tables.get(237, "")
        and "~ b28_has_angsei = 1" in tables.get(237, ""),
        "sect237 Kirusami/Angsei takes drift (P2 held)")
    # Drink-timing prints.
    err("when swallowed after combat" in maintext_of(src, 87).lower(),
        "sect87 Laumspur after-combat print missing")
    err("restores 6 endurance" in maintext_of(src, 192).lower(),
        "sect192 Klorva print missing")
    # Equipmnt unique-property totals (delta = total - 5 base).
    equip_path = src / "equipmnt.htm"
    equip = ""
    if equip_path.exists():
        equip = re.sub(r"\s+", " ", html.unescape(
            re.sub(r"<[^>]+>", " ", equip_path.read_text(encoding="utf-8", errors="ignore"))))
    for nm, total in (("Magnara", 8), ("Valiance", 8), ("Illuminatus", 7), ("Kaistar", 7)):
        err(re.search(nm + r".{0,90}\+%d(?![0-9])" % total, equip) is not None,
            "equipmnt %s unique total +%d not found" % (nm, total))
    # Graph dominance: sect139 dominates FN sects + sect200 (steal
    # interval makes held-weapon precondition unreachable; logged).
    adj = {}
    for sid, k in tables.items():
        if 1 <= sid <= 300:
            adj[sid] = {int(x) for x in re.findall(r"->\s*sect(\d+)", k)}
    def _reach_avoiding(avoid):
        seen, stack = {1}, [1]
        while stack:
            u = stack.pop()
            for v in adj.get(u, ()):
                if v == avoid or v in seen:
                    continue
                seen.add(v)
                stack.append(v)
        return seen
    reach_no139 = _reach_avoiding(139)
    for sid, fn in ((71, 7), (136, 8), (254, 9), (200, None)):
        err(sid not in reach_no139,
            "sect%d reachable avoiding sect139 (dominance drift)" % sid)
    seen139, stack139 = {139}, [139]
    while stack139:
        u = stack139.pop()
        for v in adj.get(u, ()):
            if v not in seen139:
                seen139.add(v)
                stack139.append(v)
    err(12 in seen139 and 128 in seen139,
        "restore sects12/128 must stay reachable from sect139")

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"p5: combat={len(COMBAT_SECTS)} plain x{len(COMBAT_SECTS)} variants=0 "
          f"temp={TEMP_SECTS} ignore={IGNORE_ELOSS} loss={KNIFE_LOSS} "
          f"magnara={MAGNARA}(+3) valiance={VALIANCE}(+3) fn={FN_SECTS} "
          f"onset={ONSET_SPEND} psychic254=immune0 drink_callers=2")
    return 0


if __name__ == "__main__":
    sys.exit(main())
