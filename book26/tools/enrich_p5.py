#!/usr/bin/env python3
"""P5 combat specials + formal gate audit for Book 26 (idempotent).

Re-derived for B26 from B26 source maintext (Dec 11; see decisions.log
p5-*). Mechanism mirrors book25/tools/enrich_p5.py (sect-side setters
immediately before each combat call, cleared at every clone exit by
b26_clear_combat_flags, formal gate audit) with every sect
number/stat/target/amount B26-censused from Materials XHTML maintext.
Combat base stats (CS/END) are the P1-locked census and are NOT
changed here (draft call args verified exact per sect below, evade
args included); P2/P4 pre-combat blocks sit before the combat calls
and are preserved untouched (P5 setters are inserted at the call
line; the sect146 P4 spend block therefore stays above its setter).

Psychic immunity, TWO B26 combat families (source combat-block
sentences; draft TODO(immunity) x19 consumed):
- F1 Mindblast-only-not-Kai-surge x11 [8,24,26,31,57,91,143,183,226,
  244,298] (explicit "immune to Mindblast (but not Kai-surge)"
  wording): immune_mb=1 at the call (draft arg already 1, kept). GM
  Mindblast +4 branch and retained Mindblast +2 blocked (both test
  immune_mb); Kai-surge +8 toggle stays open and retained Psi-surge
  stays open (psi_active Mindblast-precedence test fails open when
  immune_mb=1; B21-B25 F1 precedent).
- F3 immune-to-all-forms x6: Golems sects50/282/340 + Wasps sect33
  ("immune to all psychic attacks") + Lancers sect113 + assault
  group sect328 ("immune to all forms of psychic attack"). Setter
  b26_kai_immune=1 sect-side before the call + immune_mb 0->1.
  Every psychic form blocked (no "but not Kai-surge" clause is
  printed at any of these sects).
- Sects54/147 TODO(immunity) are FP narrative: "you are not immune
  to its toxins" (Zaxx gas; the PLAYER is affected). Neither sect
  has a combat block. Markers consumed with FP comments, no setter
  (B26 sects54/147 FP form).

Temp CS mods (draft TODO(temp-mods) x1 consumed):
- Sect109 Leomin ally flat b26_combat_cs_mod = +5 ("You may add 5
  to your COMBAT SKILL for the duration of this combat, for Prince
  Leomin is fighting by your side").
No other B26 combat sect prints a CS mod (full combat46 sentence
scan: no blindness/Platinum/double-loss/survive-only/forced-unarmed/
loss-comparison sentence exists in B26 -- asserted): the clone timed
gate and all other B25 loss-modifier readers stay absent (lean
clone, no inert readers carried).

Invulnerable-first-2 x2 sects146/215 (enemy takes no END loss for
the first two rounds): sect-side ~ b26_ignore_eloss_rounds = 2, the
B26 sects146/215 reader form (enemy losses zeroed while
round <= ignore_eloss_rounds; player losses and round count stand).

Evade census (full combat46 + bookwide "evade" scan):
- Cannot-evade x5 sects89/93/156/179/234 ("You cannot evade this
  combat"): draft calls already allow_evade=0 (asserted, no patch).
- Evade-anytime Tomb sects27/299 ("cease attacking the lid at any
  time (evade)" ->230): draft calls already allow_evade=1/
  evade_rounds=0 (asserted; clone offers Evade from round 1).
- Evade-after-3 sect136 (TODO(evade-rounds) consumed; draft args
  allow_evade=1/evade_rounds=3 kept, asserted; evade ->205).
- Evade-deferred x7 sects59/86/173/241/245/257/288: pre-combat
  choice legs, NOT combat evade params -- the draft already codes
  both choices (attack dests 212/273, evade dests 79/159; sect241
  hide 253 / flee 52). Destination combats print no evade sentence.
  Markers consumed with audit comments, no arg changes.
Every other combat46 sect prints no evade sentence (draft
allow_evade=0 asserted per sect in COMBAT_CALLS).

Player-no-psychic Tomb x2 sects27/299 ("You may not use any psychic
attacks during this combat"): distinct setter b26_no_psychic=1
sect-side (player suppression, not enemy immunity -- immune_mb arg
stays 0 at the call); kai_active/psi_active/bonus_psychic all test
it, blocking Kai-surge +8, GM Mindblast +4, retained Psi-surge +4
and retained Mindblast +2 alike.

Win-in-N-rounds x13 (source "win in N rounds or less / ... or
longer" declarations; B26 form: plain combat() call, clone
records b26_win_rounds = the kill round, both caller legs gated on
it; dead exits precede the choices):
- <=3 / >=4 x9 [25,45,111,119,196,208,293,342,348] ->65 / ->189.
- <=4 / >=5 x4: [127,163,292] ->82 / ->236; sect316 ->255 / ->271.
  Sect316 recode: the ->271 leg becomes the outcome-forced
  {b26_win_rounds >= 5} routing (a slow WIN, not a death choice),
  so the P4 danger {} lock stays correct; enrich_p4's FACTUAL
  assertion is made dual-stage (ungated pre-P5 / win-rounds-gated
  post-P5) in the same change.
Round counting matches toolkit/clone semantics: round increments
at loop top and win_rounds = round of the killing blow, so "win in
3 rounds or less" = win_rounds <= 3 (B26 ruling).

Kai Weapon NAMED triggers only (ruling C; equipmnt totals coded as
the extra over the +5 base via b26_kai_named_delta sect-side
conditional blocks keyed on the chosen-weapon name VAR set by the
P3 wizard; B26 has NO asterisk lifecycle, so no asterisk gate):
- Magnara (Axe, total +8 vs rock/stone) extra +3 x3 Golem sects
  [50,282,340].
- Raumas (Broadsword, total +6 vs winged) extra +1 x1 sect33 Wasps.
- Sect299 generic "bonus gained due to your Kai Weapon's unique
  properties": reachable ONLY via the sect118 Magnara leg (clone
  sect27 lacks the sentence; sect118 gated at P5, complement ->2
  kept open). RULING (p5-kai299): the fired weapon is necessarily
  Magnara and the lid is its rock/stone optimum, so the equipmnt
  unique total +8 applies -- extra +3 over base, coded as the same
  Magnara conditional block at sect299. Sect27: no delta.
- Illuminatus STANDING trigger (DEVIATION from the P5 brief census,
  source governs): sect318 footnote 8 / footnotz fn8 -- "From here
  on, you will be underground, so if you possess the Kai Weapon
  'Illuminatus', you will benefit from its unique properties (you
  may add 7 to your COMBAT SKILL instead of 5)". Coded as a
  standing +2 extra over base: ~ b26_underground = 1 set at sect318,
  reader in b26_effective_cs gated on b26_kai_weapon ==
  "Illuminatus" (equipmnt total +7 underground), folded into the
  Kai term before the alt-weapon max. First later combats:
  sects328/340/342/348.
- The other seven Kai Weapons (Spawnsmite/Alema/Sunstrike/Kaistar/
  Valiance/Ulnarias/Firefall) have 0 B26 sect maintext hits
  (asserted fail-loud): never-trigger. Non-named Kai Weapons get
  the standard +5 base only (delta VAR stays 0).

Alternative weapons (Andarin Warhammer sects110/341 + Sunderer
sect330 loot; source at every acquisition: "in combat against any
enemy it will give you a bonus of +5 to your COMBAT SKILL. You may
use this ... as an alternative to your Kai Weapon"): RULING
(p5-altweapon): no per-combat wield-choice UI exists in any
precedent book (possession proxy), and equipmnt states Kai bonuses
are "not cumulative -- the higher bonus" applies. Coded in
b26_effective_cs as weapon_term = max(kai_term, alt_term) where
kai_term = 5 + named_delta (+ Illuminatus standing extra) and
alt_term = 5 when either alternative is possessed: wield-assumed,
never stacking (both alt weapons possessed still yields 5), and a
fired named trigger (e.g. Magnara +3 = 8) outranks the flat +5.

Kai-surge/Kai-screen combat basics (discplnz/cmbtrulz): Kai-surge
+8 (cost 1 END/round, END>6 gate) toggle-on-if-held and GM
Mindblast +4 free exclusive, retained Psi-surge +4 (cost 2) stacking
with Kai-surge, retained Mindblast +2 fallback -- the B25 clone
toggle/priority form (b26_kai_active/b26_bonus_psychic). Kai-screen
prints no generic CS term in B26 (psychic-combat fortress; no
unless-possess sentence in any B26 combat). Improved surge/screen
tiers stay flags-only per ruling D (0 combat readers of
b26_imp_kai_surge/b26_imp_kai_screen, asserted). Deliverance
frontmatter combat save (+20 at END<=8) carried in the clone loop
once per adventure (B25 form; b26_deliverance_used set on fire,
cleared at creation resets -- enrich_p3's reset_gear/wiz_reset
templates carry the P5 combat-state clears, keeping the p3
reset-union audit green standalone). Kai-ray: 0 B26 frontmatter
hits, no reader.

Weaponmastery terms (B26 frontmatter governs over B25 clone numbers):
discplnz basic Weaponmastery is proficiency + bare-handed no-loss
(no retained numeric bonus printed in B26), so the retained term is
the unarmed-penalty cancel only; Grand Weaponmastery +5 with a
mastered melee weapon held (weapons LIST mastered type, Kai Weapon
type via b26_gwm_with_kai_type, or alt weapon mastered type).

Formal gate audit (B21-B25 P5 method): bookwide source possess-word
census x113 cross-checked against the post-P4 generated leg graph.
P2/P4 coded every positive possession leg except one: sect118
Magnara ->299 (held open at P2 explicitly for P5). Exactly that leg
is gated here ({b26_kai_weapon == "Magnara"}); its complement ->2
stays open. Every other ungated leg in the census is a do-not /
choose-not / whether-to-use / yet-to-attain complement or a
narrative (non-possession) leg, correctly open (asserted: sect118
keeps an ungated leg; full ungated-leg audit in decisions.log
p5-gateaudit).

rules.ink: the P0 placeholder combat() stub is replaced (between
// P5 COMBAT markers, generated by this script) with the lean B26
clone: b26_clear_combat_flags, psychic helpers, weaponmastery
helpers, b26_bonus_alt_weapon, b26_effective_cs (Kai base/named +
alt max + vest reader b26_bonus_vest +2 worn + combat_cs_mod +
unarmed cancel), the post-combat b26_offer_laumspur tunnel (B26
Laumspur Potion doses +4 via b26_drink_laumspur_potion; toolkit
Herbs laumspur is unused in B26 per P2 ruling), and the single
combat() clone carrying the ignore_eloss_rounds reader and
win_rounds recording. No combat_* variant knots are called from
chunks (0 callers asserted -- MC parser counts plain combat()
forms, B25 chunk shape); no engine edit (book-local wrapper only).
Per-combat VARs clear at every clone exit (win/dead/evaded) via
b26_clear_combat_flags; b26_win_rounds instead resets at clone
entry (caller reads it after return); b26_underground and
b26_deliverance_used are adventure-standing (never cleared in
combat, cleared at creation resets via the enrich_p3 templates).

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B22 P2 norm); the rules section regenerates byte-identical
between its markers. Fails loudly (exit 1) if any anchor/census
drifts. TODO at P5: immunity19 + evade-deferred7 + evade-rounds1 +
temp-mods1 all consumed -> 0.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK26 = HERE.parent
FULL = BOOK26 / "build" / "full"
CHUNKS = book_paths(BOOK26).chunks
RULES = BOOK26 / "rules.ink"

MARKER = "// P5:"
RULES_BEGIN = "// P5 COMBAT BEGIN"
RULES_END = "// P5 COMBAT END"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, allow_evade, evade_rounds, draft immune_mb) per sect.
# \u2019 = right single quote in enemy names (draft-exact).
_N = "\u2019"
COMBAT_CALLS = {
    8: (f"Shom{_N}zaa Horde (in battle-frenzy)", 47, 45, 0, 0, 1),
    24: (f"Shom{_N}zaa", 56, 50, 0, 0, 1),
    25: (f"Shom{_N}zaa Agarashi", 40, 30, 0, 0, 0),
    26: ("Giant Steamspider", 48, 45, 0, 0, 1),
    27: ("Tomb of Andarin", 50, 50, 1, 0, 0),
    31: (f"Shom{_N}zaa Horde (in battle-frenzy)", 47, 45, 0, 0, 1),
    33: ("Antah Wasps", 40, 30, 0, 0, 0),
    40: (f"Shom{_N}zaa Agarashi", 44, 44, 0, 0, 0),
    45: (f"Shom{_N}zaa Agarashi", 40, 32, 0, 0, 0),
    47: (f"Shom{_N}zaa Agarashi Lancers", 44, 40, 0, 0, 0),
    50: ("Rock Golem", 40, 70, 0, 0, 0),
    57: (f"Shom{_N}zaa Horde (in battle-frenzy)", 47, 45, 0, 0, 1),
    89: (f"Shom{_N}zaa Agarashi & Commander", 50, 55, 0, 0, 0),
    91: (f"Shom{_N}zaa", 56, 50, 0, 0, 1),
    93: (f"Shom{_N}zaa Agarashi & Commander", 50, 55, 0, 0, 0),
    108: (f"Shom{_N}zaa minions", 38, 42, 0, 0, 0),
    109: (f"Shom{_N}zaa Agarashi", 42, 44, 0, 0, 0),
    111: (f"Shom{_N}zaa Agarashi", 40, 30, 0, 0, 0),
    113: (f"Shom{_N}zaa Agarashi Lancers (in battle-frenzy)", 48, 40, 0, 0, 0),
    119: (f"Shom{_N}zaa Agarashi", 40, 32, 0, 0, 0),
    127: (f"Shom{_N}zaa Agarashi (with spears)", 45, 40, 0, 0, 0),
    128: (f"Shom{_N}zaa Agarashi Lancers", 44, 40, 0, 0, 0),
    136: (f"Shom{_N}zaa Agarashi Lancer", 44, 30, 1, 3, 0),
    143: (f"Shom{_N}zaa Horde (in battle-frenzy)", 47, 45, 0, 0, 1),
    146: (f"Shom{_N}zaa minions", 33, 38, 0, 0, 0),
    156: (f"Shom{_N}zaa Agarashi & Commander", 50, 55, 0, 0, 0),
    163: (f"Shom{_N}zaa Agarashi (with spears)", 40, 40, 0, 0, 0),
    179: (f"Shom{_N}zaa Agarashi & Commander", 50, 55, 0, 0, 0),
    183: (f"Shom{_N}zaa Horde (in battle-frenzy)", 47, 45, 0, 0, 1),
    196: (f"Shom{_N}zaa Agarashi", 40, 30, 0, 0, 0),
    208: (f"Shom{_N}zaa Agarashi", 40, 32, 0, 0, 0),
    215: (f"Shom{_N}zaa minions", 33, 38, 0, 0, 0),
    226: (f"Shom{_N}zaa Horde (in battle-frenzy)", 47, 45, 0, 0, 1),
    234: (f"Shom{_N}zaa Agarashi & Commander", 50, 55, 0, 0, 0),
    244: (f"Shom{_N}zaa Horde (in battle-frenzy)", 47, 45, 0, 0, 1),
    282: ("Rock Golem", 40, 65, 0, 0, 0),
    292: (f"Shom{_N}zaa Agarashi (with spears)", 42, 40, 0, 0, 0),
    293: (f"Shom{_N}zaa Agarashi", 40, 30, 0, 0, 0),
    298: ("Giant Steamspider", 48, 45, 0, 0, 1),
    299: ("Tomb of Andarin", 50, 50, 1, 0, 0),
    302: (f"Shom{_N}zaa Agarashi", 44, 44, 0, 0, 0),
    316: (f"Shom{_N}zaa Agarashi (with Drodarin battle-axes)", 44, 32, 0, 0, 0),
    328: (f"Shom{_N}zaa Agarashi (assault group)", 48, 42, 0, 0, 0),
    340: ("Rock Golem", 40, 65, 0, 0, 0),
    342: (f"Shom{_N}zaa Agarashi", 40, 30, 0, 0, 0),
    348: (f"Shom{_N}zaa Agarashi", 40, 32, 0, 0, 0),
}

F1 = [8, 24, 26, 31, 57, 91, 143, 183, 226, 244, 298]   # Mindblast-only (but not Kai-surge)
F3 = [33, 50, 113, 282, 328, 340]                        # immune to all (forms of) psychic attack(s)
FP_IMMUNE = [54, 147]                                    # "not immune to its toxins" (Zaxx, no combat)
MAGNARA = [50, 282, 340]                                 # delta +3 (equipmnt total +8 vs rock/stone)
MAGNARA_299 = 299                                        # generic unique-properties sentence, Magnara route only: delta +3 ruling
RAUMAS = [33]                                            # delta +1 (equipmnt total +6 vs winged)
INVULN = [146, 215]                                      # enemy losses ignored rounds 1-2
ALLY = [109]                                             # Leomin +5 CS whole combat
TOMB = [27, 299]                                         # no psychic attacks + evade anytime
EVADE_AFTER = {136: 3}                                   # evade ->205, win ->345
CANNOT_EVADE = [89, 93, 156, 179, 234]                   # "cannot evade" -- draft allow_evade=0 asserted
EVADE_ANYTIME = [27, 299]                                # draft allow_evade=1/evade_rounds=0 asserted
EVADE_DEFERRED = {59: (212, 79), 86: (273, 159), 173: (212, 79), 241: (253, 52),
                  245: (212, 79), 257: (273, 159), 288: (212, 79)}  # (attack dest, evade dest)
TODO_TEMP = [109]
TODO_EVADE_ROUNDS = [136]
WINROUNDS = {25: 3, 45: 3, 111: 3, 119: 3, 196: 3, 208: 3, 293: 3, 342: 3, 348: 3,
             127: 4, 163: 4, 292: 4, 316: 4}             # win <= thr -> fast dest else slow dest
WIN_FAST = {25: 65, 45: 65, 111: 65, 119: 65, 196: 65, 208: 65, 293: 65, 342: 65, 348: 65,
            127: 82, 163: 82, 292: 82, 316: 255}
WIN_SLOW = {25: 189, 45: 189, 111: 189, 119: 189, 196: 189, 208: 189, 293: 189, 342: 189, 348: 189,
            127: 236, 163: 236, 292: 236, 316: 271}
ILLUMINATUS_SECT = 318                                   # footnote standing trigger setter site


def _named_block(name, delta):
    return ('{ b26_kai_weapon == "%s":\n'
            '    ~ b26_kai_named_delta = %d\n'
            '}\n') % (name, delta)


MAGNARA_BLOCK = _named_block("Magnara", 3)
RAUMAS_BLOCK = _named_block("Raumas", 1)

# Sect-side setters inserted immediately before the combat call.
SETTERS = {}
for _sid in F3:
    SETTERS[_sid] = ["~ b26_kai_immune = 1"]
for _sid in MAGNARA:
    SETTERS.setdefault(_sid, []).append(MAGNARA_BLOCK.rstrip("\n"))
SETTERS.setdefault(MAGNARA_299, []).append(MAGNARA_BLOCK.rstrip("\n"))
for _sid in RAUMAS:
    SETTERS.setdefault(_sid, []).append(RAUMAS_BLOCK.rstrip("\n"))
for _sid in INVULN:
    SETTERS.setdefault(_sid, []).append("~ b26_ignore_eloss_rounds = 2")
for _sid in ALLY:
    SETTERS.setdefault(_sid, []).append("~ b26_combat_cs_mod = 5")
for _sid in TOMB:
    SETTERS.setdefault(_sid, []).append("~ b26_no_psychic = 1")

# Win-rounds legs (exact draft lines per family).
WIN_LABELS_3 = ("Win this combat in three rounds or less.",
                "Win the combat in four rounds or longer.")
WIN_LABELS_4 = ("Win this combat in four rounds or less.",
                 "Win and the fight lasts five rounds or longer.")
WIN_LABELS_316 = ("Win this combat in four rounds or less.",
                  "Win the combat in five rounds or longer.")


def _win_labels(sid):
    if sid == 316:
        return WIN_LABELS_316
    return WIN_LABELS_3 if WINROUNDS[sid] == 3 else WIN_LABELS_4


def _winround_lines(sid):
    thr = WINROUNDS[sid]
    fast, slow = _win_labels(sid)
    fast_old = "+ [%s] **%s** -> sect%d\n" % (fast, fast, WIN_FAST[sid])
    fast_new = "+ {b26_win_rounds <= %d} [%s] **%s** -> sect%d\n" % (thr, fast, fast, WIN_FAST[sid])
    slow_old = "+ [%s] **%s** -> sect%d\n" % (slow, slow, WIN_SLOW[sid])
    slow_new = "+ {b26_win_rounds >= %d} [%s] **%s** -> sect%s\n" % (thr + 1, slow, slow, WIN_SLOW[sid])
    return [(fast_old, fast_new), (slow_old, slow_new)]


# ---------------------------------------------------------------- gates
# Positive leg newly gated at P5 (the only genuine miss in the
# 113-sect possess census; every other positive leg was P2/P4-coded):
# (sid, exact old line, gate expr).
LEGS = [
    (118, "+ [Use it.] **Use it.** -> sect299", 'b26_kai_weapon == "Magnara"'),
]

POSSESS_CENSUS = [1, 2, 6, 7, 11, 12, 16, 17, 19, 22, 23, 29, 30, 32, 33, 35, 36, 37, 42, 43, 51, 52, 53, 55, 63, 68, 69, 71, 79, 83, 94, 95, 99, 100, 103, 105, 106, 116, 118, 129, 134, 139, 145, 153, 154, 155, 157, 158, 159, 161, 164, 165, 166, 168, 169, 170, 177, 180, 182, 188, 189, 192, 194, 204, 209, 212, 219, 221, 222, 223, 227, 228, 230, 235, 238, 241, 242, 243, 247, 250, 251, 253, 258, 259, 260, 265, 266, 267, 269, 270, 273, 274, 276, 277, 280, 289, 290, 295, 297, 309, 311, 315, 318, 319, 323, 325, 327, 332, 334, 336, 337, 344, 347]


def _call_line(name, cs, end, allow, evade, immune):
    return '-> combat("%s", %d, %d, %d, %d, %d) ->' % (name, cs, end, allow, evade, immune)


def _special_notes(sid):
    notes = []
    if sid in F1:
        notes.append("// P5: Mindblast-only immunity (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n")
    if sid in F3:
        notes.append("// P5: immune to all forms of psychic attack (kai_immune setter below + immune_mb 0->1 at call)\n")
    if sid in INVULN:
        notes.append("// P5: enemy takes no ENDURANCE loss rounds 1-2 (ignore_eloss_rounds=2 setter below)\n")
    if sid in ALLY:
        notes.append("// P5: Leomin fighting by your side +5 CS whole combat (combat_cs_mod=5 setter below)\n")
    if sid in TOMB:
        notes.append("// P5: Tomb of Andarin -- no psychic attacks this combat (no_psychic setter below) + evade anytime (draft call args allow_evade=1/evade_rounds=0 kept, asserted vs source)\n")
    if sid == MAGNARA_299:
        notes.append("// P5: sect299 unique-properties bonus -- Magnara-route ruling (equipmnt total +8 vs rock/stone, extra +3 over base+5; conditional Magnara block below; clone sect27 carries no such sentence)\n")
    if sid in MAGNARA:
        notes.append("// P5: Magnara named trigger set below (equipmnt total +8 vs rock/stone, extra +3 over base)\n")
    if sid in RAUMAS:
        notes.append("// P5: Raumas named trigger set below (equipmnt total +6 vs winged, extra +1 over base)\n")
    if sid in EVADE_AFTER:
        notes.append("// P5: evade after %d rounds (draft call args allow_evade=1/evade_rounds=%d kept, asserted vs source; evade ->sect205)\n"
                     % (EVADE_AFTER[sid], EVADE_AFTER[sid]))
    if sid in WINROUNDS:
        notes.append("// P5: win-rounds threshold routing (legs below gated on b26_win_rounds <=%d ->%d / >=%d ->%d)\n"
                     % (WINROUNDS[sid], WIN_FAST[sid], WINROUNDS[sid] + 1, WIN_SLOW[sid]))
    return notes


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        if sid in TODO_TEMP:
            add(sid, ("str", "// TODO(temp-mods)\n",
                      "// P5: temp-mods consumed -- Leomin ally +5 CS coded below (b26_combat_cs_mod=5 setter)\n"))
        if sid in F1:
            add(sid, ("str", "// TODO(immunity)\n",
                      "// P5: immunity consumed -- Mindblast-only family (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n"))
        elif sid in F3:
            add(sid, ("str", "// TODO(immunity)\n",
                      "// P5: immunity consumed -- immune-to-all-forms family (kai_immune setter below + immune_mb 0->1 at call)\n"))
        if sid in TODO_EVADE_ROUNDS:
            add(sid, ("str", "// TODO(evade-rounds)\n",
                      "// P5: evade-rounds consumed -- evade after 3 rounds coded by the draft call args (allow_evade=1, evade_rounds=3 asserted vs source census below)\n"))
        if sid in SETTERS:
            immune_new = 1 if sid in F3 else immune
            head = ""
            for note in _special_notes(sid):
                head += note
            for setter in SETTERS[sid]:
                head += setter + "\n"
            old_call = _call_line(name, cs, end, allow, evade, immune)
            new_call = _call_line(name, cs, end, allow, evade, immune_new)
            add(sid, ("str", old_call, head + new_call))
        elif sid in F1 or sid in EVADE_AFTER:
            # No setters: the TODO-consumption note above carries the
            # // P5: marker; add the shape note at the call line too
            # (B25 pattern: notes precede the call).
            head = ""
            for note in _special_notes(sid):
                head += note
            if head:
                old_call = _call_line(name, cs, end, allow, evade, immune)
                add(sid, ("str", old_call, head + old_call))

    # FP immunity sects (no combat call in either knot).
    for sid in FP_IMMUNE:
        add(sid, ("str", "// TODO(immunity)\n",
                  "// P5: immunity consumed -- FP narrative (\"you are not immune to its toxins\": Zaxx gas slows but affects the player; sect%d has no combat block and prints no enemy-immunity sentence; no setter)\n" % sid))

    # Evade-deferred sects (pre-combat choice legs, already coded).
    for sid, (atk, evd) in sorted(EVADE_DEFERRED.items()):
        add(sid, ("str", "// TODO(evade-deferred)\n",
                  "// P5: evade-deferred consumed -- pre-combat choice legs already coded (attack ->sect%d / evade ->sect%d draft choices kept; neither dest combat prints an evade sentence; no combat call here)\n" % (atk, evd)))

    # Win-rounds gates.
    for sid in sorted(WINROUNDS):
        pairs = _winround_lines(sid)
        for old, new in pairs:
            add(sid, ("str", old, new))
        # Shape note prepended to the first gated leg (marker for
        # skip logic at sects without setters).
        add(sid, ("str", pairs[0][1],
                  "// P5: win-rounds threshold gates below (b26_win_rounds recorded by the clone; dead exits precede)\n"
                  + pairs[0][1]))

    # Gate audit: sect118 Magnara leg.
    for sid, old_line, expr in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        if label == "Use it.":
            label = "Use your Kai Weapon Magnara."  # R1: P5-gated leg, named at gate time
        new_line = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        add(sid, ("str", old_line,
                  "// P5: gate audit (positive leg gated here at P5; complement kept open)\n" + new_line))

    # Illuminatus standing trigger: underground flag set at sect318
    # (footnote 8). Anchored on the P3 curing-tick lines at the knot
    # head (unique within sect318).
    add(ILLUMINATUS_SECT,
        ("str", "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b26_curing_tick(0)\n",
         "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b26_curing_tick(0)\n"
         "// P5: underground from here on (sect318 footnote 8 -- Illuminatus standing trigger reader in b26_effective_cs)\n"
         "~ b26_underground = 1\n"))
    return patches


PATCHES = build_patches()

# ---------------------------------------------------------------- rules
# Generated combat section (between markers in rules.ink). This is the
# book-local clone replacing the P0 placeholder; no engine edit.
COMBAT_SECTION = r'''// ---------- P5(B26): combat clone (replaces the P0 placeholder) ----------
// Lean B26 clone mirroring the B25 pattern (sect-side setters before
// the call, b26_clear_combat_flags at every exit, b26_win_rounds
// recorded at exit for caller routing). B26-live readers only:
// psychic immunity F1 (immune_mb arg) + F3 (b26_kai_immune setter),
// Tomb no-psychic (b26_no_psychic setter), enemy-ignore rounds 1-2
// (b26_ignore_eloss_rounds setter, sects146/215), flat CS mod
// (b26_combat_cs_mod setter, sect109 +5), named Kai deltas over the
// +5 base (b26_kai_named_delta setters: Magnara +3, Raumas +1,
// sect299 Magnara +3 ruling), Illuminatus standing underground
// extra +2 (b26_underground set at sect318), Korlinium Vest worn
// +2 (b26_bonus_vest, reader wired here at P5), alternative-weapon
// max term (Warhammer/Sunderer +5, p5-altweapon ruling), Grand
// Weaponmastery +5 / retained bare-handed cancel (no retained
// numeric term in B26 frontmatter), Kai-surge toggle +8 / GM
// Mindblast +4 / retained Psi-surge +4 / retained Mindblast +2
// (B25 priority form), Deliverance +20 once per adventure, and the
// post-combat Laumspur Potion tunnel (B26 doses, not toolkit Herbs).

VAR b26_kai_immune = 0 // P5(B26): enemy immune to ALL psychic forms this combat (F3 setters sects33/50/113/282/328/340; cleared at combat exits)
VAR b26_no_psychic = 0 // P5(B26): player may not use psychic attacks this combat (Tomb setters sects27/299; cleared at combat exits)
VAR b26_kai_named_delta = 0 // P5(B26): named Kai Weapon trigger extra over the +5 base (Magnara +3, Raumas +1; sect-side conditional setters, cleared at combat exits)
VAR b26_combat_cs_mod = 0 // P5(B26): sect-side flat CS mod this combat (sect109 Leomin ally +5; cleared at combat exits)
VAR b26_ignore_eloss_rounds = 0 // P5(B26): enemy ENDURANCE losses ignored for the first N rounds (sects146/215 = 2); cleared at combat exits
VAR b26_win_rounds = 0 // P5(B26): kill round recorded at clone exit (win-rounds caller legs read it after return; reset at clone entry, NOT cleared at exits)
VAR b26_kai_surge = 0 // P5(B26): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at combat exits)
VAR b26_kai_bonus = 8 // P5(B26): Kai-surge CS bonus (discplnz +8)
VAR b26_kai_cost = 1 // P5(B26): Kai-surge ENDURANCE cost per round (discplnz 1)
VAR b26_deliverance_used = 0 // P5(B26): Deliverance +20 emergency heal spent this adventure (discplnz once per 20 days; B25 once-per-adventure form; cleared at creation resets)
VAR b26_underground = 0 // P5(B26): underground standing flag (set sect318 footnote 8; Illuminatus +7-total reader below; never cleared in combat)

=== function b26_clear_combat_flags() ===
~ b26_kai_immune = 0
~ b26_no_psychic = 0
~ b26_kai_named_delta = 0
~ b26_combat_cs_mod = 0
~ b26_ignore_eloss_rounds = 0
~ b26_kai_surge = 0
~ b26_kai_bonus = 8
~ b26_kai_cost = 1
~ return 1

=== function b26_kai_active(immune_mb) ===
// Kai-surge +8 toggle: GM KaiSurge held (toggle set at clone entry),
// END>6, enemy not F3-immune, player not Tomb-suppressed. The F1
// immune_mb arg does NOT block Kai-surge ("but not Kai-surge").
{ b26_kai_surge == 0:
    ~ return 0
}
{ b26_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b26_kai_immune == 1:
    ~ return 0
}
{ b26_no_psychic == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b26_psi_active(immune_mb) ===
// Retained Psi-surge (+4, cost 2/round in the clone): stacks with
// Kai-surge; when Kai-surge is inactive the GM Mindblast fallback
// (+4 free) keeps precedence (B25 form). Blocked by F3 immunity and
// by Tomb no-psychic; F1 immune_mb leaves Psi-surge open.
{ b26_kai_immune == 1:
    ~ return 0
}
{ b26_no_psychic == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b26_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b26_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b26_bonus_psychic(immune_mb) ===
// Priority (B25 clone form): Kai-surge toggle +8 AND retained
// Psi-surge +4 stack; else GM Kai-surge Mindblast +4 free (lesser
// form, exclusive with Kai-surge); else retained Psi-surge +4;
// else retained Mindblast +2 free (all Grand Masters retain the
// basic discipline). Surges need END>6; F3 kai_immune and Tomb
// no_psychic block every form; immune_mb blocks Mindblast forms
// only (GM +4 branch and retained +2 branch test it).
~ temp base = 0
{ b26_kai_active(immune_mb) == 1:
    ~ base = base + b26_kai_bonus
    { b26_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b26_has_gm(KaiSurge) == 1 and immune_mb == 0 and b26_kai_immune == 0 and b26_no_psychic == 0:
    ~ base = 4
}
{ base == 0 and b26_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b26_kai_immune == 0 and b26_no_psychic == 0:
    ~ base = 2
}
~ return base

=== function b26_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in the
// weapons LIST, the Kai Weapon TYPE mastered (b26_gwm_with_kai_type,
// P2 helper), or a mastered alternative weapon (Sunderer = Axe type,
// Andarin Warhammer = Warhammer type). Bone Sword counts as a
// Sword type (toolkit WS rule; B23-B25 gwm legs, R2 parity fix).
{ weapons ? Axe and b26_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b26_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b26_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b26_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b26_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b26_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b26_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b26_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b26_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b26_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b26_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b26_gwm_with_kai_type() == 1:
    ~ return 1
}
{ b26_has_sunderer == 1 and b26_gwm ? GWM_Axe:
    ~ return 1
}
{ b26_has_andarin_warhammer == 1 and b26_gwm ? GWM_Warhammer:
    ~ return 1
}
~ return 0

=== function b26_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered melee weapon (discplnz /
// equipmnt). Retained Weaponmastery prints NO numeric term in B26
// frontmatter (proficiency + bare-handed no-loss only -- the cancel
// lives in b26_effective_cs), so no retained term is added here.
{ b26_has_gm(GrandWeaponmastery) == 1 and b26_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b26_bonus_alt_weapon() ===
// Alternative-weapon flat term: Andarin Warhammer / Sunderer +5 vs
// any enemy when possessed (sects110/341/330 prints). Combined with
// the Kai term by max() in b26_effective_cs (equipmnt: Kai bonuses
// are not cumulative, the higher applies; alt wording: usable "as
// an alternative to your Kai Weapon" -- wield-assumed, no stacking).
{ b26_has_sunderer == 1:
    ~ return 5
}
{ b26_has_andarin_warhammer == 1:
    ~ return 5
}
~ return 0

=== function b26_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms are inert
// 0 in B26: disciplines LIST empty at wizard sync, no Shield/Silver
// grants; unarmed -4 applies when the weapons LIST is empty) plus
// the B26-live terms below. Kai Weapon +5 base while possessed
// (equipmnt; possession proxy, no wield state) plus the sect-side
// named delta, plus the Illuminatus underground standing extra
// (total +7 => +2 over base, sect318 footnote), then max() against
// the alternative-weapon +5. The held Kai/alternative weapon
// cancels the toolkit unarmed -4 (exactly one +4: Kai cancel only
// without retained Weaponmastery, retained cancel otherwise --
// B25 form); Korlinium Vest worn +2 via b26_bonus_vest().
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b26_bonus_weaponmastery()
~ cs = cs + b26_bonus_psychic(immune_mb)
~ cs = cs + b26_bonus_vest()
~ temp kai_term = 0
{ b26_kai_weapon != "":
    ~ kai_term = 5 + b26_kai_named_delta
    { b26_kai_weapon == "Illuminatus" and b26_underground == 1:
        ~ kai_term = kai_term + 2
    }
}
~ temp alt_term = b26_bonus_alt_weapon()
{ alt_term > kai_term:
    ~ cs = cs + alt_term
- else:
    ~ cs = cs + kai_term
}
{ b26_combat_cs_mod != 0:
    ~ cs = cs + b26_combat_cs_mod
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0:
    { b26_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { (b26_kai_weapon != "" or b26_has_sunderer == 1 or b26_has_andarin_warhammer == 1) and b26_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== b26_offer_laumspur ===
// Post-combat offer (win exits tunnel here): B26 Laumspur Potion
// doses (+4 END each via b26_drink_laumspur_potion) and Ashexa
// doses (R1: sects77/206 routes wired here -- with-Laumspur +9
// total via b26_drink_ashexa_with_laumspur, or alone +5 for
// Grand Defender+ via b26_drink_ashexa; both helpers were
// 0-caller at landing, doses unusable). Toolkit Herbs laumspur
// is unused in B26 (P2 ruling). Guards mirror at entry and loop
// top (dead / full END / no Laumspur AND no Ashexa doses).
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b26_laumspur_potions <= 0 and b26_ashexa_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b26_laumspur_potions <= 0 and b26_ashexa_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur Potion doses {b26_laumspur_potions}, Ashexa doses {b26_ashexa_doses}.**
+ { b26_laumspur_potions > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b26_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b26_ashexa_doses > 0 and b26_laumspur_potions > 0 } [Drink Ashexa with Laumspur.] **Drink Ashexa with Laumspur.** ->
    ~ temp aw_healed = b26_drink_ashexa_with_laumspur()
    {""}**Drank Ashexa with Laumspur (+{aw_healed} END). (END: {lw_end})**
    -> loop
+ { b26_ashexa_doses > 0 and b26_is_defender() == 1 } [Drink Ashexa.] **Drink Ashexa.** ->
    ~ temp a_healed = b26_drink_ashexa()
    {""}**Drank Ashexa (+{a_healed} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Round counting:
// round increments at loop top; b26_win_rounds = kill round, so
// "win in N rounds or less" reads win_rounds <= N (B26 win-rounds x13: <=3 x9 / <=4 x4).
{ lw_dead == 1:
    ~ b26_win_rounds = 0
    ~ b26_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b26_win_rounds = 0
~ b26_kai_surge = 0
// R3: surge reset at entry (named-delta NOT reset here -- its sect-side setters run before this call)
{ b26_has_gm(KaiSurge) == 1:
    ~ b26_kai_surge = 1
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
~ cs_now = b26_effective_cs(immune_mb)
~ ratio = b26_effective_cs(immune_mb) - ecs
~ kai_now = b26_kai_active(immune_mb)
~ psi_now = b26_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b26_ignore_eloss_rounds > 0 and round <= b26_ignore_eloss_rounds:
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
    ~ kai_loss = b26_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b26_has_gm(Deliverance) == 1 and b26_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b26_deliverance_used = 1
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b26_win_rounds = round
    ~ b26_clear_combat_flags()
    ~ combat_result = "win"
    -> b26_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b26_win_rounds = round
    ~ b26_clear_combat_flags()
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
    ~ b26_win_rounds = round
    ~ b26_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
'''

PLACEHOLDER = (
    "// ---------- P0 placeholder combat tunnel (P5-owned) ----------\n"
    "// Draft emits -> combat(name, ecs, eend, allow_evade, evade_rounds,\n"
    "// immune_mb) -> and branches on combat_result. This stub always\n"
    "// reports \"win\" so the draft compiles; it is NOT Book 26 combat\n"
    "// behaviour (no CRT rounds, costs, evade, immunity, or Kai triggers).\n"
    "// P5 re-derives the real combat clones/helpers from Book 26 source\n"
    "// (named triggers Magnara/Raumas + sect299 route per ruling C).\n"
    "=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===\n"
    "~ combat_result = \"win\"\n"
    "->->\n"
)


def rules_pass(errors):
    """Generate/replace the P5 combat section in rules.ink.

    First run swaps the exact P0 placeholder block for the marked
    generated section; later runs regenerate between the markers
    byte-identically.
    Returns the rules text."""
    if not RULES.exists():
        errors.append("rules.ink missing")
        return ""
    text = read_text(RULES)
    section = RULES_BEGIN + "\n" + COMBAT_SECTION + RULES_END + "\n"
    if RULES_BEGIN in text and RULES_END in text:
        i = text.index(RULES_BEGIN)
        j = text.index(RULES_END) + len(RULES_END) + 1
        text = text[:i] + section + text[j:]
    elif PLACEHOLDER in text:
        text = text.replace(PLACEHOLDER, section, 1)
    else:
        errors.append("rules.ink: neither P5 markers nor P0 placeholder block found")
        return text
    write_text(RULES, text)
    return text


def source_dir():
    """Materials subdir holding sect*.htm (B22 P4 pattern)."""
    cfg = json.loads((BOOK26 / "book.json").read_text(encoding="utf-8"))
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
    # B26 layout: per-section footnotes (incl. the sect318 Illuminatus
    # footnote 8) sit after the maintext div, and page-navigation
    # precedes them -- slice maintext..Table-of-Contents instead of
    # the B25 regex capture (which would drop B26 footnotes).
    i = s.find("maintext")
    seg = s[i:] if i >= 0 else s
    j = seg.find("Table of Contents")
    t = seg[:j] if j >= 0 else seg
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
                              draft_hint="run draft.py --book 26 first (then enrich_p1..p4)")
    if res is None:
        return 1
    patched, skipped = res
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

    # ---- rules.ink P5 additions -------------------------------------
    p5_region = ""
    if RULES_BEGIN in rules and RULES_END in rules:
        p5_region = rules[rules.index(RULES_BEGIN):rules.index(RULES_END)]
    err(bool(p5_region), "rules.ink P5 region missing")
    for var in ("b26_kai_immune", "b26_no_psychic", "b26_kai_named_delta",
                "b26_combat_cs_mod", "b26_ignore_eloss_rounds",
                "b26_win_rounds", "b26_kai_surge", "b26_deliverance_used",
                "b26_underground"):
        err(rules.count("VAR %s = " % var) == 1,
            "rules.ink VAR %s want x1, got %d" % (var, rules.count("VAR %s = " % var)))
    err(rules.count("=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===") == 1,
        "rules.ink combat knot want x1 (placeholder replaced)")
    err(rules.count('~ combat_result = "win"\n->->') == 0,
        "rules.ink P0 placeholder stub must be gone")
    err(rules.count("=== function b26_clear_combat_flags() ===") == 1
        and rules.count("=== function b26_effective_cs(immune_mb) ===") == 1
        and rules.count("=== b26_offer_laumspur ===") == 1,
        "rules.ink P5 helpers want x1 each")
    clr = ""
    if "=== function b26_clear_combat_flags() ===" in rules:
        clr = rules[rules.index("=== function b26_clear_combat_flags() ==="):]
        clr = clr[:clr.index("~ return 1")]
    for var in ("b26_kai_immune", "b26_no_psychic", "b26_kai_named_delta",
                "b26_combat_cs_mod", "b26_ignore_eloss_rounds", "b26_kai_surge"):
        err(("~ %s = 0" % var) in clr,
            "rules.ink clear_combat_flags missing ~ %s = 0" % var)
    err("~ b26_win_rounds = 0" not in clr and "~ b26_deliverance_used = 0" not in clr
        and "~ b26_underground = 0" not in clr,
        "rules.ink clear_combat_flags must NOT clear win_rounds/deliverance/underground")
    err(rules.count("~ b26_win_rounds = 0") == 3,
        "rules.ink win_rounds resets want x3 (clone entry + dead-entry + p3 reset_gear), got %d"
        % rules.count("~ b26_win_rounds = 0"))
    err(rules.count("~ b26_win_rounds = round") == 3,
        "rules.ink win_rounds records want x3 (win/dead/evaded exits), got %d"
        % rules.count("~ b26_win_rounds = round"))
    err(rules.count("~ b26_clear_combat_flags()") == 4,
        "rules.ink clear calls want x4 (dead-entry + win/dead/evaded exits), got %d"
        % rules.count("~ b26_clear_combat_flags()"))
    err(rules.count("{ b26_ignore_eloss_rounds > 0 and round <= b26_ignore_eloss_rounds:") == 1,
        "rules.ink ignore_eloss_rounds clone reader want x1")
    err(rules.count("{ b26_combat_cs_mod != 0:") == 1,
        "rules.ink combat_cs_mod effective_cs reader want x1")
    err(rules.count('b26_kai_weapon == "Illuminatus" and b26_underground == 1') == 1,
        "rules.ink Illuminatus standing reader want x1")
    err(rules.count("b26_bonus_vest()") >= 2,
        "rules.ink vest reader: b26_bonus_vest definition (P2) + effective_cs call want >=2, got %d"
        % rules.count("b26_bonus_vest()"))
    err(rules.count("b26_no_psychic == 1") == 2 and rules.count("b26_no_psychic == 0") == 2,
        "rules.ink no_psychic readers want x2 ==1 (kai/psi active) + x2 ==0 (bonus branches), got %d/%d"
        % (rules.count("b26_no_psychic == 1"), rules.count("b26_no_psychic == 0")))
    err(rules.count("b26_kai_immune == 1") == 2 and rules.count("b26_kai_immune == 0") == 2,
        "rules.ink kai_immune readers want x2/x2, got %d/%d"
        % (rules.count("b26_kai_immune == 1"), rules.count("b26_kai_immune == 0")))
    err("b26_imp_kai_surge" not in p5_region and "b26_imp_kai_screen" not in p5_region,
        "rules.ink P5 region improved surge/screen flags want 0 readers (flags-only per ruling D)")
    err("=== combat_win_branch" not in rules and "=== combat_temp" not in rules
        and "=== combat_threshold" not in rules and "=== combat_capped" not in rules
        and "=== combat_surprise" not in rules and "=== combat_rnt_trap" not in rules,
        "rules.ink variant knots want 0 (lean clone; 0 chunk callers asserted below)")
    err(rules.count("-> b26_offer_laumspur ->") == 1,
        "rules.ink laumspur win-exit offer want x1, got %d"
        % rules.count("-> b26_offer_laumspur ->"))
    err("b26_drink_laumspur_potion()" in p5_region,
        "rules.ink offer tunnel must use the B26 Laumspur Potion helper (not toolkit Herbs)")

    # ---- chunk audits: setters / calls / shapes ---------------------
    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    err(setter_sids("~ b26_kai_immune = 1") == F3,
        "kai_immune setters want %s, got %s" % (F3, setter_sids("~ b26_kai_immune = 1")))
    err(setter_sids("~ b26_no_psychic = 1") == TOMB,
        "no_psychic setters want %s, got %s" % (TOMB, setter_sids("~ b26_no_psychic = 1")))
    err(setter_sids("~ b26_ignore_eloss_rounds = 2") == INVULN,
        "ignore_eloss_rounds=2 setters want %s, got %s" % (INVULN, setter_sids("~ b26_ignore_eloss_rounds = 2")))
    err(setter_sids("~ b26_combat_cs_mod = 5") == ALLY,
        "combat_cs_mod=+5 setters want %s, got %s" % (ALLY, setter_sids("~ b26_combat_cs_mod = 5")))
    err(setter_sids("~ b26_underground = 1") == [ILLUMINATUS_SECT],
        "underground setters want [%d], got %s" % (ILLUMINATUS_SECT, setter_sids("~ b26_underground = 1")))
    for nm, want in (("Magnara", sorted(set(MAGNARA) | {MAGNARA_299})),
                     ("Raumas", RAUMAS)):
        frag = '{ b26_kai_weapon == "%s":' % nm
        err(setter_sids(frag) == want,
            "%s named blocks want %s, got %s" % (nm, want, setter_sids(frag)))
    err(all_chunks.count("~ b26_kai_named_delta = ") == 5,
        "named-delta setters bookwide want x5 (Magnara x3 + sect299 + Raumas x1), got %d"
        % all_chunks.count("~ b26_kai_named_delta = "))
    err(setter_sids("~ b26_kai_named_delta = 3") == sorted(set(MAGNARA) | {MAGNARA_299}),
        "named-delta +3 setters want %s, got %s"
        % (sorted(set(MAGNARA) | {MAGNARA_299}), setter_sids("~ b26_kai_named_delta = 3")))
    err(setter_sids("~ b26_kai_named_delta = 1") == RAUMAS,
        "named-delta +1 setters want %s, got %s" % (RAUMAS, setter_sids("~ b26_kai_named_delta = 1")))
    # Setters must precede the combat call in their knot.
    for sid in sorted(SETTERS):
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        for setter in SETTERS[sid]:
            first = setter.split("\n")[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call" % (sid, first[:40]))
    # Sect146 P4 spend stays before the P5 setter/call.
    k146 = tables.get(146, "")
    err(0 <= k146.find("fired146 =") < k146.find("~ b26_ignore_eloss_rounds = 2") < k146.find("-> combat("),
        "sect146 spend/setter/call order drift (P4 spend must precede P5 setter)")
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
    err("-> combat_temp(" not in all_chunks and "-> combat_threshold(" not in all_chunks
        and "-> combat_win_branch(" not in all_chunks and "-> combat_capped(" not in all_chunks
        and "-> combat_surprise(" not in all_chunks and "-> combat_rnt_trap(" not in all_chunks,
        "B26 chunks combat_* variant callers want 0 (all B26 shapes are plain combat() + setters/gated legs)")
    err(all_chunks.count("-> combat(") == 46,
        "chunk plain combat() calls want x46, got %d" % all_chunks.count("-> combat("))
    # Evade caller routing held.
    err('combat_result == "evaded"' in tables.get(136, "") and "-> sect205" in tables.get(136, "")
        and "-> sect345" in tables.get(136, ""),
        "sect136 evaded->205 / win->345 routing drift")
    for sid in TOMB:
        err('combat_result == "evaded"' in tables.get(sid, "") and "-> sect230" in tables.get(sid, "")
            and "-> sect110" in tables.get(sid, ""),
            "sect%d Tomb evaded->230 / win->110 routing drift" % sid)
    # Evade-deferred dests held (draft choices unchanged).
    for sid, (atk, evd) in sorted(EVADE_DEFERRED.items()):
        err(("-> sect%d" % atk) in tables.get(sid, "") and ("-> sect%d" % evd) in tables.get(sid, "")
            and "-> combat(" not in tables.get(sid, ""),
            "sect%d evade-deferred dests %d/%d drift" % (sid, atk, evd))
    # Win-rounds legs exact x13 pairs.
    for sid in sorted(WINROUNDS):
        for _old, new in _winround_lines(sid):
            err(new.strip() in tables.get(sid, ""),
                "sect%d win-rounds gated leg missing: %s" % (sid, new.strip()[:70]))
    # FP sects: no combat call, no setter, marker consumed.
    for sid in FP_IMMUNE:
        err("-> combat(" not in tables.get(sid, "") and "~ b26_kai_immune = 1" not in tables.get(sid, "")
            and "// P5: immunity consumed -- FP narrative" in tables.get(sid, ""),
            "sect%d FP immunity consumption drift" % sid)

    def ungated_targets(sid):
        out = []
        for ln in tables.get(sid, "").splitlines():
            s = ln.strip()
            if s.startswith("+") and not s.startswith("+ {"):
                m = re.search(r"-> sect(\d+)$", s)
                if m:
                    out.append(int(m.group(1)))
        return out

    # Complement stays open at the gated sect118.
    err(2 in ungated_targets(118),
        "sect118 do-not-possess complement want ungated 2, got %s" % ungated_targets(118))

    # ---- gate audit ---------------------------------------------------
    for sid, old_line, expr in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        if label == "Use it.":
            label = "Use your Kai Weapon Magnara."  # R1: P5-gated leg, named at gate time
        want = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        err(want in tables.get(sid, ""),
            "sect%d gated leg missing: %s" % (sid, want[:70]))
    err(len(LEGS) == 1 and [s for s, _o, _e in LEGS] == [118],
        "gate audit census drift: legs want exactly sect118 Magnara")
    for sid in (118,):
        err(bool(ungated_targets(sid)),
            "sect%d all legs gated (complement must stay open)" % sid)
    # Label audit on touched gate/shape sids (<=85, no sect digits, distinct).
    for sid in sorted({118} | set(WINROUNDS)):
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
    # Danger lock held: P4 locked danger_choices {} (0 legs bookwide);
    # the sect316->271 leg is now win-rounds-gated forced routing.
    danger_lines = [ln for t in tables.values() for ln in t.splitlines()
                    if ln.strip().startswith("+") and "(Danger!)" in ln]
    err(len(danger_lines) == 0,
        "(Danger!) choice lines bookwide want x0 (P4 lock {}), got %d" % len(danger_lines))
    err("+ {b26_win_rounds >= 5}" in tables.get(316, "") and "-> sect271" in tables.get(316, ""),
        "sect316 slow-win leg must be win-rounds-gated forced routing to 271")

    # ---- TODO consumption ---------------------------------------------
    counts = todo_counts(FULL, CHUNKS)
    err(sum(counts.values()) == 0,
        "TODO total want 0 after P5, got %s" % dict(counts))

    # ---- source censuses (fail-loud) ----------------------------------
    src_dir = source_dir()

    def want_sects(needle, want, label):
        got = source_sects_with(src_dir, needle)
        err(got == want, "source %s want %s got %s" % (label, want, got))

    want_sects("possess", POSSESS_CENSUS, "possess-word census x113 (gate-audit base)")
    want_sects("immune to mindblast (but not kai-surge)", F1, "F1 Mindblast-only census")
    want_sects("immune to all psychic attacks", [33, 50, 282, 340], "all-psychic-attacks census")
    want_sects("immune to all forms of psychic attack", [113, 328], "all-forms census")
    want_sects("not immune to its toxins", FP_IMMUNE, "FP toxins census")
    want_sects("you cannot evade", CANNOT_EVADE, "cannot-evade census")
    want_sects("after three rounds by turning", [136], "sect136 evade-3 census")
    want_sects("cease attacking the lid at any time", EVADE_ANYTIME, "Tomb evade-anytime census")
    want_sects("may not use any psychic attacks", TOMB, "Tomb no-psychic census")
    want_sects("unable to inflict any endurance loss", INVULN, "invulnerable-first-2 census")
    want_sects("add 5 to your combat skill for the duration", ALLY, "Leomin ally +5 census")
    want_sects("win this combat in three rounds or less",
               sorted(s for s, t in WINROUNDS.items() if t == 3), "win<=3 census")
    want_sects("win the combat in four rounds or longer",
               sorted(s for s, t in WINROUNDS.items() if t == 3), "win>=4 census")
    want_sects("win this combat in four rounds or less",
               sorted(s for s, t in WINROUNDS.items() if t == 4), "win<=4 census")
    want_sects("five rounds or longer",
               sorted(s for s, t in WINROUNDS.items() if t == 4), "win>=5 census")
    want_sects("magnara", [50, 118, 282, 340], "Magnara census")
    want_sects("raumas", RAUMAS, "Raumas census")
    want_sects("illuminatus", [ILLUMINATUS_SECT], "Illuminatus footnote census")
    want_sects("unique properties", [33, 50, 282, 299, 318, 340], "unique-properties census")
    for nm in ("spawnsmite", "alema", "sunstrike", "kaistar", "valiance",
               "ulnarias", "firefall"):
        want_sects(nm, [], "named Kai Weapon %s (want never-trigger)" % nm)
    want_sects("blindness", [], "blindness census (want none in B26)")
    want_sects("platinum", [], "Platinum census (want none in B26)")
    want_sects("sommerswerd", [], "Sommerswerd census (want none in B26)")
    want_sects("kai-ray", [], "Kai-ray census (want none in B26)")
    # Source leg targets for the shape sects.
    for sid, tgts in ((136, (205, 345)), (27, (230, 110)), (299, (230, 110)),
                      (118, (341, 299, 2)), (59, (212, 79)), (86, (273, 159)),
                      (173, (212, 79)), (241, (253, 52)), (245, (212, 79)),
                      (257, (273, 159)), (288, (212, 79))):
        t = maintext_of(src_dir, sid)
        for tg in tgts:
            err("[->%d]" % tg in t,
                "source sect%d target %d missing in maintext" % (sid, tg))
    for sid in sorted(WINROUNDS):
        t = maintext_of(src_dir, sid)
        for tg in (WIN_FAST[sid], WIN_SLOW[sid]):
            err("[->%d]" % tg in t,
                "source sect%d win-rounds target %d missing" % (sid, tg))
    # Gate-audit source sentence: sect118 Magnara possession-turn pairing.
    t118 = maintext_of(src_dir, 118)
    err("[->299]" in t118 and "magnara" in t118.lower(),
        "source sect118 gate sentence missing (Magnara ->299)")
    # Sect299 unique-properties sentence present; sect27 clone lacks it.
    err("unique properties" in maintext_of(src_dir, 299).lower()
        and "unique properties" not in maintext_of(src_dir, 27).lower(),
        "sect299/27 unique-properties asymmetry drift")
    # Sect318 footnote standing trigger sentence.
    t318 = maintext_of(src_dir, ILLUMINATUS_SECT).lower()
    err("underground" in t318 and "illuminatus" in t318
        and "add 7 to your combat skill instead of 5" in t318,
        "source sect318 Illuminatus footnote sentence missing")
    # Equipmnt Kai Weapon table printed totals (unique-property CS).
    eq_p = src_dir / "equipmnt.htm"
    if eq_p.exists():
        eq = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", eq_p.read_text(encoding="utf-8", errors="ignore"))))
        for frag, lab in (("versus rock or stone +8", "Magnara total +8"),
                          ("versus winged enemies +6", "Raumas total +6"),
                          ("when used underground +7", "Illuminatus total +7")):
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
