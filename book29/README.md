# Book 29 — The Storms of Chai (29tsoc)

Complete through P6 + QA-GATE + R1 review + R2 fixes + R3 fixes + R4 review + R5 crashfix (see `decisions.log` p0-*/p1-*/p2-*/p3-*/p4-*/p5-*/p6-*/qa-*/r1-*/r2-*/r3-*/r4-*/r5-*).

## Host-QA checklist (all exit 0)

- `tools/build.py --book 29` full chain PASS (gen_crt -> ingest -> draft -> enrich_p1..p6 -> fix_bold_cond -> compile -> qa_full + qa_fuzz + qa_montecarlo).
- `qa_full --book 29` PASS (all gates; combat41/RNT26 expects, TODO 0, inkVersion 21).
- `qa_fuzz --book 29` PASS (VISIT 350/350, RNT_UNIT 44/44 coded (source26 minus sect72 entry roll plus x19 per-drain ring-roll sects; sect260 loop-skip modifier), DIRECTED_BOOK29=OK: gated122, victory all 9 tier sizes reach sect350, legal union 350/350, ALL-ON visited347 miss sunthane_eq3 [(25,51),(56,233),(269,67)]).
- `qa_montecarlo --book 29` PASS (ASSERT PASS; PARSE blocks41/knots41/evAllow0/all-else0, FAILMID41 allowed = all combat sects mids <=5 highest sects48/194=1.4, timeouts 0).
- `enrich_p6.py` audit-only PASS (907 checks incl. R5 tunnel-return zero-lock, PATCHES empty, rerun md5-stable over chunks+rules; standalone reruns enrich_p2..p6 also md5-stable, enrich_p1 fresh-draft census by design).
- Kai-blast sect100 LIVE (P6 amendment + R1 formula ruling, decisions p6-kaiblast-fix superseded by r1-blast-formula): gated SunLord>=11+KaiSurge entry leg, roll x1 (temp blast_pick100, damage = pick with 0 counts 1, range 1-9), foe_end_delta setter, -4 cost death routing; RNT26 incl sect100, rnt_unit_loop_skip [100].
- R1 review LIVE (decisions r1-*): sect88 fall -2 before RNT; Karmo Drink tunnels sects38/185/200/339 + next-combat END doubling/restore; Kirusami sect119 enhanced (undead x3, round-1 cost 4, suppress-gated); sect243->61 KaiScreen+Grand Thane gate (gated116); label renames x11 sects47/238/250/263/293; menus paged shops13/45/245 + wizard vet_completions (max visible 7).
- R2 fixes LIVE (decisions r2-*): Karmo restore-before-offer at both combat win exits (dead-restore -> game_over, no offer; abort/evade restore-only); wizard vet_cs Back-to-completions `~ page = 0` reset (sole cross-domain temp-page leg, census x4 legs/tier x8); menus <=8 (shops13/45/245 sell paged to page1 + named shop{N}_exit gathers, per-page visible 6 + exits 2 = 8 max; sect114 wager gather 6 + wager114_box gather 3); ruled-kept: Deliverance ordering, GWM-Bow token-only reader, arrow buys uncapped.
- R3 fixes LIVE (decisions r3-*): sects48/194 doomwolf one-round routing in sects157/324 form (abort_after=1; win/kill or aborted lloss<=eloss -> sects141/283, aborted lloss>eloss -> sects32/315; equal-loss unstated ruled <= -> win leg); Karmo repeat-drink gated { b29_karmo_active == 0 } sects38/185/200/339; doc-minors swept md5-neutral; ruled-kept: pay-ungated narrative sects33/209/241/172, GWM-Bow token reader, flavour-residual digit categories.
- R4 review LIVE (decisions r4-*): sect200 entry pay3 coded (retrieve-from-pouch sentence before shop tunnel, actual-loud); Kenga Ring per-drain rolls x19 drain sects (sect72 whenever print; sect72 entry roll + armed VAR removed, coded RNT census 26->44); dose-take existing-slot allowance sects186/288 + sect344 quiver gate + sell loud-zero + wager-leave loud loss sects62/314; bow complements named x3 sects99/104/177 + sect100 rounds leg; Sun Thane prints ==12 (no GT double-print); hardening (split/danger/insert coverage asserts, p4/p5 guards) + dead code removed; ruled-kept x9 in decisions r4-ruled-kept.
- R5 crashfix LIVE (decisions r5-*): bare tunnel-return exit branches in sect-knot gathers (harness sect291 finding; inkcpp_cl pop_frame exception, also on plain build) removed from enrich_p2 templates x11 lines / 25 chunk sects (34 lines); karmo shop leaves (sects38/185/200/339) divert to new shop{N}_done gathers after the drink stitch; fallthrough to continuations below each gather; p6 R5 zero-lock (907 checks); harness ledger advance PASS + snapshot/restore equivalence.

## Deterministic builds (SOURCE_DATE_EPOCH=1700000000, INKCPP_CL eenky-0.2.7)

- JSON: 1170488B, md5 `1d909d7ebdaa93edbc53d718ca88051c` — identical plain/with-media, x2 plain + x1 with-media runs (R5).
- Plain BIN: 986480B, md5 `76a6eb64ecc362c080572fc3ce888253` (flags 2; forced compile after sidecar delete, x2).
- With-media BIN: 986480B, md5 `e3269c105f18fdd7296a91e3740e9e5b` (flags 3) — x1.
- `.media`: 50936B, md5 `d72d690958125c8c5c706a3b8754ba89` — unchanged (0 inline images + cover/thumbnail 2 entries); `package_media --check` PASS (0 inline + cover).
- `.eenk`: 279245B, md5 `fa57ed3096e4a25737bac5ec1ce3f361` — x1. Sidecars deleted, plain state restored.

## Census summary (numbers only)

- 350 sections (chunks 1-120/121-240/241-350); 549 sect diverts; BFS-from-1 350/350, orphans []; indegree-0 [1]; terminals [253, 350] (sect253 death, sect350 victory).
- Combat 41: sects [2, 23, 28, 48, 51, 54, 60, 66, 70, 83, 100, 101, 109, 116, 118, 121, 131, 150, 157, 158, 161, 174, 194, 195, 207, 222, 230, 242, 256, 257, 262, 265, 268, 296, 304, 307, 319, 324, 328, 342, 347], CS30-54/END26-60, evade 0/0 x41, immune_mb 1 sect100 only.
- RNT source 26 sects incl sect100 blast (silent10 + mixed120 + loud14 + blast100), coded roll census 44 after R4 per-drain ring rolls (sect72 entry roll removed, x19 drain sects; locked list in `qa_config.py`); gated legs 122 (bow12/winround20/rollband14/grandthane10/sunthane5/sunlord2/sunknight6/guardian4/sentinel1/defender0/superior0/sunthane_eq3/gold10/plain26/item9) across 83 sects (P2 subset 66; R1 +sect243->61; R3 +sects48/194 doomwolf).
- Bow: strict fire gates x12, arrow spends generic x11 sects + onset sects83/121/328 counts 2/1/2, draw sects91/189 spend-free.
- Danger {}; notice {35: "Without a dose of Tazheng"}; meals x7 [55, 97, 184, 216, 299, 308, 347]; healing(0) 309 + Curing tick x309, healing(1) 41.
- Media 0 placements / 0 distinct (source figures x0; .media cover-only); cover 480x800.
- Veteran paths 9 (completions 0-8; discs 5-13, GWM quota 1-9, Grand Thane rank 13, CS33-42/END46-55 at top tier).
- Signals (28-signal ingest sums): combat136/rnt26/bow79/item138/meal27/gold47/evade17/death15/shield5/laumspur19 et al. — full table in `tools/enrich_p6.py` SIGNALS28 + `decisions.log` p6-signals.
- Final contents: `book.json` (pipeline incl. enrich_p6, qa qa_full+qa_fuzz+qa_montecarlo), `rules.ink`, `qa_config.py` (directed_b29, Monte Carlo on), `tools/enrich_p1.py`..`enrich_p6.py`, `decisions.log`, `build.sh`.
