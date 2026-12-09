#!/usr/bin/env python3
"""P11 review3 (audit-only invariants) for Book 12.

Audit-only pass (B11-P11 pattern re-derived): no markers emitted, no
logic/divert change. FAILS LOUD (exit 1) on any invariant break.

Invariants checked (section/stat numbers + code fragments only):
- Takes loud + nets + diverts (25 take frags / 20 distinct sids incl. forced specials, sect308 Key/Cube R3,
  wearables, Helshezag, Adgana dose) + sect79 armoury distinct
  (Sword/Dagger offers + Bow + Quiver + capped arrows) + Leave nets.
- Divert preservation: every current sect->sect target is in the
  ingest link graph distinct-pair set for that sid (0 invented
  diverts); sect220 coded single ->280 kept (route-prose dedupe).
- Vet carry checks (rules toggles/steppers/rank) + kit arrow counts.
- Meals Hunt6/plain2 + Gnallia fallback (both require fns).
- Curing tick 285 xor heal-post 65 (disjoint, counts exact).
- Timed-win 7 thresholds + win_branch 6 / temp-record 1 (sect8);
  threshold 0 / capped 0; evade 9 allow+rounds parity.
- Combat tallies 47 plain/12 temp/6 win_branch = 65; RNT 40 rolls;
  Bow-RNT missile 5 (99/107/135/186/324).
- Dead-flag clears: combat clear fn (adgana bonus/venom/psychic/
  helshezag) + Adgana bonus spent at exits (rules count>=3).
- Forbidden-dead VARs (Medal/rings/Vashna/Fireseed): VARs present,
  no takes, no Vet toggles (0-safe closed-but-present routes kept).
- Danger16 intact post-gating (legs ungated-coded + Danger! +
  qa_config danger dict 15 knots/16 legs exact).
- Smalls 22 placements/12 uniques + 20 illN intact (P6 markers).
- MC ALLOW22 still valid (qa_config mc_expect/mc_allow exact +
  tallies above match; combat structure unchanged at P9-P11).
- P9/P10 preserved spot-checks + loud18 + sect61 stake>=10 verdict (R1) +
  scoped vague-label sweep on P9/P10 legs.
- R2: sect317 armoury distinct (weapons/Bow/arrows/Rope/Herbs) + rank-honest
  labels 10/29/200 + capped Arrows labels (no numeral) + wizard stale clears
  (New reroll circle revert, Vet No Rope/Laumspur) + sect268 perm Psi cost x3.
- R3: sect88 Hels perm + sect107 refund + sect145 pick gate + sect50 restore +
  sect13/183 loud18 + sect308 offers + sect317 quiver-set + sect314 Medal label +
  perm dead-guards x3 + Fireseed header resets x3.
- Fully-gated knots exactly {12, 61, 314} (12: bow-invariant via gated
  60 entry; 61: R1 stake-invariant via gated 184 entry; 314: source all-gated P2 ruling).

Idempotent: PATCHES empty (audit-only), rerun clean.
Fails loudly (exit 1) if any invariant missing.
"""
import csv
import importlib.util
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks
RULES = BOOK12 / "rules.ink"
INGEST_GRAPH = BOOK12 / "ingest_output" / "link_graph.tsv"

# R: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P11:"

PATCHES = {}

LOUD_FIXED = {9: 3, 12: 2, 16: 3, 42: 4, 44: 6, 53: 3, 67: 3, 136: 4,
              220: 2, 226: 3, 237: 1, 244: 4, 267: 8, 276: 3, 288: 2, 333: 4, 13: 5, 183: 4}
DANGER = {(25, 208), (54, 40), (56, 208), (120, 38), (121, 331), (141, 40),
          (176, 208), (176, 340), (190, 208), (193, 208), (210, 345),
          (233, 73), (252, 132), (306, 3), (320, 19), (344, 277)}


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
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
                              draft_hint="run draft.py --book 12 first")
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
    blob = "".join(tables.values())

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # Takes audit (loud + divert present).
    takes = [
        (52, "Took 20 Kika. Kika:"), (63, "Wearing Kagonite Chainmail. +3 CS +1 END."),
        (79, "Took Quiver (Special)."), (79, "Took {sp79} Arrows."),
        (93, "Gnallia Meals (+2 END each)"), (139, "Took Tobacco (Backpack)."),
        (159, "Took Bronin Vest (Special, worn)."), (159, "Took Silver Bracers (Special, worn)."),
        (166, "Took Crystal Explosive (Special)."), (179, "Took Black Cube (Backpack)."),
        (187, "Took Zejar-dulaga (Special, Quiver)."), (228, "Took 40 Kika. Kika:"),
        (229, "Took Golden Amulet (Special)."), (235, "Took Green Mask (Special)."),
        (240, "Took Helshezag (Special)."), (271, "Took {sp271} Arrows."),
        (282, "Took Korlinium Scabbard (Special)."), (310, "Took 60 Kika. Kika:"),
        (322, "Took Pipe (Backpack)."), (145, "Took Dose of Adgana (Special pocket)."),
        (317, "Took Pouch of Herbs (Backpack)."), (317, "Took Rope (Backpack)."),
        (317, "Take this magical chainmail vest."),
        (308, "Took Black Key (Backpack)."), (308, "Took Black Cube (Backpack)."),
    ]
    for sid, frag in takes:
        k = tables.get(sid, "")
        chk(frag in k, f"sect{sid} take loud missing ({frag})")
        chk("-> sect" in k, f"sect{sid} divert missing (take knot)")
    for sid in (79, 271):
        chk("[Leave it.]" in tables.get(sid, ""), f"sect{sid} Leave net missing")
    k79 = tables.get(79, "")
    for frag in ("b12_offer_weapon(Sword)", "b12_offer_weapon(Dagger)", "b12_offer_bow",
                 "Took Quiver (Special).", "sect200"):
        chk(frag in k79, f"sect79 armoury missing ({frag})")
    k271 = tables.get(271, "")
    for frag in ("b12_offer_weapon(Sword)", "b12_offer_weapon(Axe)", "b12_offer_bow"):
        chk(frag in k271, f"sect271 offers missing ({frag})")
    k317 = tables.get(317, "")
    for frag in ("b12_offer_weapon(Sword)", "b12_offer_weapon(Axe)",
                 "b12_offer_weapon(Dagger)", "b12_offer_bow", "Take Arrows.",
                 "Took Pouch of Herbs (Backpack).", "sect63", "sect188"):
        chk(frag in k317, f"sect317 armoury missing ({frag})")
    # Divert preservation vs ingest graph (distinct pairs).
    if not INGEST_GRAPH.exists():
        errors.append("ingest link_graph.tsv missing (run ingest first)")
    else:
        raw = {}
        with INGEST_GRAPH.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                try:
                    raw.setdefault(int(row["from"]), set()).add(int(row["to"]))
                except (KeyError, ValueError):
                    continue
        bad = []
        for sid, txt in tables.items():
            cur = {int(x) for x in re.findall(r"->\s*sect(\d+)", txt)}
            extra = cur - raw.get(sid, set())
            if extra:
                bad.append((sid, sorted(extra)))
        gen += 1
        if bad:
            errors.append(f"diverts not in ingest graph (invented?): {bad[:10]}")
        # sect220: raw 8 outbound/6 distinct are route-prose links; coded form is the
        # single documented ->280 kept (P1 dedupe + P2 footnote6 ruling, no divert invented).
        chk({int(x) for x in re.findall(r"->\s*sect(\d+)", tables.get(220, ""))}
            == {280}, "sect220 target set changed (want documented single {280})")
    # Vet carry audit (rules toggles/steppers/rank).
    for frag in ("Veteran: carry up to 2 weapons", "Veteran: carry Bow?",
                 "Veteran: carry Quiver", "Veteran: carry Sommerswerd?",
                 "Veteran: carry Firesphere?", "Veteran: carry Shield?",
                 "carry Silver Helm?", "Veteran: carry Backpack?",
                 "Veteran: carry Rope?", "Veteran: carry Laumspur Potion?",
                 "Veteran: carry Lantern?", "Veteran: set Meals",
                 "Veteran: set COMBAT SKILL", "Veteran: set base ENDURANCE",
                 "Veteran: set carried Gold", "choose 9 Magnakai",
                 "Veteran hero ready."):
        chk(frag in rules, f"rules.ink Vet carry missing ({frag!r})")
    chk(rules.count("b12_arrows = 6") >= 2, "rules.ink kit/Vet arrows=6 count <2")
    chk("LIST_COUNT(magnakai) >= 9" in rules, "rules.ink Archmaster helper missing")
    # R2 wizard stale-state clears + sect268 perm Psi cost.
    chk(rules.count("b12_revert_circle_end()") >= 5,
        "rules.ink circle revert calls <5 (want def+vet_end+finish+armoury_done+reroll R2)")
    _seg = rules[rules.find("(vet_pack_rope)"):rules.find("(vet_pack_rope)") + 1400]
    chk("~ pack -= Rope" in _seg, "rules.ink Vet No Rope clear missing (R2)")
    chk("~ laumspur_potion = 0" in _seg and "~ pack -= LaumspurPotion" in _seg,
        "rules.ink Vet No Laumspur clear missing (R2)")
    chk(rules.count("Permanent loss: -{psi_loss} END Max") == 3,
        "rules.ink sect268 perm Psi cost blocks !=3 (want 3 combat fns R2)")
    # Meals audit (Hunt 6 + plain 2 + Gnallia fallback x2).
    for sid in (36, 137, 157, 174, 271, 284):
        chk("b12_require_meal()" in tables.get(sid, ""), f"sect{sid} Hunt meal fn missing")
    for sid in (144, 338):
        chk("b12_require_meal_plain()" in tables.get(sid, ""), f"sect{sid} plain meal fn missing")
    chk(rules.count("b12_gnallia_meals = b12_gnallia_meals - 1") == 2,
        "rules.ink Gnallia fallback count !=2 (Hunt+plain)")
    chk(rules.count("lw_end = lw_end + 2") >= 2, "rules.ink Gnallia +2 END count <2")
    # Heal xor audit (285 tick / 65 post, disjoint).
    n_tick = sum(1 for k in tables.values() if "b12_curing_tick(0)" in k)
    chk(n_tick == 285, f"Curing ticks {n_tick} (want 285)")
    n_post = sum(1 for k in tables.values() if "offer_b12_laumspur" in k)
    chk(n_post == 65, f"healing-post {n_post} (want 65)")
    both = [sid for sid, k in tables.items()
            if "b12_curing_tick(0)" in k and "offer_b12_laumspur" in k]
    chk(not both, f"Curing+heal-post overlap (want xor): {both}")
    # Timed/threshold/capped/evade parity.
    for sid, n in ((5, 4), (8, 3), (57, 3), (67, 4), (239, 3), (259, 3), (291, 5)):
        chk(f"b12_win_rounds <= {n}" in tables.get(sid, ""), f"sect{sid} timed <={n} missing")
    chk(sum(1 for k in tables.values() if "combat_win_branch(" in k) == 6,
        "win_branch knots !=6")
    chk(sum(1 for k in tables.values() if "combat_temp(" in k) == 12, "temp knots !=12")
    chk(sum(1 for k in tables.values() if "combat(" in k) == 47, "plain combat knots !=47")
    chk("combat_threshold(" not in blob and "combat_capped(" not in blob,
        "threshold/capped found (want 0 in B12)")
    evade_rounds = {4: 2, 22: 0, 35: 0, 68: 1, 100: 0, 213: 2, 224: 2, 247: 2, 248: 2}
    for sid, rounds in sorted(evade_rounds.items()):
        k = tables.get(sid, "")
        m = re.search(r'combat(?:_temp)?\("[^"]+", \d+, \d+, 1, (\d+),', k)
        chk(bool(m) and int(m.group(1)) == rounds, f"sect{sid} evade allow/rounds mismatch (want r{rounds})")
    # RNT 40 + Bow-RNT missile 5.
    chk(sum(1 for k in tables.values() if "roll_rnt()" in k) == 40, "RNT roll knots !=40")
    for sid in (99, 107, 135, 186, 324):
        chk("b12_missile_bonus()" in tables.get(sid, ""), f"sect{sid} Bow-RNT missile missing")
    # Dead-flag clears (clear fn contents + bonus spent count).
    ci = rules.find("function b12_clear_combat_flags")
    cfn = rules[ci:ci + 700] if ci >= 0 else ""
    for frag in ("b12_adgana_bonus = 0", "b12_venom_add = 0", "b12_psychic_mult = 1",
                 "b12_helshezag_active = 0", "b12_psi_immune = 0"):
        chk(frag in cfn, f"rules clear fn missing ({frag})")
    chk(rules.count("b12_adgana_bonus = 0") >= 3, "rules Adgana bonus clears <3")
    # Forbidden-dead VARs ungranted (0-safe closed routes).
    for frag in ("VAR b12_has_medal = 0", "VAR b12_has_psychic_ring = 0",
                 "VAR b12_has_grey_ring = 0", "VAR b12_has_vashna = 0",
                 "VAR b12_has_fireseed = 0"):
        chk(frag in rules, f"rules.ink dead VAR missing ({frag})")
    for frag in ("Take Psychic Ring", "Take Grey Crystal Ring", "Took Dagger of Vashna",
                 "Took Fireseed", "Take Fireseed"):
        chk(frag not in blob, f"dead-item take found ({frag}; want ungranted)")
    for frag in ("carry Psychic Ring", "carry Grey", "carry Vashna", "carry Fireseed", "carry Medal"):
        chk(frag not in rules, f"rules Vet dead toggle found ({frag}; want excluded)")
    chk("b12_has_psychic_ring" in tables.get(258, ""), "sect258 ring route missing (0-safe)")
    chk("b12_has_medal == 1" in tables.get(314, ""), "sect314 Medal gate missing (0-safe)")
    # Danger16 intact post-gating vs qa_config exact.
    spec = importlib.util.spec_from_file_location("b12_qa_config", BOOK12 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    cfglegs = set()
    for sid, tgt in (qa.QA.get("danger_choices") or {}).items():
        for t in (tgt if isinstance(tgt, list) else [tgt]):
            cfglegs.add((int(sid), int(t)))
    chk(cfglegs == DANGER, f"qa_config danger legs changed: {sorted(cfglegs ^ DANGER)}")
    for sid, tgt in sorted(DANGER):
        cl = choice_line(tables.get(sid, ""), tgt)
        chk(bool(cl) and not cl.startswith("+ {") and "(Danger!)" in cl,
            f"sect{sid} danger leg {tgt} not ungated-coded danger (want intact)")
    # Smalls/large intact (P6 22 markers, ill20, small12).
    chk(sum(k.count("// P6:") for k in tables.values()) == 22, "P6 markers !=22")
    ill = re.findall(r"ill\d+\.png", blob)
    chk(len(ill) == 20 and len(set(ill)) == 20, f"ill refs {len(ill)}/{len(set(ill))} (want 20/20)")
    chk(len(set(re.findall(r"small\d+\.png", blob))) == 12, "small uniques !=12")
    # MC ALLOW22 still valid (config exact + tallies match above).
    exp = {"blocks": 65, "knots": 65, "evAllow": 9, "drain": 0, "surprise": 0,
           "capped": 0, "r1": 0, "double": 0, "javek": 0, "ally": 0, "carry": 0,
           "temp": 12, "breath": 0, "oneround": 0, "doubleUncond": 0, "rntTrap": 0,
           "parry": 0, "cap2ev": 0, "winbranch": 6, "thresh": 0}
    chk(qa.QA.get("montecarlo_enabled") is True, "MC disabled (want enabled)")
    chk(qa.QA.get("mc_expect") == exp, "mc_expect changed (want P5 observed-good exact)")
    chk(len(qa.QA.get("mc_allow_midlow") or []) == 22, "mc ALLOW !=22")
    # Loud16 preserved.
    for sid, n in sorted(LOUD_FIXED.items()):
        chk("Lost %d END. (END:" % n in tables.get(sid, ""), f"sect{sid} loud {n} missing")
    chk("Lost {loss258} END." in tables.get(258, ""), "sect258 loud missing")
    # P9/P10 preserved + sect61 stake>=10 (R1) + scoped vague sweep.
    for sid in (18, 48, 49, 103, 113, 118, 146, 163, 60, 309, 240, 12):
        chk("b12_bow_held() == 1 and b12_arrows >= 1" in tables.get(sid, ""),
            f"sect{sid} P9 Bow strict missing")
    for sid, tmp in ((82, "fired82"), (236, "fired236"), (119, "fired119"),
                     (131, "fired131"), (276, "fired276")):
        chk(tmp in tables.get(sid, ""), f"sect{sid} P9 erase {tmp} missing")
    for sid, frag in ((14, "b12_is_tutelary() == 1"), (77, "b12_is_tutelary() == 1"),
                      (120, "b12_is_mentora() == 1"), (210, "b12_is_principalin() == 1"),
                      (156, "b12_has_solaris() == 1"), (303, "b12_has_spirit() == 1"),
                      (286, "b12_has_vashna == 1"), (176, "b12_has_zejar == 1"),
                      (266, "b12_has_fireseed == 1")):
        chk(frag in tables.get(sid, ""), f"sect{sid} P10 gate missing ({frag})")
    chk(choice_line(tables.get(61, ""), 265).startswith("+ {b12_stake >= 10} [")
        and choice_line(tables.get(61, ""), 225).startswith("+ {b12_stake >= 10} ["),
        "sect61 fighter legs ungated (want stake>=10 gated, R1 verdict)")
    # R2 rank-honest labels + capped-arrow labels.
    for sid, tgt, frag in ((10, 127, "rank of Principalin"), (29, 141, "rank of Scion"),
                           (200, 17, "rank of Principalin"), (200, 167, "rank of Scion")):
        chk(frag in choice_line(tables.get(sid, ""), tgt),
            f"sect{sid} rank label missing ({frag} R2)")
    for sid in (79, 271, 317):
        chk("[Take Arrows.]" in tables.get(sid, "") and "[Take 4 Arrows.]" not in tables.get(sid, "")
            and "[Take 6 Arrows.]" not in tables.get(sid, ""),
            f"sect{sid} capped Arrows label wrong (want numeral-free R2)")
    # R3 checks.
    chk("b12_helshezag_active = 1" in tables.get(88, ""), "sect88 Hels perm missing (R3)")
    chk("Retrieved Arrow. Arrows:" in tables.get(107, ""), "sect107 arrow refund missing (R3)")
    chk("**You pick {roll}.**" in tables.get(145, ""), "sect145 pick print missing (R3)")
    chk("~ lw_end = lw_end_max" in tables.get(50, ""), "sect50 restore missing (R3)")
    chk("b12_has_quiver = 1" in tables.get(317, ""), "sect317 arrows quiver-set missing (R3)")
    chk("[Offer your Medal as a bribe.]" in tables.get(314, ""), "sect314 Medal label missing (R3)")
    chk(rules.count("lloss > 0 and lw_dead == 0") == 3 and rules.count("round >= 2 and lw_dead == 0") == 3,
        "perm dead-guards !=3+3 (R3)")
    chk(rules.count("~ b12_has_fireseed = 0") == 3, "Fireseed header resets !=3 (R3)")
    for sid in (18, 48, 118, 146, 240):
        chk("[Use it.]" not in tables.get(sid, ""), f"sect{sid} vague [Use it.] remains on Bow leg")
    for sid in (60, 309, 286):
        chk("[Use it (2).]" not in tables.get(sid, ""), f"sect{sid} vague [Use it (2).] remains")
    # Fully-gated exactly {12, 61, 314} (61: R1 stake-invariant).
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "->" in ln]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    chk(sorted(gated_only) == [12, 61, 314], f"fully-gated {gated_only} (want [12, 61, 314] documented)")
    # Sect12 bow-invariant chain (review sweep): sole inbound 270 <- gated 60 Bow leg,
    # no consume between 60 gate and 12, so held+arrow>=1 guaranteed in-engine at 12.
    inb = {}
    for sid2, txt in tables.items():
        for tgt in re.findall(r"->\s*sect(\d+)", txt):
            inb.setdefault(int(tgt), set()).add(sid2)
    chk(inb.get(270, set()) == {60}, f"inbound270 {sorted(inb.get(270, []))} (want [60])")
    chk(inb.get(12, set()) == {270}, f"inbound12 {sorted(inb.get(12, []))} (want [270])")
    chk("b12_bow_held() == 1 and b12_arrows >= 1" in tables.get(60, "")
        and "-> sect270" in tables.get(60, ""), "sect60 Bow gate missing (12 invariant entry)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p11: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
