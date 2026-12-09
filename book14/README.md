# Book 14 — The Captives of Kaag (14tcok)

Complete port through QA-GATE (directed_b14 presets + MC helm check on;
sword/double/shield/waist held False with proof): 350 sections, same
Grand Master ruleset as Book 13.
Real combat clones (41 combat / 48 RNT locked, TODO 0), New/Veteran wizards,
danger/notice locks, bow-strict pass, discipline/possession gate audit,
illustration media pass. See `decisions.log` for phase rulings.

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1–12);
this book's `new_character` dispatcher and `b14_wiz_reset()` (called first
on both wizard paths) set `pack_cap = 10` before any pack offer (Weapons 2 /
Special 12 / Gold 50 unchanged). See `decisions.log` (`pack_cap`, `wiz-*`).

## Inputs (local-only, never commit)

`../Materials/14 - The Captives of Kaag/xhtml/en/xhtml/lw/14tcok/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: no loose `cover.jpg` in materials root; `cover_epub` 14tcok.epub
is present in Materials (`cover_src` cover.jpg fallback name only).

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (unchanged
  by this book except pre-existing registrations).
- `rules.ink` — GrandMaster LIST 12 + `b14_has_gm`/`b14_has_retained` +
  Guardian helper (count>=5) + Retained/B14GWM state + single-slot-turned-
  multi-slot `pack_used`/`add_pack` via `pack_cap` + real combat clones
  (combat/temp/win_branch/threshold) + `b14_effective_cs` + bow/rope wiring,
  item toggles/doses, weapon/bow offers, meals, election flags, Curing tick,
  Laumspur offers, New/Veteran creation wizards.
- `book.json` — committable build config (pipeline + INCLUDEs + signals,
  data only). INCLUDEs, in order: `../../../engine/crt.ink`,
  `../../../engine/toolkit.ink`, `../../rules.ink`.
  Pipeline (P11): gen_crt→ingest→draft→enrich_p1→enrich_p2→enrich_p3→
  enrich_p5→enrich_p6→enrich_p9→enrich_p10→enrich_p11→fix_bold_cond→
  compile→qa. QA: qa_full + qa_fuzz + qa_montecarlo.
- `decisions.log` — committable rulings (section + topic, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (gitignored).
- `build/` — LOCAL-ONLY compiler outputs (`.json`/`.bin`/`.media` when
  built, gitignored).
- `tools/enrich_p1.py` — P1 combat/RNT pass (`// P1:` marker, idempotent).
- `tools/enrich_p2.py` — P2 gates/takes/meals/diverts pass (`// P2:`).
- `tools/enrich_p3.py` — P3 meal/heal/restore pass (`// P3:`).
- `tools/enrich_p5.py` — P5 danger/notices pass (`// P5:`; sect239 entry
  warning names all three qualifying items since P11).
- `tools/enrich_p6.py` — P6 illustrations/small/sect-specials pass
  (`// P6:`; 20 large verified 1:1 + 14 small + 4 sect-specials, PNGs
  copied to `build/full`).
- `tools/enrich_p9.py` — P9 bow strict/label/loud pass (`// P9:`; 53-signal
  census, 16 BOW1 fire legs, 9 entry erases, Silver Bow rules sync).
- `tools/enrich_p10.py` — P10 discipline/possession/Sommerswerd gate audit
  + consumes audit + silver-retention ruling + sect239 3-item gate fix
  (`// P10:`).
- `tools/enrich_p11.py` — P11 audit-only invariants (`// P11:` never
  emitted; FAIL-LOUD exit 1, writes nothing).
- `qa_config.py` — committable per-book QA data (expects locked 41/41/48,
  danger {85:153,328:15}, notice {239} 3-item since P11, MC enabled
  observed-good, directed_test "b14_gm", MC helm check True 2CS/0END).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 14`)
or `python ../tools/build.py --book 14 [--skip-qa] [--skip-compile]
[--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media]
[--with-eenk]`.
Exact steps from `book.json`:

`../tools/gen_crt.py --book 14` → `../tools/ingest.py --book 14` →
`../tools/draft.py --book 14 --force` → `book14/tools/enrich_p1.py` →
`book14/tools/enrich_p2.py` → `book14/tools/enrich_p3.py` →
`book14/tools/enrich_p5.py` → `book14/tools/enrich_p6.py` →
`book14/tools/enrich_p9.py` → `book14/tools/enrich_p10.py` →
`book14/tools/enrich_p11.py` → `../tools/fix_bold_cond.py --book 14` →
`build/full/book14_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin`
→ QA (`python ../tools/qa/qa_*.py --book 14`)

Re-running the draft wipes enrich output; always re-run enrich passes after.
Compilers: set `$INKLECATE` + `$INKCPP_CL` explicitly
(missing `INKCPP_CL` = WARN + no `.bin`); `$SOURCE_DATE_EPOCH=1700000000`
pins header/zip (see `../TOOLCHAIN.md`).

## QA locks (host suite)

- qa_full: 350 knots / 543 diverts / 14 terminals (13 pure death + victory
  350), orphans raw [1] only, TODO 0, readability sect1 split, bold 0.
- Combat41: plain33 + temp3 + win_branch5 (threshold/capped/surprise/
  rnt_trap 0); expected lists locked in `qa_config.py`.
- RNT48: silent42 (auto5 + hand37) + loud5 single + loud-choice1 (sect284);
  mix-skip [53,177,232,335], unit-loop-skip [284].
- Danger: {85:153, 328:15} ungated-coded; gated legs to pure-death
  terminals 0. Notice: sect239 only — gate is the 3-item OR group
  (Statuette of Slutar / Dagger of Vashna / Helshezag) ->61 with ungated
  notice leg ->137; warning substring locked in `qa_config.py`.
- qa_montecarlo: enabled, expect {41 knots/41 blocks, evAllow1, temp3,
  winbranch5, rest 0}, ALLOW32 (harness-mid<=5), timeouts-zero checked;
  helm check True (Vet SilverHelm, mean 8.8->13.7), sword/double/shield/
  waist checks False (decisions.log qa-gate-*).
- qa_fuzz: RNT_UNIT 48/48, no softlocks; `directed_test` "b14_gm"
  (12 New + 5 Vet-guardian + null/possession/bow/Somm-Vet/AND228/END/
  all-on presets; Guardian derived from preset size, 0/13 in New).

## Media

38 IMAGE placements / 36 distinct inline PNGs in `build/full`: 20 large
illustrations 1:1 (ill1->sect14 … ill20->sect350), 14 small placements /
12 files, 4 sect-specials (sect127/181/220/319). Cover 480x800 from EPUB.
Packaging is NOT in the default pipeline: `build.py --book 14 --with-media`
produces the `.media` (ENKM, flags=3: 36 inline + cover + thumbnail);
verify separately with `package_media.py --check` (see `decisions.log`
p6-media-build). Map/frontmatter art stays skipped v1.

## Status

- [x] P0: scaffold + registration + draft compile (350 sects, 543 ingest
  edges, 14 terminals; see `decisions.log` p0-baseline)
- [x] P1: numeric combat/RNT triage + real combat rules + enrich_p1 +
  orphan/Guardian/election census (combat41, RNT48; p1-* entries)
- [x] P2: gates + bulk takes/offers/losses + riddle diverts (127/319->3,
  181->20, 220->8) + Guardian/election route gates + basic meals +
  readability split sect1 (p2-* entries)
- [x] P3: meal-variant upgrades + Curing ticks309 + Laumspur offers41 +
  restore upgrades (p3-* entries)
- [x] WIZ: New (4 GM / GWM2 / kit5) + Veteran (5 GM / GWM3, CS/END bounds
  26-35/32-41) creation wizards, `pack_cap=10` both paths (wiz-* entries)
- [x] P5: danger2/notice1 census + MC baseline enable ALLOW32 (p5-*
  entries)
- [x] P6: illustrations/small/sect-specials media (38 placements / 36
  distinct PNGs + cover, calibration 20/20; p6-* entries)
- [x] P9: bow-strict/label/loud audit (census53, BOW1 legs16, erases9,
  picker RNT+5 x2; p9-* entries)
- [x] P10: discipline/possession/Sommerswerd gate audit (GM36 formalized,
  sect12 OR fix, fully-gated [11,69,108,150]) + consumes audit +
  silver-retention ruling (p10-* entries)
- [x] P11: audit-only invariants (structure/combat41/RNT48/danger/notice/
  bow53/gates87/meals20/takes/wizard/media; fail-loud, writes nothing) +
  sect239 third-item gate/notice fix (p11-* entries)
- [x] QA-GATE: directed_b14 presets in qa_fuzz (Guardian-in-New 0/13
  proof, gated87 all-on union), MC helm flipped True (8.8->13.7),
  sword/double/shield/waist held False (blocker/census logged), legal-CS
  log-only (5/32 flagged at Vet max), packaging 38 ENKM + .eenk verified
- [x] R1: review round (sect218/236 losses, sect128 in-combat abort,
  survivor loss prints x29, sect20 arrows gate, fired-gated Bow+5,
  Vet Torch pack accounting, discipline-named labels; decisions.log r1-*)
- [x] R2: review round (pick-as-END-loss x6 coded, sect128 abort dead-guard,
  sect110 loss-before-take, sect230 Kika take choice, Vet pack keep-gates,
  psi-immune guards, Guardian-honest election/fn13 labels, wizard pack
  displays; decisions.log r2-*)
- [x] R3: review round (Vet bow-without-arrows warning at vet_review,
  wiz_reset abort-flag clear, P11 exact locks for R1/R2 conditions +
  amounts + orders and MC check-flag rulings, directed leg-ev unions
  for Guardian/GrandNexus/Bow/all-on shared-target legs,
  mech_untodoed_allow emptied, stale-doc sweep; decisions.log r3-*)
- [ ] Device QA (scroll/save/rewind on device)
