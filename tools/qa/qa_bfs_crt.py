#!/usr/bin/env python3
"""Book-01 diagnostic: BFS reachability + CRT Monte Carlo. No prose.

Shared location, book01-only logic; invoke with --book 01.
Exit 0 always (diagnostic, not a gate); exit 2 when run for another book.
"""
import argparse
import collections
import pathlib
import random
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common

ap = argparse.ArgumentParser(description="book01 diagnostic qa_bfs_crt")
_common.add_book_args(ap)
args = ap.parse_args()
BOOK_DIR = _common.resolve_book_dir(args, __file__)
_cfg = _common.load_qa_config(BOOK_DIR)
if _cfg.get("book") != "01":
    print("ERROR qa_bfs_crt is a book01-only diagnostic; use --book 01", file=sys.stderr)
    sys.exit(2)
print(f"BOOK 01 dir={BOOK_DIR.name} (diagnostic, info only)")

DIVERT_RE = _common.DIVERT_RE
knots, _ = _common.load_knots(BOOK_DIR)
divs = {s: [int(m.group(1)) for ln in knots[s] for m in DIVERT_RE.finditer(ln)] for s in knots}

seen = set([1])
q = [1]
while q:
    c = q.pop()
    for t in divs[c]:
        if t not in seen:
            seen.add(t)
            q.append(t)
print(f"BFS all-divs: reachable={len(seen)}/350 unreachable={sorted(set(knots) - seen)}")

divs_filt = {s: list(v) for s, v in divs.items()}
for s in [231, 339]:
    if 203 in divs_filt[s]:
        divs_filt[s] = [x for x in divs_filt[s] if x != 203]
        print(f"sect{s} filtered 203 timeout/choice branch (sensitivity): {divs[s]} -> {divs_filt[s]}")
seen2 = set([1])
q = [1]
while q:
    c = q.pop()
    for t in divs_filt[c]:
        if t not in seen2:
            seen2.add(t)
            q.append(t)
print(f"BFS filtered (excl 231/339->203 timeout sensitivity): reachable={len(seen2)}/350 unreachable={sorted(set(knots) - seen2)} (expected [80,203,344] if filtered)")
print(f"sect203 incoming all: {[(s, divs[s]) for s in knots if 203 in divs[s]]}")


def shortest(target):
    prev = {1: None}
    qq = collections.deque([1])
    vis = {1}
    while qq:
        c = qq.popleft()
        if c == target:
            path = []
            x = c
            while x is not None:
                path.append(x)
                x = prev[x]
            return list(reversed(path))
        for t in divs[c]:
            if t not in vis:
                vis.add(t)
                prev[t] = c
                qq.append(t)
    return None


for t in [5, 57, 93, 109, 122, 164, 227, 244, 271, 348]:
    p = shortest(t)
    print(f"  shortest to sect{t}: len={len(p) if p else 0} path={p}")

CRT = {
    1: [(0, 999), (0, 999), (0, 8), (0, 6), (1, 6), (2, 5), (3, 5), (4, 5), (5, 4), (6, 4), (7, 4), (8, 3), (9, 3)],
    2: [(0, 999), (0, 8), (0, 7), (1, 6), (2, 5), (3, 5), (4, 4), (5, 4), (6, 4), (7, 4), (8, 3), (9, 3), (10, 2)],
    3: [(0, 8), (0, 7), (1, 6), (2, 5), (3, 5), (4, 4), (5, 4), (6, 3), (7, 3), (8, 2), (9, 2), (10, 2), (11, 2)],
    4: [(0, 8), (1, 7), (2, 6), (3, 5), (4, 4), (5, 4), (6, 3), (7, 3), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2)],
    5: [(1, 7), (2, 6), (3, 5), (4, 4), (5, 4), (6, 3), (7, 2), (8, 2), (9, 2), (10, 2), (11, 1), (12, 1), (14, 1)],
    6: [(2, 6), (3, 6), (4, 5), (5, 4), (6, 3), (7, 2), (8, 2), (9, 2), (10, 2), (11, 1), (12, 1), (14, 1), (16, 1)],
    7: [(3, 5), (4, 5), (5, 4), (6, 3), (7, 2), (8, 2), (9, 1), (10, 1), (11, 1), (12, 0), (14, 0), (16, 0), (18, 0)],
    8: [(4, 4), (5, 4), (6, 3), (7, 2), (8, 1), (9, 1), (10, 0), (11, 0), (12, 0), (14, 0), (16, 0), (18, 0), (999, 0)],
    9: [(5, 3), (6, 3), (7, 2), (8, 0), (9, 0), (10, 0), (11, 0), (12, 0), (14, 0), (16, 0), (18, 0), (999, 0), (999, 0)],
    0: [(6, 0), (7, 0), (8, 0), (9, 0), (10, 0), (11, 0), (12, 0), (14, 0), (16, 0), (18, 0), (999, 0), (999, 0), (999, 0)],
}


def ratio_to_col(r):
    if r <= -11:
        return 0
    if -10 <= r <= -9:
        return 1
    if -8 <= r <= -7:
        return 2
    if -6 <= r <= -5:
        return 3
    if -4 <= r <= -3:
        return 4
    if -2 <= r <= -1:
        return 5
    if r == 0:
        return 6
    if 1 <= r <= 2:
        return 7
    if 3 <= r <= 4:
        return 8
    if 5 <= r <= 6:
        return 9
    if 7 <= r <= 8:
        return 10
    if 9 <= r <= 10:
        return 11
    return 12


print("\nratio_to_col sanity:")
for r in [-12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]:
    print(f"  ratio {r:>3} -> col {ratio_to_col(r)}", end="; " if r % 5 != 2 else "\n")
print("\nCRT per-col avg (over RNT 0-9, K=999 excluded as kill):")
for c in range(13):
    el = []
    ll = []
    kills_e = 0
    kills_l = 0
    for rnt in range(10):
        e, lw = CRT[rnt][c]
        if e >= 999:
            kills_e += 1
        else:
            el.append(e)
        if lw >= 999:
            kills_l += 1
        else:
            ll.append(lw)
    print(f"  col{c:>2}: avgE={sum(el) / len(el):.2f} avgL={sum(ll) / len(ll) if ll else 0:.2f} killsE={kills_e}/10 killsL={kills_l}/10")


def sim_combat(ratio, lw_end0=20, foe_end0=20, max_rounds=50, rng=None):
    lw = lw_end0
    foe = foe_end0
    col = ratio_to_col(ratio)
    for rnd in range(1, max_rounds + 1):
        rnt = rng.randint(0, 9)
        e, lwloss = CRT[rnt][col]
        if e >= 999:
            foe = 0
        else:
            foe -= e
        if lwloss >= 999:
            lw = 0
        else:
            lw -= lwloss
        if foe <= 0 and lw > 0:
            return "win", rnd
        if lw <= 0:
            return "dead", rnd
        if foe <= 0 and lw <= 0:
            return "dead", rnd
    return "timeout", max_rounds


print("\nCOMBAT Monte Carlo (LW END20 vs foe END20, 2000 sims per ratio):")
rng = random.Random(42)
for ratio in [-11, -8, -5, -3, -1, 0, 2, 4, 6, 8, 11]:
    wins = deads = timeouts = 0
    rounds_sum = 0
    nn = 2000
    for _ in range(nn):
        res, rnd = sim_combat(ratio, rng=rng)
        rounds_sum += rnd
        if res == "win":
            wins += 1
        elif res == "dead":
            deads += 1
        else:
            timeouts += 1
    print(f"  ratio {ratio:>3} (col{ratio_to_col(ratio)}): win={wins / nn * 100:.1f}% dead={deads / nn * 100:.1f}% timeout={timeouts} avgRounds={rounds_sum / nn:.1f}")

print("\nBOOK combat preview (assumed LW CS15 END25, no bonuses, 1000 sims each):")
COMBATS = [(17, 16, 24), (29, 17, 25), (34, 17, 25), (43, 16, 10), (55, 9, 9), (63, 11, 10), (72, 15, 24), (112, 13, 10), (133, 16, 18), (136, 13, 10), (138, 13, 10), (169, 16, 16), (170, 17, 7), (180, 15, 22), (191, 11, 21), (208, 15, 13), (220, 11, 20), (227, 16, 6), (229, 16, 25), (231, 13, 20), (246, 15, 23), (253, 13, 24), (255, 20, 30), (260, 11, 18), (283, 17, 25), (336, 14, 11), (339, 13, 20), (340, 14, 24), (342, 18, 26)]
for sid, ecs, eend in COMBATS:
    ratio = 15 - ecs
    wins = 0
    nn = 1000
    rng2 = random.Random(sid)
    for _ in range(nn):
        res, _ = sim_combat(ratio, lw_end0=25, foe_end0=eend, rng=rng2)
        if res == "win":
            wins += 1
    print(f"  sect{sid}: foe CS{ecs} END{eend} ratio{ratio:+d} col{ratio_to_col(ratio)} win={wins / nn * 100:.0f}%")
print("\nEVADE sanity: allow=1 knots can always choose evade after rounds -> survival not forced (player choice). No auto-death.")
