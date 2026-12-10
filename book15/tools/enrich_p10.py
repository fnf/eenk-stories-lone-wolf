#!/usr/bin/env python3
"""P10 review (discipline/possession/Sommerswerd gate audit + consumes
audit + silver-retention ruling) for Book 15 (idempotent).

Closes P2/P9-deferred formal gates (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes, no invented diverts), B14-P10 pattern
re-derived for B15. Composes after P9 (safe-leg-only gating: danger
legs stay ungated-coded, danger kept intact).

Discipline census (source sentence scan, discipline name + link in one
sentence; both paragraph-splitting methods agree): GM positive legs 44
(47 mentions; dual GH/GP OR legs sects15/191/321). Already gated at
P2/WIZ: 18 legs (GP+SunKnight 11/175/192/333, KaiAlchemy+SunKnight
18/347/158/291, KaiAlchemy-not-SunKnight mid leg 158, KaiAlchemy plain
22/290, AnimalMastery+Guardian 107/173/320, Assimilance+Guardian 159,
KaiSurge+Guardian 22/279, GrandHuntmastery plain 304).
Formalized here (labels as drafted, visibility-only gates, open fallback
sibling kept in every knot):
- GM 26 legs: KaiAlchemy 9 (14/30/85/217/233/235/242/274/295),
  AnimalMastery 3 (78/217/262), GrandPathsmanship 3 single
  (80/261/300) + 3 dual GH-or-GP legs (15/191/321 ->214; source
  sentence joins the two names with or, coded as OR, neither conjunct
  dropped), MagiMagic 3 (94/139/274), GrandNexus 2 (239/274),
  Assimilance 1 (100), KaiSurge 1 (217), GrandHuntmastery 1 single
  (40). GrandWeaponmastery/Deliverance/Telegnosis/KaiScreen positive
  link legs 0.
- Retained positive legs 0: no retained discipline name (plain
  Weaponmastery/AnimalControl/Curing/Invisibility/Huntmastery/
  Pathsmanship/Psi-surge/Psi-screen/Nexus plain forms/Divination)
  ties to a link in its sentence; retained narrative uses only
  (auto-coded pathways, retained VAR always full, so a gate would be
  tautological). FP, no gate invented (B13/B14 retained ruling
  mirrored at census 0).
- Rank-only leg 1: sect223 ->127 gated Guardian>=5 (rank word alone
  in its link sentence; complement leg ->204 kept open).
- Sommerswerd 1 leg formalized (42->271; condition
  has_sommerswerd()==1, toolkit Special LIST idiom): possession is a
  real distinction in coded state (New path grants no Sommerswerd;
  Veteran path is a Yes/No toggle), not universal/tautological, and
  the knot keeps its open sibling. Combat Somm bonuses stay P1-coded
  (not choice legs); sect271 Somm mention is narrative with no link
  in its sentence (FP, no gate).
Guardian legs post-P10: 6 already gated conjunctions (AM 107/173/320,
Assimilance 159, KaiSurge 22/279) + rank-only 223 formalized here.

Item possession legs (non-Bow): already gated 5 (Rope 37, GreenKey
109/212, SignetRing 204, Meal 187). Formalized here: Silver Rod
220->27 (b15_has_silver_rod toggle; open sibling kept). OR-group
check: the sect220 link sentence names the Silver Rod alone (no
group to widen). Bow legs: 13 already gated at P9 (BOW1 x11 + BOW3
x2 inbound 47/343->180, R1), asserted preserved. All other item link-sentences: 0 further
possession legs (toggles for Lantern/Hourglass/BrassKey/Wine/Bottle/
String/BoarWhip/JadinAmulet/Bowstring/Kagonite/Scabbard/Vashna/
Helshezag/JewelledMace/SilverBracers have 0 name+link sentences;
Laumspur/Alether/Floroa/Quiver/SilverBow/Gold likewise 0).
R2: Oede/Sabito 292->212 gated at P2 on the Vet carry-over dose toggle
(b15_has_oede_sabito; 0 in-book gains book-wide, consumed at sect212).
Negation/fallback legs (do-not-possess / unless / without / yet-to
wording in the link sentence) 59 censused, kept open as coded
(incl. the P2 complement-gated sect158 mid leg, preserved).

END legs: complementary choice pairs censused 1 (sect209: <=15
->181 / >=16 ->301). The <=15 leg is the P5 danger leg to a pure-
death terminal and stays ungated-coded per the danger lock; only
the safe >=16 leg is formalized here (lw_end>=16, danger sibling
kept open, pair not claimed exactly-one-visible). Other END-word
branches are RNT-threshold mods (sects63/86/207), combat-win
branches, or forced assignments (sect156 cap) -- none are END choice
visibility; sect209 is the sole END choice pair.

Consumes audit (0-safe, loud, source-erasure only): kept unchanged --
meal decrements (rules require-meal + sect68 gated deduction),
Laumspur dose decrement (rules drink tunnel), sect156 wipe
(Meals/Laumspur/Alether erased), Alether drink clears its toggle
(slot-free, rules offer tunnel), arrow erases at P9 targets (x9),
sect203 pack losses + sacrifice legs, Floroa dose held inert (0
later use sects, no section-knot clear), Rope at sect211 retained
(no erase sentence for the Rope; the lose verb in that sentence is
the END loss), GreenKey at sect304 retained, Gold never transacts
in section knots. Erasure-sentence census per item logged in
decisions.log (p10-consumes). New P10 gates invent no consume.

Silver-retention ruling (sect203 only, coded as invariants below +
rules.ink comment): the sole bow-loss sentence book-wide is the
sect203 sacrifice clause (bow + special + erase tokens; Silver Bow
sentences 0 at sect203 and 0 book-wide in section files; quiver
token 0). Shape differs from B14 forced-loss sects: sect203 is a
player-choice sacrifice of 1 Special Item OR the plain Bow (P2
coded legs kept). Ruling: the Bow sacrifice leg clears ONLY the
plain Bow flag; the Silver Bow is lost only via the Special
sacrifice leg when the player chooses it and the deterministic
Special-pool order reaches the Silver Bow toggle (pool order kept
in rules). Quiver is likewise untouched by the Bow leg (named at
sect203: 0). A silver-only shooter choosing the Bow leg is
impossible (leg gated on plain Bow held); choosing Special may or
may not cost the Silver Bow per pool order -- coded shape kept.

Fully-gated knots post-P10 (all sect choice lines gated): [180]
only (pre-existing P9 aim-hub exception: sole inbound 47/343 BOW3-gated (R1 total-3 chain; entry spends 2)
aim legs BOW1 asserted below). Sect209/223 are NOT
fully gated (danger/complement siblings stay open). Any other
fully-gated knot fails loud.
Danger: 209->181 + 291->334 kept ungated-coded (P5 locks intact;
new gates at 209 safe leg + GM legs leave open siblings in every
knot). Notice: {} intact. Gated legs to pure-death terminals: 0
(asserted over all gated sect choice legs).

Section numbers, stat numbers and Ink code templates only. Choice
labels are captured by regex, never copied. Emitted Ink uses bare
**bold**; tools/fix_bold_cond.py guards it later.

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
BOOK15 = HERE.parent
FULL = BOOK15 / "build" / "full"
CHUNKS = book_paths(BOOK15).chunks
RULES = BOOK15 / "rules.ink"

MARKER = "// P10:"

BOW1 = "b15_bow_held() == 1 and b15_has_quiver == 1 and b15_arrows >= 1"
BOW3 = "b15_bow_held() == 1 and b15_has_quiver == 1 and b15_arrows >= 3"


def _gm(d):
    return "b15_has_gm(%s) == 1" % d


KA = _gm("KaiAlchemy")
AM = _gm("AnimalMastery")
GP = _gm("GrandPathsmanship")
GH = _gm("GrandHuntmastery")
MAGI = _gm("MagiMagic")
GN = _gm("GrandNexus")
ASSIM = _gm("Assimilance")
KSURGE = _gm("KaiSurge")
DUAL = "(%s or %s)" % (GH, GP)

# Gate legs: (sid, target, condition-inside-braces, note-kind).
# kind: gm / gm-or / rank / somm / item / end
LEGS = [
    (14, 308, KA, "gm"),
    (15, 214, DUAL, "gm-or"),
    (30, 340, KA, "gm"),
    (40, 196, GH, "gm"),
    (42, 271, "has_sommerswerd() == 1", "somm"),
    (78, 102, AM, "gm"),
    (80, 202, GP, "gm"),
    (85, 136, KA, "gm"),
    (94, 110, MAGI, "gm"),
    (100, 223, ASSIM, "gm"),
    (139, 110, MAGI, "gm"),
    (191, 214, DUAL, "gm-or"),
    (209, 301, "lw_end >= 16", "end"),
    (217, 331, AM, "gm"),
    (217, 9, KSURGE, "gm"),
    (217, 152, KA, "gm"),
    (220, 27, "b15_has_silver_rod == 1", "item"),
    (223, 127, "b15_is_guardian() == 1", "rank"),
    (233, 340, KA, "gm"),
    (235, 104, KA, "gm"),
    (239, 109, GN, "gm"),
    (242, 339, KA, "gm"),
    (261, 48, GP, "gm"),
    (262, 168, AM, "gm"),
    (274, 143, MAGI, "gm"),
    (274, 338, KA, "gm"),
    (274, 265, GN, "gm"),
    (295, 232, KA, "gm"),
    (300, 173, GP, "gm"),
    (321, 214, DUAL, "gm-or"),
]

DANGER = {209: 181, 291: 334}
PURE_DEATH = {82, 128, 181, 210, 288, 334}
# Fully-gated knots allowed post-P10 (justified; see header).
FULLY_GATED_WANT = [180]

# Already-gated GM/Guardian/SunKnight legs preserved (P2/WIZ).
ALREADY_GATED = [
    (11, "b15_has_gm(GrandPathsmanship) == 1 and b15_is_sun_knight() == 1"),
    (18, "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 1"),
    (22, "b15_has_gm(KaiAlchemy) == 1"),
    (22, "b15_has_gm(KaiSurge) == 1 and b15_is_guardian() == 1"),
    (107, "b15_has_gm(AnimalMastery) == 1 and b15_is_guardian() == 1"),
    (158, "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 1"),
    (158, "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 0"),
    (159, "b15_has_gm(Assimilance) == 1 and b15_is_guardian() == 1"),
    (173, "b15_has_gm(AnimalMastery) == 1 and b15_is_guardian() == 1"),
    (175, "b15_has_gm(GrandPathsmanship) == 1 and b15_is_sun_knight() == 1"),
    (192, "b15_has_gm(GrandPathsmanship) == 1 and b15_is_sun_knight() == 1"),
    (279, "b15_has_gm(KaiSurge) == 1 and b15_is_guardian() == 1"),
    (290, "b15_has_gm(KaiAlchemy) == 1"),
    (291, "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 1"),
    (304, "b15_has_gm(GrandHuntmastery) == 1"),
    (320, "b15_has_gm(AnimalMastery) == 1 and b15_is_guardian() == 1"),
    (333, "b15_has_gm(GrandPathsmanship) == 1 and b15_is_sun_knight() == 1"),
    (347, "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 1"),
]

# Already-gated non-Bow item legs preserved (P2).
ITEM_GATED = [
    (37, "b15_has_rope == 1"),
    (109, "b15_has_green_key == 1"),
    (187, "meals > 0"),
    (204, "b15_has_signet_ring == 1"),
    (212, "b15_has_green_key == 1"),
]

# P9 fire legs preserved (BOW1 x11 + BOW3 x2 inbound 47/343->180, R1).
FIRE_LEGS = [(20, 76), (47, 180), (69, 278), (101, 241), (118, 270),
             (147, 241), (182, 241), (180, 111), (180, 38), (180, 228),
             (241, 321), (280, 170), (343, 180)]
ERASE_TARGETS = [38, 76, 111, 170, 228, 241, 270, 278, 321]


def _note(cond, kind):
    if kind == "gm-or":
        return "discipline OR gate GrandHuntmastery-or-GrandPathsmanship (open fallback kept)"
    if kind == "rank":
        return "rank gate Guardian>=5 (open complement fallback kept)"
    if kind == "somm":
        return "Sommerswerd possession gate (open sibling kept)"
    if kind == "item":
        return "Silver Rod possession gate (open sibling kept)"
    if kind == "end":
        return ("END safe-leg gate lw_end>=16 (danger leg 181 kept "
                "ungated-coded per P5 lock; open danger sibling kept)")
    m = re.search(r"b15_has_gm\((\w+)\)", cond)
    return "discipline gate %s (open fallback kept)" % (m.group(1) if m else cond)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # R1: generic draft Use-it labels on multi-discipline knots ->
    # named-discipline labels (regex ops below capture the new label).
    for _sid, _old, _new in (
            (217, "+ [Use it.] **Use it.** -> sect331\n", "+ [Use Animal Mastery.] **Use Animal Mastery.** -> sect331\n"),
            (217, "+ [Use it (2).] **Use it (2).** -> sect9\n", "+ [Use Kai-surge.] **Use Kai-surge.** -> sect9\n"),
            (217, "+ [Use it (3).] **Use it (3).** -> sect152\n", "+ [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect152\n"),
            (242, "+ [Use it.] **Use it.** -> sect339\n", "+ [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect339\n"),
            (274, "+ [Use it.] **Use it.** -> sect143\n", "+ [Use Magi-magic.] **Use Magi-magic.** -> sect143\n"),
            (274, "+ [Use it (2).] **Use it (2).** -> sect338\n", "+ [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect338\n"),
            (274, "+ [Use it (3).] **Use it (3).** -> sect265\n", "+ [Use Grand Nexus.] **Use Grand Nexus.** -> sect265\n")):
        add(_sid, ("str", _old, _new))
    seen = set()
    for sid, tgt, cond, kind in LEGS:
        pat = r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect%d" % tgt
        head = ""
        if sid not in seen:
            seen.add(sid)
            head = "// P10: %s\n" % _note(cond, kind)
        repl = head + r"+ {%s} [\1] **\1** -> sect%d" % (cond, tgt)
        add(sid, ("regex", pat, repl))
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


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 15 first")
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
    # Open fallback kept in every gated knot (180 is pre-existing P9, untouched).
    for sid in GATE_SIDS:
        gen += 1
        choices = sect_choices(tables.get(sid, ""))
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            errors.append(f"sect{sid} fallback gated (want open fallback)")
        if not any(c.startswith("+ [") for c in choices):
            errors.append(f"sect{sid} no ungated open choice remains (safe-leg rule)")
    # Sect209: END safe gate leaves danger leg 181 open (P5 lock).
    gen += 1
    cl181 = choice_line(tables.get(209, ""), 181)
    if not cl181 or cl181.startswith("+ {"):
        errors.append("sect209 danger leg 181 gated/missing (want ungated-coded)")
    # Sect223: rank gate leaves complement 204 open.
    gen += 1
    if not choice_line(tables.get(223, ""), 204).startswith("+ ["):
        errors.append("sect223 complement 204 gated/missing (want open)")
    # Sect42/220 open siblings kept.
    for sid, tgt in ((42, 134), (220, 290)):
        gen += 1
        if not choice_line(tables.get(sid, ""), tgt).startswith("+ ["):
            errors.append(f"sect{sid} open sibling {tgt} gated/missing (want open)")
    # Already-gated GM/Guardian/SunKnight legs preserved.
    for sid, frag in ALREADY_GATED:
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} already-gated leg missing ({frag}; P10 must preserve)")
    # Already-gated item legs preserved.
    for sid, frag in ITEM_GATED:
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} item gate missing ({frag}; P10 must preserve)")
    # Retained never gates a choice (census 0).
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "b15_has_retained" in s:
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
    # No gated choice leg targets a pure-death terminal.
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                gen += 1
                if _target_of(s) in PURE_DEATH:
                    errors.append(f"sect{sid} gated leg ->sect{_target_of(s)} pure-death (census drift)")
    # Fully-gated scan: only justified [180] may remain.
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = sect_choices(k)
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    gen += 1
    if gated_only != FULLY_GATED_WANT:
        errors.append(f"fully-gated knots {gated_only} (want {FULLY_GATED_WANT} justified only)")
    # Sect180 hub invariant (P9): sole inbound 47/343.
    inbound = {}
    for sid, k in tables.items():
        for m in re.finditer(r"->\s*sect(\d+)", k):
            inbound.setdefault(int(m.group(1)), set()).add(sid)
    gen += 1
    if sorted(inbound.get(180, ())) != [47, 343]:
        errors.append(f"sect180 inbound want [47, 343], got {sorted(inbound.get(180, ()))} (P9 chain drift)")
    # P9 bow preserved: fire-leg gates + 1 arrow erase per target.
    for sid, tgt in FIRE_LEGS:
        gen += 1
        want = BOW3 if (sid, tgt) in ((47, 180), (343, 180)) else BOW1  # R1 inbound total-3 chain
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % want):
            errors.append(f"sect{sid}->{tgt} bow gate missing/drift (P10 must preserve P9)")
    for sid in ERASE_TARGETS:
        gen += 1
        if tables.get(sid, "").count("b15_use_arrow()") != 1:
            errors.append(f"sect{sid} arrow erase want 1x (P9 drift)")
    # P5 terminals preserved.
    for sid in sorted(PURE_DEATH):
        gen += 1
        k = tables.get(sid, "")
        if not re.search(r"->\s*game_over", k) or re.search(r"->\s*sect\d+", k):
            errors.append(f"sect{sid} pure-death terminal changed (P5 drift)")
    # Consumes audit: existing erases kept; kept-item sects erase nothing.
    gen += 1
    k156 = tables.get(156, "")
    if "~ meals = 0" not in k156 or "~ laumspur = 0" not in k156 or "~ b15_has_alether = 0" not in k156:
        errors.append("sect156 Meals/Laumspur/Alether wipe missing (P2 drift)")
    gen += 1
    if "~ meals = meals - 1" not in rules or "~ laumspur = laumspur - 1" not in rules:
        errors.append("rules.ink meal/Laumspur decrement missing (P2/P3 drift)")
    gen += 1
    if "~ meals = meals - 1" not in tables.get(68, ""):
        errors.append("sect68 Meal deduction missing (P2 drift)")
    gen += 1
    seg = rules[rules.find("=== b15_offer_alether"):]
    seg = seg[:seg.find("===")] if "===" in seg[1:] else seg
    if "b15_has_alether = 0" not in seg and "b15_has_alether = 0" not in rules:
        errors.append("Alether drink slot-free clear missing (P3 drift)")
    gen += 1
    if any("b15_dose_floroa = 0" in k for k in tables.values()):
        errors.append("Floroa dose clear in a section knot (ruling: dose held inert)")
    gen += 1
    if "b15_has_rope = 0" in tables.get(211, ""):
        errors.append("sect211 Rope erase invented (source keeps Rope)")
    gen += 1
    if "b15_has_green_key = 0" in tables.get(304, ""):
        errors.append("sect304 GreenKey erase invented (source retains key)")
    gen += 1
    if any(re.search(r"~\s*(temp\s+\w+\s*=\s*)?gold\s*=", k) or "add_gold" in k for k in tables.values()):
        errors.append("gold transaction in a section knot (ruling: Gold never transacts at sects)")
    gen += 1
    k203 = tables.get(203, "")
    if k203.count("b15_lose_one_pack_item()") != 2 or "b15_lose_one_special_item()" not in k203:
        errors.append("sect203 pack/sacrifice loss calls missing (P2 drift)")
    # Silver-retention ruling (sect203 sacrifice shape): Bow leg clears
    # plain Bow only; no silver/quiver clear in any section knot.
    gen += 1
    if any("b15_has_silver_bow = 0" in k for k in tables.values()):
        errors.append("silver Bow clear found in a section knot (want rules-pool-only)")
    gen += 1
    if k203.count("~ b15_has_bow = 0") != 1 or "+ { b15_has_bow == 1 }" not in k203:
        errors.append("sect203 plain-Bow sacrifice leg missing/drift (want plain-only clear)")
    gen += 1
    if "b15_has_quiver = 0" in k203 or "b15_has_silver_bow = 0" in k203:
        errors.append("sect203 quiver/silver clear in knot (ruling: Bow leg plain-only)")
    gen += 1
    hb = rules[rules.find("=== function b15_bow_held() ==="):rules.find("=== function b15_use_arrow() ===")]
    if "b15_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b15_bow_held silver term missing (P9 drift)")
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
    print("p10: GM legs gated-new=26 (KaiAlchemy9 AnimalMastery3 GP3+dual3 Magi3 "
          "GN2 Assimilance1 KaiSurge1 GH1) retained-gated-new=0 rank-new=1 "
          "somm-new=1 item-new=1 (SilverRod) end-safe-new=1 (sect209->301) "
          "already-gated-GM-kept=18 item-kept=5 bow-kept=13 fully-gated=[180]")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
