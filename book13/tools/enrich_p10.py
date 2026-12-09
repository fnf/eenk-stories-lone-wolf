#!/usr/bin/env python3
"""P10 review2 (rank/possession/discipline gates + consumes) for Book 13.

Closes P2/P5/P9-deferred formal gates (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes, no invented diverts), B12-P10 pattern
re-derived for B13. Composes after P9 (safe-leg-only gating: danger
legs stay ungated-coded, danger3 intact).

Discipline census (source sentence scan, discipline name + link in one
sentence): 63 positive legs = GM 56 (9 already gated at P2: 85/117/198/
213/240/253/286/289/348) + retained 7 (206->111 Divination, 127+308
Nexus/Psi-surge/Invisibility x3 each). Formalized here (labels kept,
visibility-only gates, open fallback sibling kept in every knot):
- GM 47 legs: 2->97 GP, 7->257 GP, 8->154 Assimilance + 8->207 Animal
  Mastery (Use-it leg), 13->88 GN, 19->339 AM, 37->76 Deliverance,
  62->209 AM, 65/148/194->80 Kai-surge, 72->334 Magi + 72->264
  Kai-alchemy, 79/164/178->67 Telegnosis, 84->7 AM, 103->226 GN +
  103->307 Kai-alchemy, 110->55 GP+GN (AND gate), 112->195 Assimilance,
  118->249 GN, 123->215 Kai-alchemy + 123->51 Magi, 140->56 AM,
  142/288->324 GN, 150->91 AM, 153->124 Assimilance, 155->19 GP,
  163->194 Kai-screen, 171->257 GP, 172->334 Magi + 172->264
  Kai-alchemy, 177->137 Kai-alchemy + 177->345 Magi, 188->203 GN,
  190->144 Magi + 190->185 Kai-alchemy, 192/261->326/330 Kai-alchemy,
  266->211 Kai-screen, 273->339 AM, 279->190 Assimilance, 284->49
  Grand Huntmastery, 300->236 Kai-screen, 318->151 AM.
- Retained 1 leg: 206->111 RetDivination (open sibling ->32 kept).
Kept OPEN (logged): 127+308 retained triples x3 (no ungated sibling in
knot; retained VAR is full-list by default and only ever reset to full,
so gating would be tautological and break safe-leg-only) + 204->82
(generic Kai-skills wording, no named discipline in source sentence;
no discipline invented).
Possession gates formalized (labels kept, open siblings kept):
- 16->277 Baylon fungi (sole inbound 277; consume coded at 277 P3).
- 119->158 + 280->126 Cener Robe+Mask (160 P2 gate precedent; wearing
  only, no consume stated, none invented).
Already gated kept: P2 GM 9 + item 7 (95 Map/GoldKey, 347 CopperKey,
159/222/290 Sommerswerd, 160 Robe+Mask) + P9 Bow 11 legs.
Rank gates: census-none coded. Rank-title sentence scan = 1 hit
(sect114 combatant title, forced single ->5, no choice); 8 rank-word
sects (37/62/126/148/163/206/258/306) carry no title+link condition.
No sect option requires a GM rank/title, so no b13_gm_count/b13_is_*
threshold gate is invented (helpers remain for the QA-gate tests).
Excess-GM learn: census-none. Learn/acquire + discipline-name scans =
0 sects granting a new GM discipline in-book (learn-word sentences
with a link are the Use-it option legs above), so no learn coding and
no excess +1 CS/+2 END application exists to code (wizard log timing
note stands moot).
Item-use consumes re-census: drink-word sentences 0/350; dose-name +
use-verb + link sentences 0; Restrainer/Mirror/Bowl/Tobacco/Berries/
Rope use-verb + link sentences 0 (take-only mentions). No voluntary
drink/use offer invented at P10 time (superseded R2: dose drink offers
coded in rules tunnels offer_b13_doses_pre/offer_b13_laumspur).
Existing consumes audited kept: fungi clear at 277 (P3), Laumspur
dose-1 post-combat offer (rules P3), meal eat-1 (rules P2/P3), arrows
at P9 fire targets. Keys/Sommerswerd/Robe+Mask
gates carry no consume (none stated in source, none invented).
sect221 ruling: source names only the generic Bow dropped (0 Silver
Bow sentences in sect221), so the P9 normal-Bow-only loss is KEPT
(silver-only shooter retains Silver Bow after 221; logged divergence,
no silver loss invented).
Arrow/Bow retrieval: arrow-retrieve sentences 0 at 31/157/297 (arrows
stay in targets; no arrow take-back coded). Bow pair coded: sect157
discards the normal Bow pre-combat (source discard sentence; silver
kept per the 221 ruling) and sect297 retrieves it had-guarded (both
bow flags 0) after the 31/157 wins; 31-path (no discard sentence)
already holds the Bow, so the retrieve is a 0-safe no-op there.
Danger: 12/70/268->30 kept ungated-coded (P5 danger3 intact; open
siblings 162 (+256 at 12) kept). Gated legs to pure-death terminals: 0.

Section numbers, stat numbers and Ink code templates only.
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks
RULES = BOOK13 / "rules.ink"

MARKER = "// P10:"

BOW1 = "{b13_bow_held() == 1 and b13_has_quiver == 1 and b13_arrows >= 1}"

# Gate legs: (sid, target, condition-inside-braces, old choice line).
# Labels are kept verbatim (visibility-only gating, 0 diverts changed).
def _gm(d):
    return "b13_has_gm(%s) == 1" % d


LEGS = [
    (2, 97, _gm("GrandPathsmanship"),
     "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect97"),
    (7, 257, _gm("GrandPathsmanship"),
     "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect257"),
    (8, 154, _gm("Assimilance"),
     "+ [Grand Mastery of Assimilance.] **Grand Mastery of Assimilance.** -> sect154"),
    (8, 207, _gm("AnimalMastery"),
     "+ [Use it.] **Use it.** -> sect207"),
    (13, 88, _gm("GrandNexus"),
     "+ [Grand Nexus.] **Grand Nexus.** -> sect88"),
    (16, 277, "b13_has_baylon_fungi == 1",
     "+ [Some Baylon's Bough Fungi.] **Some Baylon's Bough Fungi.** -> sect277"),
    (19, 339, _gm("AnimalMastery"),
     "+ [Animal Mastery.] **Animal Mastery.** -> sect339"),
    (37, 76, _gm("Deliverance"),
     "+ [Deliverance.] **Deliverance.** -> sect76"),
    (62, 209, _gm("AnimalMastery"),
     "+ [The Discipline of Animal Mastery.] **The Discipline of Animal Mastery.** -> sect209"),
    (65, 80, _gm("KaiSurge"),
     "+ [The Grand Master Discipline of Kai-surge.] **The Grand Master Discipline of Kai-surge.** -> sect80"),
    (72, 334, _gm("MagiMagic"),
     "+ [Use it.] **Use it.** -> sect334"),
    (72, 264, _gm("KaiAlchemy"),
     "+ [Use it (2).] **Use it (2).** -> sect264"),
    (79, 67, _gm("Telegnosis"),
     "+ [Telegnosis.] **Telegnosis.** -> sect67"),
    (84, 7, _gm("AnimalMastery"),
     "+ [Animal Mastery.] **Animal Mastery.** -> sect7"),
    (103, 226, _gm("GrandNexus"),
     "+ [Use it.] **Use it.** -> sect226"),
    (103, 307, _gm("KaiAlchemy"),
     "+ [Use it (2).] **Use it (2).** -> sect307"),
    (110, 55, _gm("GrandPathsmanship") + " and " + _gm("GrandNexus"),
     "+ [Grand Pathsmanship and Grand Nexus.] **Grand Pathsmanship and Grand Nexus.** -> sect55"),
    (112, 195, _gm("Assimilance"),
     "+ [Assimilance.] **Assimilance.** -> sect195"),
    (118, 249, _gm("GrandNexus"),
     "+ [Grand Nexus.] **Grand Nexus.** -> sect249"),
    (119, 158, "(b13_has_cener_robe == 1 or b13_has_worn_robe == 1) and (b13_has_cener_mask == 1 or b13_has_worn_mask == 1)",
     "+ [Already wearing a Cener Robe and a Cener Mask.] **Already wearing a Cener Robe and a Cener Mask.** -> sect158"),
    (123, 215, _gm("KaiAlchemy"),
     "+ [Use it.] **Use it.** -> sect215"),
    (123, 51, _gm("MagiMagic"),
     "+ [Use it (2).] **Use it (2).** -> sect51"),
    (140, 56, _gm("AnimalMastery"),
     "+ [Animal Mastery.] **Animal Mastery.** -> sect56"),
    (142, 324, _gm("GrandNexus"),
     "+ [Grand Nexus.] **Grand Nexus.** -> sect324"),
    (148, 80, _gm("KaiSurge"),
     "+ [The Grand Master Discipline of Kai-surge.] **The Grand Master Discipline of Kai-surge.** -> sect80"),
    (150, 91, _gm("AnimalMastery"),
     "+ [Use it to exert control over this creature's mind.] **Use it to exert control over this creature's mind.** -> sect91"),
    (153, 124, _gm("Assimilance"),
     "+ [Grand Mastery of Assimilance.] **Grand Mastery of Assimilance.** -> sect124"),
    (155, 19, _gm("GrandPathsmanship"),
     "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect19"),
    (163, 194, _gm("KaiScreen"),
     "+ [The Grand Master Discipline of Kai-screen.] **The Grand Master Discipline of Kai-screen.** -> sect194"),
    (164, 67, _gm("Telegnosis"),
     "+ [Telegnosis.] **Telegnosis.** -> sect67"),
    (171, 257, _gm("GrandPathsmanship"),
     "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect257"),
    (172, 334, _gm("MagiMagic"),
     "+ [Use it.] **Use it.** -> sect334"),
    (172, 264, _gm("KaiAlchemy"),
     "+ [Use it (2).] **Use it (2).** -> sect264"),
    (177, 137, _gm("KaiAlchemy"),
     "+ [Use it.] **Use it.** -> sect137"),
    (177, 345, _gm("MagiMagic"),
     "+ [Use it (2).] **Use it (2).** -> sect345"),
    (178, 67, _gm("Telegnosis"),
     "+ [Telegnosis.] **Telegnosis.** -> sect67"),
    (188, 203, _gm("GrandNexus"),
     "+ [Grand Nexus.] **Grand Nexus.** -> sect203"),
    (190, 144, _gm("MagiMagic"),
     "+ [Use it.] **Use it.** -> sect144"),
    (190, 185, _gm("KaiAlchemy"),
     "+ [Use it (2).] **Use it (2).** -> sect185"),
    (192, 326, _gm("KaiAlchemy"),
     "+ [Kai-alchemy.] **Kai-alchemy.** -> sect326"),
    (194, 80, _gm("KaiSurge"),
     "+ [The Grand Master Discipline of Kai-surge.] **The Grand Master Discipline of Kai-surge.** -> sect80"),
    (206, 111, "b13_has_retained(RetDivination) == 1",
     "+ [Use your Magnakai Discipline of Divination.] **Use your Magnakai Discipline of Divination.** -> sect111"),
    (261, 330, _gm("KaiAlchemy"),
     "+ [The Grand Master Discipline of Kai-alchemy.] **The Grand Master Discipline of Kai-alchemy.** -> sect330"),
    (266, 211, _gm("KaiScreen"),
     "+ [Kai-screen.] **Kai-screen.** -> sect211"),
    (273, 339, _gm("AnimalMastery"),
     "+ [Animal Mastery.] **Animal Mastery.** -> sect339"),
    (279, 190, _gm("Assimilance"),
     "+ [The Grand Master Discipline of Assimilance.] **The Grand Master Discipline of Assimilance.** -> sect190"),
    (280, 126, "(b13_has_cener_robe == 1 or b13_has_worn_robe == 1) and (b13_has_cener_mask == 1 or b13_has_worn_mask == 1)",
     "+ [A Cener Robe and a Cener Mask.] **A Cener Robe and a Cener Mask.** -> sect126"),
    (284, 49, _gm("GrandHuntmastery"),
     "+ [Grand Huntmastery.] **Grand Huntmastery.** -> sect49"),
    (288, 324, _gm("GrandNexus"),
     "+ [Grand Nexus.] **Grand Nexus.** -> sect324"),
    (300, 236, _gm("KaiScreen"),
     "+ [The Grand Mastery of Kai-screen.] **The Grand Mastery of Kai-screen.** -> sect236"),
    (318, 151, _gm("AnimalMastery"),
     "+ [Use it.] **Use it.** -> sect151"),
]

DANGER = {12: 30, 70: 30, 268: 30}
DEATH_TERMS = [30, 42, 46, 99, 134, 166, 232, 294, 321]
# Retained legs kept OPEN (no ungated sibling; retained always held).
OPEN_RETAINED = [(127, 270), (127, 68), (127, 9), (308, 270), (308, 68), (308, 9)]


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    seen = set()
    for sid, tgt, cond, old_line in LEGS:
        gem = _gm_spec(cond)
        new_line = "+ {%s} %s" % (cond, old_line[2:])
        if sid not in seen:
            seen.add(sid)
            note = ("discipline/possession gate %s (open fallback kept)" % gem)
            new = "// P10: %s\n%s" % (note, new_line)
        else:
            new = new_line
        add(sid, ("str", old_line, new))
    # sect157: normal Bow discarded pre-combat (after the P9 arrow erase).
    anchor157 = ("// P9: arrow erase entry (sole 187 Fire inbound; 0-safe)\n"
                 "~ temp fired157 = b13_use_arrow()\n"
                 "{ fired157 == 1:\n"
                 "    **Fired 1 Arrow. Arrows: {b13_arrows}.**\n"
                 "}\n")
    add(157, ("str", anchor157,
              anchor157
              + "// P10: Bow discarded for hand weapon at sect157 (normal Bow only; silver kept per sect221 ruling; 0-safe had-guarded)\n"
              + "~ temp had157bow = b13_has_bow\n"
              + "{ had157bow == 1:\n"
              + "    ~ b13_has_bow = 0\n"
              + "    **Discarded Bow.**\n"
              + "}\n"))
    # sect297: Bow retrieved after the 31/157 fights (had-guarded, both
    # bow flags 0 only; no arrow take-back: 0 arrow-retrieve sentences).
    anchor297 = "// P2: Restrainer take record (Special Item; single ->308 kept)\n"
    add(297, ("str", anchor297,
              "// P10: Bow retrieved at sect297 (both bow flags 0; had-guarded 0-safe)\n"
              + "~ temp had297bow = b13_has_bow\n"
              + "{ had297bow == 0 and b13_has_silver_bow == 0:\n"
              + "    ~ b13_has_bow = 1\n"
              + "    **Retrieved Bow.**\n"
              + "}\n"
              + "// P2: Restrainer take record (Special Item; single ->308 kept)\n"))
    return patches


def _gm_spec(cond):
    m = re.search(r"b13_has_gm\((\w+)\)", cond)
    if m:
        return m.group(1)
    if "baylon" in cond:
        return "BaylonFungi"
    if "cener" in cond:
        return "CenerRobeMask"
    if "RetDivination" in cond:
        return "RetDivination"
    return "AND"


PATCHES = build_patches()
GATE_SIDS = sorted({sid for sid, _t, _c, _o in LEGS})


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and f"-> sect{tgt}" in s:
            return s
    return ""


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 13 first")
    if res is None:
        return 1
    patched, skipped = res
    # R2: sect119 gate is carried-or-worn (R1), so the verbatim "Already wearing"
    # label can lie for carried-only copies; rename post-gating (anchor needs draft text).
    for fname in CHUNKS:
        _p = FULL / fname
        _t = read_text(_p)
        _n = _t.replace("[Already wearing a Cener Robe and a Cener Mask.] **Already wearing a Cener Robe and a Cener Mask.**",
                        "[Have a Cener Robe and a Cener Mask.] **Have a Cener Robe and a Cener Mask.**")
        if _n != _t:
            write_text(_p, _n)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    # Gate verify: gate + divert preserved per leg; open fallback kept.
    for sid, tgt, cond, _old in LEGS:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % cond):
            errors.append(f"sect{sid} gate missing (->sect{tgt}: {cond})")
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    for sid in GATE_SIDS:
        gen += 1
        choices = [ln.strip() for ln in tables.get(sid, "").splitlines()
                   if ln.strip().startswith("+") and "-> sect" in ln.strip()]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            errors.append(f"sect{sid} fallback gated (want open fallback)")
        if not any(c.startswith("+ [") for c in choices):
            errors.append(f"sect{sid} no ungated open choice remains (safe-leg rule)")
    # Retained kept-open + generic kept-open legs stay ungated.
    for sid, tgt in OPEN_RETAINED + [(204, 82)]:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl or cl.startswith("+ {"):
            errors.append(f"sect{sid} kept-open leg {tgt} gated/missing (want OPEN)")
    gen += 1
    cl206 = choice_line(tables.get(206, ""), 32)
    if not cl206.startswith("+ ["):
        errors.append("sect206 open sibling ->32 gated/missing")
    # Danger3 intact: ungated-coded, suffix + siblings preserved.
    for sid, tgt in sorted(DANGER.items()):
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl or cl.startswith("+ {"):
            errors.append(f"sect{sid} danger leg {tgt} gated/missing (want ungated-coded)")
        if "(Danger!)" not in cl:
            errors.append(f"sect{sid} danger suffix missing")
    for sid, sibs in ((12, (162, 256)), (70, (162,)), (268, (162,))):
        for t in sibs:
            gen += 1
            if not choice_line(tables.get(sid, ""), t).startswith("+ ["):
                errors.append(f"sect{sid} danger sibling {t} gated/missing (want open)")
    # No gated choice leg targets a pure-death terminal (P5 census held).
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                t = int(re.search(r"-> sect(\d+)", s).group(1))
                gen += 1
                if t in DEATH_TERMS:
                    errors.append(f"sect{sid} gated leg ->sect{t} pure-death (census drift)")
    # Fully-gated scan: only the P9 bow invariant at 187 may remain.
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "-> sect" in ln.strip()]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    gen += 1
    if gated_only != [187]:
        errors.append(f"fully-gated knots {gated_only} (want [187] P9 bow invariant only)")
    # P2 gates preserved (GM 9 + item possession gates).
    for sid, frag in ((85, "b13_has_gm(GrandHuntmastery) == 1"),
                      (117, "b13_has_gm(KaiScreen) == 1"),
                      (198, "b13_has_gm(Telegnosis) == 1"),
                      (213, "b13_has_gm(KaiScreen) == 1"),
                      (240, "b13_has_gm(Telegnosis) == 1"),
                      (253, "b13_has_gm(KaiAlchemy) == 1"),
                      (286, "b13_has_gm(KaiScreen) == 1"),
                      (289, "b13_has_gm(KaiScreen) == 1"),
                      (348, "b13_has_gm(KaiScreen) == 1"),
                      (95, "b13_has_map_mogaruith == 1"),
                      (95, "b13_has_gold_key == 1"),
                      (347, "b13_has_copper_key == 1"),
                      (160, "(b13_has_cener_mask == 1 or b13_has_worn_mask == 1) and (b13_has_cener_robe == 1 or b13_has_worn_robe == 1)"),
                      (159, "has_sommerswerd() == 1"),
                      (222, "has_sommerswerd() == 1"),
                      (290, "has_sommerswerd() == 1")):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} P2 gate missing ({frag}; P10 must preserve)")
    # P9 preserved (Bow strict + erases + cap6 + picker labels).
    for sid in (72, 96, 132, 172, 184, 187, 190, 210, 276, 314):
        gen += 1
        need = "arrows >= 2" if sid == 210 else "arrows >= 1"
        k = tables.get(sid, "")
        if "b13_bow_held() == 1" not in k or "b13_has_quiver == 1" not in k or need not in k:
            errors.append(f"sect{sid} Bow strict missing (P10 must preserve P9)")
    gen += 1
    if BOW1 not in tables.get(72, ""):
        errors.append("sect72 canonical Bow gate missing (P10 must preserve P9)")
    for sid, cnt in ((31, 1), (39, 1), (43, 2), (104, 1), (157, 1),
                     (176, 1), (221, 1), (225, 1), (303, 1)):
        gen += 1
        if tables.get(sid, "").count("b13_use_arrow()") != cnt:
            errors.append(f"sect{sid} P9 arrow erase count drift (want {cnt})")
    for sid in (21, 227, 340):
        gen += 1
        if "6 - b13_arrows" not in tables.get(sid, ""):
            errors.append(f"sect{sid} cap6 arrows coding missing (P9 correction drift)")
    gen += 1
    if rules.count("[Bow (RNT +3)]") != 2 or "Bow (RNT +5)" in rules:
        errors.append("rules.ink Bow picker labels drift (want RNT +3 x2, P9)")
    # P5 terminals preserved.
    for sid in DEATH_TERMS:
        gen += 1
        k = tables.get(sid, "")
        if not re.search(r"->\s*game_over", k) or re.search(r"->\s*sect\d+", k):
            errors.append(f"sect{sid} pure-death terminal changed (P5 drift)")
    # Consume audit: fungi (277), Laumspur + meal decrements (rules), arrows.
    gen += 1
    k277 = tables.get(277, "")
    if "~ b13_has_baylon_fungi = 0" not in k277 or "Used Baylon" not in k277:
        errors.append("sect277 fungi consume missing (P3 drift)")
    gen += 1
    if "~ laumspur = laumspur - 1" not in rules or "~ meals = meals - 1" not in rules:
        errors.append("rules.ink Laumspur/meal consume missing (P2/P3 drift)")
    # No silver-Bow clear in any section knot (221/157 normal-Bow-only
    # ruling held; rules wizard stale-clears are creation-side only).
    gen += 1
    if any("b13_has_silver_bow = 0" in k for k in tables.values()):
        errors.append("silver Bow clear found (want normal-Bow-only losses)")
    gen += 1
    if "~ b13_has_bow = 0" not in tables.get(221, ""):
        errors.append("sect221 normal-Bow loss missing (P2/P9 drift)")
    # sect157 discard before combat; sect297 retrieve; no arrow take-back.
    k157 = tables.get(157, "")
    gen += 1
    idiscard = k157.find("~ b13_has_bow = 0")
    icombat = k157.find("-> combat(")
    if idiscard < 0 or icombat < 0 or idiscard > icombat:
        errors.append("sect157 Bow discard not before combat (want pre-combat)")
    gen += 1
    k297 = tables.get(297, "")
    if "had297bow ==" not in k297 or "~ b13_has_bow = 1" not in k297 or "Retrieved Bow." not in k297:
        errors.append("sect297 Bow retrieve coding missing")
    for sid in (31, 157, 297):
        gen += 1
        if "b13_arrows = b13_arrows +" in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow take-back found (want none: 0 retrieve sentences)")
    # Rank-title label census: no choice label names a rank title.
    rank_titles = ("Defender", "Guardian", "Sun Knight", "Sun Lord", "Sun Thane",
                   "Grand Thane", "Grand Crown", "Sun Prince", "Supreme Master")
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and "[" in s and "-> sect" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m and any(t in m.group(1) for t in rank_titles):
                    gen += 1
                    errors.append(f"sect{sid} rank-title choice label found (census drift)")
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
    print(f"p10: GM legs gated-new={47} retained-gated-new=1 possession-gated-new=3 "
          f"kept-open-retained=6 danger3-intact=3")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
