#!/usr/bin/env python3
"""P1 census locks + numbered-puzzle diverts for Book 29 draft.

Re-derived for B29 from B29 source XHTML maintext/inline footnotes,
the B29 draft chunks, and the B29 ingest signals/link graph (Dec 12;
see decisions.log p1-*). Structure mirrors book28/tools/enrich_p1.py
(lw_common book_paths/split_knots tail, fail-loud census asserts over
source + draft + ingest, dual-stage tolerant draft-shape asserts),
adapted fresh with b29_ naming, plus the book27/tools/enrich_p1.py
numbered-puzzle PATCHES form (B27 _puzzle: correct-answer choice
added, incorrect-or-cannot leg kept). B28 has no puzzle legs and B27
had exactly two TODO-form entries; B29 has three entries in two draft
forms (see PATCHES below). Wager/gold doubling on the correct legs
is NOT coded here (B27 ownership split: P1 codes the graph leg only,
wager mechanics are P2-owned).

Puzzle diverts coded here (PATCHES, the only chunk mutations):
- sect62 (numbered.htm link in maintext; draft already carries an
  incorrect-answer choice ->132) -> Answer12 -> sect12 added before
  the incorrect choice, which is kept verbatim (backreference). sect12
  carries inline FN5 (digit token 5) and exits ->59.
- sect314 (same draft shape) -> Answer12 -> sect12 added likewise;
  incorrect choice ->132 kept. sect314 carries inline FN9.
- sect291 (numbered.htm link + answer-instruction phrase; draft
  TODO(1-link-other) + bare divert ->187) -> Answer41 -> sect41
  (B27 exact TODO-regex form); incorrect-or-cannot ->187 kept as the
  second choice. sect41 carries inline FN6 (digit tokens 6/291,
  footnote href ->291) and exits ->110/286.
Sects12/41 have indegree-0 in the source maintext graph (no sect-href
inbound): they are the numbered-puzzle destinations. FN7 (sect62) /
FN8 (sect291) / FN9 (sect314) digit tokens corroborate the entry
mapping structurally; the riddle reading itself is parent-verified
(decisions.log p1-puzzles). No footnotz.htm exists in B29 source
(asserted below): footnotes are inline <section id="footnotes">.

rules.ink is unchanged at P1. NO gates/RNT bands/gold/meals/combat
coding here -- those TODOs are preserved verbatim for P2+ (the one
TODO(1-link-other) consumed by the sect291 puzzle patch is the sole
P1 TODO removal).

Census locked here (source maintext method; ingest/draft crossed):
- Combat 41 sects, all p.combat-labelled, one block each: stats in
  EXPECTED_COMBAT_STATS (CS30-54 / END26-60); draft combat() calls
  41/41 identical sects/stats; tails (cs,end,allow,evade,immune) with
  allow/evade args 0 x41 and immune arg 1 at sect100 only, 0 else.
  Ingest combat signal = 136 sects (full-text keyword, not p.combat).
- RNT 26 sects == ingest rnt-signal list == source pick-a-number
  set == source random.htm-link set: 14 draft roll_rnt knots union
  18 hand-rnt TODO knots, overlap x10, union x22; the x4 source sects
  absent from the fresh draft split are [38,185,200,339], each with
  its random.htm link inside a list item (draft list bodies carry
  has_rnd False; asserted form below, P2-owned coding). Sects57/75
  are backpack-slot RNT (pick-number window: backpack word + digit
  tokens 1/10 present, asserted; erase-form coding P2). Band/mod
  sub-census is P2-owned, not asserted here.
- Graph: 544 source maintext edges == 544 fresh chunk-emitted sect
  diverts (per-sect multiset identical); ingest link_graph rows 545
  = whole-file sect hrefs (maintext 544 + footnote href 41->291 x1,
  diff asserted); draft.py reported diverts=545 at P0 = emitted 544
  + x1 duplicate final-target count in its branch counting at
  sect169 (emitted lines unaffected). Post-puzzle emitted diverts
  547 (= 544 + 3 legs). Pre-patch BFS-from-sect1 348/350 (unreachable
  [12,41], indegree-0 [1,12,41]); post-patch BFS 350/350, indegree-0
  [1] only; terminals [253,350] (draft forms: -> END x2). Orphans []
  FINAL.
- Footnotes: inline footnote-section sects [12,41,62,291,314] x5 ONLY
  (no footnotz.htm); FN digit tokens {12:[5], 41:[6,291], 62:[7],
  291:[8], 314:[9]}; footnote hrefs x1 total (41->291); category
  counts (weapon / combat-skill / endurance / psychic / mindblast /
  kai-weapon / add / bonus / deduct words) x0 in all five; footnote
  sects in combat41 x0 => FN combat-modifier handoffs x0.
- Fight-without-block audit (p.combat-stripped maintext, B27/B28
  fight/battle regex, excl. combat41): 36 sects [EXPECTED_FIGHT]
  (fight-stem-only x21 + battle-exact-only x11 + both x4, disjoint)
  plus battles-plural x0 and attack-stem-only secondary scan x22.
  Verdicts: combat-call-needed x0; deterministic lose-ENDURANCE
  subset x0 (B28 lose-regex over the fight set); flavour/route-choice
  remainder x36. Combat-skill-phrase noncombat sects x12
  [EXPECTED_CS_NONCOMBAT] (no p.combat stat pairs; P5 handoff). The
  41-block census is therefore COMPLETE for P5.
- Evade: combat41 evade/flee/fled words (p.combat-stripped) in sects
  [157,324,347] x3 only, all pre-combat-phrase narration positions;
  draft allow/evade-rounds args 0 x41. Bookwide evade-word sects x17
  == ingest evade signal. Draft TODO(evade-deferred) x5 sects
  [9,204,274,332,343] (all in the evword set, all noncombat: P5
  choice-leg handoffs, no combat evade parameter). Draft
  TODO(immunity) x3 sects [100,121,256] == source immune-to set in
  combat41; immune-to-mindblast subset [100] == draft immune-arg-1
  sect (P5 form ruling).
- Temp-mod / named-Kai / psychic censuses (see p1-tempmisc): draft
  TODO(temp-mods) x25 == source verb+combat-skill pattern combat
  sects x25; add-digit bonuses x12 {28:6, 83:3, 100:4, 121:3, 161:3,
  174:6, 207:6, 256:3, 296:3, 304:6, 328:3, 347:2}; deduct-digit x4
  {23:4, 242:4, 268:4, 307:4}; verb-only remainder x9 sects
  [2,51,70,101,116,131,222,230,319]. Named Kai Weapon triggers
  (equipmnt table x10, maintext word scan): spawnsmite x5 and
  valiance x5, both sects [2,51,100,230,319] (all combat41); the
  other eight names x0 bookwide (ruling C, P5-owned). Kai-weapon
  word bookwide x47, in combat41 x26. Companion word bookwide x37,
  in combat41 x6, in temp-mods subset x4. Psychic word bookwide x23,
  in combat41 x11; mindblast bookwide x6, in combat41 sect100;
  psi-surge bookwide x5, in combat41 sect116; psi-screen bookwide
  x4, in combat41 sect230.
- Meals / sect220 (see p1-meals220): huntmastery-word sects x8 ==
  ingest dis_grand_huntmastery signal; meal-word sects x27 ==
  ingest meal signal; intersection x0 (asserted; the seven draft
  mech-meal sects carry huntmastery word x0 whole-file). Draft
  mech-meal TODO x7 sects [55,97,184,216,299,308,347] is reproduced
  fail-loud by the draft-rule replica (meal-word para with
  must-eat / lose-endurance / eat-word flag, combat/choice/deadend
  paras excluded, list bodies joined; meal coding P2). Sect220 is
  the sole P0 choice_digits violator (section-number digit token in
  a choice label; P2 label cleanup, no qa key, recorded only).
- Mech: fresh-draft detector replica (qa_full mirror) flags x12
  mech_untodoed [86,134,179,223,236,240,260,287,305,322,337,340]
  and x6 mech_nodigit [179,223,240,305,322,337] (P0-verified, real
  deterministic-prose sects, P2-owned coding): both qa_config allows
  stay [] so the gates FAIL visibly as P2 debt (decisions p1-locks).

P1-stage draft-shape asserts are DUAL-STAGE tolerant (B27/B28
pattern): fresh-draft shapes (roll14/hand18 overlap x10 union22 +
missing4, plain combat calls exact with tails, meal/temp/immunity/
evade-deferred TODO lists present, 544 emitted sect diverts with
puzzle legs absent, mech flags x12/x6) OR post-coding shapes
(roll|trap = RNT26 with hand [], TODO lists consumed, emitted-divert
total 547+ with per-sect target sets = source sets + puzzle targets,
mech flags []). Source census constants are phase-stable. qa_config
cross-checks cover only phase-stable locks when set (combat/RNT
counts+lists, orphan_allow []), never mech allows.

Idempotent: knots already containing a `// P1:` marker are skipped;
census scans are read-only. Fails loudly (exit 1) on any census
mismatch or missing source/draft/ingest file. No book prose anywhere
in this script (sect numbers, counts, keyword categories, short
table-name tokens only).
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
BOOK29 = HERE.parent
FULL = BOOK29 / "build" / "full"
CHUNKS = book_paths(BOOK29).chunks

MARKER = "// P1:"

PATCHES = {}

# Numbered-entry puzzle diverts (B27 _puzzle form, adapted to the two
# B29 draft shapes): correct-answer choice added, incorrect leg kept.

def _puzzle_todo(sid, answer, wrong):
    # B27 exact form (sect291): TODO(1-link-other) + one intervening
    # line + bare divert replaced by marker + correct/incorrect pair.
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]


def _puzzle_choice(sid, answer, wrong):
    # B29 sects62/314 form: draft already carries the incorrect-answer
    # choice line; insert the correct-answer choice immediately before
    # it, keeping the incorrect line verbatim via backreference.
    PATCHES[sid] = [('regex', r'\+ \[[^\n]*\] \*\*[^\n]*\*\* -> sect%d\n' % wrong,
                     MARKER + ' numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer)
                     + r'\g<0>')]


_puzzle_choice(62, 12, 132)
_puzzle_choice(314, 12, 132)
_puzzle_todo(291, 41, 187)

NSECT = 350

# --- Locked P1 census (re-derived Dec 12 from B29 source+draft) ---
EXPECTED_COMBAT_STATS = {
    2: (50, 50), 23: (40, 40), 28: (45, 57), 48: (30, 26),
    51: (50, 50), 54: (38, 38), 60: (45, 42), 66: (42, 37),
    70: (45, 34), 83: (41, 42), 100: (54, 52), 101: (34, 50),
    109: (34, 30), 116: (45, 40), 118: (45, 45), 121: (42, 40),
    131: (38, 33), 150: (48, 50), 157: (38, 38), 158: (36, 32),
    161: (42, 40), 174: (45, 57), 194: (30, 26), 195: (44, 40),
    207: (45, 59), 222: (45, 38), 230: (50, 50), 242: (45, 45),
    256: (42, 40), 257: (32, 30), 262: (44, 44), 265: (42, 38),
    268: (45, 45), 296: (41, 42), 304: (45, 60), 307: (45, 45),
    319: (50, 50), 324: (34, 36), 328: (42, 40), 342: (48, 48),
    347: (42, 38),
}
EXPECTED_COMBAT = sorted(EXPECTED_COMBAT_STATS)
EXPECTED_RNT = [
    18, 37, 38, 57, 72, 75, 81, 88, 91, 100, 117, 120, 145, 159,
    169, 185, 189, 200, 210, 211, 228, 234, 290, 323, 333, 339,
]
EXPECTED_ROLL = [
    18, 37, 57, 72, 75, 81, 88, 117, 145, 159, 169, 210, 234, 323,
]
EXPECTED_HAND = [
    37, 57, 72, 75, 81, 88, 91, 100, 117, 120, 145, 189, 210, 211,
    228, 290, 323, 333,
]
EXPECTED_RNT_OVERLAP = [37, 57, 72, 75, 81, 88, 117, 145, 210, 323]
EXPECTED_RNT_MISSING_DRAFT = [38, 185, 200, 339]
EXPECTED_TERMINALS = [253, 350]
EXPECTED_EDGES_MAIN = 544
EXPECTED_EDGES_INGEST = 545
EXPECTED_FN_HREF_DIFF = [(41, 291)]
EXPECTED_INDEG0_PRE = [1, 12, 41]
EXPECTED_UNREACH_PRE = [12, 41]
EXPECTED_INDEG0_POST = [1]
EXPECTED_UNREACH_POST = []
EXPECTED_DRAFT_DIVERTS_FRESH = 544
EXPECTED_DRAFT_DIVERTS_POST = 547
EXPECTED_PUZZLE_LEGS = {62: 12, 314: 12, 291: 41}
EXPECTED_PUZZLE_WRONG = {62: 132, 314: 132, 291: 187}
EXPECTED_FOOTNOTE_SECTS = [12, 41, 62, 291, 314]
EXPECTED_FN_DIGITS = {
    12: ["5"], 41: ["6", "291"], 62: ["7"], 291: ["8"], 314: ["9"],
}
EXPECTED_FN_HREFS = {12: [], 41: [291], 62: [], 291: [], 314: []}
EXPECTED_FN_ZERO_CATS = [
    "weapon", "combat skill", "endurance", "psychic", "mindblast",
    "kai weapon", "add", "bonus", "deduct",
]
EXPECTED_FIGHT = [
    1, 17, 47, 49, 50, 65, 68, 72, 104, 106, 107, 128, 135, 140,
    167, 171, 177, 178, 181, 201, 203, 204, 223, 224, 232, 241, 244,
    249, 252, 263, 281, 293, 297, 317, 323, 332,
]
EXPECTED_FIGHT_STEM_ONLY = [
    1, 17, 49, 50, 65, 68, 72, 128, 140, 167, 171, 201, 203, 204,
    232, 241, 244, 263, 293, 323, 332,
]
EXPECTED_FIGHT_BATTLE_ONLY = [
    47, 106, 135, 178, 181, 224, 249, 252, 281, 297, 317,
]
EXPECTED_FIGHT_BOTH = [104, 107, 177, 223]
EXPECTED_FIGHT_LOSEEND = {}
EXPECTED_BATTLES_PLURAL = []
EXPECTED_ATTACK_ONLY = [
    4, 20, 24, 29, 36, 58, 61, 63, 67, 77, 88, 91, 102, 133, 138,
    145, 154, 162, 164, 210, 270, 311,
]
EXPECTED_CS_NONCOMBAT = [43, 49, 50, 105, 125, 128, 185, 199, 226, 241, 258, 344]
EXPECTED_EVWORD = [
    1, 9, 79, 123, 157, 168, 196, 204, 223, 246, 261, 274, 313, 324,
    332, 343, 347,
]
EXPECTED_EVWORD_COMBAT = [157, 324, 347]
EXPECTED_EVDEFER_TODO = [9, 204, 274, 332, 343]
EXPECTED_IMMUNE_TODO = [100, 121, 256]
EXPECTED_IMMUNE_MB = [100]
EXPECTED_MEAL_TODO = [55, 97, 184, 216, 299, 308, 347]
EXPECTED_GH = [120, 145, 210, 228, 278, 290, 294, 302]
EXPECTED_MEALWORD = [
    1, 4, 10, 30, 38, 55, 62, 77, 97, 107, 114, 135, 148, 154, 184,
    216, 237, 251, 254, 291, 297, 299, 308, 314, 338, 339, 347,
]
EXPECTED_MEAL_LOSE_DIGITS = {55: 3, 184: 2}
EXPECTED_TEMP_TODO = [
    2, 23, 28, 51, 70, 83, 100, 101, 116, 121, 131, 161, 174, 207,
    222, 230, 242, 256, 268, 296, 304, 307, 319, 328, 347,
]
EXPECTED_TEMP_ADD_DIGIT = {
    28: 6, 83: 3, 100: 4, 121: 3, 161: 3, 174: 6, 207: 6, 256: 3,
    296: 3, 304: 6, 328: 3, 347: 2,
}
EXPECTED_TEMP_DEDUCT_DIGIT = {23: 4, 242: 4, 268: 4, 307: 4}
EXPECTED_TEMP_VERB_ONLY = [2, 51, 70, 101, 116, 131, 222, 230, 319]
EXPECTED_KAI_NAMES = {
    "spawnsmite": [2, 51, 100, 230, 319],
    "alema": [],
    "magnara": [],
    "sunstrike": [],
    "kaistar": [],
    "valiance": [2, 51, 100, 230, 319],
    "ulnarias": [],
    "raumas": [],
    "illuminatus": [],
    "firefall": [],
}
EXPECTED_KAIWEAPON_WORD = [
    2, 48, 51, 53, 54, 56, 66, 70, 80, 83, 86, 100, 101, 109, 116,
    131, 138, 150, 157, 158, 161, 173, 195, 204, 210, 219, 222, 230,
    235, 257, 262, 263, 265, 267, 270, 271, 276, 293, 296, 312, 319,
    324, 328, 331, 332, 340, 344,
]
EXPECTED_KAIWEAPON_IN_COMBAT = [
    2, 48, 51, 54, 66, 70, 83, 100, 101, 109, 116, 131, 150, 157,
    158, 161, 195, 222, 230, 257, 262, 265, 296, 319, 324, 328,
]
EXPECTED_COMPANION_WORD = [
    3, 31, 34, 42, 49, 53, 68, 70, 86, 102, 111, 116, 133, 134, 137,
    157, 165, 181, 203, 216, 222, 223, 224, 234, 236, 252, 256, 267,
    277, 287, 308, 313, 317, 324, 330, 331, 349,
]
EXPECTED_COMPANION_IN_COMBAT = [70, 116, 157, 222, 256, 324]
EXPECTED_COMPANION_IN_TEMP = [70, 116, 222, 256]
EXPECTED_PSYCHIC = [
    2, 22, 29, 51, 61, 67, 70, 101, 102, 116, 121, 138, 145, 164,
    222, 230, 233, 256, 269, 305, 319, 324, 348,
]
EXPECTED_PSYCHIC_IN_COMBAT = [2, 51, 70, 101, 116, 121, 222, 230, 256, 319, 324]
EXPECTED_MINDBLAST = [43, 100, 105, 164, 185, 199]
EXPECTED_MINDBLAST_IN_COMBAT = [100]
EXPECTED_PSI_SURGE = [43, 105, 116, 185, 199]
EXPECTED_PSI_SURGE_IN_COMBAT = [116]
EXPECTED_PSI_SCREEN = [29, 46, 230, 348]
EXPECTED_PSI_SCREEN_IN_COMBAT = [230]
EXPECTED_SIGNAL_COMBAT = 136
EXPECTED_MECH = [86, 134, 179, 223, 236, 240, 260, 287, 305, 322, 337, 340]
EXPECTED_MECH_NODIGIT = [179, 223, 240, 305, 322, 337]

MEALWORD_RE = re.compile(
    r"\bmeal|\beat\b|\bate\b|\beating\b|\beaten\b|\beats\b")
# Draft detect_flags meal-rule replica patterns (tools/draft.py).
DRAFT_MEAL_WORD_RE = re.compile(r"\bmeals?\b", re.I)
DRAFT_MEAL_MUST_RE = re.compile(r"\bmust\s+(eat|stop to eat)\b", re.I)
DRAFT_EAT_WORD_RE = re.compile(r"\beat\b", re.I)
DRAFT_LOSE_N_RE = re.compile(
    r"\b(lose|loses|lost|deduct)\b[^\d]{0,24}(\d+)\s+endurance\b", re.I)


def _source_dir(errors):
    """Resolve B29 source XHTML dir via book.json (ingest method)."""
    try:
        cfg = json.loads(read_text(str(BOOK29 / "book.json")))
        materials = Path(os.environ.get("LONEWOLF_MATERIALS")
                         or BOOK29.parent / "Materials")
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
    edges, whole_edges = [], []
    rnt_pick, rnt_random = set(), set()
    numbered_main, numbered_any = set(), set()
    rnt_in_list = set()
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
            lis = re.findall(r"<li[^>]*>(.*?)</li>", mt, re.S | re.I)
            if any(re.search(r"random\.htm", li, re.I) for li in lis):
                rnt_in_list.add(sid)
        if re.search(r"numbered\.htm", mt, re.I):
            numbered_main.add(sid)
        if re.search(r"numbered\.htm",
                     read_text(str(src / f"sect{sid}.htm")), re.I):
            numbered_any.add(sid)
        targets = [int(x) for x in re.findall(
            r'href="[^"]*sect(\d+)\.htm', mt, re.I)]
        edges.extend((sid, t) for t in targets)
        adj[sid].extend(targets)
        whole = read_text(str(src / f"sect{sid}.htm"))
        whole_edges.extend((sid, int(x)) for x in re.findall(
            r'href="[^"]*sect(\d+)\.htm', whole, re.I))
    if sorted(rnt_pick) != EXPECTED_RNT:
        errors.append(f"source RNT pick-a-number mismatch: "
                      f"got {sorted(rnt_pick)} want {EXPECTED_RNT}")
    if sorted(rnt_random) != EXPECTED_RNT:
        errors.append(f"source RNT random.htm-link mismatch: "
                      f"got {sorted(rnt_random)} want {EXPECTED_RNT}")
    if sorted(rnt_in_list) != EXPECTED_RNT_MISSING_DRAFT:
        errors.append(f"RNT-in-list sects mismatch: "
                      f"got {sorted(rnt_in_list)} "
                      f"want {EXPECTED_RNT_MISSING_DRAFT}")
    if sorted(numbered_main) != [62, 291, 314]:
        errors.append(f"numbered.htm maintext sects mismatch: "
                      f"got {sorted(numbered_main)} want [62, 291, 314]")
    if sorted(numbered_any) != [62, 291, 314]:
        errors.append(f"numbered.htm whole-file sects mismatch: "
                      f"got {sorted(numbered_any)} want [62, 291, 314]")
    ans_instr = sorted(s for s in plain_nc
                       if "same as your answer" in plain_nc[s].lower())
    if ans_instr != [291]:
        errors.append(f"answer-instruction phrase sects mismatch: "
                      f"got {ans_instr} want [291]")
    if (src / "footnotz.htm").exists():
        errors.append("footnotz.htm present (B29 census: absent, inline only)")
    print(f"p1: source RNT={len(rnt_pick)} numbered={sorted(numbered_main)} "
          f"rnt_in_list={sorted(rnt_in_list)}")

    # Backpack-slot RNT form at sects57/75 (pick-number window flags).
    for sid in (57, 75):
        low = plain_nc[sid].lower()
        i = low.find("pick a number")
        if i < 0:
            i = low.find("random number")
        w = low[max(0, i - 260):i + 340]
        wtoks = re.findall(r"\b\d+\b", w)
        if "backpack" not in w or "1" not in wtoks or "10" not in wtoks:
            errors.append(f"sect{sid}: backpack-slot RNT window flags absent")
    if 57 not in EXPECTED_RNT_OVERLAP or 75 not in EXPECTED_RNT_OVERLAP:
        errors.append("sects57/75 not in locked roll/hand overlap")

    ins = collections.Counter(t for _, t in edges)
    indegree0 = [i for i in range(1, NSECT + 1) if ins.get(i, 0) == 0]
    terminals = [i for i in range(1, NSECT + 1) if not adj.get(i)]
    unresolved = sorted({t for _, t in edges if not 1 <= t <= NSECT})
    selfloops = [(s, t) for s, t in edges if s == t]
    seen = _bfs(adj, [1])
    unreach = sorted(set(range(1, NSECT + 1)) - seen)
    if len(edges) != EXPECTED_EDGES_MAIN:
        errors.append(f"source maintext edges={len(edges)} "
                      f"want {EXPECTED_EDGES_MAIN}")
    if len(whole_edges) != EXPECTED_EDGES_INGEST:
        errors.append(f"source whole-file edges={len(whole_edges)} "
                      f"want {EXPECTED_EDGES_INGEST}")
    fn_diff = sorted((collections.Counter(whole_edges)
                      - collections.Counter(edges)).elements())
    if fn_diff != EXPECTED_FN_HREF_DIFF:
        errors.append(f"whole-minus-maintext href diff mismatch: "
                      f"got {fn_diff} want {EXPECTED_FN_HREF_DIFF}")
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
    if unreach != EXPECTED_UNREACH_PRE:
        errors.append(f"source BFS unreachable mismatch: got {unreach} "
                      f"want {EXPECTED_UNREACH_PRE}")
    # Post-puzzle source graph (legs added abstractly; chunk stage in
    # _check_draft asserts the emitted form).
    adj_post = collections.defaultdict(list,
                                       {k: list(v) for k, v in adj.items()})
    for a, b in sorted(EXPECTED_PUZZLE_LEGS.items()):
        adj_post[a].append(b)
    seen_post = _bfs(adj_post, [1])
    ins_post = collections.Counter(t for v in adj_post.values() for t in v)
    if sorted(set(range(1, NSECT + 1)) - seen_post) != EXPECTED_UNREACH_POST:
        errors.append("post-puzzle source BFS unreachable mismatch")
    if [i for i in range(1, NSECT + 1)
            if ins_post.get(i, 0) == 0] != EXPECTED_INDEG0_POST:
        errors.append("post-puzzle source indegree-0 mismatch")
    if adj.get(12) != [59] or adj.get(41) != [110, 286]:
        errors.append(f"puzzle destination exits mismatch: "
                      f"12={adj.get(12)} 41={adj.get(41)}")
    print(f"p1: source edges={len(edges)} whole={len(whole_edges)} "
          f"BFS={len(seen)}/{NSECT} indegree0={indegree0} "
          f"terminals={terminals} postBFS={len(seen_post)}/{NSECT}")

    # Inline footnotes: sects, FN digit tokens, hrefs, zero categories.
    fn_sects = []
    for sid in range(1, NSECT + 1):
        fh = _footnote_html(src, sid)
        pl = _strip_tags(fh)
        if not pl:
            continue
        fn_sects.append(sid)
        want_digits = EXPECTED_FN_DIGITS.get(sid)
        got_digits = re.findall(r"\b\d+\b", pl)
        if want_digits is None or got_digits != want_digits:
            errors.append(f"sect{sid} footnote digit tokens mismatch: "
                          f"got {got_digits} want {want_digits}")
        got_hrefs = [int(x) for x in re.findall(
            r'href="[^"]*sect(\d+)\.htm', fh, re.I)]
        if got_hrefs != EXPECTED_FN_HREFS.get(sid):
            errors.append(f"sect{sid} footnote hrefs mismatch: "
                          f"got {got_hrefs} want {EXPECTED_FN_HREFS.get(sid)}")
        low = pl.lower()
        for cat in EXPECTED_FN_ZERO_CATS:
            if low.count(cat) != 0:
                errors.append(f"sect{sid} footnote category ({cat}) "
                              f"count={low.count(cat)} want 0")
    if fn_sects != EXPECTED_FOOTNOTE_SECTS:
        errors.append(f"footnote sects mismatch: got {fn_sects} "
                      f"want {EXPECTED_FOOTNOTE_SECTS}")
    if set(fn_sects) & set(EXPECTED_COMBAT):
        errors.append("footnote sect intersects combat41 (FN handoff?)")
    print(f"p1: source footnotes={fn_sects} digits="
          f"{ {s: EXPECTED_FN_DIGITS[s] for s in fn_sects} } "
          f"combat_fn=0")

    # Fight-without-block audit (p.combat-stripped plain, B27 pattern).
    def _fight_stems(sid):
        pl = plain_nc[sid].lower()
        f = bool(re.search(r"\bfight(s|ing)?\b|\bfought\b", pl)
                 or "still fighting" in pl)
        b = bool(re.search(r"\bbattle\b", pl))
        return f, b
    fight = sorted(s for s in plain_nc
                   if s not in EXPECTED_COMBAT_STATS
                   and any(_fight_stems(s)))
    if fight != EXPECTED_FIGHT:
        errors.append(f"fight-stem census mismatch: got {fight} "
                      f"want {EXPECTED_FIGHT}")
    stem_only = sorted(s for s in EXPECTED_FIGHT
                       if _fight_stems(s) == (True, False))
    battle_only = sorted(s for s in EXPECTED_FIGHT
                         if _fight_stems(s) == (False, True))
    both = sorted(s for s in EXPECTED_FIGHT
                  if _fight_stems(s) == (True, True))
    if stem_only != EXPECTED_FIGHT_STEM_ONLY:
        errors.append(f"fight-stem-only mismatch: got {stem_only}")
    if battle_only != EXPECTED_FIGHT_BATTLE_ONLY:
        errors.append(f"battle-only mismatch: got {battle_only}")
    if both != EXPECTED_FIGHT_BOTH:
        errors.append(f"fight+battle mismatch: got {both}")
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
    if cs_phrase_noncombat != EXPECTED_CS_NONCOMBAT:
        errors.append(f"combat-skill-phrase noncombat mismatch: "
                      f"got {cs_phrase_noncombat} "
                      f"want {EXPECTED_CS_NONCOMBAT}")
    print(f"p1: source fight={len(fight)} stem_only={len(stem_only)} "
          f"battle_only={len(battle_only)} both={len(both)} "
          f"loseEND={len(fight_lose)} battles_plural={len(battles_plural)} "
          f"attack_only={len(attack_only)} cs_noncombat={len(cs_phrase_noncombat)}")

    # Evade word census (p.combat-stripped) + combat subset.
    evword = sorted(
        s for s in plain_nc
        if re.search(r"\bevade|\bflee|\bfled\b", plain_nc[s].lower()))
    if evword != EXPECTED_EVWORD:
        errors.append(f"evade-word census mismatch: got {evword} "
                      f"want {EXPECTED_EVWORD}")
    evword_combat = sorted(set(evword) & set(EXPECTED_COMBAT))
    if evword_combat != EXPECTED_EVWORD_COMBAT:
        errors.append(f"evade-word in combat41 mismatch: "
                      f"got {evword_combat} want {EXPECTED_EVWORD_COMBAT}")
    immune_to = sorted(s for s in plain
                       if "immune to" in plain[s].lower())
    if immune_to != EXPECTED_IMMUNE_TODO:
        errors.append(f"immune-to source census mismatch: got {immune_to} "
                      f"want {EXPECTED_IMMUNE_TODO}")
    immune_mb = sorted(
        s for s in plain
        if re.search(r"immune to[^.]*mindblast", plain[s].lower()))
    if immune_mb != EXPECTED_IMMUNE_MB:
        errors.append(f"immune-to-mindblast census mismatch: "
                      f"got {immune_mb} want {EXPECTED_IMMUNE_MB}")
    print(f"p1: source evade_word={len(evword)} combat_ev={evword_combat} "
          f"immune_to={immune_to} immune_mb={immune_mb}")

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
    deduct_digit_re = re.compile(
        r"\bdeduct\b[^.]{0,40}?(\d+)[^.]{0,30}?combat skill")
    add_digit = {}
    for sid in EXPECTED_TEMP_TODO:
        am = add_digit_re.search(plain_nc[sid].lower())
        if am:
            add_digit[sid] = int(am.group(1))
    if add_digit != EXPECTED_TEMP_ADD_DIGIT:
        errors.append(f"temp add-digit census mismatch: got {add_digit} "
                      f"want {EXPECTED_TEMP_ADD_DIGIT}")
    deduct_digit = {}
    for sid in EXPECTED_TEMP_TODO:
        dm = deduct_digit_re.search(plain_nc[sid].lower())
        if dm:
            deduct_digit[sid] = int(dm.group(1))
    if deduct_digit != EXPECTED_TEMP_DEDUCT_DIGIT:
        errors.append(f"temp deduct-digit census mismatch: "
                      f"got {deduct_digit} want {EXPECTED_TEMP_DEDUCT_DIGIT}")
    verb_only = sorted(s for s in EXPECTED_TEMP_TODO
                       if s not in add_digit and s not in deduct_digit)
    if verb_only != EXPECTED_TEMP_VERB_ONLY:
        errors.append(f"temp verb-only census mismatch: got {verb_only} "
                      f"want {EXPECTED_TEMP_VERB_ONLY}")
    for label, want in sorted(EXPECTED_KAI_NAMES.items()):
        got = sorted(s for s in plain
                     if re.search(r"\b" + label + r"\b", plain[s].lower()))
        if got != want:
            errors.append(f"named kai {label} census mismatch: "
                          f"got {got} want {want}")
        elif got and not set(got) <= set(EXPECTED_COMBAT):
            errors.append(f"named kai {label} sects outside combat41: {got}")
    kaiweapon = sorted(s for s in plain
                       if "kai weapon" in plain[s].lower())
    if kaiweapon != EXPECTED_KAIWEAPON_WORD:
        errors.append(f"kai-weapon-word census mismatch: "
                      f"got {len(kaiweapon)} sects want "
                      f"{len(EXPECTED_KAIWEAPON_WORD)}")
    if sorted(set(kaiweapon) & set(EXPECTED_COMBAT)) != EXPECTED_KAIWEAPON_IN_COMBAT:
        errors.append("kai-weapon-word in-combat41 mismatch")
    companion = sorted(s for s in plain
                       if "companion" in plain[s].lower())
    if companion != EXPECTED_COMPANION_WORD:
        errors.append(f"companion-word census mismatch: "
                      f"got {companion} want {EXPECTED_COMPANION_WORD}")
    if sorted(set(companion) & set(EXPECTED_COMBAT)) != EXPECTED_COMPANION_IN_COMBAT:
        errors.append("companion-word in-combat41 mismatch")
    if sorted(set(companion) & set(EXPECTED_TEMP_TODO)) != EXPECTED_COMPANION_IN_TEMP:
        errors.append("companion-word in-temp-mods mismatch")
    for term, want, want_in in (
            ("psychic", EXPECTED_PSYCHIC, EXPECTED_PSYCHIC_IN_COMBAT),
            ("mindblast", EXPECTED_MINDBLAST, EXPECTED_MINDBLAST_IN_COMBAT),
            ("psi-surge", EXPECTED_PSI_SURGE, EXPECTED_PSI_SURGE_IN_COMBAT),
            ("psi-screen", EXPECTED_PSI_SCREEN, EXPECTED_PSI_SCREEN_IN_COMBAT)):
        got = sorted(s for s in plain if term in plain[s].lower())
        if got != want:
            errors.append(f"{term} census mismatch: got {got} want {want}")
        if sorted(set(got) & set(EXPECTED_COMBAT)) != want_in:
            errors.append(f"{term} in-combat41 mismatch: "
                          f"got {sorted(set(got) & set(EXPECTED_COMBAT))} "
                          f"want {want_in}")
    print(f"p1: source temp={len(temp_src)} add_digit={sorted(add_digit)} "
          f"deduct_digit={sorted(deduct_digit)} verb_only={verb_only} "
          f"kaiweapon={len(kaiweapon)} companion={len(companion)} "
          f"psychic_combat={len(EXPECTED_PSYCHIC_IN_COMBAT)}")

    # Meal source flags: GH/mealword censuses + draft-rule replica.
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
    if sorted(set(gh) & set(mealword)) != []:
        errors.append(f"forced-meal GH/mealword intersection mismatch: "
                      f"got {sorted(set(gh) & set(mealword))} want []")
    meal_replica = []
    meal_lose_digits = {}
    for sid in range(1, NSECT + 1):
        mt = _maintext_html(src, sid)
        paras = []
        for m in re.finditer(r'<p([^>]*)>(.*?)</p>', mt, re.S | re.I):
            cls = m.group(1)
            if any(k in cls for k in ("combat", "choice", "deadend")):
                continue
            paras.append(_strip_tags(m.group(2)))
        for lm in re.finditer(r"<ul[^>]*>(.*?)</ul>", mt, re.S | re.I):
            items = [_strip_tags(x) for x in re.findall(
                r"<li[^>]*>(.*?)</li>", lm.group(1), re.S | re.I)]
            if items:
                paras.append(", ".join(items))
        for t in paras:
            if DRAFT_MEAL_WORD_RE.search(t) and (
                    DRAFT_MEAL_MUST_RE.search(t)
                    or DRAFT_LOSE_N_RE.search(t)
                    or DRAFT_EAT_WORD_RE.search(t)):
                meal_replica.append(sid)
                lm_digits = [int(m.group(2))
                             for m in DRAFT_LOSE_N_RE.finditer(t)]
                if lm_digits:
                    meal_lose_digits[sid] = lm_digits[0]
                break
    if meal_replica != EXPECTED_MEAL_TODO:
        errors.append(f"meal draft-rule replica mismatch: "
                      f"got {meal_replica} want {EXPECTED_MEAL_TODO}")
    if meal_lose_digits != EXPECTED_MEAL_LOSE_DIGITS:
        errors.append(f"meal lose-digit subset mismatch: "
                      f"got {meal_lose_digits} "
                      f"want {EXPECTED_MEAL_LOSE_DIGITS}")
    hunt_in_meal_sects = sorted(
        s for s in EXPECTED_MEAL_TODO
        if "huntmastery" in read_text(str(src / f"sect{s}.htm")).lower())
    if hunt_in_meal_sects != []:
        errors.append(f"huntmastery word present in meal sects: "
                      f"{hunt_in_meal_sects} want []")
    print(f"p1: source meals replica={meal_replica} gh={len(gh)} "
          f"mealword={len(mealword)} intersect=0")

    # Ingest signals + link graph cross-check (files required).
    sig_path = BOOK29 / "ingest_output" / "signals.tsv"
    link_path = BOOK29 / "ingest_output" / "link_graph.tsv"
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
            errors.append("ingest rnt signal != source RNT26")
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
        if len(ing_edges) != EXPECTED_EDGES_INGEST:
            errors.append(f"ingest link_graph rows={len(ing_edges)} "
                          f"want {EXPECTED_EDGES_INGEST}")
        if collections.Counter(ing_edges) != collections.Counter(whole_edges):
            errors.append(f"ingest link_graph mismatch vs whole-file hrefs: "
                          f"rows={len(ing_edges)}")
        print(f"p1: ingest link_graph rows={len(ing_edges)} "
              f"== whole-file hrefs (maintext + FN41->291)")
    return dict(adj)


def _load_qa(errors):
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "b29_qa_config_p1", BOOK29 / "qa_config.py")
    if spec is None or spec.loader is None:
        errors.append("qa_config.py load failed")
        return {}
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "QA", {}) or {}


def _stage_list(got, fresh, label, errors):
    """Dual-stage tolerant TODO-list assert (B27/B28 pattern)."""
    if got not in (fresh, []):
        errors.append(f"{label} mismatch: got {got} want {fresh} or []")


def _check_draft(errors, qa, source_adj):
    """Draft-chunk census (dual-stage tolerant; puzzle patches in)."""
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
        # Fresh stage: every plain call exact; tails (cs,end,0,0,immune)
        # with immune=1 at sect100 only.
        if combat_stats != EXPECTED_COMBAT_STATS:
            errors.append("draft combat stats (fresh) != source census")
        want_tails = {}
        for s, (cs_e, en_e) in EXPECTED_COMBAT_STATS.items():
            want_tails[s] = [(cs_e, en_e, 0, 0, 1 if s == 100 else 0)]
        if combat_tails != want_tails:
            bad_tails = sorted(s for s in EXPECTED_COMBAT
                               if combat_tails.get(s) != want_tails[s])
            errors.append(f"draft combat tails mismatch sects: {bad_tails}")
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
                      f"post-P2 roll|trap=RNT26/hand[]): got roll={roll} "
                      f"hand={hand} trap={trap}")
    if _fresh:
        if sorted(set(roll) & set(hand)) != EXPECTED_RNT_OVERLAP:
            errors.append(f"draft RNT fresh overlap mismatch: "
                          f"got {sorted(set(roll) & set(hand))} "
                          f"want {EXPECTED_RNT_OVERLAP}")
        _union = sorted(set(roll) | set(hand))
        if sorted(set(EXPECTED_RNT) - set(_union)) != EXPECTED_RNT_MISSING_DRAFT:
            errors.append(f"draft RNT fresh missing-set mismatch: "
                          f"got {sorted(set(EXPECTED_RNT) - set(_union))} "
                          f"want {EXPECTED_RNT_MISSING_DRAFT}")
    print(f"p1: draft RNT roll={len(roll)} hand={len(hand)} "
          f"trap={len(trap)}")

    # Graph over chunk sect diverts (comments stripped), dual-stage:
    # fresh (544, puzzle legs absent) OR patched/post (544+3 legs).
    adj, total_divs = collections.defaultdict(list), 0
    for sid in sorted(knots):
        for ln in knots[sid].splitlines():
            tgts = [int(x) for x in re.findall(
                r"->\s*sect(\d+)", strip_ink_comment(ln))]
            total_divs += len(tgts)
            adj[sid].extend(tgts)
    ins = collections.Counter(t for v in adj.values() for t in v)
    indegree0 = [i for i in range(1, NSECT + 1) if ins.get(i, 0) == 0]
    seen = _bfs(adj, [1])
    unreach = sorted(set(range(1, NSECT + 1)) - seen)
    terminals = sorted(s for s in knots if not adj[s])
    if terminals != EXPECTED_TERMINALS:
        errors.append(f"draft terminals mismatch: got {terminals} "
                      f"want {EXPECTED_TERMINALS}")
    if "-> END" not in knots[350]:
        errors.append("draft sect350: terminal routing form != -> END")
    # Sect253 dual-stage (P6 amendment, p6-p1dual): fresh/pre-P5
    # draft form is -> END; post-P5 routing correction form is
    # -> game_over (decisions p5-danger). Exactly one form must
    # hold (fail-loud on neither/both) so this pass stays green
    # standalone at every stage.
    _f253_end = "-> END" in knots[253]
    _f253_over = "-> game_over" in knots[253]
    if _f253_end == _f253_over:
        errors.append("draft sect253: terminal routing form want "
                      "exactly one of -> END (fresh) / -> game_over "
                      "(post-P5)")
    _legs_present = all(
        EXPECTED_PUZZLE_LEGS[s] in adj.get(s, [])
        for s in EXPECTED_PUZZLE_LEGS)
    _legs_absent = all(
        EXPECTED_PUZZLE_LEGS[s] not in adj.get(s, [])
        for s in EXPECTED_PUZZLE_LEGS)
    if _legs_present and not _legs_absent:
        # Patched stage (P1 result; also the post-P2 tolerant shape).
        if total_divs < EXPECTED_DRAFT_DIVERTS_POST:
            errors.append(f"draft sect diverts={total_divs} want >="
                          f"{EXPECTED_DRAFT_DIVERTS_POST} (puzzle legs in)")
        if indegree0 != EXPECTED_INDEG0_POST:
            errors.append(f"draft indegree-0 (patched) mismatch: "
                          f"got {indegree0} want {EXPECTED_INDEG0_POST}")
        if unreach != EXPECTED_UNREACH_POST:
            errors.append(f"draft BFS unreachable (patched) mismatch: "
                          f"got {unreach} want {EXPECTED_UNREACH_POST}")
        for sid, ans in sorted(EXPECTED_PUZZLE_LEGS.items()):
            for want_tgt in (ans, EXPECTED_PUZZLE_WRONG[sid]):
                if want_tgt not in adj.get(sid, []):
                    errors.append(f"draft sect{sid} puzzle targets "
                                  f"missing {want_tgt}: "
                                  f"got {sorted(adj.get(sid, []))}")
            if MARKER not in knots[sid]:
                errors.append(f"draft sect{sid}: no P1 marker (patch?)")
        if source_adj is not None:
            bad_sets = sorted(
                s for s in range(1, NSECT + 1)
                if set(adj.get(s, []))
                != set(source_adj.get(s, []))
                | ({EXPECTED_PUZZLE_LEGS[s]}
                   if s in EXPECTED_PUZZLE_LEGS else set()))
            if bad_sets:
                errors.append(f"draft per-sect target-set (patched) "
                              f"mismatch sects: {bad_sets}")
    elif _legs_absent:
        # Fresh stage.
        if total_divs != EXPECTED_DRAFT_DIVERTS_FRESH:
            errors.append(f"draft sect diverts={total_divs} want "
                          f"{EXPECTED_DRAFT_DIVERTS_FRESH} (fresh)")
        if indegree0 != EXPECTED_INDEG0_PRE:
            errors.append(f"draft indegree-0 (fresh) mismatch: "
                          f"got {indegree0} want {EXPECTED_INDEG0_PRE}")
        if unreach != EXPECTED_UNREACH_PRE:
            errors.append(f"draft BFS unreachable (fresh) mismatch: "
                          f"got {unreach} want {EXPECTED_UNREACH_PRE}")
        if source_adj is not None:
            bad_multi = sorted(
                s for s in range(1, NSECT + 1)
                if collections.Counter(adj.get(s, []))
                != collections.Counter(source_adj.get(s, [])))
            if bad_multi:
                errors.append(f"draft per-sect divert multiset (fresh) "
                              f"mismatch sects: {bad_multi}")
    else:
        errors.append("draft puzzle legs partially present (stage mix)")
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
    _stage_list(_todo_sects("immunity"), EXPECTED_IMMUNE_TODO,
                "draft immunity TODO", errors)
    _stage_list(_todo_sects("evade-deferred"), EXPECTED_EVDEFER_TODO,
                "draft evade-deferred TODO", errors)

    # Mech detectors (qa_full mirror, dual-stage; expects fresh x12/x6
    # or post-coding []/[] -- qa allows stay [] either way, see header).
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
    if flagged not in (EXPECTED_MECH, []):
        errors.append(f"draft mech_untodoed flags mismatch: "
                      f"got {flagged} want {EXPECTED_MECH} or []")
    if flagged_nodigit not in (EXPECTED_MECH_NODIGIT, []):
        errors.append(f"draft mech_nodigit flags mismatch: "
                      f"got {flagged_nodigit} want {EXPECTED_MECH_NODIGIT} or []")
    print(f"p1: draft mech flags untodoed={flagged} "
          f"nodigit_restore={flagged_nodigit}")

    # Phase-stable qa_config locks, cross-checked only when set.
    if qa.get("expected_combat_knots") is not None \
            and qa["expected_combat_knots"] != len(EXPECTED_COMBAT):
        errors.append(f"qa_config expected_combat_knots != "
                      f"{len(EXPECTED_COMBAT)}")
    if qa.get("expected_combat_blocks") is not None \
            and qa["expected_combat_blocks"] != len(EXPECTED_COMBAT):
        errors.append(f"qa_config expected_combat_blocks != {len(EXPECTED_COMBAT)}")
    if qa.get("expected_combat_list") is not None \
            and list(qa["expected_combat_list"]) != EXPECTED_COMBAT:
        errors.append("qa_config expected_combat_list mismatch")
    if qa.get("expected_rnt_knots") is not None \
            and qa["expected_rnt_knots"] not in (len(EXPECTED_RNT), 25, 44):  # R4 coded44 dual-stage
        errors.append(f"qa_config expected_rnt_knots != {len(EXPECTED_RNT)}")
    if qa.get("expected_rnt_list") is not None \
            and list(qa["expected_rnt_list"]) not in (
                EXPECTED_RNT, [s for s in EXPECTED_RNT if s != 100],
                [18, 20, 28, 29, 37, 38, 42, 46, 57, 75, 81, 86, 88, 91, 100,
                 117, 120, 134, 136, 145, 150, 151, 159, 169, 174, 185, 189,
                 200, 207, 210, 211, 228, 234, 235, 236, 260, 275, 287, 290,
                 304, 323, 333, 339, 340]):  # R4 coded44 form
        errors.append("qa_config expected_rnt_list mismatch")
    if qa.get("orphan_allow") is not None \
            and list(qa["orphan_allow"]) != EXPECTED_UNREACH_POST:
        errors.append(f"qa_config orphan_allow mismatch: "
                      f"got {qa.get('orphan_allow')} "
                      f"want {EXPECTED_UNREACH_POST}")


def main():
    errors = []
    src = _source_dir(errors)
    adj = None
    if src is not None:
        adj = _check_source(src, errors)
    qa = _load_qa(errors)
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 29 first")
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
