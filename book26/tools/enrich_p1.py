#!/usr/bin/env python3
"""P1 audit-only enrichment for Book 26 draft (idempotent, stdlib only).

Re-derived for B26 from B26 source XHTML maintext/footnotes and the
B26 draft chunks (Dec 11; see decisions.log p1-*). Structure mirrors
book25/tools/enrich_p1.py (lw_ops explicit_split_pass tail, fail-loud
errors, TODO recount), adapted to B26 census. Unlike B25, B26 needs
NO chunk patches at P1 (PATCHES empty): B26 has no numbered
combination-lock entries and no missing footnote links, so there is
nothing for a _puzzle-style divert to add. The sole lock sequence is
explicit in source maintext and already present as plain draft
choice legs, verified at P1 on both source and draft:

- sect270 ->53 (Telegnosis leg) / ->260 (otherwise leg)
- sect53 (first-button 3, Bronze Disc leg) ->21 / otherwise ->281
- sect260 (Bronze Disc leg) ->21 / otherwise ->90
- sect21 (sequence 3-2-1) ->321
- sect281 (3-2-1 ->321 / 3-1-2 ->312; first number 3 given)
- sect90 (all six 1/2/3 permutations ->123/132/213/231/312/321)

Each portal sect's draft knot carries exactly those sect diverts
and no TODO at P1. Gating semantics (discipline/item possession on
sects270/53/260) are dest-leg coding owned by P2, not P1 diverts.
Footnote scan at P1: per-section footnote sects are only 25 and 318
(footnotz entries 7 and 8 of 8; entries 1-6 have no sect backlinks,
7/8 backlink only to sect25/sect318 respectively). Neither footnote
hides a combination-lock divert; no B25-style answer-sect footnote
confirmations exist in B26. No puzzle divert is invented here.

rules.ink is unchanged at P1 (B25 P1 precedent: no rules helpers
needed for P1; B26 rules.ink is still the labelled P0 stub with
placeholder combat/new_character tunnels until the P2 mechanics
rewrite, so RNT/combat-mod coding against the stub helpers would
encode placeholder behaviour that the P2 census supersedes). P1
scope here is therefore the fail-loud census lock only; combat/RNT
coding is deferred per phase (RNT bands P2, combat specials P5).

Census (maintext method, reproduced at P1; ingest/draft
cross-checked):

- Combat 46 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical sects/stats (46/46):
  [8,24,25,26,27,31,33,40,45,47,50,57,89,91,93,108,109,111,113,119,
  127,128,136,143,146,156,163,179,183,196,208,215,226,234,244,282,
  292,293,298,299,302,316,328,340,342,348]; CS33-56 / END30-70.
  Ingest substring signal counts 121 sects for "combat" (full-text
  keyword, not p.combat); the 46 p.combat draft calls are the
  census. Per-sect CS/END pairs are locked in COMBAT_STATS below.
  Temp/immunity/evade modifier coding deferred (draft TODOs
  preserved verbatim).
- RNT 68 sects == ingest rnt-signal list == source maintext
  pick-a-number set == source maintext random.htm-link set:
  23 draft roll_rnt knots
  [9,14,15,28,38,44,48,81,112,121,158,178,187,261,262,272,278,285,
  300,301,310,322,331] union 49 hand-rnt TODO knots
  [6,7,12,13,19,20,23,29,36,43,44,48,55,71,79,99,105,106,129,155,
  158,159,164,166,169,180,184,188,192,193,219,223,227,253,259,262,
  265,268,269,274,276,280,287,309,318,325,337,338,347] (overlap x4
  sects44/48/158/262 carry both a draft roll and a hand-rnt TODO;
  19 roll-only + 45 hand-only + 4 overlap = 68). This reconciles
  the draft-observed "RNT knots 23" (roll_rnt() calls only, qa_full
  expect-rnt) with the 68-sect source census: the other 45
  hand-only sects have no roll_rnt() call until band coding at P2
  (B25 P1 pattern: expected_rnt_knots locks the source census;
  qa_full expect FAIL at P1 until P2 codes the bands).
- Graph: 582 maintext sect edges = whole-file local sect hrefs
  (ingest method; footnote sections carry no local sect hrefs),
  0 unresolved, 0 self-loops, indegree-0 [1] only, outdegree-0
  terminals [104,149,249,271,329,350] (350 = finale), BFS from
  sect1 reaches 350/350 => orphan_allow [] confirmed, no P1
  divert changes the graph. Draft chunk sect diverts (qa_full
  comment-stripped method) = 582 exactly. Draft.py stdout
  "diverts=585" is an internal-counter artefact, NOT ink: its
  emit_rnt_branches else-branch double-appends the last target
  for 3-way RNT branches, overcounting sect28 (->98), sect121
  (->232) and sect322 (->232) by one each (585 internal vs 582
  emitted, verified at P1); the book_intro/story_so_far/start/
  new_character flow lives in book26_full.ink and is counted by
  neither number.
- Mech debt (qa_full mech_untodoed detector: digit+keyword prose
  line, no TODO, no mech-code): sects63/73 only, each verified in
  source at P1 (sect63 deterministic restore 3 ENDURANCE; sect73
  gather food for 2 Meals, with potion-item restore prose in the
  same knot). The same two sects are the mech_nodigit flags; per
  B25/B24 P1 precedent they carry NO mech_nodigit_allow entry
  (the gate FAIL at P1 is the visible P2 debt, cleared when P2
  codes the deterministic/item legs). Source-wide deterministic
  prose scan at P1 (lose/restore ENDURANCE, Meals gathers) found
  no other untodoed+uncoded sect: every other hit is TODO-marked
  or draft-coded (combat/RNT branches).
- Images (draft-observed at P1, for the P4 media census): 20 ill
  placements / 20 distinct ill1-20 in draft (source ill img sects
  26/33/50/74/86/91/109/127/146/156/190/197/226/247/261/283/300/
  315/328/341, no small placements in draft; source small img
  scan = 18 placements / 12 distinct small1-12 on 17 sects,
  total 38 placements, P4-owned).

Deferred at P1 (TODO markers preserved verbatim; decisions.log
p1-deferred): all RNT band/mod coding x68 -> P2; deterministic
mech sects63/73 + portal/discipline/item/bow/rank gate audit ->
P2 (non-TODO gate audit -> P5); GC takes/loot, meals, curing ->
P2/P3; veteran ladder (ruling A) + GC pouch cap (ruling B) -> P3;
media38 placement + danger routing -> P4; Kai Weapon named
triggers (ruling C) / combat specials -> P5.

P1-stage draft-shape asserts (draft roll/hand split, mech flags,
draft sect-divert count) are DUAL-STAGE tolerant since P2 (B25
handled this by carrying no draft-shape asserts at all; B26 keeps
its asserts but accepts both the fresh-draft stage -- roll23/
hand49, mech [63,73] -- and the post-P2 stage -- roll68/hand[],
mech [] -- so the pipeline order draft->p1->p2 and a standalone
p1 rerun after p2 both stay green; source census constants are
phase-stable, EXPECTED_ROLL/EXPECTED_HAND/EXPECTED_MECH_* lock
the fresh-draft stage). qa_config cross-checks here intentionally
cover only the phase-stable locks (combat/RNT counts+lists,
orphan_allow), never mech_untodoed_allow (P2 empties it as coded,
B25 precedent).

Idempotent: PATCHES is empty (audit-only; explicit_split_pass
rewrites nothing), census scans are read-only, so re-runs produce
no chunk diff. Fails loudly (exit 1) on any census mismatch.
"""
import collections
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, split_knots, strip_ink_comment
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK26 = HERE.parent
FULL = BOOK26 / "build" / "full"
CHUNKS = book_paths(BOOK26).chunks

MARKER = "// P1:"

PATCHES = {}

# --- Locked P1 census (re-derived Dec 11 from B26 source + draft) ---
EXPECTED_COMBAT_STATS = {
    8: (47, 45), 24: (56, 50), 25: (40, 30), 26: (48, 45),
    27: (50, 50), 31: (47, 45), 33: (40, 30), 40: (44, 44),
    45: (40, 32), 47: (44, 40), 50: (40, 70), 57: (47, 45),
    89: (50, 55), 91: (56, 50), 93: (50, 55), 108: (38, 42),
    109: (42, 44), 111: (40, 30), 113: (48, 40), 119: (40, 32),
    127: (45, 40), 128: (44, 40), 136: (44, 30), 143: (47, 45),
    146: (33, 38), 156: (50, 55), 163: (40, 40), 179: (50, 55),
    183: (47, 45), 196: (40, 30), 208: (40, 32), 215: (33, 38),
    226: (47, 45), 234: (50, 55), 244: (47, 45), 282: (40, 65),
    292: (42, 40), 293: (40, 30), 298: (48, 45), 299: (50, 50),
    302: (44, 44), 316: (44, 32), 328: (48, 42), 340: (40, 65),
    342: (40, 30), 348: (40, 32),
}
EXPECTED_COMBAT = sorted(EXPECTED_COMBAT_STATS)
EXPECTED_RNT = [
    6, 7, 9, 12, 13, 14, 15, 19, 20, 23, 28, 29, 36, 38, 43, 44, 48,
    55, 71, 79, 81, 99, 105, 106, 112, 121, 129, 155, 158, 159, 164,
    166, 169, 178, 180, 184, 187, 188, 192, 193, 219, 223, 227, 253,
    259, 261, 262, 265, 268, 269, 272, 274, 276, 278, 280, 285, 287,
    300, 301, 309, 310, 318, 322, 325, 331, 337, 338, 347,
]
EXPECTED_ROLL = [
    9, 14, 15, 28, 38, 44, 48, 81, 112, 121, 158, 178, 187, 261, 262,
    272, 278, 285, 300, 301, 310, 322, 331,
]
EXPECTED_HAND = [
    6, 7, 12, 13, 19, 20, 23, 29, 36, 43, 44, 48, 55, 71, 79, 99,
    105, 106, 129, 155, 158, 159, 164, 166, 169, 180, 184, 188, 192,
    193, 219, 223, 227, 253, 259, 262, 265, 268, 269, 274, 276, 280,
    287, 309, 318, 325, 337, 338, 347,
]
EXPECTED_TERMINALS = [104, 149, 249, 271, 329, 350]
EXPECTED_PORTAL = {
    270: [53, 260],
    53: [21, 281],
    260: [21, 90],
    21: [321],
    281: [321, 312],
    90: [123, 132, 213, 231, 312, 321],
}
EXPECTED_FOOTNOTE_SECTS = [25, 318]
EXPECTED_MECH_UNTODOED = [63, 73]
EXPECTED_MECH_NODIGIT = [63, 73]
EXPECTED_SIGNAL_COMBAT = 121
EXPECTED_EDGES = 582
EXPECTED_DRAFT_SECT_DIVERTS = 582


def _source_dir(errors):
    """Resolve B26 source XHTML dir via book.json (ingest method)."""
    try:
        cfg = json.loads(read_text(str(BOOK26 / "book.json")))
        materials = Path(os.environ.get("LONEWOLF_MATERIALS")
                         or BOOK26.parent / "Materials")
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


def _check_source(src, errors):
    """Source-XHTML census: combat/RNT/graph/portal/footnotes."""
    combat = {}
    for path in src.glob("sect*.htm"):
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

    rnt_pick, rnt_random = set(), set()
    edges = []
    portal = {}
    for sid in range(1, 351):
        if not (src / f"sect{sid}.htm").exists():
            errors.append(f"source sect{sid}.htm missing")
            continue
        mt = _maintext_html(src, sid)
        plain_low = _strip_tags(mt).lower()
        if "pick a number" in plain_low or "random number" in plain_low:
            rnt_pick.add(sid)
        if re.search(r"random\.htm", mt, re.I):
            rnt_random.add(sid)
        targets = [int(x) for x in re.findall(
            r'href="[^"]*sect(\d+)\.htm', mt, re.I)]
        edges.extend((sid, t) for t in targets)
        if sid in EXPECTED_PORTAL:
            portal[sid] = targets
    if sorted(rnt_pick) != EXPECTED_RNT:
        errors.append(f"source RNT pick-a-number mismatch: "
                      f"got {sorted(rnt_pick)} want {EXPECTED_RNT}")
    if sorted(rnt_random) != EXPECTED_RNT:
        errors.append(f"source RNT random.htm-link mismatch: "
                      f"got {sorted(rnt_random)} want {EXPECTED_RNT}")
    if portal != EXPECTED_PORTAL:
        errors.append(f"source portal targets mismatch: got {portal} "
                      f"want {EXPECTED_PORTAL}")

    ins = collections.Counter(t for _, t in edges)
    outs = collections.Counter(s for s, _ in edges)
    indegree0 = [i for i in range(1, 351) if ins.get(i, 0) == 0]
    terminals = [i for i in range(1, 351) if outs.get(i, 0) == 0]
    unresolved = sorted({t for _, t in edges if not 1 <= t <= 350})
    selfloops = [(s, t) for s, t in edges if s == t]
    adj = collections.defaultdict(list)
    for s, t in edges:
        adj[s].append(t)
    seen, stack = {1}, [1]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    if len(edges) != EXPECTED_EDGES:
        errors.append(f"source maintext edges={len(edges)} "
                      f"want {EXPECTED_EDGES}")
    if indegree0 != [1]:
        errors.append(f"source indegree-0 mismatch: got {indegree0} want [1]")
    if terminals != EXPECTED_TERMINALS:
        errors.append(f"source terminals mismatch: got {terminals} "
                      f"want {EXPECTED_TERMINALS}")
    if unresolved:
        errors.append(f"source unresolved targets: {unresolved}")
    if selfloops:
        errors.append(f"source self-loops: {selfloops}")
    if len(seen) != 350:
        errors.append(f"source BFS from sect1 reached {len(seen)}/350 "
                      f"unreachable={sorted(set(range(1, 351)) - seen)}")
    print(f"p1: source RNT={len(rnt_pick)} edges={len(edges)} "
          f"BFS={len(seen)}/350 indegree0={indegree0} "
          f"terminals={terminals}")

    fn_sects = []
    for sid in range(1, 351):
        fh = _footnote_html(src, sid)
        if _strip_tags(fh):
            fn_sects.append(sid)
            if re.findall(r'href="[^"]*sect\d+\.htm', fh, re.I):
                errors.append(f"sect{sid}: footnote section carries a "
                              f"sect href (lock divert?)")
    if fn_sects != EXPECTED_FOOTNOTE_SECTS:
        errors.append(f"footnote sects mismatch: got {fn_sects} "
                      f"want {EXPECTED_FOOTNOTE_SECTS}")
    foot_path = src / "footnotz.htm"
    if not foot_path.exists():
        errors.append("footnotz.htm missing")
    else:
        divs = re.findall(r'<div class="footnote">(.*?)</div>',
                          read_text(str(foot_path)), re.S)
        backlinks = {}
        for idx, d in enumerate(divs, 1):
            tgts = sorted({int(x) for x in re.findall(
                r'href="[^"]*sect(\d+)\.htm', d, re.I)})
            if tgts:
                backlinks[idx] = tgts
        if len(divs) != 8 or backlinks != {7: [25], 8: [318]}:
            errors.append(f"footnotz mismatch: divs={len(divs)} "
                          f"sect-backlink entries={backlinks} "
                          f"want 8 divs, {{7:[25], 8:[318]}}")


def _load_qa(errors):
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "b26_qa_config_p1", BOOK26 / "qa_config.py")
    if spec is None or spec.loader is None:
        errors.append("qa_config.py load failed")
        return {}
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "QA", {}) or {}


def _check_draft(errors, qa):
    """Draft-chunk census: combat/RNT/diverts/mech (P1-stage)."""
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
    if combat_stats != EXPECTED_COMBAT_STATS:
        errors.append("draft combat stats mismatch vs source census")

    roll = sorted(s for s in knots if "roll_rnt()" in knots[s])
    hand = sorted(s for s in knots if "TODO(hand-rnt)" in knots[s])
    _fresh = (roll == EXPECTED_ROLL and hand == EXPECTED_HAND)
    _postp2 = (roll == EXPECTED_RNT and hand == [])
    if not (_fresh or _postp2):
        errors.append(f"draft roll/hand knots mismatch (want fresh "
                      f"roll{EXPECTED_ROLL}/hand{EXPECTED_HAND} or "
                      f"post-P2 roll{EXPECTED_RNT}/hand[]): got "
                      f"roll={roll} hand={hand}")
    if sorted(set(roll) | set(hand)) != EXPECTED_RNT:
        errors.append("draft RNT roll/hand union != source RNT68")
    print(f"p1: draft combat={len(combat_knots)}/{combat_blocks} "
          f"RNT roll={len(roll)} hand={len(hand)} "
          f"overlap={sorted(set(roll) & set(hand))}")

    total_divs, draft_portal = 0, {}
    for sid in sorted(knots):
        tgts = []
        for ln in knots[sid].splitlines():
            tgts.extend(int(x) for x in re.findall(
                r"->\s*sect(\d+)", strip_ink_comment(ln)))
        total_divs += len(tgts)
        if sid in EXPECTED_PORTAL:
            draft_portal[sid] = tgts
    if total_divs != EXPECTED_DRAFT_SECT_DIVERTS:
        errors.append(f"draft sect diverts={total_divs} "
                      f"want {EXPECTED_DRAFT_SECT_DIVERTS}")
    if draft_portal != EXPECTED_PORTAL:
        errors.append(f"draft portal targets mismatch: "
                      f"got {draft_portal} want {EXPECTED_PORTAL}")
    print(f"p1: draft sect_diverts={total_divs} "
          f"(draft.py internal 585 = 582 + double-counted sects"
          f"28/121/322 last targets)")

    mech_kw = re.compile(qa.get(
        "mech_kw_re",
        r"ENDURANCE|COMBAT SKILL|Gold Crown|Backpack|Meal|Weapon"
        r"|restor|regain"), re.I)
    mech_code = re.compile(qa.get("mech_code_re", r"combat\("))
    digit = re.compile(r"\d")
    todo_re = re.compile(r"//\s*TODO\(")
    restore_re = re.compile(r"restor|regain", re.I)
    endur_re = re.compile(r"endurance", re.I)
    flagged, nodigit = [], []
    for sid in sorted(knots):
        lines = knots[sid].splitlines()
        txt = "\n".join(lines)
        if todo_re.search(txt) or mech_code.search(txt):
            continue
        for ln in lines:
            s = ln.strip()
            if not s or s.startswith(("~", "{", "}", "-", "+", "#",
                                      "/", "->")):
                continue
            if digit.search(s) and mech_kw.search(s):
                flagged.append(sid)
                break
        for ln in lines:
            s = ln.strip()
            if not s or s.startswith(("~", "{", "}", "-", "+", "#",
                                      "/", "->")):
                continue
            if restore_re.search(s) and endur_re.search(s):
                nodigit.append(sid)
                break
    _fresh_mech = (flagged == EXPECTED_MECH_UNTODOED
                   and nodigit == EXPECTED_MECH_NODIGIT)
    _postp2_mech = (flagged == [] and nodigit == [])
    if not (_fresh_mech or _postp2_mech):
        errors.append(f"draft mech flags mismatch (want fresh "
                      f"untodoed{EXPECTED_MECH_UNTODOED}/nodigit"
                      f"{EXPECTED_MECH_NODIGIT} or post-P2 []/[]): "
                      f"got untodoed={flagged} nodigit={nodigit}")
    print(f"p1: draft mech_untodoed={flagged} mech_nodigit={nodigit}")


def _check_ingest_and_qa(errors, qa):
    """Ingest signals + phase-stable qa_config locks (if set)."""
    sig_path = BOOK26 / "ingest_output" / "signals.tsv"
    if not sig_path.exists():
        errors.append("ingest_output/signals.tsv missing "
                      "(run ingest.py --book 26 first)")
    else:
        rows = [ln.split("\t") for ln in
                read_text(str(sig_path)).strip().splitlines()]
        header = rows[0]
        try:
            ci = header.index("combat")
            ri = header.index("rnt")
            combat_sig = sorted(int(r[0]) for r in rows[1:]
                                if r[ci] == "1")
            rnt_sig = sorted(int(r[0]) for r in rows[1:]
                             if r[ri] == "1")
            if len(combat_sig) != EXPECTED_SIGNAL_COMBAT:
                errors.append(f"ingest combat signal count="
                              f"{len(combat_sig)} want "
                              f"{EXPECTED_SIGNAL_COMBAT}")
            if rnt_sig != EXPECTED_RNT:
                errors.append(f"ingest rnt signal mismatch: got {rnt_sig}")
            print(f"p1: ingest signals combat={len(combat_sig)} "
                  f"rnt={len(rnt_sig)}")
        except (ValueError, IndexError) as exc:
            errors.append(f"signals.tsv parse failed: {exc}")

    def _expect(key, want):
        got = qa.get(key)
        if got is not None and got != want:
            errors.append(f"qa_config {key}={got} want {want}")

    _expect("expected_combat_knots", len(EXPECTED_COMBAT))
    _expect("expected_combat_blocks", len(EXPECTED_COMBAT))
    _expect("expected_rnt_knots", len(EXPECTED_RNT))
    _expect("expected_combat_list", EXPECTED_COMBAT)
    _expect("expected_rnt_list", EXPECTED_RNT)
    _expect("orphan_allow", [])


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no "
                                            "P1 marker (bug)",
                              draft_hint="run draft.py --book 26 first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p1: patched={sorted(patched)} skipped={sorted(skipped)} "
          f"(audit-only, PATCHES empty: no B26 puzzle diverts)")

    qa = _load_qa(errors)
    src = _source_dir(errors)
    if src is not None:
        _check_source(src, errors)
    _check_draft(errors, qa)
    _check_ingest_and_qa(errors, qa)
    print(f"p1: portal_sects={sorted(EXPECTED_PORTAL)} "
          f"footnote_sects={EXPECTED_FOOTNOTE_SECTS} puzzles=0")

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
