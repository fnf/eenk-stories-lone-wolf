#!/usr/bin/env python3
"""P6 final audit + QA-GATE locks for Book 20 (audit-only, idempotent).

Re-derived for B20 (Dec 10; see decisions.log p6-*/qa-*/r1-*/r2-*/r3-*).
Pattern follows book19/tools/enrich_p6.py (B19 P6 + QA-GATE + R1-R3
final form), with every sect number/stat/cond re-censused from the
post-P5 generated chunks. PATCHES is empty: B20 reached TODO=0 at P5,
so P6 codes nothing in the chunks -- it FAILS LOUD (exit 1) on any
invariant break instead, including the QA-GATE/R1/R2 locks that
supersede the P6-stage dispositions:

- Structure: 350 knots / 568 sect diverts (568 distinct) / orphans
  raw [1]; no-edge terminals 20 (incl victory350; sect297 is the
  ingest terminal carrying the gated Answer57 edge) / puzzle edges
  239->10, 297->57, 338->57 present; P2 readability splits x11.
- TODO total 0 (held from P5). Healing(0)=324 / healing(1)=26
  disjoint; Curing tick WIRED x324 at R1 (supersedes P3 dormancy,
  B17/B18/B19 R1 precedent; no healing(0) fought knot in B20).
- Combat26 exact tuples: plain13 / combat_temp11 / threshold2
  (sects64/185, evade-after-3 sect64 only, threshold-stop 20);
  psychic families A x11 / C(ray-only) x3 / B(all) x4 setters
  before each combat call; markers (sect121 double, sects212/318
  psychic-double, sect282 ignore-2, sect76 Sun-Lord-conditional).
- RNT44: roll-presence == expected list; band conds/divs exact;
  loud shapes fragment-locked (sects15/83 pick-loss pre-choice
  mix-skip; sects48/281/303 Platinum pickx2 loop-skip; sect229
  odd/even; sect144 0-4/5-9; sects129/151 item/gold drains).
  Enrollment rationale manually enumerated in code comments.
- END digit-loss dict exact (51 occ / 51 sids) + variable losses
  sects15/83/144/229; restores (sect48 Deliverance actual-delta,
  Platinum capped sects48/281/303, sect315 potion);
  forced meals x5; LIVE Gold pays 103:2/195:1/257:1/143:1/309:2.
- Danger25 + notice239 exact (P4 locks, ungated legs verified);
  gated134 exact vs enrich_p5 LEGS+PRE_GATED (86+48; R4 portal gold
  gates sects143/257), gated->pure death 0, fully-gated knots
  {21,59,186,261} exact (P5 incl-game_over counting).
- Bow: BOW1 legs x3, sect283 bow2 leg, b20_use_arrow sects
  51/222/271/317/336 + sect244 direct erase + sect291 erase-all
  (R6) + sect260 quiver grant on Arrows take (R6), GWM-Bow +5 RNT
  mods sects51/271. Laumspur tunnels x2 (plain+temp win exits ONLY --
  threshold/ray exits deliberately untunnelled per parent ruling,
  B19 duel-omission precedent; locked here so any change is loud).
- Loud census exact (bold Took10/9, Left14/7, Leave8/8, Fired6/5,
  Starved5/5, Restored5/4, Lost59/57).
- WIZ/Veteran/Sun Prince final audit: any-11-of-12 / any-9 GWM
  quotas, CS32-41 / END44-53, New 4/2, kit 4-of-10 Quarterstaff+
  Broadsword, NO Platinum wizard setter (in-book-only ruling),
  pack_cap=10 x2, retained all-10, arrows=6 grants x2, rank
  helpers Guardian>=5..SunPrince>=11, VAR census exact, full
  reset coverage (incl ray_only/kai_ray_used/immunity flags in
  b20_clear_combat_flags + b20_wiz_reset), Kai-ray guard x3
  clones (-15 foe / -4 self / END>10 / kai_immune fence),
  Sommerswerd +4 and Skarn-Ska +5 blocks in b20_effective_cs with
  guards, barred/twohand setters 0.
- Media47: 20 large ill + 27 small INSERT placements = 47 IMAGE
  lines / 32 distinct PNGs present nonempty + cover 480x800;
  qurtstff.png FINAL disposition: frontmatter-only, UNPACKED
  (0 IMAGE warrant, no file in build/full -- parent ruling).
- Labels: every choice label <=85 chars, 0 digit-leak labels,
  R1 generic complements renamed (old generic strings absent).
- qa_config FINAL locks (QA-GATE): expects 26/26/44 + lists,
  orphan [], danger/notice, mech allows [], readability focus,
  rnt_mix_skip [15,83], rnt_unit_loop_skip [48,229,281,303],
  rnt_bespoke_skip [], directed_test "b20_gm" (directed_b20 in
  shared tools/qa/qa_fuzz.py), MC enabled with mc_expect exact
  (blocks26/knots26/evAllow1/temp11/double1/thresh2) +
  mc_allow_midlow ALLOW26 exact + timeouts True / sword True /
  dbl_rules_cond True / all other check flags False held, helm
  0/0 (see decisions.log qa-mc-*).

Idempotent: PATCHES empty; standalone rerun patched=[] skipped=[]
with all audits stable.
"""
import importlib.util
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths, strip_ink_comment
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK20 = HERE.parent
FULL = BOOK20 / "build" / "full"
CHUNKS = book_paths(BOOK20).chunks
RULES = BOOK20 / "rules.ink"

MARKER = "// P6:"

PATCHES = {}

TERMINALS21 = [13, 25, 55, 56, 96, 126, 128, 136, 171, 172, 189, 209,
               231, 241, 262, 289, 297, 325, 338, 346, 350]
NOEDGE_TERMS = [13, 25, 55, 56, 96, 126, 128, 136, 171, 172, 189, 209,
                231, 241, 262, 289, 325, 346, 350]
DANGER = {5: [171, 56], 15: [96, 289], 28: 128, 39: [96, 289],
          44: [96, 289], 70: 209, 71: [171, 56], 77: 209,
          83: [96, 289], 105: [13, 126], 153: [96, 289], 249: 128,
          276: 325, 319: [96, 289], 328: [96, 289]}
PUZZLE_EXTRA = {(239, 10), (297, 57), (338, 57)}

COMBAT_TUPLES = {
    24: ("combat_temp", "Haemodyls", 49, 45, 0, 0),
    30: ("combat_temp", "Avagnids", 48, 40, 0, 0),
    32: ("combat", "Chaos-mutants", 45, 37, 0, 0),
    46: ("combat_temp", "Haemodyls", 49, 42, 0, 0),
    64: ("combat_threshold", "Huan\u2019zhor the Dragonlord", 56, 60, 1, 3),
    69: ("combat", "Nemagog swarm", 40, 32, 0, 0),
    74: ("combat", "Ghazoul", 50, 38, 0, 0),
    92: ("combat", "Nemagog swarm", 36, 30, 0, 0),
    93: ("combat", "Lavas sentry", 45, 45, 0, 0),
    94: ("combat_temp", "Avagnids", 50, 40, 0, 0),
    121: ("combat", "Kekataag the Avenger", 60, 58, 0, 0),
    147: ("combat", "Zantaz", 52, 50, 0, 0),
    185: ("combat_threshold", "Huan\u2019zhor the Dragonlord", 56, 60, 0, 0),
    193: ("combat_temp", "Haemodyls", 47, 47, 0, 0),
    197: ("combat_temp", "Avagnids", 48, 40, 0, 0),
    211: ("combat_temp", "Kekataag the Avenger", 60, 58, 0, 0),
    212: ("combat", "Muntaag swarm", 47, 40, 0, 0),
    226: ("combat_temp", "Haemodyls", 49, 47, 0, 0),
    234: ("combat", "Ghazoul", 50, 40, 0, 0),
    254: ("combat", "Zantaz", 52, 52, 0, 0),
    282: ("combat", "Kekataag the Avenger", 60, 58, 0, 0),
    299: ("combat_temp", "Haemodyls", 47, 47, 0, 0),
    304: ("combat_temp", "Haemodyls", 49, 47, 0, 0),
    310: ("combat", "Zantaz", 50, 46, 0, 0),
    318: ("combat", "Muntaag swarm", 47, 40, 0, 0),
    345: ("combat_temp", "Haemodyls", 49, 47, 0, 0),
}
PSI_A = [24, 46, 64, 74, 185, 193, 226, 234, 299, 304, 345]
PSI_C = [30, 94, 197]
PSI_B = [32, 147, 254, 310]

RNT_ALL = [6, 9, 15, 17, 37, 42, 43, 48, 51, 57, 62, 66, 83, 129, 130,
           133, 144, 149, 151, 161, 162, 166, 173, 178, 181, 184, 205,
           208, 229, 240, 247, 250, 264, 271, 273, 281, 300, 303, 306,
           308, 317, 324, 333, 335]
# Banded sects: (roll conds in order, divs in order) -- re-derived R1
# vs source band sentences + Turn-to targets (decisions r1-numeric).
RNT_BANDS = {
    6: ([("<=", "3")], [346, 12]), 9: ([("<=", "4")], [241, 196]),
    17: ([("<=", "5")], [93, 235]), 37: ([("<=", "3")], [262, 338]),
    42: ([("<=", "4")], [148, 14]), 43: ([("<=", "4")], [312, 277]),
    51: ([("<=", "7")], [175, 203]), 57: ([("<=", "3")], [189, 116]),
    62: ([("<=", "2")], [45, 114]), 66: ([("<=", "6")], [25, 95]),
    130: ([("<=", "4")], [15, 328]), 133: ([("<=", "2")], [262, 338]),
    149: ([("<=", "3")], [284, 31]), 161: ([("<=", "4")], [136, 340]),
    162: ([("<=", "4")], [94, 120]), 166: ([("<=", "3")], [231, 217]),
    173: ([("<=", "5")], [83, 39]), 178: ([("<=", "5")], [323, 191]),
    181: ([("<=", "2"), ("<=", "7")], [342, 117, 221]),
    184: ([("<=", "4")], [206, 154]), 205: ([("<=", "2")], [305, 102]),
    208: ([("<=", "6")], [169, 87]), 240: ([("<=", "4")], [94, 120]),
    247: ([("<=", "6")], [167, 236]), 250: ([("<=", "4")], [77, 327]),
    264: ([("<=", "6")], [25, 95]), 271: ([("<=", "7")], [291, 222]),
    273: ([("<=", "4")], [58, 153]), 300: ([("<=", "4"), ("<=", "7")], [233, 110, 322]),
    306: ([("<=", "5")], [83, 39]), 308: ([("<=", "4")], [93, 235]),
    317: ([("<=", "6")], [25, 95]), 324: ([("<=", "3")], [168, 81]),
    333: ([("<=", "3")], [55, 2]), 335: ([("<=", "2"), ("<=", "7")], [292, 34, 152]),
}
RNT_LOUD_PRECHOICE = [15, 48, 83, 229, 281, 303]
RNT_LOUD_SINGLE = [129, 144, 151]

END_LOSSES = {4: [3], 8: [5], 24: [3], 34: [2], 35: [2], 49: [2], 73: [1],
              76: [2], 82: [1], 99: [2], 100: [2], 103: [6], 106: [4],
              110: [3], 117: [4], 118: [8], 131: [2], 138: [4], 154: [1],
              164: [4], 165: [3], 167: [4], 168: [3], 169: [2], 181: [2],
              187: [6], 199: [2], 206: [3], 210: [1], 212: [2], 214: [4],
              219: [3], 221: [2], 230: [3], 233: [5], 236: [2], 244: [4],
              245: [2], 246: [1], 253: [1], 274: [5], 277: [2], 288: [8],
              292: [5], 298: [1], 304: [1], 309: [6], 312: [4], 313: [4],
              332: [4], 342: [10]}
VAR_LOSS_SECTS = [15, 83, 144, 229]
MEAL_FORCED = [88, 95, 158, 196, 204]
GOLD_PAYS = {103: "b20_pay_gold(2)", 195: "b20_pay_gold(1)",
             257: "b20_pay_gold(1)", 143: "b20_pay_gold(1)",
             309: "b20_pay_gold(2)"}

LOUD_EXPECT = {r"\*\*Took": (10, 9), r"\*\*Left": (14, 7),
               r"\*\*Leave": (8, 8), r"\*\*Fired": (6, 5),
               r"\*\*Starved": (5, 5), r"\*\*Restored": (5, 4),
               r"\*\*Lost": (59, 57)}


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 20 first (then enrich_p1..p5)")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    sblob = {sid: "\n".join(strip_ink_comment(ln) for ln in k.splitlines())
             for sid, k in tables.items()}
    rules = read_text(RULES) if RULES.exists() else ""
    blob = "\n".join(sblob.values())
    qa = _load_mod("b20_qa_config", BOOK20 / "qa_config.py")
    qacfg = qa.QA
    counts = todo_counts(FULL, CHUNKS)

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    DIVERT_RE = re.compile(r"->\s*sect(\d+)")

    def divs_of(sid):
        return [int(m.group(1)) for m in DIVERT_RE.finditer(sblob[sid])]

    # --- Structure -------------------------------------------------------
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    pairs = [(s, int(m.group(1))) for s in tables for m in DIVERT_RE.finditer(sblob[s])]
    chk(len(pairs) == 568 and len(set(pairs)) == 568,
        f"diverts occ/distinct {len(pairs)}/{len(set(pairs))} (want 568/568)")
    inbound = {t for _s, t in pairs}
    chk(sorted(set(tables) - inbound) == [1], "orphans raw != [1]")
    noedge = sorted(s for s in tables if not divs_of(s))
    chk(noedge == NOEDGE_TERMS, f"no-edge terminals {noedge} (want {NOEDGE_TERMS})")
    chk(all(t in inbound or t == 350 for t in TERMINALS21),
        "a P1 puzzle/terminal target lost its inbound")
    for s, t in sorted(PUZZLE_EXTRA):
        chk(t in divs_of(s), f"puzzle edge {s}->{t} missing")
    for sid in qacfg["readability_focus"]:
        chk(tables[sid].count("// P2: split long") >= 1,
            f"sect{sid} P2 split marker missing")
    chk(sum(counts.values()) == 0, f"TODO total {dict(counts)} (want 0)")

    # --- Combat26 + psychic families --------------------------------------
    chk(sorted(COMBAT_TUPLES) == qacfg["expected_combat_list"], "combat tuple census drift vs qa_config")
    kinds = {}
    for sid, (kind, name, cs, en, allow, evr) in sorted(COMBAT_TUPLES.items()):
        kinds[kind] = kinds.get(kind, 0) + 1
        pat = r'->\s*%s\("%s",\s*%d,\s*%d,\s*%d,\s*%d' % (kind, re.escape(name), cs, en, allow, evr)
        chk(re.search(pat, sblob[sid]) is not None, f"sect{sid} combat tuple drift ({kind} {cs}/{en} allow={allow} ev={evr})")
    chk(kinds == {"combat": 13, "combat_temp": 11, "combat_threshold": 2},
        f"combat kind mix {kinds} (want plain13/temp11/threshold2)")
    # evade: (allow,evade_rounds) == (1,3) only sect64, else (0,0)
    for sid in COMBAT_TUPLES:
        m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+)', sblob[sid])
        want = (1, 3) if sid == 64 else (0, 0)
        chk(m is not None and (int(m.group(1)), int(m.group(2))) == want,
            f"sect{sid} evade tuple drift (want {want})")
    for sid in PSI_A:
        chk(sblob[sid].count("~ b20_psi_immune = 1") == 1, f"sect{sid} psi_immune setter != 1x")
    for sid in PSI_C:
        chk(sblob[sid].count("~ b20_ray_only = 1") == 1, f"sect{sid} ray_only setter != 1x")
    for sid in PSI_B:
        chk(sblob[sid].count("~ b20_kai_immune = 1") == 1, f"sect{sid} kai_immune setter != 1x")
    for sid in PSI_A + PSI_C + PSI_B:
        setter = max(sblob[sid].find("~ b20_psi_immune = 1"),
                     sblob[sid].find("~ b20_ray_only = 1"),
                     sblob[sid].find("~ b20_kai_immune = 1"))
        callm = re.search(r"->\s*combat\w*\(", sblob[sid])
        chk(0 <= setter < (callm.start() if callm else -1), f"sect{sid} immunity setter not before combat call")
    chk("~ double_eloss = 1" in sblob[121], "sect121 undead double setter missing")
    chk("~ b20_psychic_double = 1" in sblob[212] and "~ b20_psychic_double = 1" in sblob[318],
        "sects212/318 psychic-double setters missing")
    chk("~ b20_ignore_rounds = 2" in sblob[282], "sect282 ignore-rounds setter missing")
    chk("b20_is_sun_lord() == 0" in sblob[76] and "lw_end = lw_end - 2" in sblob[76],
        "sect76 Sun-Lord-conditional -2 drift")
    chk("del48_before" in sblob[48] and "lw_end - del48_before" in sblob[48],
        "sect48 Deliverance actual-delta print drift")

    # --- RNT44 -------------------------------------------------------------
    roll_sects = sorted(s for s in tables if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL and roll_sects == qacfg["expected_rnt_list"],
        f"roll_rnt census drift (want RNT44 == expected_rnt_list)")
    for sid, (conds, divs) in sorted(RNT_BANDS.items()):
        got_conds = re.findall(r"roll\d*\s*(<=|>=|>|<|==)\s*(\d+)", sblob[sid])
        chk(got_conds == conds and divs_of(sid) == divs,
            f"sect{sid} RNT band drift conds={got_conds} divs={divs_of(sid)} (want {conds} {divs})")
    # Manual enumeration (enrollment rationale, B19 P6 sect120 pattern):
    # sects15/83: pick 0..9, 0->10, Deliverance -1 floored at 0, loss is
    # the pre-choice END loss; the 3 following legs are secret-name
    # guesses ([96,311,289]), NOT RNT bands -> qa_full/qa_fuzz 3-way
    # partition shape inapplicable (parse-FAIL by shape), enrolled
    # rnt_mix_skip (checked first in both harnesses).
    for sid in (15, 83):
        b = sblob[sid]
        chk(f"~ temp pick{sid} = roll_rnt()" in b and f"{{ pick{sid} == 0:" in b
            and f"~ lw_end = lw_end - loss{sid}" in b
            and "{loss%d > 0:" % sid in b
            and divs_of(sid) == [96, 311, 289],
            f"sect{sid} loud pick-loss shape drift")
        losses = set()
        for raw in range(10):
            v = 10 if raw == 0 else raw
            for dele in (0, 1):
                losses.add(max(0, v - dele))
        chk(losses == set(range(0, 11)), f"sect{sid} manual loss enumeration drift {sorted(losses)}")
    # sects48/281/303: pick (0=10 only sects48/303 per P1), gain =
    # pick+pick capped at lw_end_max, then 2 history choice legs ->
    # loss/restore amount is not the branch, enrolled loop-skip.
    for sid in (48, 281, 303):
        b = sblob[sid]
        chk(f"~ temp pick{sid} = roll_rnt()" in b
            and f"~ temp gain{sid} = pick{sid} + pick{sid}" in b
            and f"~ lw_end = lw_end + gain{sid}" in b
            and divs_of(sid) == [125, 215],
            f"sect{sid} Platinum pickx2 shape drift")
    # sect229 odd/even; sect144 0-4/5-9; sects129/151 drains
    b229 = sblob[229]
    chk("pick229 == 0 or pick229 == 2 or pick229 == 4 or pick229 == 6 or pick229 == 8" in b229
        and "~ loss229 = 5" in b229 and "~ temp loss229 = 3" in b229
        and divs_of(229) == [151, 32], "sect229 odd/even shape drift")
    b144 = sblob[144]
    chk("{ pick144 <= 4:" in b144 and "~ loss144 = 4" in b144
        and "~ temp loss144 = 5" in b144 and divs_of(144) == [86], "sect144 shape drift")
    for sid in (129, 151):
        b = sblob[sid]
        chk(f"{{ pick{sid} <= 4:" in b and "b20_lose_one_pack_item()" in b
            and f"{{ pick{sid} >= 5:" in b and "~ gold = 0" in b
            and divs_of(sid) == [63], f"sect{sid} drain shape drift")

    # --- END losses / restores / meals / gold ------------------------------
    got_losses = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", sblob[sid])]
        if ll:
            got_losses[sid] = ll
    chk(got_losses == END_LOSSES,
        f"digit END-loss dict drift (got {len(got_losses)} sids, want 51 occ/51 sids)")
    for sid in VAR_LOSS_SECTS:
        chk(re.search(r"lw_end\s*=\s*lw_end\s*-\s*(loss|%d)" % sid, sblob[sid]) is not None
            or f"lw_end - loss{sid}" in sblob[sid] or f"lw_end - loss144" in sblob[sid],
            f"sect{sid} variable-loss op drift")
    chk("~ lw_end = lw_end + 20" in sblob[48] and "b20_deliverance_used == 0" in sblob[48],
        "sect48 Deliverance +20 once-guard drift")
    for sid in (48, 281, 303):
        chk("lw_end > lw_end_max" in sblob[sid], f"sect{sid} Platinum restore cap missing")
    chk("~ lw_end = lw_end + 5" in sblob[315], "sect315 potion +5 drift")
    for sid in MEAL_FORCED:
        chk(sblob[sid].count("= b20_require_meal()") == 1, f"sect{sid} forced-meal call != 1x")
        chk("**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" in sblob[sid],
            f"sect{sid} hunted loud print drift")
    for sid, frag in GOLD_PAYS.items():
        chk(f"~ temp paid{sid} = {frag}" in sblob[sid], f"sect{sid} gold pay drift (want {frag})")
    for sid in (41, 109, 129, 151, 214, 265, 332):
        chk(sblob[sid].count("b20_pay_gold") == 0, f"sect{sid} unexpected gold pay (want 0)")
    chk("{ gold > 0:" in sblob[41] or "gold > 0" in sblob[41], "sect41 gold gate drift")
    chk("gold > 0" in sblob[265], "sect265 gold gate drift")

    # --- R4 fixes (independent re-audit) --------------------------------------
    for _sid in (143, 257):
        chk("gold >= 1" in sblob[_sid] and "gold >= 2" in sblob[_sid]
            and "-> game_over" in sblob[_sid],
            f"sect{_sid} R4 portal gold gates drift (want >=1/>=2 + fallback)")
    chk("b20_has_gm(GrandHuntmastery) == 1" in sblob[181],
        "sect181 R4 GrandHuntmastery+1 RNT mod missing")
    chk("b20_is_sun_thane() == 1" in sblob[208],
        "sect208 R4 Sun Thane rank RNT mod missing")
    chk("gc335" in sblob[335] and "gc335 - 6" in sblob[335],
        "sect335 R4 rank-above-SunKnight RNT mod missing")
    chk("Restored {lw_end - pre315h}" in sblob[315]
        and "**Restored 5 ENDURANCE" not in sblob[315]
        and "pre315a < lw_end_max" in sblob[315],
        "sect315 R4 actual-delta potion prints drift")
    chk("Held no Gold Crowns to lose" in sblob[129] and "Held no Gold Crowns to lose" in sblob[151]
        and "{ gold129 > 0:" in sblob[129] and "{ gold151 > 0:" in sblob[151],
        "sects129/151 R4 zero-gold drain print guard drift")
    chk("{ lw_end - del48_before > 0:" in sblob[48],
        "sect48 R4 Deliverance +0 print guard drift")
    chk("pre48 < lw_end" in sblob[48] and "pre281 < lw_end" in sblob[281]
        and "pre303 < lw_end" in sblob[303],
        "sects48/281/303 R4 Platinum restore print guard drift")
    chk("[Use Skarn-Ska.]" in sblob[228] and "[Use it (2).]" not in sblob[228],
        "sect228 R4 Skarn-Ska positive rename missing")
    chk("No Grand Huntmastery as Guardian, Telegnosis as Sun Lord, Kai-alchemy, or decline." in sblob[216],
        "sect216 R4 complement rename missing")
    chk("No edged Weapon (e.g. unarmed, Quarterstaff or Mace)." in sblob[261],
        "sect261 R5 non-edged complement rename missing")

    # --- R5 fixes (label residuals) ------------------------------------------
    chk("[Never visited the icy realm of Ixia in a previous adventure.]" in sblob[63]
        and "[Not.]" not in sblob[63], "sect63 R5 history complement rename missing")
    chk("Do not possess the Sommerswerd or Skarn-Ska, or choose not to use them." in sblob[58]
        and "Neither of these Special Items or choose" not in sblob[58], "sect58 R5 sword-pair complement rename missing")
    chk("Do not possess Magi-magic or Kai-alchemy, or choose not to use them." in sblob[290]
        and "Neither of these Disciplines or choose" not in sblob[290], "sect290 R5 discipline complement rename missing")
    for _sid in (41, 265):
        chk("Do not spend any Gold Crowns, or decline." in sblob[_sid]
            and "[No Gold Crowns.]" not in sblob[_sid], f"sect{_sid} R5 gold complement rename missing")

    # --- R6 fixes (label residuals) ----------------------------------------
    chk("[Never encountered Demoness Shamath in a previous Lone Wolf adventure.]" in sblob[243]
        and "[Never encountered this being before.]" not in sblob[243], "sect243 R6 history complement rename missing")
    chk("[Attempt to find a place to hide.]" in sblob[77]
        and "[Attempt to find a place.]" not in sblob[77], "sect77 R6 truncated label rename missing")

    # --- Danger / notice / gated134 ----------------------------------------
    p5mod = _load_mod("b20_enrich_p5", HERE / "enrich_p5.py")
    exp_cond = {}
    for sid, tgt, cond, _k in p5mod.LEGS:
        exp_cond[(sid, tgt)] = cond
    for sid, tgt, cond in p5mod.PRE_GATED:
        exp_cond[(sid, tgt)] = cond
    chk(len(exp_cond) == 134, f"enrich_p5 gated census {len(exp_cond)} (want 134 = 86+48; R4 +4 portal gold gates sects143/257)")
    CG = re.compile(r"\+\s*\{([^}]*)\}\s*\[([^\]]*)\].*?->\s*sect(\d+)")
    CC = re.compile(r"\+\s*\{([^}]*)\}\s*\[([^\]]*)\]")
    UC = re.compile(r"^\+\s*\[([^\]]*)\].*?->\s*sect(\d+)")
    got_cond, all_choices, labels = {}, {}, []
    for sid, k in tables.items():
        all_choices[sid] = []
        pending = None
        for ln in k.splitlines():
            line = strip_ink_comment(ln)
            m = CG.search(line)
            if m:
                got_cond[(sid, int(m.group(3)))] = m.group(1).strip()
                all_choices[sid].append((m.group(1).strip(), int(m.group(3))))
                labels.append(m.group(2))
                pending = None
                continue
            cm = CC.search(line)
            if cm:
                pending = (cm.group(1), 0, cm.group(2))
                continue
            if pending is not None:
                pending = (pending[0], pending[1] + 1, pending[2])
                dm = DIVERT_RE.search(line)
                if dm and pending[1] <= 3:
                    got_cond[(sid, int(dm.group(1)))] = pending[0].strip()
                    all_choices[sid].append((pending[0].strip(), int(dm.group(1))))
                    labels.append(pending[2])
                    pending = None
                    continue
                if pending[1] > 3:
                    pending = None
                continue
            um = UC.search(line.strip()) if line.strip().startswith("+") else None
            if um:
                all_choices[sid].append((None, int(um.group(2))))
                labels.append(um.group(1))
    chk(got_cond == exp_cond, "generated gated134 cond dict drift vs enrich_p5 LEGS+PRE_GATED")
    chk(all(t not in NOEDGE_TERMS for _s, t in got_cond), "gated leg into a pure-death terminal (want 0)")
    fully_gated = sorted(s for s, ch in all_choices.items()
                         if ch and all(c is not None for c, _t in ch))
    # sects143/257/297/338 also show fully-gated here: their sole
    # sect-choices are gated legs and the ungated fallback diverts to
    # game_over (not a sect choice in this parser) -- P5 exhaustive set
    # {21,59,186,261} counts that game_over fallback as open.
    chk(set(fully_gated) == {21, 59, 143, 186, 257, 261, 297, 338}
        and {21, 59, 186, 261} <= set(fully_gated),
        f"fully-gated knots {fully_gated} (want [21,59,186,261] + game_over-fallback sects143/257/297/338)")
    for sid, tgts in DANGER.items():
        for t in (tgts if isinstance(tgts, list) else [tgts]):
            chk(t in divs_of(sid)
                and not any(c is not None and tt == t for c, tt in all_choices[sid]),
                f"danger leg {sid}->{t} gated/missing (want ungated)")
    chk("without the Kunae Ring" in sblob[239], "sect239 notice text drift")
    chk("[Incorrect or cannot answer.]" in sblob[239] or "Incorrect or cannot answer" in sblob[239],
        "sect239 notice sibling drift")

    # --- Bow ----------------------------------------------------------------
    chk(got_cond.get((142, 317), "").startswith("b20_bow_held()"), "BOW1 leg 142->317 drift")
    chk(sorted(s for s in tables if "b20_use_arrow()" in sblob[s]) == [51, 222, 271, 317, 336],
        "b20_use_arrow caller census drift")
    chk("~ b20_arrows = 0" in sblob[291] and "pre291 =" in sblob[291]
        and "**Used all remaining Arrows. Arrows:" in sblob[291], "sect291 R6 erase-all drift")
    chk("~ b20_has_quiver = 1" in sblob[260] and "**Took Quiver (Special).**" in sblob[260],
        "sect260 R6 quiver grant drift")
    chk("**Used 1 Arrow. Arrows: {b20_arrows}.**" in sblob[244]
        and "~ b20_arrows = b20_arrows - 1" in sblob[244], "sect244 arrow erase drift")
    for sid in (51, 271):
        chk("~ roll = roll + 5" in sblob[sid], f"sect{sid} GWM-Bow +5 mod drift")

    # --- Loud census ---------------------------------------------------------
    for pat, (occ, nsids) in LOUD_EXPECT.items():
        got_occ = sum(len(re.findall(pat, sblob[s])) for s in tables)
        got_sids = sum(1 for s in tables if re.search(pat, sblob[s]))
        chk((got_occ, got_sids) == (occ, nsids), f"loud census {pat} {got_occ}/{got_sids} (want {occ}/{nsids})")

    # --- Rules: wizard / ray / swords / resets ------------------------------
    for frag, want in [
        ("function b20_is_sun_prince", 1), ("{ LIST_COUNT(grand_master) >= 11:", 2),
        ("choose 11 Grand Master Disciplines", 1), ("{11 - LIST_COUNT(grand_master)}", 1),
        ("b20_gm_can_undo(11)", 1), ("{ LIST_COUNT(b20_gwm) >= 9:", 1),
        ("choose 9 weapons", 1), ("b20_gwm_can_undo(9)", 1),
        ("(32-41)", 1), ("(44-53)", 1), ("kit_picks >= 4", 1),
        ("~ pack_cap = 10", 2), ("~ b20_arrows = 6", 2),
        ("roll_rnt() + 25", 2), ("roll_rnt() + 30", 2), ("roll_rnt() + 20", 3),
        ("function b20_curing_tick", 1), ("-> b20_offer_laumspur ->", 2),
        ("[Use Kai-ray.]", 3), ("foe_end = foe_end - 15", 3),
    ]:
        chk(rules.count(frag) == want, f"rules fragment {frag!r} count {rules.count(frag)} (want {want})")
    ray_guard = ("b20_is_sun_prince() == 1 and b20_has_gm(KaiSurge) == 1 and "
                 "b20_kai_ray_used == 0 and lw_end > 10 and b20_kai_immune == 0")
    chk(rules.count(ray_guard) == 3, "kai-ray guard fragment != 3 clones")
    chk("~ b20_has_platinum_amulet = 1" not in rules,
        "rules sets Platinum Amulet (want none anywhere: in-book-only)")
    chk("~ b20_has_platinum_amulet = 0" in rules, "wiz reset Platinum=0 missing")
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    chk("~ add_weapon(Quarterstaff)" in _new_slice and "~ add_weapon(Broadsword)" in _new_slice
        and _new_slice.find("~ add_weapon(Quarterstaff)") < _new_slice.find("~ add_weapon(Broadsword)"),
        "kit 4-of-10 Quarterstaff/Broadsword order drift")
    _eff = rules[rules.find("=== function b20_effective_cs"):rules.find("// ---------- Bow")]
    chk("{ has_sommerswerd() == 1 and b20_force_unarmed == 0 and b20_somm_barred == 0:\n    ~ cs = cs + 4\n}" in _eff,
        "Sommerswerd +4 block drift")
    chk("{ b20_has_skarn_ska == 1 and b20_force_unarmed == 0:\n    ~ cs = cs + 5\n}" in _eff,
        "Skarn-Ska +5 block drift")
    chk("~ b20_somm_barred = 1" not in blob and "~ b20_twohand_gate = 1" not in blob,
        "somm-barred/twohand setter present in chunks (want 0)")
    nvar = len(re.findall(r"^VAR ", rules, re.M))
    nb20 = len(re.findall(r"^VAR b20_", rules, re.M))
    nbs = len(re.findall(r"^VAR b20_has_", rules, re.M))
    chk((nvar, nb20, nbs) == (106, 104, 55), f"VAR census {nvar}/{nb20}/{nbs} (want 106/104/55)")
    _rg = rules[rules.find("=== function b20_reset_gear() ==="):rules.find("// ---------- WIZ: picker helpers")]
    for v in sorted(set(re.findall(r"VAR (\w+)", rules))):
        if v.startswith("b20_") or v in ("grand_master", "retained"):
            chk(("~ %s =" % v) in _rg, f"VAR {v} not reset in b20_reset_gear/b20_wiz_reset")
    _clear = rules[rules.find("=== function b20_clear_combat_flags() ==="):rules.find("// ---------- combat ----------")]
    for frag in ("~ b20_psi_immune = 0", "~ b20_kai_immune = 0", "~ b20_ray_only = 0",
                 "~ b20_kai_ray_used = 0", "~ b20_psychic_double = 0", "~ b20_ignore_rounds = 0",
                 "~ b20_somm_barred = 0", "~ b20_twohand_gate = 0", "~ b20_force_unarmed = 0"):
        chk(frag in _clear, f"clear_combat_flags missing {frag}")
    chk(rules.count("~ b20_kai_ray_used = 0") >= 5,
        "kai_ray_used resets <5 (want clear + 3 clone entries + wiz_reset)")

    # --- Curing wired (R1) -----------------------------------------------------
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in tables)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in tables)
    ntick = blob.count("~ b20_curing_tick(0)")
    chk((h0, h1, ntick) == (324, 26, 324), f"healing/curing census {h0}/{h1}/{ntick} (want 324/26/324)")
    for sid in tables:
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b20_curing_tick(0)") == want, f"sect{sid} curing tick count drift")

    # --- Media + qurtstff disposition -----------------------------------------
    p4mod = _load_mod("b20_enrich_p4", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20 and len(p4mod.INSERT_MAP) == 27, "media map census drift (want 20+27)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 47 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 47/32)")
    for png in sorted(set(img_lines)):
        fp = FULL / png
        chk(fp.exists() and fp.stat().st_size > 0, f"media file {png} missing/empty in build/full")
    cov = FULL / "cover.jpg"
    chk(cov.exists() and cov.stat().st_size > 0, "cover.jpg missing in build/full")
    if cov.exists():
        with open(cov, "rb") as fh:
            head8 = fh.read(24)
        is_png = head8[:8] == b"\x89PNG\r\n\x1a\n"
        if is_png and len(head8) >= 24:
            dims = struct.unpack(">II", head8[16:24])
        elif head8[:2] == b"\xff\xd8":
            # JPEG: scan segments for SOF0/SOF2 (draft cover-fit 480x800)
            data = cov.read_bytes()
            dims, i = None, 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    break
                mk = data[i + 1]
                if mk in (0xC0, 0xC2):
                    dims = (struct.unpack(">H", data[i + 5:i + 7])[0],
                            struct.unpack(">H", data[i + 7:i + 9])[0])
                    break
                ln = struct.unpack(">H", data[i + 2:i + 4])[0]
                i += 2 + ln
            if dims is not None:
                dims = (dims[1], dims[0])  # SOF stores (h, w); want (w, h)
        else:
            dims = None
        chk(dims == (480, 800), f"cover dims {dims} (want 480x800)")
    chk("qurtstff" not in blob and not (FULL / "qurtstff.png").exists(),
        "qurtstff.png packed/referenced (want UNPACKED: frontmatter-only, 0 IMAGE warrant)")
    chk(not any(x in img_lines for x in img_lines if x.startswith(("map", "ac", "crt", "random"))),
        "display-only PNG leaked into IMAGE lines")

    # --- Labels (R1) -------------------------------------------------------------
    chk(all(len(x) <= 85 for x in labels), f"choice label >85 chars (max {max((len(x) for x in labels), default=0)})")
    chk(not any(re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", x) for x in labels),
        "digit-leak choice label present")
    for old_generic in ("Do not possess this Grand Master Discipline.",
                        "Do not possess this Special Item.",
                        "Do not possess this Discipline.",
                        "Do not possess this skill or choose not to use it.",
                        "Yet to attain this level of Kai Mastery.",
                        "Yet to attain the required level of Kai Mastery.",
                        "Never visited this place.", "Never visited this town.",
                        "Never visited this city.",
                        "Choose not to use it.", "Do not possess these skills.",
                        "Neither of these Special Items.",
                        "Nor a Bow, do not wish to use them, or if you have yet to attain the required level."):
        chk(f"[{old_generic}]" not in blob, f"generic label still present: {old_generic}")
    chk("Never visited the city of Torgar in a previous adventure." in sblob[47], "sect47 R1 history rename missing")
    chk("No Kai-alchemy (Grand Crown), Telegnosis (Sun Lord), Huntmastery (Guardian), decline." in sblob[125],
        "sect125 R1 lump rename missing")
    chk("[Use Magi-magic.]" in sblob[336] and "[Use Kai-alchemy.]" in sblob[336], "sect336 R1 positive renames missing")

    # --- sect57 erases + puzzle gates ---------------------------------------------
    for tog in ("b20_has_nzapok_amulet", "b20_has_kunae_ring", "b20_has_scarab_wingless_dragon"):
        chk(f"{{ {tog} == 1:\n    ~ {tog} = 0" in sblob[57], f"sect57 erase {tog} drift")
    chk(got_cond.get((297, 57), "").startswith("b20_has_nzapok_amulet"), "sect297 sum57 gate drift")
    chk(got_cond.get((338, 57), "").startswith("b20_has_nzapok_amulet"), "sect338 sum57 gate drift")

    # --- R5/tunnel-sweep: tunnel-return crash lock (B20) -------------------------
    # Sect knots are entered by normal divert; a bare ->-> (tunnel return)
    # in a sect-knot gather pops an empty frame stack. Exit branches now
    # fall through their "-" gather; the chunk count must stay 0.
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep crash lock)")

    # --- qa_config FINAL locks ------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 26 and qacfg["expected_combat_blocks"] == 26
        and qacfg["expected_rnt_knots"] == 44, "qa expects drift (want 26/26/44)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES) and qacfg["expected_rnt_list"] == RNT_ALL,
        "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want [])")
    chk(qacfg["danger_choices"] == DANGER, "danger_choices drift vs P4 locks")
    chk(qacfg["notice_texts"] == {239: "without the Kunae Ring"}, "notice_texts drift")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [160, 90, 23, 84, 33, 13, 232, 89, 180, 53, 290],
        "readability_focus drift")
    chk(qacfg["rnt_mix_skip"] == [15, 83], "rnt_mix_skip drift (want [15,83])")
    chk(qacfg["rnt_unit_loop_skip"] == [48, 229, 281, 303], "rnt_unit_loop_skip drift (want [48,229,281,303])")
    chk(qacfg["rnt_bespoke_skip"] == [], "rnt_bespoke_skip drift (want [])")
    chk(qacfg["directed_test"] == "b20_gm", "directed_test drift (want b20_gm)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 26, "knots": 26, "evAllow": 1, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 1, "javek": 0,
                               "ally": 0, "carry": 0, "temp": 11, "breath": 0, "oneround": 0,
                               "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 2}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == sorted(COMBAT_TUPLES), "mc_allow_midlow drift (want ALLOW26 == combat list)")
    chk(qacfg["mc_check_timeouts_zero"] is True and qacfg["mc_check_sword"] is True
        and qacfg["mc_dbl_rules_cond"] is True, "MC flipped-on flags drift (want timeouts/sword/dbl True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-off flags drift (want evdead/shield/helm/waist False, helm 0/0)")

    print(f"P6 audit: {gen} checks, patched={patched} skipped={skipped}, "
          f"TODO={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print("P6 PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
