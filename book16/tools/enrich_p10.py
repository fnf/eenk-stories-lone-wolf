#!/usr/bin/env python3
"""P10 review (formal gate audit + sect329 take-list gap fix + consumes
audit + silver-retention ruling) for Book 16 (idempotent).

Closes P2/P9/WIZ-deferred formal gates (source-proven, fuzz-safe via
open fallbacks / 0-safe consumes, no invented diverts), B15-P10 pattern
re-derived for B16. Composes after P9 (safe-leg-only gating: danger
legs stay ungated-coded, danger {235:141} kept intact).

Formal gate census (choice-paragraph / link-sentence scan over source
incl. anchor text, cross-checked against generated choice labels; GM
discipline / rank / item name + link in one choice paragraph):
- Rank-bearing choice legs 19: SunLord 7 (already gated P2:
  KaiSurge+SL 30/111/205/283->229, GH+SL 60->158, GH+SL 349->237,
  Telegnosis+SL 153->193), Guardian 8 (AM+Guardian 297->194 already
  gated P2; formalized here 83->103 Assimilance, 83->36 KaiScreen,
  128->89 AnimalMastery, 309->112 GrandHuntmastery, 319->104
  GrandHuntmastery, 326->111 KaiScreen, 344->283 KaiScreen),
  SunKnight 5 (formalized here 3->31 GrandNexus, 87->249
  AnimalMastery, 133->262 Telegnosis, 276->31 GrandNexus,
  320->214 GrandNexus). Rank-only legs (no discipline token) 0.
  Rank helpers are count-derived (Guardian>=5 / SunKnight>=6 /
  SunLord>=7): "or higher" labels map exactly onto >= helpers.
- Plain GM discipline legs already gated at P2 (2): GrandPathsmanship
  93->243, KaiScreen 265->78. Formalized here (33): AnimalMastery
  8->281/338->15/339->281, KaiScreen 16->346/242->68/245->126,
  Telegnosis 17->201/146->201/173->221/227->201, GrandPathsmanship
  172->102/230->302/249->102/317->102, KaiAlchemy
  21->294/79->57/136->212/149->71/153->127/167->212/182->170/
  193->57/200->40/240->57/241->212/252->123/314->269/348->212/
  349->86, MagiMagic 200->288/314->107, KaiSurge plain 252->267,
  Deliverance 271->253. Generic draft Use-it labels on 13 gated legs
  renamed to named-discipline labels before gating (B15-P10 rename
  pattern); discriminating labels captured-kept.
  GrandWeaponmastery/Assimilance plain/GrandHuntmastery plain/
  GrandNexus plain positive choice legs 0 (their link-sentence hits
  are RNT/combat modifiers or tier conjunctions above, not plain
  choice legs).
- Retained positive choice legs 0: link-sentence scan for plain
  retained forms (Weaponmastery/Huntmastery/Pathsmanship without
  Grand prefix, AnimalControl/Curing/Invisibility/Psi-surge/
  Psi-screen/plain Nexus/Divination) hits 0 book-wide; retained
  VAR is always full for a Grand Master, so a gate would be
  tautological (B13/B14/B15 retained ruling mirrored at census 0).
- END-threshold choice legs 0: generated choice labels with END
  tokens 0; source END+number link sentences 18 are enemy stat
  headers, coded END losses, or RNT post-loss branches (sect121
  END<=20->265), none a player choice pair. No END gate invented.
- Sommerswerd possession legs 7 total: 4 already gated P2
  (29->135/179->58/224->166/295->166) + formalized here 3
  (144->118/163->176/260->321), each with a do-not-possess open
  sibling. Other Sommerswerd sects are combat/RNT modifiers or
  narrative (no link in the Somm sentence).
- Item possession legs (non-Bow): already gated 2 (Deathstaff
  29->213, BlackToken 218->349) + formalized here 7 (Helshezag
  34->94, Vashna 50->273, BlackAmulet 178->234, Vashna 204->20,
  Helshezag 204->81, RunicDisc 219->255, RunicDisc 243->55), each
  choice paragraph carrying possess+item tokens and keeping its
  open sibling (do-not-possess / neither / plain alternatives).
  Sect65->263 Deathstaff leg NOT gated (see below).
- Bow legs: 14 already gated at P9 (BOW1 x14), asserted preserved.
- Weapon/wielding leg 1: sect236->308 (Bow-or-Quarterstaff
  wielding) formalized here at possession strength via
  b16_wielding_bow_or_qs() (rules.ink helper; no held/wielded
  weapon state exists in B16 rules/toolkit, possession proxy per
  B15 sect238 weapon-in-hand precedent; sibling ->131 kept open;
  no fire/spend semantics added, sect236 was FP-classed at P9).

Post-P10 gated sect-choice legs 86: GM plain 35 (33 new + 2 kept),
GM tier conjunctions 20 (Guardian 8 / SunKnight 5 / SunLord 7),
Somm 7, item possession 9, bow 14, wielding 1. Fully-gated knots
post-P10: [] (asserted; every gated knot keeps an open sibling).
Gated legs to pure-death terminals: 0 (asserted).

P10-fix (Dec 10, supersedes the original P10 LEGS omission found at
P11): sect21->294 KaiAlchemy plain leg added to LEGS below. Raw
choice paragraph carries the Kai-alchemy discipline token x1 +
possess token x1 (or token x0); generated label [Kai-alchemy.] is
already discriminating, so it is kept verbatim (no RENAMES entry).
Siblings ->169 and ->108 stay open.

Sect329 take-list gap fix (P9-discovered): raw maintext list (li
x7: Bow / Quiver+4 Arrows / Dagger / Short Sword / 13 Gold Crowns /
Rope / Sack) dropped by draft with no TODO, uncoded at P2/P9.
Census: list intro sentence (items+following tokens x1) and
post-list instruction sentence (take-form + leave-form tokens x1;
quantifier tokens one/any/all/only 0 in either instruction
sentence, so no take-one/take-all restriction is anchored) ->
coded as take-any subset following the P2 list pattern of sects
24/188/247/289 (sequential Take/Leave per item, caps enforced):
b16_offer_bow, quiver-setting take, 4-Arrows take clamped cap6,
b16_offer_weapon(Dagger), b16_offer_weapon(Sword) for Short
Sword, 13GC take clamped cap50 (add_gold), Rope pack toggle,
Sack pack toggle (new b16_has_sack VAR, pack_used + lose-pool +
reset wired in rules.ink; Sack li is a capitalised labelled list
item with no Special designation, so Backpack per the P2 census
rule; frontmatter Sack hits 0 at parity with Wine/Tinderbox/
Spyglass/RubyRing/Pipe/Blanket P2 toggles). Single divert
->163 kept; inbound is sole sect2 (RNT branch), rerun-safe via
toggle guards / cap clamps.

Rulings with no code (anchor-proven, logged in decisions.log):
- Sect93 Scion-kai OR (fn10): kept GP-coded. Scion word hits:
  sect93 footnote x2 + footnotz x1 definition only; 0 in rules/
  frontmatter, no completed-books counter VAR exists (veteran_mode
  is the New/Vet wizard-path flag set at rules dispatcher, GM-series
  semantics, not Kai-series completion). No VAR invented.
- Sect345 Deathstaff fn17 Quarterstaff/Spear GWM alternative:
  CODED at R1 (supersedes P10 covered-no-code ruling, whose plain-branch
  equivalence was wrong: fn17 alternative is Deathstaff+10 WITH GWM+5,
  win->26).delta345 = 15 when GWM in Quarterstaff/Spear mastered AND
  the weapon is held (Quarterstaff, or Spear/MagicSpear; R2 possession
  gate mirroring b16_gwm_has_melee) (10 otherwise), WM/GWM otherwise
  suppressed on the Use branch via
  b16_deathstaff_active; plain combat() branch unchanged (win->324).
  Deathstaff +10 re-verified (amount token in election sentence).
- Sect60 Sommerswerd Plane-of-Darkness +4 CS (fn8): deferred-no-hook.
  Plane-of-Darkness phrase hits: sect72 maintext x1 (non-combat,
  inbound [298]) + sect60 footnote x1 (with external cross-book
  links); plane phrase in combat sects 0/36. No setter sect, no
  exact combat-sect set, and no region lifecycle is anchored;
  toolkit bonus_sommerswerd (+8) already applies in effective CS.
  No +4 term coded (P1 enemy stats 36/36 untouched either way;
  a blanket post-sect60 +4 would be invented state).
- Sun Lord Kai-blast / ignited-edge elections: no-code deferred.
  Invocation census: kai-blast sentences 7 (sects54/97/123/132/
  135/267/334; 2 carry use/choose verbs at sects97/132 in
  halve-scope modifier sentences, links 0; rest enemy-side
  immune/except scope), ignite sentences 7 (sects20/51/60/81/131/
  166/254; use-verb 2 at sects51/131 prose, weapon/edge/metal
  tokens 0, links 0). Election/invocation sects 0/0. Amounts
  logged only (Kai-blast 2xRNT(0=1)=2-18, cost 4 END; ignited
  edge +1 END/hit excl. wooden; WIZ census).
- Sect65->263 Deathstaff leg kept open: choice paragraph carries
  wish/use tokens with possess token 0 (possession sentence is
  preceding narrative); sibling is decide-not-to-use. Elective
  scene use, not a possession gate; gating on the Deathstaff
  toggle (0 on the sect318->270 arrival route) would hide a
  legitimately offered leg. Logged as FP elective-use.

Consumes audit (0-safe, loud, source-erasure only): kept unchanged
-- rules meal decrements (b16_require_meal guards + sect122
give-food), Laumspur dose decrement (drink guards dead/0/full),
P9 arrow erases x8 (b16_use_arrow guards bow-held + arrows>0;
sect330 pick-spend held), gold payments/gains (b16_pay_gold
clamped actual via add_gold clamp; gains cap50), pack losses via
guarded pools (toggles ==1, meals >0, loud No-items print),
weapon losses (LIST membership guards + No-weapon print), named
erases (Vashna sect273, BlackToken sect316, Deathstaff sect350,
Helshezag-destroyed inside Deathstaff takes, each guarded).
New P10 gates invent no consume; sect329 takes are guarded
(toggle ==0 / cap clamps / offer caps in rules tunnels).

Silver-retention ruling (comment in rules.ink at b16_bow_held +
invariants below; R1-amended for the plain Bow): silver-word sect census =
[246] only (non-loss RNT knot); at all 13 loss sects (4/18/38/64/
82/92/108/131/169/210/272/308/332) silver/bracers/helm/quiver
tokens 0, bow token only sect82 (retention beside the hand-weapon
erase). Coded pools touch pack toggles / weapons LIST / named
erases only, so Silver Bow of Duadon, Silver Helm, Silver
Bracers, Jewelled Mace Vet carry-overs and the Quiver flag are
retained at every B16 loss sect. R1 amendment: the plain Bow flag
is cleared only at source-named sect109 (Bow bursts into flames)
and sect308 (wielded weapon disintegrated, plain-Bow branch);
all other clears exist only in wizard/reset/picker state in
rules.ink (asserted below with the two R1 exceptions).

Danger: 235->141 kept ungated-coded with (Danger!) suffix and
sibling ->110 untouched (P5 lock intact). Notice: {} intact.

Section numbers, stat numbers and Ink code templates only. Choice
labels are captured by regex, never copied (rename ops use the
draft-generic labels only). Emitted Ink uses bare **bold**;
tools/fix_bold_cond.py guards it later.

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
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks
RULES = BOOK16 / "rules.ink"

MARKER = "// P10:"

BOW1 = "b16_bow_held() == 1 and b16_has_quiver == 1 and b16_arrows >= 1"


def _gm(d):
    return "b16_has_gm(%s) == 1" % d


AM = _gm("AnimalMastery")
KS = _gm("KaiScreen")
TE = _gm("Telegnosis")
GP = _gm("GrandPathsmanship")
KA = _gm("KaiAlchemy")
MM = _gm("MagiMagic")
KSU = _gm("KaiSurge")
DEL = _gm("Deliverance")
ASS = _gm("Assimilance")
GH = _gm("GrandHuntmastery")
GN = _gm("GrandNexus")
GUARD = "b16_is_guardian() == 1"
SK = "b16_is_sun_knight() == 1"
SOMM = "has_sommerswerd() == 1"

# Gate legs formalized at P10: (sid, target, condition, kind).
# kind: gm / gm-guardian / gm-sunknight / somm / item / wield.
LEGS = [
    (3, 31, GN + " and " + SK, "gm-sunknight"),
    (8, 281, AM, "gm"),
    (16, 346, KS, "gm"),
    (17, 201, TE, "gm"),
    (21, 294, KA, "gm"),
    (34, 94, "b16_has_helshezag == 1", "item"),
    (50, 273, "b16_has_vashna == 1", "item"),
    (79, 57, KA, "gm"),
    (83, 103, ASS + " and " + GUARD, "gm-guardian"),
    (83, 36, KS + " and " + GUARD, "gm-guardian"),
    (87, 249, AM + " and " + SK, "gm-sunknight"),
    (128, 89, AM + " and " + GUARD, "gm-guardian"),
    (133, 262, TE + " and " + SK, "gm-sunknight"),
    (136, 212, KA, "gm"),
    (144, 118, SOMM, "somm"),
    (146, 201, TE, "gm"),
    (149, 71, KA, "gm"),
    (153, 127, KA, "gm"),
    (163, 176, SOMM, "somm"),
    (167, 212, KA, "gm"),
    (172, 102, GP, "gm"),
    (173, 221, TE, "gm"),
    (178, 234, "b16_has_black_amulet == 1", "item"),
    (182, 170, KA, "gm"),
    (193, 57, KA, "gm"),
    (200, 40, KA, "gm"),
    (200, 288, MM, "gm"),
    (204, 20, "b16_has_vashna == 1", "item"),
    (204, 81, "b16_has_helshezag == 1", "item"),
    (219, 255, "b16_has_runic_disc == 1", "item"),
    (227, 201, TE, "gm"),
    (230, 302, GP, "gm"),
    (236, 308, "b16_wielding_bow_or_qs() == 1", "wield"),
    (240, 57, KA, "gm"),
    (241, 212, KA, "gm"),
    (242, 68, KS, "gm"),
    (243, 55, "b16_has_runic_disc == 1", "item"),
    (245, 126, KS, "gm"),
    (249, 102, GP, "gm"),
    (252, 123, KA, "gm"),
    (252, 267, KSU, "gm"),
    (260, 321, SOMM, "somm"),
    (271, 253, DEL, "gm"),
    (276, 31, GN + " and " + SK, "gm-sunknight"),
    (309, 112, GH + " and " + GUARD, "gm-guardian"),
    (314, 269, KA, "gm"),
    (314, 107, MM, "gm"),
    (317, 102, GP, "gm"),
    (319, 104, GH + " and " + GUARD, "gm-guardian"),
    (320, 214, GN + " and " + SK, "gm-sunknight"),
    (326, 111, KS + " and " + GUARD, "gm-guardian"),
    (338, 15, AM, "gm"),
    (339, 281, AM, "gm"),
    (344, 283, KS + " and " + GUARD, "gm-guardian"),
    (348, 212, KA, "gm"),
    (349, 86, KA, "gm"),
]

# Generic draft Use-it labels on P10-gated legs -> named-discipline
# labels (applied before the regex gate ops capture the label).
# (sid, old label, new label, target)
RENAMES = [
    (17, "Use it.", "Use Telegnosis.", 201),
    (146, "Use it.", "Use Telegnosis.", 201),
    (149, "Use it.", "Use Kai-alchemy.", 71),
    (153, "Use it.", "Use Kai-alchemy.", 127),
    (200, "Use it (2).", "Use Kai-alchemy.", 40),
    (200, "Use it (3).", "Use Magi-magic.", 288),
    (227, "Use it.", "Use Telegnosis.", 201),
    (252, "Use it.", "Use Kai-alchemy.", 123),
    (252, "Use it (2).", "Use Kai-surge.", 267),
    (314, "Use it.", "Use Kai-alchemy.", 269),
    (314, "Use it (2).", "Use Magi-magic.", 107),
    (338, "Use it.", "Use Animal Mastery.", 15),
    (349, "Use it.", "Use Kai-alchemy.", 86),
]

DANGER = {235: 141}
PURE_DEATH = {43, 96, 134, 141, 160, 313, 322}

# Already-gated legs preserved (P2/WIZ tier+plain, Somm, items).
ALREADY_GATED = [
    (29, "has_sommerswerd() == 1"),
    (29, "b16_has_deathstaff == 1"),
    (30, "b16_has_gm(KaiSurge) == 1 and b16_is_sun_lord() == 1"),
    (60, "b16_has_gm(GrandHuntmastery) == 1 and b16_is_sun_lord() == 1"),
    (93, "b16_has_gm(GrandPathsmanship) == 1"),
    (111, "b16_has_gm(KaiSurge) == 1 and b16_is_sun_lord() == 1"),
    (153, "b16_has_gm(Telegnosis) == 1 and b16_is_sun_lord() == 1"),
    (179, "has_sommerswerd() == 1"),
    (205, "b16_has_gm(KaiSurge) == 1 and b16_is_sun_lord() == 1"),
    (218, "b16_has_black_token == 1"),
    (224, "has_sommerswerd() == 1"),
    (265, "b16_has_gm(KaiScreen) == 1"),
    (283, "b16_has_gm(KaiSurge) == 1 and b16_is_sun_lord() == 1"),
    (295, "has_sommerswerd() == 1"),
    (297, "b16_has_gm(AnimalMastery) == 1 and b16_is_guardian() == 1"),
    (349, "b16_has_gm(GrandHuntmastery) == 1 and b16_is_sun_lord() == 1"),
]

# P9 fire legs + erases preserved.
FIRE_LEGS = [(5, 330), (29, 109), (56, 120), (88, 227), (106, 254),
             (136, 304), (165, 330), (167, 304), (200, 183), (241, 304),
             (253, 330), (259, 301), (338, 198), (348, 304)]
ERASE_TARGETS = [109, 120, 183, 198, 227, 254, 301, 304]


def _note(cond, kind):
    if kind == "gm-guardian":
        return "discipline+Guardian gate (open fallback kept)"
    if kind == "gm-sunknight":
        return "discipline+SunKnight gate (open fallback kept)"
    if kind == "somm":
        return "Sommerswerd possession gate (open sibling kept)"
    if kind == "item":
        return "item possession gate (open sibling kept)"
    if kind == "wield":
        return ("wielding-class gate Bow-or-Quarterstaff possession proxy "
                "(no held-weapon state; open sibling kept; no fire/spend)")
    m = re.search(r"b16_has_gm\((\w+)\)", cond)
    return "discipline gate %s (open fallback kept)" % (m.group(1) if m else cond)


def _tl_pack(var, label):
    cond = "has_backpack == 1 and pack_used() < pack_cap and " + var + " == 0"
    return ("+ { " + cond + " } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Backpack).**\n"
            + "+ [Leave the " + label + ".] **Leave the " + label + ".**\n"
            + "    **Left the " + label + ".**\n"
            + "-\n")


def _quiver_take():
    return ("+ { b16_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
            + "    ~ b16_has_quiver = 1\n"
            + "    **Took Quiver (Special).**\n"
            + "+ [Leave the Quiver.] **Leave the Quiver.**\n"
            + "    **Left the Quiver.**\n"
            + "-\n")


def _arrows_take(sid, n):
    sp = ("    ~ temp sp%d = %d\n" % (sid, n)
          + "    { b16_arrows + sp%d > 6:\n" % sid
          + "        ~ sp%d = 6 - b16_arrows\n" % sid
          + "    }\n"
          + "    { sp%d < 0:\n" % sid
          + "        ~ sp%d = 0\n" % sid
          + "    }\n")
    extra = ("    { b16_has_quiver == 0:\n"
             "        {\"\"}**Took Quiver (Special).**\n"
             "    }\n"
             "    ~ b16_has_quiver = 1\n")
    alab = ("Arrows (to 6)" if n >= 6 else "up to %d Arrows" % n)
    return ("+ { b16_arrows < 6 } [Take " + alab + ".] **Take " + alab + ".**\n"
            + sp
            + "    ~ b16_arrows = b16_arrows + sp%d\n" % sid
            + extra
            + "    **Took {sp%d} Arrows. Arrows: {b16_arrows}.**\n" % sid
            + "+ [Leave the Arrows.] **Leave the Arrows.**\n"
            + "    **Left the Arrows.**\n"
            + "-\n")


# R5/tunnel-sweep (book16) CRASH FIX: take/leave branches formerly ended
# ->-> (tunnel return) in a normal-divert sect knot (no tunnel frame) --
# inkcpp_cl pop_frame crash (B21 R2 / B29 R5 class). Branches now fall
# through the "-" gather to the continuation below (Rope/Sack takes,
# then ->sect163; no stitch to skip in sect329).
def _gold_take(sid, n):
    return ("+ [Take %d Gold Crowns.] **Take %d Gold Crowns.** ->\n" % (n, n)
            + "    ~ temp gb%d = gold\n" % sid
            + "    ~ add_gold(%d)\n" % n
            + "    { gold - gb%d > 0:\n" % sid
            + "        {\"\"}**Took {gold - gb%d} Gold Crowns. Gold: {gold}.**\n" % sid
            + "    }\n"
            + "    { gold - gb%d == 0:\n" % sid
            + "        {\"\"}**Pouch full. No Gold Crowns taken. Gold: {gold}.**\n"
            + "    }\n"
            + "+ [Leave the %d Gold Crowns.] **Leave the %d Gold Crowns.** ->\n" % (n, n)
            + "-\n")


def _sect329_takes():
    return ("// P10: sect329 list takes coded (Bow/Quiver+4Arrows/Dagger/"
            "ShortSword/13GC/Rope/Sack; take-any subset, caps enforced; "
            "single ->163 kept)\n"
            + "-> b16_offer_bow ->\n"
            + _quiver_take()
            + _arrows_take(329, 4)
            + "-> b16_offer_weapon(Dagger) ->\n"
            + "-> b16_offer_weapon(Sword) ->\n"
            + _gold_take(329, 13)
            + _tl_pack("b16_has_rope", "Rope")
            + _tl_pack("b16_has_sack", "Sack"))


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, old, new, tgt in RENAMES:
        add(sid, ("str",
                  "+ [%s] **%s** -> sect%d\n" % (old, old, tgt),
                  "+ [%s] **%s** -> sect%d\n" % (new, new, tgt)))
    seen = set()
    for sid, tgt, cond, kind in LEGS:
        pat = r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect%d" % tgt
        head = ""
        if sid not in seen:
            seen.add(sid)
            head = "// P10: %s\n" % _note(cond, kind)
        repl = head + r"+ {%s} [\1] **\1** -> sect%d" % (cond, tgt)
        add(sid, ("regex", pat, repl))
    add(329, ("str", "-> sect163\n", _sect329_takes() + "-> sect163\n"))
    return patches


PATCHES = build_patches()
GATE_SIDS = sorted({sid for sid, _t, _c, _k in LEGS})


def _target_of(line):
    m = re.search(r"->\s*sect(\d+)", line)
    return int(m.group(1)) if m else -1


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and _target_of(s) == tgt:
            return s
    return ""


def sect_choices(knot):
    return [ln.strip() for ln in knot.splitlines()
            if ln.strip().startswith("+") and "-> sect" in ln.strip()]


def _seg(text, start_marker, end_marker="===", ):
    i = text.find(start_marker)
    if i < 0:
        return ""
    j = text.find(end_marker, i + len(start_marker))
    return text[i:j if j >= 0 else len(text)]


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 16 first")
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
    for sid, tgt, cond, _kind in LEGS:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % cond):
            errors.append(f"sect{sid} gate missing (->sect{tgt}: {cond})")
        if _target_of(cl) != tgt:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    # Open fallback kept in every P10-gated knot.
    for sid in GATE_SIDS:
        gen += 1
        choices = sect_choices(tables.get(sid, ""))
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            errors.append(f"sect{sid} fallback gated (want open fallback)")
        if not any(c.startswith("+ [") for c in choices):
            errors.append(f"sect{sid} no ungated open choice remains (safe-leg rule)")
    # Renames landed (generic labels gone on renamed legs).
    for sid, _old, new, tgt in RENAMES:
        gen += 1
        if ("[%s]" % new) not in choice_line(tables.get(sid, ""), tgt):
            errors.append(f"sect{sid} named label {new} missing on ->sect{tgt}")
    # Already-gated legs preserved.
    for sid, frag in ALREADY_GATED:
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} already-gated leg missing ({frag}; P10 must preserve)")
    # Retained never gates a choice (census 0); END never gates a choice (census 0).
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                gen += 1
                if "b16_has_retained" in s:
                    errors.append(f"sect{sid} retained-gated choice found (census 0, want none)")
                if "lw_end" in s:
                    errors.append(f"sect{sid} END-gated choice found (census 0, want none)")
    # Sect93: GP gate kept, Scion route has no hook (no VAR invented).
    gen += 1
    if tables.get(93, "").count("b16_has_gm(GrandPathsmanship) == 1") != 1:
        errors.append("sect93 GP gate want exactly 1 (P10 must preserve)")
    gen += 1
    if "scion" in rules.lower() or any("scion" in ln.lower() for ln in tables.get(93, "").splitlines() if ln.strip().startswith(("+", "~"))):
        errors.append("Scion-kai state found (want no-hook: 0 setters book-wide)")
    # Sect60: gate-only knot, no combat, no Somm-plane term coded.
    gen += 1
    if "-> combat" in tables.get(60, ""):
        errors.append("sect60 combat call found (want gate-only, P1 ruling)")
    gen += 1
    if "b16_somm" in rules or "plane_of_darkness" in rules:
        errors.append("Somm Plane term found in rules (want deferred-no-hook)")
    # Sect236: wielding proxy gate, sibling open, no fire/spend semantics.
    gen += 1
    k236 = tables.get(236, "")
    if "b16_wielding_bow_or_qs() == 1" not in choice_line(k236, 308):
        errors.append("sect236 wielding gate missing on ->sect308")
    if not choice_line(k236, 131).startswith("+ ["):
        errors.append("sect236 sibling 131 gated/missing (want open)")
    if "b16_use_arrow" in k236 or "b16_arrows" in k236:
        errors.append("sect236 fire/spend semantics invented (want visibility-only)")
    gen += 1
    seg = _seg(rules, "=== function b16_wielding_bow_or_qs() ===")
    if "b16_bow_held() == 1" not in seg or "weapons ? Quarterstaff" not in seg:
        errors.append("rules wielding helper terms missing (bow_held / Quarterstaff)")
    # Sect65 elective Deathstaff leg kept open (FP ruling).
    gen += 1
    if not choice_line(tables.get(65, ""), 263).startswith("+ ["):
        errors.append("sect65->263 gated (want elective-use open, FP ruling)")
    # Sect345: Deathstaff +10 election shape + fn17 GWM alternative (R1).
    gen += 1
    k345 = tables.get(345, "")
    if ('combat_temp("Acolytes of Vashna", 40, 45, 0, 0, 0, delta345, 99)' not in k345
            or "~ temp delta345 = 10" not in k345
            or k345.count("~ delta345 = 15") != 2
            or k345.count("b16_deathstaff_active = 1") != 1
            or "+ { b16_has_deathstaff == 1 } [Use the Deathstaff.]" not in k345
            or 'combat("Acolytes of Vashna", 40, 45, 0, 0, 0)' not in k345
            or "-> sect26" not in k345 or "-> sect324" not in k345):
        errors.append("sect345 Deathstaff +10 election shape drifted (R1 delta345/gate coding held)")
    gen += 1
    for frag in ("GWM_Quarterstaff", "GWM_Spear"):
        if frag not in rules:
            errors.append(f"rules GWM slot {frag} missing (fn17 alternative cover)")
    seg = _seg(rules, "=== function b16_gwm_has_melee() ===")
    if "weapons ? Quarterstaff" not in seg or "weapons ? Spear" not in seg:
        errors.append("gwm_has_melee QS/Spear terms missing (fn17 R1 delta345 terms in knot)")
    seg = _seg(rules, "=== function b16_bonus_weaponmastery() ===")
    if "b16_deathstaff_active == 1" not in seg:
        errors.append("bonus_weaponmastery Deathstaff suppression term missing")
    # Sun Lord elections: no coded helpers/choice lines (census 0 invocation).
    gen += 1
    if "b16_kai_blast" in rules or "b16_ignited" in rules:
        errors.append("Sun Lord election helper found (want no-code deferred)")
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and "blast" in s.lower():
                gen += 1
                errors.append(f"sect{sid} blast election choice found (census 0)")
    # Danger intact: ungated-coded, suffix + sibling preserved.
    for sid, tgt in sorted(DANGER.items()):
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl or cl.startswith("+ {"):
            errors.append(f"sect{sid} danger leg {tgt} gated/missing (want ungated-coded)")
        if "(Danger!)" not in cl:
            errors.append(f"sect{sid} danger suffix missing")
        if not choice_line(tables.get(sid, ""), 110).startswith("+ ["):
            errors.append("sect235 sibling 110 gated/missing (want open)")
    # No gated choice leg targets a pure-death terminal.
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                gen += 1
                if _target_of(s) in PURE_DEATH:
                    errors.append(f"sect{sid} gated leg ->sect{_target_of(s)} pure-death (census drift)")
    # Fully-gated scan: none justified in B16.
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = sect_choices(k)
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    gen += 1
    if gated_only != []:
        errors.append(f"fully-gated knots {gated_only} (want [] in B16)")
    # P9 bow preserved: fire-leg gates + 1 arrow erase per target.
    for sid, tgt in FIRE_LEGS:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % BOW1):
            errors.append(f"sect{sid}->{tgt} bow gate missing/drift (P10 must preserve P9)")
    for sid in ERASE_TARGETS:
        gen += 1
        if tables.get(sid, "").count("b16_use_arrow()") != 1:
            errors.append(f"sect{sid} arrow erase want 1x (P9 drift)")
    gen += 1
    k330 = tables.get(330, "")
    if "pick330 >= b16_arrows" not in k330 or "b16_use_arrow()" in k330:
        errors.append("sect330 pick-spend shape drifted (P9/P1 coding held)")
    # P5 terminals preserved.
    for sid in sorted(PURE_DEATH):
        gen += 1
        k = tables.get(sid, "")
        if not re.search(r"->\s*game_over", k) or re.search(r"->\s*sect\d+", k):
            errors.append(f"sect{sid} pure-death terminal changed (P5 drift)")
    # Sect329 takes coded (P10 gap fix): offers, caps, toggles, divert kept.
    gen += 1
    k329 = tables.get(329, "")
    for frag, want in (("b16_offer_bow", 1), ("b16_offer_weapon(Dagger)", 1),
                       ("b16_offer_weapon(Sword)", 1), ("add_gold(13)", 1),
                       ("~ b16_has_rope = 1", 1), ("~ b16_has_sack = 1", 1),
                       ("~ b16_arrows = b16_arrows + sp329", 1),
                       ("b16_use_arrow()", 0)):
        if k329.count(frag) != want:
            errors.append(f"sect329 {frag} want x{want}, got x{k329.count(frag)} (P10 take drift)")
    gen += 1
    if ("6 - b16_arrows" not in k329 or "{ b16_arrows < 6 }" not in k329
            or "10 - b16_arrows" in k329 or "b16_arrows < 10" in k329
            or k329.count("~ b16_has_quiver = 1") != 2
            or "-> sect163" not in k329 or MARKER not in k329):
        errors.append("sect329 cap6/quiver-set/divert/marker drift (want P2 list pattern)")
    gen += 1
    if "b16_has_sack" in tables.get(24, "") or "b16_has_sack" in tables.get(188, ""):
        errors.append("Sack toggle leaked into a P2 list knot (want sect329 only)")
    # Sack wiring in rules: VAR + pack_used + lose-pool + reset, x1ea.
    gen += 1
    if rules.count("VAR b16_has_sack = 0") != 1:
        errors.append("rules b16_has_sack VAR want exactly 1 declaration (P10)")
    seg = _seg(rules, "=== function pack_used() ===")
    if "+ b16_has_sack" not in seg:
        errors.append("rules pack_used Sack term missing (P10)")
    seg = _seg(rules, "=== function b16_lose_one_pack_item() ===")
    if "b16_has_sack == 1" not in seg or '"Sack"' not in seg:
        errors.append("rules lose-one Sack pool term missing (P10)")
    seg = _seg(rules, "=== function b16_reset_gear() ===")
    if "~ b16_has_sack = 0" not in seg:
        errors.append("rules reset_gear Sack clear missing (P10)")
    # Consumes audit: existing 0-safe consumes kept; no new consume in gates.
    gen += 1
    seg = _seg(rules, "=== function b16_require_meal() ===")
    if "~ meals = meals - 1" not in seg or "meals > 0" not in seg:
        errors.append("rules require_meal decrement/guard missing (P2/P3 drift)")
    gen += 1
    if "~ meals = meals - 1" not in tables.get(122, ""):
        errors.append("sect122 Meal deduction missing (P2 drift)")
    gen += 1
    seg = _seg(rules, "=== function drink_b16_laumspur() ===")
    if "laumspur <= 0" not in seg or "~ laumspur = laumspur - 1" not in seg:
        errors.append("rules Laumspur drink guard/decrement missing (WIZ drift)")
    gen += 1
    seg = _seg(rules, "=== function b16_pay_gold(n) ===")
    if "add_gold(neg)" not in seg or "before - gold" not in seg:
        errors.append("rules pay_gold clamp/actual missing (P2 drift)")
    gen += 1
    if "-> b16_lose_n_pack_items(3) ->" not in tables.get(4, "") \
            or "-> b16_lose_n_pack_items(2) ->" not in tables.get(92, ""):
        errors.append("sect4/92 pack-loss calls missing (P2 drift)")
    gen += 1
    for sid in (57, 92, 94, 157, 225):
        if tables.get(sid, "").count("b16_has_helshezag = 0") != 1:
            errors.append(f"sect{sid} Helshezag-destroyed clear want x1 guarded (P2 drift)")
    gen += 1
    if tables.get(273, "").count("b16_has_vashna = 0") != 1 \
            or tables.get(316, "").count("b16_has_black_token = 0") != 1 \
            or tables.get(350, "").count("b16_has_deathstaff = 0") != 1:
        errors.append("named erase clears drifted (Vashna273/BlackToken316/Deathstaff350)")
    gen += 1
    seg = _seg(rules, "=== b16_lose_n_pack_items(n) ===")
    if "No Backpack items to lose." not in seg:
        errors.append("rules lose_n no-items loud print missing (P2 drift)")
    seg2 = _seg(rules, "=== b16_lose_one_weapon ===")
    if "No weapon to lose." not in seg2:
        errors.append("rules lose_one_weapon no-weapon loud print missing (P2 drift)")
    # Silver-retention ruling: no silver/quiver clear in any section knot;
    # plain Bow cleared only at source-named sects109/308 (R1 exceptions).
    gen += 1
    for frag in ("b16_has_silver_bow = 0", "b16_has_silver_bracers = 0",
                 "b16_has_jewelled_mace = 0", "b16_has_kagonite = 0",
                 "b16_has_quiver = 0"):
        hits = [sid for sid, k in sorted(tables.items()) if frag in k]
        if hits:
            errors.append(f"silver/quiver clear {frag} in sect knots {hits} (want none)")
    bow_hits = [sid for sid, k in sorted(tables.items()) if "b16_has_bow = 0" in k]
    if bow_hits != [109, 308]:
        errors.append(f"plain-bow clears in sect knots {bow_hits} (want R1 exceptions [109, 308] only)")
    gen += 1
    k82 = tables.get(82, "")
    if k82.count("weapons = ()") != 1 or "b16_has_bow = 0" in k82:
        errors.append("sect82 hand-weapon erase drifted (want LIST-only, Bow retained)")
    gen += 1
    seg = _seg(rules, "=== function b16_lose_one_pack_item() ===")
    if "silver" in seg.lower():
        errors.append("silver term in pack-loss pool (want pack toggles only)")
    gen += 1
    hb = rules[rules.find("=== function b16_bow_held() ==="):rules.find("=== function b16_use_arrow() ===")]
    if "b16_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b16_bow_held silver term missing (WIZ/P9 drift)")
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
    print("p10: GM plain new=33 (AM3 KS3 TE4 GP4 KA15 MM2 KSU1 DEL1) "
          "GM-guardian new=7 GM-sunknight new=5 somm new=3 item new=7 "
          "wield new=1 sect329 takes x1 knot already-gated-GM-kept=10 "
          "somm-kept=4 item-kept=2 bow-kept=14 fully-gated=[]")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
