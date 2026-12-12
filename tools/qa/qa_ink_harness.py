#!/usr/bin/env python3
"""Executable Ink harness pilot — drives the REAL compiled Ink runtime.

Runs the compiled bookNN_full.json through inkcpp_cl play mode (`-p`) on a
scratch copy in a temp dir (play mode drops a .bin beside the JSON, so it
must never run on the repo build dir), feeds choices at each `?>` prompt,
and optionally verifies snapshot (-1) + restore equivalence.

Choice counts are parsed from the trailing `N:` listing run immediately
before each prompt. Policies: `first` (always 1) or `random` (seeded).
`--rnt D` recompiles a scratch variant whose shared toolkit roll_rnt()
returns the constant digit D (creation rolls included; smoke/sweep use).

Output is counts/hashes/exit codes only — NEVER story text.
Exit 0 pass, 1 harness fail, 2 usage/env error. Stdlib only.

Pilot scope (Dec 12 refinement plan A): B01 + B29. Not wired into any
book.json qa list yet; run manually:
  py -3 tools/qa/qa_ink_harness.py --book 01 --steps 300
  py -3 tools/qa/qa_ink_harness.py --book 29 --steps 300 --rnt 9
Env: INKCPP_CL / INKLECATE override; else PATH; else the documented
eenky 0.2.7 toolchain at D:/Programs/eenky-0.2.7-win/resources/ink.
"""
import argparse
import collections
import hashlib
import os
import pathlib
import random
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

LW_ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
TOOLCHAIN_INK = pathlib.Path(r"D:/Programs/eenky-0.2.7-win/resources/ink")
PROMPT = b"?>"
CHOICE_LINE_RE = re.compile(r"^\s*(\d+):\s")
RNT_LINE = "~ return RANDOM(0, 9)"


def resolve_tool(env_name, path_names, candidates):
    env = os.environ.get(env_name)
    if env and (pathlib.Path(env).exists() or shutil.which(env)):
        return env
    for name in path_names:
        hit = shutil.which(name)
        if hit:
            return hit
    for cand in candidates:
        if cand.exists():
            return str(cand)
    return None


def resolve_inkcpp():
    return resolve_tool("INKCPP_CL", ("inkcpp_cl", "inkcpp_cl.exe"),
                          [TOOLCHAIN_INK / "win" / "inkcpp_cl.exe"])


def resolve_inklecate():
    return resolve_tool(
        "INKLECATE", ("inklecate", "inklecate_win", "inklecate2"),
        [TOOLCHAIN_INK / "inklecate_win.exe",
         LW_ROOT / "book01" / "tools" / "bin" / "inklecate_win" / "inklecate.exe"])


def trailing_choice_count(segment_text):
    """Count the trailing `N:` listing run before a prompt; 1 if unparsable."""
    nums = []
    for line in reversed(segment_text.splitlines()):
        if not line.strip():
            if nums:
                break
            continue
        m = CHOICE_LINE_RE.match(line)
        if not m:
            break
        nums.append(int(m.group(1)))
    nums.reverse()
    if nums and nums == list(range(1, len(nums) + 1)):
        return len(nums), True
    return 1, False


class PlayResult:
    def __init__(self):
        self.prompts = 0
        self.choice_hist = collections.Counter()
        self.parse_fallbacks = 0
        self.stdout = bytearray()
        self.rc = None
        self.timed_out = False
        self.ended_early = False
        self.snapshot_taken = False


def play_interactive(cpp, json_path, err_path, policy, rng, steps,
                     snapshot_at=None, timeout_s=180):
    """Drive one play session; if snapshot_at set, end it with `-1` there."""
    res = PlayResult()
    err_fh = open(err_path, "wb")
    proc = subprocess.Popen([cpp, "-p", str(json_path)],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=err_fh)
    queue_chunks = []

    def pump():
        try:
            while True:
                chunk = proc.stdout.read1(4096)
                if not chunk:
                    break
                queue_chunks.append(chunk)
        except Exception:
            pass

    thread = threading.Thread(target=pump, daemon=True)
    thread.start()
    res = _play_drain(proc, thread, queue_chunks, policy, rng, steps,
                      snapshot_at, timeout_s, res)
    err_fh.close()
    return res


def _play_drain(proc, thread, queue_chunks, policy, rng, steps,
                snapshot_at, timeout_s, res):
    deadline = time.monotonic() + timeout_s
    seen_chunks = 0
    pending = bytearray()
    while True:
        while seen_chunks < len(queue_chunks):
            pending.extend(queue_chunks[seen_chunks])
            seen_chunks += 1
        idx = pending.find(PROMPT)
        if idx >= 0:
            segment = bytes(pending[:idx])
            del pending[:idx + len(PROMPT)]
            res.stdout.extend(segment + PROMPT)
            res.prompts += 1
            count, ok = trailing_choice_count(segment.decode("utf-8", "replace"))
            if not ok:
                res.parse_fallbacks += 1
            res.choice_hist[count] += 1
            if snapshot_at is not None and res.prompts == snapshot_at:
                try:
                    proc.stdin.write(b"-1\n")
                    proc.stdin.flush()
                except (BrokenPipeError, ValueError):
                    pass
                res.snapshot_taken = True
                break
            if res.prompts >= steps:
                break
            choice = 1 if policy == "first" else rng.randint(1, count)
            try:
                proc.stdin.write(("%d\n" % choice).encode())
                proc.stdin.flush()
            except (BrokenPipeError, ValueError):
                break
            continue
        if proc.poll() is not None and seen_chunks >= len(queue_chunks):
            res.ended_early = res.prompts < steps
            break
        if time.monotonic() > deadline:
            res.timed_out = True
            proc.kill()
            break
        time.sleep(0.02)
    try:
        proc.stdin.close()
    except Exception:
        pass
    try:
        res.rc = proc.wait(timeout=15)
    except subprocess.TimeoutExpired:
        proc.kill()
        res.rc = proc.wait()
        res.timed_out = True
    thread.join(timeout=5)
    while seen_chunks < len(queue_chunks):
        res.stdout.extend(queue_chunks[seen_chunks])
        seen_chunks += 1
    return res


def play_fixed(cpp, json_path, snap_path, n_choices, timeout_s=120):
    """Restore-from-snapshot run feeding `1` n times via communicate."""
    inputs = ("1\n" * n_choices).encode()
    p = subprocess.run([cpp, "-p", str(snap_path), str(json_path)],
                       input=inputs, capture_output=True, timeout=timeout_s)
    return p.returncode, p.stdout, p.stderr


def build_rnt_variant(book, digit, inklecate, td):
    """Scratch tree mirroring LW layout; patch toolkit roll_rnt to a constant."""
    root = pathlib.Path(td) / "lw"
    engine_dst = root / "engine"
    engine_dst.mkdir(parents=True)
    for ink in (LW_ROOT / "engine").glob("*.ink"):
        shutil.copyfile(ink, engine_dst / ink.name)
    book_dst = root / ("book" + book)
    book_dst.mkdir(parents=True)
    shutil.copyfile(LW_ROOT / ("book" + book) / "rules.ink",
                    book_dst / "rules.ink")
    full_dst = book_dst / "build" / "full"
    full_dst.mkdir(parents=True)
    for ink in (LW_ROOT / ("book" + book) / "build" / "full").glob("*.ink"):
        shutil.copyfile(ink, full_dst / ink.name)
    toolkit = engine_dst / "toolkit.ink"
    text = toolkit.read_text(encoding="utf-8")
    if text.count(RNT_LINE) != 1:
        raise RuntimeError("toolkit roll_rnt line count != 1")
    toolkit.write_text(text.replace(RNT_LINE, "~ return %d" % digit),
                       encoding="utf-8")
    main_ink = full_dst / ("book" + book + "_full.ink")
    out_json = full_dst / ("book" + book + "_full.json")
    p = subprocess.run([inklecate, "-o", str(out_json), str(main_ink)],
                       cwd=str(full_dst), capture_output=True, timeout=300)
    if p.returncode != 0 or not out_json.exists():
        raise RuntimeError("variant compile failed rc=%s stderr_bytes=%d"
                           % (p.returncode, len(p.stderr)))
    return out_json


def sha256_hex(data):
    return hashlib.sha256(bytes(data)).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description="qa_ink_harness (executable Ink pilot)")
    ap.add_argument("--book", required=True, help="book number 01..29")
    ap.add_argument("--steps", type=int, default=300,
                    help="max prompts to drive in the play run (default 300)")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--policy", choices=("first", "random"), default="first")
    ap.add_argument("--rnt", type=int, default=None,
                    help="0..9 forces every roll_rnt() to this digit (variant compile)")
    ap.add_argument("--snapshot-at", type=int, default=25,
                    help="prompt # at which to snapshot with -1 (0 disables)")
    ap.add_argument("--restore-steps", type=int, default=5)
    args = ap.parse_args(argv)
    if args.book not in ("{:02d}".format(i) for i in range(1, 30)):
        print("ERROR: --book wants 01..29", file=sys.stderr)
        return 2
    if args.rnt is not None and not (0 <= args.rnt <= 9):
        print("ERROR: --rnt wants 0..9", file=sys.stderr)
        return 2
    cpp = resolve_inkcpp()
    if not cpp:
        print("ERROR: inkcpp_cl not found (set $INKCPP_CL; see TOOLCHAIN.md)",
              file=sys.stderr)
        return 2
    book_dir = LW_ROOT / ("book" + args.book)
    src_json = book_dir / "build" / "full" / ("book" + args.book + "_full.json")
    if not src_json.exists():
        print("ERROR: compiled JSON missing: %s (run tools/build.py --book %s first)"
              % (src_json, args.book), file=sys.stderr)
        return 2

    fails = []
    with tempfile.TemporaryDirectory() as td:
        play_json = src_json
        if args.rnt is not None:
            inklecate = resolve_inklecate()
            if not inklecate:
                print("ERROR: inklecate not found (set $INKLECATE)",
                      file=sys.stderr)
                return 2
            try:
                play_json = build_rnt_variant(args.book, args.rnt, inklecate, td)
            except Exception as exc:  # message carries counts/codes only
                print("ERROR: RNT variant build failed: %s" % exc, file=sys.stderr)
                return 2
            print("RNT_VARIANT digit=%d compile_rc=0" % args.rnt)
        scratch = pathlib.Path(td) / "play"
        scratch.mkdir(exist_ok=True)
        json_copy = scratch / play_json.name
        shutil.copyfile(play_json, json_copy)
        rng = random.Random(args.seed)
        snap_at = args.snapshot_at if args.snapshot_at and args.snapshot_at > 0 else None
        res = play_interactive(cpp, json_copy, scratch / "play.err",
                               args.policy, rng, args.steps,
                               snapshot_at=snap_at)
        err_bytes = (scratch / "play.err").stat().st_size
        hist = dict(sorted(res.choice_hist.items()))
        print("PLAY prompts=%d choices_hist=%s parse_fallbacks=%d "
              "stdout_bytes=%d stdout_sha256=%s stderr_bytes=%d rc=%s "
              "ended_early=%s timed_out=%s"
              % (res.prompts, hist, res.parse_fallbacks, len(res.stdout),
                 sha256_hex(res.stdout), err_bytes, res.rc,
                 res.ended_early, res.timed_out))
        if res.timed_out:
            fails.append("play_timeout")
        if res.rc != 0:
            fails.append("play_rc=%s" % res.rc)
        if err_bytes:
            fails.append("play_stderr_bytes=%d" % err_bytes)
        if res.prompts == 0:
            fails.append("play_no_prompts")
        snap_path = json_copy.with_suffix(".snap")
        if snap_at is not None:
            snap_bytes = snap_path.stat().st_size if snap_path.exists() else 0
            print("SNAPSHOT at_prompt=%s taken=%s snap_bytes=%d"
                  % (snap_at, res.snapshot_taken, snap_bytes))
            if (not res.snapshot_taken and res.ended_early and res.rc == 0
                    and not res.timed_out):
                # Story reached a clean ending before the snapshot prompt
                # on this policy path: play PASSes, snapshot simply untested.
                print("SNAPSHOT skipped=(story ended at prompt %d)" % res.prompts)
            elif not res.snapshot_taken or snap_bytes == 0:
                fails.append("snapshot_missing")
            else:
                try:
                    rc_a, out_a, err_a = play_fixed(
                        cpp, json_copy, snap_path, args.restore_steps)
                    rc_b, out_b, err_b = play_fixed(
                        cpp, json_copy, snap_path, args.restore_steps)
                except subprocess.TimeoutExpired:
                    fails.append("restore_timeout")
                    rc_a = rc_b = None
                    out_a = out_b = b""
                    err_a = err_b = b"x"
                print("RESTORE A rc=%s bytes=%d sha256=%s B rc=%s bytes=%d "
                      "sha256=%s equivalent=%s"
                      % (rc_a, len(out_a), sha256_hex(out_a), rc_b,
                         len(out_b), sha256_hex(out_b), out_a == out_b))
                if rc_a != 0 or rc_b != 0:
                    fails.append("restore_rc")
                if err_a or err_b:
                    fails.append("restore_stderr")
                if out_a != out_b:
                    fails.append("restore_diverged")
                if not out_a:
                    fails.append("restore_empty_output")
    status = "PASS" if not fails else "FAIL (%s)" % ",".join(fails)
    print("QA_INK_HARNESS book=%s %s" % (args.book, status))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
