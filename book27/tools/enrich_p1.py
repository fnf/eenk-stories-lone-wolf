#!/usr/bin/env python3
"""P1 census + numbered-puzzle diverts for Book 27 draft (idempotent).

Re-derived for B27 from B27 source XHTML maintext/footnotes and the
B27 draft chunks (Dec 11; see decisions.log p1-*). Structure mirrors
book26/tools/enrich_p1.py (lw_common book_paths/split_knots tail,
fail-loud census asserts over source + draft + ingest signals) with
the book24/book25 explicit_split_pass numbered-divert pattern for
the two B27 combination-lock entries. B24/B25/B26-specific coding
(portal sects, hub sects, audit-only empty PATCHES) is NOT carried
over: B27 has its own two numbered-table puzzle entries converging
on two answer sects (see below), plus two print-documented
unreachable superfluous sects that stay orphan_allow-listed.

Puzzle diverts coded here ( PATCHES, the only chunk mutations):
- sect137 (numbered-table link + answer-number instruction in
  maintext; draft single wrong leg ->294 under TODO(1-link-other))
  -> Answer246 -> sect246 (footnotz FN13, carried in sect246:
  correct+answer+combination+lock keyword flags, sect backlinks
  {246,137}); incorrect-or-cannot leg ->294 kept.
- sect226 (same numbered-table pattern; draft wrong leg ->244)
  -> Answer12 -> sect12 (footnotz FN7, carried in sect12: same
  keyword flags, backlinks {12,226}); incorrect leg ->244 kept.
FN11 (carried in sect137) and FN12 (carried in sect226) carry only
correct+answer keyword flags and no combination/lock flags and no
sect hrefs: entry-sect footnotes, NOT legs, not coded. Roots 5/60
are NOT puzzle destinations: sect5 carries FN6 (unreachable +
superfluous + equivalent flags, href ->175) and sect60 carries
FN9 (unreachable + superfluous flags, href ->217) -- print-
documented unreachable superfluous sections (B25 sect38 precedent),
orphan_allow [5,60] with decisions.log reasons, no fake legs.
Post-P1 graph: BFS-from-sect1 348/350 (unreachable exactly
[5,60]); indegree-0 [1,5,60]; terminals unchanged.

rules.ink is unchanged at P1 (B24/B25/B26 precedent: puzzle diverts
are draft-chunk transforms, no rules helpers needed; the B27 rules
stub classes are P2-owned). NO gates/RNT bands/gold/meals/combat
coding here -- those TODOs are preserved verbatim for P2+.

Census locked here (source maintext method; ingest/draft crossed):
- Combat 11 sects, all p.combat-labelled: stats in
  EXPECTED_COMBAT_STATS (CS32-49 / END20-42); draft combat()
  calls 11/11 identical sects/stats. Ingest combat signal = 97
  sects (full-text keyword, not p.combat).
- RNT 60 sects == ingest rnt-signal list == source pick-a-number
  set == source random.htm-link set: 22 draft roll_rnt knots
  union 38 hand-rnt TODO knots, overlap x0 (fresh-draft split;
  dual-stage tolerant after P2 band coding). Sub-classes for P2:
  flat digit mods x36, rank-word mods x6 [51,56,69,92,224,266],
  endurance-word mods x5 [56,63,151,237,281], parity x2
  [64,293], huntmastery-word mods x18, weaponmastery-word x1
  (sect54). Window = pick-a-number neighbourhood (see code).
- Graph: 549 source maintext edges (+4 footnote-area hrefs =
  553 ingest edges); indegree-0 [1,5,12,60,246] pre-P1;
  terminals 13 deadends + sect350; BFS-from-1 212/350 pre-P1,
  348/350 post-P1 (unreachable [5,60] only). Draft chunk sect
  diverts post-P1 = 551 (549 + 2 puzzle legs).
- Fight-without-block audit (p.combat-stripped maintext): 23
  fight/battle-stem sects [EXPECTED_FIGHT] -- aftermath-only
  terminals x4 [8,19,294,350] (350 = finale, draft -> END
  routing, no combat call), non-combat confrontations x19;
  combat-call-needed x0. Attack-stem-only secondary scan x28
  [EXPECTED_ATTACK_ONLY], same verdict. No candidate prints
  combat-skill stats; none carries must-fight/still-fighting/
  win-choice forms (draft flags absent). The 11-block census
  above is therefore COMPLETE for P5.
- Evade: combat11 source evade/flee words x0 (allow args all 0
  in draft calls); bookwide evade-word sects x21
  [EXPECTED_EVWORD]; sect347 = pre-combat evade-deferred choice
  legs ->139/306 (no combat block, no rounds numbers) -- a
  choice-leg coding debt for P5, not a combat evade parameter.
  Verdict: combat evade parameters x0.
- Claw template sects [46,122,248,323] (see EXPECTED_CLAW):
  near-identical repeated template (word-set overlap 0.81-0.88
  pairwise), deterministic lose-ENDURANCE numbers {46:2,
  122:4, 248:4, 323:2} and combat-skill bonus numbers {46:2,
  122:1, 248:1, 323:2}; sole inbound per sect from parity sects
  293->{46,122} / 64->{323,248}; source graph has NO path
  293->64 or 64->293, so at most one of the four is visitable
  per run: one-shot per-encounter coding, stacking graph-
  impossible. Coding of the numbers themselves is P2/P5.
- Companion modifiers: draft temp-mods sects [37,186,297]
  (combat sects, add-combat-skill pattern, number 2 each,
  companion word present) -- P5 temp/setter coding; Omaldro
  name sects [305] only (combat-skill phrase present);
  companion-word bookwide x72 sects [EXPECTED_COMPANION_WORD]
  (generic mentions; modifier-relevant subset is
  {37,186,297,305,347}).
- Meals: draft mech-meal TODO sects x8 [20,27,31,128,291,314,
  322,327], each source-verified huntmastery + meal/eat flags
  (forced-meal class, coding P2); ingest meal signal x14 adds
  non-forced meal-word sects [59,80,225,303,311,335].
- Mech: sect155 sole mech_untodoed/mech_nodigit flag (fresh
  draft): deterministic endurance-restore prose (restore +
  endurance keyword line with digit 3, rest/sleep narration)
  with no TODO and no mech code -- P2-debt (qa_config
  mech_untodoed_allow [155]; mech_nodigit_allow [] held per
  B26 P1 precedent, its gate FAIL is the visible P2 debt).

P1-stage draft-shape asserts are DUAL-STAGE tolerant (B26
pattern): fresh-draft shapes (roll22/hand38, mech [155],
meal/temp/immune/evade-deferred TODO lists) OR post-coding
shapes (roll60/hand[], mech [], TODO lists consumed). Source
census constants are phase-stable. qa_config cross-checks cover
only phase-stable locks when set (combat/RNT counts+lists,
orphan_allow), never mech_nodigit_allow.

Idempotent: knots already containing a `// P1:` marker are
skipped; census scans are read-only. Fails loudly (exit 1) on
any census mismatch. No book prose anywhere in this script.
"""
import collections
import csv
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, split_knots, strip_ink_comment
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK27 = HERE.parent
FULL = BOOK27 / "build" / "full"
CHUNKS = book_paths(BOOK27).chunks

MARKER = "// P1:"

PATCHES = {}

# Numbered-entry puzzle diverts (B24/B25 _puzzle form): correct-
# answer choice added, incorrect-or-cannot choice keeps wrong leg.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(137, 246, 294)
_puzzle(226, 12, 244)

# --- Locked P1 census (re-derived Dec 11 from B27 source+draft) ---
EXPECTED_COMBAT_STATS = {
    33: (37, 40), 37: (38, 41), 97: (49, 20), 126: (42, 40),
    186: (36, 39), 270: (46, 42), 282: (40, 40), 297: (32, 30),
    315: (49, 22), 326: (37, 40), 338: (48, 40),
}
EXPECTED_COMBAT = sorted(EXPECTED_COMBAT_STATS)
EXPECTED_RNT = [
    14, 28, 30, 38, 40, 47, 51, 54, 56, 57, 63, 64, 69, 72, 74, 85,
    92, 95, 98, 105, 107, 112, 116, 119, 132, 134, 151, 152, 158,
    164, 168, 169, 177, 178, 183, 194, 196, 212, 219, 222, 224, 230,
    237, 243, 244, 249, 251, 262, 266, 274, 275, 281, 287, 288, 289,
    293, 301, 302, 324, 349,
]
EXPECTED_ROLL = [
    14, 40, 47, 51, 57, 72, 74, 85, 112, 152, 158, 168, 177, 183,
    212, 249, 262, 266, 275, 287, 288, 324,
]
EXPECTED_HAND = [
    28, 30, 38, 54, 56, 63, 64, 69, 92, 95, 98, 105, 107, 116, 119,
    132, 134, 151, 164, 169, 178, 194, 196, 219, 222, 224, 230, 237,
    243, 244, 251, 274, 281, 289, 293, 301, 302, 349,
]
EXPECTED_RNT_FLATMOD = [
    28, 30, 38, 54, 56, 63, 69, 92, 95, 98, 105, 107, 116, 119, 132,
    134, 151, 164, 169, 178, 194, 196, 219, 222, 224, 230, 237, 243,
    244, 251, 274, 281, 289, 301, 302, 349,
]
EXPECTED_RANK_MOD = [51, 56, 69, 92, 224, 266]
EXPECTED_END_MOD = [56, 63, 151, 237, 281]
EXPECTED_PARITY = [64, 293]
EXPECTED_RNT_GHMOD = [
    30, 56, 98, 105, 107, 116, 119, 134, 169, 178, 222, 230, 243,
    251, 289, 301, 302, 349,
]
EXPECTED_TERMINALS = [
    8, 19, 50, 123, 141, 142, 160, 163, 191, 279, 294, 308, 336, 350,
]
EXPECTED_EDGES_SOURCE = 549
EXPECTED_DRAFT_DIVERTS_POST = 551
EXPECTED_INDEG0_PRE = [1, 5, 12, 60, 246]
EXPECTED_INDEG0_POST = [1, 5, 60]
EXPECTED_UNREACH_POST = [5, 60]
EXPECTED_FOOTNOTE_SECTS = [5, 12, 45, 60, 83, 137, 226, 246]
EXPECTED_FIGHT = [
    8, 19, 72, 81, 84, 96, 105, 117, 138, 144, 161, 236, 239, 242,
    256, 268, 269, 277, 294, 302, 310, 345, 350,
]
EXPECTED_FIGHT_AFTERMATH = [8, 19, 294, 350]
EXPECTED_ATTACK_ONLY = [
    6, 9, 13, 18, 24, 25, 43, 47, 48, 53, 56, 70, 111, 124, 151, 187,
    200, 203, 204, 220, 221, 229, 235, 253, 271, 281, 296, 337,
]
EXPECTED_EVWORD = [
    13, 17, 39, 40, 47, 68, 84, 96, 138, 195, 196, 213, 236, 275,
    277, 299, 302, 310, 321, 333, 347,
]
EXPECTED_EV_SIGNAL = [
    13, 17, 39, 40, 47, 68, 96, 138, 195, 196, 213, 236, 275, 277,
    299, 302, 310, 321, 333, 347,
]
EXPECTED_CLAW = {46: (2, 2), 122: (4, 1), 248: (4, 1), 323: (2, 2)}
EXPECTED_CLAW_INBOUND = {46: [293], 122: [293], 248: [64], 323: [64]}
EXPECTED_MEAL_TODO = [20, 27, 31, 128, 291, 314, 322, 327]
EXPECTED_TEMP_TODO = [37, 186, 297]
EXPECTED_IMMUNE_TODO = [97, 126, 315, 338]
EXPECTED_EVDEFER_TODO = [347]
EXPECTED_MECH = [155]
EXPECTED_OMALDRO = [305]
EXPECTED_COMPANION_WORD = [
    6, 8, 19, 21, 24, 31, 32, 37, 40, 41, 45, 58, 64, 83, 87, 100,
    108, 109, 110, 118, 120, 121, 124, 125, 130, 134, 138, 141, 152,
    153, 156, 159, 164, 171, 174, 179, 181, 182, 186, 187, 188, 196,
    200, 214, 215, 218, 219, 221, 223, 227, 235, 239, 249, 253, 257,
    268, 271, 274, 277, 286, 293, 297, 301, 319, 320, 322, 327, 331,
    335, 340, 342, 347,
]
EXPECTED_SIGNAL_COMBAT = 97
EXPECTED_SIGNAL_MEAL = [
    20, 27, 31, 59, 80, 128, 225, 291, 303, 311, 314, 322, 327, 335,
]


def _source_dir(errors):
    """Resolve B27 source XHTML dir via book.json (ingest method)."""
    try:
        cfg = json.loads(read_text(str(BOOK27 / "book.json")))
        materials = Path(os.environ.get("LONEWOLF_MATERIALS")
                         or BOOK27.parent / "Materials")
        src = materials / cfg["materials_dir"] / cfg["source_subdir"]
    except Exception as exc:  # fail-loud, never guess a path
        errors.append(f"source resolve failed: {exc}")
        return None
    if not src.is_dir():
        errors.append(f"source dir missing: {src}")
        return None
    return src


def _strip_tags(html):
    html = html.replace("&nbsp;", " ")
    html = re.sub(r"<[^>]+>", " ", html)
    return re.sub(r"\s+", " ", html).strip()


def _maintext_html(src, sid):
    txt = read_text(str(src / f"sect{sid}.htm"))
    m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
    if not m:
        return ""
    start = m.end()
    ends = []
    for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                r"<footer>"):
        mm = re.search(pat, txt[start:], re.I)
        if mm:
            ends.append(start + mm.start())
    return txt[start:min(ends) if ends else len(txt)]


def _footnote_html(src, sid):
    txt = read_text(str(src / f"sect{sid}.htm"))
    m = re.search(r'<section id="footnotes"[^>]*>(.*?)</section>',
                  txt, re.S | re.I)
    return m.group(1) if m else ""


def _bfs(adj, starts):
    seen = set(starts)
    stack = list(starts)
    while stack:
        u = stack.pop()
        for v in adj.get(u, []):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def _check_source(src, errors):
    """Source-XHTML census: combat/RNT/graph/footnotes/fight/claw."""
    combat = {}
    for path in sorted(src.glob("sect*.htm")):
        m = re.search(r"sect(\d+)\.htm$", path.name, re.I)
        if not m:
            continue
        sid = int(m.group(1))
        txt = read_text(str(path))
        for bm in re.finditer(r'<p class="combat"[^>]*>(.*?)</p>',
                              txt, re.S | re.I):
            plain = _strip_tags(bm.group(1))
            cs = re.search(r"COMBAT\s*SKILL[^0-9]*(\d+)", plain, re.I)
            en = re.search(r"ENDURANCE[^0-9]*(\d+)", plain, re.I)
            if not cs or not en:
                errors.append(f"sect{sid}: p.combat block without CS/END")
                continue
            combat[sid] = (int(cs.group(1)), int(en.group(1)))
    if combat != EXPECTED_COMBAT_STATS:
        errors.append(
            f"source combat census mismatch: got {sorted(combat)} "
            f"want {EXPECTED_COMBAT}")
    elif combat:
        cs_vals = [v[0] for v in combat.values()]
        en_vals = [v[1] for v in combat.values()]
        print(f"p1: source combat={len(combat)} "
              f"CS{min(cs_vals)}-{max(cs_vals)} "
              f"END{min(en_vals)}-{max(en_vals)}")

    plain, plain_nc, adj = {}, {}, collections.defaultdict(list)
    edges = []
    rnt_pick, rnt_random, numbered = set(), set(), set()
    for sid in range(1, 351):
        if not (src / f"sect{sid}.htm").exists():
            errors.append(f"source sect{sid}.htm missing")
            continue
        mt = _maintext_html(src, sid)
        mt_nc = re.sub(r'<p class="combat"[^>]*>.*?</p>', " ", mt,
                       flags=re.S | re.I)
        plain[sid] = _strip_tags(mt)
        plain_nc[sid] = _strip_tags(mt_nc)
        low = plain_nc[sid].lower()
        if "pick a number" in low or "random number" in low:
            rnt_pick.add(sid)
        if re.search(r"random\.htm", mt, re.I):
            rnt_random.add(sid)
        if re.search(r"numbered\.htm",
                     read_text(str(src / f"sect{sid}.htm")), re.I):
            numbered.add(sid)
        targets = [int(x) for x in re.findall(
            r'href="[^"]*sect(\d+)\.htm', mt, re.I)]
        edges.extend((sid, t) for t in targets)
        adj[sid].extend(targets)
    if sorted(rnt_pick) != EXPECTED_RNT:
        errors.append(f"source RNT pick-a-number mismatch: "
                      f"got {sorted(rnt_pick)} want {EXPECTED_RNT}")
    if sorted(rnt_random) != EXPECTED_RNT:
        errors.append(f"source RNT random.htm-link mismatch: "
                      f"got {sorted(rnt_random)} want {EXPECTED_RNT}")
    if sorted(numbered) != [137, 226]:
        errors.append(f"numbered.htm-link sects mismatch: "
                      f"got {sorted(numbered)} want [137, 226]")
    ans_instr = sorted(s for s in plain_nc
                       if "same as your answer" in plain_nc[s].lower())
    if ans_instr != [137, 226]:
        errors.append(f"answer-number instruction sects mismatch: "
                      f"got {ans_instr} want [137, 226]")

    # RNT sub-classes over the pick-a-number neighbourhood window.
    flatmod, rankmod, endmod, parity, ghmod = [], [], [], [], []
    for sid in EXPECTED_RNT:
        low = plain_nc[sid].lower()
        i = low.find("pick a number")
        if i < 0:
            i = low.find("random number")
        w = low[max(0, i - 260):i + 340]
        if re.search(r"\b(add|plus|subtract|minus|deduct)\s*\d+", w):
            flatmod.append(sid)
        if "rank" in w:
            rankmod.append(sid)
        if "endurance" in w:
            endmod.append(sid)
        if re.search(r"\b(odd|even)\b", w):
            parity.append(sid)
        if "huntmastery" in w:
            ghmod.append(sid)
    if flatmod != EXPECTED_RNT_FLATMOD:
        errors.append(f"RNT flat-mod mismatch: got {flatmod} "
                      f"want {EXPECTED_RNT_FLATMOD}")
    if rankmod != EXPECTED_RANK_MOD:
        errors.append(f"RNT rank-mod mismatch: got {rankmod} "
                      f"want {EXPECTED_RANK_MOD}")
    if endmod != EXPECTED_END_MOD:
        errors.append(f"RNT endurance-mod mismatch: got {endmod} "
                      f"want {EXPECTED_END_MOD}")
    if parity != EXPECTED_PARITY:
        errors.append(f"RNT parity mismatch: got {parity} "
                      f"want {EXPECTED_PARITY}")
    if ghmod != EXPECTED_RNT_GHMOD:
        errors.append(f"RNT huntmastery-mod mismatch: got {ghmod} "
                      f"want {EXPECTED_RNT_GHMOD}")
    print(f"p1: source RNT={len(rnt_pick)} flatmod={len(flatmod)} "
          f"rankmod={rankmod} endmod={endmod} parity={parity} "
          f"ghmod={len(ghmod)}")

    ins = collections.Counter(t for _, t in edges)
    outs = collections.Counter(s for s, _ in edges)
    indegree0 = [i for i in range(1, 351) if ins.get(i, 0) == 0]
    terminals = [i for i in range(1, 351) if outs.get(i, 0) == 0]
    unresolved = sorted({t for _, t in edges if not 1 <= t <= 350})
    selfloops = [(s, t) for s, t in edges if s == t]
    seen = _bfs(adj, [1])
    if len(edges) != EXPECTED_EDGES_SOURCE:
        errors.append(f"source maintext edges={len(edges)} "
                      f"want {EXPECTED_EDGES_SOURCE}")
    if indegree0 != EXPECTED_INDEG0_PRE:
        errors.append(f"source indegree-0 mismatch: got {indegree0} "
                      f"want {EXPECTED_INDEG0_PRE}")
    if terminals != EXPECTED_TERMINALS:
        errors.append(f"source terminals mismatch: got {terminals} "
                      f"want {EXPECTED_TERMINALS}")
    if unresolved:
        errors.append(f"source unresolved targets: {unresolved}")
    if selfloops:
        errors.append(f"source self-loops: {selfloops}")
    if len(seen) != 212:
        errors.append(f"source BFS from sect1 reached {len(seen)}/350 "
                      f"want 212 (pre-P1)")
    print(f"p1: source edges={len(edges)} BFS={len(seen)}/350 "
          f"indegree0={indegree0} terminals={terminals}")

    # Footnote sects + footnotz keyword/backlink census.
    fn_sects, fn_hrefs = [], {}
    for sid in range(1, 351):
        fh = _footnote_html(src, sid)
        if _strip_tags(fh):
            fn_sects.append(sid)
            fn_hrefs[sid] = [int(x) for x in re.findall(
                r'href="[^"]*sect(\d+)\.htm', fh, re.I)]
    if fn_sects != EXPECTED_FOOTNOTE_SECTS:
        errors.append(f"footnote sects mismatch: got {fn_sects} "
                      f"want {EXPECTED_FOOTNOTE_SECTS}")
    got_fn_hrefs = {k: v for k, v in fn_hrefs.items() if v}
    if got_fn_hrefs != {5: [175], 12: [226], 60: [217], 246: [137]}:
        errors.append(f"footnote hrefs mismatch: got {got_fn_hrefs}")
    foot_path = src / "footnotz.htm"
    if not foot_path.exists():
        errors.append("footnotz.htm missing")
    else:
        divs = re.findall(r'<div class="footnote">(.*?)</div>',
                          read_text(str(foot_path)), re.S)
        def _fn(i):
            d = divs[i - 1]
            pl = _strip_tags(d).lower()
            tg = sorted({int(x) for x in re.findall(
                r'href="[^"]*sect(\d+)\.htm', d, re.I)})
            return pl, tg
        if len(divs) != 13:
            errors.append(f"footnotz divs={len(divs)} want 13")
        else:
            pl6, tg6 = _fn(6)
            if not all(k in pl6 for k in
                       ("unreachable", "superfluous", "equivalent")) \
                    or tg6 != [5, 175]:
                errors.append(f"FN6 mismatch: backlinks={tg6}")
            pl9, tg9 = _fn(9)
            if not all(k in pl9 for k in ("unreachable", "superfluous")) \
                    or "equivalent" in pl9 or tg9 != [60, 217]:
                errors.append(f"FN9 mismatch: backlinks={tg9}")
            for idx, want_tg in ((7, [12, 226]), (13, [137, 246])):
                plx, tgx = _fn(idx)
                if not all(k in plx for k in
                           ("correct", "answer", "combination", "lock")) \
                        or tgx != want_tg:
                    errors.append(f"FN{idx} mismatch: backlinks={tgx} "
                                  f"want {want_tg}")
            for idx, want_tg in ((11, [137]), (12, [226])):
                plx, tgx = _fn(idx)
                if "correct" not in plx or "answer" not in plx \
                        or "combination" in plx or "lock" in plx \
                        or tgx != want_tg:
                    errors.append(f"FN{idx} mismatch: backlinks={tgx} "
                                  f"want {want_tg}")

    # Fight-without-block audit (p.combat-stripped plain).
    fight = sorted(
        s for s in plain_nc
        if s not in EXPECTED_COMBAT_STATS and (
            re.search(r"\bfight(s|ing)?\b|\bfought\b",
                      plain_nc[s].lower())
            or re.search(r"\bbattle\b", plain_nc[s].lower())
            or "still fighting" in plain_nc[s].lower()))
    if fight != EXPECTED_FIGHT:
        errors.append(f"fight-stem census mismatch: got {fight} "
                      f"want {EXPECTED_FIGHT}")
    attack_only = sorted(
        s for s in plain_nc
        if s not in EXPECTED_COMBAT_STATS and s not in EXPECTED_FIGHT
        and re.search(r"\battack", plain_nc[s].lower()))
    if attack_only != EXPECTED_ATTACK_ONLY:
        errors.append(f"attack-only census mismatch: got {attack_only} "
                      f"want {EXPECTED_ATTACK_ONLY}")
    cs_phrase_noncombat = sorted(
        s for s in plain_nc
        if s not in EXPECTED_COMBAT_STATS
        and "combat skill" in plain_nc[s].lower())
    if cs_phrase_noncombat != [46, 122, 248, 305, 323]:
        errors.append(f"combat-skill-phrase noncombat mismatch: "
                      f"got {cs_phrase_noncombat}")

    # Evade word census + combat11 zero-evade assert.
    evword = sorted(
        s for s in plain_nc
        if re.search(r"\bevade|\bflee|\bfled\b", plain_nc[s].lower()))
    if evword != EXPECTED_EVWORD:
        errors.append(f"evade-word census mismatch: got {evword} "
                      f"want {EXPECTED_EVWORD}")
    if set(EXPECTED_EVWORD) & set(EXPECTED_COMBAT):
        errors.append("evade-word sect intersects combat11 (evade?)")
    print(f"p1: source fight={len(fight)} attack_only={len(attack_only)} "
          f"evade_word={len(evword)} combat11_evade=0")

    # Claw template numbers + inbound + mutual-exclusion paths.
    inbound = collections.defaultdict(list)
    for s, t in edges:
        inbound[t].append(s)
    lose_re = re.compile(
        r"\b(lose|loses|lost|deduct)\b[^.]{0,24}?(\d+)\s+endurance")
    for sid, (want_lose, want_cs) in sorted(EXPECTED_CLAW.items()):
        pl = plain[sid].lower()
        lm = lose_re.search(pl)
        got_lose = int(lm.group(2)) if lm else None
        csi = pl.find("combat skill")
        pre = pl[max(0, csi - 80):csi] if csi >= 0 else ""
        pre_nums = [int(x) for x in re.findall(r"\b\d+\b", pre)]
        got_cs = pre_nums[-1] if pre_nums else None
        if (got_lose, got_cs) != (want_lose, want_cs):
            errors.append(f"claw sect{sid} numbers mismatch: "
                          f"got lose={got_lose} cs={got_cs} "
                          f"want {(want_lose, want_cs)}")
        if inbound[sid] != EXPECTED_CLAW_INBOUND[sid]:
            errors.append(f"claw sect{sid} inbound mismatch: "
                          f"got {inbound[sid]} "
                          f"want {EXPECTED_CLAW_INBOUND[sid]}")
    if 293 in _bfs(adj, [64]) or 64 in _bfs(adj, [293]):
        errors.append("claw parity branches connected (stacking path?)")
    print(f"p1: source claw={sorted(EXPECTED_CLAW)} "
          f"inbound={EXPECTED_CLAW_INBOUND} path293_64=none")

    # Companion / temp-mod / Omaldro source censuses.
    temp_re = re.compile(
        r"\b(deduct|reduce|add|increase)\b.{0,80}\bcombat skill\b",
        re.I | re.S)
    temp_src = sorted(s for s in EXPECTED_COMBAT
                      if temp_re.search(plain[s]))
    if temp_src != EXPECTED_TEMP_TODO:
        errors.append(f"temp-mod source census mismatch: got {temp_src} "
                      f"want {EXPECTED_TEMP_TODO}")
    omaldro = sorted(s for s in plain
                     if "omaldro" in plain[s].lower())
    if omaldro != EXPECTED_OMALDRO:
        errors.append(f"omaldro census mismatch: got {omaldro} "
                      f"want {EXPECTED_OMALDRO}")
    companion = sorted(s for s in plain
                       if "companion" in plain[s].lower())
    if companion != EXPECTED_COMPANION_WORD:
        errors.append(f"companion-word census mismatch: "
                      f"got {len(companion)} sects want 72")

    # Meal source flags for the 8 forced sects (subset assert).
    for sid in EXPECTED_MEAL_TODO:
        low = plain_nc[sid].lower()
        if "huntmastery" not in low or "meal" not in low:
            errors.append(f"meal sect{sid}: huntmastery/meal flags absent")

    # Sect155 source category: restore+endurance line, digit 3.
    low155 = plain[155].lower()
    if "restore" not in low155 or "endurance" not in low155:
        errors.append("sect155: restore/endurance source flags absent")
    print(f"p1: source temp={temp_src} omaldro={omaldro} "
          f"companion_word={len(companion)} sect155=restore_det")

    # Ingest signals cross-check (when present).
    sig_path = BOOK27 / "ingest_output" / "signals.tsv"
    if sig_path.exists():
        rows = list(csv.DictReader(
            read_text(str(sig_path)).splitlines(), delimiter="\t"))
        def _sig(name):
            return [int(r["id"]) for r in rows if r[name] == "1"]
        if len(_sig("combat")) != EXPECTED_SIGNAL_COMBAT:
            errors.append(f"ingest combat signal={len(_sig('combat'))} "
                          f"want {EXPECTED_SIGNAL_COMBAT}")
        if _sig("rnt") != EXPECTED_RNT:
            errors.append("ingest rnt signal != source RNT60")
        if _sig("evade") != EXPECTED_EV_SIGNAL:
            errors.append(f"ingest evade signal mismatch: "
                          f"got {_sig('evade')}")
        if _sig("meal") != EXPECTED_SIGNAL_MEAL:
            errors.append(f"ingest meal signal mismatch: "
                          f"got {_sig('meal')}")
        print(f"p1: ingest signals combat={len(_sig('combat'))} "
              f"rnt={len(_sig('rnt'))} evade={len(_sig('evade'))} "
              f"meal={len(_sig('meal'))}")


def _load_qa(errors):
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "b27_qa_config_p1", BOOK27 / "qa_config.py")
    if spec is None or spec.loader is None:
        errors.append("qa_config.py load failed")
        return {}
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "QA", {}) or {}


def _stage_list(got, fresh, label, errors):
    """Dual-stage tolerant TODO-list assert (B26 pattern)."""
    if got not in (fresh, []):
        errors.append(f"{label} mismatch: got {got} want {fresh} or []")


def _check_draft(errors, qa):
    """Draft-chunk census post-P1-patch (dual-stage tolerant)."""
    knots = {}
    for fname in CHUNKS:
        text = read_text(str(FULL / fname))
        _, spans = split_knots(text)
        for sid, s, e in spans:
            knots[sid] = text[s:e]
    if sorted(knots) != list(range(1, 351)):
        errors.append(f"draft knots mismatch: count={len(knots)}")
        return

    combat_call_re = re.compile(
        qa.get("combat_call_re",
               r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise"
               r"|_temp|_threshold)?\("))
    combat_knots, combat_blocks, combat_stats = [], 0, {}
    for sid in sorted(knots):
        hits = [ln for ln in knots[sid].splitlines()
                if combat_call_re.search(ln)]
        if hits:
            combat_knots.append(sid)
            combat_blocks += len(hits)
            m = re.search(
                r"combat\(.*,\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),"
                r"\s*(\d+)\)", hits[0])
            if m:
                combat_stats[sid] = (int(m.group(1)), int(m.group(2)))
    if combat_knots != EXPECTED_COMBAT:
        errors.append(f"draft combat knots mismatch: got {combat_knots} "
                      f"want {EXPECTED_COMBAT}")
    if combat_blocks != len(EXPECTED_COMBAT):
        errors.append(f"draft combat blocks={combat_blocks} "
                      f"want {len(EXPECTED_COMBAT)}")
    # Stats assert applies at fresh/dual stage while plain combat()
    # calls retain the cs/end leading args (B26 pattern); tolerate
    # P5 recode only if every fresh stat pair is still present.
    if combat_stats and combat_stats != EXPECTED_COMBAT_STATS:
        errors.append("draft combat stats mismatch vs source census")
    print(f"p1: draft combat={len(combat_knots)}/{combat_blocks}")

    roll = sorted(s for s in knots if "roll_rnt()" in knots[s])
    trap = sorted(s for s in knots if "combat_rnt_trap(" in knots[s])
    hand = sorted(s for s in knots if "TODO(hand-rnt)" in knots[s])
    _fresh = (roll == EXPECTED_ROLL and hand == EXPECTED_HAND)
    _postp2 = (sorted(set(roll) | set(trap)) == EXPECTED_RNT
               and hand == [])
    if not (_fresh or _postp2):
        errors.append(f"draft roll/hand mismatch (want fresh "
                      f"roll{EXPECTED_ROLL}/hand{EXPECTED_HAND} or "
                      f"post-P2 roll60/hand[]): got roll={roll} "
                      f"hand={hand} trap={trap}")
    if sorted(set(roll) | set(hand) | set(trap)) != EXPECTED_RNT:
        errors.append("draft RNT roll/hand/trap union != source RNT60")
    print(f"p1: draft RNT roll={len(roll)} hand={len(hand)} "
          f"trap={len(trap)}")

    # Puzzle legs present post-patch.
    for sid, want in ((137, [246, 294]), (226, [12, 244])):
        got = sorted(set(int(x) for ln in knots[sid].splitlines()
                         for x in re.findall(
                             r"->\s*sect(\d+)", strip_ink_comment(ln))))
        # knot body may carry other prose diverts? targets are exact
        # at P1 by census; assert both puzzle targets present.
        if not all(w in got for w in want):
            errors.append(f"draft sect{sid} puzzle targets mismatch: "
                          f"got {got} want superset {want}")
        if MARKER not in knots[sid]:
            errors.append(f"draft sect{sid}: no P1 marker (patch?)")

    # Post-P1 graph over chunk sect diverts.
    adj, total_divs = collections.defaultdict(list), 0
    for sid in sorted(knots):
        for ln in knots[sid].splitlines():
            tgts = [int(x) for x in re.findall(
                r"->\s*sect(\d+)", strip_ink_comment(ln))]
            total_divs += len(tgts)
            adj[sid].extend(tgts)
    if total_divs not in (EXPECTED_DRAFT_DIVERTS_POST,):
        errors.append(f"draft sect diverts={total_divs} want "
                      f"{EXPECTED_DRAFT_DIVERTS_POST}")
    ins = collections.Counter(t for v in adj.values() for t in v)
    indegree0 = [i for i in range(1, 351) if ins.get(i, 0) == 0]
    if indegree0 != EXPECTED_INDEG0_POST:
        errors.append(f"draft indegree-0 mismatch: got {indegree0} "
                      f"want {EXPECTED_INDEG0_POST}")
    seen = _bfs(adj, [1])
    unreach = sorted(set(range(1, 351)) - seen)
    if unreach != EXPECTED_UNREACH_POST:
        errors.append(f"draft BFS unreachable mismatch: "
                      f"got {unreach} want {EXPECTED_UNREACH_POST}")
    terminals = sorted(s for s in knots if not adj[s])
    if terminals != EXPECTED_TERMINALS:
        errors.append(f"draft terminals mismatch: got {terminals} "
                      f"want {EXPECTED_TERMINALS}")
    print(f"p1: draft sect_diverts={total_divs} BFS={len(seen)}/350 "
          f"indegree0={indegree0} unreachable={unreach} "
          f"terminals={len(terminals)}")

    # TODO-stage lists (dual-stage tolerant).
    def _todo_sects(cat):
        return sorted({s for s in knots
                       if f"TODO({cat})" in knots[s]})
    _stage_list(_todo_sects("mech-meal"), EXPECTED_MEAL_TODO,
                "draft mech-meal TODO", errors)
    _stage_list(_todo_sects("temp-mods"), EXPECTED_TEMP_TODO,
                "draft temp-mods TODO", errors)
    _stage_list(_todo_sects("immunity"), EXPECTED_IMMUNE_TODO,
                "draft immunity TODO", errors)
    _stage_list(_todo_sects("evade-deferred"), EXPECTED_EVDEFER_TODO,
                "draft evade-deferred TODO", errors)

    # Mech detector (qa_full mirror, dual-stage).
    mech_kw = re.compile(qa.get(
        "mech_kw_re",
        r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon"
        r"|restor|regain"), re.I)
    mech_code = re.compile(qa.get("mech_code_re", r"combat\("))
    digit = re.compile(r"\d")
    todo_re = re.compile(r"//\s*TODO\(")
    flagged = []
    for sid in sorted(knots):
        txt_all = knots[sid]
        if todo_re.search(txt_all) or mech_code.search(txt_all):
            continue
        for ln in knots[sid].splitlines():
            s = ln.strip()
            if not s or s.startswith(
                    ("~", "{", "}", "-", "+", "#", "/", "->")):
                continue
            if digit.search(s) and mech_kw.search(s):
                flagged.append(sid)
                break
    if flagged not in (EXPECTED_MECH, []):
        errors.append(f"draft mech flags mismatch: got {flagged} "
                      f"want {EXPECTED_MECH} or []")
    print(f"p1: draft mech flags={flagged}")

    # Phase-stable qa_config locks, cross-checked only when set.
    if qa.get("expected_combat_knots") is not None \
            and qa["expected_combat_knots"] != len(EXPECTED_COMBAT):
        errors.append("qa_config expected_combat_knots != 11")
    if qa.get("expected_combat_blocks") is not None \
            and qa["expected_combat_blocks"] != len(EXPECTED_COMBAT):
        errors.append("qa_config expected_combat_blocks != 11")
    if qa.get("expected_combat_list") is not None \
            and list(qa["expected_combat_list"]) != EXPECTED_COMBAT:
        errors.append("qa_config expected_combat_list mismatch")
    if qa.get("expected_rnt_knots") is not None \
            and qa["expected_rnt_knots"] != len(EXPECTED_RNT):
        errors.append("qa_config expected_rnt_knots != 60")
    if qa.get("expected_rnt_list") is not None \
            and list(qa["expected_rnt_list"]) != EXPECTED_RNT:
        errors.append("qa_config expected_rnt_list mismatch")
    if qa.get("orphan_allow") is not None \
            and list(qa["orphan_allow"]) != EXPECTED_UNREACH_POST:
        errors.append(f"qa_config orphan_allow mismatch: "
                      f"got {qa.get('orphan_allow')} "
                      f"want {EXPECTED_UNREACH_POST}")


def main():
    errors = []
    src = _source_dir(errors)
    if src is not None:
        _check_source(src, errors)
    qa = _load_qa(errors)
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 27 first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    _missing = report_missing(PATCHES, seen, errors)
    if _missing:
        errors.append("p1: sections not in draft: %s" % (_missing,))
    print(f"p1: patched={sorted(patched)} skipped={sorted(skipped)}")
    _check_draft(errors, qa)
    counts = todo_counts(FULL, CHUNKS)
    print(f"p1: TODO remaining: {dict(sorted(counts.items()))} "
          f"total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
