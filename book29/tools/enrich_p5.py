#!/usr/bin/env python3
"""P5 combat + combat-adjacent offers for Book 29 (idempotent).

Re-derived for B29 from B29 source XHTML maintext + frontmatter
(equipmnt/discplnz; Dec 12; see decisions.log p5-*). Mechanism
mirrors book28/tools/enrich_p5.py (sect-side setters immediately
before each combat call, cleared at every clone exit by
b29_clear_combat_flags, fail-loud source census) with every sect
number/stat/digit B29-censused. Combat base stats (CS/END) are
the P1-locked census and are NOT changed here (call args verified
exact per sect below, immune arg sect100 only). P2/P3/P4
pre-combat blocks sit before the combat calls and are preserved:
P5 blocks are inserted at the call line (onset spends first, then
entry losses/gains, the elixir offer tunnel, then the setters).

Combat calls: plain combat() x41 only (0 combat_* variants
asserted). Evade parameters x0 bookwide (allow_evade=0 /
evade_rounds=0 at all 41 calls; evade-word sects[157,324,347] are
pre-combat narration / single-round forms below, no evade tunnels).

Temp CS mods (draft TODO(temp-mods) x25 consumed; NO combat_temp
callers, all setters are the flat b29_combat_cs_mod form or the
censused conditional/round forms noted):
- flat whole-combat add-digit x4 {28:+6, 174:+6, 207:+6, 304:+6}
  and flat deduct-digit x4 {23:-4, 242:-4, 268:-4, 307:-4}.
- verb-only sect101: flat -2 (reduce-by-2 sentence) with the
  no-Kai/no-weapons/no-psychic suppress form (b29_suppress_terms
  + b29_psychic_mode=2 below).
- verb-only sect347: conditional +2 (Animal Mastery held) flat
  setter block.
- add-digit first-round x4 {83:+3, 161:+3, 296:+3, 328:+3}: the
  print limits the bonus to the first round only, coded as the
  b29_first_round_mod setter read by the clone at round 1 (NOT a
  whole-combat flat setter).
- add-digit surge-conditional x3 {100:+4, 121:+3, 256:+3}: the
  print grants the digits only via Kai-surge (sect100 partial
  resistance / sects121+256 immune-except-Kai-surge), coded as
  b29_psychic_mode=3 (Kai-surge-only) + b29_surge_bonus setters,
  NOT free flat CS to non-Kai-surge holders.
- verb-only sect131: companion form +5 from round 2
  (b29_round2_mod setter, clone reads at round>=2).

Named Kai triggers (ruling C; equipmnt unique-property totals
Spawnsmite +6 / Valiance +8, delta = total-5 over base):
sects[2,51,100,230,319] print either-or ("possess Spawnsmite or
Valiance ... add the unique bonus") -- coded as two
possession-gated conditional setter blocks keyed on the
b29_kai_weapon name VAR (Spawnsmite +1 / Valiance +3 into
b29_kai_named_delta, non-cumulative). The other eight table
names have 0 B29 maintext hits (asserted). Kai term in the clone
is possession-gated (reader checks b29_kai_weapon != "").

Psychic/immune verdicts (census below; B28 lean-clone method):
- sect100: immune to Mindblast (draft immune_mb=1 kept, blocks
  Mindblast forms in the generic reader) + partial resistance:
  Kai-surge-only +4 cost 1 (mode 3 + surge bonus 4). Kai-blast
  sentence LIVE (P6 amendment, decisions p5-kaiblast-ruling +
  p6-kaiblast-fix; supersedes the P5 inert coding -- imprvdsc
  Sun Lord tier print form asserted fail-loud in main: Sun Lord
  tier block, Kai-surge Sun Lords launch Kai-blast, cost 4,
  no other psychic form; sect100 window pick-only-1 / cost-4
  asserted). Entry choice leg at sect100 gated
  { b29_has_gm(KaiSurge) == 1 and b29_is_sun_lord() == 1 }
  (rank>=11 helper) vs ungated do-not-use leg: blast path rolls
  roll_rnt() x1 in sect100, damage = pick+1 (0=1, range 1-10),
  b29_foe_end_delta setter before the call (clone entry applies
  eend+delta to the foe END local; entry foe<=0 win branch),
  self -4 END loud with check_death -> game_over before combat,
  psychic mode 2 (no other psychic form); surge path keeps
  mode 3 + surge bonus 4 cost 1. Mutually exclusive; neither
  forced. No b29_kai_immune VAR (B28 precedent).
- sects121/256: immune to all psychic attack except Kai-surge:
  mode 3 + surge bonus 3; generic Mindblast/Psi-surge forms
  blocked by the mode reader. Draft immune_mb stays 0 (the
  exception is the point; mode reader carries the verdict).
- sect70: psychic combat, Kai/GWM weapon terms suppressed,
  improved Kai-surge +8 at no per-round END cost (mode 3 +
  surge cost 0; knot entered only via the Sun-Lord+ leg).
- sect116: psychic combat, weapon terms suppressed, retained
  Psi-surge +6 cost 2 (mode 1 + b29_psi_bonus 6).
- sect222: psychic combat, weapon terms suppressed, Kai-surge
  +8 cost 1 (mode 3, standard bonus/cost).
- sect101: no Kai/normal-weapon/psychic bonuses at all
  (suppress + mode 2), flat -2 above.
- All other combat sects: generic B28-form reader (Kai-surge
  +8 cost 1 with END>6 gate, GM Mindblast +4 fallback exclusive,
  retained Psi-surge stack, retained Mindblast +2 fallback).
- Malavan dose (shop prints): +2 when a psychic form yields a
  bonus (reader term, B27 Alether-offer form below).

Ignore forms (bookwide combat41 census):
- player-loss ignore (b29_ignore_lloss_rounds): sects28=1,
  83=1, 109=1, 158=1, 161=1, 174=2, 207=1, 296=1, 328=1.
- enemy-loss ignore (b29_ignore_eloss_rounds): sect54=1,
  sect257=2.
- sect54 surprise extra: +1 player loss in round 1 only
  (b29_r1_extra_lloss setter; clone round-1 reader).

Kai-weapon loss: sect257 "unable to use your Kai Weapon" x1
(bookwide without/lose-Kai-Weapon forms x0 elsewhere in
combat41): b29_kai_weapon_loss setter (Kai term + GWM bonus
suppressed that combat, possession VAR held, B28 form).

Win/abort round forms (clone records b29_win_rounds at exits,
resets at entry; B27 form):
- sect101: win <=6 ->294 / win >=7 ->136 (both legs gated).
- sect100: win <=6 ->312 / win >=7 ->50 (slow-win routing; the
  sect50 continuation stats are coded INSIDE this clone as the
  round-7 reader: foe END +5 permanent at round 7, foe CS +5
  round 7 only -- b29_r7_foe_end/b29_r7_foe_cs setters; sect50
  knot stays prose pass-through to sect276, combat41 lock held).
- sects66/265: win <=3 ->313; still engaged at round 4 start ->
  aborted exit (b29_abort_after_rounds=3) ->49.
- sects157/324: single-round combats (abort_after=1); legs by

  combat_result + b29_win_rounds==1 (kill) and round-1 loss

  comparison b29_r1_lloss vs b29_r1_eloss recorded by the clone.

- sects48/194 (R3): doomwolf single-round combats

  (abort_after=1); source prints kill-outright OR
  lower player loss -> win leg (48->141 / 194->283), higher

  player loss -> lose leg (48->32 / 194->315), with NO

  equal-loss leg printed; coded in the exact sects157/324

  form (win+win_rounds==1 / aborted lloss<=eloss -> win leg /

  aborted lloss>eloss -> lose leg). Equal losses with the

  doomwolf alive are unstated in source: R3 ruling adopts

  <= -> win leg (157-mirror partition, not-more = win-side),

  recorded in decisions.log r3-doomwolf.
- First-round-of-combat forms x0 beyond the censused set;
  capped-loss forms x0 bookwide in combat41 (asserted).

Undead/item readers (possession/sect-side forms, B28 item-term
method):
- Wardstone (sects128/241 prints: foe CS -3 vs undead while
  possessed): conditional b29_foe_cs_mod=-3 setter blocks at
  the x10 undead-foe sects[2,28,51,150,174,207,230,262,304,319].
- Kirusami (sect125 take print governs the carried weapon):
  held +1 player CS (suppress-gated reader) + double END damage
  vs undead + automatic -3 END in the first round used (clone
  round-1 reader). R1: sect119 transmutation sets
  b29_kirusami_enhanced (P2 sect-side setter): undead damage
  x3, round-1 cost 4 (cost applies in ALL combats when terms
  are active -- suppress_terms==0 gate, sects70/101/116/222
  excluded; damage mult stays undead-only, eloss<999 guard
  held; round prints show the actual multiplied amount).
- Eye of Agarash combat drains (P2 handoff census): sect60
  leach 1/round (b29_round_drain), sect100 Eye drain 1/round
  while carried (conditional setter), sect150 entry drain 4,
  post-win drains 3 at sects28/174/207/304 (win-gated blocks
  right after the call; Kai-screen cap 1 + Kenga Ring -1 forms
  mirror the P2 drain blocks). Sect342 Kirusami block form:
  rounds inflicting foe loss >3 deal +1 more (b29_big_hit_bonus).
- Entry losses/gains at combat knots (loud blocks at the call
  line, P2 drain shape): losses sects{2:1, 54:2, 70:5, 116:7,
  222:5, 230:4} unconditional + sect150 Eye form above; gain
  sect319 +3 capped. Sect51 variant carries no loss (asserted).

Combat-onset bow spends sects83(x2)/121(x1)/328(x2) (P4-deferred,
amounts per P4 census): loud 0-safe b29_use_arrow blocks
(fired-form, P4 erase_block shape) immediately before the P5
setters at those calls.

Elixir offer tunnel (pre-combat, B27 offer form adapted): the
head of every combat call tunnels to b29_offer_elixirs
(single-shot; Alether +2 CS this combat / Malavan +2 to a
yielding psychic form, shop-print forms sects43/105/185/199 +
Alether Berries sect226 same +2 form via the berries counter).
Swallowing consumes a dose and sets the active VAR (read in
b29_effective_cs / b29_bonus_psychic, cleared at exits).

Post-combat offer tunnel (win exits, B28 form): Laumspur (+4,
after-combat prints sects43/105/185/258 + equipmnt), Laumwort
(+2 anytime, sect185 print) and Oxydine (+2 anytime, sect185
print) via the P2 drink helpers, looping gather with full-END /
dead / no-dose guards (helpers carry the same guards).

Deliverance (discplnz: restore 20 at END<=8 in combat): clone
reader once per adventure (B27/B28 form; b29_deliverance_used
NOT cleared at combat exits, cleared at creation resets via the
P5 pass into the enrich_p3 reset template).

Terminal routing correction (decisions p4-routing-correction):
sect253 tail -> END replaced with -> game_over (prose verbatim,
BACK line sect350 only). Danger/notice re-census with death
set {253}: sole choice leg 35->253 ungated with its only
sibling (35->84) gated on Tazheng doses, so the B28 P4
live-ungated-sibling test fails -> notice bucket (entry warning
print at sect35, leg ungated/unmarked); danger_choices {} /
notice_texts {35: ...} locked in qa_config (audited below).

Reset split (B28-exact): the P5 VARs above are declared in the
P5 region; their creation-reset clears live in the enrich_p3
reset template (added with this pass, reset-union audit stays
green). Per-combat setter VARs are cleared at every clone exit
by b29_clear_combat_flags (win/dead/evaded/aborted/dead-entry);
the recorders b29_win_rounds/b29_r1_eloss/b29_r1_lloss reset at
clone entry (B27 form) and b29_deliverance_used is
adventure-standing (creation resets only).

rules.ink: the P0 stub between the P5 COMBAT markers is
replaced with the B29 clone: b29_clear_combat_flags, psychic
helpers (mode reader), weaponmastery helpers, b29_kai_term,
b29_effective_cs, b29_foe_term, the elixir + potion offer
tunnels, and the single combat() clone (ignore readers,
round mods, round drain, r7 reader, abort exit, win_rounds
recording). Splice is BEGIN..END-after-BEGIN with marker
exactly-once asserts. P2/P3/P4 regions untouched except the
enrich_p3 reset-template amendment noted above.

Idempotent: explicit ops skip knots containing `// P5:`; the
rules section regenerates byte-identically between markers.
Fails loudly if any anchor/census drifts. TODO temp-mods x25
consumed -> total TODO 0.
"""
import html
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK29 = HERE.parent
FULL = BOOK29 / "build" / "full"
CHUNKS = book_paths(BOOK29).chunks
RULES = BOOK29 / "rules.ink"

MARKER = "// P5:"
RULES_BEGIN = "// P5 COMBAT BEGIN"
RULES_END = "// P5 COMBAT END"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, immune_mb) per sect. CS/END are the P1-locked
# census (enrich_p1 EXPECTED_COMBAT_STATS); names are the draft call
# names. Draft tails are (cs,end,0,0,immune), immune 1 sect100 only.
COMBAT_CALLS = {
    2: ("Xaol the Necromancer (reconstructed undead, with Serpent Rod)", 50, 50, 0),
    23: ("Chagarashi Scout", 40, 40, 0),
    28: ("5 Nagah Ghouls", 45, 57, 0),
    48: ("Doomwolf", 30, 26, 0),
    51: ("Xaol the Necromancer (reconstructed undead, with Serpent Rod)", 50, 50, 0),
    54: ("Nagah Ghoul", 38, 38, 0),
    60: ("Klüz (armed with Zukgudrak)", 45, 42, 0),
    66: ("Large Chagarashi", 42, 37, 0),
    70: ("Spectral Entity", 45, 34, 0),
    83: ("Skarad", 41, 42, 0),
    100: ("Zashnor (in Ice Dragon form)", 54, 52, 1),
    101: ("Tkukoma Estuary", 34, 50, 0),
    109: ("Mooldor (wounded)", 34, 30, 0),
    116: ("Spectral Entity", 45, 40, 0),
    118: ("2 Skarada (in combat frenzy)", 45, 45, 0),
    121: ("Skarad Leader (wounded)", 42, 40, 0),
    131: ("Wounded Chagarashi", 38, 33, 0),
    150: ("Anseng (undead)", 48, 50, 0),
    157: ("Chagarashi Scout", 38, 38, 0),
    158: ("Mooldor", 36, 32, 0),
    161: ("Skarad", 42, 40, 0),
    174: ("5 Nagah Ghouls", 45, 57, 0),
    194: ("Doomwolf", 30, 26, 0),
    195: ("Chagarashi", 44, 40, 0),
    207: ("5 Nagah Ghouls", 45, 59, 0),
    222: ("Spectral Entity", 45, 38, 0),
    230: ("Xaol the Necromancer (reconstructed undead, with Serpent Rod)", 50, 50, 0),
    242: ("2 Chagarashi Scouts", 45, 45, 0),
    256: ("Skarad Leader (wounded)", 42, 40, 0),
    257: ("Doomwolf", 32, 30, 0),
    262: ("Nagah Ghouls", 44, 44, 0),
    265: ("Large Chagarashi", 42, 38, 0),
    268: ("2 Chagarashi Scouts", 45, 45, 0),
    296: ("Skarad", 41, 42, 0),
    304: ("5 Nagah Ghouls", 45, 60, 0),
    307: ("2 Chagarashi Scouts", 45, 45, 0),
    319: ("Xaol the Necromancer (reconstructed undead, with Serpent Rod)", 50, 50, 0),
    324: ("Chagarashi Scout (stunned)", 34, 36, 0),
    328: ("Skarad", 42, 40, 0),
    342: ("Klüz (armed with Zukgudrak)", 48, 48, 0),
    347: ("Wild Guanza Herd", 42, 38, 0),
}
COMBAT_SECTS = sorted(COMBAT_CALLS)

TEMP_FLAT = {28: 6, 174: 6, 207: 6, 304: 6,
             23: -4, 242: -4, 268: -4, 307: -4, 101: -2}
TEMP_ANIMAL = {347: 2}
FIRST_ROUND_MOD = {83: 3, 161: 3, 296: 3, 328: 3}
COMPANION_R2 = {131: 5}
TEMP_SECTS = sorted(list(TEMP_FLAT) + list(TEMP_ANIMAL)
                    + list(FIRST_ROUND_MOD) + list(COMPANION_R2)
                    + [2, 51, 70, 100, 116, 121, 222, 230, 256, 319])

IGNORE_LLOSS = {28: 1, 83: 1, 109: 1, 158: 1, 161: 1,
                174: 2, 207: 1, 296: 1, 328: 1}
IGNORE_ELOSS = {54: 1, 257: 2}
KAI_LOSS = [257]
R1_EXTRA = {54: 1}
ROUND_DRAIN = {60: 1}           # sect100 eye drain is conditional
BIG_HIT = [342]
SUPPRESS = [70, 101, 116, 222]
PSYCHIC_MODE = {70: 3, 100: 3, 101: 2, 116: 1, 121: 3, 222: 3, 256: 3}
SURGE_BONUS_SET = {100: 4, 121: 3, 256: 3}
SURGE_COST_SET = {70: 0}
PSI_BONUS_SET = {116: 6}
NAMED_SECTS = [2, 51, 100, 230, 319]
UNDEAD_FOE = [2, 28, 51, 150, 174, 207, 230, 262, 304, 319]
R7_SETTER = [100]               # foe END +5 @r7 permanent, foe CS +5 @r7 only
ABORT_AFTER = {66: 3, 265: 3, 157: 1, 324: 1, 48: 1, 194: 1}  # R3: +sects48/194 doomwolf one-round (decisions r3-doomwolf)
ONSET_SPEND = {83: 2, 121: 1, 328: 2}
ENTRY_LOSS = {2: 1, 54: 2, 70: 5, 116: 7, 222: 5, 230: 4}
EYE_ENTRY = {150: 4}
ENTRY_GAIN = {319: 3}
POSTWIN_EYE = {28: 3, 174: 3, 207: 3, 304: 3}

KSCREEN = "b29_has_gm(KaiScreen) == 1"
NOTICE_SUBSTR = "Without a dose of Tazheng"
OFFER_LINE = "-> b29_offer_elixirs ->\n"

P5_VARS = [
    "b29_combat_cs_mod", "b29_kai_named_delta", "b29_foe_cs_mod",
    "b29_foe_end_delta",
    "b29_ignore_eloss_rounds", "b29_ignore_lloss_rounds",
    "b29_kai_weapon_loss", "b29_suppress_terms", "b29_psychic_mode",
    "b29_surge_bonus", "b29_surge_cost", "b29_psi_bonus",
    "b29_kai_surge", "b29_first_round_mod", "b29_round2_mod",
    "b29_r1_extra_lloss", "b29_round_drain", "b29_abort_after_rounds",
    "b29_foe_undead", "b29_big_hit_bonus", "b29_r7_foe_cs",
    "b29_r7_foe_end", "b29_alether_active", "b29_malavan_active",
    "b29_win_rounds", "b29_karmo_active", "b29_karmo_snap",
    "b29_r1_eloss", "b29_r1_lloss",
    "b29_deliverance_used",
]
P5_VAR_INIT = {"b29_surge_bonus": "8", "b29_surge_cost": "1",
               "b29_psi_bonus": "4"}
# Setter VARs cleared at every clone exit (recorders + deliverance
# excluded by design; see docstring reset split).
CLEAR_VARS = [v for v in P5_VARS if v not in (
    "b29_win_rounds", "b29_r1_eloss", "b29_r1_lloss",
    "b29_deliverance_used", "b29_karmo_snap")]


def _named_block():
    return ('{ b29_kai_weapon == "Spawnsmite":\n'
            '    ~ b29_kai_named_delta = 1\n'
            '}\n'
            '{ b29_kai_weapon == "Valiance":\n'
            '    ~ b29_kai_named_delta = 3\n'
            '}\n')


NAMED_BLOCK = _named_block()
WARDSTONE_BLOCK = ('{ b29_has_wardstone == 1:\n'
                   '    ~ b29_foe_cs_mod = -3\n'
                   '}\n')


def _spend_block(sid):
    lines = ["// P5: combat-onset arrow spend (P4-deferred release "
             "narrated in this knot; 0-safe loud fired form)\n"]
    for i in range(ONSET_SPEND[sid]):
        var = "fired%d" % sid if i == 0 else "fired%db%d" % (sid, i)
        lines.append("~ temp %s = b29_use_arrow()\n" % var)
        lines.append("{ %s == 1:\n" % var)
        lines.append('    {""}**Fired 1 Arrow. Arrows: {b29_arrows}.**\n')
        lines.append("}\n")
        lines.append("{ %s == 0:\n" % var)
        lines.append('    {""}**Arrow not fired (no Bow or no Arrows). '
                     'Arrows: {b29_arrows}.**\n')
        lines.append("}\n")
    return "".join(lines)


def _entry_loss_block(sid, n):
    d = "loss%d" % sid
    return ("// P5: entry loss coded below (source digit censused at "
            "P5; loud actual + death routing)\n"
            + "~ temp %s = %d\n" % (d, n)
            + "~ lw_end = lw_end - %s\n" % d
            + "~ check_death()\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + '    {""}**Lost {%s} ENDURANCE. (END: {lw_end})**\n' % d
            + "}\n")


def _eye_block(sid, n, guard, death_routing):
    """P2 Eye-drain shape (Kai-screen cap 1 + Ring per-drain pick), guarded."""
    d = "drain%d" % sid
    out = ("// P5: Eye drain coded below (Kai-screen cap 1 per sect192 "
           "print; Kenga Ring per-drain pick 6-9 reduces 1; loud actual)\n"
           + "~ temp %s = %d\n" % (d, n)
           + "{ %s:\n" % guard
           + "    { %s and %s > 1:\n" % (KSCREEN, d)
           + "        ~ %s = 1\n" % d
           + "    }\n"
           + "    { b29_has_kenga_ring == 1 and %s > 0:\n" % d
           + "        ~ temp rring%d = roll_rnt()\n" % sid
           + "        {\"\"}**You pick {rring%d}.**\n" % sid
           + "        { rring%d >= 6:\n" % sid
           + "            ~ %s = %s - 1\n" % (d, d)
           + "            {\"\"}**Kenga Ring reduces the drain by 1 ENDURANCE.**\n"
           + "        }\n"
           + "        { rring%d <= 5:\n" % sid
           + "            {\"\"}**Kenga Ring has no effect.**\n"
           + "        }\n"
           + "    }\n"
           + "    ~ lw_end = lw_end - %s\n" % d
           + "    ~ check_death()\n")
    if death_routing:
        out += ("    {lw_dead:\n"
                "        -> game_over\n"
                "    }\n")
    out += ("    {lw_dead == 0:\n"
            '        {""}**Lost {%s} ENDURANCE. (END: {lw_end})**\n' % d
            + "    }\n"
            + "}\n")
    return out


def _entry_gain_block(sid, n):
    return ("// P5: entry gain coded below (source digit censused at "
            "P5; capped loud)\n"
            + "~ temp bef%d = lw_end\n" % sid
            + "{ lw_dead == 0:\n"
            + "    ~ lw_end = lw_end + %d\n" % n
            + "    { lw_end > lw_end_max:\n"
            + "        ~ lw_end = lw_end_max\n"
            + "    }\n"
            + '    {""}**Restored {lw_end - bef%d} ENDURANCE. '
              '(END: {lw_end})**\n' % sid
            + "}\n")


def _setters_for(sid):
    """Sect-side setter lines for sid (each ends with newline)."""
    out = []
    if sid in TEMP_FLAT:
        out.append("~ b29_combat_cs_mod = %d\n" % TEMP_FLAT[sid])
    if sid in TEMP_ANIMAL:
        out.append("{ b29_has_gm(AnimalMastery) == 1:\n"
                   "    ~ b29_combat_cs_mod = %d\n"
                   "}\n" % TEMP_ANIMAL[sid])
    if sid in FIRST_ROUND_MOD:
        out.append("~ b29_first_round_mod = %d\n" % FIRST_ROUND_MOD[sid])
    if sid in COMPANION_R2:
        out.append("~ b29_round2_mod = %d\n" % COMPANION_R2[sid])
    if sid in IGNORE_LLOSS:
        out.append("~ b29_ignore_lloss_rounds = %d\n" % IGNORE_LLOSS[sid])
    if sid in IGNORE_ELOSS:
        out.append("~ b29_ignore_eloss_rounds = %d\n" % IGNORE_ELOSS[sid])
    if sid in KAI_LOSS:
        out.append("~ b29_kai_weapon_loss = 1\n")
    if sid in R1_EXTRA:
        out.append("~ b29_r1_extra_lloss = %d\n" % R1_EXTRA[sid])
    if sid in ROUND_DRAIN:
        out.append("~ b29_round_drain = %d\n" % ROUND_DRAIN[sid])
    if sid == 100:
        out.append("{ b29_has_eye == 1:\n"
                   "    ~ b29_round_drain = 1\n"
                   "}\n")
    if sid in BIG_HIT:
        out.append("~ b29_big_hit_bonus = 1\n")
    if sid in SUPPRESS:
        out.append("~ b29_suppress_terms = 1\n")
    if sid in PSYCHIC_MODE:
        out.append("~ b29_psychic_mode = %d\n" % PSYCHIC_MODE[sid])
    if sid in SURGE_BONUS_SET:
        out.append("~ b29_surge_bonus = %d\n" % SURGE_BONUS_SET[sid])
    if sid in SURGE_COST_SET:
        out.append("~ b29_surge_cost = %d\n" % SURGE_COST_SET[sid])
    if sid in PSI_BONUS_SET:
        out.append("~ b29_psi_bonus = %d\n" % PSI_BONUS_SET[sid])
    if sid in NAMED_SECTS:
        out.append(NAMED_BLOCK)
    if sid in UNDEAD_FOE:
        out.append("~ b29_foe_undead = 1\n")
        out.append(WARDSTONE_BLOCK)
    if sid in R7_SETTER:
        out.append("~ b29_r7_foe_cs = 5\n~ b29_r7_foe_end = 5\n")
    if sid in ABORT_AFTER:
        out.append("~ b29_abort_after_rounds = %d\n" % ABORT_AFTER[sid])
    return out


def _temp_note(sid):
    forms = []
    if sid in TEMP_FLAT:
        forms.append("flat %d" % TEMP_FLAT[sid])
    if sid in TEMP_ANIMAL:
        forms.append("conditional +%d AnimalMastery" % TEMP_ANIMAL[sid])
    if sid in FIRST_ROUND_MOD:
        forms.append("first-round +%d" % FIRST_ROUND_MOD[sid])
    if sid in COMPANION_R2:
        forms.append("companion +%d from round 2" % COMPANION_R2[sid])
    if sid in NAMED_SECTS:
        forms.append("named-Kai either-or blocks")
    if sid in PSYCHIC_MODE:
        forms.append("psychic mode %d" % PSYCHIC_MODE[sid])
    if sid in SUPPRESS:
        forms.append("weapon-terms suppressed")
    return ("// P5: temp-mods consumed -- %s coded below "
            "(setters before the call, cleared at exit)\n"
            % ("; ".join(forms) if forms else "censused form"))


def _special_notes(sid):
    notes = []
    if sid in ONSET_SPEND:
        notes.append("// P5: combat-onset arrow spend x%d "
                     "(P4-deferred; loud fired-form block below "
                     "before the call)\n" % ONSET_SPEND[sid])
    if sid in TEMP_SECTS:
        notes.append(_temp_note(sid))
    if sid in IGNORE_LLOSS:
        notes.append("// P5: ignore player ENDURANCE losses first "
                     "%d round(s) (setter below, cleared at exit)\n"
                     % IGNORE_LLOSS[sid])
    if sid in IGNORE_ELOSS:
        notes.append("// P5: ignore enemy ENDURANCE losses first %d "
                     "round(s) (setter below, cleared at exit)\n"
                     % IGNORE_ELOSS[sid])
    if sid in KAI_LOSS:
        notes.append("// P5: fight without Kai Weapon this combat "
                     "(one-combat loss setter below; possession VAR "
                     "held, cleared at exit)\n")
    if sid in R1_EXTRA:
        notes.append("// P5: surprise +1 player loss in round 1 "
                     "only (setter below; clone round-1 reader)\n")
    if sid in ROUND_DRAIN or sid == 100:
        notes.append("// P5: per-round drain this combat (setter "
                     "below, cleared at exit)\n")
    if sid in BIG_HIT:
        notes.append("// P5: foe loss >3 deals +1 further foe loss "
                     "(setter below, cleared at exit)\n")
    if sid in NAMED_SECTS:
        notes.append("// P5: named Kai triggers either-or below "
                     "(equipmnt totals +6/+8, deltas +1/+3 over "
                     "base; possession-gated in reader)\n")
    if sid in UNDEAD_FOE:
        notes.append("// P5: undead foe (setter below: Kirusami "
                     "double-damage reader + Wardstone foe-CS "
                     "conditional block)\n")
    if sid in R7_SETTER:
        notes.append("// P5: round-7 continuation stats coded in "
                     "clone (foe END +5 permanent, foe CS +5 round "
                     "7 only; setters below)\n")
    if sid in ABORT_AFTER:
        notes.append("// P5: abort exit after round %d "
                     "(b29_abort_after_rounds setter below; legs "
                     "below gated on combat_result)\n"
                     % ABORT_AFTER[sid])
    if sid in POSTWIN_EYE:
        notes.append("// P5: post-win Eye drain coded after the "
                     "call (win-gated block below)\n")
    if sid == 100:
        notes.append("// P5: sect100 immune_mb=1 kept (Mindblast "
                     "blocked); Kai-surge-only +4 (mode 3) on surge "
                     "path; Kai-blast LIVE entry choice below "
                     "(gated KaiSurge+SunLord, roll x1, foe_end_delta "
                     "setter, -4 cost, mode 2 on blast path)\n")
    if sid in (121, 256):
        notes.append("// P5: immune except Kai-surge (mode 3 + "
                     "surge +3 below; Mindblast/Psi forms blocked "
                     "by mode reader)\n")
    return notes


def _call_line(sid):
    name, cs, end, immune = COMBAT_CALLS[sid]
    return '-> combat("%s", %d, %d, 0, 0, %d) ->' % (name, cs, end, immune)


BLAST_GATE = "b29_has_gm(KaiSurge) == 1 and b29_is_sun_lord() == 1"


def _blast100_head():
    """Sect100 Kai-blast entry choice (P6 amendment).

    Blast leg (gated BLAST_GATE) vs surge leg (ungated): mutually
    exclusive entry choice before the combat call; neither forced.
    Blast: roll_rnt() x1 in sect100, damage = pick with 0 counts
    as 1 (R1 parent ruling supersedes the P6 pick+1 form; fresh
    temp blast_pick100, never last_rnt -- the combat clone
    overwrites last_rnt every round),
    b29_foe_end_delta = -damage (clone entry reader), mode 2 (no
    other psychic form), loud pick/damage prints, self -4 loud
    with check_death -> game_over if the cost kills (combat must
    not start). Surge: mode 3 + surge bonus 4 (unchanged). Common
    setters (Eye drain, named deltas, r7) follow the fight100
    gather on both paths, before the call.
    """
    return (
        "// P5: sect100 Kai-blast entry choice (Sun Lord tier live "
        "form; blast XOR surge)\n"
        "+ { " + BLAST_GATE + " } [Use Kai-blast.] "
        "**Use Kai-blast.** -> blast100\n"
        "+ [Do not use Kai-blast.] **Do not use Kai-blast.** "
        "-> surge100\n"
        "- (blast100)\n"
        "    ~ temp blast_pick100 = roll_rnt()\n"
        "    ~ temp dmg100 = blast_pick100\n"
        "    { blast_pick100 == 0:\n"
        "        ~ dmg100 = 1\n"
        "    }\n"
        "    ~ b29_foe_end_delta = 0 - dmg100\n"
        "    ~ b29_psychic_mode = 2\n"
        '    {""}**Kai-blast pick {blast_pick100}, damage {dmg100}.**\n'
        "    ~ lw_end = lw_end - 4\n"
        "    ~ check_death()\n"
        "    {lw_dead:\n"
        '        {""}**Kai-blast cost 4 ENDURANCE. '
        '(END: {lw_end})**\n'
        "        -> game_over\n"
        "    }\n"
        '    {""}**Kai-blast cost 4 ENDURANCE. (END: {lw_end})**\n'
        "    -> fight100\n"
        "- (surge100)\n"
        "    ~ b29_psychic_mode = 3\n"
        "    ~ b29_surge_bonus = 4\n"
        "    -> fight100\n"
        "- (fight100)\n"
        "{ b29_has_eye == 1:\n"
        "    ~ b29_round_drain = 1\n"
        "}\n"
        + NAMED_BLOCK
        + "~ b29_r7_foe_cs = 5\n~ b29_r7_foe_end = 5\n"
    )


def _head_for(sid):
    head = "".join(_special_notes(sid))
    if sid in ONSET_SPEND:
        head += _spend_block(sid)
    if sid in ENTRY_LOSS:
        head += _entry_loss_block(sid, ENTRY_LOSS[sid])
    if sid in EYE_ENTRY:
        head += _eye_block(sid, EYE_ENTRY[sid], "b29_has_eye == 1", True)
    if sid in ENTRY_GAIN:
        head += _entry_gain_block(sid, ENTRY_GAIN[sid])
    head += "// P5: elixir offer before the call (Alether/Malavan " \
            "swallow choices; free when no doses held)\n" + OFFER_LINE
    if sid == 100:
        head += _blast100_head()
        return head
    for setter in _setters_for(sid):
        head += setter
    return head


# Win/abort/single-round post-combat leg patches (B27 form).
WIN_LEGS = {
    100: [("+ [Win this combat in 6 rounds or less.] "
           "**Win this combat in 6 rounds or less.** -> sect312\n",
           "+ {combat_result == \"win\" and b29_win_rounds <= 6} "
           "[Win this combat in 6 rounds or less.] "
           "**Win this combat in 6 rounds or less.** -> sect312\n"),
          ("+ [Do not continue.] **Do not continue.** -> sect50\n",
           "+ {combat_result == \"win\" and b29_win_rounds >= 7} "
           "[Win this combat in 7 rounds or more.] **Win this combat in 7 rounds or more.** -> sect50\n")],
    101: [("+ [Win your fight against the raging waters of the "
           "estuary in 6 rounds or less.] "
           "**Win your fight against the raging waters of the "
           "estuary in 6 rounds or less.** -> sect294\n",
           "+ {combat_result == \"win\" and b29_win_rounds <= 6} "
           "[Win your fight against the raging waters of the "
           "estuary in 6 rounds or less.] "
           "**Win your fight against the raging waters of the "
           "estuary in 6 rounds or less.** -> sect294\n"),
          ("+ [Win the fight in 7 rounds or more.] "
           "**Win the fight in 7 rounds or more.** -> sect136\n",
           "+ {combat_result == \"win\" and b29_win_rounds >= 7} "
           "[Win the fight in 7 rounds or more.] "
           "**Win the fight in 7 rounds or more.** -> sect136\n")],
    66: [("+ [Win the combat in 3 rounds or less.] "
          "**Win the combat in 3 rounds or less.** -> sect313\n",
          "+ {combat_result == \"win\" and b29_win_rounds <= 3} "
          "[Win the combat in 3 rounds or less.] "
          "**Win the combat in 3 rounds or less.** -> sect313\n"),
         ("+ [Do not calculate the outcome of this round. Instead.] "
          "**Do not calculate the outcome of this round. Instead.** "
          "-> sect49\n",
          "+ {combat_result == \"aborted\"} "
          "[Do not calculate the outcome of this round. Instead.] "
          "**Do not calculate the outcome of this round. Instead.** "
          "-> sect49\n")],
    265: [("+ [Win the combat in 3 rounds or less.] "
           "**Win the combat in 3 rounds or less.** -> sect313\n",
           "+ {combat_result == \"win\" and b29_win_rounds <= 3} "
           "[Win the combat in 3 rounds or less.] "
           "**Win the combat in 3 rounds or less.** -> sect313\n"),
          ("+ [Do not calculate the outcome of this round. Instead.] "
           "**Do not calculate the outcome of this round. Instead.** "
           "-> sect49\n",
           "+ {combat_result == \"aborted\"} "
           "[Do not calculate the outcome of this round. Instead.] "
           "**Do not calculate the outcome of this round. Instead.** "
           "-> sect49\n")],
    157: [("+ [Kill the Chagarashi in this single round of combat.] "
           "**Kill the Chagarashi in this single round of combat.** "
           "-> sect267\n",
           "+ {combat_result == \"win\" and b29_win_rounds == 1} "
           "[Kill the Chagarashi in this single round of combat.] "
           "**Kill the Chagarashi in this single round of combat.** "
           "-> sect267\n"),
          ("+ [Do not kill the Chagarashi outright with your single "
           "blow.] **Do not kill the Chagarashi outright with your "
           "single blow.** -> sect142\n",
           "+ {combat_result == \"aborted\" and b29_r1_lloss <= "
           "b29_r1_eloss} [Do not kill the Chagarashi outright with "
           "your single blow.] **Do not kill the Chagarashi "
           "outright with your single blow.** -> sect142\n"),
          ("+ [Lose more ENDURANCE points than the Chagarashi in "
           "this single round of combat.] **Lose more ENDURANCE "
           "points than the Chagarashi in this single round of "
           "combat.** -> sect88\n",
           "+ {combat_result == \"aborted\" and b29_r1_lloss > "
           "b29_r1_eloss} [Lose more ENDURANCE points than the "
           "Chagarashi in this single round of combat.] **Lose "
           "more ENDURANCE points than the Chagarashi in this "
           "single round of combat.** -> sect88\n")],
    324: [("+ [Kill the Chagarashi in this single round of combat.] "
           "**Kill the Chagarashi in this single round of combat.** "
           "-> sect267\n",
           "+ {combat_result == \"win\" and b29_win_rounds == 1} "
           "[Kill the Chagarashi in this single round of combat.] "
           "**Kill the Chagarashi in this single round of combat.** "
           "-> sect267\n"),
          ("+ [Do not kill the Chagarashi outright with your single "
           "blow.] **Do not kill the Chagarashi outright with your "
           "single blow.** -> sect142\n",
           "+ {combat_result == \"aborted\" and b29_r1_lloss <= "
           "b29_r1_eloss} [Do not kill the Chagarashi outright with "
           "your single blow.] **Do not kill the Chagarashi "
           "outright with your single blow.** -> sect142\n"),
          ("+ [Lose more ENDURANCE points than the Chagarashi in "
           "this single round of combat.] **Lose more ENDURANCE "
           "points than the Chagarashi in this single round of "
           "combat.** -> sect88\n",
           "+ {combat_result == \"aborted\" and b29_r1_lloss > "
           "b29_r1_eloss} [Lose more ENDURANCE points than the "
           "Chagarashi in this single round of combat.] **Lose "
           "more ENDURANCE points than the Chagarashi in this "
           "single round of combat.** -> sect88\n")],
    48: [("+ [If your loss of ENDURANCE points is lower than the number of points lost by.] **If your loss of ENDURANCE points is lower than the number of points lost by.** -> sect141\n",
           "+ {combat_result == \"win\" and b29_win_rounds == 1} [Kill the doomwolf in this single round of combat.] **Kill the doomwolf in this single round of combat.** -> sect141\n+ {combat_result == \"aborted\" and b29_r1_lloss <= b29_r1_eloss} [Do not kill the doomwolf outright with your single blow.] **Do not kill the doomwolf outright with your single blow.** -> sect141\n"),
          ("+ [Lose more ENDURANCE points than the doomwolf in this single round of combat.] **Lose more ENDURANCE points than the doomwolf in this single round of combat.** -> sect32\n",
           "+ {combat_result == \"aborted\" and b29_r1_lloss > b29_r1_eloss} [Lose more ENDURANCE points than the doomwolf in this single round of combat.] **Lose more ENDURANCE points than the doomwolf in this single round of combat.** -> sect32\n")],
    194: [("+ [If your loss of ENDURANCE points is lower than the number of points lost by.] **If your loss of ENDURANCE points is lower than the number of points lost by.** -> sect283\n",
           "+ {combat_result == \"win\" and b29_win_rounds == 1} [Kill the doomwolf in this single round of combat.] **Kill the doomwolf in this single round of combat.** -> sect283\n+ {combat_result == \"aborted\" and b29_r1_lloss <= b29_r1_eloss} [Do not kill the doomwolf outright with your single blow.] **Do not kill the doomwolf outright with your single blow.** -> sect283\n"),
          ("+ [Lose more ENDURANCE points than the doomwolf in this single round of combat.] **Lose more ENDURANCE points than the doomwolf in this single round of combat.** -> sect315\n",
           "+ {combat_result == \"aborted\" and b29_r1_lloss > b29_r1_eloss} [Lose more ENDURANCE points than the doomwolf in this single round of combat.] **Lose more ENDURANCE points than the doomwolf in this single round of combat.** -> sect315\n")],
}


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid in COMBAT_SECTS:
        if sid in TEMP_SECTS:
            add(sid, ("str", "// TODO(temp-mods)\n", _temp_note(sid)))
        old_call = _call_line(sid)
        new_tail = _head_for(sid) + old_call
        if sid in POSTWIN_EYE:
            new_tail += "\n" + _eye_block(
                sid, POSTWIN_EYE[sid],
                'combat_result == "win" and b29_has_eye == 1', False)
        add(sid, ("str", old_call, new_tail))
    for sid, pairs in sorted(WIN_LEGS.items()):
        for _pair in pairs:
            add(sid, ("str",) + tuple(_pair))
        add(sid, ("str", pairs[0][1],
                  "// P5: win/abort round gates below "
                  "(b29_win_rounds / combat_result recorded by the "
                  "clone; dead exits precede)\n" + pairs[0][1]))
    # Sect35 entry notice (notice bucket: death leg ungated, sole
    # sibling gated; leg itself kept ungated/unmarked).
    add(35, ("str", "=== sect35 ===\n",
             "=== sect35 ===\n"
             "// P5: entry notice (death leg ->sect253 form; sibling "
             "->sect84 gated on Tazheng doses = notice bucket, B28 "
             "P4 method)\n"
             '{""}**Without a dose of Tazheng this course is '
             'death.**\n'))
    # Sect253 death-terminal routing correction.
    add(253, ("str",
              '**Press BACK: Save & exit, Rewind, or Restart.**\n'
              "-> END\n",
              "// P5: sect253 death terminal (routing correction; "
              "prose above kept verbatim, BACK line sect350 only)\n"
              "-> game_over\n"))
    return patches


PATCHES = build_patches()

# ---------------------------------------------------------------- rules
COMBAT_SECTION = r'''// ---------- P5(B29): combat clone (replaces the P0 stub) ----------
// B29 clone mirroring the B28 pattern (sect-side setters before
// the call, b29_clear_combat_flags at every exit). B29-live
// readers only: flat CS mod (b29_combat_cs_mod: add x4/deduct
// x4/sect101 -2/sect347 conditional +2), first-round mod
// (sects83/161/296/328), round-2 companion mod (sect131),
// ignore-player-loss rounds (sects28/83/109/158/161/174/207/
// 296/328), ignore-enemy-loss rounds (sects54/257), one-combat
// Kai-weapon loss (sect257), weapon-term suppression
// (sects70/101/116/222), psychic modes (0 generic / 1 Psi-only
// sect116 / 2 none sect101 / 3 Kai-only sects70/100/121/222/256
// with surge bonus-cost setters), named Kai deltas
// (Spawnsmite +1 / Valiance +3 either-or sects2/51/100/230/319,
// possession gated), foe-undead + Wardstone foe mod (sects
// 2/28/51/150/174/207/230/262/304/319), Kirusami +1 CS / double
// vs undead / -3 first-round price (sect125 take print),
// per-round drain (sects60/100), big-hit bonus (sect342),
// round-7 foe stats (sect100), abort exits (sects48/66/157/194/
// 265/324), win_rounds + round-1 loss recorders (B27 form; reset at
// entry, NOT cleared at exits), Alether/Malavan active terms
// (offer tunnel before every call), Deliverance +20 once per
// adventure, and the post-combat potion offer tunnel (Laumspur
// after-combat prints; Laumwort/Oxydine anytime prints). No
// immunity VAR is carried: sect100 Mindblast block rides the
// draft immune_mb=1 arg, sects121/256 ride psychic mode 3.
// Sect100 Kai-blast (P6 amendment): sect-side b29_foe_end_delta
// setter (=-damage, blast path only) applied at clone entry as
// eend+delta; entry foe<=0 is a win exit (win_rounds=0).

VAR b29_combat_cs_mod = 0 // P5(B29): sect-side flat CS mod this combat (cleared at exits)
VAR b29_kai_named_delta = 0 // P5(B29): named Kai trigger extra over +5 base (Spawnsmite +1 sects2/51/100/230/319 / Valiance +3 same sects; conditional setters, cleared at exits)
VAR b29_foe_cs_mod = 0 // P5(B29): sect-side foe CS mod this combat (Wardstone -3 conditional setters at undead sects; cleared at exits)
VAR b29_foe_end_delta = 0 // P5(B29): sect-side foe END offset this combat (sect100 Kai-blast -damage setter; clone entry applies eend+delta; cleared at exits)
VAR b29_ignore_eloss_rounds = 0 // P5(B29): enemy ENDURANCE losses ignored first N rounds (sects54=1/257=2; cleared at exits)
VAR b29_ignore_lloss_rounds = 0 // P5(B29): player ENDURANCE losses ignored first N rounds (sects28/83/109/158/161/207/296/328=1, sect174=2; cleared at exits)
VAR b29_kai_weapon_loss = 0 // P5(B29): Kai Weapon unavailable this combat (sect257 setter; possession VAR held; cleared at exits)
VAR b29_suppress_terms = 0 // P5(B29): Kai/GWM/Kirusami weapon terms suppressed this combat (sects70/101/116/222 setters; cleared at exits)
VAR b29_psychic_mode = 0 // P5(B29): psychic reader mode (0 generic, 1 Psi-only sect116, 2 none sect101, 3 Kai-surge-only sects70/100/121/222/256; cleared at exits)
VAR b29_surge_bonus = 8 // P5(B29): Kai-surge CS bonus this combat (discplnz +8; sect setters 100->4, 121/256->3; restored at exits)
VAR b29_surge_cost = 1 // P5(B29): Kai-surge ENDURANCE cost per round (discplnz 1; sect70 improved form ->0; restored at exits)
VAR b29_psi_bonus = 4 // P5(B29): retained Psi-surge CS bonus (sect116 print +6 setter; restored at exits)
VAR b29_kai_surge = 0 // P5(B29): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at exits)
VAR b29_first_round_mod = 0 // P5(B29): CS mod in round 1 only (sects83/161/296/328 +3 setters; cleared at exits)
VAR b29_round2_mod = 0 // P5(B29): CS mod from round 2 (sect131 companion +5 setter; cleared at exits)
VAR b29_r1_extra_lloss = 0 // P5(B29): extra player loss in round 1 (sect54 surprise +1 setter; cleared at exits)
VAR b29_round_drain = 0 // P5(B29): player ENDURANCE drain per round (sect60 setter / sect100 Eye-conditional setter; cleared at exits)
VAR b29_abort_after_rounds = 0 // P5(B29): abort exit after this many calculated rounds (sects66/265=3, sects48/157/194/324=1 setters; 0 = none; cleared at exits)
VAR b29_foe_undead = 0 // P5(B29): foe is undead this combat (sect-side setters x10; Kirusami readers; cleared at exits)
VAR b29_big_hit_bonus = 0 // P5(B29): foe loss >3 deals +1 more (sect342 setter; cleared at exits)
VAR b29_r7_foe_cs = 0 // P5(B29): foe CS bonus in round 7 only (sect100 setter +5; cleared at exits)
VAR b29_r7_foe_end = 0 // P5(B29): foe END bonus added at round 7 (sect100 setter +5 permanent; cleared at exits)
VAR b29_alether_active = 0 // P5(B29): Alether/Alether-Berries dose swallowed for this combat (+2 CS; offer tunnel setter; cleared at exits)
VAR b29_malavan_active = 0 // P5(B29): Malavan dose swallowed for this combat (+2 to a yielding psychic form; offer tunnel setter; cleared at exits)
VAR b29_win_rounds = 0 // P5(B29): kill/last round recorded at clone exits (win/abort caller legs read it after return; reset at clone entry, NOT cleared at exits)
VAR b29_karmo_active = 0 // R1(B29): Karmo dose drunk (sect-side consume tunnel); clone entry doubles END for this combat only; cleared at exits
VAR b29_karmo_snap = 0 // R1(B29): pre-doubling END snapshot (restored at alive exits; reset at clone entry, NOT cleared at exits)
VAR b29_r1_eloss = 0 // P5(B29): round-1 enemy loss recorded (single-round caller legs sects48/157/194/324; reset at clone entry, NOT cleared at exits)
VAR b29_r1_lloss = 0 // P5(B29): round-1 player loss recorded (single-round caller legs sects48/157/194/324; reset at clone entry, NOT cleared at exits)
VAR b29_deliverance_used = 0 // P5(B29): Deliverance +20 emergency heal spent this adventure (discplnz; once-per-adventure form; NOT cleared at combat exits, cleared at creation resets)

=== function b29_clear_combat_flags() ===
// Clears every per-combat setter at every clone exit. NOT cleared
// here (by design): b29_win_rounds / b29_r1_eloss / b29_r1_lloss
// (recorded for caller legs; reset at clone entry) and
// b29_deliverance_used (adventure-standing; creation resets) and
// b29_karmo_snap (R1 restore snapshot; alive exits restore via
// b29_karmo_restore AFTER this clear, then zero it).
~ b29_combat_cs_mod = 0
~ b29_kai_named_delta = 0
~ b29_foe_cs_mod = 0
~ b29_foe_end_delta = 0
~ b29_ignore_eloss_rounds = 0
~ b29_ignore_lloss_rounds = 0
~ b29_kai_weapon_loss = 0
~ b29_suppress_terms = 0
~ b29_psychic_mode = 0
~ b29_surge_bonus = 8
~ b29_surge_cost = 1
~ b29_psi_bonus = 4
~ b29_kai_surge = 0
~ b29_first_round_mod = 0
~ b29_round2_mod = 0
~ b29_r1_extra_lloss = 0
~ b29_round_drain = 0
~ b29_abort_after_rounds = 0
~ b29_foe_undead = 0
~ b29_big_hit_bonus = 0
~ b29_r7_foe_cs = 0
~ b29_r7_foe_end = 0
~ b29_alether_active = 0
~ b29_malavan_active = 0
~ b29_karmo_active = 0
~ return 1

=== function b29_karmo_restore() ===
// R1(B29): undo the Karmo combat doubling (subtract the entry
// snapshot from the doubled pool, so combat gains/losses net
// through). Returns 1 iff the restore leaves LW dead (caller
// routes game_over); 0 when no doubling was active. Dead
// combat exits never call this (game_over anyway).
{ b29_karmo_snap > 0:
    ~ lw_end = lw_end - b29_karmo_snap
    ~ b29_karmo_snap = 0
    ~ check_death()
    { lw_end < 0:
        ~ lw_end = 0
    }
    {""}**Karmo ends. (END: {lw_end})**
    { lw_dead == 1:
        ~ return 1
    }
    ~ return 0
}
~ return 0

=== function b29_kai_active(immune_mb) ===
// Kai-surge toggle: GM KaiSurge held (toggle set at clone entry),
// END>6 (discplnz block). Modes 1 (Psi-only) and 2 (none) block
// Kai-surge outright; immune_mb never blocks Kai-surge (sect100
// partial resistance is the bonus-4 setter, sects121/256 the
// bonus-3 setter).
{ b29_psychic_mode == 2:
    ~ return 0
}
{ b29_psychic_mode == 1:
    ~ return 0
}
{ b29_kai_surge == 0:
    ~ return 0
}
{ b29_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b29_psi_active(immune_mb) ===
// Retained Psi-surge (+b29_psi_bonus, cost 2/round in the clone):
// mode 1 (sect116 print form) fires alone; generic mode 0 stacks
// with Kai-surge (B28 form); modes 2/3 block it (sect101 ban /
// Kai-only sects).
{ lw_end <= 6:
    ~ return 0
}
{ b29_psychic_mode == 1:
    ~ return 1
}
{ b29_psychic_mode != 0:
    ~ return 0
}
{ b29_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b29_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b29_bonus_psychic(immune_mb) ===
// Mode reader: 1 = Psi-surge print bonus (sect116 +6); 3 =
// Kai-surge-only at the sect-set bonus (sects70 +8/100 +4/
// 121+256 +3/222 +8); 2 = no psychic bonus (sect101); 0 =
// generic priority (Kai-surge toggle + retained Psi stack, else
// GM Mindblast +4 free, else retained Psi, else retained
// Mindblast +2; immune_mb blocks Mindblast forms only, sect100
// draft arg). Malavan active adds +2 when the form yields >0.
~ temp base = 0
{ b29_psychic_mode == 1:
    { b29_psi_active(immune_mb) == 1:
        ~ base = b29_psi_bonus
    }
}
{ b29_psychic_mode == 3:
    { b29_kai_active(immune_mb) == 1:
        ~ base = b29_surge_bonus
    }
}
{ b29_psychic_mode == 0:
    { b29_kai_active(immune_mb) == 1:
        ~ base = base + b29_surge_bonus
        { b29_psi_active(immune_mb) == 1:
            ~ base = base + b29_psi_bonus
        }
    }
    { base == 0 and b29_has_gm(KaiSurge) == 1 and immune_mb == 0:
        ~ base = 4
    }
    { base == 0 and b29_psi_active(immune_mb) == 1:
        ~ base = b29_psi_bonus
    }
    { base == 0 and immune_mb == 0:
        ~ base = 2
    }
}
{ b29_malavan_active == 1 and base > 0:
    ~ base = base + 2
}
~ return base

=== function b29_kai_term() ===
// Kai Weapon term: +5 base while possessed plus the sect-side
// named delta (Spawnsmite +1 / Valiance +3 either-or blocks),
// whole term 0 while suppressed (sects70/101/116/222) or the
// one-combat loss flag is set (sect257) -- possession VAR itself
// is held throughout. Floored at 0.
~ temp kai_term = 0
{ b29_suppress_terms == 0 and b29_kai_weapon != "" and b29_kai_weapon_loss == 0:
    ~ kai_term = 5 + b29_kai_named_delta
    { kai_term < 0:
        ~ kai_term = 0
    }
}
~ return kai_term

=== function b29_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in
// the weapons LIST, or the Kai Weapon TYPE mastered
// (b29_gwm_with_kai_type, P3 helper). Bone Sword counts as a
// Sword type (toolkit WS rule). Suppressed while the Kai weapon
// is one-combat-lost (B28 form; LIST legs stand in
// b29_bonus_weaponmastery only when not suppressed/lost).
{ weapons ? Axe and b29_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b29_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b29_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b29_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b29_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b29_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b29_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b29_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b29_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b29_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b29_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b29_kai_weapon_loss == 0 and b29_gwm_with_kai_type() == 1:
    ~ return 1
}
~ return 0

=== function b29_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered melee weapon held
// (discplnz/equipmnt). Suppressed entirely while weapon terms
// are suppressed (sects70/101/116/222 prints) or the Kai weapon
// is one-combat-lost (sect257, B28 form).
{ b29_suppress_terms == 1:
    ~ return 0
}
{ b29_kai_weapon_loss == 1:
    ~ return 0
}
{ b29_has_gm(GrandWeaponmastery) == 1 and b29_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b29_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms inert
// 0 in B29: disciplines LIST empty at wizard sync; unarmed -4
// applies when the weapons LIST is empty) plus the B29-live
// terms: GWM bonus, psychic mode bonus, Kai term, flat
// combat_cs_mod, Kirusami held +1 (sect125 take print;
// suppressed with the weapon terms), Alether active +2. The
// held Kai weapon (or retained Weaponmastery) cancels the
// toolkit unarmed -4 exactly once (B28 form; both legs
// suppressed while the Kai weapon is one-combat-lost).
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b29_bonus_weaponmastery()
~ cs = cs + b29_bonus_psychic(immune_mb)
~ cs = cs + b29_kai_term()
{ b29_combat_cs_mod != 0:
    ~ cs = cs + b29_combat_cs_mod
}
{ b29_has_kirusami == 1 and b29_suppress_terms == 0:
    ~ cs = cs + 1
}
{ b29_alether_active == 1:
    ~ cs = cs + 2
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and b29_kai_weapon_loss == 0:
    { b29_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { b29_kai_weapon != "" and b29_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== function b29_foe_term() ===
// Foe CS term for the clone ratio: the sect-side Wardstone
// conditional mod (b29_foe_cs_mod = -3 at undead sects while
// the Wardstone is possessed, sects128/241 prints). No floor.
~ temp foe_term = b29_foe_cs_mod
~ return foe_term

=== b29_offer_elixirs ===
// Pre-combat swallow offer (every combat call head tunnels
// here): Alether dose (+2 CS this combat via b29_alether_active;
// shop prints sects43/105/185/258 + Alether Berries sect226
// berries counter form) and Malavan dose (+2 to a yielding
// psychic form via b29_malavan_active; shop prints
// sects43/105/185/199). Single-shot knot (B27 offer form):
// entry guards cover the whole offer, so the offer is free
// when no dose is held or both forms are already active.
{ lw_dead == 1:
    ->->
}
{ b29_alether_doses <= 0 and b29_alether_berries <= 0 and b29_malavan_doses <= 0:
    ->->
}
{ b29_alether_active == 1 and b29_malavan_active == 1:
    ->->
}
+ { (b29_alether_doses > 0 or b29_alether_berries > 0) and b29_alether_active == 0 } [Swallow Alether.] **Swallow Alether.** ->
    { b29_alether_doses > 0:
        ~ b29_alether_doses = b29_alether_doses - 1
    - else:
        ~ b29_alether_berries = b29_alether_berries - 1
    }
    ~ b29_alether_active = 1
    {""}**Swallowed Alether (+2 CS this combat). (END: {lw_end})**
    ->->
+ { b29_malavan_doses > 0 and b29_malavan_active == 0 } [Swallow Malavan.] **Swallow Malavan.** ->
    ~ b29_malavan_doses = b29_malavan_doses - 1
    ~ b29_malavan_active = 1
    {""}**Swallowed Malavan (+2 psychic this combat). (END: {lw_end})**
    ->->
+ [Keep elixirs.] **Keep elixirs.** ->
    ->->

=== b29_offer_potions ===
// Post-combat offer (win exits tunnel here): Laumspur doses
// (+4 END each via b29_drink_laumspur_potion; after-combat
// prints sects43/105/185/258 + equipmnt), Laumwort doses (+2
// END each via b29_drink_laumwort; sect185 anytime print) and
// Oxydine doses (+2 END each via b29_drink_oxydine; sect185
// anytime print). Guards mirror at entry and loop top (dead /
// full END / no doses of any kind); helpers carry the same
// guards, so a full-END win never silently consumes.
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b29_laumspur_doses <= 0 and b29_laumwort_doses <= 0 and b29_oxydine_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b29_laumspur_doses <= 0 and b29_laumwort_doses <= 0 and b29_oxydine_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur doses {b29_laumspur_doses}, Laumwort doses {b29_laumwort_doses}, Oxydine doses {b29_oxydine_doses}.**
+ { b29_laumspur_doses > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b29_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b29_laumwort_doses > 0 } [Drink Laumwort.] **Drink Laumwort.** ->
    ~ temp lw_before = lw_end
    ~ b29_drink_laumwort()
    {""}**Drank Laumwort (+{lw_end - lw_before} END). (END: {lw_end})**
    -> loop
+ { b29_oxydine_doses > 0 } [Drink Oxydine.] **Drink Oxydine.** ->
    ~ temp ox_before = lw_end
    ~ b29_drink_oxydine()
    {""}**Drank Oxydine (+{lw_end - ox_before} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Foe CS is
// ecs + b29_foe_term() (+ round-7 bonus at round 7, sect100).
// Round counting: round increments at loop top; b29_win_rounds
// records the exit round (abort records the last calculated
// round); round-1 losses record into b29_r1_eloss/b29_r1_lloss
// after the ignore/multiplier adjustments. Abort exits fire at
// loop top before that round is calculated (sects48/66/157/194/
// 265/324// prints). Round-7 foe END bonus applies once at round 7
// (sect100/50 print).
{ lw_dead == 1:
    ~ b29_win_rounds = 0
    ~ b29_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b29_kai_surge = 0
~ b29_win_rounds = 0
~ b29_r1_eloss = 0
~ b29_r1_lloss = 0
// Surge reset at entry (named-delta/combat_cs_mod/foe_cs_mod/
// ignore/suppress/mode setters deliberately NOT reset here --
// their sect-side setters run before this call).
{ b29_has_gm(KaiSurge) == 1:
    ~ b29_kai_surge = 1
}
// R1(B29): Karmo dose drunk pre-combat doubles END for this
// combat only (source combat-duration form; snapshot VAR
// survives b29_clear_combat_flags, restored at alive exits).
// R2(B29): win exits restore BEFORE the potion offer
// (dead-restore -> game_over, no offer); abort/evade
// exits restore only, never offer.
~ b29_karmo_snap = 0
{ b29_karmo_active == 1:
    ~ b29_karmo_snap = lw_end
    ~ lw_end = lw_end * 2
    {""}**Karmo doubles your ENDURANCE for this combat. (END: {lw_end})**
}
~ temp karmo_rest = 0
~ temp foe_end = eend + b29_foe_end_delta
{ foe_end <= 0:
    {""}**Kai-blast damage fells {name}! (Foe END: 0)**
    ~ foe_end = 0
    ~ b29_win_rounds = 0
    ~ b29_clear_combat_flags()
    ~ combat_result = "win"
    // R2(B29): Karmo restore BEFORE the potion offer -- a
    // dead-restore routes game_over immediately, no offer.
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    -> b29_offer_potions ->
    ->->
}
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp foe_cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss_now = 0
~ temp extra_loss = 0
~ temp r7done = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b29_abort_after_rounds > 0 and round > b29_abort_after_rounds:
    ~ b29_win_rounds = round - 1
    ~ b29_clear_combat_flags()
    ~ combat_result = "aborted"
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    ->->
}
{ round == 7 and b29_r7_foe_end > 0 and r7done == 0:
    ~ foe_end = foe_end + b29_r7_foe_end
    ~ r7done = 1
    {""}**Zashnor END +{b29_r7_foe_end} (round 7). (Foe END: {foe_end})**
}
~ cs_now = b29_effective_cs(immune_mb)
{ round == 1 and b29_first_round_mod != 0:
    ~ cs_now = cs_now + b29_first_round_mod
}
{ round >= 2 and b29_round2_mod != 0:
    ~ cs_now = cs_now + b29_round2_mod
}
~ foe_cs_now = ecs + b29_foe_term()
{ round == 7 and b29_r7_foe_cs != 0:
    ~ foe_cs_now = foe_cs_now + b29_r7_foe_cs
}
~ ratio = cs_now - foe_cs_now
~ kai_now = b29_kai_active(immune_mb)
~ psi_now = b29_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b29_ignore_eloss_rounds > 0 and round <= b29_ignore_eloss_rounds:
    ~ eloss = 0
}
{ b29_big_hit_bonus == 1 and eloss > 3 and eloss < 999:
    ~ eloss = eloss + 1
}
{ b29_has_kirusami == 1 and b29_foe_undead == 1 and eloss > 0 and eloss < 999:
    { b29_kirusami_enhanced == 1:
        ~ eloss = eloss * 3
    }
    { b29_kirusami_enhanced == 0:
        ~ eloss = eloss * 2
    }
}
{ b29_ignore_lloss_rounds > 0 and round <= b29_ignore_lloss_rounds:
    ~ lloss = 0
}
{ round == 1:
    ~ b29_r1_eloss = eloss
    ~ b29_r1_lloss = lloss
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
~ extra_loss = 0
{ round == 1 and lw_dead == 0:
    { b29_r1_extra_lloss > 0:
        ~ extra_loss = extra_loss + b29_r1_extra_lloss
    }
    { b29_has_kirusami == 1 and b29_suppress_terms == 0:
        { b29_kirusami_enhanced == 1:
            ~ extra_loss = extra_loss + 4
        }
        { b29_kirusami_enhanced == 0:
            ~ extra_loss = extra_loss + 3
        }
    }
    { extra_loss > 0:
        ~ lw_end = lw_end - extra_loss
        ~ check_death()
    }
}
{ b29_round_drain > 0 and lw_dead == 0:
    ~ lw_end = lw_end - b29_round_drain
    ~ check_death()
}
~ psi_loss = 0
~ kai_loss_now = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss_now = b29_surge_cost
    ~ lw_end = lw_end - kai_loss_now
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b29_has_gm(Deliverance) == 1 and b29_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b29_deliverance_used = 1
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
{ auto == 1 and extra_loss > 0:
    {""}**First-round loss -{extra_loss}.**
}
{ auto == 1 and b29_round_drain > 0:
    {""}**Drain -{b29_round_drain}.**
}
{ auto == 1 and kai_loss_now > 0:
    {""}**Kai-surge -{kai_loss_now}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{foe_cs_now} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and extra_loss > 0:
    {""}**First-round loss -{extra_loss}.**
}
{ auto == 0 and b29_round_drain > 0:
    {""}**Drain -{b29_round_drain}.**
}
{ auto == 0 and kai_loss_now > 0:
    {""}**Kai-surge -{kai_loss_now}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b29_win_rounds = round
    ~ b29_clear_combat_flags()
    ~ combat_result = "win"
    // R2(B29): Karmo restore BEFORE the potion offer -- a
    // dead-restore routes game_over immediately, no offer.
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    -> b29_offer_potions ->
    ->->
}
{ lw_dead == 1:
    ~ b29_win_rounds = round
    ~ b29_clear_combat_flags()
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
    ~ b29_win_rounds = round
    ~ b29_clear_combat_flags()
    ~ combat_result = "evaded"
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    ->->
+ [Press on] **Press on** ->
    -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
'''


def rules_pass(errors):
    """Generate/replace the P5 combat section in rules.ink."""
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
    """Materials subdir holding sect*.htm."""
    cfg = json.loads((BOOK29 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


_MAIN_CACHE = {}


def maintext_of(src_dir, sid):
    """Stripped maintext of one source sect."""
    if sid in _MAIN_CACHE:
        return _MAIN_CACHE[sid]
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        _MAIN_CACHE[sid] = ""
        return ""
    txt = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
    seg = txt[m.end():] if m else txt
    for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                r"<footer>"):
        mm = re.search(pat, seg, re.I)
        if mm:
            seg = seg[:mm.start()]
    out = _strip_tags(seg)
    _MAIN_CACHE[sid] = out
    return out


def maintext_nc_of(src_dir, sid):
    """Maintext with labelled p.combat blocks stripped (P1 form)."""
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        return ""
    txt = p.read_text(encoding="utf-8", errors="ignore")
    txt = re.sub(r'<p class="combat"[^>]*>.*?</p>', " ", txt,
                 flags=re.S | re.I)
    m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
    seg = txt[m.end():] if m else txt
    for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                r"<footer>"):
        mm = re.search(pat, seg, re.I)
        if mm:
            seg = seg[:mm.start()]
    return _strip_tags(seg)


def source_sects_with(src_dir, needle, stripped=False):
    fn = maintext_nc_of if stripped else maintext_of
    return [n for n in range(1, 351) if needle in fn(src_dir, n).lower()]


def source_combat_stats(src_dir):
    """{sid: (CS, END)} parsed from the labelled p.combat blocks."""
    out = {}
    for sid in range(1, 351):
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
                              draft_hint="run draft.py --book 29 first (then enrich_p1..p4)")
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
        _e5 = rules.find(RULES_END, _b5)
        p5_region = rules[_b5:_e5] if _e5 >= 0 else ""
    err(bool(p5_region), "rules.ink P5 region missing")
    for var in P5_VARS:
        err(rules.count("VAR %s = " % var) == 1,
            "rules.ink VAR %s want x1, got %d"
            % (var, rules.count("VAR %s = " % var)))
    err(rules.count("=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===") == 1,
        "rules.ink combat knot want x1 (stub replaced)")
    err(rules.count('~ combat_result = "win"\n->->') == 0,
        "rules.ink P0 stub must be gone")
    err(rules.count("=== function b29_clear_combat_flags() ===") == 1
        and rules.count("=== function b29_effective_cs(immune_mb) ===") == 1
        and rules.count("=== function b29_kai_term() ===") == 1
        and rules.count("=== function b29_foe_term() ===") == 1
        and rules.count("=== function b29_bonus_psychic(immune_mb) ===") == 1
        and rules.count("=== b29_offer_elixirs ===") == 1
        and rules.count("=== b29_offer_potions ===") == 1,
        "rules.ink P5 helpers want x1 each")
    clr = ""
    if "=== function b29_clear_combat_flags() ===" in rules:
        _ci = rules.index("=== function b29_clear_combat_flags() ===")
        _cj = rules.find("~ return 1", _ci)
        clr = rules[_ci:_cj if _cj >= 0 else len(rules)]
    for var in CLEAR_VARS:
        init = P5_VAR_INIT.get(var, "0")
        err(("~ %s = %s" % (var, init)) in clr,
            "rules.ink clear_combat_flags missing ~ %s = %s" % (var, init))
    for var in ("b29_win_rounds", "b29_r1_eloss", "b29_r1_lloss",
                "b29_deliverance_used", "b29_karmo_snap"):
        err(("~ %s = 0" % var) not in clr,
            "rules.ink clear_combat_flags must NOT clear %s" % var)
    err(rules.count("~ b29_clear_combat_flags()") == 6,
        "rules.ink clear calls want x6 (dead-entry + aborted + "
        "win/dead/evaded exits + entry foe<=0 blast-kill win), got %d"
        % rules.count("~ b29_clear_combat_flags()"))
    err(rules.count("~ b29_win_rounds = round\n") == 3,
        "rules.ink win_rounds records want x3 (win/dead/evaded), got %d"
        % rules.count("~ b29_win_rounds = round\n"))
    err(rules.count("~ b29_win_rounds = round - 1") == 1,
        "rules.ink abort win_rounds record want x1")
    err(rules.count("~ b29_win_rounds = 0") == 4,
        "rules.ink win_rounds resets want x4 (dead-entry + clone "
        "entry + entry foe<=0 blast-kill + p3 reset), got %d"
        % rules.count("~ b29_win_rounds = 0"))
    err(rules.count("~ b29_r1_eloss = 0") == 2
        and rules.count("~ b29_r1_lloss = 0") == 2,
        "rules.ink r1 resets want x2 each (clone entry + p3 reset)")
    err("~ kai_term = 5 + b29_kai_named_delta" in p5_region,
        "rules.ink Kai-term reader missing (named-delta form)")
    err('b29_kai_weapon != "" and b29_kai_weapon_loss == 0' in p5_region,
        "rules.ink Kai-term possession+loss gate missing")
    err("b29_imp_kai_surge" not in p5_region
        and "b29_imp_kai_screen" not in p5_region
        and "b29_imp_deliverance" not in p5_region,
        "rules.ink P5 region improved-flag readers want 0 (flags-only)")
    err("=== combat_win_branch" not in rules
        and "=== combat_temp" not in rules
        and "=== combat_threshold" not in rules
        and "=== combat_capped" not in rules
        and "=== combat_surprise" not in rules
        and "=== combat_rnt_trap" not in rules,
        "rules.ink variant knots want 0 (lean clone)")
    err(rules.count("-> b29_offer_potions ->") == 2,
        "rules.ink potion win-exit offer want x2 (win exit + entry "
        "foe<=0 blast-kill exit), got %d"
        % rules.count("-> b29_offer_potions ->"))
    err(p5_region.count("~ karmo_rest = b29_karmo_restore()\n    { karmo_rest == 1:\n        -> game_over\n    }\n    -> b29_offer_potions ->") == 2
        and p5_region.count("-> b29_offer_potions ->\n    ~ karmo_rest = b29_karmo_restore()") == 0,
        "rules.ink R2 Karmo restore-before-offer drift (want "
        "restore->game_over->offer x2 win exits, offer-first x0)")
    for helper in ("b29_drink_laumspur_potion()",
                   "b29_drink_laumwort()", "b29_drink_oxydine()"):
        err(rules.count(helper) == 2,
            "rules.ink %s want x2 (def + tunnel caller), got %d"
            % (helper, rules.count(helper)))
    err("b29_has_kirusami == 1" in p5_region
        and "b29_has_wardstone == 1" not in p5_region,
        "rules.ink Kirusami reader missing / Wardstone must be "
        "sect-side setter only (no clone possession reader)")
    err("b29_ignore_eloss_rounds > 0 and round <= b29_ignore_eloss_rounds"
        in p5_region
        and "b29_ignore_lloss_rounds > 0 and round <= "
            "b29_ignore_lloss_rounds" in p5_region,
        "rules.ink ignore readers missing (eloss/lloss)")
    err("b29_abort_after_rounds > 0 and round > b29_abort_after_rounds"
        in p5_region, "rules.ink abort reader missing")
    err("KaiBlast" not in rules,
        "rules.ink KaiBlast token want 0 (no such discipline)")
    # Reset-union: every P5 VAR reset in the P3 reset span.
    _ra = rules.find("=== function b29_reset_gear() ===")
    _rb = rules.find("=== function b29_sync_new_discs() ===")
    _span = rules[_ra:_rb] if 0 <= _ra < _rb else ""
    for var in P5_VARS:
        init = P5_VAR_INIT.get(var, "0")
        err(("~ %s = %s" % (var, init)) in _span,
            "rules.ink reset span missing ~ %s = %s (P3 template "
            "amendment drift)" % (var, init))

    # ---- chunk audits: setters / calls / shapes ---------------------
    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    for sid, n in sorted(TEMP_FLAT.items()):
        err(sid in setter_sids("~ b29_combat_cs_mod = %d" % n),
            "sect%d flat temp setter %+d drift" % (sid, n))
    for n, want in ((6, [s for s in TEMP_FLAT if TEMP_FLAT[s] == 6]),
                    (-4, [s for s in TEMP_FLAT if TEMP_FLAT[s] == -4]),
                    (-2, [101])):
        err(setter_sids("~ b29_combat_cs_mod = %d" % n) == want,
            "combat_cs_mod=%d setters want %s, got %s"
            % (n, want, setter_sids("~ b29_combat_cs_mod = %d" % n)))
    err(setter_sids("~ b29_combat_cs_mod = 2") == [347],
        "combat_cs_mod=2 (Animal) setters want [347], got %s"
        % setter_sids("~ b29_combat_cs_mod = 2"))
    err(all_chunks.count("~ b29_combat_cs_mod =") == len(TEMP_FLAT) + 1,
        "flat cs_mod setters bookwide want x%d, got %d"
        % (len(TEMP_FLAT) + 1, all_chunks.count("~ b29_combat_cs_mod =")))
    err(setter_sids("{ b29_has_gm(AnimalMastery) == 1:") == [347],
        "sect347 Animal conditional gate drift")
    err(setter_sids("~ b29_first_round_mod = 3") == sorted(FIRST_ROUND_MOD),
        "first-round mod setters drift")
    err(setter_sids("~ b29_round2_mod = 5") == [131],
        "companion round-2 setter want [131]")
    err(setter_sids("~ b29_ignore_lloss_rounds = 1")
        == [s for s in sorted(IGNORE_LLOSS) if IGNORE_LLOSS[s] == 1]
        and setter_sids("~ b29_ignore_lloss_rounds = 2") == [174],
        "ignore-lloss setters drift")
    err(setter_sids("~ b29_ignore_eloss_rounds = 1") == [54]
        and setter_sids("~ b29_ignore_eloss_rounds = 2") == [257],
        "ignore-eloss setters want {54:1, 257:2}")
    err(setter_sids("~ b29_kai_weapon_loss = 1") == KAI_LOSS,
        "kai-loss setters want %s" % KAI_LOSS)
    err(setter_sids("~ b29_r1_extra_lloss = 1") == [54],
        "sect54 r1-extra setter drift")
    err(setter_sids("~ b29_round_drain = 1") == [60, 100],
        "round-drain setters want [60 (flat), 100 (Eye-conditional)]")
    err(setter_sids("~ b29_big_hit_bonus = 1") == BIG_HIT,
        "sect342 big-hit setter drift")
    err(setter_sids("~ b29_suppress_terms = 1") == SUPPRESS,
        "suppress setters want %s" % SUPPRESS)
    for mode in (1, 3):
        err(setter_sids("~ b29_psychic_mode = %d" % mode)
            == [s for s in sorted(PSYCHIC_MODE) if PSYCHIC_MODE[s] == mode],
            "psychic mode %d setters drift" % mode)
    err(setter_sids("~ b29_psychic_mode = 2") == [100, 101],
        "psychic mode 2 setters want [100 blast path, 101], got %s"
        % setter_sids("~ b29_psychic_mode = 2"))
    # Kai-blast (P6 amendment): gated entry choice at sect100 only,
    # roll x1 there, foe_end_delta setter there only before call,
    # loud pick/damage/cost prints, death routing before combat.
    err(setter_sids("b29_foe_end_delta = 0 - dmg100") == [100],
        "sect100 Kai-blast foe_end_delta setter want [100] only")
    err(tables.get(100, "").count("roll_rnt()") == 1
        and setter_sids("roll_rnt()") == sorted(
            [18, 20, 28, 29, 37, 38, 42, 46, 57, 75, 81, 86, 88, 91, 100,
             117, 120, 134, 136, 145, 150, 151, 159, 169, 174, 185, 189,
             200, 207, 210, 211, 228, 234, 235, 236, 260, 275, 287, 290,
             304, 323, 333, 339, 340]),  # R4 coded44 (sect72 roll relocated per-drain)
        "roll_rnt sects want coded44 incl sect100 blast roll x1 (R4)")
    err("+ { b29_has_gm(KaiSurge) == 1 and b29_is_sun_lord() == 1 } "
        "[Use Kai-blast.]" in tables.get(100, ""),
        "sect100 blast leg gate exact drift")
    err("~ temp blast_pick100 = roll_rnt()" in tables.get(100, "")
        and "~ temp dmg100 = blast_pick100" in tables.get(100, "")
        and "{ blast_pick100 == 0:" in tables.get(100, "")
        and "~ temp pick100 = roll_rnt()" not in tables.get(100, "")
        and tables.get(100, "").count("last_rnt") == 0
        and "Kai-blast pick {blast_pick100}, damage {dmg100}" in tables.get(100, "")
        and tables.get(100, "").count("Kai-blast cost 4 ENDURANCE.") == 2
        and 0 <= tables.get(100, "").find("b29_foe_end_delta = 0 - dmg100")
        < tables.get(100, "").find("-> combat("),
        "sect100 blast roll/damage/cost frags drift")
    err(p5_region.count("~ karmo_rest = b29_karmo_restore()") == 4
        and "=== function b29_karmo_restore() ===" in p5_region
        and "~ b29_karmo_active = 0" in clr
        and "~ b29_karmo_snap = lw_end" in p5_region
        and "~ lw_end = lw_end * 2" in p5_region
        and "**Karmo doubles your ENDURANCE for this combat." in p5_region,
        "rules.ink Karmo doubling/restore frags drift (want restore x4 alive exits)")
    err("~ eloss = eloss * 3" in p5_region
        and "~ eloss = eloss * 2" in p5_region
        and "~ extra_loss = extra_loss + 4" in p5_region
        and "~ extra_loss = extra_loss + 3" in p5_region
        and "{ b29_has_kirusami == 1 and b29_suppress_terms == 0:" in p5_region
        and "{ b29_has_kirusami == 1 and b29_foe_undead == 1 and eloss > 0 and eloss < 999:" in p5_region,
        "rules.ink Kirusami enhanced mult/cost frags drift")
    err(setter_sids("~ b29_surge_bonus = 4") == [100]
        and setter_sids("~ b29_surge_bonus = 3") == [121, 256]
        and setter_sids("~ b29_surge_cost = 0") == [70]
        and setter_sids("~ b29_psi_bonus = 6") == [116],
        "surge/psi bonus setters drift")
    err(setter_sids('{ b29_kai_weapon == "Spawnsmite":') == NAMED_SECTS
        and setter_sids('{ b29_kai_weapon == "Valiance":') == NAMED_SECTS,
        "named either-or blocks want %s" % NAMED_SECTS)
    err(all_chunks.count("~ b29_kai_named_delta =") == 2 * len(NAMED_SECTS),
        "named-delta setters bookwide want x%d"
        % (2 * len(NAMED_SECTS)))
    err(setter_sids("~ b29_foe_undead = 1") == UNDEAD_FOE,
        "foe-undead setters want %s" % UNDEAD_FOE)
    err(setter_sids("{ b29_has_wardstone == 1:") == UNDEAD_FOE,
        "Wardstone conditional blocks want %s" % UNDEAD_FOE)
    err(setter_sids("~ b29_r7_foe_cs = 5") == [100]
        and setter_sids("~ b29_r7_foe_end = 5") == [100],
        "sect100 r7 setters drift")
    for n, want in ((3, [66, 265]), (1, [48, 157, 194, 324])):
        err(setter_sids("~ b29_abort_after_rounds = %d" % n) == want,
            "abort setters =%d want %s" % (n, want))
    for sid, n in sorted(ENTRY_LOSS.items()):
        err(("~ temp loss%d = %d" % (sid, n)) in tables.get(sid, ""),
            "sect%d entry loss %d drift" % (sid, n))
    err("~ temp drain150 = 4" in tables.get(150, "")
        and "b29_has_eye == 1" in tables.get(150, ""),
        "sect150 Eye entry drain drift")
    err("~ temp bef319 = lw_end" in tables.get(319, ""),
        "sect319 entry gain drift")
    for sid in sorted(POSTWIN_EYE):
        err(("~ temp drain%d = %d" % (sid, POSTWIN_EYE[sid]))
            in tables.get(sid, "")
            and 'combat_result == "win" and b29_has_eye == 1'
            in tables.get(sid, ""),
            "sect%d post-win Eye drain drift" % sid)
    err(all_chunks.count("-> b29_offer_elixirs ->") == len(COMBAT_SECTS),
        "elixir offer calls want x%d, got %d"
        % (len(COMBAT_SECTS),
           all_chunks.count("-> b29_offer_elixirs ->")))
    # Onset spends: counts exact per sect; total sites = tx11 + onset.
    for sid, amt in sorted(ONSET_SPEND.items()):
        err(tables.get(sid, "").count("b29_use_arrow()") == amt,
            "sect%d onset spend want x%d, got %d"
            % (sid, amt, tables.get(sid, "").count("b29_use_arrow()")))
        err(("~ temp fired%d = b29_use_arrow()" % sid) in tables.get(sid, ""),
            "sect%d onset fired-form drift" % sid)
    _erase1 = [18, 74, 115, 134, 159, 198, 211, 234, 301, 331, 333]
    err(setter_sids("b29_use_arrow()")
        == sorted(_erase1 + list(ONSET_SPEND)),
        "b29_use_arrow sites want P4 erase x11 + onset x3, got %s"
        % setter_sids("b29_use_arrow()"))
    # Ordering: spend < entry < offer < setters < call; postwin after.
    for sid in COMBAT_SECTS:
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        err(0 <= call_at, "sect%d combat call missing" % sid)
        err(0 <= knot.find("-> b29_offer_elixirs ->") < call_at,
            "sect%d elixir offer must precede the call" % sid)
        for setter in _setters_for(sid):
            first = setter.strip().splitlines()[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call"
                % (sid, first[:40]))
        if sid in ONSET_SPEND:
            spend_at = knot.find("~ temp fired%d = b29_use_arrow()" % sid)
            offer_at = knot.find("-> b29_offer_elixirs ->")
            err(0 <= spend_at < offer_at < call_at,
                "sect%d onset spend must precede offer/setters/call"
                % sid)
        if sid in POSTWIN_EYE:
            drain_at = knot.find("~ temp drain%d" % sid)
            heal_at = knot.find("~ end_section_healing(1)")
            err(call_at < drain_at < heal_at,
                "sect%d post-win drain must sit after call, before "
                "healing(1)" % sid)
    # Combat call tuples exact (immune sect100 only; evade 0).
    call_re = re.compile(r'-> combat\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\) ->')
    for sid, (name, cs, end, immune) in sorted(COMBAT_CALLS.items()):
        knot = tables.get(sid, "")
        found = call_re.findall(knot)
        err(len(found) == 1,
            "sect%d combat calls want x1 got %d" % (sid, len(found)))
        if found:
            g = found[0]
            err((g[0], int(g[1]), int(g[2]), int(g[3]), int(g[4]),
                 int(g[5])) == (name, cs, end, 0, 0, immune),
                "sect%d combat tuple drift %s want (,%d,%d,0,0,%d)"
                % (sid, g, cs, end, immune))
    err("-> combat_temp(" not in all_chunks
        and "-> combat_threshold(" not in all_chunks
        and "-> combat_win_branch(" not in all_chunks
        and "-> combat_capped(" not in all_chunks
        and "-> combat_surprise(" not in all_chunks
        and "-> combat_rnt_trap(" not in all_chunks,
        "B29 chunks combat_* variant callers want 0")
    err(all_chunks.count("-> combat(") == len(COMBAT_SECTS),
        "chunk plain combat() calls want x%d, got %d"
        % (len(COMBAT_SECTS), all_chunks.count("-> combat(")))
    # Win/abort/single-round leg gates exact.
    leg_frags = {
        100: ['{combat_result == "win" and b29_win_rounds <= 6}',
              '{combat_result == "win" and b29_win_rounds >= 7}'],
        101: ['{combat_result == "win" and b29_win_rounds <= 6}',
              '{combat_result == "win" and b29_win_rounds >= 7}'],
        66: ['{combat_result == "win" and b29_win_rounds <= 3}',
             '{combat_result == "aborted"}'],
        265: ['{combat_result == "win" and b29_win_rounds <= 3}',
              '{combat_result == "aborted"}'],
        157: ['{combat_result == "win" and b29_win_rounds == 1}',
              'b29_r1_lloss <= b29_r1_eloss',
              'b29_r1_lloss > b29_r1_eloss'],
        324: ['{combat_result == "win" and b29_win_rounds == 1}',
              'b29_r1_lloss <= b29_r1_eloss',
              'b29_r1_lloss > b29_r1_eloss'],
        48: ['{combat_result == "win" and b29_win_rounds == 1}',
              'b29_r1_lloss <= b29_r1_eloss',
              'b29_r1_lloss > b29_r1_eloss'],
        194: ['{combat_result == "win" and b29_win_rounds == 1}',
              'b29_r1_lloss <= b29_r1_eloss',
              'b29_r1_lloss > b29_r1_eloss'],
    }
    for sid, frags in sorted(leg_frags.items()):
        for frag in frags:
            err(frag in tables.get(sid, ""),
                "sect%d win/abort leg gate %r missing" % (sid, frag))
    # Sect253 routing + sect350 held + sect35 notice.
    err(tables.get(253, "").count("-> game_over") == 1
        and tables.get(253, "").count("-> END") == 0
        and "Press BACK" not in tables.get(253, "")
        and "-> sect" not in tables.get(253, ""),
        "sect253 death terminal form drift (want ->game_over x1, "
        "->END x0, BACK x0, sect diverts x0)")
    err(tables.get(350, "").count("-> END") == 1
        and "Press BACK" in tables.get(350, ""),
        "sect350 victory form drift (want ->END x1 + BACK line held)")
    err(NOTICE_SUBSTR in tables.get(35, "")
        and "(Danger!)" not in tables.get(35, "")
        and "+ [Do not.] **Do not.** -> sect253" in tables.get(35, ""),
        "sect35 notice form drift (want notice print, leg open/"
        "unmarked)")

    # ---- TODO consumption -------------------------------------------
    counts = todo_counts(FULL, CHUNKS)
    err(sum(counts.values()) == 0,
        "TODO total want 0 after P5, got %s" % dict(counts))
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} "
          f"total={sum(counts.values())}")

    # ---- source census (fail-loud) ----------------------------------
    src = source_dir()
    want_stats = {s: (v[1], v[2]) for s, v in COMBAT_CALLS.items()}
    got_stats = source_combat_stats(src)
    err(got_stats == want_stats,
        "source combat CS/END census drift: got %s want %s"
        % (sorted(got_stats.items()), sorted(want_stats.items())))

    def low(sid):
        return maintext_of(src, sid).lower()

    def frag(sid, needle):
        err(needle in low(sid),
            "sect%d source fragment %r missing" % (sid, needle))

    # Flat add/deduct + verb-only digits.
    for sid in (28, 174, 207, 304):
        frag(sid, "add 6 points to your combat skill")
    for sid in (23, 242, 268, 307):
        frag(sid, "deduct 4 points from your combat skill")
    frag(101, "reduce your combat skill by 2 points")
    frag(101, "may not add any bonuses")
    frag(347, "add 2 to your combat skill")
    frag(347, "animal mastery")
    for sid in (83, 161, 296, 328):
        frag(sid, "add +3 to your combat skill in the first round")
        frag(sid, "ignore any endurance loss you sustain in the "
                  "initial round")
    frag(131, "joins you in this fight at the beginning of the "
              "second round")
    frag(131, "increase your combat skill by 5 points")
    # Ignore forms.
    frag(28, "ignore any endurance point losses you sustain in the "
             "first round")
    frag(174, "ignore any endurance point losses you sustain in the "
              "first 2 rounds")
    frag(207, "ignore any endurance point losses you sustain in the "
              "first round")
    for sid in (109, 158):
        frag(sid, "ignore any endurance losses you receive in the "
                  "first round of combat")
    frag(54, "should not be deducted from its endurance total")
    frag(54, "reduces your endurance by 1 in addition")
    frag(257, "ignore any endurance losses you inflict upon this "
              "enemy in the first two rounds")
    frag(257, "unable to use your kai weapon in this combat")
    # Psychic/immune prints.
    frag(100, "immune to mindblast")
    frag(100, "add 4 points to your combat skill at a cost of 1 "
              "endurance point per round")
    frag(100, "kai-blast")
    frag(100, "cost of 4 endurance points")
    frag(100, "pick only 1 number from the random number table")
    frag(100, "partial resistance to kai-surge and kai-blast")
    for sid in (121, 256):
        frag(sid, "immune to all forms of psychic attack except "
                  "kai-surge")
        frag(sid, "only add 3 to your combat skill")
    frag(70, "cannot add any bonuses to your combat skill")
    frag(70, "kai-surge will grant you a +8 bonus")
    frag(70, "no loss of endurance per round")
    frag(116, "psi-surge will grant you a +6 bonus")
    err(re.search(r"cost of -2 endurance per round", low(116)) is not None,
        "sect116 psi cost fragment missing")
    frag(222, "kai-surge will grant you a +8 bonus")
    err(re.search(r"cost of -1 endurance per round", low(222)) is not None,
        "sect222 kai-surge cost fragment missing")
    # Entry losses/gains + Eye forms.
    for sid, n in ((2, 1), (54, 2), (70, 5), (116, 7)):
        err(re.search(r"lose %d endurance" % n, low(sid)) is not None,
            "sect%d entry-loss digit %d missing" % (sid, n))
    for sid in (150, 230):
        err(re.search(r"lose \d endurance points", low(sid)) is not None,
            "sect%d entry-loss points form missing" % sid)
    frag(150, "lose 4 endurance points")
    frag(230, "lose 4 endurance points")
    err(re.search(r"lose 5 endurance", low(222)) is not None,
        "sect222 entry-loss digit missing")
    frag(319, "restore 3 endurance")
    for sid in (28, 174, 207, 304):
        frag(sid, "drains you of 3 endurance points")
    frag(60, "inflicts 1 endurance point of damage to you in every "
             "round")
    frag(100, "drains you of 1 endurance point per round")
    err(re.search(r"deduct a further .1 endurance", low(342)) is not None,
        "sect342 big-hit fragment missing")
    frag(342, "partially blocks")
    # Item prints (Wardstone / Kirusami take form governs).
    for sid in (128, 241):
        err(re.search(r"reduce your enemy.s combat skill by 3",
                      low(sid)) is not None,
            "sect%d Wardstone print missing" % sid)
    frag(125, "add 1 to your combat skill")
    frag(125, "double all endurance point damage you inflict upon "
              "undead")
    frag(125, "automatic loss of 3 endurance points")
    frag(119, "triple all endurance point damage")
    frag(119, "automatic loss of 4 endurance points")
    # Win/abort/single-round + sect50 r7 prints.
    frag(100, "win this combat in 6 rounds or less")
    frag(100, "beginning of the seventh round")
    frag(50, "combat skill increases to 59")
    frag(50, "endurance points total increases by 5 points")
    frag(101, "in 6 rounds or less")
    frag(101, "in 7 rounds or more")
    for sid in (66, 265):
        frag(sid, "win the combat in 3 rounds or less")
        frag(sid, "start of the fourth round")
    for sid in (157, 324):
        frag(sid, "only engage in one round of combat")
        frag(sid, "kill the chagarashi in this single round")
        frag(sid, "lose more endurance points than the chagarashi")
    frag(157, "lose the same or fewer endurance points than the "
              "chagarashi")
    # R3 doomwolf one-round forms (sects48/194): one-round sentence
    # printed by BOTH sects; kill-outright OR lower-loss -> win
    # leg; lose-more -> lose leg; NO equal-loss leg printed
    # (contrast sect157 equal form above). Counted low() hits
    # must be exactly x2 across sects48/194 (fail-loud x1 each).
    for _dw in (48, 194):
        frag(_dw, "only engage in one round of combat")
        frag(_dw, "kill the doomwolf outright")
        frag(_dw, "loss of endurance points is lower than the "
                  "number of points lost by the doomwolf")
        frag(_dw, "lose more endurance points than the doomwolf")
    err(sum(low(s).count("only engage in one round of combat")
            for s in (48, 194)) == 2,
        "R3 doomwolf one-round sentences want x2 (sects48/194)")
    err(sum(low(s).count("kill the doomwolf outright")
            for s in (48, 194)) == 2,
        "R3 doomwolf kill-outright sentences want x2 (sects48/194)")
    # Onset spend digits (P4 amounts; sect121 volley form).
    for sid in (83, 328):
        frag(sid, "erase 2 arrows from your action chart")
    err("arrow" in low(121), "sect121 onset arrow volley missing")
    # Drink timing + elixir prints.
    for sid in (43, 105, 185, 258):
        err(re.search(r"restore[s]? 4 endurance when swallowed "
                      r"after combat", low(sid)) is not None,
            "sect%d Laumspur after-combat print missing" % sid)
    err(low(185).count("restores 2 endurance when swallowed at any "
                       "time") >= 2,
        "sect185 anytime-drink prints want x2 (Laumwort/Oxydine)")
    for sid in (43, 105, 185, 258):
        frag(sid, "adds 2 combat skill for the duration of one combat")
    frag(226, "when swallowed before combat")
    frag(226, "increase your combat skill by 2 for the duration of "
              "the combat")
    for sid in (43, 105, 185, 199):
        err(re.search(r"increases the effect of mindblast, "
                      r"psi-surge,? and kai-surge,? by adding 2 "
                      r"combat skill", low(sid)) is not None,
            "sect%d Malavan print missing" % sid)
    # Word censuses (bookwide maintext intersects).
    def want_sects(needle, want, label, stripped=False):
        got = source_sects_with(src, needle, stripped=stripped)
        if stripped:
            got = [s for s in got if s in COMBAT_CALLS]
        err(got == want, "%s: got %s want %s" % (label, got, want))

    want_sects("spawnsmite", NAMED_SECTS, "Spawnsmite census")
    want_sects("valiance", NAMED_SECTS, "Valiance census")
    for nm in ("alema", "magnara", "sunstrike", "kaistar",
               "ulnarias", "raumas", "illuminatus", "firefall"):
        want_sects(nm, [], "%s census (want none)" % nm)
    want_sects("immune to", [100, 121, 256], "immune-to census")
    want_sects("kai-blast", [100], "kai-blast census")
    want_sects("angsei", [], "angsei census (want none)")
    err([s for s in range(1, 351)
         if re.search(r"\bevade|\bflee|\bfled\b",
                      maintext_nc_of(src, s).lower())
         and s in COMBAT_CALLS] == [157, 324, 347],
        "combat41 evade-word census (stripped) want [157,324,347]")
    err([s for s in range(1, 351)
         if "companion" in maintext_of(src, s).lower()
         and s in COMBAT_CALLS] == [70, 116, 157, 222, 256, 324],
        "companion-word in combat41 census drift")
    for needle, want, label in (
            ("psychic", [2, 51, 70, 101, 116, 121, 222, 230, 256,
                         319, 324], "psychic in combat41"),
            ("mindblast", [100], "mindblast in combat41"),
            ("psi-surge", [116], "psi-surge in combat41"),
            ("psi-screen", [230], "psi-screen in combat41")):
        got = [s for s in range(1, 351)
               if needle in maintext_of(src, s).lower()
               and s in COMBAT_CALLS]
        err(got == want, "%s census: got %s want %s" % (label, got, want))
    # Undead-foe sects: undead word present, foe is the undead one.
    for sid in UNDEAD_FOE:
        err("undead" in low(sid), "sect%d undead-foe census" % sid)
    # Capped-loss forms x0 in combat41.
    capped = [s for s in COMBAT_CALLS
              if re.search(r"cannot lose more|maximum of \d+ "
                           r"(endurance|points)|no more than \d+ "
                           r"endurance", low(s))]
    err(capped == [], "capped-loss forms want x0, got %s" % capped)
    # Kai-weapon loss forms outside sect257 x0 in combat41.
    _kl = [s for s in COMBAT_CALLS
           if re.search(r"without your kai weapon|unable to use your "
                        r"kai weapon", low(s))]
    err(_kl == [257], "kai-loss forms want [257], got %s" % _kl)
    # Equipmnt unique totals + drink timing + discplnz prints.
    def front(name):
        p = src / name
        if not p.exists():
            return ""
        return _strip_tags(p.read_text(encoding="utf-8", errors="ignore"))
    equip = front("equipmnt.htm")
    for nm, total in (("Spawnsmite", 6), ("Valiance", 8)):
        err(re.search(nm + r".{0,90}\+%d(?![0-9])" % total,
                      equip) is not None,
            "equipmnt %s unique total +%d not found" % (nm, total))
    err("restores 4 endurance points to your total when swallowed "
        "after combat" in equip.lower(),
        "equipmnt Laumspur after-combat print missing")
    disc = front("discplnz.htm").lower()
    for frag_ in ("restore 20 endurance", "reduced to 8 points or "
                  "less", "once every 20 days"):
        err(frag_ in disc, "discplnz Deliverance fragment %r missing"
            % frag_)
    err("add 8 points to their" in disc and "deduct 1" in disc
        and "falls to 6 points or below" in disc,
        "discplnz Kai-surge print missing")
    # Kai-blast tier gating (P6 amendment fail-loud): imprvdsc Sun
    # Lord tier block is the print form for rank>=11 (cumulative
    # ladder; b29_is_sun_lord() helper is >=11 in rules P3 region).
    impr = front("imprvdsc.htm").lower()
    for _frag in ("sun lord if you are a new order kai who has "
                  "attained the rank of sun lord",
                  "kai-surge sun lords who possess mastery of this "
                  "discipline are able to launch a kai-blast",
                  "lose between 2 and 18 endurance points"):
        err(_frag in impr, "imprvdsc Sun Lord Kai-blast frag %r missing" % _frag)
    err(re.search(r"picking two numbers from the random number table",
                  impr) is not None
        and "cannot be used in conjunction with any other form of "
            "psychic attack" in impr,
        "imprvdsc two-pick / no-other-psychic frags missing")
    err("{ b29_rank_level >= 11:" in rules
        and "function b29_is_sun_lord()" in rules,
        "rules b29_is_sun_lord rank>=11 helper drift")
    # Danger re-census (death set {253}) on post-P5 chunk graph.
    _legs253 = []
    for _s, _k in sorted(tables.items()):
        for _ln in _k.splitlines():
            if (not _ln.strip().startswith("//")
                    and re.search(r"->\s*sect253\b", _ln)):
                _legs253.append((_s, _ln.strip()))
    err(len(_legs253) == 1 and _legs253[0][0] == 35,
        "choice legs into sect253 want x1 (35), got %s" % (_legs253,))
    _l35 = tables.get(35, "")
    err("{b29_tazheng_doses > 0}" in _l35 and "-> sect84" in _l35,
        "sect35 sibling ->84 gated form drift (Tazheng doses)")
    _forced253 = [s for s, k in tables.items()
                  if re.search(r"^->\s*sect253\b", k, re.M)]
    err(_forced253 == [], "forced legs into sect253 want [], got %s"
        % _forced253)
    err(not any(ln.strip().startswith("+")
                and re.search(r"->\s*sect253\b", ln)
                and "{" in ln.split("[")[0]
                for ln in _l35.splitlines()),
        "sect35->253 leg want ungated (notice bucket)")
    # qa_config locks sync (danger {} / notice {35: substr}).
    _qpath = BOOK29 / "qa_config.py"
    _spec = importlib.util.spec_from_file_location("b29qa_p5", _qpath)
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    err(_mod.QA.get("danger_choices") == {},
        "qa_config danger_choices want {} (notice bucket)")
    err(_mod.QA.get("notice_texts") == {35: NOTICE_SUBSTR},
        "qa_config notice_texts want {35: substr}, got %s"
        % (_mod.QA.get("notice_texts"),))

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"p5: combat={len(COMBAT_SECTS)} plain x{len(COMBAT_SECTS)} "
          f"variants=0 temp={TEMP_SECTS} flat={TEMP_FLAT} "
          f"ignoreL={IGNORE_LLOSS} ignoreE={IGNORE_ELOSS} "
          f"loss={KAI_LOSS} named={NAMED_SECTS}(+1/+3) "
          f"modes={PSYCHIC_MODE} onset={ONSET_SPEND} "
          f"abort={ABORT_AFTER} r7=[100] drink_callers=3 "
          f"elixir=x{len(COMBAT_SECTS)} TODO=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
