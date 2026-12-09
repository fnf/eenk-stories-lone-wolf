#!/usr/bin/env python3
"""P6 ills/small/sect-specials for Book 14 (idempotent).

Large ills: 20 illN.png already via draft figure capture, verified 1:1
against source figure->sect map (ill1-20 -> sect
14/22/37/53/72/89/142/150/169/193/218/226/229/263/281/293/300/318/328/350;
placement + PNG presence in build/full + source byte-identity checked
fail-loud in this pass). map.png skipped v1 (frontmatter map.htm only,
0 sects; B13/B1-12 parity).

Small figures: 14 placements / 12 unique (small1-12; s6 x2
88/235 + s12 x2 279/303, rest x1) via figure-position insertion
(para-count, prose-free) + PNG copy to build/full.

Sect-png specials: 4 placements / 4 unique (sect127.png/sect181.png/
sect220.png/sect319.png at sects127/181/220/319, the P2 riddle-divert
sects) same insertion + copy. No earlier-book precedent (repo-wide
search: no enrich_p6/p13 handles sect*.png self-linked figures), so
ruling is source filename kept verbatim in build/full + `# IMAGE:
sectNNN.png` (no rename/collision: distinct from ill/small/cover).

Census: 38 maintext <figure> placements in 350 sects = 20 large +
14 small + 4 sect-specials; 36 distinct inline PNGs. Frontmatter-only
figures (action.htm 6 ac*.png, crtable.htm crtneg/crtpos, map.htm
map.png, random.htm random.png) are display-only, 0 sects, not copied.

K == source maintext <p> count before the <figure> in sect*.htm,
calibrated 1:1 against all 20 draft large ills (Ink prose-before-IMAGE
== source <p>-before-figure, 20/20 re-verified at P6 against current
draft: section numbers are never printed, so no heading adjustment
needed).
K distribution (insert pass): K6 x1 (248) + K5 x1 (220) + K3 x2
(127/319) + K2 x5 (1/181/250/279/309), rest K1 x9.

Cover EPUB via draft (480x800 cover-fit when Pillow present, per
requirements.txt); packaging (.media/bin flags) is run by
tools/build.py --with-media -> tools/package_media.py (expected
38 ENKM entries = 36 inline distinct + cover + thumbnail).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book14/rules.ink post-P5 (no P6 rules change; ills section-side only).

Idempotent: insert pass skips knots containing the IMAGE line. Fails loudly
(exit 1) if any pattern missing.

Insert pass skips === header when counting paras (B6 P8 off-by-one lesson).

"""
import filecmp
import json
import os
import re
import shutil
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts)

HERE = Path(__file__).resolve().parent
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks

# P6: MARKER intentionally unused for explicit (PATCHES={} ills-only; insert_pass emits literal // P6:; kept for harness parity)
MARKER = "// P6:"

# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 14, 2: 22, 3: 37, 4: 53, 5: 72, 6: 89, 7: 142, 8: 150,
    9: 169, 10: 193, 11: 218, 12: 226, 13: 229, 14: 263, 15: 281,
    16: 293, 17: 300, 18: 318, 19: 328, 20: 350,
}

# Insert figures: sid -> (file, fig_after Kth prose para, kind).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source maintext <p> count before the <figure> in sect*.htm
# (B11/B12/B13-verified method; B14-calibrated 20/20 on draft large ills).
# Small: 14 placements / 12 uniques (s6 x2 88/235, s12 x2 279/303).
# Sect specials: 4 placements / 4 uniques, source filename verbatim.
INSERT_MAP = {
    1: ("small5.png", 2, "small"),
    82: ("small4.png", 1, "small"),
    85: ("small8.png", 1, "small"),
    88: ("small6.png", 1, "small"),
    127: ("sect127.png", 3, "sect-special"),
    181: ("sect181.png", 2, "sect-special"),
    200: ("small7.png", 1, "small"),
    220: ("sect220.png", 5, "sect-special"),
    224: ("small9.png", 1, "small"),
    227: ("small10.png", 1, "small"),
    235: ("small6.png", 1, "small"),
    240: ("small3.png", 1, "small"),
    248: ("small11.png", 6, "small"),
    250: ("small2.png", 2, "small"),
    279: ("small12.png", 2, "small"),
    303: ("small12.png", 1, "small"),
    309: ("small1.png", 2, "small"),
    319: ("sect319.png", 3, "sect-special"),
}

# No explicit PATCHES for minimal P6 (ills only; review labels deferred to P9/P10 reviews, not P5 danger).
PATCHES = {}

# P5 danger verify-only (not re-patched): 2 legs / 2 knots + 1 notice leg.
DANGER_MAP = {85: 153, 328: 15}
NOTICE_MAP = {239: 137}


def jpeg_dims(path):
    """(w, h) from JPEG SOF marker via stdlib only, else None."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack_from(">HH", data, i + 5)
            return (w, h)
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seglen = struct.unpack_from(">H", data, i + 2)[0]
        if seglen < 2:
            return None
        i += 2 + seglen
    return None


def source_dir():
    """Materials subdir holding sect*.htm + PNGs (B13 small_pass pattern)."""
    cfg = json.loads((BOOK14 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def source_figure_k(src_dir, sect, fname):
    """K = maintext <p> count before <figure> referencing fname (None if absent)."""
    p = src_dir / f"sect{sect}.htm"
    if not p.exists():
        return None
    txt = p.read_text(encoding="utf-8", errors="replace")
    mt = txt.find("maintext")
    base = mt if mt >= 0 else 0
    for fm in re.finditer(r"<figure[^>]*>(.*?)</figure>", txt, re.S | re.I):
        if fname in fm.group(1):
            return len(re.findall(r"<p\b", txt[base:fm.start()], re.I))
    return None


def insert_pass(errors):
    """Insert small/sect-special IMAGE at figure position (para-count) + copy PNGs."""
    src_dir = source_dir()
    uniq = sorted({fn for fn, _k, _kind in INSERT_MAP.values()})
    copied, missing = [], []
    for name in uniq:
        src = src_dir / name
        dst = FULL / name
        if not src.exists():
            alt = HERE.parents[1] / "Materials" / name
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
            errors.append(f"insert copy {name} failed: {e}")
    if missing:
        errors.append(f"insert PNGs missing in {src_dir}: {missing}")

    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, (ins_file, k, kind) in sorted(INSERT_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if f"# IMAGE: {ins_file}" in knot:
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
                errors.append(f"sect{sid} {kind} insert want {k} prose, got {len(prose_idx)}")
                continue
            insert_at = prose_idx[k - 1] + 1
            marker_line = f"// P6: {kind} illustration {ins_file} (figure position, reuse)\n"
            image_line = f"# IMAGE: {ins_file}\n"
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


def prose_before_image(knot, fname):
    """Count non-code prose lines before the `fname` IMAGE line (None if absent)."""
    cnt = 0
    for ln in knot.splitlines():
        s = ln.strip()
        if s == f"# IMAGE: {fname}":
            return cnt
        if not s:
            continue
        if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):
            continue
        cnt += 1
    return None


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 14 first")
    if res is None:
        return 1
    patched, skipped = res
    s_patched, s_skipped, copied = insert_pass(errors)
    src_dir = source_dir()
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # P5 intact verify (danger 2F/2K + notice 1, not re-patched).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing (P5 drift)")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P5 drift)")
    for sid, tgt in NOTICE_MAP.items():
        if sid in tables and "// P5: entry notice" not in tables[sid]:
            errors.append(f"sect{sid} notice marker missing (P5 drift)")
        if sid in tables and re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} notice leg ->sect{tgt} wrongly danger-marked (P5 drift)")
    # Large ills verify: 1:1 source figure->sect map, 20 placements/uniques.
    ill_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: ill"):
                ill_hits.setdefault(s.split(":", 1)[1].strip(), []).append(sid)
    want_ill = {f"ill{n}.png": [sid] for n, sid in LARGE_MAP.items()}
    if ill_hits != want_ill:
        mism = sorted(n for n in set(ill_hits) | set(want_ill)
                      if ill_hits.get(n) != want_ill.get(n))
        errors.append(f"large ill 1:1 map mismatch for {mism}: "
                      f"got { {n: ill_hits.get(n) for n in mism} } "
                      f"want { {n: want_ill.get(n) for n in mism} }")
    for n in range(1, 21):
        png = FULL / f"ill{n}.png"
        if not png.exists() or png.stat().st_size == 0:
            errors.append(f"large ill PNG missing/empty in build/full: ill{n}.png")
        else:
            src_png = src_dir / f"ill{n}.png"
            if not src_png.exists():
                errors.append(f"large ill source PNG missing: ill{n}.png")
            elif not filecmp.cmp(src_png, png, shallow=False):
                errors.append(f"large ill PNG byte-identity mismatch: ill{n}.png")
    # Calibration: source K == Ink prose-before-IMAGE on all 20 large ills,
    # and source K == INSERT_MAP K on all 18 insert placements.
    calib_ok = 0
    for n, sid in sorted(LARGE_MAP.items()):
        if sid not in tables:
            continue
        src_k = source_figure_k(src_dir, sid, f"ill{n}.png")
        got_k = prose_before_image(tables[sid], f"ill{n}.png")
        if src_k is None or got_k != src_k:
            errors.append(f"sect{sid} ill{n}.png calibration want srcK={src_k}, got {got_k}")
        else:
            calib_ok += 1
    for sid, (ins_file, k, _kind) in sorted(INSERT_MAP.items()):
        src_k = source_figure_k(src_dir, sid, ins_file)
        if src_k != k:
            errors.append(f"sect{sid} {ins_file} source K want {k}, got {src_k}")
    # Insert verify: 18 placements (14 small + 4 sect-specials), exact file + position per sid.
    ins_hits = {}
    for sid, txt in tables.items():
        hits = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small") or s.startswith("# IMAGE: sect"):
                hits.append(s.split(":", 1)[1].strip())
        if hits:
            ins_hits[sid] = hits
    want_ins = {sid: [fn] for sid, (fn, _k, _kind) in INSERT_MAP.items()}
    if ins_hits != want_ins:
        mism = sorted(set(ins_hits) | set(want_ins))
        mism = [sid for sid in mism if ins_hits.get(sid) != want_ins.get(sid)]
        errors.append(f"insert placements want 18 exact, mismatch sids={mism}: "
                      f"got { {s: ins_hits.get(s) for s in mism} } "
                      f"want { {s: want_ins.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in ins_hits.values())}")
    small_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "small"}
    sect_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "sect-special"}
    if len(small_uniq) != 12:
        errors.append(f"small unique want 12, got {len(small_uniq)}: {sorted(small_uniq)}")
    if len(sect_uniq) != 4:
        errors.append(f"sect-special unique want 4, got {len(sect_uniq)}: {sorted(sect_uniq)}")
    for sid, (fn, k, _kind) in sorted(INSERT_MAP.items()):
        if sid not in tables:
            continue
        got_k = prose_before_image(tables[sid], fn)
        if got_k != k:
            errors.append(f"sect{sid} {fn} position want after prose {k}, got {got_k}")
        png = FULL / fn
        if not png.exists() or png.stat().st_size == 0:
            errors.append(f"insert PNG missing/empty in build/full: {fn}")
        elif not filecmp.cmp(src_dir / fn, png, shallow=False):
            if (src_dir / fn).exists():
                errors.append(f"insert PNG byte-identity mismatch: {fn}")
    # Total IMAGE inventory: 38 placements / 36 distinct inline PNGs.
    all_hits = []
    for txt in tables.values():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                all_hits.append(s.split(":", 1)[1].strip())
    if len(all_hits) != 38 or len(set(all_hits)) != 36:
        errors.append(f"IMAGE inventory want 38 placements/36 distinct, got {len(all_hits)}/{len(set(all_hits))}")
    # Frontmatter skip verify (v1: no map/ac/crt/random IMAGE).
    for pref in ("map", "ac", "crt", "random"):
        badn = sum(1 for fn in all_hits if fn.startswith(pref))
        if badn != 0:
            errors.append(f"frontmatter IMAGE prefix {pref} want 0 (skipped v1), got {badn}")
    # Cover verify (draft 480x800 cover-fit, EPUB-derived; Pillow per requirements.txt).
    cover = FULL / "cover.jpg"
    if not cover.exists():
        errors.append("cover.jpg missing in build/full (want draft EPUB 480x800)")
    elif jpeg_dims(cover) != (480, 800):
        errors.append(f"cover.jpg dims want 480x800, got {jpeg_dims(cover)} {cover.stat().st_size}B (want draft cover-fit with Pillow)")
    elif cover.stat().st_size < 50000:
        errors.append(f"cover.jpg too small {cover.stat().st_size}B (want ~100KB+ 480x800)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/16")
    print(f"p6: calibration {calib_ok}/20")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
