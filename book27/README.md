# Book 27 — Vampirium (27v)

Complete through P6 + QA-GATE + R1 + R2 + R3 reviews (see `decisions.log` p0-*/p1-*/p2-*/p3-*/p4-*/p5-*/p6-*/qa-*/r1-*/r2-*/r3-*).

## Host-QA checklist (all exit 0)

- `tools/build.py --book 27` full chain PASS (gen_crt -> ingest -> draft -> enrich_p1..p6 -> fix_bold_cond -> compile -> qa_full + qa_fuzz + qa_montecarlo).
- `qa_full --book 27` PASS (all gates; combat11/RNT60 expects, TODO 0, inkVersion 21).
- `qa_fuzz --book 27` PASS (RNT_UNIT 60/60, DIRECTED_BOOK27=OK: gated100, victory all paths reach sect350, legal union 350/350).
- `qa_montecarlo --book 27` PASS (ASSERT PASS; PARSE blocks11/knots11/evAllow0, FAILMID10 allowed = [33, 37, 126, 186, 270, 282, 297, 315, 326, 338], timeouts 0).
- `enrich_p6.py` audit-only PASS (892 checks incl. tunnel-sweep lock, PATCHES empty, rerun md5-stable). R1 review (4 parallel audits, parent-verified): sect72 Flute pool fix, sects82/102 Curing tick-after-cost, Klorva post-combat offer, label sweep (Use-it49/Do-not14/possess5/Nor-Bow3), dead helpers removed, p6 locks 737->871; see decisions.log r1-*. R2 review (4 parallel audits, parent-verified): sect52 second-only loss (sole-item fallback removed), sect31 lose-2 before meal, sect133 further-toll gate (gated100, gold7), pronoun complements named x18 + bow complements named, lose_last exact-reverse-order fix, p6 locks 871->889; numeric/wizard/graph/media audits exact; see decisions.log r2-*. R3 review (4 parallel audits, parent-verified): Poghlam full-END loud branch (sects175/5), sect52 per-unit walks (Meals/generic), splice/lock hardening, p6 locks 889->891; source-vs-coded numeric audit exact (0 live mismatches), labels/media/graph exact; see decisions.log r3-*.
- Book 26 regression PASS after shared-tool edit (qa_full + qa_fuzz/directed_b26 + qa_montecarlo, all exit 0; qa_fuzz diff additive-only); R2 shared directed_b27 edit: B26 regression re-run PASS (qa_full + qa_fuzz/directed_b26 + qa_montecarlo, exit 0).

## Deterministic builds (SOURCE_DATE_EPOCH=1700000000, INKCPP_CL eenky-0.2.7)

- JSON: 782337B, md5 `ee688316e6cbbda14c703b689838f7d5` — identical plain/with-media, x2 plain + x1 with-media runs (tunnel-sweep).
- Plain BIN: 641584B, md5 `3d1dcf5a8fe5825fd3b35175d53d184a` (flags 2; forced compile after sidecar delete, x2).
- With-media BIN: 641584B, md5 `c66eb4c15aaef45dcba535716aeaad90` (flags 3) — x1 (tunnel-sweep).
- `.media`: 752619B, md5 `818e42e9774d09550b79f78730ebdde0` — unchanged at tunnel-sweep; `package_media --check` PASS (32 inline + cover).
- `.eenk`: 699822B, md5 `ac2dd6d47bd6234a6ed40e457ffc138b` — x1 (tunnel-sweep). Sidecars deleted, plain state restored.

## Census summary (numbers only)

- 350 sections (chunks 1-120/121-240/241-350); 551 sect diverts; BFS-from-1 348/350, orphans [5, 60] (documented unreachable-superfluous); indegree-0 [1, 5, 60]; terminals 14 (13 death + sect350 victory).
- Combat 11: sects [33, 37, 97, 126, 186, 270, 282, 297, 315, 326, 338], CS32-49/END20-42, evade 0/0 x11.
- RNT 60 sects (locked list in `qa_config.py`); gated legs 100 (plain68/bow6/outcome2/sunlord5/guardian3/sentinel2/defender1/superior1/magnara1/gold7/item4) across 60 sects.
- Bow: strict fire gates x6, arrow spends x7 releases [6, 54, 172, 173, 253, 284, 312].
- Danger {137: 294}; notice {55: "without Kai-alchemy or Kai-surge"}; forced meals x8 [20, 27, 31, 128, 291, 314, 322, 327].
- Media 42 placements (20 ill + 22 small) / 32 distinct PNGs; cover 480x800.
- Veteran paths 7 (completions 0-6; discs 5-11, GWM quota 1-7, Sun Lord rank 11, CS31-40/END42-51 at top tier).
- Signals (28-signal ingest sums): combat97/rnt60/bow44/item82/meal14/gold15/evade20/death16/shield5/laumspur2 et al. — full table in `tools/enrich_p6.py` SIGNALS28 + `decisions.log` p6-signals.
- Final contents: `book.json` (pipeline incl. enrich_p6, qa qa_full+qa_fuzz+qa_montecarlo), `rules.ink`, `qa_config.py` (directed_b27, Monte Carlo on), `tools/enrich_p1.py`..`enrich_p6.py`, `decisions.log`, `build.sh`.
