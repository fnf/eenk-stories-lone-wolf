# Book 28 — The Hunger of Sejanoz (28thos)

Complete through P6 + QA-GATE + R1-R4 reviews (see `decisions.log` p0-*/p1-*/p2-*/p3-*/p4-*/p5-*/p6-*/qa-*/r1-*/r2-*/r3-*/r4-*).

## Host-QA checklist (all exit 0)

- `tools/build.py --book 28` full chain PASS (gen_crt -> ingest -> draft -> enrich_p1..p6 -> fix_bold_cond -> compile -> qa_full + qa_fuzz + qa_montecarlo).
- `qa_full --book 28` PASS (all gates; combat27/RNT31 expects, TODO 0, inkVersion 21).
- `qa_fuzz --book 28` PASS (VISIT 300/300, RNT_UNIT 31/31, DIRECTED_BOOK28=OK: gated82, victory all 8 tier sizes reach sect300, legal union 300/300).
- `qa_montecarlo --book 28` PASS (ASSERT PASS; PARSE blocks27/knots27/evAllow0/all-else0, FAILMID27 allowed = all combat sects [17, 18, 39, 50, 54, 63, 71, 72, 76, 77, 82, 106, 115, 135, 136, 143, 148, 172, 174, 179, 200, 224, 225, 243, 254, 262, 292] mids <=5 highest sect148=4.0, timeouts 0).
- `enrich_p6.py` audit-only PASS (870 checks = 835 P6 + 19 R1 + 5 R2 + 4 R3 + 6 R4 + 1 tunnel-sweep lock, PATCHES empty, rerun md5-stable over chunks+rules; standalone reruns enrich_p1..p5 also md5-stable).
- R1 fixes (see `decisions.log` r1-*): Curing tick-after-heal-cost x5 sects[29,98,210,241,285] costs[1,3,1,2,1]; label sweep gated Use-it x40 named + bare-Do-not x7 + possess x7 + choose-not x12 sibling-derived + sect103 compound x1 + bow complements x3; dead VAR `b28_win_rounds` removed (readers x0).
- R2 fixes (see `decisions.log` r2-*): kai-type reader name guard (sect139 steal interval); elliptical complements x16 named (supersedes R1 Yet/Have keep); rename paired-side validation + splice hardening + p6 vacuous-check fix + dead-code removal. Gated census82 held (no afford gate added, conds/targets unchanged) — `tools/qa/qa_fuzz.py` untouched, no regression needed.
- R3 review (see `decisions.log` r3-*): numeric completeness third pass (digits 1050 / word-numbers, 0 unaccounted mechanics figures); p5 report_missing fail-loud + p6 shrink/dose-slot locks x4; artifacts byte-identical to post-R2 finals (lock-only fixes, no chunk/rules change). Gated census82 held — `tools/qa/qa_fuzz.py` untouched, no regression needed.
- R4 review (see `decisions.log` r4-*): 4 parallel audits parent-verified, 0 LIVE findings; hardening fixes -- FN foe setters assign-form sects[71,136,254] (was +=, exclusive branches), trade192 swap gains gated lost==1 + quiver-loss arrows loud print (reachable Kai+Quiver pool case), sect274 labels named x2, fresh name_stage gated Keep, learn-slot fallthrough guard, wiz_reset lw presets, arrow not-fired print text x5; tool hardening (p4 bow-span byte assert, p5/p6 find-based audit guards, dead params/locals removed, SUNKNIGHT typo); shared qa_full `b28_` gate token (GATED_CHOICE info now 52 knots, was stale 2). p6 locks 863->869.
- Book 27 regression PASS after R4 shared-tool edits (qa_full + qa_fuzz/directed_b27, both exit 0 against existing B27 artefacts, no B27 rebuild; B27 GATED_CHOICE count unchanged, directed_b28 FN lock updated to assign-form).

## Deterministic builds (SOURCE_DATE_EPOCH=1700000000, INKCPP_CL eenky-0.2.7)

- JSON: 724079B, md5 `3368a6fbf48ae65393561d522a1bcfac` — identical plain/with-media, x2 plain + x1 with-media runs (tunnel-sweep).
- Plain BIN: 590288B, md5 `9494874be5df83017a8603c96090a93c` (flags 2; forced compile after sidecar delete, x2).
- With-media BIN: 590288B, md5 `b74e8be804956d6f86f1dc46cf13b0fc` (flags 3) — x1 (tunnel-sweep).
- `.media`: 745024B, md5 `d72f93eef1123818b3a79f92e9408c5a` — unchanged at tunnel-sweep; `package_media --check` PASS (32 inline + cover).
- `.eenk`: 670300B, md5 `fd5bf084f6a10684cef18b4a2b63b069` — x1 (tunnel-sweep). Sidecars deleted, plain state restored.

## Census summary (numbers only)

- 300 sections (chunks 1-120/121-240/241-300); 448 sect diverts; BFS-from-1 300/300, orphans []; indegree-0 [1]; terminals [23, 93, 226, 271, 300] (4 death + sect300 victory).
- Combat 27: sects [17, 18, 39, 50, 54, 63, 71, 72, 76, 77, 82, 106, 115, 135, 136, 143, 148, 172, 174, 179, 200, 224, 225, 243, 254, 262, 292], CS28-57/END25-50, evade/immune 0/0 x27.
- RNT 31 sects (locked list in `qa_config.py`); gated legs 82 (plain50/bow7/sunthane2/sunlord2/sunknight3/rank_ceiling1/guardian6/sentinel1/defender3/superior1/retained2/gold0/item4) across 47 sects.
- Bow: strict fire gates x7, arrow spends x5 [73, 77, 174, 186, 276] (generic x3 + onset x2), Atonement spends x2 [6, 65].
- Danger {}; notice {168: "without Kai-alchemy, Grand Nexus or Sabito Root"}; forced meals x6 [7, 9, 89, 97, 154, 295]; Curing tick x273.
- Media 36 placements (20 ill + 16 small) / 32 distinct PNGs; cover 480x800.
- Veteran paths 8 (completions 0-7; discs 5-12, GWM quota 1-8, Sun Thane rank 12, CS32-41/END44-53 at top tier).
- Signals (28-signal ingest sums): combat82/rnt31/bow40/item61/meal21/gold3/evade10/death15/shield7/laumspur3 et al. — full table in `tools/enrich_p6.py` SIGNALS28 + `decisions.log` p6-signals.
- Final contents: `book.json` (pipeline incl. enrich_p6, qa qa_full+qa_fuzz+qa_montecarlo), `rules.ink`, `qa_config.py` (directed_b28, Monte Carlo on), `tools/enrich_p1.py`..`enrich_p6.py`, `decisions.log`, `build.sh`.
