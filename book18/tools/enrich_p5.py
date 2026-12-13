#!/usr/bin/env python3
"""P5 formal discipline-gate audit for Book 18 (idempotent).

Mirrors Book 16 enrich_p10 / Book 17 enrich_p5 (B18 numbering reserves
P5 for this audit; B16 danger/media/bow mechanisms landed at B18 P4).
Visibility-only gates with open declinable fallbacks kept in every
knot; labels captured by regex, never copied (renames touch only the
generic/anaphoric labels on legs gated here). 0 diverts changed.

Formal census (source choice-paragraph scan over all 350 sects incl.
anchor text, cross-checked against the generated leg graph; every
generated sect leg classified exactly once, 496 total):
- gated sect-choice legs post-P5: 72 = disc plain 29 (24 new here +
  5 P2-kept) + disc+rank tier 25 (Guardian 4 / SunKnight 4 / SunLord 4
  / SunThane 3 / GrandThane 9 / below-SunThane complement 1; 19 new +
  6 P2-kept) + item possession 6 (Silver Seal x2 new; Platinum x2,
  Talisman, Oede-or-Matho P2-kept) + Somm possession 3 (all new) +
  bow 6 (P4 BOW1 kept) + price 3 (P2 gold legs kept); rank-only 0.
- ruled-open choice legs: history 9 (sects56/90/112/121/175/194/240/
  280/308) + healing-invocation 1 (sect219) + END-band 2 (sect30) +
  danger-locked 1 (sect232->251, P4 lock, ungated-coded) = 13.
- plain-open choice legs 132; plain diverts: forced single-leg knots
  204 + coded-branch (RNT bands / win-rounds / capped) 75.
  72 + 13 + 132 + 204 + 75 = 496.
- heat exemptions (in-knot, not choice legs): sects34/46/76/213/242
  identical unless-Platinum/Talisman/GrandNexus sentence coded as a
  conditional -3 END stanza here (P2 toggles + GM pick can all hold).

Rulings with no code (logged in decisions.log):
- History legs 9 OPEN final: no completed-books state exists in
  rules (0 setters/VARs; veteran_mode is the New/Vet wizard-path
  flag, not per-book history) -- B17 p5-history precedent mirrored.
- Mind legs 0: census proves no retained-mind/Psi-surge/Mindblast
  choice leg in B18 (sole Psi-surge invocation is narrative prose
  at sect95 with no choice leg). Healing-invocation leg sect219->269
  wording states a wish only (no possess condition) -> OPEN final.
- END-band legs sect30 both OPEN (reader self-check; B17 END-gated
  choice census 0 held here: no lw_end in any choice condition).
- Grand Thane tier: gate-unlock ONLY (p0-grand-thane). GT choice
  legs total 9 (P2 sects108/233/300 kept + new sects69/181/211/230x2/
  285). Magi-magic GT battle-spell targets sects9/82/322 have sole
  gated inbounds (sects300/285/230); no in-sect GT mechanics coded.
  Deliverance Kai-sign census 0 sect files book-wide (no gate).
- Talisman sect64->18 gate KEPT (P2): Vet carry-over step absent by
  the in-book-find precedent, but the forced gain at sect154 plus
  the generated loop sect154->...->sect64 makes the gate reachable
  in-book (asserted by BFS here).
- Sommerswerd barred NOWHERE in B18 (0 setters asserted; B18 delta
  vs B17); Somm possession legs gated at sects120/300/316.

Section numbers and Ink code templates only. Emitted Ink uses bare
**bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P5:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import html
import json
import os
import re
import sys
from collections import Counter, deque
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK18 = HERE.parent
FULL = BOOK18 / "build" / "full"
CHUNKS = book_paths(BOOK18).chunks
RULES = BOOK18 / "rules.ink"

MARKER = "// P5:"

BOW1 = "b18_bow_held() == 1 and b18_has_quiver == 1 and b18_arrows >= 1"


def _gm(d):
    return "b18_has_gm(%s) == 1" % d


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
GUARD = "b18_is_guardian() == 1"
SK = "b18_is_sun_knight() == 1"
SL = "b18_is_sun_lord() == 1"
ST = "b18_is_sun_thane() == 1"
GT = "b18_is_grand_thane() == 1"
SOMM = "has_sommerswerd() == 1"
SILVER = "b18_has_silver_seal == 1"

# Gate legs formalized at P5: (sid, target, condition, kind).
# kind: gm / gm-guardian / gm-sunknight / gm-sunlord / gm-sunthane /
# gm-grandthane / gm-below-sunthane / somm / item.
LEGS = [
    (3, 283, SILVER, "item"),
    (15, 221, KS, "gm"),
    (25, 221, KS, "gm"),
    (44, 252, TE, "gm"),
    (69, 187, GN + " and " + GT, "gm-grandthane"),
    (116, 47, AM, "gm"),
    (120, 101, SOMM, "somm"),
    (122, 46, KA, "gm"),
    (125, 47, AM, "gm"),
    (132, 79, KA, "gm"),
    (132, 254, KSU, "gm"),
    (142, 166, ASS + " and " + GUARD, "gm-guardian"),
    (145, 228, GH + " and " + GUARD, "gm-guardian"),
    (181, 320, ASS + " and " + GT, "gm-grandthane"),
    (186, 262, KA, "gm"),
    (189, 110, KSU, "gm"),
    (189, 174, KA, "gm"),
    (193, 283, SILVER, "item"),
    (196, 297, MM + " and " + SL, "gm-sunlord"),
    (200, 129, KA, "gm"),
    (200, 37, MM, "gm"),
    (203, 274, KA, "gm"),
    (203, 71, GN, "gm"),
    (205, 39, KS, "gm"),
    (206, 337, DEL + " and " + SK, "gm-sunknight"),
    (210, 61, TE, "gm"),
    (211, 26, TE + " and " + GT, "gm-grandthane"),
    (217, 66, TE + " and " + SL, "gm-sunlord"),
    (230, 322, MM + " and " + GT, "gm-grandthane"),
    (230, 281, KSU + " and " + GT, "gm-grandthane"),
    (232, 5, KA + " and " + SK, "gm-sunknight"),
    (232, 227, KA + " and " + ST, "gm-sunthane"),
    (232, 264, TE + " and " + SL, "gm-sunlord"),
    (250, 96, KS + " and " + GUARD, "gm-guardian"),
    (279, 39, KS, "gm"),
    (285, 82, MM + " and " + GT, "gm-grandthane"),
    (285, 225, KSU, "gm"),
    (289, 164, DEL + " and " + SK, "gm-sunknight"),
    (298, 47, AM, "gm"),
    (300, 267, SOMM, "somm"),
    (301, 273, KA + " and " + ST, "gm-sunthane"),
    (301, 52, KA + " and b18_is_sun_thane() == 0", "gm-below-sunthane"),
    (316, 98, SOMM, "somm"),
    (326, 148, GN, "gm"),
    (330, 221, KS, "gm"),
    (338, 2, KA, "gm"),
    (345, 149, GN + " and " + SK, "gm-sunknight"),
    (349, 325, GN, "gm"),
]

# Generic/anaphoric draft labels on legs gated here -> named labels
# (applied before the regex gate ops capture the label; B17 P5 pattern).
RENAMES = [
    (189, "Use it.", "Use Kai-surge.", 110),
    (189, "Use it (2).", "Use Kai-alchemy.", 174),
    (200, "Use it.", "Use Kai-alchemy.", 129),
    (200, "Use it (2).", "Use Magi-magic.", 37),
    (203, "Use it.", "Use Kai-alchemy.", 274),
    (203, "Use it (2).", "Use Grand Nexus.", 71),
    (300, "Unsheathe it.", "Unsheathe the Sommerswerd.", 267),
    (345, "Still alive.", "Use Grand Nexus (Sun Knight or higher).", 149),
]

# Heat-exemption knots: identical unless-Platinum/Talisman/GrandNexus
# sentence; the unconditional draft -3 stanza is wrapped conditional.
HEAT_SIDS = [34, 46, 76, 213, 242]
HEAT_COND = ("b18_has_platinum_amulet == 0 and b18_has_talisman_of_ishir == 0 "
             "and b18_has_gm(GrandNexus) == 0")
HEAT_OLD = ("~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n"
            "    -> game_over\n}\n-> sect316\n")
# R1: survivor print inside the conditional heat block (mirrors the
# _loss shape; the unconditional sect34 -4 loss prints via enrich_p2).
HEAT_NEW = ("{ %s:\n    ~ lw_end = lw_end - 3\n    ~ check_death()\n"
            "    {lw_dead:\n        -> game_over\n    }\n"
            "    {lw_dead == 0:\n"
            "        {\"\"}**Lost 3 ENDURANCE. (END: {lw_end})**\n"
            "    }\n}\n-> sect316\n"
            % HEAT_COND)

DANGER = {232: 251}  # P4 lock: stays ungated-coded, must not move at P5
PURE_DEATH = {21, 53, 117, 218, 223, 224, 251, 258, 332}

# Already-gated sect-choice legs preserved exact (P2 disc/rank/item/
# price + P4 bow), incl. the sect323 tunnel pay leg.
PRE_GATED = [
    (23, 113, "b18_has_oede == 1 or b18_has_matho_potion == 1"),
    (40, 291, GP + " and " + TE),
    (64, 321, GN),
    (64, 208, "b18_has_platinum_amulet == 1"),
    (64, 18, "b18_has_talisman_of_ishir == 1"),
    (75, 234, "gold >= 5"),
    (80, 196, BOW1),
    (94, 203, GH + " and " + SL),
    (108, 247, GN + " and " + GT),
    (114, 192, BOW1),
    (138, 103, "gold >= 2"),
    (156, 341, BOW1),
    (158, 178, BOW1),
    (220, 260, AM),
    (233, 247, GN + " and " + GT),
    (276, 54, KA + " and " + ST),
    (285, 243, BOW1),
    (287, 106, "b18_has_platinum_amulet == 1"),
    (293, 336, BOW1),
    (300, 9, MM + " and " + GT),
    (300, 172, ASS + " and " + GUARD),
    (300, 306, KA),
    (313, 169, DEL + " and " + GP),
    (323, 74, "gold >= 4"),
]
FIRE_LEGS = [(80, 196), (114, 192), (156, 341), (158, 178),
             (285, 243), (293, 336)]
ERASE_TARGETS = [178, 192, 243, 297, 334, 336, 341]

# History positive legs ruled open (no completed-books state).
HISTORY_LEGS = [(56, 284), (90, 348), (112, 348), (121, 204), (175, 292),
                (194, 348), (240, 279), (280, 147), (308, 348)]
# Invocation legs ruled open (wish wording, no possess condition).
HEALING_LEGS = [(219, 269)]
# END-band reader self-check legs ruled open.
END_LEGS = [(30, 232), (30, 177)]
# Grand Thane target sects: sole gated inbound sid(s).
GT_INBOUND = {9: [300], 26: [211], 82: [285], 187: [69], 281: [230],
              320: [181], 322: [230], 247: [108, 233]}
GT_SOURCE_SECTS = [69, 108, 181, 211, 230, 233, 285, 300]
# Plain legs in multi-leg knots (RNT bands / win-rounds / capped).
BRANCH_KNOTS = [10, 16, 19, 22, 33, 41, 50, 63, 65, 70, 72, 93, 101, 127,
                141, 143, 153, 159, 160, 162, 163, 195, 207, 248, 252, 281,
                291, 297, 303, 322, 328, 334, 336, 341, 343]

ITEM_FRAGS = ("b18_has_platinum_amulet == 1", "b18_has_talisman_of_ishir == 1",
              "b18_has_silver_seal == 1", "b18_has_oede == 1",
              "b18_has_matho_potion == 1")
RANK_HELPERS = ("b18_is_guardian()", "b18_is_sun_knight()", "b18_is_sun_lord()",
                "b18_is_sun_thane()", "b18_is_grand_thane()")


def _note(cond, kind):
    if kind == "gm-guardian":
        return "discipline+Guardian gate (open fallback kept)"
    if kind == "gm-sunknight":
        return "discipline+SunKnight gate (open fallback kept)"
    if kind == "gm-sunlord":
        return "discipline+SunLord gate (open fallback kept)"
    if kind == "gm-sunthane":
        return "discipline+SunThane gate (open fallback kept)"
    if kind == "gm-grandthane":
        return "discipline+GrandThane gate (open fallback kept)"
    if kind == "gm-below-sunthane":
        return "discipline-below-SunThane gate (open fallback kept)"
    if kind == "somm":
        return "Sommerswerd possession gate (open sibling kept)"
    if kind == "item":
        return "item possession gate (open sibling kept)"
    m = re.search(r"b18_has_gm\((\w+)\)", cond)
    return "discipline gate %s (open fallback kept)" % (m.group(1) if m else cond)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, old, new, tgt in RENAMES:
        pat = r"\+ (\{[^}]*\} )?\[%s\] \*\*%s\*\* -> sect%d" % (
            re.escape(old), re.escape(old), tgt)
        repl = r"+ \1[%s] **%s** -> sect%d" % (new, new, tgt)
        add(sid, ("regex", pat, repl))
    seen = set()
    for sid, tgt, cond, kind in LEGS:
        pat = r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect%d" % tgt
        head = ""
        if sid not in seen:
            seen.add(sid)
            head = "// P5: %s\n" % _note(cond, kind)
        repl = head + r"+ {%s} [\1] **\1** -> sect%d" % (cond, tgt)
        add(sid, ("regex", pat, repl))
    for sid in HEAT_SIDS:
        add(sid, ("str", "=== sect%d ===\n" % sid,
                  "=== sect%d ===\n// P5: heat exemption (unless Platinum "
                  "Amulet / Talisman of Ishir / Grand Nexus, deduct 3 END)\n"
                  % sid))
        add(sid, ("str", HEAT_OLD, HEAT_NEW))
    return patches


PATCHES = build_patches()
GATE_SIDS = sorted({sid for sid, _t, _c, _k in LEGS})


def parse_knot(body):
    """Sect legs of one knot: (kind, tgt, cond, label).

    kind choice = '+ [...] -> sectN' same line; tunnel = choice line
    ending in '->' whose block diverts to a sect; plain = bare
    '-> sectN' divert (forced / coded branch). Inline gather choices
    (take/leave/shop menus) carry no sect target and are not legs.
    """
    legs = []
    pending = None
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith("+"):
            pending = None
            mcond = re.match(r"\+\s*\{([^}]*)\}", s)
            cond = mcond.group(1).strip() if mcond else None
            mlabel = re.search(r"\[([^\]]*)\]", s)
            label = mlabel.group(1) if mlabel else ""
            mtgt = re.search(r"->\s*sect(\d+)\b", s)
            if mtgt:
                legs.append(("choice", int(mtgt.group(1)), cond, label))
            elif s.rstrip().endswith("->") and not s.rstrip().endswith("->->"):
                pending = (cond, label)
            continue
        if re.fullmatch(r"-(\s*\(.*\))?\s*", s):
            # R5/tunnel-sweep (book18): gather ends the weave, so a
            # pending trailing "->" expectation expires here (formerly
            # cleared by the exit branch's bare ->-> line, now removed
            # in p2 templates so branches fall through their gather).
            # A sect divert after the gather is plain continuation,
            # not a tunnel leg of the last choice.
            pending = None
            continue
        if s == "->->":
            pending = None
            continue
        mdiv = re.match(r"->\s*sect(\d+)\b", s)
        if mdiv:
            tgt = int(mdiv.group(1))
            if pending is not None:
                legs.append(("tunnel", tgt, pending[0], pending[1]))
                pending = None
            else:
                legs.append(("plain", tgt, None, ""))
    return legs


def _seg(text, start_marker, end_marker="===",):
    i = text.find(start_marker)
    if i < 0:
        return ""
    j = text.find(end_marker, i + len(start_marker))
    return text[i:j if j >= 0 else len(text)]


def source_dir():
    """Materials subdir holding sect*.htm (enrich_p4 pattern)."""
    cfg = json.loads((BOOK18 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    mat = Path(mat_env) if mat_env else HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _strip_tags(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def source_legs(src):
    """[(sid, tgt, para_text)] over maintext paras bearing sect links."""
    out = []
    for sid in range(1, 351):
        t = (src / ("sect%d.htm" % sid)).read_text(encoding="utf-8",
                                                   errors="replace")
        m = re.search(r'<div class="maintext[^"]*">(.*?)</div>\s*'
                      r'<p id="page-navigation"', t, re.S)
        body = m.group(1) if m else t
        for _attrs, inner in re.findall(r"<p([^>]*)>(.*?)</p>", body, re.S):
            links = re.findall(r'href="sect(\d+)\.htm"', inner)
            if links:
                txt = _strip_tags(inner)
                for tg in links:
                    out.append((sid, int(tg), txt))
    return out


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 18 first (then enrich_p1..p4)")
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
    legs_by_sid = {sid: parse_knot(tables.get(sid, ""))
                   for sid in range(1, 351)}
    flat = [(sid, k, t, c, l) for sid in range(1, 351)
            for (k, t, c, l) in legs_by_sid[sid]]
    legmap = {}
    for sid, k, t, c, l in flat:
        legmap.setdefault((sid, t), []).append((k, c, l))

    def cond_of(sid, tgt):
        v = legmap.get((sid, tgt), [])
        return v[0][1] if len(v) == 1 else "MULTI"

    def label_of(sid, tgt):
        v = legmap.get((sid, tgt), [])
        return v[0][2] if len(v) == 1 else ""

    # New gates coded exact (cond + divert preserved).
    for sid, tgt, cond, _kind in LEGS:
        gen += 1
        if cond_of(sid, tgt) != cond:
            errors.append("sect%d gate missing (->sect%d: %s)"
                          % (sid, tgt, cond))
    # Pre-existing P2/P4 gates preserved exact.
    for sid, tgt, cond in PRE_GATED:
        gen += 1
        if cond_of(sid, tgt) != cond:
            errors.append("sect%d pre-gated leg drift (->sect%d: %s)"
                          % (sid, tgt, cond))
    # Open fallback kept in every newly gated knot.
    for sid in GATE_SIDS:
        gen += 1
        ch = [(k, t, c) for (k, t, c, _l) in legs_by_sid[sid]
              if k in ("choice", "tunnel")]
        if ch and all(c for (_k, _t, c) in ch):
            errors.append("sect%d fallback gated (want open fallback)" % sid)
    # Renames landed on newly gated legs.
    for sid, _old, new, tgt in RENAMES:
        gen += 1
        if label_of(sid, tgt) != new:
            errors.append("sect%d named label missing on ->sect%d" % (sid, tgt))
    # Heat exemptions coded exact (sect34 keeps its unconditional -4).
    for sid in HEAT_SIDS:
        gen += 1
        k = tables.get(sid, "")
        if k.count("{ %s:" % HEAT_COND) != 1 or k.count("~ lw_end = lw_end - 3") != 1:
            errors.append("sect%d heat exemption missing/drift" % sid)
    gen += 1
    if tables.get(34, "").count("~ lw_end = lw_end - 4") != 1:
        errors.append("sect34 unconditional -4 stanza changed (want kept)")
    # Full leg census partition (every generated sect leg exactly once).
    kinds = Counter(k for (_s, k, _t, _c, _l) in flat)
    gen += 1
    if len(flat) != 496 or kinds != {"choice": 216, "tunnel": 1, "plain": 279}:
        errors.append("leg census %d %s (want 496 choice216/tunnel1/plain279)"
                      % (len(flat), dict(kinds)))
    forced = branch = 0
    branch_knots = []
    for sid in range(1, 351):
        legs = legs_by_sid[sid]
        plains = [x for x in legs if x[0] == "plain"]
        if not plains:
            continue
        if len(legs) == 1:
            forced += len(plains)
        else:
            branch += len(plains)
            branch_knots.append(sid)
    gen += 1
    if (forced, branch, branch_knots) != (204, 75, BRANCH_KNOTS):
        errors.append("plain split forced/branch %d/%d knots %s (want 204/75)"
                      % (forced, branch, branch_knots))
    # Gated census by class.
    n_disc = n_tier = n_item = n_somm = n_bow = n_price = n_rankonly = 0
    tier_sub = Counter()
    gated_set = set()
    for sid, k, t, c, _l in flat:
        if k not in ("choice", "tunnel") or not c:
            continue
        gated_set.add((sid, t))
        if BOW1 in c:
            n_bow += 1
        elif c == SOMM:
            n_somm += 1
        elif c.startswith("gold >="):
            n_price += 1
        elif any(f in c for f in ITEM_FRAGS):
            n_item += 1
        elif "b18_has_gm" in c and any(h in c for h in RANK_HELPERS):
            n_tier += 1
            if "b18_is_grand_thane() == 0" in c or "b18_is_sun_thane() == 0" in c:
                tier_sub["below"] += 1
            elif "b18_is_grand_thane" in c:
                tier_sub["grandthane"] += 1
            elif "b18_is_sun_thane" in c:
                tier_sub["sunthane"] += 1
            elif "b18_is_sun_lord" in c:
                tier_sub["sunlord"] += 1
            elif "b18_is_sun_knight" in c:
                tier_sub["sunknight"] += 1
            elif "b18_is_guardian" in c:
                tier_sub["guardian"] += 1
        elif "b18_has_gm" in c:
            n_disc += 1
        elif any(h in c for h in RANK_HELPERS):
            n_rankonly += 1
        else:
            errors.append("sect%d->%d gated leg unclassifiable (%s)"
                          % (sid, t, c))
    gen += 1
    if (n_disc, n_tier, n_item, n_somm, n_bow, n_price, n_rankonly) != (29, 25, 6, 3, 6, 3, 0):
        errors.append("gated census disc/tier/item/somm/bow/price/rankonly = "
                      "%s (want (29,25,6,3,6,3,0) = 72)"
                      % ((n_disc, n_tier, n_item, n_somm, n_bow, n_price, n_rankonly),))
    if dict(tier_sub) != {"guardian": 4, "sunknight": 4, "sunlord": 4,
                          "sunthane": 3, "grandthane": 9, "below": 1}:
        errors.append("tier subcounts %s (want guardian4/sunknight4/"
                      "sunlord4/sunthane3/grandthane9/below1)" % dict(tier_sub))
    # Ungated choice partition: history/healing/END/danger + plain-open.
    ungated_choices = {(s, t) for (s, k, t, c, _l) in flat
                       if k in ("choice", "tunnel") and not c}
    gen += 1
    if len(ungated_choices) != 145:
        errors.append("ungated choice legs %d (want 145 = 217-72)"
                      % len(ungated_choices))
    for sid, tgt in HISTORY_LEGS + HEALING_LEGS + END_LEGS:
        gen += 1
        if (sid, tgt) not in ungated_choices:
            errors.append("sect%d ruled-open leg ->%d gated/missing" % (sid, tgt))
    plain_open = ungated_choices - set(HISTORY_LEGS) - set(HEALING_LEGS) \
        - set(END_LEGS) - set(DANGER.items())
    gen += 1
    if len(plain_open) != 132:
        errors.append("plain-open choice legs %d (want 132)" % len(plain_open))
    # Danger lock held: sect232->251 ungated-coded with suffix.
    for sid, tgt in sorted(DANGER.items()):
        gen += 1
        if (sid, tgt) not in ungated_choices or "(Danger!)" not in label_of(sid, tgt):
            errors.append("sect%d danger leg %d gated/missing (P4 lock)"
                          % (sid, tgt))
    # Fully-gated scan: none (every choice knot keeps an open leg).
    gated_only = []
    for sid in range(1, 351):
        ch = [(k, t, c) for (k, t, c, _l) in legs_by_sid[sid]
              if k in ("choice", "tunnel")]
        if ch and all(c for (_k, _t, c) in ch):
            gated_only.append(sid)
    gen += 1
    if gated_only != []:
        errors.append("fully-gated knots %s (want [])" % gated_only)
    # No gated leg targets a pure-death terminal (danger leg ungated).
    for sid, t in sorted(gated_set):
        gen += 1
        if t in PURE_DEATH:
            errors.append("sect%d gated leg ->sect%d pure-death" % (sid, t))
    # Visibility-only: no END/consume terms in any choice condition.
    for sid, k, t, c, _l in flat:
        if k in ("choice", "tunnel") and c:
            gen += 1
            if "lw_end" in c or "b18_use_arrow" in c or "b18_pay_gold" in c \
                    or "b18_lose_" in c:
                errors.append("sect%d consume/END in gated choice (want "
                              "visibility-only)" % sid)
    # P4 bow preserved: fire gates + one arrow erase per target.
    for sid, tgt in FIRE_LEGS:
        gen += 1
        if cond_of(sid, tgt) != BOW1:
            errors.append("sect%d->%d bow gate drift (P5 must preserve P4)"
                          % (sid, tgt))
    for sid in ERASE_TARGETS:
        gen += 1
        if tables.get(sid, "").count("b18_use_arrow()") != 1:
            errors.append("sect%d arrow erase want 1x (P4 drift)" % sid)
    # P4 terminals preserved.
    for sid in sorted(PURE_DEATH):
        gen += 1
        k = tables.get(sid, "")
        if not re.search(r"->\s*game_over", k) or re.search(r"->\s*sect\d+", k):
            errors.append("sect%d pure-death terminal changed (P4 drift)" % sid)
    gen += 1
    if re.search(r"->\s*sect\d+", tables.get(350, "")) or "-> END" not in tables.get(350, ""):
        errors.append("sect350 victory terminal changed (P4 drift)")
    # Grand Thane: sole-inbound entry gates; no in-sect GT calls in
    # the Magi battle-spell target knots.
    def inbound(tgt):
        return sorted(sid for sid in range(1, 351)
                      if any(t == tgt for (_k, t, _c, _l) in legs_by_sid[sid]))
    for tgt, want in sorted(GT_INBOUND.items()):
        gen += 1
        if inbound(tgt) != want:
            errors.append("sect%d inbound %s (want GT sole gates %s)"
                          % (tgt, inbound(tgt), want))
    for sid in (9, 82, 322):
        gen += 1
        if "b18_is_grand_thane" in tables.get(sid, ""):
            errors.append("sect%d in-sect GT call found (want entry-gate only)" % sid)
    gen += 1
    gt_legs = sorted((s, t) for (s, t) in gated_set
                     if "b18_is_grand_thane() == 1" in (cond_of(s, t) or ""))
    if gt_legs != [(69, 187), (108, 247), (181, 320), (211, 26), (230, 281),
                   (230, 322), (233, 247), (285, 82), (300, 9)]:
        errors.append("Grand Thane gated legs %s (want 9)" % (gt_legs,))
    # Talisman loop: forced gain sect154 reaches the sect64 gate knot.
    gen += 1
    if tables.get(154, "").count("~ b18_has_talisman_of_ishir = 1") != 1:
        errors.append("sect154 talisman forced gain missing (want x1)")
    graph = {sid: sorted({t for (_k, t, _c, _l) in legs_by_sid[sid]})
             for sid in range(1, 351)}
    prev = {154: None}
    dq = deque([154])
    while dq:
        u = dq.popleft()
        for v in graph.get(u, []):
            if v not in prev:
                prev[v] = u
                dq.append(v)
    if 64 not in prev:
        errors.append("sect154->sect64 loop broken (talisman gate unreachable)")
    # rules: helpers, toggle wiring, no invented state/helpers.
    gen += 1
    for fn in ("b18_has_gm", "b18_is_guardian", "b18_is_sun_knight",
               "b18_is_sun_lord", "b18_is_sun_thane", "b18_is_grand_thane"):
        if rules.count("=== function %s(" % fn) != 1:
            errors.append("rules helper %s decl count drift" % fn)
    for frag, want in (("LIST_COUNT(grand_master) >= 5", "b18_is_guardian()"),
                       ("LIST_COUNT(grand_master) >= 6", "b18_is_sun_knight()"),
                       ("LIST_COUNT(grand_master) >= 7", "b18_is_sun_lord()"),
                       ("LIST_COUNT(grand_master) >= 8", "b18_is_sun_thane()"),
                       ("LIST_COUNT(grand_master) >= 9", "b18_is_grand_thane()")):
        seg = _seg(rules, "=== function %s ===" % want)
        if frag not in seg:
            errors.append("rules %s threshold missing (%s)" % (want, frag))
    seg = _seg(rules, "=== function pack_used() ===")
    for tog in ("b18_has_talisman_of_ishir", "b18_has_matho_potion", "b18_has_oede"):
        gen += 1
        if tog not in seg:
            errors.append("rules pack_used missing %s (toggle unwired)" % tog)
    seg = _seg(rules, "=== function b18_special_count() ===")
    for tog in ("b18_has_platinum_amulet", "b18_has_silver_seal"):
        gen += 1
        if tog not in seg:
            errors.append("rules special_count missing %s (toggle unwired)" % tog)
    seg = _seg(rules, "=== function b18_lose_one_pack_item() ===")
    for tog in ("b18_has_talisman_of_ishir", "b18_has_matho_potion", "b18_has_oede"):
        gen += 1
        if ("~ %s = 0" % tog) not in seg:
            errors.append("rules lose-one-pack missing %s clear" % tog)
    seg = _seg(rules, "=== function b18_reset_gear() ===")
    for tog in ("b18_has_platinum_amulet", "b18_has_silver_seal",
                "b18_has_talisman_of_ishir", "b18_has_matho_potion", "b18_has_oede"):
        gen += 1
        if ("~ %s = 0" % tog) not in seg:
            errors.append("rules reset_gear missing %s clear" % tog)
    gen += 1
    if "Veteran: carry Platinum Amulet?" not in rules \
            or "Veteran: carry Silver Seal?" not in rules \
            or "Veteran: carry Oede?" not in rules \
            or "Veteran: carry Matho's Potion?" not in rules:
        errors.append("rules Vet carry-over steps missing (toggle setter drift)")
    gen += 1
    set_sites = {tog: (rules.count("~ %s = 1" % tog)
                       + sum(tables[s].count("~ %s = 1" % tog)
                             for s in range(1, 351)))
                 for tog in ("b18_has_silver_seal", "b18_has_talisman_of_ishir",
                             "b18_has_matho_potion")}
    if any(v < 1 for v in set_sites.values()):
        errors.append("toggle setter sites missing %s" % set_sites)
    seg = _seg(rules, "VAR retained = (")
    gen += 1
    if seg.count("Ret") < 10 or "RetPsiSurge" not in seg or "RetNexus" not in seg:
        errors.append("rules retained x10 VAR not full (mind ruling base)")
    for banned in ("b18_completed_books", "b18_history", "b18_ever_been",
                   "b18_has_been", "b18_kai_sign", "b18_power_glyph",
                   "b18_hold_enemy"):
        gen += 1
        if banned in rules:
            errors.append("invented state/helper %s found in rules (want none)"
                          % banned)
    gen += 1
    if sum(tables[s].count("~ b18_somm_barred = 1") for s in range(1, 351)) != 0:
        errors.append("Sommerswerd-barred setter found (B18 census 0)")
    # Source census (fail-loud): positive-condition legs == gated set.
    src = source_dir()
    slegs = source_legs(src)
    gen += 1
    if len(slegs) != 496:
        errors.append("source legs %d (want 496)" % len(slegs))
    if Counter((s, t) for (s, t, _x) in slegs) != Counter((s, t) for (s, _k, t, _c, _l) in flat):
        errors.append("source/generated leg multiset drift (want identical 496)")
    neg = ("do not possess", "possess neither", "possess none",
           "never visited", "have never", "have not,", "or if you do not")
    pos = {(s, t) for (s, t, x) in slegs
           if re.search(r"If you (are still alive and you )?(possess|have a Bow|"
                        r"have sufficient|wish to pay)", x)
           and not any(n in x.lower() for n in neg)}
    gen += 1
    if pos != gated_set:
        errors.append("source positive legs %s != gated set (miss %s extra %s)"
                      % (len(pos), sorted(gated_set - pos)[:12],
                         sorted(pos - gated_set)[:12]))
    hist = {(s, t) for (s, t, x) in slegs
            if "previous lone wolf adventure" in x.lower()}
    gen += 1
    if hist != set(HISTORY_LEGS):
        errors.append("source history legs %s (want %s)" % (sorted(hist), HISTORY_LEGS))
    endb = {(s, t) for (s, t, x) in slegs if "endurance points score is" in x.lower()
            or x.lower().startswith("if it is 11 or more")}
    gen += 1
    if endb != set(END_LEGS):
        errors.append("source END-band legs %s (want sect30 x2)" % sorted(endb))
    heal = {(s, t) for (s, t, x) in slegs if "healing skills" in x.lower()}
    gen += 1
    if heal != set(HEALING_LEGS):
        errors.append("source healing-invocation legs %s (want sect219)" % sorted(heal))
    mind = [(s, t) for (s, t, x) in slegs
            if "mind discipline" in x.lower() or "psi-surge" in x.lower()
            or "mindblast" in x.lower()]
    gen += 1
    if mind != []:
        errors.append("source mind choice legs %s (want 0 census)" % mind)
    heat_src = []
    for sid in range(1, 351):
        t = (src / ("sect%d.htm" % sid)).read_text(encoding="utf-8",
                                                   errors="replace")
        m = re.search(r'<div class="maintext[^"]*">(.*?)</div>\s*'
                      r'<p id="page-navigation"', t, re.S)
        body = m.group(1) if m else t
        for _attrs, inner in re.findall(r"<p([^>]*)>(.*?)</p>", body, re.S):
            if _strip_tags(inner).startswith(
                    "Unless you possess a Platinum Amulet"):
                heat_src.append(sid)
                break
    gen += 1
    if heat_src != HEAT_SIDS:
        errors.append("source heat sects %s (want %s)" % (heat_src, HEAT_SIDS))
    gt_src = sorted({s for s in range(1, 351)
                     if "Grand Thane" in _strip_tags(
                         (src / ("sect%d.htm" % s)).read_text(
                             encoding="utf-8", errors="replace"))})
    gen += 1
    if gt_src != GT_SOURCE_SECTS:
        errors.append("source Grand Thane sects %s (want %s)"
                      % (gt_src, GT_SOURCE_SECTS))
    kai = [s for s in range(1, 351)
           if re.search(r"kai[- ]sign",
                        (src / ("sect%d.htm" % s)).read_text(
                            encoding="utf-8", errors="replace"), re.I)]
    gen += 1
    if kai != []:
        errors.append("Kai-sign sect files %s (want 0 census)" % kai)
    # Label audit for touched sids (<=85, no sect numbers, distinct).
    for sid in sorted(PATCHES):
        labs = []
        for (_k, _t, _c, lab) in legs_by_sid.get(sid, []):
            if lab and lab != "Continue.":
                labs.append(lab)
                if len(lab) > 85:
                    errors.append("sect%d label exceeds 85: %s" % (sid, lab[:60]))
                if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", lab):
                    errors.append("sect%d label has sect digits: %s" % (sid, lab[:60]))
        if len(labs) != len(set(labs)):
            errors.append("sect%d duplicate nav labels: %s" % (sid, labs))
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print("p5: explicit patched=%s skipped=%s generic=%d"
          % (sorted(patched), sorted(skipped), gen))
    print("p5: gated72 disc29 tier25(item6/somm3/bow6/price3) "
          "ruled-open history9/healing1/END2/danger1 plain-open132 "
          "forced204 branch75 = 496; heat x5")
    counts = todo_counts(FULL, CHUNKS)
    print("p5: TODO remaining: %s total=%d" % (dict(sorted(counts.items())),
                                              sum(counts.values())))
    if sum(counts.values()) != 0:
        errors.append("P5 TODO remaining %d (want 0, P2 held)"
                      % sum(counts.values()))
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
