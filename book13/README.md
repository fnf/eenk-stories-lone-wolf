# Book 13 — The Plague Lords of Ruel (13tplor)

Complete port (P0–P11 + QA-GATE + R1 + R2 + R3 reviews, host-QA green): first Grand Master book, 350 sections.
GM creation (4-of-12 disciplines, GWM 2-of-10, kit 5-of-9; Veteran steppers + pouch roll + carry-overs),
combat51/RNT35 coded, meals/healing, danger3, illustrations (20 large + 22 small placements), pack cap 10.
See decisions.log for phase rulings (R3 entries at end).

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1–12 unchanged);
this book's `new_character_new`/`veteran_character` wizards set `pack_cap = 10` at start (Weapons 2 / Special 12 /
Gold 50 unchanged). See `decisions.log` (`pack_cap` entry).

## Inputs (local-only, never commit)

`../Materials/13 - The Plague Lords of Ruel/xhtml/en/xhtml/lw/13tplor/sect*.htm` (350 sections, via `../download_books.sh`, gitignored) + EPUB fallback. Override location with `$LONEWOLF_MATERIALS`.
No OCR: source sects/frontmatter are HTML text; the PNG-only frontmatter chart duplicates HTML frontmatter and is ignored at P0.

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (RNG/CRT/combat/inventory/disciplines/meals/healing/death). No book text. P0: toolkit `pack_cap` parameterization only.
- `rules.ink` — committable per-book extensions (GrandMaster LIST 12 + `b13_has_disc` + multi-slot `pack_used`/`add_pack` via `pack_cap=10` + combat functions (plain/temp/win_branch/threshold) + dose tunnels + GM creation wizards). No book text.
- `book.json` — committable build config (pipeline + INCLUDEs + signals, data only). INCLUDEs, in order: `../../../engine/crt.ink`, `../../../engine/toolkit.ink`, `../../rules.ink`. Pipeline (P11): gen_crt→ingest→draft→enrich_p1→enrich_p2→enrich_p3→enrich_p5→enrich_p6→enrich_p9→enrich_p10→enrich_p11→fix_bold_cond→compile→qa. QA: qa_full + qa_fuzz + qa_montecarlo.
- `decisions.log` — committable rulings (section + interpretation, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (structural metadata; prose excerpts stay local).
- `build/` — LOCAL-ONLY compiler outputs (`.json`/`.bin` when compiled).
- `tools/` — committable enrich passes p1/p2/p3/p5/p6/p9/p10/p11 (see tools/README.md).
- `qa_config.py` — committable per-book QA data for the shared `../tools/qa/` suite (expects locked; MC on, p8 off).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 13`) or `python ../tools/build.py --book 13 [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk]`. Exact steps from `book.json`:

`../tools/gen_crt.py --book 13` → `../tools/ingest.py --book 13` → `../tools/draft.py --book 13 --force` → `book13/tools/enrich_p1.py` → `book13/tools/enrich_p2.py` → `book13/tools/enrich_p3.py` → `book13/tools/enrich_p5.py` → `book13/tools/enrich_p6.py` → `book13/tools/enrich_p9.py` → `book13/tools/enrich_p10.py` → `book13/tools/enrich_p11.py` → `../tools/fix_bold_cond.py --book 13` → `build/full/book13_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin` → QA (`python ../tools/qa/qa_*.py --book 13`)

Re-running the draft wipes enrich output; always re-run enrich passes after (later phases).
Compilers: set `$INKLECATE` + `$INKCPP_CL` explicitly (missing `INKCPP_CL` = WARN + no `.bin`); `$SOURCE_DATE_EPOCH=1700000000` pins header/zip (see `../TOOLCHAIN.md`).

## QA gates

Link-graph resolve, no orphans/softlocks, qa_full + directed GM fuzz + combat Monte Carlo all PASS (host-QA green, deterministic x2: JSON 869141B + `.bin` 735872B flags3 + `.media` 764817B, SDE1700000000). See `../TOOLCHAIN.md` + `../tools/qa/README.md` + `decisions.log` (p0-baseline historical; r2-qa current).

## Install + test checklist (handoff)

- [x] P0: `python ../tools/build.py --book 13` compile green (`.bin` 553456B flags2 auto; qa_full P0 failures + qa_fuzz PASS documented in decisions.log)
- [ ] Device: (later phases) New/Veteran wizard reaches sect1; combat/win-lose-evade; victory; meals/heal; save/rewind/scroll
- [x] Done P1: sect15/26/146 orphan triage (orphan_allow riddle-footnote, P2 diverts); deferred: GM wizards/mechanics (later phases), map v1 skip unless a later pipeline says otherwise
- [x] Done P2: enrich_p2 TODO 127->0 (orphan_allow emptied via riddle diverts 48/158/227, readability splits 1/260/286/309, mech allows [10,199,230] P3-owned); deferred: P3 heals/meals-upgrades/wizards, danger/MC, illustrations, map v1
- [x] Done P3: enrich_p3 meal census26 (GH12/eat-note5/FP9) + Curing tick299 + Laumspur post51 + restores 10/199/230/259 + sect277 consume (mech allows emptied); deferred: wizards, danger/MC, illustrations, map v1
- [x] Done WIZ: GM creation wizards replace P0 stub (`new_character` dispatcher -> `choose_path` -> `new_character_new`/`veteran_character` -> sect1); New RNT stats + exactly-4-of-12 GM (paged 4/4/4) + GWM exactly-2-of-10 (paged 5/5) + exactly-5-of-9 kit+Map; Veteran CS/END steppers 25-34/30-39 + carried Gold 0-50 + pouch RNT+20 roll-once + fresh 4 GM/GWM + Weapons<=2/Bow/Quiver6 + 10-Special Yes/No chain + Rope/Laumspur/Baylon/Meals (pack cap 10 both paths); rank helpers by GM count (start 4 = Defender); deferred: danger/MC, illustrations, excess-GM +1CS/+2END timing
- [x] Done P5: enrich_p5 danger3 (12/70/268 -> pure-death sect30; terminals 9 death + 350 victory, gated-coded death legs 0, forced RNT 8 skipped) + notices 0 coded; MC enabled observed-good (51/51/evAllow4/temp10/winbranch1/thresh2/double1, ALLOW37 harness-mid<=5, timeouts0-checked, evdead/sword unchecked with logged reasons); deferred: P6 illustrations/small media, P9-P11 audits, directed GM-gate tests C(12,4)=495 at QA gate
- [x] Done P6: enrich_p6 illustrations (20 ill verified 1:1 vs source, byte-identical) + 22 small placements/13 unique inserted by figure-position para-count and copied to build/full (small12 frontmatter-only + map skipped v1); packaging via build --with-media (flags=3, 35-entry .media); deferred: P9-P11 audits, device scroll QA
- [x] Done P9: enrich_p9 bow-strict (11 fire legs held+quiver+arrow, 10 shots consumed 0-safe) + label/loud audit (29 loud prints, Bow RNT picker +3) + quiver cap6 correction (P2 cap10 wrong); deferred: P10-P11 audits, device scroll QA
- [x] Done P10: enrich_p10 discipline/possession gates (GM 47 + retained 1 + possession 3 formalized, danger3 intact, rank/excess-learn census-none) + sect157/297 Bow discard/retrieve; deferred: P11 audits, device scroll QA
- [x] Done P11: enrich_p11 audit-only invariants (structure/combat51/RNT35/danger3/bow42/gates78/meals12/curing299+heal51/takes55/pack_cap/wizard quotas/media; fail-loud, writes nothing); deferred: QA-gate directed GM tests, device scroll QA
- [x] Done QA-GATE: directed_b13 static GM reachability in qa_fuzz (12 optimal legal presets all targets hit, null preset visited234 with sect350 reachable + 0/43 GM targets, fungi iff 277/79, AND110 pair + path-only control, all-on 350/350 gated78) + boss legal-CS sanity (9/9 flagged-brutal at CS25/END30 straight-kill, numbers in decisions.log, no stats changed) + mc_check_sword True PASS via opt-in mc_dbl_rules_cond harness fix (sect131 delta+3.9; P5 proof/correction in decisions.log) + extra diagnostics N/A book01-only (exit2 by design) + full regression build.py 01-13 all exit0 incl QA (13 --with-media, bin725920B unchanged vs P11); deferred: device QA only
- [x] Done R3 review: special-weapon equivalences at sect81/243/295 (Somm=Broadsword, MagicSpear=Spear, B12 sect68 precedent) + sect301 Kai-surge +10 print gated post-dose-tunnel (KaiSurge + END>6) + manual combat header CS snapshot cs_now x4 (was recomputed after round costs/Deliverance) + alether-pending clear in combat exits + Veteran no-melee warning moved vet_quiver->vet_review (Somm asked between) + sect66 Alether top-up (+1 dose over jar stock) + enrich_p11 R3 locks (exact GM_BY_DISC/POSSESSION_COND gate conditions, MC_ALLOW exact, heal-post win-guard x51, worn carried-clears, sect147 assigns, LARGE_POS) + directed WORN leg-level ev discrimination (119/280/160) + stale-doc sweep (qa_config header, p10 comment, p11 docstring, README stub lines); kept: combat immunity silent flags (B11/B12 parity); deferred: device QA only
- [x] Done R2 review: dose drink offers coded (pre-combat Alether +2CS-one-fight pending-transfer + Laumwort/Oede pre/post actual-delta tunnels at all 51 combats) + sect234/341 Laumspur jar top-up (jar13) + sect21 arrows cap-gate/quiver-grant + Took-Quiver prints (census 60) + starve actual-delta var + sect52 raw-pick print + combat manual death wording x4 + sect27/301 loud modifier prints + sect119 label honesty + enrich_p11 R1/R2 regression locks + directed WORN preset + stale-comment sweep; kept rulings logged (GWM retained fallback, any-held weapon conditionals, loot-gold forced, win-only heal-post, Gallowbrush/Sabito inert, sect100 sentinel, Vet stepper bounds, dead rank helpers); deferred: device QA only
- [x] Done R1 review: unarmed-mastery undo unconditional + combat_temp expiry reset + threshold auto re-evade + worn Robe/Mask margin model (77/304 grants, 292 convert, gates carried-or-worn) + potion tunnel loop (234/341) + sect21 Dagger/319 Sword offers + named lose-two prints incl dose jars + actual-delta prints (gold/pouch/restores/Laumspur) + Silver Bow swap legs; kept rulings logged (Kai-surge auto, Deliverance proc timing, sect245 tier, bow +3, sect217 order, 227/340 dup/quiver, rank helpers, GWM list); deferred: device QA only
