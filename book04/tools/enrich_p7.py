#!/usr/bin/env python3
"""P7 review-fix enrichment for Book 4 draft (idempotent, stdlib only).

5 explicit knots + 2 generic sync passes: Scroll loud-result (84),
drop-one print (22), DVal flag print (222), decline-leg potion parity
(165), label shorten (291); torch swap sync after every B4
offer_pack/offer_meals/offer_laumspur_potion_pickup; DVal clear after
every offer_weapon. Section numbers, stat numbers and Ink code templates
only. Match patterns avoid prose (Ink code context + divert targets +
P2/P5/P6 markers). Emitted Ink uses bare **bold** (guarded by
tools/fix_bold_cond.py later in the pipeline).

Requires book04/rules.ink P7 (b4_sync_torch_swap) before inklecate.

Idempotent: knots already containing `// P7:` skip explicit ops; generic
passes skip offers whose sync block is already present.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK04 = HERE.parent
FULL = BOOK04 / "build" / "full"
RULES = BOOK04 / "rules.ink"

MARKER = "// P7:"

TORCH_SYNC_CALL = "~ b4_sync_torch_swap()"
TORCH_SYNC_COMMENT = "// P7: torch swap sync (repair pooled mirror after toolkit swap)"
DVAL_SYNC_COMMENT = "// P7: DVal sync (Swap Sword away clears stale flag)"
DVAL_PROBE = "b4_has_dval_sword = 0"
TORCH_OFFER_RE = re.compile(r"^(\s*)-> (offer_pack\(|offer_meals\(|offer_laumspur_potion_pickup\()")
WEAPON_OFFER_RE = re.compile(r"^(\s*)-> offer_weapon\(")

# Each op: ("str"|"regex", old, new) exact-once per knot (P2-style: gates +
# divert targets + markers only, labels via captures). New carries `// P7:`.
PATCHES = {
    84: [("str",
          "// P5: forced take (source place-in-pocket; grant backpack if missing, no swap)\n"
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "}\n"
          "~ add_pack(Scroll)\n"
          "**Took Scroll.**",
          "// P5: forced take (source place-in-pocket; grant backpack if missing, no swap)\n"
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "}\n"
          "// P7: loud result (full-pack swap fallback; unconditional print lied)\n"
          "~ temp got84 = add_pack(Scroll)\n"
          "{ got84 == 1:\n"
          "    **Took Scroll.**\n"
          "}\n"
          "{ got84 == 0:\n"
          "    -> offer_pack(Scroll) ->\n"
          "}")],
    22: [("str",
          "{ weapons ? Sword == 0:\n"
          "    ~ b4_has_dval_sword = 0\n"
          "}\n"
          "**Dropped one item. Pack: {pack}. Meals: {meals}. Weapons: {weapons}.**",
          "{ weapons ? Sword == 0:\n"
          "    ~ b4_has_dval_sword = 0\n"
          "}\n"
          "// P7: loud result (empty pack+meals+weapons drops nothing)\n"
          "{ dropped22 == 1:\n"
          "    **Dropped one item. Pack: {pack}. Meals: {meals}. Weapons: {weapons}.**\n"
          "}\n"
          "{ dropped22 == 0:\n"
          "    **Nothing to drop.**\n"
          "}")],
    222: [("str",
           "-> offer_weapon(Sword) ->\n"
           "{ had_sword222 == 1:\n"
           "    ~ b4_has_dval_sword = 1\n"
           "}\n"
           "{ had_sword222 == 0 and weapons ? Sword:\n"
           "    ~ b4_has_dval_sword = 1\n"
           "}",
           "-> offer_weapon(Sword) ->\n"
           "// P7: DVal sync (Swap Sword away clears stale flag; set-logic below re-asserts)\n"
           "{ weapons ? Sword == 0:\n"
           "    ~ b4_has_dval_sword = 0\n"
           "}\n"
           "{ had_sword222 == 1:\n"
           "    ~ b4_has_dval_sword = 1\n"
           "}\n"
           "{ had_sword222 == 0 and weapons ? Sword:\n"
           "    ~ b4_has_dval_sword = 1\n"
           "}\n"
           "// P7: DVal flag print (engine print shows only generic Sword)\n"
           "{ b4_has_dval_sword == 1:\n"
           "    **Marked Captain D'Val's Sword.**\n"
           "}")],
    165: [("str",
           "    // P5: decline-leg meal consumption (w0; feast leg free)\n"
           "    ~ require_meal(0)\n"
           "    ~ check_death()\n"
           "    {lw_dead:\n"
           "        -> game_over\n"
           "    }\n"
           "    -> sect13",
           "    // P5: decline-leg meal consumption (w0; feast leg free)\n"
           "    ~ require_meal(0)\n"
           "    ~ check_death()\n"
           "    {lw_dead:\n"
           "        -> game_over\n"
           "    }\n"
           "    // P7: potion parity (13 meal knots offer after eating; decline-leg eats too)\n"
           "    -> offer_laumspur_potion ->\n"
           "    -> sect13")],
    291: [("str",
           "+ [Alternatively you can retrace your steps",
           "// P7: label shorten (85->67, filler drop, 0 divert)\n"
           "+ [Retrace your steps"),
          ("str",
           "**Alternatively you can retrace your steps",
           "**Retrace your steps")],
}


def _sync_pass(kind, errors):
    """Insert per-offer sync lines; line-level idempotent (own probe)."""
    if kind == "torch":
        offer_re, probe, lookahead = TORCH_OFFER_RE, TORCH_SYNC_CALL, 3
    else:
        offer_re, probe, lookahead = WEAPON_OFFER_RE, DVAL_PROBE, 7
    patched_knots, inserted = [], 0
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid in sorted(knots):
            lines = knots[sid].split("\n")
            out, changed = [], False
            for i, ln in enumerate(lines):
                out.append(ln)
                m = offer_re.match(ln)
                if not m or ln.strip().startswith("//"):
                    continue
                indent = m.group(1)
                window = "\n".join(lines[i + 1:i + 1 + lookahead])
                if probe in window:
                    continue
                if kind == "torch":
                    out.append(indent + TORCH_SYNC_COMMENT)
                    out.append(indent + TORCH_SYNC_CALL)
                else:
                    out.append(indent + DVAL_SYNC_COMMENT)
                    out.append(indent + "{ weapons ? Sword == 0:")
                    out.append(indent + "    ~ b4_has_dval_sword = 0")
                    out.append(indent + "}")
                changed, inserted = True, inserted + 1
            if changed:
                knots[sid] = "\n".join(out)
                patched_knots.append(sid)
                dirty = True
        if dirty:
            out_all = [head]
            for sid, _s, _e in spans:
                out_all.append(knots[sid])
            write_text(p, "".join(out_all))
    return patched_knots, inserted


def main():
    errors = []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P7 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: rules.ink P7 requirements (fail loudly before inklecate).
    rules = read_text(RULES) if RULES.exists() else ""
    if "function b4_sync_torch_swap" not in rules:
        errors.append("rules.ink missing function b4_sync_torch_swap; apply P7 rules patch first")
    # Phase C: generic sync passes (explicit first so 222/84 satisfy probes).
    torch_knots, torch_n = _sync_pass("torch", errors)
    dval_knots, dval_n = _sync_pass("dval", errors)
    # Phase D: quirk verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    k = tables.get(84, "")
    if "~ temp got84 = add_pack(Scroll)" not in k:
        errors.append("sect84 got84 capture missing")
    if "-> offer_pack(Scroll) ->" not in k:
        errors.append("sect84 full-pack swap fallback missing")
    k = tables.get(22, "")
    if "{ dropped22 == 1:" not in k or "**Nothing to drop.**" not in k:
        errors.append("sect22 conditional dropped print missing")
    k = tables.get(222, "")
    if "Marked Captain D'Val's Sword" not in k:
        errors.append("sect222 DVal flag print missing")
    if "// P7: DVal sync" not in k:
        errors.append("sect222 DVal sync missing")
    k = tables.get(165, "")
    if "-> offer_laumspur_potion ->" not in k:
        errors.append("sect165 decline-leg potion offer missing")
    k = tables.get(291, "")
    if "Retrace your steps back to the gallery" not in k:
        errors.append("sect291 shortened label missing")
    if "Alternatively you can retrace" in k:
        errors.append("sect291 old label remains")
    for sid, knot in sorted(tables.items()):
        lines = knot.split("\n")
        for i, ln in enumerate(lines):
            if ln.strip().startswith("//"):
                continue
            if TORCH_OFFER_RE.match(ln):
                window = "\n".join(lines[i + 1:i + 4])
                if TORCH_SYNC_CALL not in window:
                    errors.append(f"sect{sid} torch sync missing after offer")
            if WEAPON_OFFER_RE.match(ln):
                window = "\n".join(lines[i + 1:i + 8])
                if DVAL_PROBE not in window:
                    errors.append(f"sect{sid} DVal sync missing after offer_weapon")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p7: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p7: torch sync knots={sorted(torch_knots)} inserted={torch_n}")
    print(f"p7: dval sync knots={sorted(dval_knots)} inserted={dval_n}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p7: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
