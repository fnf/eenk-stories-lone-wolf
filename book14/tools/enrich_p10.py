#!/usr/bin/env python3
"""P10 review (discipline/possession/Sommerswerd gate audit + consumes
audit + silver-retention ruling) for Book 14 (idempotent).

Closes P2/P9-deferred formal gates (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes, no invented diverts), B13-P10 pattern
re-derived for B14. Composes after P9 (safe-leg-only gating: danger
legs stay ungated-coded, danger kept intact).

Discipline census (source sentence scan, discipline name + link in one
sentence): GM positive legs 53 (55 discipline mentions; AND legs sect70
P2 + sect228 here). Already gated at P2/WIZ/P9: 17 legs (11 Magi+G,
23/50/131/320 elections x6, 70 KaiSurge+KaiAlchemy, 85 Assimilance+G
+ KaiAlchemy, 107/203/266 GHM+G, 243 KaiAlchemy, 304 KaiAlchemy +
Telegnosis, 349 KaiScreen+G) + fn13 leg 243->52 (Magi+G+BOW1, P9).
Formalized here (labels as drafted, visibility-only gates, open fallback
sibling kept in every knot except the complementary END pair):
- GM 36 legs: AnimalMastery 5 (10/156/213/244/315), GrandNexus 10
  (17/87/91/125/173/193/231/251/305/313), KaiAlchemy 7 (31/60/226/
  255/301/325/328), MagiMagic 3 (226/255/325),
  KaiScreen 3 (240/270/290), GrandPathsmanship 2 (124/267),
  Telegnosis+GP AND 1 (228->93), Telegnosis 1 (18), KaiSurge 1
  (325->132), Deliverance 1 (32), Assimilance 1 (273), GHM 1 (250,
  no Guardian conjunct in its source sentence). GrandWeaponmastery
  positive legs 0.
- Retained positive legs 0: no retained discipline name (Divination/
  Nexus/Psi-surge/Psi-screen/Invisibility/Curing/Pathsmanship/
  Huntmastery/AnimalControl/Weaponmastery plain forms) ties to a link
  in its sentence; retained narrative uses only (auto-coded pathways,
  retained VAR always full, so a gate would be tautological). FP, no
  gate invented (B13 retained ruling mirrored at census 0).
- Sommerswerd 5 legs formalized (30->6, 45->211, 48->162, 174->211,
  247->205; condition has_sommerswerd()==1, B13-P2 precedent legs
  159/222/290 mirrored as new B14 coding): possession is a real
  distinction in coded state (New path grants no Sommerswerd; Veteran
  path is a Yes/No toggle), not universal/tautological, and every
  knot keeps its open Do-not-possess sibling. Combat Somm bonuses
  stay P1-coded (not choice legs).
- END complementary choice legs: 150 pair formalized (<=12 ->30 /
  >=13 ->77, exactly one visible always, 69/108 P2 pattern). Other
  END-word branches are combat-win / RNT-total-score (not END choice
  visibility); sect128 END-exit branch: R1 in-combat END<12 abort is primary (enrich_p1 flag + combat() block); knot post-combat safety branch retained.
Guardian legs: 12 already gated (11, 23, 50x2, 85, 107, 131x2, 203,
266, 320, 349; all discipline+Guardian conjunctions), remaining 0.
Sect250 GHM leg carries no Guardian conjunct in source (just GHM).
Item possession legs (non-Bow): already gated 8 (12/94/130/157/192/
204/239/271). Sect12 condition corrected here to the full source
3-item OR group (Vashna/Jewelled/Helshezag; P2 code had dropped the
Vashna term, label renamed to match, open fallback 212 kept).
Sect239 gate widened at P11 to the full source 3-item OR group
(Statuette of Slutar/Vashna/Helshezag; raw sect239 sentence lists all
three items ->61, none of them ->137; Slutar toggle is the sect176
take): safe-sibling condition + label updated here (sect12 pattern),
open notice fallback 137 kept ungated/unmarked, 0 diverts changed.
The P5 entry warning names all three items (P11 companion update in
enrich_p5; old warning substring retained). FP/open: 224->70 uniform leg (uniform is
donne at that sect, not a possession precondition). Bow legs: 16
already gated at P9 (BOW1), asserted preserved. All other item
mentions (keys other than Brass, Whistle/Rope/Bowl/Flask/Conch/Comb/
Wine/Vial/Hammer/Laumspur choice legs) have 0 possession choice legs.
Negation/fallback legs (do-not-possess / neither / none wording) stay
open in every knot (53 such legs censused incl. election/bow
fallbacks).

Consumes audit (0-safe, loud, source-erasure only): kept unchanged ---
Lantern-else-Torch erase at 223 (Tinderbox NOT erased: source erase
sentence names Lantern or Torch only), Oede dose -1 at 306 (gate
sect130), Gold erase + lose-one at 9/165/342, lose-one at 112, arrow
erases at P9 targets (x9) + fn13 body spend at 243, meal/Laumspur
decrements in rules. No consume coded where source keeps the item:
Brass Key at 141 (insert/twist, no erase sentence), statuettes at
336 (returned-to-pack sentence, retained), keys/Sommerswerd/Vashna-
group gates, discipline use-it legs (no discipline erase exists),
Somm/END legs. New P10 gates invent no consume.

Silver-retention ruling (sects102/199, coded as invariants below +
rules.ink comment): raw loss wording names only the generic Bow
(102: drop sentence + erase-from-Weapons-List parenthetical; 199:
drop sentence + arrow pulp; Silver Bow sentences 0 at both, in-sect
Silver Bow offers 0 book-wide). Silver Bow of Duadon is frontmatter
Special-Item carry-over (not a Weapons List entry), so sect102's
erase instruction maps literally to the plain Bow flag only. Ruling:
102/199 losses clear ONLY the plain Bow flag (had-guarded, P2 code
kept); Quiver retained (0 quiver-erase sentences), arrows already
spent at the 335/199 P9 entry erases (no double erase). A silver-only
shooter therefore retains the Silver Bow after 102/199 (B13-sect221
ruling style mirrored). B14-vs-B13 difference: B13 had one loss sect
(221, drop sentence only, no erase parenthetical) plus a plain-Bow
discard/retrieve pair (157 discard / 297 retrieve); B14 sect102
carries the explicit Weapons-List erase parenthetical (stronger
plain-Bow mapping than B13-221) and B14 has two loss sects with NO
retrieve sect after either (sect346 left-hand transfer is not a
retrieve), so plain-Bow loss is permanent in B14 either way while
silver retention is the literal-wording outcome at both losses.

Fully-gated knots post-P10 (all choice lines gated): [11, 69, 108,
150] only, each justified --- 11 = P9 BOW1 aim-chain invariant (sole
inbound gated 46, its sole inbound gated 293, no spend between, so
at least the plain-shot leg is always visible); 69/108/150 =
complementary END pairs (exactly one leg visible per state). Any
other fully-gated knot fails loud.
Danger: 85->153 + 328->15 kept ungated-coded (P5 locks intact; new
gate 328->134 KaiAlchemy leaves open siblings 241 + danger 15).
Notice: 239 intact (above). Gated legs to pure-death terminals: 0
(asserted over all same-line gated choice legs).

Section numbers, stat numbers and Ink code templates only.
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks
RULES = BOOK14 / "rules.ink"

MARKER = "// P10:"

BOW1_TERMS = "b14_bow_held() == 1 and b14_has_quiver == 1 and b14_arrows >= 1"

# Gate legs: (sid, target, condition-inside-braces, old choice line).
# Labels as drafted here; R1/R2 label sweeps live in enrich_p2/p9/p10 (decisions.log).
def _gm(d):
    return "b14_has_gm(%s) == 1" % d


LEGS = [
    (10, 90, _gm("AnimalMastery"),
     "+ [The Discipline of Animal Mastery.] **The Discipline of Animal Mastery.** -> sect90"),
    (17, 333, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect333"),
    (18, 274, _gm("Telegnosis"),
     "+ [Use it.] **Use it.** -> sect274"),
    (30, 6, "has_sommerswerd() == 1",
     "+ [The Sommerswerd.] **The Sommerswerd.** -> sect6"),
    (31, 326, _gm("KaiAlchemy"),
     "+ [The Discipline of Kai-alchemy.] **The Discipline of Kai-alchemy.** -> sect326"),
    (32, 225, _gm("Deliverance"),
     "+ [The Discipline of Deliverance.] **The Discipline of Deliverance.** -> sect225"),
    (45, 211, "has_sommerswerd() == 1",
     "+ [The Sommerswerd.] **The Sommerswerd.** -> sect211"),
    (48, 162, "has_sommerswerd() == 1",
     "+ [The Sommerswerd.] **The Sommerswerd.** -> sect162"),
    (60, 339, _gm("KaiAlchemy"),
     "+ [The Grand Master Discipline of Kai-alchemy.] **The Grand Master Discipline of Kai-alchemy.** -> sect339"),
    (87, 139, _gm("GrandNexus"),
     "+ [Mastery of Grand Nexus.] **Mastery of Grand Nexus.** -> sect139"),
    (91, 333, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect333"),
    (124, 237, _gm("GrandPathsmanship"),
     "+ [The Discipline of Grand Pathsmanship.] **The Discipline of Grand Pathsmanship.** -> sect237"),
    (125, 333, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect333"),
    (150, 30, "lw_end <= 12",
     "+ [If your current ENDURANCE points score is 12 or lower.] **If your current ENDURANCE points score is 12 or lower.** -> sect30"),
    (150, 77, "lw_end >= 13",
     "+ [If it is 13 or more.] **If it is 13 or more.** -> sect77"),
    (156, 233, _gm("AnimalMastery"),
     "+ [Animal Mastery.] **Animal Mastery.** -> sect233"),
    (173, 333, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect333"),
    (174, 211, "has_sommerswerd() == 1",
     "+ [The Sommerswerd.] **The Sommerswerd.** -> sect211"),
    (193, 139, _gm("GrandNexus"),
     "+ [Mastery of Grand Nexus.] **Mastery of Grand Nexus.** -> sect139"),
    (213, 90, _gm("AnimalMastery"),
     "+ [The Discipline of Animal Mastery.] **The Discipline of Animal Mastery.** -> sect90"),
    (226, 81, _gm("KaiAlchemy"),
     "+ [Use it (2).] **Use it (2).** -> sect81"),
    (226, 307, _gm("MagiMagic"),
     "+ [Use it (3).] **Use it (3).** -> sect307"),
    (228, 93, _gm("Telegnosis") + " and " + _gm("GrandPathsmanship"),
     "+ [The Grand Master Disciplines of Telegnosis and Grand Pathsmanship.] **The Grand Master Disciplines of Telegnosis and Grand Pathsmanship.** -> sect93"),
    (231, 333, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect333"),
    (240, 184, _gm("KaiScreen"),
     "+ [Kai-screen.] **Kai-screen.** -> sect184"),
    (244, 96, _gm("AnimalMastery"),
     "+ [The Discipline of Animal Mastery.] **The Discipline of Animal Mastery.** -> sect96"),
    (247, 205, "has_sommerswerd() == 1",
     "+ [The Sommerswerd.] **The Sommerswerd.** -> sect205"),
    (250, 107, _gm("GrandHuntmastery"),
     "+ [The Discipline of Grand Huntmastery.] **The Discipline of Grand Huntmastery.** -> sect107"),
    (251, 333, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect333"),
    (255, 179, _gm("KaiAlchemy"),
     "+ [Use it.] **Use it.** -> sect179"),
    (255, 234, _gm("MagiMagic"),
     "+ [Use it (2).] **Use it (2).** -> sect234"),
    (267, 294, _gm("GrandPathsmanship"),
     "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect294"),
    (270, 174, _gm("KaiScreen"),
     "+ [The Discipline of Kai-screen.] **The Discipline of Kai-screen.** -> sect174"),
    (273, 19, _gm("Assimilance"),
     "+ [The Grand Master Discipline of Assimilance.] **The Grand Master Discipline of Assimilance.** -> sect19"),
    (290, 21, _gm("KaiScreen"),
     "+ [Kai-screen.] **Kai-screen.** -> sect21"),
    (301, 165, _gm("KaiAlchemy"),
     "+ [The Discipline of Kai-alchemy.] **The Discipline of Kai-alchemy.** -> sect165"),
    (305, 333, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect333"),
    (313, 37, _gm("GrandNexus"),
     "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect37"),
    (315, 180, _gm("AnimalMastery"),
     "+ [The Discipline of Animal Mastery.] **The Discipline of Animal Mastery.** -> sect180"),
    (325, 5, _gm("KaiAlchemy"),
     "+ [Use it.] **Use it.** -> sect5"),
    (325, 280, _gm("MagiMagic"),
     "+ [Use it (2).] **Use it (2).** -> sect280"),
    (325, 132, _gm("KaiSurge"),
     "+ [Use it (3).] **Use it (3).** -> sect132"),
    (328, 134, _gm("KaiAlchemy"),
     "+ [Use it.] **Use it.** -> sect134"),
]

# Sect12 condition correction (already gated at P2; source 3-item OR).
SECT12_OLD = ("+ {(b14_has_jewelled_mace == 1 or b14_has_helshezag == 1)} "
              "[A Jewelled Mace, or Helshezag.] **A Jewelled Mace, or Helshezag.** -> sect330")
SECT12_NEW = ("// P10: sect12 possession gate widened to full source 3-item OR group "
              "(open fallback 212 kept)\n"
              "+ {(b14_has_vashna == 1 or b14_has_jewelled_mace == 1 or b14_has_helshezag == 1)} "
              "[The Dagger of Vashna, a Jewelled Mace, or Helshezag.] "
              "**The Dagger of Vashna, a Jewelled Mace, or Helshezag.** -> sect330")

# Sect239 condition correction (P11 ruling; P5-era gate was the 2-item
# Vashna/Helshezag OR, source sentence lists Statuette of Slutar too).
SECT239_OLD = ("+ {(b14_has_vashna == 1 or b14_has_helshezag == 1)} "
               "[The Dagger of Vashna, or Helshezag.] **The Dagger of Vashna, or Helshezag.** -> sect61")
SECT239_NEW = ("// P10: sect239 possession gate widened to full source 3-item OR group "
               "(Statuette of Slutar/Vashna/Helshezag; open notice fallback 137 kept)\n"
               "+ {(b14_has_statuette_slutar == 1 or b14_has_vashna == 1 or b14_has_helshezag == 1)} "
               "[The Statuette of Slutar, the Dagger of Vashna, or Helshezag.] "
               "**The Statuette of Slutar, the Dagger of Vashna, or Helshezag.** -> sect61")

DANGER = {85: 153, 328: 15}
DEATH_TERMS = [15, 16, 71, 137, 153, 161, 187, 216, 253, 275, 289, 311, 341]
# Fully-gated knots allowed post-P10 (justified; see header).
FULLY_GATED_WANT = [11, 69, 108, 150]


def _spec(cond):
    m = re.search(r"b14_has_gm\((\w+)\)", cond)
    if m:
        if " and " in cond:
            return "AND gate " + "+".join(re.findall(r"b14_has_gm\((\w+)\)", cond))
        return "discipline gate " + m.group(1)
    if "sommerswerd" in cond:
        return "Sommerswerd possession gate"
    if "lw_end" in cond:
        return "END split gate"
    return "possession gate"


# R1: discipline-name labels for generic "Use it." legs formalized here.
GM_LABELS = {(18, 274): "Use Telegnosis.", (226, 81): "Use Kai-alchemy.",
             (226, 307): "Use Magi-magic.", (255, 179): "Use Kai-alchemy.",
             (255, 234): "Use Magi-magic.", (325, 5): "Use Kai-alchemy.",
             (325, 280): "Use Magi-magic.", (325, 132): "Use Kai-surge.",
             (328, 134): "Use Kai-alchemy."}


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    seen = set()
    for sid, tgt, cond, old_line in LEGS:
        base_line = old_line
        _lab = GM_LABELS.get((sid, tgt))
        if _lab:
            base_line = re.sub(r"\[[^\]]*\] \*\*[^*]*\*\*", "[%s] **%s**" % (_lab, _lab), base_line, count=1)
        new_line = "+ {%s} %s" % (cond, base_line[2:])
        if sid not in seen:
            seen.add(sid)
            if sid == 150:
                note = "END split pair <=12/>=13 (complementary, one always visible)"
            else:
                note = "%s (open fallback kept)" % _spec(cond)
            new = "// P10: %s\n%s" % (note, new_line)
        else:
            new = new_line
        add(sid, ("str", old_line, new))
    # R1: label names full gate (Lantern alternative was hidden by label).
    for _sid in (94, 192):
        add(_sid, ("str", "+ {(b14_has_lantern == 1 or (b14_has_torch == 1 and b14_has_tinderbox == 1))} [A Torch and a Tinderbox.] **A Torch and a Tinderbox.** -> sect223",
                   "// P10: R1 label names full Lantern-or-(Torch+Tinderbox) gate\n+ {(b14_has_lantern == 1 or (b14_has_torch == 1 and b14_has_tinderbox == 1))} [Lantern, or Torch and Tinderbox.] **Lantern, or Torch and Tinderbox.** -> sect223"))
    add(12, ("str", SECT12_OLD, SECT12_NEW))
    add(239, ("str", SECT239_OLD, SECT239_NEW))
    return patches


PATCHES = build_patches()
GATE_SIDS = sorted({sid for sid, _t, _c, _o in LEGS})


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and ("-> sect%d" % tgt) in s:
            return s
    return ""


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 14 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    # Gate verify: gate + divert preserved per leg.
    for sid, tgt, cond, _old in LEGS:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % cond):
            errors.append(f"sect{sid} gate missing (->sect{tgt}: {cond})")
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    # Open fallback kept in every gated knot except END pair sect150.
    for sid in GATE_SIDS:
        gen += 1
        choices = [ln.strip() for ln in tables.get(sid, "").splitlines()
                   if ln.strip().startswith("+") and "-> sect" in ln.strip()]
        if sid == 150:
            if not all(re.match(r"\+\s*\{", c) for c in choices):
                errors.append("sect150 END pair not both gated (want complementary)")
            continue
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            errors.append(f"sect{sid} fallback gated (want open fallback)")
        if not any(c.startswith("+ [") for c in choices):
            errors.append(f"sect{sid} no ungated open choice remains (safe-leg rule)")
    # Sect328: new KaiAlchemy gate leaves open siblings 241 + danger 15.
    gen += 1
    if not choice_line(tables.get(328, ""), 241).startswith("+ ["):
        errors.append("sect328 open sibling 241 gated/missing (want open)")
    # Sect12 corrected gate + open fallback 212.
    gen += 1
    if "(b14_has_vashna == 1 or b14_has_jewelled_mace == 1 or b14_has_helshezag == 1)" not in tables.get(12, ""):
        errors.append("sect12 widened 3-item OR gate missing")
    gen += 1
    if not choice_line(tables.get(12, ""), 212).startswith("+ ["):
        errors.append("sect12 open fallback 212 gated/missing (want open)")
    # Already-gated GM/Guardian legs preserved (P2 + elections + fn13).
    for sid, frag in ((11, "b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1"),
                      (23, "b14_has_gm(KaiAlchemy) == 1 and b14_is_guardian() == 1 and b14_elected_kai_alchemy == 0"),
                      (50, "b14_has_gm(KaiAlchemy) == 1 and b14_is_guardian() == 1 and b14_elected_kai_alchemy == 0"),
                      (50, "b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and b14_elected_magi_magic == 0"),
                      (70, "b14_has_gm(KaiSurge) == 1 and b14_has_gm(KaiAlchemy) == 1"),
                      (85, "b14_has_gm(Assimilance) == 1 and b14_is_guardian() == 1"),
                      (85, "b14_has_gm(KaiAlchemy) == 1"),
                      (107, "b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1"),
                      (131, "b14_has_gm(KaiAlchemy) == 1 and b14_is_guardian() == 1 and b14_elected_kai_alchemy == 0"),
                      (131, "b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and b14_elected_magi_magic == 0"),
                      (203, "b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1"),
                      (243, "b14_has_gm(KaiAlchemy) == 1"),
                      (243, "b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and " + BOW1_TERMS),
                      (266, "b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1"),
                      (304, "b14_has_gm(KaiAlchemy) == 1"),
                      (304, "b14_has_gm(Telegnosis) == 1"),
                      (320, "b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and b14_elected_magi_magic == 0"),
                      (349, "b14_has_gm(KaiScreen) == 1 and b14_is_guardian() == 1")):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} already-gated GM/Guardian leg missing ({frag}; P10 must preserve)")
    # Election body diverts preserved.
    for sid, tgt in ((23, 69), (50, 69), (50, 108), (131, 69), (131, 108), (320, 108), (243, 52)):
        gen += 1
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} election/fn13 divert {tgt} missing (no-divert rule)")
    # Item possession gates preserved (239 widened at P11 to 3-item OR).
    for sid, frag in ((94, "(b14_has_lantern == 1 or (b14_has_torch == 1 and b14_has_tinderbox == 1))"),
                      (192, "(b14_has_lantern == 1 or (b14_has_torch == 1 and b14_has_tinderbox == 1))"),
                      (130, "b14_dose_oede > 0"),
                      (157, "b14_has_statuette_zagarna == 1"),
                      (204, "b14_has_statuette_slutar == 1"),
                      (271, "b14_has_brass_key == 1"),
                      (239, "(b14_has_statuette_slutar == 1 or b14_has_vashna == 1 or b14_has_helshezag == 1)")):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} item gate missing ({frag}; P10 must preserve)")
    # FP/open legs stay open: 224 uniform leg, negation fallbacks sampled
    # via danger/notice asserts below; retained never gates a choice.
    gen += 1
    cl224 = choice_line(tables.get(224, ""), 70)
    if not cl224 or cl224.startswith("+ {"):
        errors.append("sect224 uniform leg gated/missing (want OPEN, don-at-sect FP)")
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "b14_has_retained" in s:
                gen += 1
                errors.append(f"sect{sid} retained-gated choice found (census 0, want none)")
    # Danger intact: ungated-coded, suffix + divert preserved.
    for sid, tgt in sorted(DANGER.items()):
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl or cl.startswith("+ {"):
            errors.append(f"sect{sid} danger leg {tgt} gated/missing (want ungated-coded)")
        if "(Danger!)" not in cl:
            errors.append(f"sect{sid} danger suffix missing")
    # Notice intact: 239->137 ungated + unmarked, safe sibling locked, text.
    gen += 1
    cl239 = choice_line(tables.get(239, ""), 137)
    if not cl239 or cl239.startswith("+ {") or "(Danger!)" in cl239:
        errors.append("sect239 notice leg 137 gated/marked/missing (want ungated-coded)")
    gen += 1
    if "without the Dagger of Vashna or Helshezag, or the Statuette of Slutar" not in tables.get(239, ""):
        errors.append("sect239 notice text missing (P10 must preserve)")
    # END sect128 branches preserved (R1 in-combat abort primary; knot safety branch below, not a choice leg).
    gen += 1
    if "lw_end < 12" not in tables.get(128, ""):
        errors.append("sect128 END-exit branch missing (R1 drift)")
    # No gated choice leg targets a pure-death terminal (P5 census held).
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                t = int(re.search(r"-> sect(\d+)", s).group(1))
                gen += 1
                if t in DEATH_TERMS:
                    errors.append(f"sect{sid} gated leg ->sect{t} pure-death (census drift)")
    # Fully-gated scan: only justified [11, 69, 108, 150] may remain.
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "-> sect" in ln.strip()]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    gen += 1
    if gated_only != FULLY_GATED_WANT:
        errors.append(f"fully-gated knots {gated_only} (want {FULLY_GATED_WANT} justified only)")
    # Sect11 chain invariant (P9): sole inbound 46, its sole inbound 293.
    inbound = {}
    for sid, k in tables.items():
        for m in re.finditer(r"-> sect(\d+)", k):
            inbound.setdefault(int(m.group(1)), set()).add(sid)
    for tgt, want in ((11, [46]), (46, [293])):
        gen += 1
        if sorted(inbound.get(tgt, ())) != want:
            errors.append(f"sect{tgt} inbound want {want}, got {sorted(inbound.get(tgt, ()))} (P9 chain drift)")
    # P9 bow preserved: BOW1 terms at fire sources, 1 arrow erase per target.
    for sid in (11, 23, 46, 50, 106, 111, 139, 146, 215, 226, 243, 258, 293, 320):
        gen += 1
        if BOW1_TERMS not in tables.get(sid, ""):
            errors.append(f"sect{sid} BOW1 strict terms missing (P10 must preserve P9)")
    for sid in (62, 73, 99, 159, 199, 227, 245, 335, 345):
        gen += 1
        if tables.get(sid, "").count("b14_use_arrow()") != 1:
            errors.append(f"sect{sid} arrow erase want 1x (P9 drift)")
    gen += 1
    if tables.get(243, "").count("~ b14_arrows = b14_arrows - 1") != 1:
        errors.append("sect243 fn13 body spend want 1x (P9 drift)")
    # P5 terminals preserved.
    for sid in DEATH_TERMS:
        gen += 1
        k = tables.get(sid, "")
        if not re.search(r"->\s*game_over", k) or re.search(r"->\s*sect\d+", k):
            errors.append(f"sect{sid} pure-death terminal changed (P5 drift)")
    # Consumes audit: existing erases kept; kept-item sects erase nothing.
    gen += 1
    k223 = tables.get(223, "")
    if "~ b14_has_lantern = 0" not in k223 or "~ b14_has_torch = 0" not in k223 or "~ b14_has_tinderbox = 0" in k223:
        errors.append("sect223 Lantern-else-Torch erase wrong (Tinderbox must be retained)")
    gen += 1
    if "~ b14_dose_oede = b14_dose_oede - 1" not in tables.get(306, ""):
        errors.append("sect306 Oede consume missing (P2 drift)")
    gen += 1
    if "b14_has_brass_key = 0" in tables.get(141, ""):
        errors.append("sect141 Brass Key erase invented (source keeps key)")
    gen += 1
    if "b14_has_statuette_zagarna = 0" in tables.get(336, "") or "b14_has_statuette_slutar = 0" in tables.get(336, ""):
        errors.append("sect336 statuette erase invented (source retains statuette)")
    for sid in (9, 165, 342):
        gen += 1
        k = tables.get(sid, "")
        if "~ gold = 0" not in k or "b14_lose_one_pack_item()" not in k:
            errors.append(f"sect{sid} gold-erase/lose-one missing (P2 drift)")
    gen += 1
    if "b14_lose_one_pack_item()" not in tables.get(112, ""):
        errors.append("sect112 lose-one missing (P2 drift)")
    gen += 1
    if "~ laumspur = laumspur - 1" not in rules or "~ meals = meals - 1" not in rules:
        errors.append("rules.ink Laumspur/meal consume missing (P2/P3 drift)")
    # Silver-retention ruling (102/199): plain-Bow-only loss, quiver kept,
    # no silver clear in any section knot; bow_held counts silver (P9).
    gen += 1
    if any("b14_has_silver_bow = 0" in k for k in tables.values()):
        errors.append("silver Bow clear found in a section knot (want plain-Bow-only losses 102/199)")
    for sid in (102, 199):
        gen += 1
        k = tables.get(sid, "")
        if "~ b14_has_bow = 0" not in k or ("had%d =" % sid) not in k:
            errors.append(f"sect{sid} plain-Bow had-guarded loss missing (P2 drift)")
        if "b14_has_quiver = 0" in k:
            errors.append(f"sect{sid} quiver erase invented (ruling: quiver retained)")
    gen += 1
    hb = rules[rules.find("=== function b14_bow_held() ==="):rules.find("=== function b14_use_arrow() ===")]
    if "b14_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b14_bow_held silver term missing (P9 drift)")
    gen += 1
    if "P10: silver-retention ruling" not in rules:
        errors.append("rules.ink silver-retention ruling comment missing (P10)")
    # Label audit for touched sids (<=85, no sect numbers, distinct).
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append(f"sect{sid} label has sect digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p10: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen}")
    print("p10: GM legs gated-new=36 (AM5 GN10 KaiAlchemy7 Magi3 KaiScreen3 "
          "GP2+AND1 Telegnosis1+AND KaiSurge1 Deliverance1 Assimilance1 GHM1) "
          "retained-gated-new=0 Somm-gated-new=5 END-gated-new=2 sect12-fix=1 sect239-fix=1 "
          "already-gated-GM-kept=17 Guardian-kept=12 fully-gated=[11,69,108,150]")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
