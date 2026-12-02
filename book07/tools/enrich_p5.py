#!/usr/bin/env python3
"""P5 content gates + Bow/Arrow strict + danger/notices for Book 7 (idempotent).

Content gates (per source, sect-local, no prose quotes):
66 Sword-gate (Sword or Sommerswerd ->252, else 263 fallback) + entry
notice (!Sword, 0 divert); 313 END10 forced routing (auto lw_end>=10 ->4
else ->263, no choice); 224 keeps-Sword fix (pre-offer removed, take moved
to 96 pickup route, tunnels decline); 15 Sword-restore verify (no patch).
Bow: field legs gate on Bow+Arrow (187/205/104/177/79/181/197/31/152/67;
232 already), per equipmnt (B6 85/153/162/278/224 precedent). Arrows:
strict 1-per-shot (79 warrior +1, 152 re-fire +1, 206 guards +1; 232/196/
314 double-erases removed, 328/266/225/175 RNT singles kept, 253 kept,
7/137/301 zero kept). Danger: 4 suffixes (22/77, 186/64, 220/28, 282/159
free-choice death, 0 divert, B6 P5 parity). Notices: 66 Sword + 282 doors
(0 divert). Readability: verify PASS (no splits).
Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book07/rules.ink P4 (b7_weapons_total, b7_can_take_bow,
b7_bow_held, b7_use_arrow, b7_offer_weapon, b7_restore_weapons;
Bow-counts-to-2 + Quiver pocket already, no P5 rules change).

Idempotent: knots already containing `// P5:` skip explicit ops; danger
pass skips legs already containing the danger tag.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re,
                    DANGER_TAG as DANGER)

HERE = Path(__file__).resolve().parent
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). P5 minimal 4
# (B6 P5 parity); twins/doubles/deferred review at P6+ (B6 P9 precedent).
DANGER_MAP = {22: 77, 186: 64, 220: 28, 282: 159}

# Warnings (mechanics wording only, not book prose; B6 parity).
WARN_SWORD66 = "**Warning: without a Sword the lock cannot be opened.**"
WARN_DOORS282 = "**Warning: opening the doors is fatal.**"

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
PATCHES = {
    66: [("str",
          "+ [A sword.] **A sword.** -> sect252\n+ [Do not have a sword.] **Do not have a sword.** -> sect263",
          "// P5: entry notice (!Sword, 0 divert)\n"
          "{ weapons ? Sword == 0 and has_sommerswerd() == 0:\n"
          "    " + WARN_SWORD66 + "\n"
          "}\n"
          "// P5: Sword-gate 252 (Sword or Sommerswerd per source; 263 fallback open)\n"
          "+ {weapons ? Sword or has_sommerswerd() == 1} [A sword.] **A sword.** -> sect252\n"
          "+ [Do not have a sword.] **Do not have a sword.** -> sect263")],
    313: [("str",
           "+ [If your ENDURANCE points total is 10 or more.] **If your ENDURANCE points total is 10 or more.** -> sect4\n+ [If it is 9 or less.] **If it is 9 or less.** -> sect263",
           "// P5: END10 forced routing (stat-gate per source; auto, no choice)\n"
           "{lw_end >= 10:\n"
           "    -> sect4\n"
           "- else:\n"
           "    -> sect263\n"
           "}")],
    224: [("str",
           "// P2: vault Sword take (pickup route 96; tunnels decline)\n-> b7_offer_weapon(Sword) ->\n+ [Pick up the sword.] **Pick up the sword.** -> sect96",
           "// P2: vault Sword take (pickup route 96; tunnels decline)\n"
           "// P5: take moved to 96 (tunnels decline keeps-Sword fix; no pre-offer)\n"
           "+ [Pick up the sword.] **Pick up the sword.** -> sect96")],
    96: [("str",
          "// P2: sheathed flavor (take at 224; nav 48/176 kept)\n+ [Take the left tunnel.] **Take the left tunnel.** -> sect48",
          "// P2: sheathed flavor (take at 224; nav 48/176 kept)\n"
          "// P5: vault Sword take here (96 pickup route; 224 tunnels decline)\n"
          "-> b7_offer_weapon(Sword) ->\n"
          "+ [Take the left tunnel.] **Take the left tunnel.** -> sect48")],
    187: [("str",
           "+ [Fire at the warrior.] **Fire at the warrior.** -> sect79",
           "// P5: Bow+Arrow gate (79 field shot needs Arrow per equipmnt; Div/95 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire at the warrior.] **Fire at the warrior.** -> sect79")],
    205: [("str",
           "+ [Fire at the warrior.] **Fire at the warrior.** -> sect79",
           "// P5: Bow+Arrow gate (79 field shot needs Arrow per equipmnt; 95/47 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire at the warrior.] **Fire at the warrior.** -> sect79")],
    104: [("str",
           "+ [Use it.] **Use it.** -> sect225",
           "// P5: Bow+Arrow gate (225 RNT shot needs Arrow per equipmnt; 16/342 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect225")],
    177: [("str",
           "+ [Use it.] **Use it.** -> sect225",
           "// P5: Bow+Arrow gate (225 RNT shot needs Arrow per equipmnt; 16/342 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect225")],
    79: [("str",
          "// P2: Bow gate 328 (held; arrows 0-safe at RNT) + evade leg 241 open\n+ {b7_bow_held() == 1} [Try to kill all three with your Bow.] **Try to kill all three with your Bow.** -> sect328",
          "// P5: erase 1 Arrow (warrior shot from 187/205; 0-safe, loud)\n"
          "~ temp fired79 = b7_use_arrow()\n"
          "{ fired79 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n"
          "}\n"
          "// P2: Bow gate 328 (held; arrows 0-safe at RNT) + evade leg 241 open\n"
          "// P5: Bow+Arrow gate (328 RNT shot needs Arrow per equipmnt; evade 241 open)\n"
          "+ {b7_bow_held() == 1 and b7_arrows > 0} [Try to kill all three with your Bow.] **Try to kill all three with your Bow.** -> sect328")],
    181: [("str",
           "// P2: Bow gate 206 (declinable wish)\n+ {b7_bow_held() == 1} [Fire at the guards before they react to your presence.] **Fire at the guards before they react to your presence.** -> sect206",
           "// P2: Bow gate 206 (declinable wish)\n"
           "// P5: Bow+Arrow gate (206 field shot needs Arrow per equipmnt; 332/69 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire at the guards before they react to your presence.] **Fire at the guards before they react to your presence.** -> sect206")],
    197: [("str",
           "// P2: Bow gate 266 (declinable; draft label kept)\n+ {b7_bow_held() == 1} [Use it.] **Use it.** -> sect266",
           "// P2: Bow gate 266 (declinable; draft label kept)\n"
           "// P5: Bow+Arrow gate (266 RNT shot needs Arrow per equipmnt; 40 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect266")],
    31: [("str",
          "+ {b7_bow_held() == 1} [Use it.] **Use it.** -> sect266",
          "// P5: Bow+Arrow gate (266 RNT shot needs Arrow per equipmnt; 40 open)\n"
          "+ {b7_bow_held() == 1 and b7_arrows > 0} [Use it.] **Use it.** -> sect266")],
    152: [("str",
           "+ [Fire another Arrow at this enemy.] **Fire another Arrow at this enemy.** -> sect253",
           "// P5: erase 1 Arrow (232 re-fire shot; 0-safe, loud)\n"
           "~ temp fired152 = b7_use_arrow()\n"
           "{ fired152 == 1:\n"
           "    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n"
           "}\n"
           "// P5: Bow+Arrow gate (253 field shot needs Arrow per equipmnt; flee 277 open)\n"
           "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire another Arrow at this enemy.] **Fire another Arrow at this enemy.** -> sect253")],
    67: [("str",
          "+ [Fire another Arrow.] **Fire another Arrow.** -> sect175",
          "// P5: Bow+Arrow gate (175 RNT shot needs Arrow per equipmnt; evade 241 open)\n"
          "+ {b7_bow_held() == 1 and b7_arrows > 0} [Fire another Arrow.] **Fire another Arrow.** -> sect175")],
    232: [("str",
           "// P2: entry Arrow spent (hit) + re-fire gate 152 needs Arrow (evade 241 open)\n~ temp fired232 = b7_use_arrow()\n{ fired232 == 1:\n    **Arrow spent. Arrows: {b7_arrows}.**\n}",
           "// P2: entry Arrow spent (hit) + re-fire gate 152 needs Arrow (evade 241 open)\n"
           "// P5: entry erase removed (328 already counts shot; re-fire consumes at 152)")],
    206: [("str",
           "// P1: win_branch capped3 (<=3->17 slow->160)\n-> combat_win_branch(\"Zahda Beastmen\", 28, 35, 0, 3) ->",
           "// P5: erase 1 Arrow (181 field shot; 0-safe, loud)\n"
           "~ temp fired206 = b7_use_arrow()\n"
           "{ fired206 == 1:\n"
           "    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n"
           "}\n"
           "// P1: win_branch capped3 (<=3->17 slow->160)\n"
           "-> combat_win_branch(\"Zahda Beastmen\", 28, 35, 0, 3) ->")],
    196: [("str",
           "// P2: missed Arrow lost (0-safe) + nav 342/16 kept (pre-branch evade)\n~ temp fired196 = b7_use_arrow()\n{ fired196 == 1:\n    **Arrow lost. Arrows: {b7_arrows}.**\n}",
           "// P2: missed Arrow lost (0-safe) + nav 342/16 kept (pre-branch evade)\n"
           "// P5: entry erase removed (225 already counts shot; 112 twin 0-erase parity)")],
    314: [("str",
           "// P2: bow-shot hit consumes 1 Arrow (0-safe) + P1 ev-any kept\n~ temp fired314 = b7_use_arrow()\n{ fired314 == 1:\n    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n}",
           "// P2: bow-shot hit consumes 1 Arrow (0-safe) + P1 ev-any kept\n"
           "// P5: entry erase removed (175 already counts shot; 19 twin 0-erase parity)")],
    282: [("str",
           "// P2: gold FP (door lore; 3-way nav kept)\n+ [Open the doors and enter.] **Open the doors and enter.** -> sect159",
           "// P2: gold FP (door lore; 3-way nav kept)\n"
           "// P5: entry notice (doors fatal, 0 divert)\n"
           + WARN_DOORS282 + "\n"
           "+ [Open the doors and enter.] **Open the doors and enter.** -> sect159")],
}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B6-P5 shape)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, tgt_raw in sorted(DANGER_MAP.items()):
            tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
            if sid not in knots:
                continue
            knot = knots[sid]
            _all = True
            for _t in tgts:
                if not re.search(r"\+.*\(Danger!\).*-> sect%d" % _t, knot):
                    _all = False
                    break
            if _all:
                skipped.append(sid)
                continue
            ok = True
            for tgt in tgts:
                if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, knot):
                    continue
                pat = danger_choice_re(tgt, indented=True)
                m = pat.search(knot)
                if not m:
                    errors.append(f"sect{sid} missing choice ->sect{tgt}")
                    ok = False
                    break
                prefix, lab1 = m.group(1), m.group(2)
                new_label = add_danger(lab1)
                if len(new_label) > 85:
                    errors.append(f"sect{sid} danger label exceeds 85")
                    ok = False
                    break
                marker_line = f"// P5: danger suffix (->sect{tgt} death)\n"
                old_line = m.group(0)
                new_line = danger_choice_line(prefix, new_label, tgt)
                knot = knot.replace(old_line, marker_line + new_line, 1)
            if not ok:
                continue
            knots[sid] = knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def main():
    errors = []
    # Phase A: explicit PATCHES.
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes.
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # 66 Sword-gate + notice.
    k66 = tables.get(66, "")
    if "weapons ? Sword" not in k66 or "has_sommerswerd() == 1" not in k66:  # P7: accepts BoneSword variant
        errors.append("sect66 Sword-gate missing")
    if WARN_SWORD66 not in k66:
        errors.append("sect66 entry notice missing")
    if "-> sect252" not in k66 or "-> sect263" not in k66:
        errors.append("sect66 divert targets 252/263 missing")
    # 313 forced routing (no choices, auto stat-gate).
    k313 = tables.get(313, "")
    if "lw_end >= 10" not in k313:
        errors.append("sect313 END10 branch missing")
    if "-> sect4" not in k313 or "-> sect263" not in k313:
        errors.append("sect313 divert targets 4/263 missing")
    if re.search(r"^\s*\+.*-> sect(4|263)", k313, re.M):
        errors.append("sect313 still has choices (want forced auto)")
    # 224/96 keeps-Sword (offer at 96 only, none at 224).
    k224 = tables.get(224, "")
    if "b7_offer_weapon(Sword)" in k224:
        errors.append("sect224 still offers Sword (want moved to 96)")
    if "-> sect96" not in k224 or "-> sect298" not in k224 or "-> sect322" not in k224:
        errors.append("sect224 divert targets 96/298/322 missing")
    k96 = tables.get(96, "")
    if "b7_offer_weapon(Sword)" not in k96:
        errors.append("sect96 Sword take missing (want moved from 224)")
    # 15 restore verify (no patch).
    k15 = tables.get(15, "")
    if "b7_restore_weapons()" not in k15:
        errors.append("sect15 restore missing")
    if "b7_offer_laumspur8" not in k15 or "b7_offer_amulet" not in k15:
        errors.append("sect15 Laumspur8/Amulet offers missing")
    # Bow gates verify (Bow+Arrow honesty).
    for sid in (187, 205, 104, 177, 79, 181, 197, 31, 152, 67):
        if "b7_bow_held() == 1 and b7_arrows > 0" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow+Arrow gate missing")
    if "b7_bow_held() == 1 and b7_arrows > 0" not in tables.get(232, ""):
        errors.append("sect232 Bow+Arrow re-fire gate missing")
    # Arrow erases verify (strict 1-per-shot).
    for sid in (79, 152, 206):
        if "b7_use_arrow()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow erase missing")
    for sid in (196, 314):
        if "b7_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} still erases (want 0, RNT already counts)")
    if "b7_use_arrow()" in tables.get(232, ""):
        errors.append("sect232 still erases (want 0, re-fire at 152)")
    for sid in (253, 328, 266, 225, 175):
        if "b7_use_arrow()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow erase missing (RNT/field single)")
    for sid in (7, 137, 301):
        if "~ b7_arrows = 0" not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrows-zero missing")
    # Arrow loud verify (every P5 erase prints).
    for sid in (79, 152, 206):
        if "Fired 1 Arrow" not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow loud missing")
    # 282 notice.
    if WARN_DOORS282 not in tables.get(282, ""):
        errors.append("sect282 entry notice missing")
    # Danger verify (per-leg).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    # Readability verify (no over-long; splits not needed P5 beyond P2 sect1).
    long_knots = []
    for sid, txt in tables.items():
        lines = txt.splitlines()
        has_split = ('// P2: split long' in txt) or ('// P5: split long' in txt)
        if has_split:
            pages = []
            cur = 0
            for ln in lines:
                s = ln.strip()
                if s.startswith('+ [Continue'):
                    pages.append(cur)
                    cur = 0
                    continue
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):
                    continue
                cur += len(s) + 1
            pages.append(cur)
            chars = max(pages) if pages else 0
            wrapped = chars / 60.0
        else:
            chars = 0
            for ln in lines:
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):
                    continue
                chars += len(s) + 1
            wrapped = chars / 60.0
        if wrapped > 40:
            long_knots.append((sid, round(wrapped, 1)))
    if long_knots:
        errors.append(f"readability over-long (want none P5): {long_knots[:10]}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
