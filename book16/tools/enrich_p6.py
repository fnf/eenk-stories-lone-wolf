#!/usr/bin/env python3
"""P6 ills/small for Book 16 (idempotent).

Large ills: 20 illN.png already via draft figure capture, verified 1:1
against source figure->sect map (ill1-20 -> sect
11/21/48/60/84/97/128/152/163/175/202/215/226/241/250/261/285/319/327/345;
placement + PNG present in build/full + source byte-identity checked
fail-loud in this pass). Per-section <figure> scan is authoritative;
the source illustration index illstrat.htm is also fail-loud checked
here (first 20 sect hrefs == large map in order, next 24 == sorted
small-placement sects; B16 mismatches 0, unlike B15 sect265-vs-266).

Small figures: 24 placements / 14 unique (small1-14; s6 x6
6/63/94/110/157/162, s2 x2 62/332, s3 x2 188/247, s9 x2 12/279,
s10 x2 8/339, s11 x2 53/220, rest x1) via figure-position insertion
(para-count, prose-free) + PNG copy to build/full.

Sect-png specials: 0 placements (source census verified; a full
source figure census in this pass fails loud on any sect*.png or
other unmapped placement, so none can be silently dropped).

Census: 44 maintext <figure> placements in 350 sects = 20 large +
24 small + 0 sect-specials; 34 distinct inline PNGs. Frontmatter-only
figures (action.htm 6 ac*.png, crtable.htm crtneg/crtpos, map.htm
map.png, random.htm random.png, discplnz.htm discipline icons,
equipmnt.htm item icons, illN.htm pages duplicating the large ills)
are display-only, 0 sects, not copied.

K == source maintext <p> count before the <figure> in sect*.htm,
calibrated 1:1 against all 20 draft large ills (Ink prose-before-IMAGE
== source <p>-before-figure, 20/20 re-verified at P6 against current
draft: section numbers are never printed, so no heading adjustment
needed).
K distribution (insert pass): K3 x5 (8/62/164/235/339) +
K2 x2 (87/105), rest K1 x17.

Cover EPUB via draft (480x800 cover-fit when Pillow present, per
requirements.txt); packaging (.media/bin flags) is run by
tools/build.py --with-media -> tools/package_media.py (expected
36 ENKM entries = 34 inline distinct + cover + thumbnail).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book16/rules.ink post-P5 (no P6 rules change; ills section-side only).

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
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks

# P6: MARKER intentionally unused for explicit (PATCHES={} ills-only; insert_pass emits literal // P6:; kept for harness parity)
MARKER = "// P6:"

# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 11, 2: 21, 3: 48, 4: 60, 5: 84, 6: 97, 7: 128, 8: 152,
    9: 163, 10: 175, 11: 202, 12: 215, 13: 226, 14: 241, 15: 250,
    16: 261, 17: 285, 18: 319, 19: 327, 20: 345,
}

# Insert figures: sid -> (file, fig_after Kth prose para, kind).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source maintext <p> count before the <figure> in sect*.htm
# (B11/B12/B13/B14/B15-verified method; B16-calibrated 20/20 on draft large ills).
# Small: 24 placements / 14 uniques (s6 x6 6/63/94/110/157/162,
# s2 x2 62/332, s3 x2 188/247, s9 x2 12/279, s10 x2 8/339,
# s11 x2 53/220, rest x1). Sect specials: 0 (census-verified, fail-loud scan below).
INSERT_MAP = {
    6: ("small6.png", 1, "small"),
    8: ("small10.png", 3, "small"),
    12: ("small9.png", 1, "small"),
    53: ("small11.png", 1, "small"),
    62: ("small2.png", 3, "small"),
    63: ("small6.png", 1, "small"),
    87: ("small5.png", 2, "small"),
    94: ("small6.png", 1, "small"),
    105: ("small12.png", 2, "small"),
    110: ("small6.png", 1, "small"),
    133: ("small1.png", 1, "small"),
    137: ("small4.png", 1, "small"),
    157: ("small6.png", 1, "small"),
    162: ("small6.png", 1, "small"),
    164: ("small13.png", 3, "small"),
    188: ("small3.png", 1, "small"),
    194: ("small8.png", 1, "small"),
    218: ("small7.png", 1, "small"),
    220: ("small11.png", 1, "small"),
    235: ("small14.png", 3, "small"),
    247: ("small3.png", 1, "small"),
    279: ("small9.png", 1, "small"),
    332: ("small2.png", 1, "small"),
    339: ("small10.png", 3, "small"),
}

# No explicit PATCHES for minimal P6 (ills only; review labels deferred to P9/P10 reviews, not P5 danger).
PATCHES = {}

# P5 danger verify-only (not re-patched): 1 leg / 1 knot + 0 notice legs.
DANGER_MAP = {235: 141}
NOTICE_MAP = {}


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
    """Materials subdir holding sect*.htm + PNGs (B14 small_pass pattern)."""
    cfg = json.loads((BOOK16 / "book.json").read_text(encoding="utf-8"))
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


def source_census(src_dir):
    """{file: [(sect, K)]} over all sect*.htm figures (prose-free).

    K = maintext <p> count before the <figure>. Fails loud upstream if a
    placement exists that LARGE_MAP/INSERT_MAP do not account for.
    """
    census = {}
    sect_files = []
    for q in src_dir.glob("sect*.htm"):
        m = re.fullmatch(r"sect(\d+)\.htm", q.name)
        if m:
            sect_files.append((int(m.group(1)), q))
    for sid, p in sorted(sect_files):
        txt = p.read_text(encoding="utf-8", errors="replace")
        mt = txt.find("maintext")
        base = mt if mt >= 0 else 0
        for fm in re.finditer(r"<figure[^>]*>(.*?)</figure>", txt, re.S | re.I):
            k = len(re.findall(r"<p\b", txt[base:fm.start()], re.I))
            for src in re.findall(r"<img[^>]+src=[\"']([^\"']+)[\"']",
                                  fm.group(1), re.I):
                fn = src.replace("\\", "/").rsplit("/", 1)[-1]
                census.setdefault(fn, []).append((sid, k))
    return census


def illstrat_sects(src_dir):
    """Ordered sect numbers linked from illstrat.htm ([] if index absent).

    B16 index lists the 20 large sects first (ill order), then the 24
    small-placement sects sorted; compared fail-loud in main (0 mismatches
    expected, unlike B15 sect265-vs-266 index erratum).
    """
    p = src_dir / "illstrat.htm"
    if not p.exists():
        return []
    txt = p.read_text(encoding="utf-8", errors="replace")
    return [int(x) for x in re.findall(r"href=[\"']sect(\d+)\.htm[\"']", txt, re.I)]


def insert_pass(errors):
    """Insert small IMAGE at figure position (para-count) + copy PNGs."""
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
                              draft_hint="run draft.py --book 16 first")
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
    # P5 intact verify (danger 2F/2K + notice 0, not re-patched).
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
    # Source census reconcile: 44 placements = 20 large + 24 small + 0
    # sect-specials / other. Any unmapped source figure fails loud here.
    census = source_census(src_dir)
    want_census = {}
    for n, sid in sorted(LARGE_MAP.items()):
        want_census.setdefault(f"ill{n}.png", []).append(
            (sid, source_figure_k(src_dir, sid, f"ill{n}.png")))
    for sid, (fn, k, _kind) in sorted(INSERT_MAP.items()):
        want_census.setdefault(fn, []).append((sid, k))
    total_census = sum(len(v) for v in census.values())
    if census != want_census:
        mism = sorted(set(census) | set(want_census))
        mism = [fn for fn in mism if census.get(fn) != want_census.get(fn)]
        errors.append(f"source census mismatch for {mism}: "
                      f"got { {fn: census.get(fn) for fn in mism} } "
                      f"want { {fn: want_census.get(fn) for fn in mism} } "
                      f"total={total_census}")
    if total_census != 44:
        errors.append(f"source census total want 44 placements, got {total_census}")
    sectpng = sorted(fn for fn in census if re.fullmatch(r"sect\d+\.png", fn))
    if sectpng:
        errors.append(f"sect-png specials want 0 (B16 census), got {sectpng}")
    # Illstrat index reconcile (B16-only fail-loud; B15 index was not used).
    illstrat = illstrat_sects(src_dir)
    want_illstrat = ([LARGE_MAP[n] for n in range(1, 21)]
                     + sorted(INSERT_MAP))
    illstrat_ok = 1 if illstrat == want_illstrat else 0
    if not illstrat_ok:
        errors.append(f"illstrat sect list mismatch: got {illstrat} "
                      f"want {want_illstrat}")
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
    # and source K == INSERT_MAP K on all 24 insert placements.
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
    # Insert verify: 24 placements (24 small + 0 sect-specials), exact file + position per sid.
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
        errors.append(f"insert placements want 24 exact, mismatch sids={mism}: "
                      f"got { {s: ins_hits.get(s) for s in mism} } "
                      f"want { {s: want_ins.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in ins_hits.values())}")
    small_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "small"}
    sect_uniq = {fn for fn, _k, kind in INSERT_MAP.values() if kind == "sect-special"}
    if len(small_uniq) != 14:
        errors.append(f"small unique want 14, got {len(small_uniq)}: {sorted(small_uniq)}")
    if len(sect_uniq) != 0:
        errors.append(f"sect-special unique want 0, got {len(sect_uniq)}: {sorted(sect_uniq)}")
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
    # Total IMAGE inventory: 44 placements / 34 distinct inline PNGs.
    all_hits = []
    for txt in tables.values():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE:"):
                all_hits.append(s.split(":", 1)[1].strip())
    if len(all_hits) != 44 or len(set(all_hits)) != 34:
        errors.append(f"IMAGE inventory want 44 placements/34 distinct, got {len(all_hits)}/{len(set(all_hits))}")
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
    # R5/tunnel-sweep (book16): chunk tunnel-return crash lock. Section
    # knots are entered by normal divert; a bare tunnel-return in a weave
    # branch pops an empty frame stack and crashes inkcpp_cl (B21 R2 / B29
    # R5 class). Legit tunnels live in rules.ink/engine, never in chunks.
    # Audit-only (PATCHES stays {}). No pre-existing blob var in this p6,
    # so blob is built from CHUNKS here (B29 pattern).
    blob = "".join(read_text(FULL / fname) for fname in CHUNKS)
    if blob.count("->->") != 0:
        errors.append(f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book16 crash lock)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: insert patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/14")
    print(f"p6: calibration {calib_ok}/20")
    print(f"p6: illstrat {len(illstrat)}/44 sects match={illstrat_ok}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
