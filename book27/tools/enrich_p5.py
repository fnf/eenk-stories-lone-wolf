#!/usr/bin/env python3
"""P5 combat specials + formal gate audit for Book 27 (idempotent).

Re-derived for B27 from B27 source maintext + frontmatter (Dec 11;
see decisions.log p5-*). Mechanism mirrors book26/tools/enrich_p5.py
at HEAD (sect-side setters immediately before each combat call,
cleared at every clone exit by b27_clear_combat_flags, formal gate
audit) with every sect number/stat/target/amount B27-censused from
Materials XHTML maintext (27v sect files + equipmnt/discplnz).
Combat base stats (CS/END) are the P1-locked census and are NOT
changed here (draft call args verified exact per sect below, evade
args included); P2/P4 pre-combat blocks sit before the combat calls
and are preserved untouched (P5 setters/offer are inserted at the
call line; the sect326 bow narrative and the sect54 spend therefore
stay above their setters).

Psychic immunity, TWO B27 combat families (source combat-block
sentences; draft TODO(immunity) x4 consumed):
- F1 Mindblast-only-not-Kai-surge x3 sects97/126/315 (explicit
  "immune to Mindblast (but not Kai-surge and Kai-blast)" wording):
  immune_mb=1 at the call (draft arg already 1, kept). GM Mindblast
  +4 branch and retained Mindblast +2 blocked (both test immune_mb);
  Kai-surge +8 toggle stays open and retained Psi-surge stays open
  (psi_active Mindblast-precedence test fails open when
  immune_mb=1; B26 F1 precedent).
- F3 immune-to-all-psychic x1 sect338 ("immune to all psychic
  attacks", no "but not Kai-surge" clause): setter
  b27_kai_immune=1 sect-side before the call + immune_mb 0->1.
  Every psychic form blocked (B26 F3 form).
No player-no-psychic sect exists in B27 (no Tomb equivalent in the
combat11 census -- asserted by the source scan below), so no
no-psychic setter/reader is carried (lean clone).

Temp CS mods (draft TODO(temp-mods) x3 consumed):
- Companion support +2 x3 sects37/186/297 ("You may add +2 to your
  COMBAT SKILL for the duration of this fight/combat, for your
  companions/rangers are helping/supporting you"): sect-side flat
  b27_combat_cs_mod = 2 before the call, whole combat, cleared at
  every clone exit (B26 ally form; named-delta semantics: setters
  pre-call, deliberately NOT reset at clone entry).
No other B27 combat sect prints a CS mod (full combat11 sentence
scan asserted below): the clone timed gate and all other B25/B26
loss-modifier readers (ignore-eloss rounds, alt weapons, vest,
Illuminatus standing -- 0 B27 sects) stay absent (lean clone, no
inert readers carried).

Evade census (full combat11 + bookwide "evade" scan):
- Combat evade parameters x0: no combat11 sect prints an evade/flee
  sentence and every draft call already carries allow_evade=0 /
  evade_rounds=0 (asserted per sect in COMBAT_CALLS + source scan).
- Evade-deferred x1 sect347 (TODO(evade-deferred) consumed):
  pre-combat CHOICE legs, NOT a combat-tunnel evade -- the draft
  already codes both choices ungated per print (obey ->139 /
  try-to-evade ->306; no rounds numbers printed). Marker consumed
  with an audit comment, legs kept exactly as printed, no combat
  call here (B26 evade-deferred form). Sect306 is downstream
  routing only, not a combat11 block (no labelled combat of its
  own -- no call added anywhere).

Win-in-N-rounds x1 sect37 (source declaration; B26 form: plain
combat() call, clone records b27_win_rounds = the kill round, both
caller legs gated on it; dead exits precede the choices):
- win <=5 ->256 / win >=6 ->105. Round counting matches
  toolkit/clone semantics: round increments at loop top and
  win_rounds = round of the killing blow, so "win in five rounds
  or less" = win_rounds <= 5 (B26 ruling).

Kai Weapon NAMED triggers only (ruling C; equipmnt totals coded as
the extra over the +5 base via b27_kai_named_delta sect-side
conditional blocks keyed on the chosen-weapon name VAR set by the
P3 wizard; B27 has NO asterisk lifecycle, so no asterisk gate):
- Ulnarias (Sword, total +9 underwater) extra +4 x2 Sligza sects
  [97,315].
- Raumas (Broadsword, total +6 vs winged) extra +1 x1 sect126
  (winged-enemy leader). B26 Raumas form.
- Valiance (Sword, total +8 vs magicians/creatures born of magic)
  extra +3 x1 sect270 (sect print names the trigger for this
  combat; P4 handoff reader).
- The other six Kai Weapons (Spawnsmite/Alema/Sunstrike/Kaistar/
  Illuminatus/Firefall) have 0 B27 sect maintext hits (asserted
  fail-loud): never-trigger. Magnara occurs at sect106 ONLY as a
  NON-combat possession gate (coded at P2 on b27_kai_weapon:
  ->325 gated, ->154 kept open; verified here, no delta, no P5
  recode). Non-named Kai Weapons get the standard +5 base only
  (delta VAR stays 0).

Claw of Naar reader (P2 state b27_claw_kai_penalty, setters sects
46/122/248/323 = 2/1/1/2, at most one visitable per run -- P1/P2
censuses asserted here): the penalty permanently reduces the Kai
Weapon COMBAT SKILL bonus, so the Kai term in
b27_effective_cs is max(0, 5 + named_delta - claw_penalty)
(possession still cancels the unarmed -4; the bonus value itself
is floored at 0). RULING logged p5-claw; B26 has no equivalent
reader (0 B26 claw setters), so this is a B27 addition to the
clone term, not a clone deviation.

Omaldro (P2 state: dose pick sect305 x1, b27_omaldro_doses +
b27_swallow_omaldro/b27_omaldro_active; swallow choice was
P5-owned with no sect caller at P2): coded here as the B23/B25
Alether form -- a pre-combat offer tunnel b27_offer_omaldro
inserted before EVERY combat call (x11). The sect305 print
("when swallowed, +2 CS for the duration of one combat") gives
the player the swallow choice at combat time, not at pick time
(a dose is recorded to be kept, then swallowed when wanted);
drinking erases the dose via b27_swallow_omaldro() and sets
b27_omaldro_active, read as +2 CS in b27_effective_cs and
cleared at every combat exit (one-combat consumption). No sect
divert is added (tunnel ->-> returns), so the P4 danger/notice
locks and the graph are untouched.

Kai-surge/Kai-screen combat basics (discplnz/cmbtrulz): Kai-surge
+8 (cost 1 END/round, END>6 gate) toggle-on-if-held and GM
Mindblast +4 free exclusive, retained Psi-surge +4 (cost 2)
stacking with Kai-surge, retained Mindblast +2 fallback -- the
B26 clone toggle/priority form (b27_kai_active/b27_bonus_psychic).
Kai-screen prints no generic CS term in B27 (psychic-combat
fortress; no unless-possess sentence in any B27 combat).
Improved surge/screen tiers stay flags-only per ruling D (0 combat
readers of the improved kai-surge/screen flags, asserted).
Deliverance frontmatter combat save (+20 at END<=8) carried in
the clone loop once per adventure (B26 form; b27_deliverance_used
set on fire, cleared at creation resets -- enrich_p3's
reset_gear template carries the P5 combat-state clears added
with this pass, keeping the p3 reset-union audit green).

Weaponmastery terms (B27 frontmatter governs): discplnz basic
Weaponmastery is proficiency + bare-handed no-loss (no retained
numeric bonus printed in B27), so the retained term is the
unarmed-penalty cancel only; Grand Weaponmastery +5 with a
mastered melee weapon held (weapons LIST mastered type or Kai
Weapon type via b27_gwm_with_kai_type, P2 helper).

Formal gate audit (B26 P5 method, B27 census): the only named-Kai-
Weapon possession legs in B27 source are the three combat named
triggers above (coded as deltas, not legs) and the sect106
Magnara gate (P2-coded, verified here: gated ->325 leg present,
ungated ->154 complement kept open). No P5 leg gate is newly
coded in B27 (asserted: sect106 form held, sect347 legs held
ungated per print).

rules.ink: the P0 placeholder combat() stub is replaced (between
// P5 COMBAT markers, generated by this script) with the lean B27
clone: b27_clear_combat_flags, psychic helpers, weaponmastery
helpers, b27_effective_cs (Kai base/named - Claw penalty +
combat_cs_mod + Omaldro +2 + unarmed cancel), the post-combat
b27_offer_laumspur tunnel (B27 Laumspur doses +4 via
b27_drink_laumspur_potion; toolkit Herbs laumspur is unused in
B27 per P2 ruling), the pre-combat b27_offer_omaldro tunnel, and
the single combat() clone carrying win_rounds recording. No
combat_* variant knots are called from chunks (0 callers asserted
-- MC parser counts plain combat() forms, B26 chunk shape); no
engine edit (book-local wrapper only). Per-combat VARs clear at
every clone exit (win/dead/evaded) via b27_clear_combat_flags;
b27_win_rounds instead resets at clone entry (caller reads it
after return) and Kai-surge resets at clone entry (R3: surge
reset yes -- named-delta/combat_cs_mod deliberately NOT reset
here, their sect-side setters run before the call);
b27_deliverance_used is adventure-standing (never cleared in
combat, cleared at creation resets via the enrich_p3 template).

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B26 P2 norm); the rules section regenerates byte-identically
between its markers. Fails loudly (exit 1) if any anchor/census
drifts. TODO at P5: immunity4 + temp-mods3 + evade-deferred1 all
consumed -> 0.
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
BOOK27 = HERE.parent
FULL = BOOK27 / "build" / "full"
CHUNKS = book_paths(BOOK27).chunks
RULES = BOOK27 / "rules.ink"

MARKER = "// P5:"
RULES_BEGIN = "// P5 COMBAT BEGIN"
RULES_END = "// P5 COMBAT END"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, allow_evade, evade_rounds, draft immune_mb) per sect.
# CS/END are the P1-locked census (enrich_p1 EXPECTED_COMBAT_STATS);
# enemy names are the draft call names (game data).
COMBAT_CALLS = {
    33: ("Bhanarian Guards", 37, 40, 0, 0, 0),
    37: ("Bhanarian Roughriders", 38, 41, 0, 0, 0),
    97: ("Sligza", 49, 20, 0, 0, 1),
    126: ("Bavazanur Leader (Winged Agarashi)", 42, 40, 0, 0, 1),
    186: ("Parade Ground Guards", 36, 39, 0, 0, 0),
    270: ("Xanon Leader", 46, 42, 0, 0, 0),
    282: ("Bhanarian Guards & Gunners", 40, 40, 0, 0, 0),
    297: ("Bhanarian Bridge Guards", 32, 30, 0, 0, 0),
    315: ("Sligza", 49, 22, 0, 0, 1),
    326: ("Bhanarian Guards", 37, 40, 0, 0, 0),
    338: ("Captain Gildas (Psychically possessed)", 48, 40, 0, 0, 0),
}
COMBAT_SECTS = sorted(COMBAT_CALLS)

F1 = [97, 126, 315]          # Mindblast-only (but not Kai-surge/Kai-blast)
F3 = [338]                   # immune to all psychic attacks
COMPANION = [37, 186, 297]   # companion support +2 CS whole combat
ULNARIAS = [97, 315]         # delta +4 (equipmnt total +9 underwater)
RAUMAS = [126]               # delta +1 (equipmnt total +6 vs winged)
VALIANCE = [270]             # delta +3 (equipmnt total +8)
MAGNARA_GATE_SECT = 106      # non-combat possession gate (P2-coded; audit only)
OMALDRO_SECT = 305           # dose pick (P2-coded; offer tunnel is P5)
CLAW_PENALTY = {46: 2, 122: 1, 248: 1, 323: 2}  # P1/P2 census (setter form)
WINROUNDS = {37: 5}          # win <=5 ->256 / win >=6 ->105
WIN_FAST = {37: 256}
WIN_SLOW = {37: 105}
EVADE_DEFERRED = {347: (139, 306)}  # (obey dest, try-to-evade dest), ungated per print

OFFER_LINE = "-> b27_offer_omaldro ->\n"
OFFER_NOTE = ("// P5: Omaldro pre-combat swallow offer (generic service; "
              "sect305 print +2 CS for one combat, dose erased on swallow, "
              "active cleared at combat exit)\n")


def _named_block(name, delta):
    return ('{ b27_kai_weapon == "%s":\n'
            '    ~ b27_kai_named_delta = %d\n'
            '}\n') % (name, delta)


ULNARIAS_BLOCK = _named_block("Ulnarias", 4)
RAUMAS_BLOCK = _named_block("Raumas", 1)
VALIANCE_BLOCK = _named_block("Valiance", 3)

# Sect-side setters inserted immediately before the combat call
# (after the generic Omaldro offer line, B23 form).
SETTERS = {}
for _sid in F3:
    SETTERS[_sid] = ["~ b27_kai_immune = 1"]
for _sid in COMPANION:
    SETTERS.setdefault(_sid, []).append("~ b27_combat_cs_mod = 2")
for _sid in ULNARIAS:
    SETTERS.setdefault(_sid, []).append(ULNARIAS_BLOCK.rstrip("\n"))
for _sid in RAUMAS:
    SETTERS.setdefault(_sid, []).append(RAUMAS_BLOCK.rstrip("\n"))
for _sid in VALIANCE:
    SETTERS.setdefault(_sid, []).append(VALIANCE_BLOCK.rstrip("\n"))


def _win_labels(sid):
    return ("Win the combat in five rounds or less.",
            "Win the combat and it takes six rounds or more.")


def _winround_lines(sid):
    thr = WINROUNDS[sid]
    fast, slow = _win_labels(sid)
    fast_old = "+ [%s] **%s** -> sect%d\n" % (fast, fast, WIN_FAST[sid])
    fast_new = "+ {b27_win_rounds <= %d} [%s] **%s** -> sect%d\n" % (thr, fast, fast, WIN_FAST[sid])
    slow_old = "+ [%s] **%s** -> sect%d\n" % (slow, slow, WIN_SLOW[sid])
    slow_new = "+ {b27_win_rounds >= %d} [%s] **%s** -> sect%s\n" % (thr + 1, slow, slow, WIN_SLOW[sid])
    return [(fast_old, fast_new), (slow_old, slow_new)]


def _call_line(name, cs, end, allow, evade, immune):
    return '-> combat("%s", %d, %d, %d, %d, %d) ->' % (name, cs, end, allow, evade, immune)


def _special_notes(sid):
    notes = []
    if sid in F1:
        notes.append("// P5: Mindblast-only immunity (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n")
    if sid in F3:
        notes.append("// P5: immune to all psychic attacks (kai_immune setter below + immune_mb 0->1 at call)\n")
    if sid in COMPANION:
        notes.append("// P5: companion support +2 CS whole combat (combat_cs_mod=2 setter below)\n")
    if sid in ULNARIAS:
        notes.append("// P5: Ulnarias named trigger set below (equipmnt total +9 underwater, extra +4 over base)\n")
    if sid in RAUMAS:
        notes.append("// P5: Raumas named trigger set below (equipmnt total +6 vs winged, extra +1 over base)\n")
    if sid in VALIANCE:
        notes.append("// P5: Valiance named trigger set below (equipmnt total +8, extra +3 over base)\n")
    if sid in WINROUNDS:
        notes.append("// P5: win-rounds threshold routing (legs below gated on b27_win_rounds <=%d ->%d / >=%d ->%d)\n"
                     % (WINROUNDS[sid], WIN_FAST[sid], WINROUNDS[sid] + 1, WIN_SLOW[sid]))
    return notes


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        if sid in COMPANION:
            add(sid, ("str", "// TODO(temp-mods)\n",
                      "// P5: temp-mods consumed -- companion support +2 CS coded below (b27_combat_cs_mod=2 setter)\n"))
        if sid in F1:
            add(sid, ("str", "// TODO(immunity)\n",
                      "// P5: immunity consumed -- Mindblast-only family (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n"))
        elif sid in F3:
            add(sid, ("str", "// TODO(immunity)\n",
                      "// P5: immunity consumed -- immune-to-all-psychic family (kai_immune setter below + immune_mb 0->1 at call)\n"))
        immune_new = 1 if sid in F3 else immune
        head = ""
        for note in _special_notes(sid):
            head += note
        head += OFFER_NOTE + OFFER_LINE
        for setter in SETTERS.get(sid, []):
            head += setter + "\n"
        old_call = _call_line(name, cs, end, allow, evade, immune)
        new_call = _call_line(name, cs, end, allow, evade, immune_new)
        add(sid, ("str", old_call, head + new_call))

    # Evade-deferred sect347 (pre-combat choice legs, already coded).
    for sid, (obey, evd) in sorted(EVADE_DEFERRED.items()):
        add(sid, ("str", "// TODO(evade-deferred)\n",
                  "// P5: evade-deferred consumed -- pre-combat choice legs already coded (obey ->sect%d / try-to-evade ->sect%d draft choices kept ungated per print; no rounds numbers printed; no combat call here; NOT a combat-tunnel evade)\n" % (obey, evd)))

    # Win-rounds gates.
    for sid in sorted(WINROUNDS):
        pairs = _winround_lines(sid)
        for old, new in pairs:
            add(sid, ("str", old, new))
        add(sid, ("str", pairs[0][1],
                  "// P5: win-rounds threshold gates below (b27_win_rounds recorded by the clone; dead exits precede)\n"
                  + pairs[0][1]))
    return patches


PATCHES = build_patches()

# ---------------------------------------------------------------- rules
# Generated combat section (between markers in rules.ink). This is the
# book-local clone replacing the P0 placeholder; no engine edit.
COMBAT_SECTION = r'''// ---------- P5(B27): combat clone (replaces the P0 placeholder) ----------
// Lean B27 clone mirroring the B26 pattern (sect-side setters before
// the call, b27_clear_combat_flags at every exit, b27_win_rounds
// recorded at exit for caller routing). B27-live readers only:
// psychic immunity F1 (immune_mb arg) + F3 (b27_kai_immune setter),
// flat CS mod (b27_combat_cs_mod setter, companion sects37/186/297
// +2), named Kai deltas over the +5 base (b27_kai_named_delta
// setters: Ulnarias +4 sects97/315, Raumas +1 sect126, Valiance +3
// sect270), Claw of Naar permanent Kai-bonus penalty
// (b27_claw_kai_penalty setter sects46/122/248/323, read on the Kai
// term below), Omaldro +2 for one combat (b27_omaldro_active,
// swallowed via the pre-combat offer tunnel, cleared at exits),
// Grand Weaponmastery +5 / retained bare-handed cancel (no retained
// numeric term in B27 frontmatter), Kai-surge toggle +8 / GM
// Mindblast +4 / retained Psi-surge +4 / retained Mindblast +2
// (B26 priority form), Deliverance +20 once per adventure, and the
// post-combat Laumspur Potion tunnel (B27 doses, not toolkit Herbs).

VAR b27_kai_immune = 0 // P5(B27): enemy immune to ALL psychic forms this combat (F3 setter sect338; cleared at combat exits)
VAR b27_kai_named_delta = 0 // P5(B27): named Kai Weapon trigger extra over the +5 base (Ulnarias +4 / Raumas +1 / Valiance +3; sect-side conditional setters, cleared at combat exits)
VAR b27_combat_cs_mod = 0 // P5(B27): sect-side flat CS mod this combat (companion sects37/186/297 = 2; cleared at combat exits)
VAR b27_win_rounds = 0 // P5(B27): kill round recorded at clone exit (win-rounds caller legs read it after return; reset at clone entry, NOT cleared at exits)
VAR b27_kai_surge = 0 // P5(B27): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at combat exits)
VAR b27_kai_bonus = 8 // P5(B27): Kai-surge CS bonus (discplnz +8)
VAR b27_kai_cost = 1 // P5(B27): Kai-surge ENDURANCE cost per round (discplnz 1)
VAR b27_deliverance_used = 0 // P5(B27): Deliverance +20 emergency heal spent this adventure (discplnz once per 20 days; B26 once-per-adventure form; cleared at creation resets)

=== function b27_clear_combat_flags() ===
~ b27_kai_immune = 0
~ b27_kai_named_delta = 0
~ b27_combat_cs_mod = 0
~ b27_omaldro_active = 0
~ b27_kai_surge = 0
~ b27_kai_bonus = 8
~ b27_kai_cost = 1
~ return 1

=== function b27_kai_active(immune_mb) ===
// Kai-surge +8 toggle: GM KaiSurge held (toggle set at clone entry),
// END>6, enemy not F3-immune. The F1 immune_mb arg does NOT block
// Kai-surge ("but not Kai-surge").
{ b27_kai_surge == 0:
    ~ return 0
}
{ b27_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b27_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b27_psi_active(immune_mb) ===
// Retained Psi-surge (+4, cost 2/round in the clone): stacks with
// Kai-surge; when Kai-surge is inactive the GM Mindblast fallback
// (+4 free) keeps precedence (B26 form). Blocked by F3 immunity;
// F1 immune_mb leaves Psi-surge open.
{ b27_kai_immune == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b27_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b27_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b27_bonus_psychic(immune_mb) ===
// Priority (B26 clone form): Kai-surge toggle +8 AND retained
// Psi-surge +4 stack; else GM Kai-surge Mindblast +4 free (lesser
// form, exclusive with Kai-surge); else retained Psi-surge +4;
// else retained Mindblast +2 free (all Grand Masters retain the
// basic discipline). Surges need END>6; F3 kai_immune blocks every
// form; immune_mb blocks Mindblast forms only (GM +4 branch and
// retained +2 branch test it).
~ temp base = 0
{ b27_kai_active(immune_mb) == 1:
    ~ base = base + b27_kai_bonus
    { b27_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b27_has_gm(KaiSurge) == 1 and immune_mb == 0 and b27_kai_immune == 0:
    ~ base = 4
}
{ base == 0 and b27_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b27_kai_immune == 0:
    ~ base = 2
}
~ return base

=== function b27_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in the
// weapons LIST, or the Kai Weapon TYPE mastered
// (b27_gwm_with_kai_type, P2 helper). Bone Sword counts as a Sword
// type (toolkit WS rule; B26 gwm form).
{ weapons ? Axe and b27_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b27_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b27_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b27_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b27_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b27_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b27_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b27_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b27_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b27_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b27_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b27_gwm_with_kai_type() == 1:
    ~ return 1
}
~ return 0

=== function b27_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered melee weapon (discplnz /
// equipmnt). Retained Weaponmastery prints NO numeric term in B27
// frontmatter (proficiency + bare-handed no-loss only -- the cancel
// lives in b27_effective_cs), so no retained term is added here.
{ b27_has_gm(GrandWeaponmastery) == 1 and b27_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b27_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms are inert
// 0 in B27: disciplines LIST empty at wizard sync, no Shield/Silver
// grants; unarmed -4 applies when the weapons LIST is empty) plus
// the B27-live terms below. Kai Weapon +5 base while possessed
// (equipmnt; possession proxy, no wield state) plus the sect-side
// named delta, minus the permanent Claw of Naar penalty
// (b27_claw_kai_penalty, floored at 0 -- p5-claw ruling), plus the
// sect-side flat combat_cs_mod (companion support), plus the
// one-combat Omaldro +2 while b27_omaldro_active. The held Kai
// weapon (or retained Weaponmastery) cancels the toolkit unarmed
// -4 (exactly one +4: Kai cancel only without retained
// Weaponmastery, retained cancel otherwise -- B26 form).
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b27_bonus_weaponmastery()
~ cs = cs + b27_bonus_psychic(immune_mb)
~ temp kai_term = 0
{ b27_kai_weapon != "":
    ~ kai_term = 5 + b27_kai_named_delta - b27_claw_kai_penalty
    { kai_term < 0:
        ~ kai_term = 0
    }
}
~ cs = cs + kai_term
{ b27_combat_cs_mod != 0:
    ~ cs = cs + b27_combat_cs_mod
}
{ b27_omaldro_active == 1:
    ~ cs = cs + 2
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0:
    { b27_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { b27_kai_weapon != "" and b27_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== b27_offer_omaldro ===
// P5(B27): pre-combat Omaldro swallow offer (sect305 print: swallowed
// Omaldro boosts COMBAT SKILL by 2 for the duration of one combat).
// Drinking erases the dose via b27_swallow_omaldro (P2 helper) and
// sets b27_omaldro_active; the +2 is read in b27_effective_cs and
// cleared at every combat exit. Single-shot knot (B23/B25 Alether
// offer form): the guards at entry cover the whole offer, so the
// offer is free when no dose is held or one is already active.
{ lw_dead == 1:
    ->->
}
{ b27_omaldro_doses <= 0:
    ->->
}
{ b27_omaldro_active == 1:
    ->->
}
+ [Swallow Omaldro.] **Swallow Omaldro.** ->
    ~ b27_swallow_omaldro()
    {""}**Swallowed Omaldro (+2 CS this combat). (END: {lw_end})**
    ->->
+ [Keep Omaldro.] **Keep Omaldro.** ->
    ->->

=== b27_offer_laumspur ===
// Post-combat offer (win exits tunnel here): B27 Laumspur Potion
// doses (+4 END each via b27_drink_laumspur_potion) and Klorva
// doses (+6 END each via b27_drink_klorva; R1: helper was 0-caller
// at landing, dose unusable -- B26 Ashexa-offer form). Toolkit
// Herbs laumspur is unused in B27 (P2 ruling). Guards mirror at
// entry and loop top (dead / full END / no Laumspur AND no Klorva
// doses).
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b27_laumspur_potions <= 0 and b27_klorva_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b27_laumspur_potions <= 0 and b27_klorva_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur Potion doses {b27_laumspur_potions}, Klorva doses {b27_klorva_doses}.**
+ { b27_laumspur_potions > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b27_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b27_klorva_doses > 0 } [Drink Klorva.] **Drink Klorva.** ->
    ~ temp kl_before = lw_end
    ~ b27_drink_klorva()
    {""}**Drank Klorva (+{lw_end - kl_before} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Round counting:
// round increments at loop top; b27_win_rounds = kill round, so
// "win in five rounds or less" reads win_rounds <= 5 (B27 sect37).
{ lw_dead == 1:
    ~ b27_win_rounds = 0
    ~ b27_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b27_win_rounds = 0
~ b27_kai_surge = 0
// R3: surge reset at entry (named-delta/combat_cs_mod NOT reset here -- their sect-side setters run before this call)
{ b27_has_gm(KaiSurge) == 1:
    ~ b27_kai_surge = 1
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
~ cs_now = b27_effective_cs(immune_mb)
~ ratio = b27_effective_cs(immune_mb) - ecs
~ kai_now = b27_kai_active(immune_mb)
~ psi_now = b27_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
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
    ~ kai_loss = b27_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b27_has_gm(Deliverance) == 1 and b27_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b27_deliverance_used = 1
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
    ~ b27_win_rounds = round
    ~ b27_clear_combat_flags()
    ~ combat_result = "win"
    -> b27_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b27_win_rounds = round
    ~ b27_clear_combat_flags()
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
    ~ b27_win_rounds = round
    ~ b27_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
'''

PLACEHOLDER = (
    "// ---------- P0 placeholder tunnels (required by draft/toolkit) ----------\n"
    "// combat(): draft-emitted tunnel signature; returns immediately.\n"
    "// The real combat clone is P5-owned (ruling C named triggers there).\n"
    "=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===\n"
    "// P0 placeholder TODO P5: no combat mechanics coded at P2.\n"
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
        j = text.index(RULES_END, i) + len(RULES_END) + 1  # R2: END searched after BEGIN
        text = text[:i] + section + text[j:]
    elif PLACEHOLDER in text:
        text = text.replace(PLACEHOLDER, section, 1)
    else:
        errors.append("rules.ink: neither P5 markers nor P0 placeholder block found")
        return text
    write_text(RULES, text)
    return text


def source_dir():
    """Materials subdir holding sect*.htm (B26 P5 pattern)."""
    cfg = json.loads((BOOK27 / "book.json").read_text(encoding="utf-8"))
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
    i = s.find("maintext")
    seg = s[i:] if i >= 0 else s
    j = seg.find("Table of Contents")
    t = seg[:j] if j >= 0 else seg
    t = re.sub(r'<a href="sect(\d+)\.htm"[^>]*>(.*?)</a>', r"\2 [->\1]", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def source_sects_with(src_dir, needle):
    return [n for n in range(1, 351) if needle in maintext_of(src_dir, n).lower()]


def source_combat_stats(src_dir):
    """{sid: (CS, END)} parsed from the labelled p.combat blocks."""
    out = {}
    for sid in range(1, 351):
        p = src_dir / ("sect%d.htm" % sid)
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8", errors="ignore")
        for bm in re.finditer(r'<p class="combat"[^>]*>(.*?)</p>', s, flags=re.S):
            plain = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", bm.group(1))))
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
                              draft_hint="run draft.py --book 27 first (then enrich_p1..p4)")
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

    print(f"p5: patched={sorted(patched)} skipped={sorted(skipped)}")

    # ---- rules.ink P5 additions -------------------------------------
    p5_region = ""
    if RULES_BEGIN in rules and RULES_END in rules:
        _b5 = rules.index(RULES_BEGIN)
        p5_region = rules[_b5:rules.index(RULES_END, _b5)]
    err(bool(p5_region), "rules.ink P5 region missing")
    for var in ("b27_kai_immune", "b27_kai_named_delta", "b27_combat_cs_mod",
                "b27_win_rounds", "b27_kai_surge", "b27_deliverance_used"):
        err(rules.count("VAR %s = " % var) == 1,
            "rules.ink VAR %s want x1, got %d" % (var, rules.count("VAR %s = " % var)))
    err(rules.count("=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===") == 1,
        "rules.ink combat knot want x1 (placeholder replaced)")
    err(rules.count('~ combat_result = "win"\n->->') == 0,
        "rules.ink P0 placeholder stub must be gone")
    err(rules.count("=== function b27_clear_combat_flags() ===") == 1
        and rules.count("=== function b27_effective_cs(immune_mb) ===") == 1
        and rules.count("=== b27_offer_laumspur ===") == 1
        and rules.count("=== b27_offer_omaldro ===") == 1,
        "rules.ink P5 helpers want x1 each")
    clr = ""
    if "=== function b27_clear_combat_flags() ===" in rules:
        clr = rules[rules.index("=== function b27_clear_combat_flags() ==="):]
        clr = clr[:clr.index("~ return 1")]
    for var in ("b27_kai_immune", "b27_kai_named_delta", "b27_combat_cs_mod",
                "b27_omaldro_active", "b27_kai_surge"):
        err(("~ %s = 0" % var) in clr,
            "rules.ink clear_combat_flags missing ~ %s = 0" % var)
    err("~ b27_win_rounds = 0" not in clr and "~ b27_deliverance_used = 0" not in clr,
        "rules.ink clear_combat_flags must NOT clear win_rounds/deliverance")
    err(rules.count("~ b27_win_rounds = 0") == 3,
        "rules.ink win_rounds resets want x3 (clone entry + dead-entry + p3 reset_gear), got %d"
        % rules.count("~ b27_win_rounds = 0"))
    err(rules.count("~ b27_win_rounds = round") == 3,
        "rules.ink win_rounds records want x3 (win/dead/evaded exits), got %d"
        % rules.count("~ b27_win_rounds = round"))
    err(rules.count("~ b27_clear_combat_flags()") == 4,
        "rules.ink clear calls want x4 (dead-entry + win/dead/evaded exits), got %d"
        % rules.count("~ b27_clear_combat_flags()"))
    err(rules.count("b27_kai_immune == 1") == 2 and rules.count("b27_kai_immune == 0") == 2,
        "rules.ink kai_immune readers want x2/x2, got %d/%d"
        % (rules.count("b27_kai_immune == 1"), rules.count("b27_kai_immune == 0")))
    err(rules.count("b27_omaldro_active == 1") == 3,
        "rules.ink omaldro_active readers want x3 (P2 swallow-helper guard + effective_cs + offer guard), got %d"
        % rules.count("b27_omaldro_active == 1"))
    err("~ kai_term = 5 + b27_kai_named_delta - b27_claw_kai_penalty" in p5_region,
        "rules.ink Claw-penalty Kai term reader missing (p5-claw ruling form)")
    err("b27_imp_kai_surge" not in p5_region and "b27_imp_kai_screen" not in p5_region,
        "rules.ink P5 region improved surge/screen flags want 0 readers (flags-only per ruling D)")
    err("=== combat_win_branch" not in rules and "=== combat_temp" not in rules
        and "=== combat_threshold" not in rules and "=== combat_capped" not in rules
        and "=== combat_surprise" not in rules and "=== combat_rnt_trap" not in rules,
        "rules.ink variant knots want 0 (lean clone; 0 chunk callers asserted below)")
    err(rules.count("-> b27_offer_laumspur ->") == 1,
        "rules.ink laumspur win-exit offer want x1, got %d"
        % rules.count("-> b27_offer_laumspur ->"))
    err("b27_drink_laumspur_potion()" in p5_region,
        "rules.ink offer tunnel must use the B27 Laumspur Potion helper (not toolkit Herbs)")
    err("b27_swallow_omaldro()" in p5_region,
        "rules.ink Omaldro offer must use the P2 swallow helper")

    # ---- chunk audits: setters / calls / shapes ---------------------
    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    err(setter_sids("~ b27_kai_immune = 1") == F3,
        "kai_immune setters want %s, got %s" % (F3, setter_sids("~ b27_kai_immune = 1")))
    err(setter_sids("~ b27_combat_cs_mod = 2") == COMPANION,
        "combat_cs_mod=2 setters want %s, got %s" % (COMPANION, setter_sids("~ b27_combat_cs_mod = 2")))
    for nm, want in (("Ulnarias", ULNARIAS), ("Raumas", RAUMAS), ("Valiance", VALIANCE)):
        frag = '{ b27_kai_weapon == "%s":' % nm
        err(setter_sids(frag) == want,
            "%s named blocks want %s, got %s" % (nm, want, setter_sids(frag)))
    err(all_chunks.count("~ b27_kai_named_delta = ") == 4,
        "named-delta setters bookwide want x4 (Ulnarias x2 + Raumas + Valiance), got %d"
        % all_chunks.count("~ b27_kai_named_delta = "))
    err(setter_sids("~ b27_kai_named_delta = 4") == ULNARIAS,
        "named-delta +4 setters want %s, got %s" % (ULNARIAS, setter_sids("~ b27_kai_named_delta = 4")))
    err(setter_sids("~ b27_kai_named_delta = 1") == RAUMAS,
        "named-delta +1 setters want %s, got %s" % (RAUMAS, setter_sids("~ b27_kai_named_delta = 1")))
    err(setter_sids("~ b27_kai_named_delta = 3") == VALIANCE,
        "named-delta +3 setters want %s, got %s" % (VALIANCE, setter_sids("~ b27_kai_named_delta = 3")))
    # Setters + Omaldro offer must precede the combat call in their knot.
    for sid in COMBAT_SECTS:
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        err(0 <= knot.find(OFFER_LINE.strip()) < call_at,
            "sect%d Omaldro offer must precede the combat call" % sid)
        err(knot.count(OFFER_LINE.strip()) == 1,
            "sect%d Omaldro offer calls want x1, got %d" % (sid, knot.count(OFFER_LINE.strip())))
        for setter in SETTERS.get(sid, []):
            first = setter.split("\n")[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call" % (sid, first[:40]))
    err(all_chunks.count(OFFER_LINE.strip()) == len(COMBAT_SECTS),
        "chunk Omaldro offer calls want x%d (every combat), got %d"
        % (len(COMBAT_SECTS), all_chunks.count(OFFER_LINE.strip())))
    # Combat call tuples exact (stats P1-locked; immune arg per family;
    # evade args all 0 per source census).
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
        "B27 chunks combat_* variant callers want 0 (all B27 shapes are plain combat() + setters/gated legs)")
    err(all_chunks.count("-> combat(") == len(COMBAT_SECTS),
        "chunk plain combat() calls want x%d, got %d" % (len(COMBAT_SECTS), all_chunks.count("-> combat(")))
    # Win-rounds legs exact (sect37 only).
    for sid in sorted(WINROUNDS):
        for _old, new in _winround_lines(sid):
            err(new.strip() in tables.get(sid, ""),
                "sect%d win-rounds gated leg missing: %s" % (sid, new.strip()[:70]))
    # Evade-deferred dests held ungated (draft choices unchanged).
    for sid, (obey, evd) in sorted(EVADE_DEFERRED.items()):
        knot = tables.get(sid, "")
        err(("-> sect%d" % obey) in knot and ("-> sect%d" % evd) in knot
            and "-> combat(" not in knot,
            "sect%d evade-deferred dests %d/%d drift" % (sid, obey, evd))

        def _choice_line(k, tgt):
            for ln in k.splitlines():
                if ln.strip().startswith("+") and ("-> sect%d" % tgt) in ln:
                    return ln.strip()
            return ""
        err(not _choice_line(knot, obey).startswith("+ {")
            and not _choice_line(knot, evd).startswith("+ {"),
            "sect%d evade-deferred legs must stay ungated per print" % sid)
        err("// P5: evade-deferred consumed" in knot,
            "sect%d evade-deferred P5 marker missing" % sid)
        err("// TODO(evade-deferred)" not in knot,
            "sect%d evade-deferred TODO not consumed" % sid)
    # Sect106 Magnara gate held (P2-coded; P5 audit only, no recode).
    k106 = tables.get(MAGNARA_GATE_SECT, "")
    err('{b27_kai_weapon == "Magnara"}' in k106 and "-> sect325" in k106,
        "sect106 Magnara gated leg drift (P2 form want held)")
    err(any(ln.strip().startswith("+ [") and "-> sect154" in ln for ln in k106.splitlines()),
        "sect106 do-not complement want ungated ->154")
    # Claw penalty setters held (P2-coded; P5 reader only).
    for sid, n in sorted(CLAW_PENALTY.items()):
        err(("~ b27_claw_kai_penalty = %d" % n) in tables.get(sid, ""),
            "sect%d claw penalty setter =%d drift (P2 form want held)" % (sid, n))
    # Omaldro dose pick held (P2-coded sect305 tunnel).
    err("~ b27_omaldro_doses = 1" in tables.get(OMALDRO_SECT, ""),
        "sect305 Omaldro dose pick drift (P2 form want held)")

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

    want_sects("immune to mindblast (but not kai-surge", F1, "F1 Mindblast-only census")
    want_sects("immune to all psychic attacks", F3, "F3 all-psychic census")
    want_sects("you may add +2 to your combat skill", COMPANION, "companion +2 census")
    want_sects("ulnarias", ULNARIAS, "Ulnarias census")
    want_sects("raumas", RAUMAS, "Raumas census")
    want_sects("valiance", VALIANCE, "Valiance census")
    want_sects("magnara", [MAGNARA_GATE_SECT], "Magnara census (non-combat gate only)")
    want_sects("omaldro", [OMALDRO_SECT], "Omaldro census")
    want_sects("win the combat in five rounds or less", [37], "win<=5 census")
    want_sects("six rounds or more", [37], "win>=6 census")
    for nm in ("Spawnsmite", "Alema", "Sunstrike", "Kaistar", "Illuminatus", "Firefall"):
        want_sects(nm.lower(), [], "named Kai Weapon %s (want never-trigger)" % nm)
    evade_in_combat = [s for s in COMBAT_SECTS
                       if "evade" in maintext_of(src, s).lower()
                       or "flee" in maintext_of(src, s).lower()]
    err(evade_in_combat == [],
        "combat11 evade/flee source hits want [], got %s" % evade_in_combat)
    # Equipmnt unique-property totals (delta = total - 5 base).
    equip_path = src / "equipmnt.htm"
    equip = ""
    if equip_path.exists():
        equip = re.sub(r"\s+", " ", html.unescape(
            re.sub(r"<[^>]+>", " ", equip_path.read_text(encoding="utf-8", errors="ignore"))))
    for nm, total in (("Ulnarias", 9), ("Raumas", 6), ("Valiance", 8)):
        err(re.search(nm + r".{0,90}\+%d(?![0-9])" % total, equip) is not None,
            "equipmnt %s unique total +%d not found" % (nm, total))

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"p5: combat={len(COMBAT_SECTS)} offer_omaldro=x{len(COMBAT_SECTS)} "
          f"F1={F1} F3={F3} companion={COMPANION} "
          f"ulnarias={ULNARIAS}(+4) raumas={RAUMAS}(+1) valiance={VALIANCE}(+3) "
          f"winrounds={WINROUNDS} claw={CLAW_PENALTY} evade_deferred={EVADE_DEFERRED}")
    return 0


if __name__ == "__main__":
    sys.exit(main())