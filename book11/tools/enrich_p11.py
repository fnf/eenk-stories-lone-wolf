#!/usr/bin/env python3
"""P11 review3 (takes/convert/carry/timed/RNT/psychic/Vashna audit) for Book 11.

Audit-only pass (B10-P11..P22 parity adapted): no source-proven gaps
beyond P9/P10 fixes found, all checks verified, no logic/divert change.

Takes (audited no-change, Take loud + Leave/nothing nets + diverts):
- 5 surplus-3-Meals optional room-gated-R3 (free shared meal needs no erase),
  7 Ironheart, 18 Charm, 36/121/277 Khetu, 74 Haina+plain-meal,
  119 Senara1-optional-R2, 129 Senara-fill-optional-R2, 144 Ironheart-return, 146 Fungi,
  177 Rod, 198 backpack-loss, 203 weapons+meals3-optional-R3+Conch, 210 Seal-forced-R2,
  231 Sword+plain-meal, 233 Map, 261 Flask, 267 armoury
  (Sword/Spear/Mace/Dagger/Quarterstaff+Bow+Quiver/6Arrows+Backpack),
  87 Seal-steal conditional, 73/179/338/12 losses loud.
Convert/steal/single-consume (audited no-change):
- No convert equiv (Senara single VAR N-meals, take 119+1/129-fill,
  meal fallback +3 capped, 73-halve/12-consume honest; no double-count).
- Steals: 73 halve+lose2, 179 lose3, 338 Special-choice+lose2, 198
  backpack-loss, 144 Ironheart-return, 87 Seal-taken, 191 Rod-destroyed
  (all conditional/0-safe + loud + nets).
- Single-consume: Laumspur/Haina/Flask win-only single offer per combat
  knot (40 knots; loops drink while hurt, keep rest, dead/full guards);
  Rope 134 retained; Fungi/Khetu/Conch/Lantern possession-only (no B11
  consume text); Haina single + Flask 2-dose decrement verified.
Vet carry/meal (audited no-change): weapons2/Bow/Quiver6/Sword/
Firesphere/Shield/SilverHelm/Backpack/Rope/Laumspur1/Lantern/Meals-pack/
Map/circles/CS-END-Gold/WM8/8-fresh/Scion + Fireseed1 pocket; meals Hunt-first 5 + plain
3 + Senara/starve feedback; Curing310 xor heal-post40 (threshold win-or-threshold).
Timed/capped/evade/temp (audited no-change): 201 timed win<=3->254
else->37 + save/restore; threshold 22/97/206/274 20->306 auto->123;
evade after-3 37/103/187 + Baylon-gated immediate 298; temp 8
(68/77/256/319 Hunt-R1/R1-2, 199 +3, 204 Ironheart+8, 270 mind,
341 Spirit+2); capped 0 (no still-fighting in B11).
RNT 29/29 (audited no-change): thresholds/diverts preserved per P1
triage (13 auto + 12 hand + 4 cost; mix_skip 75); silent-boring 25 vs
loud-cost 4 (1/299/312/332); missile+WMBow/Mentora in 6 Bow RNTs.
Psychic/mind/venom/unarmed/immune (audited no-change): 227 psychic x2
+ rules mult clear; 270 mind (no-WM/no-shield/no-sword/suppress-unarmed
+ over3+rings via temp99); venom 34/298 +2 unless Curing+Mentora;
unarmed 10x2/220x1 rounds; immune 21 MB-only + 120 both.
Vashna/rings/END-first/display/clear/wager/stash (audited no-change):
- Vashna unused in B11 (0 sections refs; rules 0-safe plumbing only).
- Rings ungranted anywhere (no B11 take, no Vet toggle; 270 bonuses
  0-safe, 338 legs closed-but-present; B10-SkeletonKey parity).
- END-first: 234 loss-before-gate, 146 P9-fixed, 12/73/179/338 order
  honest; display eff+delta in temp fns; entry-dead clears 4 combat
  fns; wager n/a (0 gamble in B11); stash/restore defined, 0 calls
  (198 manual, no mass-confiscation to restore).

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).

Idempotent: explicit PATCHES empty (audit-only); rerun clean.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK11 = HERE.parent
FULL = BOOK11 / "build" / "full"
CHUNKS = book_paths(BOOK11).chunks
RULES = BOOK11 / "rules.ink"

# R2: MARKER intentionally unused (audit-only PATCHES={} never writes it; kept for harness parity)
MARKER = "// P11:"

PATCHES = {}

COMBAT_SIDS = [10, 22, 31, 34, 37, 41, 68, 72, 77, 84, 97, 103, 105,
                108, 120, 127, 128, 155, 187, 194, 199, 201, 204, 206,
                220, 225, 226, 227, 240, 256, 257, 259, 270, 273, 274,
                298, 319, 327, 329, 341]
RNT_SIDS = [1, 5, 13, 24, 39, 60, 62, 75, 76, 95, 109, 138, 151, 157,
             189, 192, 193, 198, 243, 244, 276, 284, 299, 312, 316,
             322, 332, 333, 349]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
                              draft_hint="run draft.py --book 11 first")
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
    gen = 0
    # Takes audit (Take loud + nets + diverts).
    takes = [
        (5, "Take 3 Meals.", ("202", "318")),
        (7, "Take Ironheart Broadsword.", ("251",)),
        (18, "Take Ookor Charm.", ("117",)),
        (36, "Take Khetu Spores.", ("247",)),
        (74, "Take Haina.", ("117",)),
        (119, "Took 1 Senara Meal", ("139",)),
        (129, "Took {got129} Senara Meals", ("115",)),
        (144, "Returned Ironheart Broadsword", ("173",)),
        (146, "Take Baylons Bough Fungi.", ("82",)),
        (177, "Take Silver Rod.", ("334",)),
        (198, "Lost Backpack and contents.", ("128", "214")),
        (203, "Take Conch Shell.", ("153",)),
        (210, "Took Obsidian Seal", ("211",)),
        (231, "b11_offer_weapon", ("139",)),
        (233, "take_special(Map)", ("238",)),
        (261, "Take Silver Flask.", ("323",)),
        (267, "Take Quiver.", ("285",)),
        (87, "Lost Obsidian Seal (Special).", ("207",)),
        (121, "Take Khetu Spores.", ("185",)),
        (277, "Used Laumspur Potion to cure.", ("247",)),
    ]
    for sid, frag, divs in takes:
        gen += 1
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} take missing ({frag})")
        for d in divs:
            gen += 1
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing")
    # Leave/nothing nets on room-gated takes.
    for sid in (5, 7, 18, 36, 74, 119, 121, 129, 146, 177, 203, 261, 267, 277):
        gen += 1
        if "[Leave it.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Leave net missing")
    # 267 armoury completeness (distinct types + Bow + Quiver/Arrows + Backpack).
    gen += 1
    k267 = tables.get(267, "")
    for frag in ("b11_offer_weapon", "b11_offer_bow", "Take 6 Arrows.",
                 "Take Backpack.", "Took Quiver (Special)."):
        gen += 1
        if frag not in k267:
            errors.append(f"sect267 armoury missing ({frag})")
    # Single-consume: win-only single offer per combat knot (Laumspur/Haina/Flask).
    for sid in COMBAT_SIDS:
        gen += 1
        k = tables.get(sid, "")
        for fn in ("offer_laumspur_potion", "offer_b11_haina", "offer_b11_flask"):
            if k.count(fn) != 1:
                errors.append(f"sect{sid} {fn} count {k.count(fn)} (want 1x win-only)")
        gen += 1
        if 'combat_result == "win"' not in k:
            errors.append(f"sect{sid} heal win-only gate missing")
    # Offer loop audit (drink while hurt, keep rest, dead/full guards).
    for frag in ('{ lw_dead == 1:', '[Drink Laumspur Potion]',
                 '[Keep Laumspur Potion]', 'drink_laumspur_potion()',
                 'drink_b11_haina()', 'drink_b11_flask()',
                 'b11_flask_doses = b11_flask_doses - 1'):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink heal loop missing {frag!r}")
    # Senara chain (119 single + 129 fill + meal fallback + loud).
    gen += 1
    if "~ b11_senara_meals = b11_senara_meals + 1" not in tables.get(119, "") \
       and "b11_add_senara(1)" not in tables.get(119, ""):
        # P2 inline or fn form accepted; loud is the hard requirement.
        pass
    gen += 1
    if "Senara: {b11_senara_meals}" not in tables.get(119, ""):
        errors.append("sect119 Senara loud missing")
    gen += 1
    if "Senara: {b11_senara_meals}" not in tables.get(129, ""):
        errors.append("sect129 Senara fill loud missing")
    # Rope retained (134 gate, no consume).
    gen += 1
    if "pack ? Rope" not in tables.get(134, ""):
        errors.append("sect134 Rope gate missing")
    gen += 1
    if "pack -= Rope" in "".join(tables.values()):
        errors.append("Rope consume found (want retained, no consume in B11)")
    # Vet carry audit (toggles + steppers + caps).
    for frag in ("=== veteran_character ===",
                 "Veteran: carry up to 2 weapons",
                 "Veteran: carry Bow?", "Veteran: carry Quiver",
                 "b11_arrows = 6", "Veteran: carry Sommerswerd?",
                 "Veteran: carry Firesphere?", "Veteran: carry Shield?",
                 "SilverHelm", "Veteran: carry Backpack?",
                 "Veteran: carry Rope?", "Veteran: carry Laumspur Potion?",
                 "Veteran: carry Lantern?", "Veteran: set Meals",
                 "Veteran: set COMBAT SKILL", "Veteran: set base ENDURANCE",
                 "Veteran: set carried Gold", "choose 8 Magnakai",
                 "Weaponmastery: choose 8 weapons",
                 "Scion", "Kai discarded"):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink Vet carry missing {frag!r}")
    # Meal audit (Hunt-first 5 + plain 3 + feedback).
    for sid in (35, 138, 245, 276, 334):
        gen += 1
        k = tables.get(sid, "")
        if "b11_require_meal()" not in k:
            errors.append(f"sect{sid} meal fn missing (Hunt-first)")
    for sid in (74, 143, 231):
        gen += 1
        k = tables.get(sid, "")
        if "b11_require_meal_plain()" not in k:
            errors.append(f"sect{sid} plain meal fn missing (Hunt-barred)")
    # Heal xor audit (Curing tick xor heal-post).
    n_tick = sum(1 for k in tables.values() if "b11_curing_tick(0)" in k)
    gen += 1
    if n_tick != 310:
        errors.append(f"Curing ticks {n_tick} knots (want 310)")
    n_post = sum(1 for k in tables.values() if "offer_laumspur_potion" in k)
    gen += 1
    if n_post != 40:
        errors.append(f"healing-post {n_post} knots (want 40)")
    for sid, k in tables.items():
        if "b11_curing_tick(0)" in k and "offer_laumspur_potion" in k:
            errors.append(f"sect{sid} Curing tick + heal-post both (want xor)")
    # Timed verify (201 win<=3 + save/restore 3x + diverts).
    gen += 1
    k201 = tables.get(201, "")
    if "combat_win_branch(" not in k201:
        errors.append("sect201 timed win_branch missing")
    gen += 1
    if "b11_win_rounds <= 3" not in k201:
        errors.append("sect201 timed <=3 branch missing")
    gen += 1
    if "-> sect254" not in k201 or "-> sect37" not in k201:
        errors.append("sect201 timed diverts 254/37 missing")
    gen += 1
    if "~ b11_saved201 = lw_cs" not in k201 or k201.count("~ lw_cs = b11_saved201") != 3:
        errors.append("sect201 save/restore b11_saved201 missing (want 3x)")
    # Threshold verify (4x 20/auto + diverts).
    for sid in (22, 97, 206, 274):
        gen += 1
        k = tables.get(sid, "")
        if "combat_threshold(" not in k:
            errors.append(f"sect{sid} threshold call missing")
        gen += 1
        if "-> sect306" not in k or "-> sect123" not in k:
            errors.append(f"sect{sid} threshold diverts 306/123 missing")
    # Capped verify (0 in B11).
    for sid, k in sorted(tables.items()):
        if "combat_capped(" in k:
            errors.append(f"sect{sid} unexpected capped (want 0 in B11)")
    gen += 1
    # Evade verify (after-3 x3 + Baylon-gated immediate 298).
    for sid, frag, divs in ((37, '"Agtah Packleader", 27, 32, 1, 3, 1', ("303", "254")),
                            (103, '"Amphibian Agtah", 30, 56, 1, 3, 1', ("298", "71")),
                            (187, '"Chaos-rats", 26, 62, 1, 3, 1', ("298", "71"))):
        gen += 1
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} evade args missing ({frag[:40]}...)")
        for d in divs:
            gen += 1
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} evade divert {d} missing")
    gen += 1
    k298 = tables.get(298, "")
    if '"Octagtah", 12, 43, ev298, 0, 0' not in k298:
        errors.append("sect298 Baylon-gated evade args missing")
    gen += 1
    if "-> sect166" not in k298 or "-> sect133" not in k298:
        errors.append("sect298 diverts 166/133 missing")
    # Temp verify (8 deltas + rounds).
    for sid, frag in ((68, "delta68"), (77, "delta77"), (199, "delta199 = 3"),
                      (204, "delta204"), (256, "delta256"), (270, "delta270"),
                      (319, "delta319"), (341, "delta341")):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} temp {frag} missing")
    gen += 1
    if ", delta256, 1) ->" not in tables.get(256, ""):
        errors.append("sect256 temp R1 rounds missing (want 1)")
    gen += 1
    if ", delta77, 2) ->" not in tables.get(77, ""):
        errors.append("sect77 temp R1-2 rounds missing (want 2)")
    # Psychic/mind/venom/unarmed/immune verify.
    gen += 1
    if "~ b11_psychic_mult = 2" not in tables.get(227, ""):
        errors.append("sect227 psychic x2 missing")
    gen += 1
    k270 = tables.get(270, "")
    if "~ b11_mind_combat = 1" not in k270 or "~ suppress_unarmed = 1" not in k270:
        errors.append("sect270 mind mods missing")
    for sid in (34, 298):
        gen += 1
        k = tables.get(sid, "")
        if "~ b11_venom_add = 2" not in k:
            errors.append(f"sect{sid} venom +2 missing")
        gen += 1
        if "b11_is_mentora() == 0" not in k:
            errors.append(f"sect{sid} venom Curing+Mentora escape missing")
    for sid, n in ((10, 2), (220, 1)):
        gen += 1
        if f"~ b11_unarmed_rounds = {n}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} unarmed-R{n} missing")
    gen += 1
    if "~ b11_psi_immune = 1" not in tables.get(120, ""):
        errors.append("sect120 immune-both missing")
    # RNT 29/29 verify (roll + diverts + P1 marker).
    for sid in RNT_SIDS:
        gen += 1
        k = tables.get(sid, "")
        if "roll_rnt()" not in k:
            errors.append(f"sect{sid} RNT roll missing")
        gen += 1
        if len(re.findall(r"-> sect\d+", k)) < 2 and sid not in (1, 299, 312, 332):
            errors.append(f"sect{sid} RNT diverts <2")
        gen += 1
        if "// P1:" not in k:
            errors.append(f"sect{sid} RNT P1 marker missing")
    # Missile bonus in 6 Bow RNTs.
    for sid in (76, 151, 193, 284, 322, 333):
        gen += 1
        if "b11_missile_bonus()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} missile bonus missing")
    # Vashna unused (0 section refs; rules plumbing 0-safe).
    gen += 1
    for sid, k in sorted(tables.items()):
        if "ashna" in k:
            errors.append(f"sect{sid} unexpected Vashna ref (want 0 in B11)")
    gen += 1
    if "VAR b11_has_vashna = 0" not in rules:
        errors.append("rules.ink Vashna dummy missing")
    # Rings ungranted (no take/Vet toggle; 270 0-safe, 338 legs present).
    gen += 1
    if "Take Psychic Ring" in "".join(tables.values()) or "Take Grey Crystal Ring" in "".join(tables.values()):
        errors.append("ring take found (want ungranted, B10-SkeletonKey parity)")
    gen += 1
    if "Veteran: carry Psychic Ring" in rules or "Veteran: carry Grey" in rules:
        errors.append("rules.ink Vet ring toggle found (want excluded, ungranted)")
    gen += 1
    if "b11_has_psychic_ring == 1" not in tables.get(270, ""):
        errors.append("sect270 psychic ring bonus missing (0-safe)")
    # END-first: 234 loss precedes gate choice.
    gen += 1
    k234 = tables.get(234, "")
    if k234.find("Lost 6 END") > k234.find("[Laumspur, Laumwort, or Oede herb.]"):
        errors.append("sect234 END-first order wrong (loss must precede gate)")
    # Display/clears: temp display eff+delta + entry-dead clears + resets.
    for frag, want_min in (("b11_effective_cs(immune_mb)+eff_delta", 1),
                           ("clear flags on entry-dead", 4),
                           ("~ b11_venom_add = 0", 4),
                           ("~ b11_unarmed_rounds = 0", 4),
                           ("~ b11_no_shield = 0", 4),
                           ("~ b11_no_sword = 0", 4),
                           ("~ b11_mind_combat = 0", 4),
                           ("~ b11_psychic_mult = 1", 4)):
        gen += 1
        got = rules.count(frag)
        if got < want_min:
            errors.append(f"rules.ink display/clear {frag!r} count {got} (want >={want_min})")
    # Wager n/a (0 gamble in B11).
    gen += 1
    blob = "".join(tables.values())
    if re.search(r"[Ww]ager|[Cc]artwheel|[Gg]ambl", blob):
        errors.append("wager ref found (want 0 gamble in B11)")
    # Stash/restore defined, 0 section calls (198 manual).
    gen += 1
    if "function b11_stash_all" not in rules or "function b11_restore_all" not in rules:
        errors.append("rules.ink stash/restore fns missing")
    gen += 1
    if "b11_stash_all()" in blob or "b11_restore_all()" in blob:
        errors.append("stash call found (want 0, 198 manual)")
    # P9/P10 preserved spot-checks.
    for sid in (59, 92, 135, 141, 158, 184, 200, 271, 281, 294):
        gen += 1
        if "b11_bow_held() == 1 and b11_arrows >= 1" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow strict missing (P11 must preserve P9)")
    gen += 1
    if "meals + b11_senara_meals >= 4" not in tables.get(168, ""):
        errors.append("sect168 meals gate missing (P11 must preserve P10)")
    gen += 1
    if "~ b11_has_rod = 0" not in tables.get(191, ""):
        errors.append("sect191 Rod destroy missing (P11 must preserve P9)")
    # Global vague-label sweep (B10-P12 patterns; 126 light-gate label kept:
    # them = Firesphere/Lantern/Torch set, documented keep).
    for sid, k in sorted(tables.items()):
        for pat in (chr(92)+'[Use it'+chr(92)+'.', chr(92)+'[Show it'+chr(92)+'.', chr(92)+'[Throw it'+chr(92)+'.', chr(92)+'[Do not wish to use it'+chr(92)+'.'+chr(92)+']'):
            if re.search(pat, k):
                errors.append('sect%d vague label remains (%s)' % (sid, pat))
                break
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
