#!/usr/bin/env python3
"""P6 ills/small for Book 9 (idempotent).

Ills: 20 small-figure placements (12 unique small1-12.png, s3/s4/s6/s8 x2
+ s10/s12 x3 reuse) via figure-position insertion (para-count, prose-free)
+ PNG copy to build/full. 20 large ills (ill1-20) already via draft figure
capture; map.png skipped v1 (B1-8 parity). Cover EPUB 480x800 via draft;
package_media packs 20+12+cover+thumb.

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book09/rules.ink P4 (no P6 rules change; ills section-side only).

Idempotent: small pass skips knots containing small IMAGE. Fails loudly
(exit 1) if any pattern missing.

Small pass skips === header when counting paras (B6 P8 off-by-one lesson).

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import filecmp
import re
import shutil
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts)

HERE = Path(__file__).resolve().parent
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks

MARKER = "// P6:"

# Small figures: sid -> (small file, fig_after Kth prose para, source-verified).
# K counts non-code ink prose lines (skip === header, code, choices, tags).
# s3 x2 (61+122), s4 x2 (58+137), s6 x2 (1+2), s8 x2 (80+88),
# s10 x3 (87+188+214), s12 x3 (69+126+240); s6 at sect1 K4 (split 2+1+2),
# s12 at sect126 K2; rest K1.
SMALL_MAP = {
    1: ("small6.png", 4),
    2: ("small6.png", 1),
    27: ("small7.png", 1),
    58: ("small4.png", 1),
    61: ("small3.png", 1),
    69: ("small12.png", 1),
    80: ("small8.png", 1),
    87: ("small10.png", 1),
    88: ("small8.png", 1),
    122: ("small3.png", 1),
    124: ("small11.png", 1),
    126: ("small12.png", 2),
    137: ("small4.png", 1),
    150: ("small5.png", 1),
    179: ("small9.png", 1),
    188: ("small10.png", 1),
    214: ("small10.png", 1),
    240: ("small12.png", 1),
    250: ("small1.png", 1),
    350: ("small2.png", 1),
}

# No explicit PATCHES for minimal P6 (ills only; review labels deferred Phase 5).
PATCHES = {}


def small_pass(errors):
    """Insert small IMAGE at figure position (para-count) + copy PNGs."""
    import json as _json
    import os as _os
    cfg = _json.loads((BOOK09 / "book.json").read_text(encoding="utf-8"))
    mat_env = _os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    src_dir = mat / cfg["materials_dir"] / cfg["source_subdir"]
    copied, missing = [], []
    for i in range(1, 13):
        name = f"small{i}.png"
        src = src_dir / name
        dst = FULL / name
        if not src.exists():
            alt = HERE.parents[1] / "Materials" / cfg["materials_dir"] / cfg["source_subdir"] / name
            if alt.exists():
                src = alt
            else:
                missing.append(name)
                continue
        try:
            if not dst.exists() or not filecmp.cmp(src, dst, shallow=False):
                shutil.copy2(src, dst)
            copied.append(name)
        except Exception as e:
            errors.append(f"small copy {name} failed: {e}")
    if missing:
        errors.append(f"small PNGs missing in {src_dir}: {missing}")

    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, (small_file, k) in sorted(SMALL_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if f"# IMAGE: {small_file}" in knot:
                skipped.append(sid)
                continue
            lines = knot.splitlines(keepends=True)
            prose_idx = []
            for idx, ln in enumerate(lines):
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):
                    continue
                prose_idx.append(idx)
            if len(prose_idx) < k:
                errors.append(f"sect{sid} small insert want {k} prose, got {len(prose_idx)}")
                continue
            insert_at = prose_idx[k - 1] + 1
            marker_line = f"// P6: small illustration {small_file} (figure position, reuse)\n"
            image_line = f"# IMAGE: {small_file}\n"
            lines.insert(insert_at, marker_line + image_line)
            knots[sid] = "".join(lines)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped, copied


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        return 1
    patched, skipped = res
    s_patched, s_skipped, copied = small_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Danger intact verify (P5 5 legs + 3 notices, not re-patched).
    for sid, tgt in [(55, 211), (108, 340), (272, 340), (278, 44), (288, 211)]:
        if sid in tables and f"-> sect{tgt}" not in tables[sid]:
            errors.append(f"sect{sid} danger divert {tgt} missing (P5 drift)")
        elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P5 drift)")
    if "without a Psychic Ring or the Dagger of Vashna" not in tables.get(210, ""):
        errors.append("sect210 Ring/Vashna notice missing (P5 drift)")
    if "without the Sommerswerd" not in tables.get(307, ""):
        errors.append("sect307 Sword notice missing (P5 drift)")
    if "without the Sommerswerd" not in tables.get(324, ""):
        errors.append("sect324 Sword notice missing (P5 drift)")
    # Small verify: 20 placements, 12 unique.
    small_hits = [sid for sid in SMALL_MAP if sid in tables and "# IMAGE: small" in tables[sid]]
    if len(small_hits) != 20:
        errors.append(f"small placements want 20, got {len(small_hits)} missing={sorted(set(SMALL_MAP) - set(small_hits))}")
    uniq = set()
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small"):
                uniq.add(s.split(":", 1)[1].strip())
    if len(uniq) != 12:
        errors.append(f"small unique want 12, got {len(uniq)}: {sorted(uniq)}")
    illn = sum(1 for _sid, txt in tables.items() for ln in txt.splitlines() if ln.strip().startswith("# IMAGE: ill"))
    if illn != 20:
        errors.append(f"large ills want 20, got {illn}")
    # Cover verify (draft 480x800, EPUB-derived).
    cover = FULL / "cover.jpg"
    if not cover.exists():
        errors.append("cover.jpg missing in build/full (want draft EPUB 480x800)")
    elif cover.stat().st_size < 50000:
        errors.append(f"cover.jpg too small {cover.stat().st_size}B (want ~193KB 480x800)")
    # --- tunnel-sweep: temp-in-tunnel crash lock (sect5 prize5) ----------
    # A temp declared in a knot is invisible inside a tunnel-called
    # stitch of the same knot (inkcpp_cl "Could not find variable" on
    # sect5 entry: -> prize5 -> with took5 declared outside). Lock: no
    # same-knot stitch tunnel call whose target span references a temp
    # declared before the call in that knot.
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            klines = text[s:e].splitlines()
            stitches = {}
            for pos, ln in enumerate(klines):
                gm = re.match(r"-\s*\((\w+)\)", ln.strip())
                if gm:
                    stitches[gm.group(1)] = pos
            temps = {}
            for pos, ln in enumerate(klines):
                tm = re.search(r"~\s*temp\s+(\w+)", ln)
                if tm and tm.group(1) not in temps:
                    temps[tm.group(1)] = pos
            for pos, ln in enumerate(klines):
                cm = re.search(r"->\s*(\w+)\s*->", ln)
                if not cm or cm.group(1) not in stitches:
                    continue
                spos = stitches[cm.group(1)]
                ends = [q for q in stitches.values() if q > spos]
                epos = (min(ends) - 1) if ends else len(klines) - 1
                body = "\n".join(klines[spos:epos + 1])
                for tname, tpos in temps.items():
                    if tpos < pos and re.search(rf"\b{re.escape(tname)}\b", body):
                        errors.append(f"sect{sid} temp {tname} used inside tunnel-called stitch {cm.group(1)} (tunnel-sweep crash lock)")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: small patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/12")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
