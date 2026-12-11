#!/usr/bin/env python3
"""P5 combat specials + formal gate audit for Book 25 (idempotent).

Re-derived for B25 from B25 source maintext (Dec 11; see decisions.log
p5-*). Mechanism mirrors book24/tools/enrich_p5.py (sect-side setters
immediately before each combat call, cleared at every clone exit by
b25_clear_combat_flags, formal gate audit), with every sect
number/stat/target/amount B25-censused from Materials XHTML maintext.
Combat base stats (CS/END) are the P1-locked census and are NOT
changed here (draft call args verified exact per sect below, evade
args included); P2 pre-combat blocks sit before the combat calls and
are preserved untouched (P5 setters are inserted at the call line).

Psychic immunity, TWO B25 combat families (source combat-block
sentences; draft TODO(immunity) x7 consumed):
- F1 Mindblast-only-not-Kai-surge x1 [84] Urgaroh (explicit "immune
  to Mindblast (but not Kai-surge)" wording): immune_mb=1 at the call
  (draft arg already 1, kept). GM Mindblast +4 branch and retained
  Mindblast +2 blocked (both test immune_mb); Kai-surge +8 toggle
  stays open and retained Psi-surge stays open (psi_active
  Mindblast-precedence test fails open when immune_mb=1; B21-B24 F1
  precedent).
- F3 immune-to-all-forms x5: Xaol Zombies sects140/172/187/222
  ("immune to psychic attack") + Skeleton Guards sect183 ("immune
  to all psychic attacks"). Setter b25_kai_immune=1 sect-side before
  the call + immune_mb 0->1. Every psychic form blocked (no
  "but not Kai-surge" clause is printed at any of these sects).
- No F2 all-but-Kai-surge sect exists in B25 (no such sentence in the
  bookwide immune census): b25_allbutkai_immune stays inert parity
  (0 setters, asserted).
- Sect319 TODO(immunity) is FP narrative: "the creature senses that
  you are immune to its gaze" -- the PLAYER resists the spider's
  hypnosis; sect319 has no combat block (it routes by discipline to
  the Skryza combats sects207/324/190/279, none of which prints an
  immunity sentence). Marker consumed with an FP comment, no setter.

Temp CS mods (draft TODO(temp-mods) x5 consumed; all B25 forms are
sect-side conditional/flat b25_combat_cs_mod setters, whole combat):
- Kai-screen-absent -3 x4 zombies [140,172,187,222]: conditional
  block { b25_has_gm(KaiScreen) == 0: ~ b25_combat_cs_mod = -3 }
  (source "unless you possess the Discipline of Kai-screen, you
  must reduce your COMBAT SKILL by 3 for the duration").
- Sect312 blindness flat b25_combat_cs_mod = -15 ("Due to your
  blindness, you must reduce your COMBAT SKILL by 15").
No B25 sect uses a timed (from/to-round) CS mod: the clone timed
gate stays inert parity (0 timed setters, asserted).

Zombie clones sects140/172/187/222 (identical combat-block shape;
sect187 stats 52/40 differ): survive-3 ("Conduct this combat in the
normal way for three rounds only. If you survive these initial
rounds, you may continue by turning to 260"; b25_survive_rounds = 3
clone stop after round 3, win/dead same-round exits take precedence;
caller single divert ->260 already routes win and survived alike) +
F3 immunity + Kai-screen-absent -3 + Platinum Amulet total-damage shield (R1).
Platinum sentence: "You may reduce the total damage inflicted upon
you by 5 ENDURANCE points due to the protection you gain from
wearing the Platinum Amulet" -- coded as a flat -5 player-loss
total-damage shield pool (R1: pool decremented by amount absorbed; reader b25_lloss_reduce in all three
clones beside the b25_flat_lloss adder; floored at 0, 999 sentinel
kept), sect-side conditional on b25_has_platinum_amulet == 1 (the
sect1 forced record). No earlier book codes this effect (B22-B24
Platinum toggles are cap-exempt records only).

Evade-after-N x7 (draft TODO(evade-rounds) x7 consumed): sect84
Urgaroh after 3 rounds ->73; Skryza family sects97/279 after 5
rounds, sects190/207/324 after 4 rounds, sect265 after 6 rounds
(all ->21, win ->340). The draft call args (allow_evade=1,
evade_rounds=N) already match the source sentences exactly
(verified per sect against the maintext census below); P5 consumes
the markers and asserts the tuples -- no arg changes.

Other combat shapes (full 39-block source scan):
- Sect265 Skryza R1 double-bind: "Do not deduct any ENDURANCE
  points that your enemy may lose in the first round" (existing
  b25_ignore_eloss_rounds=1 reader) AND "you must double any
  ENDURANCE points that you lose in the first round of combat
  only" (NEW reader b25_lloss_double_rounds=1 in all three clones;
  no B22-B24 sect doubles player losses, so this param is new).
- Sect237 Akataz win-rounds routing: win <=3 ->293 / >=4 ->184
  (draft legs gated on b25_win_rounds; combat_result dead exits
  precede the choices; B24 sects52/160/299 precedent).
- Sect312 pre-combat -3 END blast loss: R1 moved to coded _loss in
  enrich_p2 (was prose-only with a false draft-coded comment); the
  -15 blindness mod is the P5 setter.
- No B25 sect uses player-loss ignore rounds, enemy-loss halving,
  or whole-fight unarmed: those clone readers stay inert parity
  (0 setters, asserted).

Kai Weapon NAMED triggers only (ruling C; full situational table
in equipmnt.htm stays INERT except the six printed totals below).
Amounts are TOTAL CS bonuses from the equipmnt Kai Weapon table,
coded as the extra over the +5 base via b25_kai_named_delta
sect-side (suppressed while forced unarmed, as a weapon bonus).
The per-weapon-name conditional blocks key on the single
b25_kai_weapon name VAR set by the P3 wizard (the type VAR cannot
distinguish names; it serves GWM-type stacking only) AND on
b25_kai_weapon_asterisk == 0: sect49 prints the asterisk as "no
longer in your possession", so a lost Kai Weapon cannot fire its
"If you possess" sentence (cleared sects132/229/294/341; sole
other reader is the P2 sect153 gate). The rules readers for the
+5 base and the unarmed-cancel likewise gate on asterisk == 0.
- Raumas (Broadsword, total +6 vs winged) extra +1 x8 sects
  [17,31,64,68,119,213,277,311] (Kraan family + Direflies sect68).
- Kaistar (Sword, total +7 at night) extra +2 x7 sects
  [68,97,190,207,265,279,324] (Direflies + Skryza family).
- Spawnsmite (Axe, total +6 vs reptilian) extra +1 x3 sects
  [70,84,250] (Xaol, Urgaroh, Xaghash).
- Alema (Axe, total +7 vs undead) extra +2 x5 sects
  [140,172,183,187,222] (zombies + Skeleton Guards).
- Valiance (Sword, total +8 vs magicians/magic-born) extra +3
  x6 sects [70,84,140,172,187,222] (Xaol, Urgaroh, zombies).
- Firefall (Broadsword, total +8 vs fire-emitting) extra +3
  x1 sect [90] (Fydakzh).
- Magnara/Sunstrike/Ulnarias/Illuminatus have 0 B25 maintext hits
  anywhere (asserted fail-loud): never-trigger. Non-named Kai
  Weapons get the standard +5 base only (delta VAR stays 0).
Sect68 prints both Kaistar and Raumas; both blocks are coded and
the single held weapon matches only (B24 precedent).

Kai-surge/Kai-screen combat basics (discplnz.htm): Kai-surge +8
(cost 1 END/round, END>6 gate) and exclusive Mindblast +4 free are
the clone toggle/priority form (b25_kai_active/b25_bonus_psychic,
held from B22-B24); Kai-screen prints no generic CS term in B25
(psychic-combat fortress; its only combat print is the zombie
unless-possess -3/-15-family sentence coded above). Improved
surge/screen tiers stay flags-only per ruling D (0 combat readers
of b25_imp_kai_surge/b25_imp_kai_screen, asserted).

Jar/Finglas post-combat offers: the P2 helpers (b25_use_obhanthor/
venell +5 with a Meal, b25_use_satchwort/tortwich +3 post-combat,
b25_drink_finglas +7) are wired into the b25_offer_laumspur
post-combat tunnel (the B21 Cowana / B22 Seota tunnel precedent):
B25 source item sentences place consumption after combat wounds
(Satchwort sect163 / Tortwich sects130/234) or at any time with a
Meal (Obhanthor/Venell sects79/163/234 + fn9/fn12/fn14; Finglas
sect209 "when swallowed... restore 7 ENDURANCE points"). Tunnel
choices are dose/Meal/confiscation gated and loop safely; entry
and loop-top guards keep the tunnel live while any dose remains.
No sect-side offer legs are invented (no B25 maintext sentence
offers these items at a specific sect after a specific combat).

Formal gate audit (B21-B24 P5 method): bookwide source possess-word
census x134 cross-checked against the post-P4 generated leg graph.
P2/P3/P4 coded every positive possession leg except three: sect168
Kai-alchemy ->31 and Magi-magic ->311 (the P4-deferred discipline
siblings; the Bow leg ->17 is P4-gated and the neither leg ->119
stays open) and sect255 Kai-screen ->59 (positive leg found ungated
by this audit; complement ->191 stays open). Exactly those 3 legs
are coded here; every other ungated leg in the possess census is a
do-not/choose-not/yet-to-attain/neither complement, correctly open
(asserted per knot).

Inert clone readers held honestly (0 B25 setters, asserted):
timed cs_mod gate, allbutkai (no F2 sect), psychic_double/
guardian_double/kai_half/ray_only readers, combat_temp/combat_
threshold callers (0 in chunks), Alether offer (0 calls),
eloss_half/ignore_rounds/force_unarmed/unarmed_rounds setters,
Sommerswerd/Skarn readers (Sommerswerd appears only as the sect341
narrative rescue prop, never granted), Talisman reader (0 source
mentions), confiscation setters (0; the B25 asterisk is the
sect153/49 lifecycle, not gear confiscation).

New rules params at P5 (B25 rules.ink combat clone only; engine
untouched): b25_lloss_reduce (Platinum total-damage shield pool, zombies;
R1 ruling) and b25_lloss_double_rounds (sect265 R1 doubling,
R2 literal post-surge reader), each
with a reader in all three clones and clears at the three standard
sites (clear_combat_flags/reset_gear/wiz_reset).

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B22 P2 norm). Fails loudly (exit 1) if any anchor/census
drifts. TODO at P5: immunity7 + temp-mods5 + evade-rounds7 all
consumed -> 0.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK25 = HERE.parent
FULL = BOOK25 / "build" / "full"
CHUNKS = book_paths(BOOK25).chunks
RULES = BOOK25 / "rules.ink"

MARKER = "// P5:"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, allow_evade, evade_rounds, draft immune_mb) per sect.
COMBAT_CALLS = {
    2: ("Wolfhound Handler", 29, 32, 0, 0, 0),
    4: ("Hammerland Bandits (in psychic shock)", 28, 36, 0, 0, 0),
    17: ("Kraan (wounded)", 32, 38, 0, 0, 0),
    25: ("Hammerland Bandits", 29, 36, 0, 0, 0),
    31: ("Kraan (wounded)", 32, 38, 0, 0, 0),
    64: ("Helkona Kraan", 35, 40, 0, 0, 0),
    68: ("Helkona Direflies", 40, 35, 0, 0, 0),
    70: ("Xaol the Necromancer (with Serpent Rod)", 50, 40, 0, 0, 0),
    76: ("Wolfhound Handler", 29, 32, 0, 0, 0),
    78: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    84: ("Urgaroh", 42, 40, 1, 3, 1),
    90: ("Fydakzh", 52, 58, 0, 0, 0),
    94: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    97: ("Skryza", 48, 40, 1, 5, 0),
    119: ("Helkona Kraan", 35, 40, 0, 0, 0),
    127: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    140: ("Xaol Zombie (possessed by Zorkaan)", 55, 43, 0, 0, 0),
    172: ("Xaol Zombie (possessed by Zorkaan)", 55, 43, 0, 0, 0),
    180: ("Drakkarim Assault Squad", 45, 40, 0, 0, 0),
    183: ("Xaol’s Skeleton Guards", 45, 35, 0, 0, 0),
    184: ("Helkona Drakkarim", 32, 35, 0, 0, 0),
    187: ("Xaol Zombie (possessed by Zorkaan)", 52, 40, 0, 0, 0),
    190: ("Skryza (wounded)", 44, 40, 1, 4, 0),
    195: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    207: ("Skryza (wounded)", 46, 40, 1, 4, 0),
    213: ("Helkona Kraan", 38, 40, 0, 0, 0),
    216: ("Drakkarim Assault Squad", 45, 40, 0, 0, 0),
    221: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    222: ("Xaol Zombie (possessed by Zorkaan)", 55, 43, 0, 0, 0),
    237: ("Akataz", 25, 20, 0, 0, 0),
    250: ("Helkona Xaghash", 52, 58, 0, 0, 0),
    265: ("Skryza", 48, 40, 1, 6, 0),
    268: ("Helkona Drakkar", 25, 30, 0, 0, 0),
    277: ("Kraan (wounded)", 32, 38, 0, 0, 0),
    279: ("Skryza", 48, 40, 1, 5, 0),
    311: ("Kraan (with wounded jaw)", 32, 38, 0, 0, 0),
    312: ("Hammerland Bandits", 32, 36, 0, 0, 0),
    324: ("Skryza (wounded)", 45, 40, 1, 4, 0),
    343: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
}

F1 = [84]                                        # Mindblast-only (but not Kai-surge)
F3 = [140, 172, 183, 187, 222]                   # immune-to-all-psychic-forms
ZOMBIES = [140, 172, 187, 222]                   # survive-3 + all-psychic-immune + screen-absent -3 + Platinum -5
EVADE_AFTER = {84: 3, 97: 5, 190: 4, 207: 4, 265: 6, 279: 5, 324: 4}
KAISCREEN_MINUS3 = ZOMBIES
SECT265 = [265]                                  # R1 enemy-ignore + own-loss double
RAUMAS = [17, 31, 64, 68, 119, 213, 277, 311]    # delta +1
KAISTAR = [68, 97, 190, 207, 265, 279, 324]      # delta +2
SPAWNSMITE = [70, 84, 250]                       # delta +1
ALEMA = [140, 172, 183, 187, 222]                # delta +2
VALIANCE = [70, 84, 140, 172, 187, 222]          # delta +3
FIREFALL = [90]                                  # delta +3
TODO_TEMP = [140, 172, 187, 222, 312]
TODO_IMMUNE = [84, 140, 172, 183, 187, 222, 319]
TODO_EVADE = [84, 97, 190, 207, 265, 279, 324]
WINROUNDS = {237: 3}                             # win <= thr -> fast dest else slow dest
WIN_FAST = {237: 293}
WIN_SLOW = {237: 184}


def _named_block(name, delta):
    return ('{ b25_kai_weapon == "%s" and b25_kai_weapon_asterisk == 0:\n'
            '    ~ b25_kai_named_delta = %d\n'
            '}\n') % (name, delta)


RAUMAS_BLOCK = _named_block("Raumas", 1)
KAISTAR_BLOCK = _named_block("Kaistar", 2)
SPAWNSMITE_BLOCK = _named_block("Spawnsmite", 1)
ALEMA_BLOCK = _named_block("Alema", 2)
VALIANCE_BLOCK = _named_block("Valiance", 3)
FIREFALL_BLOCK = _named_block("Firefall", 3)
KAISCREEN_MINUS3_BLOCK = ('{ b25_has_gm(KaiScreen) == 0:\n'
                          '    ~ b25_combat_cs_mod = -3\n'
                          '}\n')
PLATINUM_BLOCK = ('{ b25_has_platinum_amulet == 1:\n'
                  '    ~ b25_lloss_reduce = 5\n'
                  '}\n')


# Sect-side setters inserted immediately before the combat call.
SETTERS = {}
for _sid in F3:
    SETTERS[_sid] = ["~ b25_kai_immune = 1"]
for _sid in ZOMBIES:
    SETTERS.setdefault(_sid, []).append("~ b25_survive_rounds = 3")
SETTERS.setdefault(265, []).append("~ b25_ignore_eloss_rounds = 1")
SETTERS.setdefault(265, []).append("~ b25_lloss_double_rounds = 1")
SETTERS.setdefault(312, []).append("~ b25_combat_cs_mod = -15")
for _sid in KAISCREEN_MINUS3:
    SETTERS.setdefault(_sid, []).append(KAISCREEN_MINUS3_BLOCK.rstrip("\n"))
for _sid in ZOMBIES:
    SETTERS.setdefault(_sid, []).append(PLATINUM_BLOCK.rstrip("\n"))
for _sid in RAUMAS:
    SETTERS.setdefault(_sid, []).append(RAUMAS_BLOCK.rstrip("\n"))
for _sid in KAISTAR:
    SETTERS.setdefault(_sid, []).append(KAISTAR_BLOCK.rstrip("\n"))
for _sid in SPAWNSMITE:
    SETTERS.setdefault(_sid, []).append(SPAWNSMITE_BLOCK.rstrip("\n"))
for _sid in ALEMA:
    SETTERS.setdefault(_sid, []).append(ALEMA_BLOCK.rstrip("\n"))
for _sid in VALIANCE:
    SETTERS.setdefault(_sid, []).append(VALIANCE_BLOCK.rstrip("\n"))
for _sid in FIREFALL:
    SETTERS.setdefault(_sid, []).append(FIREFALL_BLOCK.rstrip("\n"))

# Sect237 win-rounds legs (exact draft lines).
WIN_LABELS = {
    237: ("Win this combat in three rounds or less.", "Win the fight in four rounds or more."),
}


def _winround_lines(sid):
    thr = WINROUNDS[sid]
    fast, slow = WIN_LABELS[sid]
    fast_old = "+ [%s] **%s** -> sect%d\n" % (fast, fast, WIN_FAST[sid])
    fast_new = "+ {b25_win_rounds <= %d} [%s] **%s** -> sect%d\n" % (thr, fast, fast, WIN_FAST[sid])
    slow_old = "+ [%s] **%s** -> sect%d\n" % (slow, slow, WIN_SLOW[sid])
    slow_new = "+ {b25_win_rounds >= %d} [%s] **%s** -> sect%d\n" % (thr + 1, slow, slow, WIN_SLOW[sid])
    return [(fast_old, fast_new), (slow_old, slow_new)]


# ---------------------------------------------------------------- gates
def _gm(disc):
    return "b25_has_gm(%s) == 1" % disc


KA = _gm("KaiAlchemy")
MM = _gm("MagiMagic")
KAISCREEN = _gm("KaiScreen")

# Positive legs newly gated at P5 (the only genuine misses in the
# 134-sect possess census; all other positive legs were P2/P4-coded,
# including the sect168 Bow leg and the sect319 discipline legs):
# (sid, exact old line, gate expr, new label or None to keep label).
LEGS = [
    (168, "+ [Use it.] **Use it.** -> sect31", KA, "Use Kai-alchemy."),
    (168, "+ [Use it (2).] **Use it (2).** -> sect311", MM, "Use Magi-magic."),
    (255, "+ [Kai-screen.] **Kai-screen.** -> sect59", KAISCREEN, None),
]

# Sect319 immunity FP marker consumption (no behaviour change).
SECT319_OLD = "// TODO(immunity)\n"
SECT319_NEW = ("// P5: immunity consumed -- FP narrative (\"you are immune to its gaze\": the player "
               "resists the spider's hypnosis; sect319 has no combat block and prints no "
               "enemy-immunity sentence -- dest combats sects207/324/190/279 print none; no setter)\n")

POSSESS_CENSUS = [1, 9, 17, 18, 20, 21, 22, 29, 31, 34, 35, 37, 41, 44, 45, 48, 49, 51, 53, 55, 56, 57, 60, 62, 64, 68, 70, 71, 74, 80, 81, 83, 84, 87, 89, 90, 91, 92, 95, 97, 100, 103, 108, 111, 113, 115, 116, 118, 119, 125, 126, 135, 136, 139, 140, 142, 144, 145, 148, 150, 152, 153, 154, 159, 161, 162, 167, 168, 169, 172, 173, 177, 182, 183, 187, 188, 190, 194, 198, 199, 200, 201, 206, 207, 208, 211, 213, 220, 222, 223, 224, 228, 230, 235, 238, 240, 241, 243, 247, 248, 250, 252, 255, 260, 261, 262, 263, 264, 265, 272, 273, 276, 277, 279, 280, 281, 283, 286, 287, 299, 302, 304, 305, 307, 311, 319, 320, 321, 324, 329, 334, 345, 346, 347]


def _call_line(name, cs, end, allow, evade, immune):
    return '-> combat("%s", %d, %d, %d, %d, %d) ->' % (name, cs, end, allow, evade, immune)


def _special_notes(sid):
    notes = []
    if sid in F1:
        notes.append("// P5: Mindblast-only immunity (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n")
    if sid in F3:
        notes.append("// P5: immune to all forms of psychic attack (kai_immune setter below + immune_mb 0->1 at call)\n")
    if sid in KAISCREEN_MINUS3:
        notes.append("// P5: Kai-screen absent -3 CS whole combat (conditional b25_combat_cs_mod setter block below)\n")
    if sid == 312:
        notes.append("// P5: blindness -15 CS whole combat (b25_combat_cs_mod=-15 setter below; -3 END blast loss coded in enrich_p2 above, R1)\n")
    if sid in ZOMBIES:
        notes.append("// P5: survive-3-rounds shape (survive_rounds=3 setter below; caller ->260 routes win and survived alike)\n")
        notes.append("// P5: Platinum Amulet total-damage shield pool=5 (conditional b25_lloss_reduce setter block below; R1: absorbed across rounds, decremented)\n")
    if sid == 265:
        notes.append("// P5: R1 double-bind (enemy losses ignored rounds 1-1 + player losses doubled round 1; setters below)\n")
    if sid in EVADE_AFTER:
        dest = 73 if sid == 84 else 21
        notes.append("// P5: evade after %d rounds (draft call args allow_evade=1/evade_rounds=%d kept, asserted vs source; evade ->sect%d)\n"
                     % (EVADE_AFTER[sid], EVADE_AFTER[sid], dest))
    if sid in WINROUNDS:
        notes.append("// P5: win-rounds threshold routing (legs below gated on b25_win_rounds <=%d ->%d / >=%d ->%d)\n"
                     % (WINROUNDS[sid], WIN_FAST[sid], WINROUNDS[sid] + 1, WIN_SLOW[sid]))
    if sid in RAUMAS:
        notes.append("// P5: Raumas named trigger set below (equipmnt total +6 vs winged, extra +1 over base; asterisked/lost Kai Weapon cannot fire)\n")
    if sid in KAISTAR and sid not in ALEMA:
        notes.append("// P5: Kaistar named trigger set below (equipmnt total +7 at night, extra +2 over base; asterisked/lost Kai Weapon cannot fire)\n")
    if sid in SPAWNSMITE:
        notes.append("// P5: Spawnsmite named trigger set below (equipmnt total +6 vs reptilian, extra +1 over base; asterisked/lost Kai Weapon cannot fire)\n")
    if sid in ALEMA:
        _kw = []
        if sid in ALEMA:
            _kw.append("Alema+2")
        if sid in VALIANCE:
            _kw.append("Valiance+3")
        notes.append("// P5: %s named trigger(s) set below (extras over base+5; held weapon matches only; asterisk-gated)\n" % "/".join(_kw))
    elif sid in VALIANCE:
        notes.append("// P5: Valiance named trigger set below (equipmnt total +8 vs magicians/magic-born, extra +3 over base; asterisk-gated)\n")
    if sid in FIREFALL:
        notes.append("// P5: Firefall named trigger set below (equipmnt total +8 vs fire-emitting, extra +3 over base; asterisk-gated)\n")
    return notes


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        if sid in TODO_TEMP:
            if sid in KAISCREEN_MINUS3:
                note = "// P5: temp-mods consumed -- Kai-screen-absent -3 CS conditional coded below (b25_combat_cs_mod setter block)\n"
            else:
                note = "// P5: temp-mods consumed -- blindness -15 CS coded below (b25_combat_cs_mod=-15 setter)\n"
            add(sid, ("str", "// TODO(temp-mods)\n", note))
        if sid in TODO_IMMUNE:
            if sid in F1:
                note = "// P5: immunity consumed -- Mindblast-only family (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n"
            else:
                note = "// P5: immunity consumed -- immune-to-all-forms family (kai_immune setter below + immune_mb 0->1 at call)\n"
            add(sid, ("str", "// TODO(immunity)\n", note))
        if sid in TODO_EVADE:
            note = ("// P5: evade-rounds consumed -- evade after %d rounds coded by the draft call args "
                    "(allow_evade=1, evade_rounds=%d asserted vs source census below)\n"
                    % (EVADE_AFTER[sid], EVADE_AFTER[sid]))
            add(sid, ("str", "// TODO(evade-rounds)\n", note))
        if sid not in SETTERS:
            continue
        immune_new = 1 if sid in F3 else immune
        head = ""
        for note in _special_notes(sid):
            head += note
        for setter in SETTERS.get(sid, []):
            head += setter + "\n"
        old_call = _call_line(name, cs, end, allow, evade, immune)
        new_call = _call_line(name, cs, end, allow, evade, immune_new)
        add(sid, ("str", old_call, head + new_call))

    # Sect319 immunity FP marker (no combat call in the knot).
    add(319, ("str", SECT319_OLD, SECT319_NEW))

    # Win-rounds gates.
    for sid in sorted(WINROUNDS):
        for old, new in _winround_lines(sid):
            add(sid, ("str", old, new))
        # First win-rounds line carries the note (marker for skip logic);
        # the call-site notes already carry // P5: at sect237 (no setters
        # there), so prepend the shape note to the first gated leg.
        add(sid, ("str", _winround_lines(sid)[0][1],
                  "// P5: sect237 win-rounds threshold gates below (b25_win_rounds recorded by the clone; dead exits precede)\n"
                  + _winround_lines(sid)[0][1]))

    seen_gate = set()
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        new_line = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        if sid not in seen_gate:
            new_line = "// P5: gate audit (positive leg gated here at P5; complement kept open)\n" + new_line
            seen_gate.add(sid)
        add(sid, ("str", old_line, new_line))
    return patches


PATCHES = build_patches()


def source_dir():
    """Materials subdir holding sect*.htm (B22 P4 pattern)."""
    cfg = json.loads((BOOK25 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def maintext_of(src_dir, sid):
    """Stripped maintext of one source sect (tags removed, links kept
    as [->N]); empty string if the sect file is missing."""
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        return ""
    s = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<div class="maintext[^>]*>(.*?)<p id="page-navigation"', s, re.S)
    t = m.group(1) if m else s
    t = re.sub(r'<a href="sect(\d+)\.htm"[^>]*>(.*?)</a>', r"\2 [->\1]", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def source_sects_with(src_dir, needle):
    return [n for n in range(1, 351) if needle in maintext_of(src_dir, n).lower()]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 25 first (then enrich_p1..p4)")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    all_chunks = "\n".join(tables[s] for s in sorted(tables))
    rules = read_text(RULES) if RULES.exists() else ""

    def err(cond, msg):
        if not cond:
            errors.append(msg)

    # ---- rules.ink P5 additions -------------------------------------
    err(rules.count("=== b25_offer_alether ===") == 1,
        "rules.ink b25_offer_alether knot want x1 (inert parity, 0 B25 calls)")
    for var in ("b25_cs_mod_value", "b25_cs_mod_from_round", "b25_cs_mod_to_round",
                "b25_last_lloss", "b25_last_eloss", "b25_kai_named_delta",
                "b25_combat_cs_mod", "b25_survive_rounds", "b25_eloss_half",
                "b25_ignore_eloss_rounds", "b25_lloss_reduce",
                "b25_lloss_double_rounds"):
        err(rules.count("VAR %s = 0" % var) == 1,
            "rules.ink VAR %s want x1" % var)
    for var in ("b25_cs_mod_value", "b25_cs_mod_from_round", "b25_cs_mod_to_round",
                "b25_kai_named_delta", "b25_survive_rounds", "b25_eloss_half",
                "b25_ignore_eloss_rounds",
                "b25_lloss_double_rounds"):
        err(rules.count("~ %s = 0" % var) == 3,
            "rules.ink ~ %s = 0 clears want x3 (clear_combat_flags/reset_gear/wiz_reset), got %d"
            % (var, rules.count("~ %s = 0" % var)))
    # R1: lloss_reduce shield readers assign =0 in-branch x3 clones, so
    # count only the commented clear sites (clear/reset lines carry //).
    err(rules.count("~ b25_lloss_reduce = 0 //") == 3,
        "rules.ink lloss_reduce clears want x3 commented sites (R1 shield), got %d"
        % rules.count("~ b25_lloss_reduce = 0 //"))
    for var in ("b25_last_lloss", "b25_last_eloss"):
        err(rules.count("~ %s = 0" % var) == 8,
            "rules.ink ~ %s = 0 clears want x8 (3 clone entries + 3 clone dead-entries + reset_gear/wiz_reset; NOT clear_combat_flags), got %d"
            % (var, rules.count("~ %s = 0" % var)))
    err(rules.count("~ b25_combat_cs_mod = 0") == 6,
        "rules.ink ~ b25_combat_cs_mod = 0 want x6 (3 clears + 3 clone timed gates), got %d"
        % rules.count("~ b25_combat_cs_mod = 0"))
    err(rules.count("{ b25_cs_mod_from_round > 0:") == 3,
        "rules.ink timed-gate clone tests want x3, got %d" % rules.count("{ b25_cs_mod_from_round > 0:"))
    err(rules.count("~ b25_last_lloss = lloss + kai_loss + psi_loss") == 3
        and rules.count("~ b25_last_eloss = eloss") == 3,
        "rules.ink last-loss clone records want x3/x3")
    err(rules.count('combat_result = "survived"') == 3,
        "rules.ink survived exits want x3 (combat/combat_temp/combat_threshold clones)")
    err(rules.count("{ b25_survive_rounds > 0 and round >= b25_survive_rounds and lw_dead == 0:") == 3,
        "rules.ink survive_rounds clone tests want x3")
    err(rules.count("{ b25_eloss_half == 1 and eloss < 999 and eloss > 0:") == 3,
        "rules.ink eloss_half clone readers want x3 (inert parity, 0 B25 setters)")
    err(rules.count("{ b25_ignore_eloss_rounds > 0 and round <= b25_ignore_eloss_rounds:") == 3,
        "rules.ink ignore_eloss_rounds clone readers want x3 (sect265)")
    err(rules.count("{ b25_lloss_reduce > 0 and lloss < 999 and lloss > 0:") == 3,
        "rules.ink lloss_reduce clone readers want x3 (P5(B25) Platinum total-pool shield, zombies)")
    err(rules.count("{ b25_lloss_double_rounds > 0 and round <= b25_lloss_double_rounds and lloss < 999 and lw_dead == 0:") == 3,
        "rules.ink lloss_double_rounds clone readers want x3 (P5(B25) sect265 R1 doubling)")
    err(rules.count("~ lloss = lloss - b25_lloss_reduce") == 3
        and rules.count("~ lloss = lloss * 2") == 3,
        "rules.ink P5 loss-modifier bodies want x3/x3")
    err(rules.count("b25_allbutkai_immune == 1") == 1 and rules.count("b25_allbutkai_immune == 0") == 2,
        "rules.ink allbutkai readers want x1 ==1 (psi_active) + x2 ==0 (bonus branches); B25 F2 sects = 0")
    err(rules.count("b25_alether_active == 1") == 2,
        "rules.ink alether_active readers want x2 (effective_cs + offer guard; inert parity)")
    err(rules.count("{ b25_kai_named_delta != 0 and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_kai_weapon_asterisk == 0:") == 1,
        "rules.ink kai_named_delta effective_cs reader want x1 (asterisk-gated, P5(B25))")
    err(rules.count("{ b25_kai_weapon != \"\" and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_kai_weapon_asterisk == 0:") == 1,
        "rules.ink Kai Weapon +5 base reader want x1 (asterisk-gated, P5(B25))")
    err(rules.count("{ b25_combat_cs_mod != 0:") == 1,
        "rules.ink combat_cs_mod effective_cs reader want x1")
    err(rules.count("[Use Kai-ray.]") == 3,
        "rules.ink Kai-ray choices want x3 clone parity (unreachable at quotas 5/6/7/8/9)")
    err(rules.count("{ b25_rank_level >= 15:") == 1,
        "rules.ink sun_prince >=15 helper want x1 (rank inert audit)")
    # Improved surge/screen tiers are flags-only (ruling D): no combat readers.
    _combat_region = rules[rules.find("=== function b25_kai_active"):rules.find("=== b25_offer_laumspur ===")]
    err("b25_imp_kai_surge" not in _combat_region and "b25_imp_kai_screen" not in _combat_region,
        "rules.ink improved surge/screen flags want 0 combat-region readers (flags-only per ruling D)")
    clr = rules[rules.find("=== function b25_clear_combat_flags() ==="):]
    clr = clr[:clr.find("~ return 1")]
    for var in ("b25_kai_immune", "b25_allbutkai_immune", "b25_alether_active",
                "b25_kai_named_delta", "b25_combat_cs_mod", "b25_survive_rounds",
                "b25_cs_mod_value", "b25_cs_mod_from_round", "b25_cs_mod_to_round",
                "b25_eloss_half", "b25_ignore_eloss_rounds", "b25_lloss_reduce",
                "b25_lloss_double_rounds"):
        err(("~ %s = 0" % var) in clr,
            "rules.ink clear_combat_flags missing ~ %s = 0" % var)
    err("~ b25_last_lloss = 0" not in clr and "~ b25_last_eloss = 0" not in clr,
        "rules.ink clear_combat_flags must NOT clear last-loss (caller reads after return)")
    # Post-combat tunnel: P5(B25) jar/Finglas choices wired (source item
    # sentences + B21/B22 tunnel precedent); guards mirror at entry/loop.
    laum = rules[rules.find("=== b25_offer_laumspur ==="):rules.find("=== b25_offer_alether ===")]
    err(laum.count("b25_gear_confiscated == 1") == 2,
        "rules.ink laumspur tunnel confiscation entry+loop guards want x2, got %d"
        % laum.count("b25_gear_confiscated == 1"))
    err(laum.count("b25_obhanthor_doses <= 0 and b25_venell_doses <= 0 and b25_satchwort_doses <= 0 and b25_tortwich_doses <= 0 and b25_has_finglas_potion == 0") == 2,
        "rules.ink tunnel jar/Finglas entry+loop guards want x2, got %d"
        % laum.count("b25_obhanthor_doses <= 0 and b25_venell_doses <= 0 and b25_satchwort_doses <= 0 and b25_tortwich_doses <= 0 and b25_has_finglas_potion == 0"))
    for frag in ("~ b25_drink_finglas()", "~ b25_use_obhanthor()",
                 "~ b25_use_venell()", "~ b25_use_satchwort()",
                 "~ b25_use_tortwich()"):
        err(laum.count(frag) == 1,
            "rules.ink tunnel choice %s want x1, got %d" % (frag, laum.count(frag)))
    err(laum.count("[Eat a dose of Obhanthor with a Meal.]") == 1
        and laum.count("[Swallow a dose of Venell with a Meal.]") == 1
        and laum.count("[Consume a dose of Satchwort.]") == 1
        and laum.count("[Consume a dose of Tortwich.]") == 1
        and laum.count("[Swallow the Potion of Finglas.]") == 1,
        "rules.ink tunnel jar/Finglas choice labels want x1 each")
    ale = rules[rules.find("=== b25_offer_alether ==="):]
    ale = ale[:ale.find("=== combat_temp")]
    err(ale.count("b25_gear_confiscated == 1") == 1,
        "rules.ink Alether offer confiscation entry guard want x1, got %d"
        % ale.count("b25_gear_confiscated == 1"))
    err(rules.count("-> b25_offer_laumspur ->") == 2,
        "rules.ink laumspur win-exit offers want x2 (plain + temp, threshold untunnelled)")
    # Inert-parity census: no B25 setters for clone-only shapes.
    for var in ("b25_psychic_double", "b25_guardian_double", "b25_ray_only",
                "b25_kai_half"):
        err(("~ %s = 1" % var) not in all_chunks and ("~ %s = 1" % var) not in rules,
            "inert-parity setter ~ %s = 1 must have 0 sites" % var)
    err("~ b25_allbutkai_immune = 1" not in rules and "~ b25_allbutkai_immune = 1" not in all_chunks,
        "allbutkai setters want 0 (no B25 F2 sect)")
    err("~ b25_eloss_half = 1" not in all_chunks,
        "chunk eloss_half setters want 0 (no B25 halving sentence)")
    err("~ b25_ignore_rounds = " not in all_chunks,
        "chunk ignore_rounds setters want 0 (no B25 player-ignore sentence)")
    err("~ b25_force_unarmed = 1" not in all_chunks,
        "chunk force_unarmed setters want 0 (no B25 unarmed combat sentence)")
    err("~ b25_has_talisman_defiance = 1" not in all_chunks,
        "chunk Talisman setters want 0 (B25 source talisman census 0)")
    err("has_sommerswerd() == 1" in rules,
        "rules Sommerswerd inert readers missing (parity census)")
    err("~ b25_gear_confiscated = 1" not in all_chunks and "~ b25_all_confiscated = 1" not in all_chunks,
        "chunk confiscation setters want 0 (B25 asterisk is not confiscation)")

    # ---- chunk audits: setters / calls / shapes ---------------------
    err(all_chunks.count("-> b25_offer_alether ->") == 0,
        "chunks b25_offer_alether calls want x0 (B25 Alether census 0; offer knot inert parity), got %d"
        % all_chunks.count("-> b25_offer_alether ->"))

    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    err(setter_sids("~ b25_kai_immune = 1") == F3,
        "kai_immune setters want %s, got %s" % (F3, setter_sids("~ b25_kai_immune = 1")))
    err(setter_sids("~ b25_allbutkai_immune = 1") == [],
        "allbutkai setters want [] (no B25 F2 sect), got %s" % setter_sids("~ b25_allbutkai_immune = 1"))
    err(setter_sids("~ b25_survive_rounds = 3") == ZOMBIES,
        "survive_rounds=3 setters want %s, got %s" % (ZOMBIES, setter_sids("~ b25_survive_rounds = 3")))
    err(setter_sids("~ b25_ignore_eloss_rounds = 1") == SECT265,
        "ignore_eloss_rounds=1 setters want %s, got %s" % (SECT265, setter_sids("~ b25_ignore_eloss_rounds = 1")))
    err(setter_sids("~ b25_lloss_double_rounds = 1") == SECT265,
        "lloss_double_rounds=1 setters want %s, got %s" % (SECT265, setter_sids("~ b25_lloss_double_rounds = 1")))
    err(setter_sids("~ b25_combat_cs_mod = -15") == [312],
        "combat_cs_mod=-15 setters want [312], got %s" % setter_sids("~ b25_combat_cs_mod = -15"))
    err(setter_sids("{ b25_has_gm(KaiScreen) == 0:\n    ~ b25_combat_cs_mod = -3") == KAISCREEN_MINUS3,
        "Kai-screen-absent -3 conditional setters want %s, got %s"
        % (KAISCREEN_MINUS3, setter_sids("{ b25_has_gm(KaiScreen) == 0:\n    ~ b25_combat_cs_mod = -3")))
    err(setter_sids("{ b25_has_platinum_amulet == 1:\n    ~ b25_lloss_reduce = 5") == ZOMBIES,
        "Platinum lloss_reduce setters want %s, got %s"
        % (ZOMBIES, setter_sids("{ b25_has_platinum_amulet == 1:\n    ~ b25_lloss_reduce = 5")))
    err(setter_sids("~ b25_cs_mod_value = ") == [] and setter_sids("~ b25_cs_mod_from_round = ") == []
        and setter_sids("~ b25_cs_mod_to_round = ") == [],
        "timed cs_mod setters want [] (no B25 timed sect)")
    for nm, want, delta in (("Raumas", RAUMAS, 1), ("Kaistar", KAISTAR, 2),
                            ("Spawnsmite", SPAWNSMITE, 1), ("Alema", ALEMA, 2),
                            ("Valiance", VALIANCE, 3), ("Firefall", FIREFALL, 3)):
        frag = '{ b25_kai_weapon == "%s" and b25_kai_weapon_asterisk == 0:' % nm
        err(setter_sids(frag) == want,
            "%s named blocks want %s, got %s" % (nm, want, setter_sids(frag)))
    err(all_chunks.count("b25_kai_weapon_asterisk == 0:\n    ~ b25_kai_named_delta") == 30,
        "named-trigger asterisk-gated blocks bookwide want x30 (8+7+3+5+6+1), got %d"
        % all_chunks.count("b25_kai_weapon_asterisk == 0:\n    ~ b25_kai_named_delta"))
    err(setter_sids("~ b25_kai_named_delta = 1") == sorted(set(RAUMAS) | set(SPAWNSMITE)),
        "named-delta +1 setters want %s, got %s"
        % (sorted(set(RAUMAS) | set(SPAWNSMITE)), setter_sids("~ b25_kai_named_delta = 1")))
    err(setter_sids("~ b25_kai_named_delta = 2") == sorted(set(KAISTAR) | set(ALEMA)),
        "named-delta +2 setters want %s, got %s"
        % (sorted(set(KAISTAR) | set(ALEMA)), setter_sids("~ b25_kai_named_delta = 2")))
    err(setter_sids("~ b25_kai_named_delta = 3") == sorted(set(VALIANCE) | set(FIREFALL)),
        "named-delta +3 setters want %s, got %s"
        % (sorted(set(VALIANCE) | set(FIREFALL)), setter_sids("~ b25_kai_named_delta = 3")))
    # Asterisk lifecycle held (P2 coding; P5 named blocks read it).
    err(setter_sids("~ b25_kai_weapon_asterisk = 1") == [49],
        "asterisk setters want [49], got %s" % setter_sids("~ b25_kai_weapon_asterisk = 1"))
    err(setter_sids("~ b25_kai_weapon_asterisk = 0") == [132, 229, 294, 341],
        "asterisk clears want [132, 229, 294, 341], got %s" % setter_sids("~ b25_kai_weapon_asterisk = 0"))
    k153 = tables.get(153, "")
    err("{b25_kai_weapon_asterisk == 0}" in k153 and "{b25_kai_weapon_asterisk == 1}" in k153
        and "-> sect225" in k153 and "-> sect341" in k153,
        "sect153 asterisk partition gates drift (225 iff 0, 341 iff 1)")
    # Setters must precede the combat call in their knot.
    for sid in sorted(SETTERS):
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        for setter in SETTERS[sid]:
            first = setter.split("\n")[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call" % (sid, first[:40]))
    # Combat call tuples exact (stats P1-locked; immune arg per family;
    # evade args per source sentences).
    call_re = re.compile(r'-> combat\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\) ->')
    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        knot = tables.get(sid, "")
        found = call_re.findall(knot)
        err(len(found) == 1, "sect%d combat calls want x1 got %d" % (sid, len(found)))
        if found:
            g = found[0]
            want_immune = 1 if sid in F3 else immune
            err((g[0], int(g[1]), int(g[2]), int(g[3]), int(g[4]), int(g[5]))
                == (name, cs, end, allow, evade, want_immune),
                "sect%d combat tuple drift %s want immune=%d" % (sid, g, want_immune))
    err("-> combat_temp(" not in all_chunks and "-> combat_threshold(" not in all_chunks,
        "B25 chunks combat_temp/combat_threshold callers want 0 (all B25 temps are VAR setters)")
    # Evade caller routing held (evaded dest per source sentence).
    err('combat_result == "evaded"' in tables.get(84, "") and "-> sect73" in tables.get(84, ""),
        "sect84 evaded routing ->73 drift")
    for sid in (97, 190, 207, 265, 279, 324):
        err('combat_result == "evaded"' in tables.get(sid, "") and "-> sect21" in tables.get(sid, "")
            and "-> sect340" in tables.get(sid, ""),
            "sect%d Skryza evaded->21 / win->340 routing drift" % sid)
    # Win-rounds legs exact (sect237 only).
    for _old, new in _winround_lines(237):
        err(new.strip() in tables.get(237, ""),
            "sect237 win-rounds gated leg missing: %s" % new.strip()[:70])
    # Zombie survive-3 caller routing held (->260 single divert).
    for sid in ZOMBIES:
        err("-> sect260" in tables.get(sid, ""),
            "sect%d survive-3 caller must keep ->260 divert" % sid)
    # Sect319 FP: no combat call, no setter, marker consumed.
    err("-> combat(" not in tables.get(319, "") and "// P5: immunity consumed -- FP narrative" in tables.get(319, ""),
        "sect319 FP immunity consumption drift")

    def ungated_targets(sid):
        out = []
        for ln in tables.get(sid, "").splitlines():
            s = ln.strip()
            if s.startswith("+") and not s.startswith("+ {"):
                m = re.search(r"-> sect(\d+)$", s)
                if m:
                    out.append(int(m.group(1)))
        return out

    # Complements stay open at the gated sects.
    err(119 in ungated_targets(168),
        "sect168 neither complement want ungated 119, got %s" % ungated_targets(168))
    err(191 in ungated_targets(255),
        "sect255 do-not-possess complement want ungated 191, got %s" % ungated_targets(255))

    # ---- gate audit ---------------------------------------------------
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        want = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        err(want in tables.get(sid, ""),
            "sect%d gated leg missing: %s" % (sid, want[:70]))
    gate_sids = sorted({sid for sid, _o, _e, _l in LEGS})
    err(len(LEGS) == 3 and gate_sids == [168, 255],
        "gate audit census drift: legs=%d sids=%s (want 3 legs / sects168+255)" % (len(LEGS), gate_sids))
    for sid in gate_sids:
        err(bool(ungated_targets(sid)),
            "sect%d all legs gated (complement must stay open)" % sid)
    # Label audit on touched gate/shape sids (<=85, no sect digits, distinct).
    for sid in sorted(set(gate_sids) | {237}):
        labs = []
        for ln in tables.get(sid, "").splitlines():
            s = ln.strip()
            if s.startswith("+") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    err(len(m.group(1)) <= 85,
                        "sect%d label exceeds 85: %s" % (sid, m.group(1)[:60]))
                    err(not re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)),
                        "sect%d label has sect digits: %s" % (sid, m.group(1)[:60]))
        err(len(labs) == len(set(labs)),
            "sect%d duplicate nav labels: %s" % (sid, labs))
    # Danger lock held: P4 locked danger_choices {} (0 legs bookwide).
    danger_lines = [ln for t in tables.values() for ln in t.splitlines()
                    if ln.strip().startswith("+") and "(Danger!)" in ln]
    err(len(danger_lines) == 0,
        "(Danger!) choice lines bookwide want x0 (P4 lock {}), got %d" % len(danger_lines))

    # ---- TODO consumption ---------------------------------------------
    counts = todo_counts(FULL, CHUNKS)
    err(sum(counts.values()) == 0,
        "TODO total want 0 after P5, got %s" % dict(counts))

    # ---- source censuses (fail-loud) ----------------------------------
    src_dir = source_dir()

    def want_sects(needle, want, label):
        got = source_sects_with(src_dir, needle)
        err(got == want, "source %s want %s got %s" % (label, want, got))

    want_sects("possess", POSSESS_CENSUS, "possess-word census x134 (gate-audit base)")
    want_sects("immune", TODO_IMMUNE, "immune-word census (F1+F3 sects + sect319 FP)")
    want_sects("immune to mindblast (but not kai-surge)", F1, "F1 Mindblast-only census")
    want_sects("immune to all psychic attacks", [183], "sect183 explicit all-attacks census")
    want_sects("immune to psychic attack", ZOMBIES, "zombie immune-to-psychic-attack census")
    want_sects("you may evade", TODO_EVADE, "evade-offer census x7")
    want_sects("evade this combat after three rounds", [84], "sect84 evade-3 census")
    want_sects("evade this fight after five rounds", [97, 279], "Skryza evade-5 census")
    want_sects("evade this fight after four rounds", [190, 207, 324], "Skryza evade-4 census")
    want_sects("evade this fight after six rounds", [265], "sect265 evade-6 census")
    want_sects("three rounds only", ZOMBIES, "zombie survive-3 census")
    want_sects("unless you possess the discipline of kai-screen", ZOMBIES, "zombie Kai-screen-absent census")
    want_sects("reduce your combat skill by 3", KAISCREEN_MINUS3, "Kai-screen-absent -3 census")
    want_sects("reduce your combat skill by 15", [312], "sect312 blindness -15 census")
    want_sects("reduce the total damage inflicted upon you by 5", ZOMBIES, "Platinum total-pool -5 census")
    want_sects("do not deduct any endurance points that your enemy may lose in the first round",
               SECT265, "sect265 enemy-ignore-R1 census")
    want_sects("double any endurance points that you lose in the first round",
               SECT265, "sect265 own-loss-double-R1 census")
    want_sects("win this combat in three rounds or less", [237], "sect237 win-fast census")
    want_sects("win the fight in four rounds or more", [237], "sect237 win-slow census")
    want_sects("blindness", [312], "sect312 blindness-word census")
    want_sects("raumas", RAUMAS, "Raumas census")
    want_sects("kaistar", KAISTAR, "Kaistar census")
    want_sects("spawnsmite", SPAWNSMITE, "Spawnsmite census")
    want_sects("alema", ALEMA, "Alema census")
    want_sects("valiance", VALIANCE, "Valiance census")
    want_sects("firefall", FIREFALL, "Firefall census")
    for nm in ("magnara", "sunstrike", "ulnarias", "illuminatus"):
        want_sects(nm, [], "named Kai Weapon %s (want never-trigger)" % nm)
    want_sects("obhanthor", [79, 163], "Obhanthor census")
    want_sects("venell", [234], "Venell census")
    want_sects("satchwort", [163], "Satchwort census")
    want_sects("tortwich", [130, 234], "Tortwich census")
    want_sects("finglas", [209], "Finglas census")
    want_sects("talisman", [], "Talisman census (want none in B25)")
    want_sects("alether", [], "Alether census (want none in B25)")
    want_sects("cowana", [], "Cowana census (want none in B25)")
    # Source leg targets for the shape sects.
    for sid, tgts in ((84, (73, 100)), (97, (21, 340)), (190, (21, 340)),
                      (207, (21, 340)), (265, (21, 340)), (279, (21, 340)),
                      (324, (21, 340)), (140, (260,)), (172, (260,)),
                      (187, (260,)), (222, (260,)), (237, (293, 184)),
                      (312, (253,)), (183, (266,)), (168, (31, 311, 17, 119)),
                      (255, (59, 191))):
        t = maintext_of(src_dir, sid)
        for tg in tgts:
            err("[->%d]" % tg in t,
                "source sect%d target %d missing in maintext" % (sid, tg))
    # Gate-audit source sentences: each new gated leg's dest + discipline
    # word must appear in that sect's maintext (possession-turn pairing).
    _disc_word = {
        "b25_has_gm(KaiAlchemy) == 1": "kai-alchemy",
        "b25_has_gm(MagiMagic) == 1": "magi-magic",
        "b25_has_gm(KaiScreen) == 1": "kai-screen",
    }
    for sid, old_line, expr, _lab in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        t = maintext_of(src_dir, sid)
        err("[->%s]" % tgt in t and _disc_word[expr] in t.lower(),
            "source sect%d gate sentence missing (disc=%s dest=%s)"
            % (sid, _disc_word[expr], tgt))
    # Sect265 prints no unarmed sentence (force_unarmed held at 0 setters).
    err("unarmed" not in maintext_of(src_dir, 265).lower(),
        "source sect265 must carry no unarmed sentence")
    # Equipmnt Kai Weapon table printed totals (unique-property CS).
    eq_p = src_dir / "equipmnt.htm"
    if eq_p.exists():
        eq = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", eq_p.read_text(encoding="utf-8", errors="ignore"))))
        for frag, lab in (("versus winged enemies +6", "Raumas total +6"),
                          ("when used at night +7", "Kaistar total +7"),
                          ("versus reptilian enemies +6", "Spawnsmite total +6"),
                          ("versus undead enemies +7", "Alema total +7"),
                          ("against magicians or creatures born of magic +8", "Valiance total +8"),
                          ("versus fire-emitting enemies +8", "Firefall total +8")):
            err(frag in eq, "equipmnt.htm Kai Weapon table missing %s (%s)" % (lab, frag))
    else:
        errors.append("equipmnt.htm missing in source dir (Kai Weapon table census)")

    if errors:
        for e in errors:
            print("ERROR", e)
        print("p5: FAIL patched=%d skipped=%d errors=%d" % (len(patched), len(skipped), len(errors)))
        return 1
    print("p5: patched=%s skipped=%s" % (patched, skipped))
    print("p5: TODO remaining: %s total=%d" % (dict(counts), sum(counts.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
