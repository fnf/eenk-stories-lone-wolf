#!/usr/bin/env python3
"""P6 final audit + QA-GATE locks for Book 22 (idempotent).

Re-derived for B22 (Dec 11; see decisions.log p6-*/qa-*). Pattern
follows book21/tools/enrich_p6.py (B21 P6 + QA-GATE final form), with
every sect number/stat/cond re-censused from the post-P5 generated
chunks. PATCHES holds exactly ONE coded chunk change (sect174, see
below); everything else FAILS LOUD (exit 1) on any invariant break,
including the QA-GATE locks:

- Sect174 Blanket leg GATED at P6 (audit discharge of the P5
  documented-open flag): source sentence "If you possess a Blanket,
  turn to 216" is a sound possession gate -- the setter
  b22_has_blanket exists (VAR + sect57 shop buy sets it x1), the
  complement ->298 stays open. Sect170 Barrakeesh history leg stays
  OPEN documented (no visited setter exists in B22; cross-book
  history legs are ungated player-judgement choices in every prior
  book -- B03/B09/B10/B13-B20 precedent censused); P6 asserts both
  legs ungated so the disposition cannot drift silently.
- Structure: 350 knots / 531 sect diverts (531 distinct pairs) /
  orphans raw [1]; no-edge terminals 10 [9,27,44,158,162,236,303,
  316,321 death + 350 victory]; puzzle/finale edges 2->80, 107->120,
  80->15, 120->15, 15->350, 214->107/2 present; P2 readability
  splits x4.
- TODO total 0 in chunks AND raw chunk text AND rules.ink (held
  from P5; the two stale "TODO"-word comments -- enrich_p2 sect224
  note + rules elementalism VAR comment -- were reworded at P6 so
  the sweep is literally zero). Healing(0)=325 / healing(1)=25
  disjoint; Curing tick WIRED x325 (P3 capped tick x10/adventure;
  every healing(0) knot carries exactly one b22_curing_tick(0)).
- Combat25 exact tuples: plain combat() x25 (0 combat_temp callers
  -- B22 temp/named mods are conditional sect-side setters);
  evade (allow,evade_rounds)==(0,0) on all 25 (no in-combat evade
  in B22); immunity immune_mb arg ==1 exactly on Mindblast-only
  Tzoog x5 [19,74,122,169,224] + immune-to-all Nigumu-sa x2
  [67,166] (kai_immune setters, 7 total); NO all-but-Kai (B21 F2)
  family (0 setters); setters before the call: kai_immune x2,
  psychic_double x2 (Kholo 86/269), ignore_rounds sects11/96/131/
  176 (=1/2/1/1), unarmed_rounds sect105, force_unarmed Gaolers
  sects207/222, survive_rounds=2 sects106/245 (route ->215), Kai
  Weapon named deltas (Valiance +3 sects11/19/74/96/122/131/154/
  169/208/224/270; Ulnarias +4 / Spawnsmite +1 sects67/166),
  combat_cs_mod=-4 sect67 oxygen (GrandNexus==0 block); Alether
  offers x24 (every combat except potion-banned sect67, before
  the call); sect106 Bow-cleaved delete held.
- RNT38: roll_rnt() presence == expected list; band conds/divs
  exact x38 (temp roll / roll<SID> shapes; parity-odd sects
  8/12/37/128/202/311 lock their ==1/3/5/7/9 conds); roll-mod
  lines (+/- amounts) fragment-locked on the 19 mod sects; sect274
  GWM-Bow +5 with the arrow spend before the roll.
- END digit-loss dict exact (40 sects / 46 occ; R1 incl. sect208) + digit restores
  sect119 +6 / sect267 +3 + restore-to-original sects15/119/267
  (lw_end = lw_end_max); forced meals x8 (b22_require_meal +
  hunted/ate loud x8); gold pays 27 occ / 14 sects.
- Danger {2:303, 107:158, 133:236, 163:316, 292:27} exact (5
  ungated (Danger!) legs -> death terminals, P4 lock unmoved);
  notice {} held; gated87 cond dict exact (plain46 / superior3 /
  newdisc12 / bow9 / gold14 / itemmisc3 incl. the P6 sect174
  Blanket leg + R1 sect347/sects23-30-232 legs
  Blanket leg; superior = Assimilance + b22_is_superior() veteran
  legs sects24/175/254), gated->terminal 0, fully-gated knots {}
  exact (none in B22).
- Bow: gate legs x9 (canonical 3-term cond, no confiscated term --
  b22_bow_held() owns that), b22_use_arrow sects
  [74,165,233,274,306,343], GWM-Bow +5 RNT mod sect274 only,
  sect106 Bow-cleaved-in-two delete held; confiscation family:
  gear_confiscated setters sects52/148/210/228/345, retrieved
  sects45/81/187/234/302, weapons_confiscated sect221.
- Loud census exact (Took12/6, Left6/3, Leave17/17, Fired6/6,
  Starved8/8, Ate8/8, Hunted8/8, Restored3/3, Lost53/45, Paid27/14,
  Recorded9/7).
- Wizard (final audit, Senior + Veteran): Senior 5-of-16 quota +
  Veteran Superior 6-pick (LIST order exact), Senior GWM exactly
  1 / Veteran GWM exactly 2, CS RNT+25 / END RNT+30 x2ea + Gold
  RNT+20 x3, kit 5-of-10 in equipmnt order (new_character_new
  slice), NO kit_picks/armoury_pick in the veteran slice,
  pack_cap=10 x2, arrows=6 x2 (kit quiver + vet quiver Yes/No),
  Kai Weapon +5 base block + named-delta/combat_cs_mod/Talisman
  blocks in b22_effective_cs, survived assignment x3 clones,
  Seota tunnel choice + widened guards x2, Cowana tunnel choice
  x1 INERT parity (0 chunk setters), kai-ray guard x3 clones
  (unreachable: sun_prince >=11 vs quotas 5/6), VAR census
  165/163/90 (re-measured post-P5), full reset coverage
  (reset_gear+wiz_reset+sync_new_discs union), clear_combat_flags
  frags incl. P5 additions, Sommerswerd/Skarn/Platinum chunk
  setters 0 (series reset), inert-parity setters 0.
- Media44: 44 IMAGE lines (ill1..ill20 x1 each + small1..12
  reuses) / 32 distinct / all PNGs present nonempty + cover
  480x800; all frontmatter PNGs UNPACKED (0 IMAGE warrant; B21
  frontmatter precedent -- final disposition at P6).
- Labels: every choice label <=85 chars, 0 digit-leak labels.
- qa_config FINAL locks (QA-GATE): expects 25/25/38 + lists,
  orphan [], danger lock above/notice {}, mech allows []/[],
  readability focus [1,119,49,8], rnt skips []/[]/[] held (every
  RNT sect partitions clean), directed_test "directed_b22"
  (directed_b22 in shared tools/qa/qa_fuzz.py), MC enabled with
  mc_expect exact (blocks25/knots25/evAllow0/temp0/all-else 0) +
  mc_allow_midlow ALLOW25 == combat list + timeouts True / all
  other check flags False held, helm 0/0 (see decisions.log
  qa-mc-*).

Idempotent: PATCHES={174} applies once (marker // P6:), standalone
rerun patched=[] skipped=[174] with all audits stable.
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
BOOK22 = HERE.parent
FULL = BOOK22 / "build" / "full"
CHUNKS = book_paths(BOOK22).chunks
RULES = BOOK22 / "rules.ink"

MARKER = "// P6:"

PATCHES = {
    174: [("str",
           "+ [A Blanket.] **A Blanket.** -> sect216",
           "// P6: Blanket possession gate audit (source: If you possess a Blanket ->216; setter b22_has_blanket via sect57 shop buy; complement ->298 kept open)\n"
           "+ {b22_has_blanket == 1} [A Blanket.] **A Blanket.** -> sect216")],
}

NOEDGE_TERMS = [9, 27, 44, 158, 162, 236, 303, 316, 321, 350]
DANGER = {2: 303, 107: 158, 133: 236, 163: 316, 292: 27}
PUZZLE_EXTRA = {(2, 80), (107, 120), (80, 15), (120, 15), (15, 350)}

# sid -> (name, ecs, eend, immune_mb); all plain combat(), allow=ev=0.
COMBAT_TUPLES = {
    11: ("Zhürc", 51, 39, 0),
    19: ("Tzoog", 45, 30, 1),
    67: ("Nigumu-sa", 40, 50, 1),
    74: ("Tzoog", 48, 32, 1),
    86: ("Kholo", 40, 28, 0),
    89: ("Wrok’s Gate Guard", 30, 30, 0),
    96: ("Zhürc", 52, 40, 0),
    105: ("Looters", 34, 29, 0),
    106: ("Sesketera (with Medallion of Weaponskill)", 53, 42, 0),
    110: ("6 Wrok’s Henchmen", 38, 36, 0),
    122: ("Tzoog", 48, 32, 1),
    131: ("Zhürc", 50, 38, 0),
    154: ("Zhürc", 52, 40, 0),
    166: ("Nigumu-sa", 40, 50, 1),
    169: ("Tzoog", 48, 32, 1),
    176: ("Zhürc", 51, 39, 0),
    207: ("Citadel Gaolers", 36, 36, 0),
    208: ("Zhürc", 52, 40, 0),
    222: ("Citadel Gaolers", 36, 36, 0),
    224: ("Tzoog", 48, 32, 1),
    233: ("Looters", 34, 29, 0),
    245: ("Sesketera (with Medallion of Weaponskill)", 53, 42, 0),
    269: ("Kholo", 40, 28, 0),
    270: ("Zhürc", 52, 40, 0),
    340: ("6 Masama Street-thugs", 38, 36, 0),
}
TZOOOG = [19, 74, 122, 169, 224]
NIGUMU = [67, 166]
KHOLO = [86, 269]
IGNORE_ROUNDS = {11: 1, 96: 2, 131: 1, 176: 1}
VALIANCE_SECTS = [11, 19, 74, 96, 122, 131, 154, 169, 208, 224, 270]

RNT_ALL = [8, 12, 36, 37, 40, 47, 55, 63, 85, 91, 100, 111, 124, 128,
           129, 130, 142, 181, 189, 195, 202, 203, 214, 219, 227, 229,
           237, 248, 260, 263, 274, 294, 305, 311, 312, 313, 314, 337]
_PARITY = [("==", "1"), ("==", "3"), ("==", "5"), ("==", "7"), ("==", "9")]
RNT_BANDS = {
    8: (_PARITY, [291, 126]),
    12: (_PARITY, [243]),
    36: ([("<=", "4")], [211, 13]),
    37: (_PARITY, [243]),
    40: ([("<=", "5")], [241, 135]),
    47: ([("<=", "4")], [307, 266]),
    55: ([("<=", "5")], [44, 246]),
    63: ([("<=", "1"), ("<=", "6")], [162, 297, 256]),
    85: ([("<=", "4")], [311, 134]),
    91: ([("<=", "3"), ("<=", "6")], [28, 348, 231]),
    100: ([("<=", "4")], [25, 147]),
    111: ([("<=", "6")], [218, 91]),
    124: ([("<=", "4")], [341, 223]),
    128: (_PARITY, [243]),
    129: ([("<=", "3")], [9, 183]),
    130: ([("<=", "4")], [222, 81]),
    142: ([("<=", "4")], [132, 198]),
    181: ([("<=", "4")], [307, 266]),
    189: ([("<=", "4")], [133, 87]),
    195: ([("<=", "3")], [218, 91]),
    202: (_PARITY, [243]),
    203: ([("<=", "4")], [211, 13]),
    214: ([("<=", "4")], [107, 2]),
    219: ([("<=", "4")], [307, 266]),
    227: ([("<=", "4")], [208, 11]),
    229: ([("<=", "3")], [79, 199]),
    237: ([("<=", "5")], [241, 135]),
    248: ([("<=", "2")], [321, 261]),
    260: ([("<=", "4")], [304, 54]),
    263: ([("<=", "4")], [68, 161]),
    274: ([("<=", "8")], [106, 317]),
    294: ([("<=", "3")], [207, 175]),
    305: ([("<=", "4")], [241, 135]),
    311: (_PARITY, [102]),
    312: ([("<=", "4")], [202, 12]),
    313: ([("<=", "4")], [307, 266]),
    314: ([("<=", "4")], [337, 286]),
    337: ([("<=", "3"), ("<=", "7")], [309, 88, 10]),
}
# Roll-mod lines (roll<SID> = roll<SID> +/- n) fragment-locked per sect.
RNT_MODS = {
    40: ["+ 3"], 55: ["+ 3", "+ 2", "- 1"], 63: ["+ 1", "+ 2"],
    85: ["+ 2", "+ 1"], 91: ["+ 2"], 129: ["+ 2"], 130: ["+ 3"],
    142: ["+ 2"], 189: ["+ 3"], 227: ["+ 2", "- 1", "+ 1"],
    229: ["+ 2"], 237: ["+ 3"], 248: ["- 1"], 274: ["+ 5"],
    294: ["+ 2"], 305: ["+ 3"], 312: ["+ 2"], 314: ["+ 3"],
    337: ["+ 1", "+ 2", "+ 3"],
}

END_LOSSES = {10: [2], 12: [3, 5], 13: [1], 25: [3], 28: [6], 29: [2],
              37: [3, 5], 40: [2], 41: [4], 46: [3], 48: [3], 52: [3],
              79: [3], 82: [3], 88: [4], 90: [8], 93: [2], 115: [3],
              128: [3, 5], 132: [3], 135: [1], 147: [6], 148: [3],
              182: [3], 202: [4, 3, 5], 208: [4], 210: [2], 226: [2], 231: [2],
              241: [3], 256: [2], 266: [3], 285: [3], 297: [5],
              298: [1], 309: [8], 311: [4, 2], 323: [1], 341: [3],
              348: [4]}
END_RESTORES = {119: [6], 267: [3]}
MEAL_FORCED = [4, 38, 93, 101, 102, 171, 205, 244]
GOLD_PAY_SECTS = [21, 57, 61, 71, 83, 97, 99, 114, 124, 156, 188, 201,
                  259, 264]
BOW_GATE = ("b22_bow_held() == 1 and b22_has_quiver == 1 and "
            "b22_arrows >= 1")
BOW2_GATE = ("b22_bow_held() == 1 and b22_has_quiver == 1 and "
             "b22_arrows >= 2")  # R1: sect140 (dest sect247 looses two arrows)

# Gated-leg cond dict exact (87 legs: plain46/superior3/newdisc12/
# bow9/gold14/itemmisc3), re-censused from post-P5 chunks + the P6
# sect174 Blanket leg + R1 legs sect347 (plain) and sects23/30/232 (gold).
GATED_COND = {
    (18, 72): 'b22_has_gm(GrandPathsmanship) == 1',
    (20, 3): 'b22_has_gm(MagiMagic) == 1',
    (20, 151): 'b22_has_gm(KaiAlchemy) == 1',
    (20, 328): 'b22_has_gm(Assimilance) == 1',
    (23, 201): 'gold >= 2',
    (24, 234): 'b22_has_gm(Assimilance) == 1 and b22_is_superior() == 1',
    (24, 302): 'b22_has_gm(GrandNexus) == 1',
    (30, 264): 'gold >= 1',
    (35, 111): 'b22_has_gm(Telegnosis) == 1',
    (41, 19): 'b22_has_gm(KaiAlchemy) == 1',
    (41, 122): 'b22_has_gm(MagiMagic) == 1',
    (41, 169): 'b22_has_gm(KaiSurge) == 1',
    (43, 274): BOW_GATE,
    (46, 343): BOW_GATE,
    (50, 127): 'b22_has_gm(KaiAlchemy) == 1',
    (66, 188): 'gold >= 2',
    (71, 283): 'gold >= 5',
    (78, 322): 'b22_visited_bisutan == 1',
    (83, 315): 'gold >= 3',
    (87, 343): BOW_GATE,
    (90, 19): 'b22_has_gm(KaiAlchemy) == 1',
    (90, 122): 'b22_has_gm(MagiMagic) == 1',
    (90, 169): 'b22_has_gm(KaiSurge) == 1',
    (97, 315): 'gold >= 3',
    (113, 37): 'b22_has_gm(KaiSurge) == 1',
    (114, 29): 'gold >= 4',
    (126, 21): 'gold >= 10 and has_backpack == 1 and pack_used() < pack_cap and b22_has_nhang_doll == 0',  # R2 buy-toggle pack form
    (126, 99): 'gold >= 7 and has_backpack == 1 and pack_used() < pack_cap and b22_has_nhang_doll == 0',
    (133, 46): 'b22_has_gm(Deliverance) == 1',
    (138, 124): 'gold >= 2',
    (140, 247): BOW2_GATE,
    (145, 292): 'b22_has_gm(GrandPathsmanship) == 1',
    (146, 48): 'b22_has_elementalism == 1',
    (149, 335): 'b22_has_gm(Assimilance) == 1',
    (150, 233): BOW_GATE,
    (153, 117): 'b22_has_elementalism == 1',
    (155, 26): 'b22_has_gm(KaiAlchemy) == 1',
    (155, 193): 'b22_has_gm(MagiMagic) == 1',
    (156, 141): 'b22_has_gm(Deliverance) == 1',
    (173, 14): 'b22_has_bardsmanship == 1',
    (173, 327): 'b22_has_gm(KaiSurge) == 1',
    (174, 216): 'b22_has_blanket == 1',
    (175, 234): 'b22_has_gm(Assimilance) == 1 and b22_is_superior() == 1',
    (175, 302): 'b22_has_gm(GrandNexus) == 1',
    (177, 41): 'b22_has_gm(GrandNexus) == 1',
    (179, 318): 'b22_has_elementalism == 1',
    (196, 34): 'b22_has_gm(MagiMagic) == 1',
    (196, 251): 'b22_has_elementalism == 1',
    (196, 332): 'b22_has_gm(KaiAlchemy) == 1',
    (209, 185): 'b22_has_gm(KaiSurge) == 1',
    (209, 269): 'b22_has_bardsmanship == 1',
    (209, 346): 'b22_has_gm(AnimalMastery) == 1',
    (211, 188): 'gold >= 2',
    (213, 17): 'b22_has_gm(KaiAlchemy) == 1',
    (215, 75): 'b22_has_gm(KaiAlchemy) == 1',
    (220, 48): 'b22_has_elementalism == 1',
    (221, 279): 'b22_has_gm(KaiAlchemy) == 1',
    (230, 47): 'b22_has_gm(MagiMagic) == 1',
    (230, 165): BOW_GATE,
    (230, 313): 'b22_has_gm(KaiAlchemy) == 1',
    (232, 264): 'gold >= 1',
    (254, 96): 'b22_has_gm(Assimilance) == 1 and b22_is_superior() == 1',
    (254, 131): 'b22_has_gm(KaiAlchemy) == 1',
    (255, 70): 'b22_has_gm(MagiMagic) == 1',
    (255, 192): 'b22_has_gm(KaiAlchemy) == 1',
    (264, 159): 'b22_has_gm(Telegnosis) == 1',
    (264, 326): 'b22_has_gm(KaiAlchemy) == 1',
    (265, 65): 'b22_has_gm(GrandNexus) == 1',
    (265, 115): 'b22_has_gm(KaiSurge) == 1',
    (265, 182): 'b22_has_elementalism == 1',
    (267, 62): 'b22_has_elementalism == 1',
    (267, 240): 'b22_has_gm(KaiAlchemy) == 1',
    (267, 306): BOW_GATE,
    (275, 191): 'b22_has_gm(KaiAlchemy) == 1',
    (275, 329): 'b22_has_elementalism == 1',
    (280, 333): 'b22_has_siyen_crown == 1',
    (285, 336): 'b22_has_gm(KaiAlchemy) == 1',
    (289, 104): 'b22_has_herbmastery == 1',
    (291, 212): 'b22_has_herbmastery == 1',
    (296, 273): 'b22_has_gm(GrandPathsmanship) == 1',
    (300, 259): 'gold >= 6',
    (317, 75): 'b22_has_gm(KaiAlchemy) == 1',
    (322, 274): BOW_GATE,
    (338, 127): 'b22_has_gm(KaiAlchemy) == 1',
    (341, 188): 'gold >= 2',
    (347, 263): 'b22_has_gm(KaiAlchemy) == 1',
    (349, 74): BOW_GATE,
}

DANGER_LINES = {
    2: "+ [Incorrect or cannot answer (Danger!).] **Incorrect or cannot answer (Danger!).** -> sect303",
    107: "+ [Incorrect or cannot answer (Danger!).] **Incorrect or cannot answer (Danger!).** -> sect158",
    133: "+ [Do not possess Deliverance or choose not to use it (Danger!).] **Do not possess Deliverance or choose not to use it (Danger!).** -> sect236",  # R2 rename
    163: "+ [Offer him a bribe in return for your release (Danger!).] **Offer him a bribe in return for your release (Danger!).** -> sect316",
    292: "+ [Halt and turn to face your pursuers (Danger!).] **Halt and turn to face your pursuers (Danger!).** -> sect27",
}

LOUD_EXPECT = {r"\*\*Took": (12, 6), r"\*\*Left": (6, 3),
               r"\*\*Leave": (17, 17), r"\*\*Fired": (6, 6),
               r"\*\*Starved": (8, 8), r"\*\*Ate": (8, 8),
               r"\*\*Hunted": (8, 8), r"\*\*Restored": (3, 3),
               r"\*\*Lost": (53, 45), r"\*\*Paid": (27, 14),
               r"\*\*Recorded": (9, 7)}


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 22 first (then enrich_p1..p5)")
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
    raw_blob = "\n".join(tables.values())
    qa = _load_mod("b22_qa_config", BOOK22 / "qa_config.py")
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

    def call_pos(sid):
        m = re.search(r"->\s*combat\w*\(", sblob[sid])
        return m.start() if m else -1

    # --- Structure -------------------------------------------------------
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    pairs = [(s, int(m.group(1))) for s in tables for m in DIVERT_RE.finditer(sblob[s])]
    chk(len(pairs) == 531 and len(set(pairs)) == 531,
        f"diverts occ/distinct {len(pairs)}/{len(set(pairs))} (want 531/531)")
    inbound = {t for _s, t in pairs}
    chk(sorted(set(tables) - inbound) == [1], "orphans raw != [1]")
    noedge = sorted(s for s in tables if not divs_of(s))
    chk(noedge == NOEDGE_TERMS, f"no-edge terminals {noedge} (want {NOEDGE_TERMS})")
    for s, t in sorted(PUZZLE_EXTRA):
        chk(t in divs_of(s), f"puzzle/finale edge {s}->{t} missing")
    for sid in qacfg["readability_focus"]:
        chk(tables[sid].count("// P2: split long") >= 1,
            f"sect{sid} P2 split marker missing")
    chk(sum(counts.values()) == 0, f"TODO total {dict(counts)} (want 0)")
    chk("TODO" not in raw_blob, "raw chunk text contains TODO marker (want 0)")
    chk("TODO" not in rules, "rules.ink contains TODO marker (want 0)")

    # --- Combat25 + setters ------------------------------------------------
    chk(sorted(COMBAT_TUPLES) == qacfg["expected_combat_list"], "combat tuple census drift vs qa_config")
    for sid, (name, cs, en, immune) in sorted(COMBAT_TUPLES.items()):
        chk(f'-> combat("{name}", {cs}, {en}, 0, 0, {immune})' in sblob[sid],
            f"sect{sid} combat tuple drift ({name} {cs}/{en} immune={immune})")
    chk("combat_temp(" not in blob, "combat_temp caller present (want 0 in B22)")
    # evade: (0,0) on every call (no in-combat evade in B22)
    for sid in COMBAT_TUPLES:
        m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+)', sblob[sid])
        chk(m is not None and (int(m.group(1)), int(m.group(2))) == (0, 0),
            f"sect{sid} evade tuple drift (want (0,0))")
    immune_sids = sorted(s for s in COMBAT_TUPLES
                         if re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*1[,\)\ ]', sblob[s]))
    chk(immune_sids == sorted(TZOOOG + NIGUMU),
        f"immune_mb=1 call census drift {immune_sids} (want Tzoog x5 + Nigumu-sa x2 = 7)")
    chk("~ b22_allbutkai_immune = 1" not in blob, "allbutkai setter present (want 0: no B21-F2 family in B22)")
    # sect-side setters: census + before the call
    def setter_census(frag):
        return sorted(s for s in tables if frag in sblob[s])

    def setter_ok(sid, frag):
        return (sblob[sid].count(frag) >= 1
                and 0 <= sblob[sid].find(frag) < call_pos(sid))
    for sid in NIGUMU:
        chk(sblob[sid].count("~ b22_kai_immune = 1") == 1 and setter_ok(sid, "~ b22_kai_immune = 1"),
            f"sect{sid} kai_immune setter drift")
    for sid in KHOLO:
        chk(sblob[sid].count("~ b22_psychic_double = 1") == 1 and setter_ok(sid, "~ b22_psychic_double = 1"),
            f"sect{sid} psychic_double setter drift")
    chk(setter_census("~ b22_psychic_double = 1") == KHOLO, "psychic_double census drift (want Kholo [86,269])")
    for sid, n in sorted(IGNORE_ROUNDS.items()):
        frag = "~ b22_ignore_rounds = %d" % n
        chk(sblob[sid].count(frag) == 1 and setter_ok(sid, frag),
            f"sect{sid} ignore_rounds={n} setter drift")
    chk(setter_census("~ b22_ignore_rounds") == sorted(IGNORE_ROUNDS), "ignore_rounds census drift")
    chk(sblob[105].count("~ b22_unarmed_rounds = 1") == 1 and setter_ok(105, "~ b22_unarmed_rounds = 1"),
        "sect105 unarmed_rounds setter drift")
    for sid in (207, 222):
        chk(sblob[sid].count("~ b22_force_unarmed = 1") == 1 and setter_ok(sid, "~ b22_force_unarmed = 1"),
            f"sect{sid} force_unarmed setter drift (Gaolers)")
    for sid in (106, 245):
        chk(sblob[sid].count("~ b22_survive_rounds = 2") == 1 and setter_ok(sid, "~ b22_survive_rounds = 2"),
            f"sect{sid} survive_rounds=2 setter drift (Sesketera)")
        chk(divs_of(sid) == [215],
            f"sect{sid} survived routing divs {divs_of(sid)} (want [215] single continuation)")
    # Kai Weapon named deltas
    got_deltas = {}
    for sid in tables:
        vs = re.findall(r"b22_kai_named_delta\s*=\s*(-?\d+)", sblob[sid])
        if vs:
            got_deltas[sid] = [int(x) for x in vs]
    want_deltas = {s: [3] for s in VALIANCE_SECTS}
    want_deltas.update({67: [4, 1], 166: [4, 1]})
    chk(got_deltas == want_deltas, f"kai_named_delta census drift {got_deltas}")
    for sid in VALIANCE_SECTS:
        chk('{ b22_kai_weapon == "Valiance":' in sblob[sid]
            and setter_ok(sid, "~ b22_kai_named_delta = 3"),
            f"sect{sid} Valiance named block drift")
    for sid in NIGUMU:
        chk('{ b22_kai_weapon == "Ulnarias":' in sblob[sid]
            and '{ b22_kai_weapon == "Spawnsmite":' in sblob[sid]
            and setter_ok(sid, "~ b22_kai_named_delta = 4"),
            f"sect{sid} Nigumu-sa named blocks drift")
    chk(sblob[67].count("~ b22_combat_cs_mod = -4") == 1
        and "{ b22_has_gm(GrandNexus) == 0:" in sblob[67]
        and setter_ok(67, "~ b22_combat_cs_mod = -4"),
        "sect67 oxygen combat_cs_mod=-4 block drift")
    chk(setter_census("~ b22_combat_cs_mod") == [67], "combat_cs_mod census drift (want sect67 only)")
    # Alether offers: every combat except potion-banned sect67, before the call
    alether_sects = setter_census("-> b22_offer_alether ->")
    chk(alether_sects == [s for s in sorted(COMBAT_TUPLES) if s != 67],
        f"Alether offer census drift {alether_sects} (want combat25 minus sect67 = 24)")
    for sid in alether_sects:
        chk(sblob[sid].count("-> b22_offer_alether ->") == 1
            and setter_ok(sid, "-> b22_offer_alether ->"),
            f"sect{sid} Alether offer not 1x-before-call")
    # sect106 Bow-cleaved delete (B22 bow-loss analogue)
    chk("~ b22_has_bow = 0" in sblob[106] and "Bow cleaved in two (deleted)." in sblob[106],
        "sect106 Bow-cleaved delete drift")

    # --- RNT38 ---------------------------------------------------------------
    roll_sects = sorted(s for s in tables if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL and roll_sects == qacfg["expected_rnt_list"],
        "roll_rnt census drift (want RNT38 == expected_rnt_list)")
    for sid, (conds, divs) in sorted(RNT_BANDS.items()):
        got_conds = re.findall(r"(?:roll|pick|tot)\d*\s*(<=|>=|>|<|==)\s*(\d+)", sblob[sid])
        chk(got_conds == conds and divs_of(sid) == divs,
            f"sect{sid} RNT band drift conds={got_conds} divs={divs_of(sid)} (want {conds} {divs})")
    for sid, mods in sorted(RNT_MODS.items()):
        for mfrag in mods:
            chk(f"~ roll{sid} = roll{sid} {mfrag}" in sblob[sid],
                f"sect{sid} RNT roll-mod {mfrag} drift")
    chk("{ lw_end <= 10:" in sblob[55] and "{ lw_end <= 14:" in sblob[227]
        and "{ lw_end >= 15:" in sblob[227] and "{ lw_end <= 8:" in sblob[248],
        "RNT END-mod conds drift (sects55/227/248)")
    chk(sblob[274].find("b22_use_arrow()") < sblob[274].find("roll_rnt()"),
        "sect274 arrow spend not before RNT roll")
    chk("{ b22_gwm_bow() == 1:" in sblob[274], "sect274 GWM-Bow +5 gate drift")

    # --- END losses / restores / meals / gold ---------------------------------
    got_losses = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", sblob[sid])]
        if ll:
            got_losses[sid] = ll
    chk(got_losses == END_LOSSES,
        f"digit END-loss dict drift (got {len(got_losses)} sids, want 40 sects/46 occ)")
    got_restores = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*\+\s*(\d+)", sblob[sid])]
        if ll:
            got_restores[sid] = ll
    chk(got_restores == END_RESTORES,
        f"digit END-restore dict drift (got {got_restores}, want sect119 +6 / sect267 +3)")
    chk(setter_census("~ lw_end = lw_end_max") == [15, 119, 267],
        "restore-to-original sect census drift (want [15,119,267])")
    for sid in MEAL_FORCED:
        chk(sblob[sid].count("= b22_require_meal()") == 1, f"sect{sid} forced-meal call != 1x")
        chk("**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" in sblob[sid],
            f"sect{sid} hunted loud print drift")
        chk("**Ate 1 Meal. Meals: {meals}.**" in sblob[sid] or "**Ate 1 Meal." in sblob[sid],
            f"sect{sid} ate loud print drift")
    chk(sorted(s for s in tables if "b22_pay_gold(" in sblob[s]) == GOLD_PAY_SECTS,
        "gold-pay sect census drift (want 14 sects)")
    chk(sum(sblob[s].count("b22_pay_gold(") for s in tables) == 27,
        "gold-pay occ != 27")

    # --- Danger / gated87 -------------------------------------------------------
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
    chk(len(GATED_COND) == 87, "GATED_COND table != 87 (internal census bug)")
    chk(got_cond == GATED_COND, "generated gated87 cond dict drift vs GATED_COND")
    chk(all(t not in NOEDGE_TERMS for _s, t in got_cond),
        "gated leg into a no-edge terminal (want 0)")
    fully_gated = sorted(s for s, ch in all_choices.items()
                         if ch and all(c is not None for c, _t in ch))
    chk(fully_gated == [], f"fully-gated knots {fully_gated} (want [] in B22)")
    for sid, tgt in DANGER.items():
        chk(tgt in divs_of(sid)
            and not any(c is not None and tt == tgt for c, tt in all_choices[sid]),
            f"danger leg {sid}->{tgt} gated/missing (want ungated)")
        chk(DANGER_LINES[sid] in tables[sid], f"sect{sid} danger leg line drift")
    # sect170 documented-open lock: both legs ungated (no visited setter;
    # cross-book history legs stay player-judgement open, P6 audit)
    chk(all(c is None for c, _t in all_choices[170]) and divs_of(170) == [39, 253],
        "sect170 Barrakeesh history legs drift (want both ungated, documented-open)")
    chk(sblob[57].count("~ b22_has_blanket = 1") == 1,
        "sect57 Blanket shop setter != 1x (sect174 gate soundness)")

    # --- Bow + confiscation -------------------------------------------------------
    chk(sorted(s for s in tables if "b22_use_arrow()" in sblob[s]) == [74, 165, 233, 274, 306, 343],
        "b22_use_arrow caller census drift")
    chk(setter_census("b22_bow_held()") == [43, 46, 87, 140, 150, 230, 267, 322, 349],
        "bow-gate sect census drift (want 9 legs)")
    for sid in (52, 148, 210, 228, 345):
        chk("~ b22_gear_confiscated = 1" in sblob[sid], f"sect{sid} gear-confiscated setter drift")
    for sid in (45, 81, 187, 234, 302):
        chk(sblob[sid].count("**Confiscated equipment retrieved (asterisks erased).**") == 1,
            f"sect{sid} confiscated-retrieved print drift")
    chk("~ b22_weapons_confiscated = 1" in sblob[221], "sect221 weapons-confiscated setter drift")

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
        ("{6 - LIST_COUNT(grand_master)}", 1),
        ("Grand Weaponmastery: choose 1 weapon (Senior mastery)", 1),
        ("{1 - LIST_COUNT(b22_gwm)}", 1),
        ("{2 - LIST_COUNT(b22_gwm)}", 1),
        ("LIST_COUNT(b22_gwm) >= 2", 1),
        ("kit_picks >= 5", 1),
        ("choose 5 items, only two of which may be Weapons", 1),
        ("~ pack_cap = 10", 2),
        ("~ b22_arrows = 6", 2),
        ("roll_rnt() + 25", 2), ("roll_rnt() + 30", 2), ("roll_rnt() + 20", 3),
        ("function b22_curing_tick", 1),
        ("b22_curing_used >= 10", 1),
        ("-> b22_offer_laumspur ->", 2),
        ("[Use Kai-ray.]", 3),
        ("foe_end = foe_end - 15", 3),
        ("[Swallow Cowana dose.]", 1),
        ("[Use Pouch of Seota Dust.]", 1),
        ("laumspur <= 0 and b22_cowana <= 0 and b22_has_seota_dust == 0", 2),
        ('~ combat_result = "survived"', 3),
        ('{ b22_kai_weapon != "" and b22_force_unarmed == 0:\n    ~ cs = cs + 5\n}', 1),
        ("{ b22_kai_named_delta != 0 and b22_force_unarmed == 0:", 1),
        ("{ b22_combat_cs_mod != 0:", 1),
        ("{ b22_has_talisman_defiance == 1:\n    ~ cs = cs + 2\n}", 1),
        ("[Broadsword (Weapons)]", 0),
    ]:
        chk(rules.count(frag) == want, f"rules fragment {frag!r} count {rules.count(frag)} (want {want})")
    ray_guard = ("+ { b22_is_sun_prince() == 1 and b22_has_gm(KaiSurge) == 1 and "
                 "b22_kai_ray_used == 0 and lw_end > 10 and b22_kai_immune == 0 }")
    chk(rules.count(ray_guard) == 3, "kai-ray guard fragment != 3 clones (unreachable at quotas 5/6)")
    chk("Sommerswerd" not in blob, "chunks Sommerswerd hits present (want 0: series reset)")
    chk("~ b22_has_skarn_ska = 1" not in blob and "~ b22_has_platinum_amulet = 1" not in blob,
        "Skarn/Platinum chunk setter present (want 0: series reset)")
    chk("~ b22_guardian_double = 1" not in blob and "~ b22_twohand_gate = 1" not in blob
        and "~ b22_ray_only = 1" not in blob and "~ b22_allbutkai_immune = 1" not in blob
        and "~ b22_has_cowana = 1" not in blob,
        "inert-parity setter present in chunks (want 0; Cowana tunnel inert in B22)")
    chk("b22_has_cowana" not in blob, "chunk Cowana toggle present (want 0 in B22)")
    _vet = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    chk("kit_picks" not in _vet and "armoury_pick" not in _vet,
        "veteran slice contains kit repick (want none: NO new kit selection)")
    chk("~ veteran_mode = 1" in _vet and "~ b22_visited_bisutan = 1" in _vet,
        "veteran entry setters drift")
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    kit_labels = ["[Quarterstaff (Weapons)]", "[Bow (Weapons)]",
                  "[Quiver (6 Arrows, Special)]", "[Flute (Backpack)]",
                  "[Dagger (Weapons)]", "[Sword (Weapons)]", "[2 Meals]",
                  "[Rope (Backpack)]", "[Laumspur Potion (1 dose)]",
                  "[Axe (Weapons)]"]
    kit_pos = [_new_slice.find(x) for x in kit_labels]
    chk(all(p >= 0 for p in kit_pos) and kit_pos == sorted(kit_pos),
        f"kit 5-of-10 equipmnt order drift {kit_pos}")
    nvar = len(re.findall(r"^VAR ", rules, re.M))
    nb22 = len(re.findall(r"^VAR b22_", rules, re.M))
    nb22has = len(re.findall(r"^VAR b22_has_", rules, re.M))
    chk((nvar, nb22, nb22has) == (165, 163, 90), f"VAR census {nvar}/{nb22}/{nb22has} (want 165/163/90)")
    _rg = rules[rules.find("=== function b22_reset_gear() ==="):rules.find("=== function b22_wiz_weapons_total() ===")]
    for v in sorted(set(re.findall(r"VAR (\w+)", rules))):
        if v.startswith("b22_") or v in ("grand_master", "retained"):
            chk((("~ %s =" % v) in _rg), f"VAR {v} not reset in reset_gear+wiz_reset+sync union")
    _clr_start = rules.find("=== function b22_clear_combat_flags() ===")
    _clr = rules[_clr_start:_clr_start + 3000]
    for frag in ("~ b22_psi_immune = 0", "~ b22_kai_immune = 0", "~ b22_ray_only = 0",
                 "~ b22_allbutkai_immune = 0", "~ b22_alether_active = 0",
                 "~ b22_kai_named_delta = 0", "~ b22_combat_cs_mod = 0",
                 "~ b22_survive_rounds = 0", "~ b22_kai_ray_used = 0",
                 "~ b22_force_unarmed = 0", "~ b22_unarmed_rounds = 0",
                 "~ b22_psychic_double = 0", "~ b22_ignore_rounds = 0",
                 "~ b22_somm_barred = 0", "~ b22_twohand_gate = 0"):
        chk(frag in _clr, f"clear_combat_flags missing {frag}")
    chk(rules.count("~ b22_kai_ray_used = 0") >= 5,
        "kai_ray_used resets <5 (want clear + 3 clone entries + wiz_reset)")

    # --- Curing wired (P3) ------------------------------------------------------------
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in tables)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in tables)
    ntick = blob.count("~ b22_curing_tick(0)")
    chk((h0, h1, ntick) == (325, 25, 325), f"healing/curing census {h0}/{h1}/{ntick} (want 325/25/325)")
    for sid in tables:
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b22_curing_tick(0)") == want, f"sect{sid} curing tick count drift")

    # --- Media44 + frontmatter disposition ----------------------------------------------
    p4mod = _load_mod("b22_enrich_p4", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20 and len(p4mod.INSERT_MAP) == 24, "media map census drift (want 20+24=44)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 44 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 44/32)")
    chk(set(img_lines) == ({"ill%d.png" % i for i in range(1, 21)}
                           | {"small%d.png" % i for i in range(1, 13)}),
        "IMAGE set != ill1..20+small1..12 (frontmatter PNG leaked in / inline missing)")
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

    # --- R2 textual locks (R1 fixes + R2 fixes had no lock in either QA layer) ---
    chk("b22_has_nhang_doll == 0" in sblob[126] and "pack_used() < pack_cap" in sblob[126],
        "sect126 doll legs lost R2 pack/not-held form")
    _offer = rules.split("=== b22_offer_laumspur ===")[1].split("=== b22_offer_alether ===")[0]
    chk(_offer.count("{ b22_gear_confiscated == 1 and b22_has_seota_dust == 0:") == 2,
        "offer knot gear guards != entry+loop mirrored x2 (R2 Seota)")
    chk(_offer.count("{ b22_all_confiscated == 1:") == 2,
        "offer knot all-confiscated guards != x2 unconditional (R2 Seota)")
    chk("+ { b22_has_seota_dust == 1 and b22_all_confiscated == 0 }" in _offer,
        "Seota choice lost all-confiscated gate (R2)")
    chk("named_sub" in rules, "Kholo named_sub narrowing lost (R1)")
    _packseg = rules.split("=== function pack_used() ===")[1].split("===")[0].split("// P2(B22)")[0]
    chk("iron_key" not in _packseg and "nhang_doll" in _packseg,
        "pack_used() Iron Key phantom slot back / Nhang Doll slot lost (R1/R2)")
    chk("pre223gold" in sblob[223] and "lost {pre223gold}" in sblob[223],
        "sect223 pre-gold snapshot print lost (R1)")
    chk("Gained {gold - tg7} of 9 (3 Gold Crowns and 6 Nobles)" in sblob[7]
        and "Gained {gold - tg206} of 8 (8 Nobles)" in sblob[206],
        "sect7/206 loot prints not actual-of-nominal (R2)")
    chk("~ b22_arrows = 0" in sblob[164] and "~ b22_arrows = 0" in sblob[223],
        "quiver sell/erase arrows=0 strand lost at sect164/223 (R2)")
    for _lab in ("Kutyan Emerald", "Temujun's Ring", "Iron Skull"):
        chk(_lab in sblob[164] and _lab in sblob[223],
            f"special pool label {_lab} missing at sect164/223 (R1 alignment)")
    _clear = "{ b22_has_gm(GrandWeaponmastery) == 0:"
    _ci = [m.start() for m in re.finditer(re.escape(_clear), rules)]
    chk(len(_ci) == 2 and _ci[0] < rules.find("{ LIST_COUNT(grand_master) >= 6:", _ci[0])
        and _ci[1] < rules.find("{ LIST_COUNT(grand_master) >= 5:", _ci[1]),
        "stale-GWM clear not before both quota diverts (R1)")
    for _g in ("[Do not.]", "[Choose not to use it.]", "[Choose not to use them.]",
               "[Choose not to use any of them.]", "[Buy the man an ale.]", "[Buy some food and ale.]"):
        chk(blob.count(_g) == 0, f"generic label {_g} back in built ink (R2 sweep)")
    chk(blob.count("[Do not possess a Bow shot or choose not to fire your Bow.]") == 7,
        "bow complement form count != 7 (R2 sweep)")
    chk("Do not possess Deliverance or choose not to use it (Danger!)." in sblob[133],
        "sect133 Danger complement rename lost (R2)")

    # --- R3 textual locks (rename texts + R1/R2 behaviour fixes QA gaps) ---
    _R1_LABEL_LOCKS = [
        (18, 'Do not possess Grand Pathsmanship or choose not to use it.'),
        (35, 'Do not possess Telegnosis or choose not to use it.'),
        (145, 'Do not possess Grand Pathsmanship or choose not to use it.'),
        (149, 'Do not possess Assimilance or choose not to use it.'),
        (153, 'Do not possess Elementalism or choose not to use it.'),
        (156, 'Do not possess Deliverance or choose not to use it.'),
        (179, 'Do not possess Elementalism or choose not to use it.'),
        (213, 'Do not possess Kai-alchemy or choose not to use it.'),
        (215, 'Do not possess Kai-alchemy or choose not to use it.'),
        (221, 'Do not possess Kai-alchemy or choose not to use it.'),
        (280, 'Do not possess the Siyen Crown or decline it.'),
        (289, 'Do not possess Herbmastery or choose not to use it.'),
        (291, 'Do not possess Herbmastery or choose not to use it.'),
        (296, 'Do not possess Grand Pathsmanship or choose not to use it.'),
        (317, 'Do not possess Kai-alchemy or choose not to use it.'),
        (347, 'Do not possess Kai-alchemy or choose not to use it.'),
        (20, 'Use Assimilance.'),
        (20, 'Use Kai-alchemy.'),
        (20, 'Use Magi-magic.'),
        (24, 'Use Grand Nexus.'),
        (196, 'Use Kai-alchemy.'),
        (196, 'Use Elementalism.'),
        (196, 'Use Magi-magic.'),
        (220, 'Use Elementalism.'),
        (264, 'Use Telegnosis.'),
        (264, 'Use Kai-alchemy.'),
        (267, 'Use Kai-alchemy.'),
        (267, 'Use Elementalism.'),
        (275, 'Use Elementalism.'),
        (275, 'Use Kai-alchemy.'),
        (66, 'Do not have two Nobles, or choose not to pay for the crossing.'),
        (211, 'Do not have two Nobles, or choose not to pay for the crossing.'),
        (341, 'Do not have two Nobles, or choose not to pay for the crossing.'),
        (254, 'No Assimilance of Superior rank, no Kai-alchemy, or decline them.'),
        (78, 'Have not visited Bisutan, or choose not to go there.'),
        (138, 'Enter the tavern (pay two Nobles).'),
        (126, 'Buy the doll but would first like to barter (pay seven Gold Crowns).'),
    ]
    chk(all(("[%s]" % _nl) in sblob[_sid] for _sid, _nl in _R1_LABEL_LOCKS),
        "R1 rename label text lost in a sect knot (R3 lock)")
    chk(all(("[%s]" % _nl) in sblob[_sid] for _sid, _nl in (
        (114, "Buy a Meal here (pay four Nobles)."),
        (140, "Fire your Bow (two Arrows)."),
        (24, "No Assimilance of Superior rank, no Grand Nexus, or decline them."),
        (175, "No Assimilance of Superior rank, no Grand Nexus, or decline them."),
        (230, "No Bow shot, Magi-magic, or Kai-alchemy, or decline them."),
        (267, "No Bow shot, Kai-alchemy, or Elementalism, or decline them."))),
        "R2 rename label text lost (sects114/140/24/175/230/267, R3 lock)")
    chk(all(("[%s]" % _nl) in sblob[_sid] for _sid, _nl in (
        (170, "Have not visited Barrakeesh in a previous Lone Wolf New Order adventure."),
        (66, "Pay two Nobles for the crossing."),
        (211, "Pay two Nobles for the crossing."),
        (341, "Pay two Nobles for the crossing."),
        (278, "Leave the trader.")))
        and blob.count("[Not.]") == 0
        and blob.count("[Can afford the price of the crossing.]") == 0
        and blob.count("[Leave after selling.]") == 0,
        "R3 rename label text lost / old generic label back (R3)")
    _ale = rules.split("=== b22_offer_alether ===")[1].split("=== combat_temp")[0]
    chk(_ale.count("{ b22_gear_confiscated == 1:") == 1
        and _ale.count("{ b22_all_confiscated == 1:") == 1,
        "Alether offer confiscation guards lost (R1 fix unlocked until R3)")
    chk("~ base = base + named_sub" in rules,
        "Kholo double narrowed step lost (R1 fix, R3 fragment lock)")
    _offseg = rules.split("=== function b22_has_offerable_special() ===")[1].split("===")[0]
    chk(all(("b22_has_%s == 1" % _v) in _offseg for _v in (
        "silver_clasp", "leonghi_scroll", "emerald_medallion", "seota_dust",
        "talisman_defiance", "eye_lhaz", "crystal_prism", "iron_key",
        "siyen_crown", "kutyan_emerald", "temujun_ring", "iron_skull", "quiver")),
        "offerable-special helper term lost (R1 Iron Skull alignment, R3 lock)")
    _losepack = rules.split("=== function b22_lose_one_pack_item() ===")[1].split("===")[0]
    chk("iron_key" not in _losepack,
        "Iron Key back in pack loss pool (R1 removal, R3 lock)")
    _losew = rules.split("=== function b22_lose_one_weapon() ===")[1].split("=== function b22_has_offerable_special() ===")[0]
    chk("b22_has_bow == 1" in _losew and "b22_has_silver_bow == 1" in _losew
        and '~ b22_lost_item = "Bow"' in _losew
        and '~ b22_lost_item = "Silver Bow"' in _losew
        and '~ b22_lost_item = "Bone Sword"' in rules,
        "Bow/Silver Bow weapon-pool branches or Bone Sword display lost (R3)")
    chk("b22_lose_one_pack_no_meal" not in rules
        and "b22_lose_one_pack_item()" in sblob[164]
        and "b22_weapons_total() > 0" in sblob[164]
        and "pack_used() > 0" in sblob[164],
        "sect164 sale gates/pool drift (R3 Bow + Meals fixes)")
    chk("Laumspur {laumspur} doses, Seota Dust" in rules
        and "Cowana {b22_cowana} doses" not in rules,
        "offer header Cowana segment back (R3)")

    # --- R5/tunnel-sweep: tunnel-return crash lock (B22) -------------------------
    # Sect knots are entered by normal divert; a bare ->-> (tunnel return)
    # in a sect-knot gather pops an empty frame stack. Exit branches now
    # fall through their "-" gather; the chunk count must stay 0.
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep crash lock)")

    # --- qa_config FINAL locks --------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 25 and qacfg["expected_combat_blocks"] == 25
        and qacfg["expected_rnt_knots"] == 38, "qa expects drift (want 25/25/38)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES) and qacfg["expected_rnt_list"] == RNT_ALL,
        "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want [])")
    chk(qacfg["danger_choices"] == DANGER, "danger_choices drift vs P4 locks")
    chk(qacfg["notice_texts"] == {}, "notice_texts drift (want {})")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [1, 119, 49, 8],
        "readability_focus drift")
    chk(qacfg["rnt_mix_skip"] == [] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [],
        "rnt skips drift (want []/[]/[]: every RNT sect partitions clean)")
    chk(qacfg["directed_test"] == "directed_b22", "directed_test drift (want directed_b22)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 25, "knots": 25, "evAllow": 0, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0,
                               "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0,
                               "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 0}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == sorted(COMBAT_TUPLES), "mc_allow_midlow drift (want ALLOW25 == combat list)")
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
    print("p6: PASS all final-locks audits (gated87/combat25/RNT38/VAR165/media44)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
