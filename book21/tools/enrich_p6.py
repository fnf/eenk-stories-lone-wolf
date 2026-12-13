#!/usr/bin/env python3
"""P6 final audit + QA-GATE locks for Book 21 (audit-only, idempotent).

Re-derived for B21 (Dec 10; see decisions.log p6-*/qa-*). Pattern
follows book20/tools/enrich_p6.py (B20 P6 + QA-GATE final form), with
every sect number/stat/cond re-censused from the post-P5 generated
chunks. PATCHES is empty: B21 reached TODO=0 at P5, so P6 codes
nothing in the chunks -- it FAILS LOUD (exit 1) on any invariant
break, including the QA-GATE locks below:

- Structure: 350 knots / 537 sect diverts (535 distinct pairs) /
  orphans raw [1]; no-edge terminals 5 [16,18,304,320 death +
  350 victory]; puzzle/link edges 40->23, 174->125, 251->321
  present; P2 readability splits x8.
- TODO total 0 (held from P5). Healing(0)=327 / healing(1)=23
  disjoint; Curing tick WIRED x327 (P3 capped tick x10/adventure;
  every healing(0) knot carries exactly one b21_curing_tick(0)).
- Combat23 exact tuples: plain18 / combat_temp5 (sects44/162/192/
  257/261); evade (allow,evade_rounds)==(1,3) sects21/331 only,
  else (0,0); immunity families F1 (immune_mb arg, x9) / F2
  (allbutkai setter + arg, x3) / F3 (kai_immune setter + arg,
  sect50) with setters before the call; Alether offer x23 (one
  per combat knot, before the call); no threshold/double forms
  in B21 (0). Sect31 win-rounds partition legs held.
- RNT30: roll-presence == expected list; band conds/divs exact
  x30 (roll/pick/tot variable shapes per P2/P3 coding); spend-
  END deduct loops sects51/197 fragment-locked.
- END digit-loss dict exact (41 sects / 45 occ) + digit restores
  x9 sects; forced meals x12 (b21_require_meal + hunted loud);
  gold pays 51 occ / 25 sects (temp paid* fragments).
- Danger {187:18} exact (ungated (Danger!) leg, siblings gated
  at P5); notice {} held; gated96 cond dict exact (plain44 /
  newdisc14 / barditem1 / bow7 / gold18 / winrounds2 /
  itemmisc10; R1 gold legs sects6->166, 24->219, 155->214; R3 leg (7,79) bought7),
  gated->terminal 0, fully-gated knots
  {31,34,54,155,321} exact (sect31 win-rounds partition exhaustive).
- Bow: strict gate legs x7 (canonical cond), b21_use_arrow
  sects [10,136,170,244,322,326,345], GWM-Bow +5 RNT mods sects
  [136,170,244,322,345], sect33 Bow-delete + sect82 confiscate
  contrast held.
- Loud census exact (Took10/8, Left6/3, Leave19/18, Fired7/7,
  Starved12/12, Restored9/9, Lost59/50, Hunted12/12; R1: Took +2
  quiver-grant prints sects142/151, Lost -2 room-barter pack prints).
- Wizard (Senior final audit): 5-of-16 GM quota (LIST order
  exact), GWM exactly 1, CS RNT+25 / END RNT+30 / Gold RNT+20
  x2ea, kit 5-of-10 in equipmnt order Quarterstaff<Bow<Quiver<
  Flute<Dagger<Sword<2 Meals<Rope<Laumspur<Axe (Broadsword
  absent from kit), pack_cap=10 x2, arrows=6 x1 (quiver kit
  pick), Kai Weapon +5 block in b21_effective_cs, VAR census
  137/135/76, full reset coverage (b21_reset_gear+wiz_reset
  union incl. new-disc toggles), clear_combat_flags immunity/
  alether clears, Kai-ray guard x3 clones (unreachable at
  Senior quota 5: sun_prince >=11 inert parity), Sommerswerd/
  Skarn/Platinum chunk setters 0 (series reset).
- Media20: 20 IMAGE lines = ill1..ill20 exactly / 20 distinct
  PNGs present nonempty + cover 480x800; all frontmatter PNGs
  UNPACKED (0 IMAGE warrant; B20 frontmatter precedent).
- Labels: every choice label <=85 chars, 0 digit-leak labels.
- qa_config FINAL locks (QA-GATE): expects 23/23/30 + lists,
  orphan [], danger/notice, mech allows [40,327]/[],
  readability focus x8, rnt skips []/[]/[] held (no loud RNT
  shapes in B21 -- every RNT sect partitions clean), directed
  "b21_senior" (directed_b21 in shared tools/qa/qa_fuzz.py),
  MC enabled with mc_expect exact (blocks23/knots23/evAllow2/
  temp5/all-else 0) + mc_allow_midlow ALLOW23 == combat list +
  timeouts True / all other check flags False held, helm 0/0
  (see decisions.log qa-mc-*).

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
BOOK21 = HERE.parent
FULL = BOOK21 / "build" / "full"
CHUNKS = book_paths(BOOK21).chunks
RULES = BOOK21 / "rules.ink"

MARKER = "// P6:"

PATCHES = {}

NOEDGE_TERMS = [16, 18, 304, 320, 350]
DEATH_TERMS = [16, 18, 304, 320]
DANGER = {187: 18}
PUZZLE_EXTRA = {(40, 23), (174, 125), (251, 321)}

# sid -> (kind, name, ecs, eend, allow_evade, evade_rounds, immune_mb)
# plain combat() 6-arg form; combat_temp sects carry (delta, rounds)
# in TEMPS below and are asserted as full 8-arg call strings.
COMBAT_TUPLES = {
    5: ("combat", "Dar-Isun", 39, 38, 0, 0, 0),
    21: ("combat", "Shadakine Raiders", 36, 40, 1, 3, 0),
    31: ("combat", "Slave trader\u2019s henchmen", 33, 36, 0, 0, 0),
    43: ("combat", "Deathstalker (mate)", 42, 40, 0, 0, 1),
    44: ("combat_temp", "Svolta", 37, 36, 0, 0, 0),
    50: ("combat", "Dromodon", 44, 39, 0, 0, 1),
    60: ("combat", "Deathstalker (mate)", 42, 40, 0, 0, 1),
    94: ("combat", "Deathstalker (stunned)", 38, 38, 0, 0, 1),
    120: ("combat", "Deathstalker (mate)", 42, 40, 0, 0, 1),
    135: ("combat", "City Guards", 33, 35, 0, 0, 0),
    162: ("combat_temp", "Otokh", 40, 40, 0, 0, 1),
    192: ("combat_temp", "Svolta", 37, 36, 0, 0, 0),
    204: ("combat", "Deathstalker", 40, 40, 0, 0, 1),
    210: ("combat", "Otokh", 40, 40, 0, 0, 1),
    230: ("combat", "Dar-Isun", 39, 38, 0, 0, 0),
    248: ("combat", "Deathstalker", 40, 40, 0, 0, 1),
    257: ("combat_temp", "Svolta", 37, 36, 0, 0, 0),
    261: ("combat_temp", "Svolta", 37, 36, 0, 0, 0),
    266: ("combat", "Deathstalker (grazed)", 39, 38, 0, 0, 1),
    279: ("combat", "Deathstalker (wounded)", 38, 36, 0, 0, 1),
    300: ("combat", "Deathstalker (mate)", 42, 40, 0, 0, 1),
    303: ("combat", "Otokh", 40, 40, 0, 0, 1),
    331: ("combat", "Shadakine Raiders", 36, 40, 1, 3, 0),
}
TEMPS = {44: (-3, 2), 162: (-3, 99), 192: (2, 1), 257: (2, 1), 261: (2, 1)}
F1_MIND = [43, 60, 94, 120, 204, 248, 266, 279, 300]
F2_ALLBUTKAI = [162, 210, 303]
F3_ALL = [50]

RNT_ALL = [42, 46, 51, 55, 91, 98, 126, 136, 138, 144, 156, 157, 170,
           173, 197, 212, 216, 244, 260, 263, 270, 280, 283, 292, 297,
           308, 322, 325, 337, 345]
# Banded sects: (roll conds in order, divs in order) -- re-censused
# from post-P3 chunks (roll<SID> / pick<SID> / tot<SID> shapes).
RNT_BANDS = {
    42: ([("<=", "4")], [67, 205]),
    46: ([("<=", "4")], [135, 4]),
    51: ([("<=", "1"), ("<=", "7")], [342, 15, 203]),
    55: ([("<=", "1")], [16, 294]),
    91: ([("<=", "3")], [304, 193]),
    98: ([("<=", "4")], [57, 312]),
    126: ([("<=", "2"), ("<=", "6")], [238, 84, 284]),
    136: ([("<=", "4")], [320, 296]),
    138: ([("<=", "4")], [330, 92]),
    144: ([("<=", "3"), ("<=", "6")], [335, 27, 190]),
    156: ([("<=", "1"), ("<=", "6")], [276, 29, 86]),
    157: ([("<=", "4")], [218, 307]),
    170: ([("<=", "7")], [348, 59]),
    173: ([("<=", "5")], [231, 80]),
    197: ([("<=", "2"), ("<=", "6")], [70, 246, 305]),
    212: ([("<=", "2"), ("<=", "6")], [238, 84, 284]),
    216: ([("<=", "4")], [293, 194]),
    244: ([("<=", "5")], [71, 49]),
    260: ([("<=", "3"), ("<=", "6")], [120, 43, 60]),
    263: ([("<=", "3"), ("<=", "6")], [335, 27, 190]),
    270: ([("<=", "3"), ("<=", "7")], [112, 9, 259]),
    280: ([("<=", "5")], [231, 80]),
    283: ([("<=", "4")], [218, 307]),
    292: ([("<=", "4")], [44, 261]),
    297: ([("<=", "4")], [248, 94]),
    308: ([("<=", "4")], [44, 261]),
    322: ([("<=", "3"), ("<=", "6")], [81, 154, 222]),
    325: ([("<=", "4")], [146, 252]),
    337: ([("<=", "2"), ("<=", "4"), ("<=", "7")], [32, 196, 256, 111]),
    345: ([("<=", "4")], [266, 279]),
}

END_LOSSES = {9: [1], 12: [2], 15: [6], 22: [2], 26: [8], 27: [1],
              29: [3], 36: [3], 43: [2], 51: [1, 5, 10], 57: [5],
              70: [10], 84: [2], 109: [3], 112: [3], 120: [4], 122: [2],
              153: [2], 163: [8], 189: [2], 190: [3], 197: [1, 5, 10],
              204: [2], 209: [2], 225: [6], 227: [2], 231: [2], 238: [5],
              239: [3], 243: [3], 246: [4], 248: [2], 266: [2], 276: [5],
              279: [2], 296: [1], 319: [4], 332: [2], 338: [3], 341: [4],
              342: [15]}
END_RESTORES = {8: [3], 28: [3], 52: [3], 103: [6], 132: [3], 159: [2],
                182: [1], 277: [3], 347: [3]}
MEAL_FORCED = [23, 99, 104, 109, 137, 185, 188, 213, 241, 262, 314, 349]
GOLD_PAY_SECTS = [7, 17, 34, 37, 62, 95, 127, 142, 151, 161, 166, 172,
                  182, 183, 219, 232, 253, 282, 291, 321, 324, 328, 333,
                  338, 346]
BOW_GATE = ("b21_bow_held() == 1 and b21_bow_confiscated == 0 and "
            "b21_has_quiver == 1 and b21_arrows >= 1")

# Gated-leg cond dict exact (96 legs: plain44/newdisc14/barditem1/
# bow7/gold18/winrounds2/itemmisc10), re-censused from post-P5 chunks
# (R1: + gold legs (6,166) >=3, (24,219) >=1, (155,214) <3;
#  R3: + (7,79) b21_bought7 == 0 decline-after-buy gate).
GATED_COND = {
    (6, 166): 'gold >= 3',
    (7, 79): 'b21_bought7 == 0',
    (8, 346): 'gold >= 1',
    (13, 210): 'b21_has_elementalism == 1',
    (13, 303): 'b21_has_gm(MagiMagic) == 1',
    (14, 85): 'b21_has_gm(KaiAlchemy) == 1',
    (27, 158): 'b21_has_gm(KaiAlchemy) == 1',
    (24, 219): 'gold >= 1',
    (31, 195): 'b21_win_rounds >= 5',
    (31, 289): 'b21_win_rounds <= 4',
    (34, 138): 'gold >= 4',
    (34, 216): 'gold >= 2',
    (37, 272): 'b21_has_bardsmanship == 1 and (b21_has_flute == 1 or b21_has_lyre == 1)',
    (48, 199): 'b21_has_gm(KaiScreen) == 1',
    (53, 107): 'b21_has_gm(KaiAlchemy) == 1',
    (54, 134): 'b21_has_siyen_crown == 1',
    (54, 201): 'b21_has_iron_skull == 1',
    (54, 298): 'b21_has_kutyan_emerald == 1',
    (65, 317): 'b21_has_herbmastery == 1',
    (66, 229): 'b21_has_gm(Telegnosis) == 1',
    (66, 339): 'b21_has_gm(GrandHuntmastery) == 1',
    (67, 226): 'b21_has_elementalism == 1',
    (68, 141): 'b21_has_gm(KaiAlchemy) == 1',
    (68, 168): 'b21_has_gm(AnimalMastery) == 1',
    (68, 326): BOW_GATE,
    (72, 345): BOW_GATE,
    (75, 101): BOW_GATE,
    (77, 253): 'gold >= 7',
    (78, 192): 'b21_has_gm(MagiMagic) == 1',
    (78, 257): 'b21_has_gm(KaiAlchemy) == 1',
    (78, 308): 'b21_has_elementalism == 1',
    (80, 243): 'b21_cowana > 0',
    (83, 30): 'b21_has_gm(KaiAlchemy) == 1',
    (83, 286): 'b21_has_bardsmanship == 1',
    (87, 107): 'b21_has_gm(KaiAlchemy) == 1',
    (89, 237): 'b21_has_iron_skull == 1',
    (92, 153): 'b21_has_gm(AnimalMastery) == 1',
    (95, 69): 'gold >= 1',
    (96, 183): 'gold >= 3',
    (97, 210): 'b21_has_elementalism == 1',
    (97, 303): 'b21_has_gm(MagiMagic) == 1',
    (111, 85): 'b21_has_gm(KaiAlchemy) == 1',
    (119, 288): 'b21_has_gm(GrandPathsmanship) == 1 and b21_has_gm(Telegnosis) == 1',
    (121, 210): 'b21_has_elementalism == 1',
    (121, 303): 'b21_has_gm(MagiMagic) == 1',
    (125, 215): 'b21_has_gm(KaiAlchemy) == 1',
    (129, 197): 'b21_has_elementalism == 1',
    (150, 133): 'b21_has_astrology == 1',
    (152, 37): 'gold >= 20',
    (155, 214): 'gold < 3',
    (155, 291): 'gold >= 3',
    (160, 265): 'b21_has_gm(Deliverance) == 1',
    (161, 191): 'gold >= 2',
    (165, 202): 'b21_has_gm(KaiScreen) == 1',
    (168, 107): 'b21_has_gm(KaiAlchemy) == 1',
    (172, 95): 'gold >= 6',
    (177, 72): '(b21_has_gm(GrandHuntmastery) == 1 or b21_has_gm(Telegnosis) == 1)',
    (179, 316): 'b21_has_gm(GrandHuntmastery) == 1 and b21_has_gm(Telegnosis) == 1',
    (181, 267): 'b21_has_gm(AnimalMastery) == 1',
    (187, 47): 'b21_has_gm(KaiAlchemy) == 1',
    (187, 123): 'b21_has_gm(MagiMagic) == 1',
    (189, 169): 'b21_has_gm(Deliverance) == 1',
    (190, 158): 'b21_has_gm(KaiAlchemy) == 1',
    (194, 22): 'b21_has_gm(AnimalMastery) == 1',
    (200, 3): 'b21_has_gm(KaiAlchemy) == 1',
    (200, 10): BOW_GATE,
    (200, 147): 'b21_has_elementalism == 1',
    (205, 158): 'b21_has_gm(KaiAlchemy) == 1',
    (211, 157): 'b21_has_elementalism == 1',
    (211, 283): 'b21_has_gm(GrandNexus) == 1',
    (218, 107): 'b21_has_gm(KaiAlchemy) == 1',
    (220, 141): 'b21_has_gm(KaiAlchemy) == 1',
    (220, 168): 'b21_has_gm(AnimalMastery) == 1',
    (220, 326): BOW_GATE,
    (224, 317): 'b21_has_herbmastery == 1',
    (232, 329): 'b21_has_gm(Telegnosis) == 1',
    (233, 85): 'b21_has_gm(KaiAlchemy) == 1',
    (238, 136): BOW_GATE,
    (251, 103): 'b21_has_offerable_special() == 1',
    (251, 182): 'gold > 0',
    (251, 277): 'pack_used() > 0',
    (256, 85): 'b21_has_gm(KaiAlchemy) == 1',
    (269, 197): 'b21_has_elementalism == 1',
    (278, 42): 'b21_has_gm(GrandHuntmastery) == 1',
    (282, 140): 'gold >= 2',
    (288, 46): 'b21_has_gm(KaiAlchemy) == 1',
    (299, 210): 'b21_has_elementalism == 1',
    (299, 303): 'b21_has_gm(MagiMagic) == 1',
    (302, 118): 'b21_has_temujun_ring == 1',
    (310, 54): '(b21_has_iron_skull == 1 or b21_has_kutyan_emerald == 1 or b21_has_siyen_crown == 1)',
    (315, 244): BOW_GATE,
    (321, 138): 'gold >= 4',
    (321, 216): 'gold >= 2',
    (326, 107): 'b21_has_gm(KaiAlchemy) == 1',
    (333, 69): 'gold >= 1',
    (335, 158): 'b21_has_gm(KaiAlchemy) == 1',
}

LOUD_EXPECT = {r"\*\*Took": (10, 8), r"\*\*Left": (6, 3),
               r"\*\*Leave": (19, 18), r"\*\*Fired": (7, 7),
               r"\*\*Starved": (12, 12), r"\*\*Restored": (9, 9),
               r"\*\*Lost": (59, 50), r"\*\*Hunted": (12, 12)}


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
                              draft_hint="run draft.py --book 21 first (then enrich_p1..p5)")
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
    qa = _load_mod("b21_qa_config", BOOK21 / "qa_config.py")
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
    chk(len(pairs) == 537 and len(set(pairs)) == 535,
        f"diverts occ/distinct {len(pairs)}/{len(set(pairs))} (want 537/535)")
    inbound = {t for _s, t in pairs}
    chk(sorted(set(tables) - inbound) == [1], "orphans raw != [1]")
    noedge = sorted(s for s in tables if not divs_of(s))
    chk(noedge == NOEDGE_TERMS, f"no-edge terminals {noedge} (want {NOEDGE_TERMS})")
    for s, t in sorted(PUZZLE_EXTRA):
        chk(t in divs_of(s), f"puzzle/link edge {s}->{t} missing")
    for sid in qacfg["readability_focus"]:
        chk(tables[sid].count("// P2: split long") >= 1,
            f"sect{sid} P2 split marker missing")
    chk(sum(counts.values()) == 0, f"TODO total {dict(counts)} (want 0)")

    # --- Combat23 + immunity families --------------------------------------
    chk(sorted(COMBAT_TUPLES) == qacfg["expected_combat_list"], "combat tuple census drift vs qa_config")
    kinds = {}
    for sid, (kind, name, cs, en, allow, evr, immune) in sorted(COMBAT_TUPLES.items()):
        kinds[kind] = kinds.get(kind, 0) + 1
        chk(f'-> {kind}("{name}", {cs}, {en}, {allow}, {evr}, {immune}' in sblob[sid],
            f"sect{sid} combat tuple drift ({kind} {cs}/{en} allow={allow} ev={evr} immune={immune})")
    chk(kinds == {"combat": 18, "combat_temp": 5},
        f"combat kind mix {kinds} (want plain18/temp5)")
    chk(sorted(TEMPS) == [44, 162, 192, 257, 261], "temp sect census drift")
    for sid, (delta, rounds) in sorted(TEMPS.items()):
        chk(f", {delta}, {rounds}) ->" in sblob[sid], f"sect{sid} temp args drift ({delta},{rounds})")
    # evade: (allow,evade_rounds) == (1,3) sects21/331 only, else (0,0)
    for sid in COMBAT_TUPLES:
        m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+)', sblob[sid])
        want = (1, 3) if sid in (21, 331) else (0, 0)
        chk(m is not None and (int(m.group(1)), int(m.group(2))) == want,
            f"sect{sid} evade tuple drift (want {want})")
    # immunity: immune_mb arg == 1 exactly on F1+F2+F3 (13 sects)
    immune_sids = sorted(s for s in COMBAT_TUPLES
                         if re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*1[,\ )]', sblob[s]))
    chk(immune_sids == sorted(F1_MIND + F2_ALLBUTKAI + F3_ALL),
        f"immune_mb=1 call census drift {immune_sids} (want F1x9+F2x3+F3x1 = 13)")
    for sid in F2_ALLBUTKAI:
        chk(sblob[sid].count("~ b21_allbutkai_immune = 1") == 1, f"sect{sid} allbutkai setter != 1x")
    chk(sblob[50].count("~ b21_kai_immune = 1") == 1, "sect50 kai_immune setter != 1x")
    chk(sblob[94].count("~ b21_ignore_rounds = 1") == 1, "sect94 ignore_rounds setter != 1x")
    for sid in (5, 230):
        chk(sblob[sid].count("~ b21_unarmed_rounds = 1") == 1, f"sect{sid} unarmed_rounds setter != 1x")
    for sid in F2_ALLBUTKAI + [50]:
        setter = max(sblob[sid].find("~ b21_allbutkai_immune = 1"),
                     sblob[sid].find("~ b21_kai_immune = 1"))
        callm = re.search(r"->\s*combat\w*\(", sblob[sid])
        chk(0 <= setter < (callm.start() if callm else -1), f"sect{sid} immunity setter not before combat call")
    # Alether offer: one per combat knot, before the call
    chk(blob.count("-> b21_offer_alether ->") == 23, "b21_offer_alether calls != 23")
    for sid in COMBAT_TUPLES:
        chk(sblob[sid].count("-> b21_offer_alether ->") == 1, f"sect{sid} Alether offer != 1x")
        om = sblob[sid].find("-> b21_offer_alether ->")
        cm = re.search(r"->\s*combat\w*\(", sblob[sid])
        chk(0 <= om < (cm.start() if cm else -1), f"sect{sid} Alether offer not before combat call")
    # sect31 win-rounds partition + sects21/331 evaded wiring
    chk("+ {b21_win_rounds <= 4}" in sblob[31] and "-> sect289" in sblob[31]
        and "+ {b21_win_rounds >= 5}" in sblob[31] and "-> sect195" in sblob[31],
        "sect31 win-rounds partition drift")
    for sid in (21, 331):
        chk('combat_result == "evaded"' in sblob[sid] and "-> sect13" in sblob[sid],
            f"sect{sid} evaded->13 wiring drift")

    # --- RNT30 ---------------------------------------------------------------
    roll_sects = sorted(s for s in tables if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL and roll_sects == qacfg["expected_rnt_list"],
        "roll_rnt census drift (want RNT30 == expected_rnt_list)")
    for sid, (conds, divs) in sorted(RNT_BANDS.items()):
        got_conds = re.findall(r"(?:roll|pick|tot)\d*\s*(<=|>=|>|<|==)\s*(\d+)", sblob[sid])
        chk(got_conds == conds and divs_of(sid) == divs,
            f"sect{sid} RNT band drift conds={got_conds} divs={divs_of(sid)} (want {conds} {divs})")
    # spend-END deduct loops (sects51/197): +1/+5/+10 choice loop
    for sid in (51, 197):
        b = sblob[sid]
        chk(f"~ roll{sid} = roll{sid} + 1" in b and f"~ roll{sid} = roll{sid} + 5" in b
            and f"~ roll{sid} = roll{sid} + 10" in b, f"sect{sid} spend-END loop drift")
    chk("~ roll51 = roll51 + 3" in sblob[51], "sect51 GrandHuntmastery +3 mod drift")

    # --- END losses / restores / meals / gold ---------------------------------
    got_losses = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", sblob[sid])]
        if ll:
            got_losses[sid] = ll
    chk(got_losses == END_LOSSES,
        f"digit END-loss dict drift (got {len(got_losses)} sids, want 41 sects/45 occ)")
    got_restores = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*\+\s*(\d+)", sblob[sid])]
        if ll:
            got_restores[sid] = ll
    chk(got_restores == END_RESTORES,
        f"digit END-restore dict drift (got {got_restores}, want 9 sects)")
    for sid in MEAL_FORCED:
        chk(sblob[sid].count("= b21_require_meal()") == 1, f"sect{sid} forced-meal call != 1x")
        chk("**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" in sblob[sid],
            f"sect{sid} hunted loud print drift")
    chk(sorted(s for s in tables if "b21_pay_gold(" in sblob[s]) == GOLD_PAY_SECTS,
        "gold-pay sect census drift (want 25 sects)")
    chk(sum(sblob[s].count("b21_pay_gold(") for s in tables) == 51,
        "gold-pay occ != 51")

    # --- Danger / gated96 (R1+R3) ----------------------------------------------------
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
    chk(len(GATED_COND) == 96, "GATED_COND table != 96 (internal census bug)")
    chk(got_cond == GATED_COND, "generated gated96 cond dict drift vs GATED_COND")
    chk(all(t not in NOEDGE_TERMS for _s, t in got_cond),
        "gated leg into a no-edge terminal (want 0)")
    fully_gated = sorted(s for s, ch in all_choices.items()
                         if ch and all(c is not None for c, _t in ch))
    chk(fully_gated == [31, 34, 54, 155, 321],
        f"fully-gated knots {fully_gated} (want [31,34,54,155,321]; R1 sect155 partition gated both sides)")
    for sid, tgts in DANGER.items():
        for t in (tgts if isinstance(tgts, list) else [tgts]):
            chk(t in divs_of(sid)
                and not any(c is not None and tt == t for c, tt in all_choices[sid]),
                f"danger leg {sid}->{t} gated/missing (want ungated)")
    chk("+ [Do not possess Kai-alchemy or Magi-magic, or decline them (Danger!).] **Do not possess Kai-alchemy or Magi-magic, or decline them (Danger!).** -> sect18" in tables[187],
        "sect187 danger leg (ungated, (Danger!)) drift")

    # --- Bow ----------------------------------------------------------------------
    chk(sorted(s for s in tables if "b21_use_arrow()" in sblob[s]) == [10, 136, 170, 244, 322, 326, 345],
        "b21_use_arrow caller census drift")
    for sid in (136, 170, 244, 322, 345):
        chk(f"~ roll{sid} = roll{sid} + 5" in sblob[sid], f"sect{sid} GWM-Bow +5 mod drift")
    # R1 locks: END-mod RNT sects292/308, room barter single-pack,
    # treasure-sale actual-delta prints, shop-arrow Quiver grants.
    for sid in (292, 308):
        chk(f"~ roll{sid} = roll{sid} - 2" in sblob[sid] and "{ lw_end <= 20:" in sblob[sid],
            f"sect{sid} END<=20 -2 RNT mod drift (R1)")
    for sid, bg in ((34, "bg734"), (321, "bg1021")):
        chk("pack_used() >= 1" in sblob[sid] and (bg + "b") not in sblob[sid],
            f"sect{sid} room barter pack1 branch drift (R1: singular source barter)")
    chk(all("(Special). Received {gold -" in sblob[s] for s in (134, 201, 298))
        and all("(Special) for " not in sblob[s] for s in (134, 201, 298)),
        "treasure-sale per-item prints drift (R1: actual-delta form)")
    chk(all(tables[s].count("~ b21_has_quiver = 1") == 1 for s in (142, 151)),
        "shop-arrow Quiver grants drift (R1: sects142/151 guarded x1 each)")
    chk("~ b21_has_bow = 0" in sblob[33] and "Bow handed over (deleted)." in sblob[33],
        "sect33 Bow-delete (P5 ruling) drift")
    chk("~ b21_bow_confiscated = 1" in sblob[82], "sect82 bow-confiscated block drift")

    # --- Loud census ----------------------------------------------------------------
    for pat, (occ, nsids) in LOUD_EXPECT.items():
        got_occ = sum(len(re.findall(pat, sblob[s])) for s in tables)
        got_sids = sum(1 for s in tables if re.search(pat, sblob[s]))
        chk((got_occ, got_sids) == (occ, nsids), f"loud census {pat} {got_occ}/{got_sids} (want {occ}/{nsids})")

    # --- Rules: wizard / kai-ray / resets -------------------------------------------
    for frag, want in [
        ("LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship", 1),
        ("**Choose 5 Grand Master Disciplines.", 1),
        ("{5 - LIST_COUNT(grand_master)}", 1),
        ("{ LIST_COUNT(grand_master) >= 5:", 2),
        ("Grand Weaponmastery: choose 1 weapon (Senior mastery)", 1),
        ("{1 - LIST_COUNT(b21_gwm)}", 1),
        ("+ [Undo last] **Undo last** -> b21_gwm_undo -> wm_pick", 1),
        ("kit_picks >= 5", 1),
        ("choose 5 items, only two of which may be Weapons", 1),
        ("~ pack_cap = 10", 2),
        ("~ b21_arrows = 6", 1),
        ("roll_rnt() + 25", 2), ("roll_rnt() + 30", 2), ("roll_rnt() + 20", 2),
        ("function b21_curing_tick", 1),
        ("b21_curing_used >= 10", 1),
        ("-> b21_offer_laumspur ->", 2),
        ("[Use Kai-ray.]", 3),
        ("foe_end = foe_end - 15", 3),
        ("{ b21_kai_weapon != \"\" and b21_force_unarmed == 0:\n    ~ cs = cs + 5\n}", 1),
        ("{ b21_kai_weapon != \"\" and b21_force_unarmed == 0 and b21_has_retained(RetWeaponmastery) == 0 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:\n    ~ cs = cs + 4\n}", 1),
        ("{ b21_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:", 1),
        ("[Swallow Cowana dose.]", 1),
        ("laumspur <= 0 and b21_cowana <= 0", 2),
    ]:
        chk(rules.count(frag) == want, f"rules fragment {frag!r} count {rules.count(frag)} (want {want})")
    ray_guard = ("+ { b21_is_sun_prince() == 1 and b21_has_gm(KaiSurge) == 1 and "
                 "b21_kai_ray_used == 0 and lw_end > 10 and b21_kai_immune == 0 }")
    chk(rules.count(ray_guard) == 3, "kai-ray guard fragment != 3 clones (unreachable at quota 5)")
    chk("Sommerswerd" not in blob, "chunks Sommerswerd hits present (want 0: series reset)")
    chk("~ b21_has_skarn_ska = 1" not in blob and "~ b21_has_platinum_amulet = 1" not in blob,
        "Skarn/Platinum chunk setter present (want 0: series reset)")
    chk("~ b21_guardian_double = 1" not in blob and "~ b21_twohand_gate = 1" not in blob
        and "~ b21_ray_only = 1" not in blob,
        "inert-parity setter present in chunks (want 0)")
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    kit_labels = ["[Quarterstaff (Weapons)]", "[Bow (Weapons)]",
                  "[Quiver (6 Arrows, Special)]", "[Flute (Backpack)]",
                  "[Dagger (Weapons)]", "[Sword (Weapons)]", "[2 Meals]",
                  "[Rope (Backpack)]", "[Laumspur Potion (1 dose)]",
                  "[Axe (Weapons)]"]
    kit_pos = [_new_slice.find(x) for x in kit_labels]
    chk(all(p >= 0 for p in kit_pos) and kit_pos == sorted(kit_pos),
        f"kit 5-of-10 equipmnt order drift {kit_pos}")
    chk("[Broadsword (Weapons)]" not in _new_slice,
        "Broadsword kit pick present (want absent: Flute in / Broadsword out; GWM mastery token kept)")
    nvar = len(re.findall(r"^VAR ", rules, re.M))
    nb21 = len(re.findall(r"^VAR b21_", rules, re.M))
    nb21has = len(re.findall(r"^VAR b21_has_", rules, re.M))
    chk((nvar, nb21, nb21has) == (137, 135, 76), f"VAR census {nvar}/{nb21}/{nb21has} (want 137/135/76)")
    _rg = rules[rules.find("=== function b21_reset_gear() ==="):rules.find("=== function b21_sync_new_discs() ===")]
    for v in sorted(set(re.findall(r"VAR (\w+)", rules))):
        if v.startswith("b21_") or v in ("grand_master", "retained"):
            chk((("~ %s =" % v) in _rg), f"VAR {v} not reset in b21_reset_gear/b21_wiz_reset union")
    _clr_start = rules.find("=== function b21_clear_combat_flags() ===")
    _clr = rules[_clr_start:]
    _clr = _clr[:_clr.find("~ return 1")] if "~ return 1" in _clr else _clr[:2000]
    for frag in ("~ b21_psi_immune = 0", "~ b21_kai_immune = 0", "~ b21_ray_only = 0",
                 "~ b21_allbutkai_immune = 0", "~ b21_alether_active = 0",
                 "~ b21_kai_ray_used = 0", "~ b21_psychic_double = 0",
                 "~ b21_ignore_rounds = 0", "~ b21_somm_barred = 0",
                 "~ b21_twohand_gate = 0", "~ b21_force_unarmed = 0",
                 "~ b21_unarmed_rounds = 0"):
        chk(frag in _clr, f"clear_combat_flags missing {frag}")
    chk(rules.count("~ b21_kai_ray_used = 0") >= 5,
        "kai_ray_used resets <5 (want clear + 3 clone entries + wiz_reset)")

    # --- Curing wired (P3) ------------------------------------------------------------
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in tables)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in tables)
    ntick = blob.count("~ b21_curing_tick(0)")
    chk((h0, h1, ntick) == (327, 23, 327), f"healing/curing census {h0}/{h1}/{ntick} (want 327/23/327)")
    for sid in tables:
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b21_curing_tick(0)") == want, f"sect{sid} curing tick count drift")

    # --- Media20 + frontmatter disposition ----------------------------------------------
    p4mod = _load_mod("b21_enrich_p4", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20 and len(p4mod.INSERT_MAP) == 0, "media map census drift (want 20+0)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 20 and len(set(img_lines)) == 20,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 20/20)")
    chk(set(img_lines) == {"ill%d.png" % i for i in range(1, 21)},
        "IMAGE set != ill1..ill20 (frontmatter PNG leaked in / inline missing)")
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
                dims = (dims[1], dims[0])
        else:
            dims = None
        chk(dims == (480, 800), f"cover dims {dims} (want 480x800)")

    # --- Labels ---------------------------------------------------------------------------
    chk(all(len(x) <= 85 for x in labels), f"choice label >85 chars (max {max((len(x) for x in labels), default=0)})")
    chk(not any(re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", x) for x in labels),
        "digit-leak choice label present")

    # --- R2: tunnel-return crash lock + label honesty -----------------------
    # Section knots are entered by normal divert; a bare ->-> (tunnel return)
    # in a weave branch pops an empty frame stack and crashes inkcpp_cl at
    # runtime (B29 sect291 class; R2 minimal-pattern repro rc1). Legit
    # tunnels live in rules.ink function calls, never in section chunks.
    chk(blob.count("->->") == 0,
        f"chunk ->-> tunnel-return lines {blob.count('->->')} (want 0; R2 crash lock)")
    for frag, want in (
            ("[Take up to 1 Gold Crown.]", 1), ("[Take up to 20 Gold Crowns.]", 1),
            ("[Take up to 9 Gold Crowns.]", 1), ("[Give these children 3 Gold Crowns.]", 1),
            ("[Do not have 3 Gold Crowns, or do not wish to give them.]", 1),
            ("[Have no Gold Crown, or choose not to give him anything.]", 1),
            ("[Make an offering of 1 Gold Crown.]", 1),
            ("[Make an offering of 1 Backpack Item.]", 1),
            ("[Make an offering of 1 Special Item.]", 1),
            ("[Pay the fee (2 Gold Crowns).]", 1),
            ("[Do not have 2 Gold Crowns, or choose not to pay it.]", 1),
            ("[Deduct 1 END (+1).]", 2), ("[Deduct 5 END (+5).]", 2),
            ("[Deduct 10 END (+10).]", 2), ("[Stop deducting.]", 2),
            ("(1 Gold Crown).]", 12)):  # sect142 weapon+8 toggles+arrows x10, sect151 arrow x1, sect155 sell x1
        chk(blob.count(frag) == want,
            f"R2 label fragment {frag!r} count {blob.count(frag)} (want {want})")

    # --- R3: print plurals, sect7 haggle-after-buy, sect155 sell-pool completeness --
    chk(blob.count("{paid219 == 1: Gold Crown | Gold Crowns}") == 1
        and blob.count("{paid346 == 1: Gold Crown | Gold Crowns}") == 1,
        "R3 _gold_spend singular form missing at sects219/346")
    chk("{gold - sg23 == 1: Gold Crown | Gold Crowns}" in sblob[23],
        "R3 _gold_gain conditional singular missing at sect23")
    chk("{gold - tg134 == 1: Gold Crown | Gold Crowns}" in sblob[134],
        "R3 _treasure_sale total conditional singular missing at sect134")
    chk(sblob[7].count("~ b21_bought7 = 0") == 1
        and sblob[7].count("~ b21_bought7 = 1") == 4
        and "+ {b21_bought7 == 0} [Do not wish to buy anything from this stall.]" in sblob[7],
        "R3 sect7 purchase-marker wiring drift (entry reset x1, buy marks x4, decline gate)")
    chk("[Sell your Bow (3 Gold Crowns).]" in sblob[155]
        and "[Sell your Kai Weapon (10 Gold Crowns).]" in sblob[155]
        and "~ b21_has_bow = 0" in sblob[155]
        and '~ b21_kai_weapon = ""' in sblob[155],
        "R3 sect155 Bow/Kai sell legs missing")
    chk(rules.count("Could not take") == 6,
        f"R3 kit refusal prints {rules.count('Could not take')} (want 6)")
    chk("function b21_gwm_can_undo" not in rules,
        "R3 b21_gwm_can_undo resurrected (want absent)")

    # --- qa_config FINAL locks --------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 23 and qacfg["expected_combat_blocks"] == 23
        and qacfg["expected_rnt_knots"] == 30, "qa expects drift (want 23/23/30)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES) and qacfg["expected_rnt_list"] == RNT_ALL,
        "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want [])")
    chk(qacfg["danger_choices"] == DANGER, "danger_choices drift vs P4 locks")
    chk(qacfg["notice_texts"] == {}, "notice_texts drift (want {})")
    chk(qacfg["mech_untodoed_allow"] == [40, 327] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want [40,327]/[])")
    chk(qacfg["readability_focus"] == [287, 150, 281, 235, 344, 1, 290, 232],
        "readability_focus drift")
    chk(qacfg["rnt_mix_skip"] == [] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [],
        "rnt skips drift (want []/[]/[]: no loud RNT shapes in B21)")
    chk(qacfg["directed_test"] == "b21_senior", "directed_test drift (want b21_senior)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 23, "knots": 23, "evAllow": 2, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0,
                               "ally": 0, "carry": 0, "temp": 5, "breath": 0, "oneround": 0,
                               "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 0}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == sorted(COMBAT_TUPLES), "mc_allow_midlow drift (want ALLOW23 == combat list)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")

    seen = set(patched) | set(skipped)
    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: audit checks={gen} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS all final-locks audits (gated96/combat23/RNT30/VAR137/media20)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
