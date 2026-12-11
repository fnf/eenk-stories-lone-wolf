#!/usr/bin/env python3
"""P5 combat specials + formal gate audit for Book 24 (idempotent).

Re-derived for B24 from B24 source maintext (Dec 11; see decisions.log
p5-*). Mechanism mirrors book23/tools/enrich_p5.py (sect-side setters
immediately before each combat call, cleared at every clone exit by
b24_clear_combat_flags, formal gate audit), with every sect
number/stat/target/amount B24-censused from Materials XHTML maintext.
Combat base stats (CS/END) are the P1-locked census and are NOT
changed here; P2 pre-combat blocks (sect53 -2 END ankle wound) sit
before the combat calls and are preserved untouched (P5 setters are
inserted at the call line, after those blocks).

Psychic immunity, THREE B24 combat families (source combat-block
sentences; draft TODO(immunity) x11 consumed):
- F1 Mindblast-only-not-Kai-surge x2 [161,299] (explicit "(but not
  Kai-surge)" wording): immune_mb=1 at the call (draft arg already
  1, kept). GM Mindblast +4 branch and retained Mindblast +2
  blocked (both test immune_mb); Kai-surge +8 toggle stays open and
  retained Psi-surge stays open (psi_active Mindblast-precedence
  test fails open when immune_mb=1; B21/B22/B23 F1 precedent).
- F3 immune-to-all-forms: River Serpents x5 [4,29,68,206,317]
  (explicit "immune to all forms of psychic attack") + Supreme
  Zorkaan baseline sects75/154/182. Setter b24_kai_immune=1
  sect-side before the call + immune_mb 0->1. Every psychic form
  blocked. Sects75/154 wording is "immune to your level of psychic
  attack": the baseline reading (all forms blocked, Kai-surge
  included) is proved inside the four-variant set itself -- sect136
  (Blue) says "normally immune to your level ... However ... If you
  possess Kai-surge, you may use it to full effect", which is only
  meaningful if the baseline blocks Kai-surge; sect182 (Red) spells
  the same baseline out as "immune to all forms". Sect154 (Yellow)
  additionally removes all innate psychic powers, so all-forms
  blocked is also the truthful net effect there (plus -7 CS below).
- F2 immune-to-all-but-Kai-surge x1 [136] (Blue Vial only):
  setter b24_allbutkai_immune=1 + immune_mb 0->1. Mindblast forms
  and Psi-surge blocked (psi_active flag test); Kai-surge +8 open
  at full effect per the Blue-Vial sentence.
- Shadow Zorkaan sects92/264/282 are "temporarily vulnerable to all
  forms of psychic attack": no setter coded (immune_mb stays 0, so
  every psychic form is already open -- the sentence's content is
  exactly that contrast with the immune sects; no "double bonuses"
  wording exists here, unlike B22 Kholo). Their draft TODOs are
  temp-mods only (Kai-screen +3 below), consumed as such.

Temp CS mods (draft TODO(temp-mods) x7 consumed; all B24 forms are
sect-side conditional/flat b24_combat_cs_mod setters, whole combat):
- Kai-screen +3 if possessed x4 [92,182,264,282]: conditional block
  { b24_has_gm(KaiScreen) == 1: ~ b24_combat_cs_mod = 3 }.
- Kai-screen-absent -3 x2 [75,136]: conditional block on
  b24_has_gm(KaiScreen) == 0 (source "unless you possess" / "if you
  do not possess" wording; B22 sect67 oxygen precedent).
- Sect154 Yellow-Vial powers removed: flat b24_combat_cs_mod = -7.
No B24 sect uses a timed (from/to-round) CS mod: the clone timed
gate stays inert parity (0 timed setters, asserted).

Zorkaan vial variants + survive-3 (hub sect175, P2-coded gates
held): the four dests are reached ONLY from sect175 (inbound census
asserted), and each dest prose narrates retrieving/swallowing its
vial, so vial consumption is coded at the dest (P2 tray-use form:
snapshot temp, erase toggle, conditional "Used up" print) and the
variant effects are coded sect-side at the same dest:
- 182 Red: F3 + Kai-screen +3 conditional + Alema/Kaistar named.
- 136 Blue: F2 + Kai-screen-absent -3 conditional + Alema/Kaistar.
- 154 Yellow: F3-equivalent (powers removed) + flat -7 CS +
  Alema/Kaistar.
- 75 none/declined: F3 baseline + Kai-screen-absent -3 conditional
  + Alema/Kaistar; no vial erased (a declined vial stays carried).
Vial possession at the hub comes from the P2 take-any tunnels at
sects256/349 (creation-path independent; asserted setter census),
NEVER from any wizard grant. All four: b24_survive_rounds = 3
(clone stop after round 3; win/dead same-round exits take
precedence per B22 Sesketera precedent; caller single divert
->209 already routes win and survived alike).

Other combat shapes (full 36-block source scan; several carried NO
draft TODO and were caught here, B23 sect216 precedent):
- Sect80 single-round loss-comparison: survive_rounds=1 setter +
  clone-recorded b24_last_lloss/b24_last_eloss raw CRT losses;
  caller legs gated b24_last_eloss >= b24_last_lloss ->64 (source:
  "higher or equal" inflicted) / b24_last_lloss > b24_last_eloss
  ->111 (exhaustive binary partition; equal goes to 64, unlike the
  B23 sect60 three-way tie leg). This codes the factual leg P4
  deliberately left ungated/unmarked; the P4 danger lock
  {46,116,243} is stage-local and unmoved (sect80 leg is now gated,
  so it never counted as a danger leg).
- Sect4 pre-combat Kai-surge backlash: the prose "(lose 1 ENDURANCE
  point)" sentence before the combat header coded death-guarded
  (P2 sect53 loss form) immediately before the call; the F3
  immunity at the call is the cause narrated.
- Sect206 player-loss ignore rounds 1-4 (net sentence): existing
  b24_ignore_rounds=4 reader (zeroes player losses + surge costs).
- Surprise player-loss ignore rounds 1-2 x4 [9,138,185,211]
  (Horse-scouts clones): b24_ignore_rounds=2. Sect196 Horse-scouts
  (38/36) carries NO such sentence and gets no setter (held exact).
- Guard Dogs [101,265,312]: NEW b24_ignore_eloss_rounds=2 (enemy
  losses ignored rounds 1-2; reader in all three clones beside the
  player-ignore reader). Whole-fight unarmed (b24_force_unarmed=1)
  ONLY at sects101/312 -- sect265's block has no unarmed sentence
  (prior-audit "unarmed x3" claim contradicted by source; held).
- Farmer's Son sect53: NEW b24_eloss_half=1 (halve all enemy END
  losses; clone reader eloss/2 guarded eloss<999 and eloss>0 so
  the 999 sentinel can never halve into a legal loss). The P2
  pre-combat -2 ankle loss is preserved before the setter.
- Win-rounds routing: sects52/160 win <=5 ->187 / >=6 ->35;
  sect299 win <=4 ->13 / >=5 ->174 (draft legs gated on
  b24_win_rounds; combat_result dead exits precede the choices).
- Sect81-style non-combat FP shapes: none in B24 (every immunity
  TODO sect carries a real combat block, asserted by call census).
- Evade audit: bookwide evade-word census x5 [44,46,116,130,243]
  is guard/serpent flight narrative only (0 combat evade offers,
  0 cannot-evade sentences; allow_evade=0 on all 36 calls). Sects
  46/116/243 legs are the P4 danger set (held, asserted); sect44
  evade leg ->145 and sect130's narrative leg stay open.

Kai Weapon NAMED triggers only (ruling C; full situational table
in equipmnt.htm stays INERT). Amounts are TOTAL CS bonuses from
the equipmnt Kai Weapon table, coded as the extra over the P3 +5
base via b24_kai_named_delta sect-side (suppressed while forced
unarmed, as a weapon bonus). The generic named-trigger code is a
per-weapon-name conditional block on the single b24_kai_weapon
VAR, extended here to all four weapons B24 sects name:
- Spawnsmite (Axe, total +6 vs reptilian) extra +1 x16 sects
  [4,24,29,52,68,73,84,126,160,161,206,217,277,299,304,317]
  (Vorka sentences name Spawnsmite/Kaistar; River Serpent
  sentences name Illuminatus/Spawnsmite; sect299 names Spawnsmite
  only).
- Kaistar (Sword, total +7 at night) extra +2 x18 sects [24,52,73,
  75,84,92,126,136,154,160,161,182,217,245,264,277,282,304]
  (Vorka x10 as above with 161, shadow/Zorkaan x7 paired with
  Alema, sect245 paired with Illuminatus).
- Alema (Axe, total +7 vs undead) extra +2 x7 sects
  [75,92,136,154,182,264,282] (shadow/Zorkaan "appropriate bonus"
  sentences name Alema/Kaistar; both blocks coded, single VAR
  means only the held weapon matches -- B23 sect103 precedent).
- Illuminatus (Broadsword, total +7 underground) extra +2 x6
  sects [4,29,68,206,245,317] (River Serpent x5 + sect245).
- The other six table weapons (Magnara/Sunstrike/Valiance/
  Ulnarias/Raumas/Firefall) have 0 B24 maintext sect hits
  (asserted fail-loud). Non-named Kai Weapons get the standard
  +5 draft bonus only (delta VAR stays 0 at their combats).

Alether/Seota/Cowana: 0 B24 mentions (censused, asserted). The
clone b24_offer_alether knot stays inert parity with 0 chunk
callers (NO pre-combat offer inserted at B24 combats, unlike
B22/B23); Laumspur post-combat tunnel unchanged (P3-held).

Formal gate audit (B21/B22/B23 P5 method): bookwide source scan
for possess sentences (112 sects) cross-checked against the
post-P4 generated leg graph. P2/P4 coded the rank gates, hub319,
tray/psychic/chalice/phosphor/gold gates and the P4 Bow legs
(incl. sects168/231 Bow legs); exactly 37 further positive legs
across 26 sects were still ungated and are coded here (sects
12/25/30/38/59/83/97/109/127/144/149/152/157/167/168/190/191/198/
209/210/218/231/268/281/344/345, incl. the P4-deferred sects168
Kai-alchemy->131 / Magi-magic->342 and sect231 Kai-alchemy->113
siblings, and the sect198 Dungeon Keys item leg); complements
(do-not-possess / choose-not / yet-to-attain / neither) stay open
and are asserted per knot. All other possess sentences are already
gated at P2/P4, RNT score mods (P2), meal unless-clauses (P2), or
combat-block non-leg effects (this pass's setters). The "If you
wish/decide" navigation census without "possess" was also scanned:
every hit is a free navigation choice, correctly open. Sect174
boat legs ->117/->185 are the source neither/yet-to-attain
complement pair (P2 coded the Assimilance+Superior and
Elementalism positives; boat legs held open, asserted).

Clone sets (stats draft/P1-coded, unchanged here): River Serpent
4/29/68/206/317 (F3 + Illuminatus/Spawnsmite; sect206 ignore-4,
sect4 backlash -1), Vorka 24/52/73/84/126/160/161/217/277/304 +
299 (Spawnsmite/Kaistar; 52/160 win-rounds, 299 Spawnsmite-only +
win-rounds + F1), Zorkaan shadow 92/264/282 (vulnerable +
Alema/Kaistar + Kai-screen +3), Zorkaan supreme 75/136/154/182
(survive-3 vial variants), Guard Dogs 101/265/312 (enemy-ignore-2;
unarmed 101/312 only), Horse-scouts 9/138/185/211 (surprise
ignore-2) + 196 plain.

Inert clone readers held honestly (0 B24 setters, asserted):
timed cs_mod gate (cs_mod_value/from/to setters), psychic_double/
guardian_double/kai_half/ray_only readers, combat_temp 0 callers,
Alether offer (0 calls), Sommerswerd/Skarn readers, Talisman
reader (toggle only via the P3 veteran carryover builder; 0 B24
sect setters).

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B22 P2 norm). Fails loudly (exit 1) if any anchor/census
drifts. TODO at P5: immunity11 + temp-mods7 all consumed -> 0.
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
BOOK24 = HERE.parent
FULL = BOOK24 / "build" / "full"
CHUNKS = book_paths(BOOK24).chunks
RULES = BOOK24 / "rules.ink"

MARKER = "// P5:"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, allow_evade, evade_rounds, draft immune_mb) per sect.
COMBAT_CALLS = {
    4: ("Duadon River Serpent", 39, 28, 0, 0, 0),
    9: ("Eldenoran Horse-scouts", 34, 34, 0, 0, 0),
    24: ("Frenzied Vorka", 40, 38, 0, 0, 0),
    29: ("Duadon River Serpent", 39, 27, 0, 0, 0),
    31: ("Élite Rune Hall Guard", 38, 32, 0, 0, 0),
    52: ("Vorka Rune Defenders", 40, 35, 0, 0, 0),
    53: ("Farmer’s Son", 19, 24, 0, 0, 0),
    68: ("Duadon River Serpent", 40, 32, 0, 0, 0),
    73: ("Armoured Vorka", 48, 46, 0, 0, 0),
    75: ("Zorkaan the Soultaker", 58, 46, 0, 0, 0),
    80: ("Sinistrari Captain (unarmoured)", 48, 30, 0, 0, 0),
    84: ("Frenzied Vorka", 44, 44, 0, 0, 0),
    92: ("Zorkaan the Soultaker", 48, 38, 0, 0, 0),
    101: ("Guard Dog", 25, 18, 0, 0, 0),
    126: ("Frenzied Vorka", 44, 41, 0, 0, 0),
    136: ("Zorkaan the Soultaker", 58, 46, 0, 0, 0),
    138: ("Eldenoran Horse-scouts", 34, 34, 0, 0, 0),
    154: ("Zorkaan the Soultaker", 58, 46, 0, 0, 0),
    160: ("Vorka Rune Defenders", 40, 35, 0, 0, 0),
    161: ("Vorka", 38, 36, 0, 0, 1),
    182: ("Zorkaan the Soultaker", 58, 46, 0, 0, 0),
    185: ("Eldenoran Horse-scouts", 34, 34, 0, 0, 0),
    196: ("Eldenoran Horse-scouts", 38, 36, 0, 0, 0),
    206: ("Duadon River Serpent", 39, 28, 0, 0, 0),
    211: ("Eldenoran Horse-scouts", 34, 34, 0, 0, 0),
    217: ("Frenzied Vorka", 44, 44, 0, 0, 0),
    223: ("Ogron (with Warhammer)", 42, 42, 0, 0, 0),
    245: ("3 Eldenoran Deserters", 37, 32, 0, 0, 0),
    264: ("Zorkaan the Soultaker", 46, 36, 0, 0, 0),
    265: ("Guard Dog", 25, 18, 0, 0, 0),
    277: ("Frenzied Vorka", 40, 38, 0, 0, 0),
    282: ("Zorkaan the Soultaker", 46, 35, 0, 0, 0),
    299: ("Vorka (wounded)", 36, 34, 0, 0, 1),
    304: ("Frenzied Vorka", 46, 46, 0, 0, 0),
    312: ("Guard Dog", 25, 18, 0, 0, 0),
    317: ("Duadon River Serpent", 39, 28, 0, 0, 0),
}

F1 = [161, 299]                                  # Mindblast-only (but not Kai-surge)
F2 = [136]                                       # all-but-Kai-surge (Blue Vial)
F3 = [4, 29, 68, 75, 154, 182, 206, 317]         # immune-to-all-forms
SHADOW = [92, 264, 282]                          # vulnerable-to-all-forms (no setter)
ZORKAAN_SURVIVE3 = [75, 136, 154, 182]
SURPRISE_IGNORE2 = [9, 138, 185, 211]            # player losses ignored rounds 1-2
GUARD_DOGS = [101, 265, 312]                     # enemy losses ignored rounds 1-2
FORCE_UNARMED = [101, 312]                       # sect265 has NO unarmed sentence
SPAWNSMITE = [4, 24, 29, 52, 68, 73, 84, 126, 160, 161, 206, 217, 277, 299, 304, 317]  # delta +1
KAISTAR = [24, 52, 73, 75, 84, 92, 126, 136, 154, 160, 161, 182, 217, 245, 264, 277, 282, 304]  # delta +2
ALEMA = [75, 92, 136, 154, 182, 264, 282]       # delta +2
ILLUMINATUS = [4, 29, 68, 206, 245, 317]        # delta +2
KAISCREEN_PLUS3 = [92, 182, 264, 282]
KAISCREEN_MINUS3 = [75, 136]
TODO_TEMP = [75, 92, 136, 154, 182, 264, 282]
TODO_IMMUNE = [4, 29, 68, 75, 136, 154, 161, 182, 206, 299, 317]
WINROUNDS = {52: 5, 160: 5, 299: 4}             # win <= thr -> fast dest else slow dest
WIN_FAST = {52: 187, 160: 187, 299: 13}
WIN_SLOW = {52: 35, 160: 35, 299: 174}

SPAWNSMITE_BLOCK = ('{ b24_kai_weapon == "Spawnsmite":\n'
                    '    ~ b24_kai_named_delta = 1\n'
                    '}\n')
KAISTAR_BLOCK = ('{ b24_kai_weapon == "Kaistar":\n'
                 '    ~ b24_kai_named_delta = 2\n'
                 '}\n')
ALEMA_BLOCK = ('{ b24_kai_weapon == "Alema":\n'
               '    ~ b24_kai_named_delta = 2\n'
               '}\n')
ILLUMINATUS_BLOCK = ('{ b24_kai_weapon == "Illuminatus":\n'
                     '    ~ b24_kai_named_delta = 2\n'
                     '}\n')
KAISCREEN_PLUS3_BLOCK = ('{ b24_has_gm(KaiScreen) == 1:\n'
                         '    ~ b24_combat_cs_mod = 3\n'
                         '}\n')
KAISCREEN_MINUS3_BLOCK = ('{ b24_has_gm(KaiScreen) == 0:\n'
                          '    ~ b24_combat_cs_mod = -3\n'
                          '}\n')


def _vial_erase_block(sid, var, short):
    tmp = "er%d" % sid
    return ("~ temp %s = %s\n" % (tmp, var)
            + "~ %s = 0\n" % var
            + "{ %s == 1:\n" % tmp
            + '    {""}**Used up the %s.**\n' % short
            + "}\n")


# Sect-side setters inserted immediately before the combat call.
SETTERS = {}
for _sid in F3:
    SETTERS[_sid] = ["~ b24_kai_immune = 1"]
SETTERS[136] = ["~ b24_allbutkai_immune = 1"]
for _sid in ZORKAAN_SURVIVE3:
    SETTERS.setdefault(_sid, []).append("~ b24_survive_rounds = 3")
SETTERS[80] = ["~ b24_survive_rounds = 1"]
for _sid in SURPRISE_IGNORE2:
    SETTERS.setdefault(_sid, []).append("~ b24_ignore_rounds = 2")
SETTERS.setdefault(206, []).append("~ b24_ignore_rounds = 4")
for _sid in GUARD_DOGS:
    SETTERS.setdefault(_sid, []).append("~ b24_ignore_eloss_rounds = 2")
for _sid in FORCE_UNARMED:
    SETTERS.setdefault(_sid, []).append("~ b24_force_unarmed = 1")
SETTERS[53] = ["~ b24_eloss_half = 1"]
for _sid in KAISCREEN_PLUS3:
    SETTERS.setdefault(_sid, []).append(KAISCREEN_PLUS3_BLOCK.rstrip("\n"))
for _sid in KAISCREEN_MINUS3:
    SETTERS.setdefault(_sid, []).append(KAISCREEN_MINUS3_BLOCK.rstrip("\n"))
SETTERS.setdefault(154, []).append("~ b24_combat_cs_mod = -7")
for _sid in SPAWNSMITE:
    SETTERS.setdefault(_sid, []).append(SPAWNSMITE_BLOCK.rstrip("\n"))
for _sid in KAISTAR:
    SETTERS.setdefault(_sid, []).append(KAISTAR_BLOCK.rstrip("\n"))
for _sid in ALEMA:
    SETTERS.setdefault(_sid, []).append(ALEMA_BLOCK.rstrip("\n"))
for _sid in ILLUMINATUS:
    SETTERS.setdefault(_sid, []).append(ILLUMINATUS_BLOCK.rstrip("\n"))

# Pre-combat entry blocks inserted before the setters at the call line:
# sect4 Kai-surge backlash -1 (prose lose-1 sentence), vial consumption
# erases at the three vial dests (prose retrieve/stopper sentences).
HEAD_EXTRA = {
    4: ("// P5: Kai-surge backlash -1 END coded below (prose lose-1 sentence before the combat header; F3 immunity at the call is the narrated cause)\n"
        "~ lw_end = lw_end - 1\n"
        "~ check_death()\n"
        "{lw_dead:\n"
        "    -> game_over\n"
        "}\n"
        "{lw_dead == 0:\n"
        '    {""}**Lost 1 ENDURANCE. (END: {lw_end})**\n'
        "}\n"),
    182: ("// P5: Red Vial consumed at this dest (prose retrieve/stopper sentence; hub175 gate held)\n"
          + _vial_erase_block(182, "b24_has_red_vial", "Red Vial")),
    136: ("// P5: Blue Vial consumed at this dest (prose retrieve/stopper sentence; hub175 gate held)\n"
          + _vial_erase_block(136, "b24_has_blue_vial", "Blue Vial")),
    154: ("// P5: Yellow Vial consumed at this dest (prose retrieve/stopper sentence; hub175 gate held)\n"
          + _vial_erase_block(154, "b24_has_yellow_vial", "Yellow Vial")),
}

# Sect80 loss-comparison legs (exact draft lines).
SECT80_GATES = [
    ("+ [Inflict a higher or equal ENDURANCE points loss.] **Inflict a higher or equal ENDURANCE points loss.** -> sect64\n",
     "+ {b24_last_eloss >= b24_last_lloss} [Inflict a higher or equal ENDURANCE points loss.] **Inflict a higher or equal ENDURANCE points loss.** -> sect64\n"),
    ("+ [Suffer a higher ENDURANCE points loss than your enemy in this single round of combat.] **Suffer a higher ENDURANCE points loss than your enemy in this single round of combat.** -> sect111\n",
     "+ {b24_last_lloss > b24_last_eloss} [Suffer a higher ENDURANCE points loss than your enemy in this single round of combat.] **Suffer a higher ENDURANCE points loss than your enemy in this single round of combat.** -> sect111\n"),
]

WIN_LABELS = {
    52: ("Win this combat in five rounds or less.", "Win this fight in six rounds or longer."),
    160: ("Win this combat in five rounds or less.", "Win this fight in six rounds or longer."),
    299: ("Win this combat in four rounds or less.", "Win this combat in five rounds or more."),
}


def _winround_lines(sid):
    thr = WINROUNDS[sid]
    fast, slow = WIN_LABELS[sid]
    fast_old = "+ [%s] **%s** -> sect%d\n" % (fast, fast, WIN_FAST[sid])
    fast_new = "+ {b24_win_rounds <= %d} [%s] **%s** -> sect%d\n" % (thr, fast, fast, WIN_FAST[sid])
    slow_old = "+ [%s] **%s** -> sect%d\n" % (slow, slow, WIN_SLOW[sid])
    slow_new = "+ {b24_win_rounds >= %d} [%s] **%s** -> sect%d\n" % (thr + 1, slow, slow, WIN_SLOW[sid])
    return [(fast_old, fast_new), (slow_old, slow_new)]


# ---------------------------------------------------------------- gates
def _gm(disc):
    return "b24_has_gm(%s) == 1" % disc


KA = _gm("KaiAlchemy")
MM = _gm("MagiMagic")
BARD = _gm("Bardsmanship")
ELEM = _gm("Elementalism")
GN = _gm("GrandNexus")
AM = _gm("AnimalMastery")
ASSIM = _gm("Assimilance")
TELEG = _gm("Telegnosis")
KAISURGE = _gm("KaiSurge")
KAISCREEN = _gm("KaiScreen")
HERB = "b24_has_herbmastery == 1"
KEYS = "b24_has_dungeon_keys == 1"

# Positive legs newly gated at P5 (the only genuine misses in the
# 112-sect possess census; all other positive legs were P2/P4-coded):
# (sid, exact old line, gate expr, new label or None to keep label).
LEGS = [
    (12, "+ [The Discipline of Animal Mastery.] **The Discipline of Animal Mastery.** -> sect146", AM, None),
    (25, "+ [Use it.] **Use it.** -> sect74", BARD, "Use Bardsmanship."),
    (25, "+ [Use it (2).] **Use it (2).** -> sect179", KA, "Use Kai-alchemy."),
    (30, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect331", KA, None),
    (38, "+ [Grand Nexus.] **Grand Nexus.** -> sect337", GN, None),
    (59, "+ [Animal Mastery.] **Animal Mastery.** -> sect259", AM, None),
    (83, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect219", KA, None),
    (97, "+ [Telegnosis.] **Telegnosis.** -> sect2", TELEG, None),
    (109, "+ [Use it.] **Use it.** -> sect54", KA, "Use Kai-alchemy."),
    (109, "+ [Use it (2).] **Use it (2).** -> sect165", BARD, "Use Bardsmanship."),
    (127, "+ [Use it.] **Use it.** -> sect347", ELEM, "Use Elementalism."),
    (127, "+ [Use it (2).] **Use it (2).** -> sect279", GN, "Use Grand Nexus."),
    (127, "+ [Use it (3).] **Use it (3).** -> sect151", MM, "Use Magi-magic."),
    (144, "+ [Use it.] **Use it.** -> sect269", ELEM, "Use Elementalism."),
    (144, "+ [Use it (2).] **Use it (2).** -> sect176", GN, "Use Grand Nexus."),
    (144, "+ [Use it (3).] **Use it (3).** -> sect48", MM, "Use Magi-magic."),
    (149, "+ [Assimilance.] **Assimilance.** -> sect194", ASSIM, None),
    (152, "+ [Animal Mastery.] **Animal Mastery.** -> sect311", AM, None),
    (157, "+ [Use it.] **Use it.** -> sect282", KA, "Use Kai-alchemy."),
    (157, "+ [Use it (2).] **Use it (2).** -> sect264", MM, "Use Magi-magic."),
    (167, "+ [Use it.] **Use it.** -> sect33", ELEM, "Use Elementalism."),
    (167, "+ [Use it (2).] **Use it (2).** -> sect332", KA, "Use Kai-alchemy."),
    (168, "+ [Use it (2).] **Use it (2).** -> sect131", KA, "Use Kai-alchemy."),
    (168, "+ [Use it (3).] **Use it (3).** -> sect342", MM, "Use Magi-magic."),
    (190, "+ [Use it.] **Use it.** -> sect84", KA, "Use Kai-alchemy."),
    (190, "+ [Use it (2).] **Use it (2).** -> sect217", MM, "Use Magi-magic."),
    (191, "+ [The Grand Master Discipline of Kai-screen.] **The Grand Master Discipline of Kai-screen.** -> sect150", KAISCREEN, None),
    (198, "+ [Dungeon Keys.] **Dungeon Keys.** -> sect208", KEYS, None),
    (209, "+ [Kai-screen.] **Kai-screen.** -> sect289", KAISCREEN, None),
    (210, "+ [Animal Mastery.] **Animal Mastery.** -> sect233", AM, None),
    (218, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect331", KA, None),
    (231, "+ [Use it (2).] **Use it (2).** -> sect113", KA, "Use Kai-alchemy."),
    (268, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect336", KA, None),
    (281, "+ [Elementalism.] **Elementalism.** -> sect28", ELEM, None),
    (281, "+ [Kai-surge.] **Kai-surge.** -> sect125", KAISURGE, None),
    (344, "+ [Herbmastery.] **Herbmastery.** -> sect225", HERB, None),
    (345, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect36", KA, None),
]

# Sect175 hub comment (P2 comment consumption; no behaviour change).
HUB175_OLD = "// P2: vial possession gates coded below (Red ->182 / Blue ->136 / Yellow ->154 gated at origin; none-or-decline ->75 kept open; vial consumption and combat effects are P5)\n"
HUB175_NEW = "// P5: vial gates held as P2-coded; consumption erases at dests sects182/136/154 and variant combat effects are coded at those dests (decline leg ->75 keeps any vial)\n"

POSSESS_CENSUS = [1, 3, 4, 5, 10, 12, 16, 23, 25, 29, 30, 35, 37, 38, 40, 43, 44, 55, 58, 59,
                  65, 68, 70, 75, 78, 82, 83, 85, 91, 92, 94, 95, 97, 99, 104, 105, 107, 109,
                  119, 120, 121, 127, 129, 133, 135, 136, 140, 141, 144, 145, 149, 152, 153,
                  157, 159, 163, 166, 167, 168, 174, 175, 178, 182, 188, 189, 190, 191, 197,
                  198, 204, 206, 209, 210, 213, 214, 216, 218, 220, 221, 227, 228, 231, 235,
                  245, 252, 255, 256, 258, 263, 264, 266, 268, 270, 275, 278, 280, 281, 282,
                  294, 302, 306, 317, 319, 320, 324, 333, 339, 340, 343, 344, 345, 349]


def _call_line(name, cs, end, allow, evade, immune):
    return '-> combat("%s", %d, %d, %d, %d, %d) ->' % (name, cs, end, allow, evade, immune)


def _special_notes(sid):
    notes = []
    if sid in F1:
        notes.append("// P5: Mindblast-only immunity (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n")
    if sid in F3:
        notes.append("// P5: immune to all forms of psychic attack (kai_immune setter below + immune_mb 0->1 at call)\n")
    if sid == 136:
        notes.append("// P5: all forms except Kai-surge blocked (allbutkai setter below + immune_mb 0->1 at call; Blue Vial boosts attacks to full Kai-surge effect)\n")
    if sid in SHADOW:
        notes.append("// P5: temporarily vulnerable to all forms of psychic attack (no setter: immune_mb stays 0, every psychic form open)\n")
    if sid in KAISCREEN_PLUS3:
        notes.append("// P5: Kai-screen possessed +3 CS whole combat (conditional b24_combat_cs_mod setter block below)\n")
    if sid in KAISCREEN_MINUS3:
        notes.append("// P5: Kai-screen absent -3 CS whole combat (conditional b24_combat_cs_mod setter block below)\n")
    if sid == 154:
        notes.append("// P5: Yellow Vial removed all psychic powers -7 CS whole combat (b24_combat_cs_mod=-7 setter below)\n")
    if sid in ZORKAAN_SURVIVE3:
        notes.append("// P5: survive-3-rounds shape (survive_rounds=3 setter below; caller ->209 routes win and survived alike)\n")
    if sid == 80:
        notes.append("// P5: single-round shape (survive_rounds=1 setter below; legs below gated on b24_last_lloss/b24_last_eloss recorded in round 1)\n")
    if sid in WINROUNDS:
        notes.append("// P5: win-rounds threshold routing (legs below gated on b24_win_rounds <=%d ->%d / >=%d ->%d)\n"
                     % (WINROUNDS[sid], WIN_FAST[sid], WINROUNDS[sid] + 1, WIN_SLOW[sid]))
    if sid in SURPRISE_IGNORE2:
        notes.append("// P5: surprise player-loss ignore rounds 1-2 (b24_ignore_rounds=2 setter below)\n")
    if sid == 206:
        notes.append("// P5: netted-head player-loss ignore rounds 1-4 (b24_ignore_rounds=4 setter below)\n")
    if sid in GUARD_DOGS:
        notes.append("// P5: suddenness enemy-loss ignore rounds 1-2 (b24_ignore_eloss_rounds=2 setter below)\n")
    if sid in FORCE_UNARMED:
        notes.append("// P5: whole-fight unarmed (b24_force_unarmed=1 setter below; ignore all weapon bonuses)\n")
    if sid == 53:
        notes.append("// P5: halved enemy losses (b24_eloss_half=1 setter below; P2 -2 ankle block preserved above)\n")
    if sid in SPAWNSMITE:
        notes.append("// P5: Spawnsmite named trigger set below (equipmnt total +6 vs reptilian, extra +1 over base)\n")
    if sid in KAISTAR and sid not in ALEMA and sid != 245:
        notes.append("// P5: Kaistar named trigger set below (equipmnt total +7 at night, extra +2 over base)\n")
    if sid in ALEMA:
        notes.append("// P5: Alema/Kaistar named triggers set below (totals +7/+7, extras +2/+2 over base; held weapon matches only)\n")
    if sid == 245:
        notes.append("// P5: Illuminatus/Kaistar named triggers set below (totals +7/+7, extras +2/+2 over base; held weapon matches only)\n")
    elif sid in ILLUMINATUS:
        notes.append("// P5: Illuminatus named trigger set below (equipmnt total +7 underground, extra +2 over base)\n")
    return notes


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        if sid in TODO_TEMP:
            if sid in KAISCREEN_PLUS3:
                note = "// P5: temp-mods consumed -- Kai-screen +3 conditional coded below (b24_combat_cs_mod setter block)\n"
            elif sid in KAISCREEN_MINUS3:
                note = "// P5: temp-mods consumed -- Kai-screen-absent -3 CS conditional coded below (b24_combat_cs_mod setter block)\n"
            else:
                note = "// P5: temp-mods consumed -- Yellow-Vial powers-removed -7 CS coded below (b24_combat_cs_mod=-7 setter)\n"
            add(sid, ("str", "// TODO(temp-mods)\n", note))
        if sid in TODO_IMMUNE:
            if sid in F1:
                note = "// P5: immunity consumed -- Mindblast-only family (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n"
            elif sid == 136:
                note = "// P5: immunity consumed -- all-but-Kai-surge family (allbutkai setter below + immune_mb 0->1 at call; Blue-Vial sentence makes Kai-surge full effect)\n"
            elif sid in (75, 154):
                note = "// P5: immunity consumed -- immune-to-your-level Zorkaan baseline (kai_immune setter below + immune_mb 0->1 at call; sect136 contrast proves baseline blocks Kai-surge)\n"
            else:
                note = "// P5: immunity consumed -- immune-to-all-forms family (kai_immune setter below + immune_mb 0->1 at call)\n"
            add(sid, ("str", "// TODO(immunity)\n", note))
        if sid not in SETTERS and sid not in HEAD_EXTRA:
            continue
        immune_new = 1 if (sid in F2 or sid in F3) else immune
        head = ""
        for note in _special_notes(sid):
            head += note
        head += HEAD_EXTRA.get(sid, "")
        for setter in SETTERS.get(sid, []):
            head += setter + "\n"
        old_call = _call_line(name, cs, end, allow, evade, immune)
        new_call = _call_line(name, cs, end, allow, evade, immune_new)
        add(sid, ("str", old_call, head + new_call))

    # Sect80 loss-comparison gates (first gated line carries the note).
    for idx, (old, new) in enumerate(SECT80_GATES):
        if idx == 0:
            new = "// P5: sect80 single-round loss-comparison gates (round-1 CRT losses recorded by the combat clones; equal inflicted-or-suffered goes to 64 per source wording)\n" + new
        add(80, ("str", old, new))

    # Win-rounds gates.
    for sid in sorted(WINROUNDS):
        for old, new in _winround_lines(sid):
            add(sid, ("str", old, new))

    # Sect175 hub comment consumption (no behaviour change).
    add(175, ("str", HUB175_OLD, HUB175_NEW))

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

# R1 label sweep (B22/B23 R1_RENAMES mechanism): unnamed gated legs
# (`Use it.` x23) renamed to name their gate; bare/generic/yet-to-
# attain/choose-not complements (x56 incl. garbled sect35 fragment)
# renamed to honest open forms (gates unchanged, complements stay
# open); price labels sects65/159 given their 10GC amount; sect56/
# 113 aim-knot terminator labels clarified (inherited sect231
# gates unchanged). Applied by apply_r1_renames.
R1_RENAMES = [
    (40, 'Use it.', 'Use Potion of Gallowbrush.'),
    (40, 'Use it (2).', 'Use Graveweed Concentrate.'),
    (40, 'Use it (3).', 'Use Potion of Mokradon.'),
    (40, 'Use it (4).', 'Use Potion of Volzoc.'),
    (40, 'Use it (5).', 'Use Ghilev.'),
    (280, 'Use it.', 'Use Potion of Gallowbrush.'),
    (280, 'Use it (2).', 'Use Graveweed Concentrate.'),
    (280, 'Use it (3).', 'Use Potion of Mokradon.'),
    (280, 'Use it (4).', 'Use Potion of Volzoc.'),
    (280, 'Use it (5).', 'Use Ghilev.'),
    (175, 'Use it.', 'Use Red Vial.'),
    (175, 'Use it (2).', 'Use Blue Vial.'),
    (175, 'Use it (3).', 'Use Yellow Vial.'),
    (214, 'Use it.', 'Use Kai-alchemy.'),
    (214, 'Use it (2).', 'Use Magi-magic.'),
    (214, 'Use it (3).', 'Use Kai-surge.'),
    (214, 'Use it (4).', 'Use Animal Mastery or the Eye of Lhaz.'),
    (23, 'Use it.', 'Use Kai-alchemy.'),
    (141, 'Use it.', 'Use Kai-alchemy.'),
    (35, 'Use it.', 'Use Kai-alchemy.'),
    (163, 'Use it.', 'Use Kai-alchemy.'),
    (163, 'Use it (2).', 'Use Magi-magic.'),
    (174, 'Use it.', 'Use Elementalism.'),
    (65, 'Pay the guard.', 'Pay the guard 10 Gold Crowns.'),
    (159, 'Pay the guard.', 'Pay the guard 10 Gold Crowns.'),
    (56, 'Target the rune that is embedded.', 'Fire your arrow at the embedded rune.'),
    (113, 'Target the rune that is embedded.', 'Launch your spell at the embedded rune.'),
    (30, 'Do not.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (83, 'Do not.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (120, 'Do not.', 'Do not possess Astrology or choose not to use it.'),
    (133, 'Do not.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (218, 'Do not.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (12, 'Do not possess this skill.', 'Do not possess Animal Mastery or choose not to use it.'),
    (38, 'Do not possess this Discipline.', 'Do not possess Grand Nexus or choose not to use it.'),
    (59, 'Do not possess this Discipline.', 'Do not possess Animal Mastery or choose not to use it.'),
    (97, 'Do not possess this Grand Master Discipline.', 'Do not possess Telegnosis or choose not to use it.'),
    (149, 'Do not possess this Discipline.', 'Do not possess Assimilance or choose not to use it.'),
    (152, 'Do not possess this Discipline.', 'Do not possess Animal Mastery or choose not to use it.'),
    (191, 'Do not possess this skill.', 'Do not possess Kai-screen or choose not to use it.'),
    (198, 'Do not possess this Special Item.', 'Do not possess the Dungeon Keys or decline to use them.'),
    (209, 'Do not possess this Discipline.', 'Do not possess Kai-screen or choose not to use it.'),
    (210, 'Do not possess this Discipline.', 'Do not possess Animal Mastery or choose not to use it.'),
    (263, 'Do not possess this Backpack Item.', 'Do not possess the Tekaro Chalice or decline to hand it over.'),
    (268, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (270, 'Do not possess this Backpack Item.', 'Do not possess the Tekaro Chalice or decline to hand it over.'),
    (319, 'Do not possess this Discipline.', 'Do not possess Grand Nexus or choose not to use it.'),
    (324, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (340, 'Do not possess this Backpack Item.', 'Do not possess a Phosphor Bomb or decline to use it.'),
    (344, 'Do not possess this Discipline.', 'Do not possess Herbmastery or choose not to use it.'),
    (345, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (5, 'Yet to attain this level of Kai Mastery, you leave the old mine shaft and continue.', 'Do not possess Deliverance at Defender rank, or decline it.'),
    (23, 'Yet to attain the required level of Kai Mastery.', 'No Bardsmanship at Defender rank and no Kai-alchemy, or decline both.'),
    (141, 'Yet to attain the required level of Kai Mastery.', 'No Bardsmanship at Defender rank and no Kai-alchemy, or decline both.'),
    (70, 'Yet to attain this level of Kai Mastery.', 'No Animal Mastery at Superior rank or higher, or decline it.'),
    (82, 'Yet to attain this level of Kai Mastery.', 'No Elementalism at Defender rank, or decline it.'),
    (58, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (85, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (91, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (129, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (166, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (204, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (213, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (278, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Sentinel rank or higher, or decline it.'),
    (25, 'Choose not to use them.', 'Do not possess Bardsmanship or Kai-alchemy, or choose not to use them.'),
    (40, 'Should choose not to use any of them.', 'Do not possess any of these items, or choose not to use them.'),
    (55, 'Choose not to use it.', 'Have no Bow shot ready, or choose not to fire it.'),
    (109, 'Choose not to use them.', 'Do not possess Bardsmanship or Kai-alchemy, or choose not to use them.'),
    (127, 'Choose not to use any of them.', 'Do not possess Elementalism, Grand Nexus or Magi-magic, or decline all.'),
    (144, 'Choose not to use any of them.', 'Do not possess Elementalism, Grand Nexus or Magi-magic, or decline all.'),
    (157, 'Choose not to use them.', 'Do not possess Kai-alchemy or Magi-magic, or choose not to use them.'),
    (163, 'Choose not to use them.', 'Do not possess Kai-alchemy or Magi-magic, or choose not to use them.'),
    (167, 'Choose not to use them.', 'Do not possess Elementalism or Kai-alchemy, or choose not to use them.'),
    (168, 'Decide not to use any of them.', 'Do not possess Kai-alchemy or Magi-magic and fire no Bow, or decline all.'),
    (175, 'Should decide not to make use of them.', 'Do not possess any vial, or choose not to use them.'),
    (190, 'Choose not to use them.', 'Do not possess Kai-alchemy or Magi-magic, or choose not to use them.'),
    (214, 'Choose not to use any of them.', 'Do not possess Kai-alchemy, Magi-magic, Kai-surge or Animal Mastery, or decline all.'),
    (280, 'Should choose not to use any of them.', 'Do not possess any of these items, or choose not to use them.'),
    (281, 'Choose not to use them.', 'Do not possess Elementalism or Kai-surge, or choose not to use them.'),
    (231, 'Use neither.', 'Use neither your Bow nor Kai-alchemy.'),
    (71, 'Leave them.', 'Leave the Mace and Small Shovel.'),
    (323, 'Leave them.', 'Leave the Mace and Small Shovel.'),
    (292, 'Keep none of them.', 'Keep none of the vault items.'),
    (35, 'Nor a Bow, or if you have yet to attain the required level of Kai Mastery, or.', 'No Kai-alchemy, Elementalism at Defender rank or Bow shot; decline all.'),
]


def source_dir():
    """Materials subdir holding sect*.htm (B22 P4 pattern)."""
    cfg = json.loads((BOOK24 / "book.json").read_text(encoding="utf-8"))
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



def apply_r1_renames(errors):
    """R1 label sweep: per-knot fragment renames over chunk files.

    Idempotent: a knot already carrying the new fragment (and not the
    old) is skipped on standalone reruns; any other state fails loud.
    """
    by_sid = {}
    for sid, old, new in R1_RENAMES:
        if len(new) > 85:
            errors.append("sect%d R1 rename new label >85 chars: %r" % (sid, new))
        by_sid.setdefault(sid, []).append((old, new))
    for fname in CHUNKS:
        path = FULL / fname
        text = read_text(path)
        _head, spans = split_knots(text)
        segs = {}
        for sid, s, e in spans:
            if sid not in by_sid:
                continue
            seg = text[s:e]
            for old, new in by_sid[sid]:
                frag_old = "[%s] **%s**" % (old, old)
                frag_new = "[%s] **%s**" % (new, new)
                co, cn = seg.count(frag_old), seg.count(frag_new)
                if co == 1 and cn == 0:
                    seg = seg.replace(frag_old, frag_new)
                elif co == 0 and cn == 1:
                    pass
                else:
                    errors.append("sect%d R1 rename %r want old x1/new x0 or old x0/new x1, got old x%d new x%d" % (sid, old, co, cn))
            segs[sid] = seg
        if segs:
            out, last = [], 0
            for sid, s, e in spans:
                out.append(text[last:s])
                out.append(segs.get(sid, text[s:e]))
                last = e
            out.append(text[last:])
            new_text = "".join(out)
            if new_text != text:
                path.write_text(new_text, encoding="utf-8")


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 24 first (then enrich_p1..p4)")
    if res is None:
        return 1
    patched, skipped = res
    apply_r1_renames(errors)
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
    err(rules.count("=== b24_offer_alether ===") == 1,
        "rules.ink b24_offer_alether knot want x1 (inert parity, 0 B24 calls)")
    for var in ("b24_cs_mod_value", "b24_cs_mod_from_round", "b24_cs_mod_to_round",
                "b24_last_lloss", "b24_last_eloss", "b24_kai_named_delta",
                "b24_combat_cs_mod", "b24_survive_rounds", "b24_eloss_half",
                "b24_ignore_eloss_rounds"):
        err(rules.count("VAR %s = 0" % var) == 1,
            "rules.ink VAR %s want x1" % var)
    for var in ("b24_cs_mod_value", "b24_cs_mod_from_round", "b24_cs_mod_to_round",
                "b24_kai_named_delta", "b24_survive_rounds", "b24_eloss_half",
                "b24_ignore_eloss_rounds"):
        err(rules.count("~ %s = 0" % var) == 3,
            "rules.ink ~ %s = 0 clears want x3 (clear_combat_flags/reset_gear/wiz_reset), got %d"
            % (var, rules.count("~ %s = 0" % var)))
    for var in ("b24_last_lloss", "b24_last_eloss"):
        err(rules.count("~ %s = 0" % var) == 8,
            "rules.ink ~ %s = 0 clears want x8 (3 clone entries + 3 clone dead-entries + reset_gear/wiz_reset; NOT clear_combat_flags -- sect80 reads after return), got %d"
            % (var, rules.count("~ %s = 0" % var)))
    err(rules.count("~ b24_combat_cs_mod = 0") == 6,
        "rules.ink ~ b24_combat_cs_mod = 0 want x6 (3 clears + 3 clone timed gates), got %d"
        % rules.count("~ b24_combat_cs_mod = 0"))
    err(rules.count("{ b24_cs_mod_from_round > 0:") == 3,
        "rules.ink timed-gate clone tests want x3, got %d" % rules.count("{ b24_cs_mod_from_round > 0:"))
    err(rules.count("~ b24_last_lloss = lloss + kai_loss + psi_loss") == 3
        and rules.count("~ b24_last_eloss = eloss") == 3,
        "rules.ink last-loss clone records want x3/x3")
    err(rules.count('combat_result = "survived"') == 3,
        "rules.ink survived exits want x3 (combat/combat_temp/combat_threshold clones)")
    err(rules.count("{ b24_survive_rounds > 0 and round >= b24_survive_rounds and lw_dead == 0:") == 3,
        "rules.ink survive_rounds clone tests want x3")
    err(rules.count("{ b24_eloss_half == 1 and eloss < 999 and eloss > 0:") == 3,
        "rules.ink eloss_half clone readers want x3 (sect53)")
    err(rules.count("{ b24_ignore_eloss_rounds > 0 and round <= b24_ignore_eloss_rounds:") == 3,
        "rules.ink ignore_eloss_rounds clone readers want x3 (Guard Dogs)")
    err(rules.count("b24_allbutkai_immune == 1") == 1 and rules.count("b24_allbutkai_immune == 0") == 2,
        "rules.ink allbutkai readers want x1 ==1 (psi_active) + x2 ==0 (bonus branches); B24 F2 caller is sect136 only")
    err(rules.count("b24_alether_active == 1") == 2,
        "rules.ink alether_active readers want x2 (effective_cs + offer guard; inert parity)")
    err(rules.count("{ b24_kai_named_delta != 0 and b24_force_unarmed == 0 and b24_gear_confiscated == 0:") == 1,
        "rules.ink kai_named_delta effective_cs reader want x1")
    err(rules.count("{ b24_combat_cs_mod != 0:") == 1,
        "rules.ink combat_cs_mod effective_cs reader want x1")
    err(rules.count("[Use Kai-ray.]") == 3,
        "rules.ink Kai-ray choices want x3 clone parity (unreachable at quotas 5/6/7/8)")
    err(rules.count("{ b24_rank_level >= 15:") == 1,
        "rules.ink sun_prince >=15 helper want x1 (rank inert audit)")
    clr = rules[rules.find("=== function b24_clear_combat_flags() ==="):]
    clr = clr[:clr.find("~ return 1")]
    for var in ("b24_kai_immune", "b24_allbutkai_immune", "b24_alether_active",
                "b24_kai_named_delta", "b24_combat_cs_mod", "b24_survive_rounds",
                "b24_cs_mod_value", "b24_cs_mod_from_round", "b24_cs_mod_to_round",
                "b24_eloss_half", "b24_ignore_eloss_rounds"):
        err(("~ %s = 0" % var) in clr,
            "rules.ink clear_combat_flags missing ~ %s = 0" % var)
    err("~ b24_last_lloss = 0" not in clr and "~ b24_last_eloss = 0" not in clr,
        "rules.ink clear_combat_flags must NOT clear last-loss (sect80 reads after return)")
    # Confiscation guards held inert (B23 clone counts; B24 has no
    # confiscation mechanic, 0 setters asserted in chunks below).
    laum = rules[rules.find("=== b24_offer_laumspur ==="):rules.find("=== b24_offer_alether ===")]
    err(laum.count("b24_gear_confiscated == 1") == 2,
        "rules.ink laumspur tunnel confiscation entry+loop guards want x2, got %d"
        % laum.count("b24_gear_confiscated == 1"))
    ale = rules[rules.find("=== b24_offer_alether ==="):]
    ale = ale[:ale.find("=== combat_temp")]
    err(ale.count("b24_gear_confiscated == 1") == 1,
        "rules.ink Alether offer confiscation entry guard want x1, got %d"
        % ale.count("b24_gear_confiscated == 1"))
    err(rules.count("-> b24_offer_laumspur ->") == 2,
        "rules.ink laumspur win-exit offers want x2 (plain + temp, threshold untunnelled)")
    # Inert-parity census: no B24 setters for clone-only shapes.
    for var in ("b24_psychic_double", "b24_guardian_double", "b24_ray_only",
                "b24_kai_half"):
        err(("~ %s = 1" % var) not in all_chunks and ("~ %s = 1" % var) not in rules,
            "inert-parity setter ~ %s = 1 must have 0 sites" % var)
    err("~ b24_allbutkai_immune = 1" not in rules,
        "rules.ink allbutkai setters want 0 (sect-side only, sect136)")
    err("~ b24_has_talisman_defiance = 1" not in all_chunks,
        "chunk Talisman setters want 0 (B24 source has no Talisman sentence)")
    err("Sommerswerd" not in all_chunks,
        "chunks Sommerswerd hits want 0 (series reset)")
    err("has_sommerswerd() == 1" in rules,
        "rules Sommerswerd inert readers missing (parity census)")
    err("~ b24_gear_confiscated = 1" not in all_chunks and "~ b24_all_confiscated = 1" not in all_chunks,
        "chunk confiscation setters want 0 (B24 has no confiscation asterisk)")

    # ---- chunk audits: setters / calls / shapes ---------------------
    err(all_chunks.count("-> b24_offer_alether ->") == 0,
        "chunks b24_offer_alether calls want x0 (B24 Alether census 0; offer knot inert parity), got %d"
        % all_chunks.count("-> b24_offer_alether ->"))

    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    err(setter_sids("~ b24_kai_immune = 1") == F3,
        "kai_immune setters want %s, got %s" % (F3, setter_sids("~ b24_kai_immune = 1")))
    err(setter_sids("~ b24_allbutkai_immune = 1") == F2,
        "allbutkai setters want %s, got %s" % (F2, setter_sids("~ b24_allbutkai_immune = 1")))
    err(setter_sids("~ b24_survive_rounds = 1") == [80],
        "survive_rounds=1 setters want [80], got %s" % setter_sids("~ b24_survive_rounds = 1"))
    err(setter_sids("~ b24_survive_rounds = 3") == ZORKAAN_SURVIVE3,
        "survive_rounds=3 setters want %s, got %s" % (ZORKAAN_SURVIVE3, setter_sids("~ b24_survive_rounds = 3")))
    err(setter_sids("~ b24_ignore_rounds = 2") == SURPRISE_IGNORE2,
        "ignore_rounds=2 setters want %s, got %s" % (SURPRISE_IGNORE2, setter_sids("~ b24_ignore_rounds = 2")))
    err(setter_sids("~ b24_ignore_rounds = 4") == [206],
        "ignore_rounds=4 setters want [206], got %s" % setter_sids("~ b24_ignore_rounds = 4"))
    err(setter_sids("~ b24_ignore_eloss_rounds = 2") == GUARD_DOGS,
        "ignore_eloss_rounds=2 setters want %s, got %s" % (GUARD_DOGS, setter_sids("~ b24_ignore_eloss_rounds = 2")))
    err(setter_sids("~ b24_force_unarmed = 1") == FORCE_UNARMED,
        "force_unarmed setters want %s (sect265 unarmed-less), got %s"
        % (FORCE_UNARMED, setter_sids("~ b24_force_unarmed = 1")))
    err(setter_sids("~ b24_unarmed_rounds = 1") == [],
        "unarmed_rounds setters want [] (no B24 sect uses that shape)")
    err(setter_sids("~ b24_eloss_half = 1") == [53],
        "eloss_half setters want [53], got %s" % setter_sids("~ b24_eloss_half = 1"))
    err(setter_sids("~ b24_combat_cs_mod = -7") == [154],
        "combat_cs_mod=-7 setters want [154], got %s" % setter_sids("~ b24_combat_cs_mod = -7"))
    err(setter_sids("{ b24_has_gm(KaiScreen) == 1:\n    ~ b24_combat_cs_mod = 3") == KAISCREEN_PLUS3,
        "Kai-screen +3 conditional setters want %s, got %s"
        % (KAISCREEN_PLUS3, setter_sids("{ b24_has_gm(KaiScreen) == 1:\n    ~ b24_combat_cs_mod = 3")))
    err(setter_sids("{ b24_has_gm(KaiScreen) == 0:\n    ~ b24_combat_cs_mod = -3") == KAISCREEN_MINUS3,
        "Kai-screen-absent -3 conditional setters want %s, got %s"
        % (KAISCREEN_MINUS3, setter_sids("{ b24_has_gm(KaiScreen) == 0:\n    ~ b24_combat_cs_mod = -3")))
    err(setter_sids("~ b24_cs_mod_value = ") == [] and setter_sids("~ b24_cs_mod_from_round = ") == []
        and setter_sids("~ b24_cs_mod_to_round = ") == [],
        "timed cs_mod setters want [] (no B24 timed sect)")
    err(setter_sids('{ b24_kai_weapon == "Spawnsmite":') == SPAWNSMITE,
        "Spawnsmite named blocks want %s, got %s" % (SPAWNSMITE, setter_sids('{ b24_kai_weapon == "Spawnsmite":')))
    err(setter_sids('{ b24_kai_weapon == "Kaistar":') == KAISTAR,
        "Kaistar named blocks want %s, got %s" % (KAISTAR, setter_sids('{ b24_kai_weapon == "Kaistar":')))
    err(setter_sids('{ b24_kai_weapon == "Alema":') == ALEMA,
        "Alema named blocks want %s, got %s" % (ALEMA, setter_sids('{ b24_kai_weapon == "Alema":')))
    err(setter_sids('{ b24_kai_weapon == "Illuminatus":') == ILLUMINATUS,
        "Illuminatus named blocks want %s, got %s" % (ILLUMINATUS, setter_sids('{ b24_kai_weapon == "Illuminatus":')))
    err(setter_sids("~ b24_kai_named_delta = 1") == SPAWNSMITE,
        "named-delta +1 setters want %s, got %s" % (SPAWNSMITE, setter_sids("~ b24_kai_named_delta = 1")))
    err(setter_sids("~ b24_kai_named_delta = 2") == sorted(set(KAISTAR) | set(ALEMA) | set(ILLUMINATUS)),
        "named-delta +2 setters want %s, got %s"
        % (sorted(set(KAISTAR) | set(ALEMA) | set(ILLUMINATUS)), setter_sids("~ b24_kai_named_delta = 2")))
    # Vial takes (P2 tunnels, creation-path independent) + consumption erases.
    for var in ("b24_has_red_vial", "b24_has_blue_vial", "b24_has_yellow_vial"):
        err(setter_sids("~ %s = 1" % var) == [256, 349],
            "%s take setters want [256, 349] (P2 tunnels, no wizard grant), got %s"
            % (var, setter_sids("~ %s = 1" % var)))
    err(setter_sids("~ b24_has_red_vial = 0") == [182],
        "Red Vial consumption erases want [182], got %s" % setter_sids("~ b24_has_red_vial = 0"))
    err(setter_sids("~ b24_has_blue_vial = 0") == [136],
        "Blue Vial consumption erases want [136], got %s" % setter_sids("~ b24_has_blue_vial = 0"))
    err(setter_sids("~ b24_has_yellow_vial = 0") == [154],
        "Yellow Vial consumption erases want [154], got %s" % setter_sids("~ b24_has_yellow_vial = 0"))
    # Setters must precede the combat call in their knot.
    for sid in sorted(SETTERS):
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        for setter in SETTERS[sid]:
            first = setter.split("\n")[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call" % (sid, first[:40]))
    for sid in HEAD_EXTRA:
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        first = HEAD_EXTRA[sid].split("\n")[0][:40]
        err(0 <= knot.find(first) < call_at,
            "sect%d P5 entry block must precede the combat call" % sid)
    # Sect53 P2 -2 block preserved before the eloss_half setter and call.
    k53 = tables.get(53, "")
    err(0 <= k53.find("~ lw_end = lw_end - 2") < k53.find("~ b24_eloss_half = 1") < k53.find("-> combat("),
        "sect53 P2 wound block must precede eloss_half setter and combat call")
    # Sect4 backlash -1 before the call.
    k4 = tables.get(4, "")
    err(0 <= k4.find("~ lw_end = lw_end - 1") < k4.find("-> combat(") and k4.count("~ lw_end = lw_end - 1") == 1,
        "sect4 backlash -1 must sit once before the combat call")
    # Combat call tuples exact (stats P1-locked; immune arg per family;
    # allow_evade=0 everywhere -- B24 has no evade-offer combats).
    call_re = re.compile(r'-> combat\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\) ->')
    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        knot = tables.get(sid, "")
        found = call_re.findall(knot)
        err(len(found) == 1, "sect%d combat calls want x1 got %d" % (sid, len(found)))
        if found:
            g = found[0]
            want_immune = 1 if (sid in F2 or sid in F3) else immune
            err((g[0], int(g[1]), int(g[2]), int(g[3]), int(g[4]), int(g[5]))
                == (name, cs, end, allow, evade, want_immune),
                "sect%d combat tuple drift %s want immune=%d" % (sid, g, want_immune))
    err("-> combat_temp(" not in all_chunks,
        "B24 chunks combat_temp callers want 0 (all B24 temps are VAR setters)")
    # Sect80 gated legs exact; win-rounds legs exact.
    for _old, new in SECT80_GATES:
        err(new.strip() in tables.get(80, ""),
            "sect80 gated leg missing: %s" % new.strip()[:70])
    for sid in sorted(WINROUNDS):
        for _old, new in _winround_lines(sid):
            err(new.strip() in tables.get(sid, ""),
                "sect%d win-rounds gated leg missing: %s" % (sid, new.strip()[:70]))
    # Zorkaan survive-3 caller routing held (->209 single divert).
    for sid in ZORKAAN_SURVIVE3:
        err("-> sect209" in tables.get(sid, ""),
            "sect%d survive-3 caller must keep ->209 divert" % sid)
    # Hub175: P2 vial gates held, P5 comment consumed the P2 marker.
    k175 = tables.get(175, "")
    err("{b24_has_red_vial == 1}" in k175 and "{b24_has_blue_vial == 1}" in k175
        and "{b24_has_yellow_vial == 1}" in k175 and "-> sect75" in k175
        and "// P5: vial gates held" in k175,
        "sect175 hub gates/comment drift (P2 gates held + P5 consumption note)")

    def ungated_targets(sid):
        out = []
        for ln in tables.get(sid, "").splitlines():
            s = ln.strip()
            if s.startswith("+") and not s.startswith("+ {"):
                m = re.search(r"-> sect(\d+)$", s)
                if m:
                    out.append(int(m.group(1)))
        return out

    # Evade narrative legs stay open (sect44 ->145; danger sects46/116/243
    # carry the P4 (Danger!) suffixes, held by the danger census below).
    err(145 in ungated_targets(44),
        "sect44 evade narrative leg want ungated 145, got %s" % ungated_targets(44))
    err(185 in ungated_targets(174) and 117 in ungated_targets(174),
        "sect174 boat complement legs want ungated 117/185, got %s" % ungated_targets(174))
    # Sect175 decline leg stays open.
    err(75 in ungated_targets(175),
        "sect175 decline leg want ungated 75, got %s" % ungated_targets(175))

    # ---- gate audit ---------------------------------------------------
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        want = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        err(want in tables.get(sid, ""),
            "sect%d gated leg missing: %s" % (sid, want[:70]))
    gate_sids = sorted({sid for sid, _o, _e, _l in LEGS})
    err(len(LEGS) == 37 and len(gate_sids) == 26,
        "gate audit census drift: legs=%d sids=%d (want 37 legs / 26 sects)" % (len(LEGS), len(gate_sids)))
    for sid in gate_sids:
        err(bool(ungated_targets(sid)),
            "sect%d all legs gated (complement must stay open)" % sid)
    # Label audit on touched gate/shape sids (<=85, no sect digits, distinct).
    for sid in sorted(set(gate_sids) | {80} | set(WINROUNDS)):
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
    # Danger lock held: P4 coded 6 (Danger!) legs {46,116,243}; sect80's
    # factual leg is now gated (P5) and must carry no (Danger!) suffix.
    danger_lines = [ln for t in tables.values() for ln in t.splitlines()
                    if ln.strip().startswith("+") and "(Danger!)" in ln]
    err(len(danger_lines) == 6,
        "(Danger!) choice lines bookwide want x6 (P4 lock {46,116,243}), got %d" % len(danger_lines))
    err("(Danger!)" not in tables.get(80, ""),
        "sect80 must carry no (Danger!) suffix (loss leg gated at P5)")

    # ---- TODO consumption ---------------------------------------------
    counts = todo_counts(FULL, CHUNKS)
    err(sum(counts.values()) == 0,
        "TODO total want 0 after P5, got %s" % dict(counts))

    # ---- source censuses (fail-loud) ----------------------------------
    src_dir = source_dir()

    def want_sects(needle, want, label):
        got = source_sects_with(src_dir, needle)
        err(got == want, "source %s want %s got %s" % (label, want, got))

    want_sects("possess", POSSESS_CENSUS, "possess-word census x112 (gate-audit base)")
    want_sects("immune to all forms of psychic attack", [4, 29, 68, 182, 206, 317],
               "F3 explicit all-forms census (River Serpents + Red Zorkaan)")
    want_sects("immune to mindblast (but not kai-surge)", F1, "F1 Mindblast-only census")
    want_sects("immune to your level of psychic attack", [75, 136, 154],
               "Zorkaan your-level census (baseline F3 x2 + Blue F2 x1)")
    want_sects("immune", TODO_IMMUNE, "immune-word census (F1+F2+F3 sects)")
    want_sects("temporarily vulnerable to all forms of psychic attack", SHADOW,
               "shadow vulnerable census")
    want_sects("ignore any endurance losses that you sustain in the first two rounds",
               SURPRISE_IGNORE2, "surprise player-ignore-2 census")
    want_sects("ignore any endurance point losses that you sustain during the first four rounds",
               [206], "sect206 player-ignore-4 census")
    want_sects("do not deduct any endurance points from your enemy during the first two rounds",
               GUARD_DOGS, "Guard Dog enemy-ignore-2 census")
    want_sects("you must fight this combat unarmed", FORCE_UNARMED,
               "whole-fight unarmed census (sect265 excluded)")
    want_sects("halve all endurance point losses sustained by your enemy", [53],
               "Farmer's Son halve census")
    want_sects("three rounds only", ZORKAAN_SURVIVE3, "Zorkaan survive-3 census")
    want_sects("for one round only", [80], "sect80 single-round census")
    want_sects("add 3 to your combat skill", KAISCREEN_PLUS3, "Kai-screen +3 census")
    want_sects("reduce your combat skill by 3", KAISCREEN_MINUS3, "Kai-screen-absent -3 census")
    want_sects("reduce your combat skill by 7", [154], "Yellow-Vial -7 census")
    want_sects("spawnsmite", SPAWNSMITE, "Spawnsmite census")
    want_sects("kaistar", KAISTAR, "Kaistar census")
    want_sects("alema", ALEMA, "Alema census")
    want_sects("illuminatus", ILLUMINATUS, "Illuminatus census")
    for nm in ("magnara", "sunstrike", "valiance", "ulnarias", "raumas", "firefall"):
        want_sects(nm, [], "named Kai Weapon %s (want no B24 trigger)" % nm)
    want_sects("alether", [], "Alether census")
    want_sects("seota", [], "Seota census (want none in B24)")
    want_sects("cowana", [], "Cowana census (want none in B24)")
    want_sects("talisman", [], "Talisman census (want none in B24)")
    want_sects("evade", [44, 46, 116, 130, 243], "evade-word census x5 (all narrative)")
    want_sects("cannot evade", [], "cannot-evade census (want none in B24)")
    # Source leg targets for the shape/gate sects.
    for sid, tgts in ((175, (182, 136, 154, 75)), (80, (64, 111)), (52, (187, 35)),
                      (160, (187, 35)), (299, (13, 174)), (53, (177,)), (206, (124,)),
                      (101, (241,)), (265, (241,)), (312, (241,)), (4, (124,)),
                      (75, (209,)), (136, (209,)), (154, (209,)), (182, (209,)),
                      (44, (145,)), (174, (321, 201, 117, 185))):
        t = maintext_of(src_dir, sid)
        for tg in tgts:
            err("[->%d]" % tg in t,
                "source sect%d target %d missing in maintext" % (sid, tg))
    # Gate-audit source sentences: each new gated leg's dest + discipline
    # word must appear in that sect's maintext (possession-turn pairing).
    _disc_word = {
        "b24_has_gm(KaiAlchemy) == 1": "kai-alchemy",
        "b24_has_gm(MagiMagic) == 1": "magi-magic",
        "b24_has_gm(Bardsmanship) == 1": "bardsmanship",
        "b24_has_gm(Elementalism) == 1": "elementalism",
        "b24_has_gm(GrandNexus) == 1": "grand nexus",
        "b24_has_gm(AnimalMastery) == 1": "animal mastery",
        "b24_has_gm(Assimilance) == 1": "assimilance",
        "b24_has_gm(Telegnosis) == 1": "telegnosis",
        "b24_has_gm(KaiSurge) == 1": "kai-surge",
        "b24_has_gm(KaiScreen) == 1": "kai-screen",
        "b24_has_gm(Herbmastery) == 1": "herbmastery",
        "b24_has_herbmastery == 1": "herbmastery",
        "b24_has_dungeon_keys == 1": "dungeon keys",
    }
    for sid, old_line, expr, _lab in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        t = maintext_of(src_dir, sid)
        err("[->%s]" % tgt in t and _disc_word[expr] in t.lower(),
            "source sect%d gate sentence missing (disc=%s dest=%s)"
            % (sid, _disc_word[expr], tgt))
    # Vial takes at sects256/349 + hub inbound census (chunk graph).
    for sid in (256, 349):
        t = maintext_of(src_dir, sid).lower()
        err(all(w in t for w in ("red vial", "blue vial", "yellow vial")),
            "source sect%d vial-take sentence missing a colour" % sid)
    inb = {}
    for sid2, txt in tables.items():
        for m in re.finditer(r"-> sect(\d+)\b", txt):
            inb.setdefault(int(m.group(1)), set()).add(sid2)
    for tg in (182, 136, 154, 75):
        err(inb.get(tg, set()) == {175},
            "sect%d inbound want {175} only (vial-variant dests), got %s" % (tg, sorted(inb.get(tg, set()))))
    # Sect265 unarmed-less proof + sect4 backlash sentence.
    err("unarmed" not in maintext_of(src_dir, 265).lower(),
        "source sect265 must carry no unarmed sentence (force_unarmed held to 101/312)")
    err("lose 1 endurance point" in maintext_of(src_dir, 4).lower(),
        "source sect4 backlash lose-1 sentence missing")
    # Equipmnt Kai Weapon table printed totals (unique-property CS).
    eq_p = src_dir / "equipmnt.htm"
    if eq_p.exists():
        eq = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", eq_p.read_text(encoding="utf-8", errors="ignore"))))
        for frag, lab in (("+5 versus reptilian enemies +6", "Spawnsmite total +6"),
                          ("+5 versus undead enemies +7", "Alema total +7"),
                          ("+5 when used at night +7", "Kaistar total +7"),
                          ("+5 when used underground +7", "Illuminatus total +7")):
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
