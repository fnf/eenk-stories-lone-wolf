#!/usr/bin/env python3
"""P1 census-only locks for Book 28 draft (idempotent, no mutations).

Re-derived for B28 from B28 source XHTML maintext/footnotes, the B28
draft chunks, and the B28 ingest signals/link graph (Dec 12; see
decisions.log p1-*). Structure mirrors book27/tools/enrich_p1.py
(lw_common book_paths/split_knots tail, fail-loud census asserts over
source + draft + ingest, dual-stage tolerant draft-shape asserts),
adapted fresh with b28_ naming. B27-only coding (numbered-puzzle
diverts, claw template) is NOT carried over: B28 has zero
numbered.htm links in maintext or whole files, so PATCHES is empty
and the expected patched list is [].

rules.ink is unchanged at P1. NO gates/RNT bands/gold/meals/combat
coding here -- those TODOs are preserved verbatim for P2+.

Census locked here (source maintext method; ingest/draft crossed):
- Combat 27 sects, all p.combat-labelled, one block each: stats in
  EXPECTED_COMBAT_STATS (CS28-57 / END25-50); draft combat() calls
  27/27 identical sects/stats/tails (allow/evade/immune args all 0).
  Ingest combat signal = 82 sects (full-text keyword, not p.combat).
- RNT 31 sects == ingest rnt-signal list == source pick-a-number
  set == source random.htm-link set: 18 draft roll_rnt knots union
  16 hand-rnt TODO knots, overlap x3 [218,221,275] (fresh-draft
  split; dual-stage tolerant after P2 band coding). Band/mod
  sub-census is P2-owned, not asserted here.
- Graph: 448 source maintext edges == 448 ingest link_graph rows ==
  448 chunk-emitted sect diverts (fresh stage, per-sect multiset);
  draft.py internal branch list reports 451 (final RNT target
  duplicated in its counting at sects20/133/268, emitted lines
  unaffected -- see decisions.log p1-graph). BFS-from-sect1 300/300;
  indegree-0 [1] only; terminals [23,93,226,271,300] (draft forms:
  -> game_over x4, sect300 -> END x1). Orphans [] final.
- Footnotes: footnote-section sects [6,71,136,254]; footnotz.htm
  divs x9; divs1-5 sect targets x0; FN6->sect6 (weapon-condition
  category, no numeric modifier words), FN7->sect71 / FN8->sect136
  / FN9->sect254 (identical category counts each: combat-skill
  word x4, kai-weapon word x6, add x3, bonus x2, deduct x1,
  mechanic digit tokens [2,3,2]; endurance/psychic/mindblast/psi
  words x0). Coding handoffs in decisions.log p1-footnotes.
- Fight-without-block audit (p.combat-stripped maintext, B27-pattern
  fight/battle regex, excl. combat27): 15 sects [EXPECTED_FIGHT]
  (fight-stem x11 + battle-exact x4, disjoint) plus battles-plural
  secondary sect190 and attack-stem-only secondary scan x33.
  Verdicts: combat-call-needed x0; deterministic lose-ENDURANCE
  subset x4 {9:3, 97:3, 163:2, 295:3} (P2-owned, also mech-meal
  sects except 163); flavour/route-choice remainder x11 (+190
  secondary). The 27-block census is therefore COMPLETE for P5.
- Evade: combat27 evade/flee/fled words x0 (plain and stripped);
  draft allow/evade-rounds args all 0 x27. Bookwide evade-word
  sects x10 == ingest evade signal (sect300 included, finale-word
  category only, no combat block). Combat evade parameters x0.
- Temp-mod / named-Kai / psychic censuses (see p1-tempmisc):
  draft TODO(temp-mods) x12 == source verb+combat-skill pattern
  combat sects x12; add-digit bonuses x10 {63:3, 72:1, 77:3, 82:1,
  106:1, 115:1, 143:3, 174:1, 179:3, 224:1}; verb-only sects
  39/200 (reduce/increase word, no add-digit token). Named
  kai-weapon triggers: magnara sect76 only, valiance sect200
  only, both combat27 (ruling C, P5-owned). Companion word
  bookwide x6, in combat27 x0. Psychic word bookwide x11, in
  combat27 only sect254; mindblast bookwide x2 noncombat sects;
  psi-surge x0 bookwide, psi-screen sect28 only: no combat psi
  parameter censused, draft immune args all 0 x27.
- Meals / sect237 (see p1-meals237): huntmastery-word sects x12
  intersect meal-word sects x21 (== ingest meal signal) = forced
  candidates x6 [7,9,89,97,154,295] == draft mech-meal TODO sects
  (coding P2). Combat-skill phrase outside combat27: sect237
  only (x2 occurrences, preceding digit tokens 1 and 2, add-word
  digit 1 / deduct-word digit 2 patterns; bow/arrow/quiver words
  present) -- bow-modifier verdict P4-owned.
- Mech: fresh-draft detector replica (qa_full mirror) flags x0
  for both mech_untodoed (digit+keyword line, no TODO, no mech
  code) and mech_nodigit (restore+endurance line): no sect155-type
  deterministic-prose debt exists at P1, so both qa_config allows
  stay [] (see decisions.log p1-locks).

P1-stage draft-shape asserts are DUAL-STAGE tolerant (B27 pattern):
fresh-draft shapes (roll18/hand16 overlap x3, plain combat calls
exact, meal/temp TODO lists present, 448 emitted sect diverts) OR
post-coding shapes (roll|trap = RNT31 with hand [], TODO lists
consumed, emitted-divert total >=448 with per-sect target sets
unchanged). Source census constants are phase-stable. qa_config
cross-checks cover only phase-stable locks when set (combat/RNT
counts+lists, orphan_allow []), never mech allows.

Idempotent: PATCHES is empty, so explicit_split_pass rewrites
nothing; census scans are read-only. Fails loudly (exit 1) on any
census mismatch or missing source/draft/ingest file. No book prose
anywhere in this script (sect numbers, counts, keyword categories
only).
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
BOOK28 = HERE.parent
FULL = BOOK28 / "build" / "full"
CHUNKS = book_paths(BOOK28).chunks

MARKER = "// P1:"

# Census-only at P1: zero numbered.htm legs exist to code (verified
# below over both maintext and whole files), so there are no chunk
# mutations. Any future legitimate maintext-structure mutation must
# be added here fail-loud with a p1 decisions entry -- never invented.
PATCHES = {}

NSECT = 300

# --- Locked P1 census (re-derived Dec 12 from B28 source+draft) ---
EXPECTED_COMBAT_STATS = {
    17: (45, 40), 18: (42, 38), 39: (30, 32), 50: (46, 42),
    54: (47, 42), 63: (48, 50), 71: (52, 48), 72: (44, 40),
    76: (50, 25), 77: (48, 50), 82: (50, 48), 106: (50, 48),
    115: (44, 40), 135: (42, 38), 136: (48, 48), 143: (50, 50),
    148: (28, 28), 172: (30, 35), 174: (44, 40), 179: (48, 50),
    200: (57, 50), 224: (44, 40), 225: (30, 35), 243: (42, 38),
    254: (44, 48), 262: (45, 40), 292: (50, 48),
}
EXPECTED_COMBAT = sorted(EXPECTED_COMBAT_STATS)
EXPECTED_RNT = [
    10, 11, 20, 30, 35, 49, 61, 65, 73, 86, 91, 118, 133, 146, 149,
    151, 164, 170, 181, 216, 218, 221, 222, 227, 234, 238, 250, 252,
    268, 275, 277,
]
EXPECTED_ROLL = [
    10, 11, 20, 35, 49, 86, 118, 133, 149, 151, 216, 218, 221, 222,
    227, 252, 268, 275,
]
EXPECTED_HAND = [
    30, 61, 65, 73, 91, 146, 164, 170, 181, 218, 221, 234, 238, 250,
    275, 277,
]
EXPECTED_RNT_OVERLAP = [218, 221, 275]
EXPECTED_TERMINALS = [23, 93, 226, 271, 300]
EXPECTED_EDGES = 448
EXPECTED_INDEG0 = [1]
EXPECTED_UNREACH = []
EXPECTED_FOOTNOTE_SECTS = [6, 71, 136, 254]
EXPECTED_FN_TARGETS = {
    1: [], 2: [], 3: [], 4: [], 5: [], 6: [6], 7: [71], 8: [136],
    9: [254],
}
EXPECTED_FN79_COUNTS = {
    "combat skill": 4, "kai weapon": 6, "add": 3, "bonus": 2,
    "deduct": 1,
}
EXPECTED_FN79_DIGITS = ["2", "3", "2"]
EXPECTED_FIGHT = [
    9, 19, 43, 45, 97, 109, 110, 160, 163, 188, 223, 249, 258, 282,
    295,
]
EXPECTED_FIGHT_LOSEEND = {9: 3, 97: 3, 163: 2, 295: 3}
EXPECTED_BATTLES_PLURAL = [190]
EXPECTED_ATTACK_ONLY = [
    28, 31, 38, 40, 51, 58, 66, 81, 89, 103, 127, 142, 147, 149, 150,
    154, 157, 175, 195, 204, 209, 210, 212, 219, 230, 236, 261, 266,
    280, 287, 294, 296, 299,
]
EXPECTED_EVWORD = [19, 43, 79, 93, 105, 121, 211, 258, 282, 300]
EXPECTED_MEAL_TODO = [7, 9, 89, 97, 154, 295]
EXPECTED_GH = [7, 9, 89, 91, 97, 154, 170, 181, 238, 250, 277, 295]
EXPECTED_MEALWORD = [
    7, 8, 9, 11, 15, 17, 40, 49, 58, 89, 97, 118, 124, 151, 154, 166,
    182, 227, 252, 262, 295,
]
EXPECTED_TEMP_TODO = [
    39, 63, 72, 77, 82, 106, 115, 143, 174, 179, 200, 224,
]
EXPECTED_TEMP_ADD_DIGIT = {
    63: 3, 72: 1, 77: 3, 82: 1, 106: 1, 115: 1, 143: 3, 174: 1,
    179: 3, 224: 1,
}
EXPECTED_TEMP_VERB_ONLY = [39, 200]
EXPECTED_MAGNARA = [76]
EXPECTED_VALIANCE = [200]
EXPECTED_KAIWEAPON = [
    1, 12, 18, 30, 38, 71, 72, 76, 77, 106, 107, 115, 128, 135, 136,
    138, 139, 143, 148, 172, 174, 188, 200, 209, 224, 225, 233, 243,
    247, 250, 254, 260, 287, 288, 292,
]
EXPECTED_COMPANION_WORD = [85, 92, 104, 112, 129, 277]
EXPECTED_PSYCHIC = [25, 28, 80, 147, 188, 198, 219, 230, 231, 254, 294]
EXPECTED_MINDBLAST = [188, 231]
EXPECTED_PSI_SCREEN = [28]
EXPECTED_SIGNAL_COMBAT = 82

MEALWORD_RE = re.compile(
    r"\bmeal|\beat\b|\bate\b|\beating\b|\beaten\b|\beats\b")


def _source_dir(errors):
    """Resolve B28 source XHTML dir via book.json (ingest method)."""
    try:
        cfg = json.loads(read_text(str(BOOK28 / "book.json")))
        materials = Path(os.environ.get("LONEWOLF_MATERIALS")
                         or BOOK28.parent / "Materials")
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
    """Source-XHTML census: combat/RNT/graph/footnotes/audits."""
    combat, combat_nblocks = {}, collections.Counter()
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
            combat_nblocks[sid] += 1
            combat[sid] = (int(cs.group(1)), int(en.group(1)))
    multi = sorted(s for s, n in combat_nblocks.items() if n != 1)
    if multi:
        errors.append(f"source combat sects with block-count != 1: {multi}")
    if combat != EXPECTED_COMBAT_STATS:
        bad = sorted(s for s in set(combat) | set(EXPECTED_COMBAT_STATS)
                     if combat.get(s) != EXPECTED_COMBAT_STATS.get(s))
        errors.append(
            f"source combat census mismatch: got {sorted(combat)} "
            f"want {EXPECTED_COMBAT} (stat-diff sects {bad})")
    elif combat:
        cs_vals = [v[0] for v in combat.values()]
        en_vals = [v[1] for v in combat.values()]
        print(f"p1: source combat={len(combat)} "
              f"CS{min(cs_vals)}-{max(cs_vals)} "
              f"END{min(en_vals)}-{max(en_vals)}")

    plain, plain_nc, adj = {}, {}, collections.defaultdict(list)
    edges = []
    rnt_pick, rnt_random = set(), set()
    numbered_main, numbered_any = set(), set()
    for sid in range(1, NSECT + 1):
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
        if re.search(r"numbered\.htm", mt, re.I):
            numbered_main.add(sid)
        if re.search(r"numbered\.htm",
                     read_text(str(src / f"sect{sid}.htm")), re.I):
            numbered_any.add(sid)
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
    if numbered_main:
        errors.append(f"numbered.htm maintext links found: "
                      f"got {sorted(numbered_main)} want []")
    if numbered_any:
        errors.append(f"numbered.htm whole-file links found: "
                      f"got {sorted(numbered_any)} want []")
    print(f"p1: source RNT={len(rnt_pick)} numbered_links=0")

    ins = collections.Counter(t for _, t in edges)
    outs = collections.Counter(s for s, _ in edges)
    indegree0 = [i for i in range(1, NSECT + 1) if ins.get(i, 0) == 0]
    terminals = [i for i in range(1, NSECT + 1) if outs.get(i, 0) == 0]
    unresolved = sorted({t for _, t in edges if not 1 <= t <= NSECT})
    selfloops = [(s, t) for s, t in edges if s == t]
    seen = _bfs(adj, [1])
    if len(edges) != EXPECTED_EDGES:
        errors.append(f"source maintext edges={len(edges)} "
                      f"want {EXPECTED_EDGES}")
    if indegree0 != EXPECTED_INDEG0:
        errors.append(f"source indegree-0 mismatch: got {indegree0} "
                      f"want {EXPECTED_INDEG0}")
    if terminals != EXPECTED_TERMINALS:
        errors.append(f"source terminals mismatch: got {terminals} "
                      f"want {EXPECTED_TERMINALS}")
    if unresolved:
        errors.append(f"source unresolved targets: {unresolved}")
    if selfloops:
        errors.append(f"source self-loops: {selfloops}")
    if len(seen) != NSECT:
        errors.append(f"source BFS from sect1 reached {len(seen)}/{NSECT} "
                      f"want {NSECT}")
    print(f"p1: source edges={len(edges)} BFS={len(seen)}/{NSECT} "
          f"indegree0={indegree0} terminals={terminals}")

    # Footnote sects + footnotz FN6-9 mapping/category census.
    fn_sects = []
    for sid in range(1, NSECT + 1):
        if _strip_tags(_footnote_html(src, sid)):
            fn_sects.append(sid)
    if fn_sects != EXPECTED_FOOTNOTE_SECTS:
        errors.append(f"footnote sects mismatch: got {fn_sects} "
                      f"want {EXPECTED_FOOTNOTE_SECTS}")
    foot_path = src / "footnotz.htm"
    if not foot_path.exists():
        errors.append("footnotz.htm missing")
    else:
        divs = re.findall(r'<div class="footnote">(.*?)</div>',
                          read_text(str(foot_path)), re.S)
        if len(divs) != 9:
            errors.append(f"footnotz divs={len(divs)} want 9")
        else:
            for idx in range(1, 10):
                d = divs[idx - 1]
                tg = sorted({int(x) for x in re.findall(
                    r'href="[^"]*sect(\d+)\.htm', d, re.I)})
                if tg != EXPECTED_FN_TARGETS[idx]:
                    errors.append(f"FN{idx} targets mismatch: got {tg} "
                                  f"want {EXPECTED_FN_TARGETS[idx]}")
            for idx in (7, 8, 9):
                pl = _strip_tags(divs[idx - 1]).lower()
                sect = EXPECTED_FN_TARGETS[idx][0]
                for kw, want_n in EXPECTED_FN79_COUNTS.items():
                    if pl.count(kw) != want_n:
                        errors.append(
                            f"FN{idx} count({kw})={pl.count(kw)} "
                            f"want {want_n}")
                if pl.count("endurance") != 0:
                    errors.append(f"FN{idx}: endurance word present")
                if re.search(r"\bpsychic\b|\bmindblast\b|psi-(surge|screen)",
                             pl):
                    errors.append(f"FN{idx}: psychic/psi term present")
                toks = re.findall(r"\b\d+\b",
                                  _strip_tags(divs[idx - 1]))
                if (len(toks) < 5 or toks[0] != str(idx)
                        or toks[1] != str(sect)
                        or toks[2:] != EXPECTED_FN79_DIGITS):
                    errors.append(f"FN{idx} digit tokens mismatch: "
                                  f"got {toks}")
            pl6 = _strip_tags(divs[5]).lower()
            toks6 = re.findall(r"\b\d+\b", _strip_tags(divs[5]))
            if toks6 != ["6", "6"] or pl6.count("weapon") != 1 \
                    or pl6.count("combat skill") != 0 \
                    or pl6.count("endurance") != 0 \
                    or pl6.count("deduct") != 0 \
                    or pl6.count("bonus") != 0:
                errors.append(f"FN6 category mismatch: tokens={toks6} "
                              f"weapon={pl6.count('weapon')}")
    print(f"p1: source footnotes={fn_sects} FN6-9 mapped, divs=9")

    # Fight-without-block audit (p.combat-stripped plain, B27 pattern).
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
    battles_plural = sorted(
        s for s in plain_nc
        if s not in EXPECTED_COMBAT_STATS and s not in EXPECTED_FIGHT
        and re.search(r"\bbattles\b", plain_nc[s].lower()))
    if battles_plural != EXPECTED_BATTLES_PLURAL:
        errors.append(f"battles-plural census mismatch: "
                      f"got {battles_plural} want {EXPECTED_BATTLES_PLURAL}")
    attack_only = sorted(
        s for s in plain_nc
        if s not in EXPECTED_COMBAT_STATS and s not in EXPECTED_FIGHT
        and re.search(r"\battack", plain_nc[s].lower()))
    if attack_only != EXPECTED_ATTACK_ONLY:
        errors.append(f"attack-only census mismatch: got {attack_only} "
                      f"want {EXPECTED_ATTACK_ONLY}")
    lose_re = re.compile(
        r"\b(lose|loses|lost|deduct|reduce)\b[^.]{0,30}?(\d+)\s+endurance")
    fight_lose = {}
    for sid in EXPECTED_FIGHT:
        lm = lose_re.search(plain_nc[sid].lower())
        if lm:
            fight_lose[sid] = int(lm.group(2))
    if fight_lose != EXPECTED_FIGHT_LOSEEND:
        errors.append(f"fight lose-END subset mismatch: got {fight_lose} "
                      f"want {EXPECTED_FIGHT_LOSEEND}")
    cs_phrase_noncombat = sorted(
        s for s in plain_nc
        if s not in EXPECTED_COMBAT_STATS
        and "combat skill" in plain_nc[s].lower())
    if cs_phrase_noncombat != [237]:
        errors.append(f"combat-skill-phrase noncombat mismatch: "
                      f"got {cs_phrase_noncombat} want [237]")

    # Evade word census + combat27 zero-evade assert.
    evword = sorted(
        s for s in plain_nc
        if re.search(r"\bevade|\bflee|\bfled\b", plain_nc[s].lower()))
    if evword != EXPECTED_EVWORD:
        errors.append(f"evade-word census mismatch: got {evword} "
                      f"want {EXPECTED_EVWORD}")
    evword_plain = {
        s for s in plain
        if re.search(r"\bevade|\bflee|\bfled\b", plain[s].lower())}
    if evword_plain & set(EXPECTED_COMBAT):
        errors.append("evade-word sect intersects combat27 (evade?)")
    print(f"p1: source fight={len(fight)} loseEND={len(fight_lose)} "
          f"battles_plural={battles_plural} "
          f"attack_only={len(attack_only)} evade_word={len(evword)} "
          f"combat27_evade=0")

    # Temp-mod / named-Kai / companion / psychic source censuses.
    temp_re = re.compile(
        r"\b(deduct|reduce|add|increase)\b.{0,80}\bcombat skill\b",
        re.I | re.S)
    temp_src = sorted(s for s in EXPECTED_COMBAT
                      if temp_re.search(plain[s]))
    if temp_src != EXPECTED_TEMP_TODO:
        errors.append(f"temp-mod source census mismatch: got {temp_src} "
                      f"want {EXPECTED_TEMP_TODO}")
    add_digit_re = re.compile(
        r"\badd\b[^.]{0,40}?(\d+)[^.]{0,30}?combat skill")
    add_digit = {}
    for sid in EXPECTED_TEMP_TODO:
        am = add_digit_re.search(plain_nc[sid].lower())
        if am:
            add_digit[sid] = int(am.group(1))
    if add_digit != EXPECTED_TEMP_ADD_DIGIT:
        errors.append(f"temp add-digit census mismatch: got {add_digit} "
                      f"want {EXPECTED_TEMP_ADD_DIGIT}")
    verb_only = sorted(s for s in EXPECTED_TEMP_TODO
                       if s not in add_digit)
    if verb_only != EXPECTED_TEMP_VERB_ONLY:
        errors.append(f"temp verb-only census mismatch: got {verb_only} "
                      f"want {EXPECTED_TEMP_VERB_ONLY}")
    for label, term, want in (
            ("magnara", "magnara", EXPECTED_MAGNARA),
            ("valiance", "valiance", EXPECTED_VALIANCE)):
        got = sorted(s for s in plain if term in plain[s].lower())
        if got != want:
            errors.append(f"named {label} census mismatch: got {got} "
                          f"want {want}")
        elif not set(got) <= set(EXPECTED_COMBAT):
            errors.append(f"named {label} sects outside combat27: {got}")
    kaiweapon = sorted(s for s in plain
                       if "kai weapon" in plain[s].lower())
    if kaiweapon != EXPECTED_KAIWEAPON:
        errors.append(f"kai-weapon-word census mismatch: "
                      f"got {len(kaiweapon)} sects want "
                      f"{len(EXPECTED_KAIWEAPON)}")
    companion = sorted(s for s in plain
                       if "companion" in plain[s].lower())
    if companion != EXPECTED_COMPANION_WORD:
        errors.append(f"companion-word census mismatch: "
                      f"got {companion} want {EXPECTED_COMPANION_WORD}")
    if set(companion) & set(EXPECTED_COMBAT):
        errors.append("companion-word sect intersects combat27")
    psychic = sorted(s for s in plain if "psychic" in plain[s].lower())
    if psychic != EXPECTED_PSYCHIC:
        errors.append(f"psychic-word census mismatch: got {psychic} "
                      f"want {EXPECTED_PSYCHIC}")
    if sorted(set(psychic) & set(EXPECTED_COMBAT)) != [254]:
        errors.append("psychic-in-combat27 mismatch: want [254]")
    mindblast = sorted(s for s in plain
                       if "mindblast" in plain[s].lower())
    if mindblast != EXPECTED_MINDBLAST:
        errors.append(f"mindblast census mismatch: got {mindblast} "
                      f"want {EXPECTED_MINDBLAST}")
    if set(mindblast) & set(EXPECTED_COMBAT):
        errors.append("mindblast sect intersects combat27")
    for term, want in (("psi-surge", []),
                       ("psi-screen", EXPECTED_PSI_SCREEN)):
        got = sorted(s for s in plain if term in plain[s].lower())
        if got != want:
            errors.append(f"{term} census mismatch: got {got} want {want}")
    print(f"p1: source temp={temp_src} add_digit={sorted(add_digit)} "
          f"verb_only={verb_only} kaiweapon={len(kaiweapon)} "
          f"companion={len(companion)} psychic_combat=[254] "
          f"mindblast_combat=0")

    # Meal source flags (huntmastery x meal-word intersection).
    gh = sorted(s for s in plain_nc
                if "huntmastery" in plain_nc[s].lower())
    if gh != EXPECTED_GH:
        errors.append(f"huntmastery-word census mismatch: got {gh} "
                      f"want {EXPECTED_GH}")
    mealword = sorted(s for s in plain_nc
                      if MEALWORD_RE.search(plain_nc[s].lower()))
    if mealword != EXPECTED_MEALWORD:
        errors.append(f"meal-word census mismatch: got {mealword} "
                      f"want {EXPECTED_MEALWORD}")
    if sorted(set(gh) & set(mealword)) != EXPECTED_MEAL_TODO:
        errors.append("forced-meal intersection mismatch: got "
                      f"{sorted(set(gh) & set(mealword))} "
                      f"want {EXPECTED_MEAL_TODO}")

    # Sect237 category census (noncombat cs-modifier, P4 handoff).
    low237 = plain_nc[237].lower()
    pre237 = [re.findall(r"\b\d+\b", low237[max(0, m.start() - 90):m.start()])
              for m in re.finditer(r"combat skill", low237)]
    if pre237 != [["1"], ["2"]]:
        errors.append(f"sect237 cs-preceding-digits mismatch: got {pre237}")
    am237 = add_digit_re.search(low237)
    dm237 = re.search(r"\bdeduct\b[^.]{0,40}?(\d+)[^.]{0,30}?combat skill",
                      low237)
    if not am237 or am237.group(1) != "1" or not dm237 \
            or dm237.group(1) != "2":
        errors.append("sect237 add/deduct digit patterns mismatch")
    for pat in (r"\bbow\b", r"\barrows?\b", r"\bquiver\b"):
        if not re.search(pat, low237):
            errors.append(f"sect237: word pattern {pat} absent")
    print(f"p1: source meals={EXPECTED_MEAL_TODO} sect237=cs_mod_noncombat")

    # Ingest signals + link graph cross-check (files required).
    sig_path = BOOK28 / "ingest_output" / "signals.tsv"
    link_path = BOOK28 / "ingest_output" / "link_graph.tsv"
    if not sig_path.exists():
        errors.append("ingest signals.tsv missing (run ingest first)")
    else:
        rows = list(csv.DictReader(
            read_text(str(sig_path)).splitlines(), delimiter="\t"))

        def _sig(name):
            return [int(r["id"]) for r in rows if r[name] == "1"]

        if len(_sig("combat")) != EXPECTED_SIGNAL_COMBAT:
            errors.append(f"ingest combat signal={len(_sig('combat'))} "
                          f"want {EXPECTED_SIGNAL_COMBAT}")
        if _sig("rnt") != EXPECTED_RNT:
            errors.append("ingest rnt signal != source RNT31")
        if _sig("evade") != EXPECTED_EVWORD:
            errors.append(f"ingest evade signal mismatch: "
                          f"got {_sig('evade')}")
        if _sig("meal") != EXPECTED_MEALWORD:
            errors.append(f"ingest meal signal mismatch: "
                          f"got {_sig('meal')}")
        if _sig("dis_grand_huntmastery") != EXPECTED_GH:
            errors.append("ingest huntmastery signal mismatch")
        print(f"p1: ingest signals combat={len(_sig('combat'))} "
              f"rnt={len(_sig('rnt'))} evade={len(_sig('evade'))} "
              f"meal={len(_sig('meal'))}")
    if not link_path.exists():
        errors.append("ingest link_graph.tsv missing (run ingest first)")
    else:
        grows = list(csv.DictReader(
            read_text(str(link_path)).splitlines(), delimiter="\t"))
        ing_edges = [(int(r["from"]), int(r["to"])) for r in grows]
        if collections.Counter(ing_edges) != collections.Counter(edges):
            errors.append(f"ingest link_graph mismatch: rows="
                          f"{len(ing_edges)} source edges={len(edges)}")
        print(f"p1: ingest link_graph rows={len(ing_edges)} "
              f"== source edges")
    return dict(adj)


def _load_qa(errors):
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "b28_qa_config_p1", BOOK28 / "qa_config.py")
    if spec is None or spec.loader is None:
        errors.append("qa_config.py load failed")
        return {}
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "QA", {}) or {}


def _stage_list(got, fresh, label, errors):
    """Dual-stage tolerant TODO-list assert (B27 pattern)."""
    if got not in (fresh, []):
        errors.append(f"{label} mismatch: got {got} want {fresh} or []")


def _check_draft(errors, qa, source_adj):
    """Draft-chunk census (dual-stage tolerant; PATCHES empty)."""
    knots = {}
    for fname in CHUNKS:
        text = read_text(str(FULL / fname))
        _, spans = split_knots(text)
        for sid, s, e in spans:
            knots[sid] = text[s:e]
    if sorted(knots) != list(range(1, NSECT + 1)):
        errors.append(f"draft knots mismatch: count={len(knots)}")
        return

    combat_call_re = re.compile(
        qa.get("combat_call_re",
               r"->\s*combat(_win_branch|_rnt_trap|_capped|_surprise"
               r"|_temp|_threshold)?\("))
    variant_re = re.compile(
        r"combat(_win_branch|_rnt_trap|_capped|_surprise|_temp"
        r"|_threshold)\(")
    plain_tail_re = re.compile(
        r"combat\(.*,\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\)")
    combat_knots, combat_blocks = [], 0
    combat_stats, combat_tails, n_variant = {}, {}, 0
    for sid in sorted(knots):
        hits = [ln for ln in knots[sid].splitlines()
                if combat_call_re.search(ln)]
        if not hits:
            continue
        combat_knots.append(sid)
        combat_blocks += len(hits)
        for ln in hits:
            if variant_re.search(ln):
                n_variant += 1
                continue
            m = plain_tail_re.search(ln)
            if m:
                combat_tails.setdefault(sid, []).append(
                    tuple(int(m.group(i)) for i in range(1, 6)))
    for sid, tails in combat_tails.items():
        combat_stats[sid] = (tails[0][0], tails[0][1])
    if combat_knots != EXPECTED_COMBAT:
        errors.append(f"draft combat knots mismatch: got {combat_knots} "
                      f"want {EXPECTED_COMBAT}")
    if combat_blocks != len(EXPECTED_COMBAT):
        errors.append(f"draft combat blocks={combat_blocks} "
                      f"want {len(EXPECTED_COMBAT)}")
    bad_stats = sorted(s for s, p in combat_stats.items()
                       if EXPECTED_COMBAT_STATS.get(s) != p)
    if bad_stats:
        errors.append(f"draft combat stats mismatch sects: {bad_stats}")
    if n_variant == 0:
        # Fresh stage: every plain call exact, tails all-zero args.
        if combat_stats != EXPECTED_COMBAT_STATS:
            errors.append("draft combat stats (fresh) != source census")
        bad_tails = sorted(
            s for s, tails in combat_tails.items()
            if tails != [EXPECTED_COMBAT_STATS[s] + (0, 0, 0)])
        if bad_tails:
            errors.append(f"draft combat tails (cs/end/0/0/0) mismatch "
                          f"sects: {bad_tails}")
    print(f"p1: draft combat={len(combat_knots)}/{combat_blocks} "
          f"variant_calls={n_variant}")

    roll = sorted(s for s in knots if "roll_rnt()" in knots[s])
    trap = sorted(s for s in knots if "combat_rnt_trap(" in knots[s])
    hand = sorted(s for s in knots if "TODO(hand-rnt)" in knots[s])
    _fresh = (roll == EXPECTED_ROLL and hand == EXPECTED_HAND
              and trap == [])
    _postp2 = (sorted(set(roll) | set(trap)) == EXPECTED_RNT
               and hand == [])
    if not (_fresh or _postp2):
        errors.append(f"draft roll/hand mismatch (want fresh "
                      f"roll{EXPECTED_ROLL}/hand{EXPECTED_HAND} or "
                      f"post-P2 roll31/hand[]): got roll={roll} "
                      f"hand={hand} trap={trap}")
    if _fresh and sorted(set(roll) & set(hand)) != EXPECTED_RNT_OVERLAP:
        errors.append(f"draft RNT fresh overlap mismatch: "
                      f"got {sorted(set(roll) & set(hand))} "
                      f"want {EXPECTED_RNT_OVERLAP}")
    if sorted(set(roll) | set(hand) | set(trap)) != EXPECTED_RNT:
        errors.append("draft RNT roll/hand/trap union != source RNT31")
    print(f"p1: draft RNT roll={len(roll)} hand={len(hand)} "
          f"trap={len(trap)}")

    # Graph over chunk sect diverts (comments stripped).
    adj, total_divs = collections.defaultdict(list), 0
    for sid in sorted(knots):
        for ln in knots[sid].splitlines():
            tgts = [int(x) for x in re.findall(
                r"->\s*sect(\d+)", strip_ink_comment(ln))]
            total_divs += len(tgts)
            adj[sid].extend(tgts)
    ins = collections.Counter(t for v in adj.values() for t in v)
    indegree0 = [i for i in range(1, NSECT + 1) if ins.get(i, 0) == 0]
    if indegree0 != EXPECTED_INDEG0:
        errors.append(f"draft indegree-0 mismatch: got {indegree0} "
                      f"want {EXPECTED_INDEG0}")
    seen = _bfs(adj, [1])
    if len(seen) != NSECT:
        errors.append(f"draft BFS reached {len(seen)}/{NSECT} "
                      f"want {NSECT}")
    terminals = sorted(s for s in knots if not adj[s])
    if terminals != EXPECTED_TERMINALS:
        errors.append(f"draft terminals mismatch: got {terminals} "
                      f"want {EXPECTED_TERMINALS}")
    if source_adj is not None:
        bad_sets = sorted(
            s for s in range(1, NSECT + 1)
            if set(adj.get(s, [])) != set(source_adj.get(s, [])))
        bad_multi = sorted(
            s for s in range(1, NSECT + 1)
            if collections.Counter(adj.get(s, []))
            != collections.Counter(source_adj.get(s, [])))
        if total_divs == EXPECTED_EDGES:
            if bad_multi:
                errors.append(f"draft per-sect divert multiset mismatch "
                              f"sects: {bad_multi}")
        elif total_divs > EXPECTED_EDGES and not bad_sets:
            print(f"p1: draft divert total {total_divs} > "
                  f"{EXPECTED_EDGES} (post-coding stage, target sets "
                  f"unchanged)")
        else:
            errors.append(f"draft sect diverts={total_divs} want "
                          f"{EXPECTED_EDGES} (fresh) with per-sect "
                          f"target sets unchanged")
            if bad_sets:
                errors.append(f"draft per-sect target-set mismatch "
                              f"sects: {bad_sets}")
    elif total_divs != EXPECTED_EDGES:
        errors.append(f"draft sect diverts={total_divs} want "
                      f"{EXPECTED_EDGES}")
    print(f"p1: draft sect_diverts={total_divs} BFS={len(seen)}/{NSECT} "
          f"indegree0={indegree0} terminals={terminals}")

    # TODO-stage lists (dual-stage tolerant).
    def _todo_sects(cat):
        return sorted({s for s in knots
                       if f"TODO({cat})" in knots[s]})
    _stage_list(_todo_sects("mech-meal"), EXPECTED_MEAL_TODO,
                "draft mech-meal TODO", errors)
    _stage_list(_todo_sects("temp-mods"), EXPECTED_TEMP_TODO,
                "draft temp-mods TODO", errors)

    # Mech detectors (qa_full mirror, dual-stage; expects []/[]).
    mech_kw = re.compile(qa.get(
        "mech_kw_re",
        r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon"
        r"|restor|regain"), re.I)
    mech_code = re.compile(qa.get("mech_code_re", r"combat\("))
    digit = re.compile(r"\d")
    todo_re = re.compile(r"//\s*TODO\(")
    restore_end_re = re.compile(r"restor|regain", re.I)
    endur_re = re.compile(r"endurance", re.I)
    flagged, flagged_nodigit = [], []
    for sid in sorted(knots):
        txt_all = knots[sid]
        if todo_re.search(txt_all) or mech_code.search(txt_all):
            continue
        for ln in txt_all.splitlines():
            s = ln.strip()
            if not s or s.startswith(
                    ("~", "{", "}", "-", "+", "#", "/", "->")):
                continue
            if digit.search(s) and mech_kw.search(s):
                flagged.append(sid)
                break
        for ln in txt_all.splitlines():
            s = ln.strip()
            if not s or s.startswith(
                    ("~", "{", "}", "-", "+", "#", "/", "->")):
                continue
            if restore_end_re.search(s) and endur_re.search(s):
                flagged_nodigit.append(sid)
                break
    if flagged:
        errors.append(f"draft mech_untodoed flags mismatch: "
                      f"got {flagged} want []")
    if flagged_nodigit:
        errors.append(f"draft mech_nodigit flags mismatch: "
                      f"got {flagged_nodigit} want []")
    print(f"p1: draft mech flags untodoed={flagged} "
          f"nodigit_restore={flagged_nodigit}")

    # Phase-stable qa_config locks, cross-checked only when set.
    if qa.get("expected_combat_knots") is not None \
            and qa["expected_combat_knots"] != len(EXPECTED_COMBAT):
        errors.append(f"qa_config expected_combat_knots != "
                      f"{len(EXPECTED_COMBAT)}")
    if qa.get("expected_combat_blocks") is not None \
            and qa["expected_combat_blocks"] != len(EXPECTED_COMBAT):
        errors.append(f"qa_config expected_combat_blocks != "
                      f"{len(EXPECTED_COMBAT)}")
    if qa.get("expected_combat_list") is not None \
            and list(qa["expected_combat_list"]) != EXPECTED_COMBAT:
        errors.append("qa_config expected_combat_list mismatch")
    if qa.get("expected_rnt_knots") is not None \
            and qa["expected_rnt_knots"] != len(EXPECTED_RNT):
        errors.append(f"qa_config expected_rnt_knots != {len(EXPECTED_RNT)}")
    if qa.get("expected_rnt_list") is not None \
            and list(qa["expected_rnt_list"]) != EXPECTED_RNT:
        errors.append("qa_config expected_rnt_list mismatch")
    if qa.get("orphan_allow") is not None \
            and list(qa["orphan_allow"]) != EXPECTED_UNREACH:
        errors.append(f"qa_config orphan_allow mismatch: "
                      f"got {qa.get('orphan_allow')} "
                      f"want {EXPECTED_UNREACH}")


def main():
    errors = []
    src = _source_dir(errors)
    adj = None
    if src is not None:
        adj = _check_source(src, errors)
    qa = _load_qa(errors)
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 28 first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    _missing = report_missing(PATCHES, seen, errors)
    if _missing:
        errors.append("p1: sections not in draft: %s" % (_missing,))
    print(f"p1: patched={sorted(patched)} skipped={sorted(skipped)}")
    _check_draft(errors, qa, adj)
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
