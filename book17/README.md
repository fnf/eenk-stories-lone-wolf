# Book 17 — The Deathlord of Ixia (17tdoi)

P1: scaffold (Book 16 P0 pattern) + P1 combat/RNT overrides
(`tools/enrich_p1.py`, 52 combats / 32 RNT / 3 numbered riddle diverts)
+ `rules.ink` P1 combat machinery. P2: gates/takes/meals/gold/nav
(`tools/enrich_p2.py`, TODO 143->0; sparse-meal census: only sects
270/298/314 forced meals, gold real txn only at sect63, Lune inert,
Dessi Stone sect220) + `rules.ink` P2 item/meal/gold/loss helpers +
sect1 readability split. P3: wizards + meal-heal upgrades
(`tools/enrich_p3.py` sects16/155/270/298/314; `rules.ink` New/Veteran
wizards, kit Broadsword, Vet fixed-8 Sun Thane, Sabito Vet-only,
Laumspur +4 win-exit offer, tagazin reset). P4: danger/notice + media +
bow-strict (`tools/enrich_p4.py`: danger 2 legs sects64/90, notice 0,
media 44 placements/33 distinct, bow census 24 with BOW1 x9 + entry
erases x3 at sects244/281/287; `rules.ink` unchanged, helpers from
P1/P3). P5: formal discipline-gate audit (`tools/enrich_p5.py`,
B16-P10 pattern: 47 new visibility gates, gated census 81,
history/mind legs ruled open, Sun Thane entry gates audited,
two-handed/Somm-bar proxies held final (bonus forms rewritten at R1); `rules.ink` comment
rulings only). P6: final audit + QA-GATE (`tools/enrich_p6.py` audit-only
invariants, B16-P11 pattern: 537 diverts, gates81 (82 at R1), VAR63 locks; directed_b17
both wizard paths, Monte Carlo enabled mirroring B16 final; sect64 danger
judgment-(a) verdict KEEP, superseded at R1 by the Somm gate). See `decisions.log`.

Pipeline complete through P6 (= B16 P11 + QA-GATE): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 -> fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo;
`directed_test "b17_gm"`, Monte Carlo enabled with B16-final check rulings).
R1 review: sect96 kai-cost deduction, sect75 weapon loss, sect77 spike-as-Dagger,
sect58 Onyx take, two-handed/Somm-bar bonus fixes, Curing tick (298), Dessi
unarmed guard, sect64 Somm gate (danger {90:215} final, gates82), 73-leg label
honesty sweep, Restored-0 guards, Laumspur threshold tunnel, helm MC flip;
see `decisions.log` r1-*.
R2 review: sects110/167 Somm-vs-undead double coded, Dessi melee-held gate,
sect123 raw pick, sect171 quiver count/print, sects35/281 immune_mb parity,
20-leg label sweep (decliner clauses + sect330/254), sword MC flip True
(double=2); see `decisions.log` r2-*. Residual is device QA only.

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1–12);
this book's `b17_wiz_reset` sets `pack_cap = 10` on both wizard paths
before any pack offer (Weapons 2 / Special 12 / Gold 50 / Quiver 6
unchanged; dispatcher sets it at entry). See `decisions.log`
(`pack_cap`, `wiz-reset`).

## Inputs (local-only, never commit)

`../Materials/17 - The Deathlord of Ixia/xhtml/en/xhtml/lw/17tdoi/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: no loose `cover.jpg` in materials root or source dir; `cover_epub`
17tdoi.epub is present in Materials (`cover_src` cover.jpg fallback name
only).

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (unchanged
  by this book; `gen_crt` regenerates `crt.ink` byte-identical).
- `rules.ink` — GrandMaster LIST 12 + Retained LIST +
  `b17_has_gm`/`b17_has_retained` + rank helpers (Guardian/Sun Knight/
  Sun Lord/Sun Thane) + multi-slot `pack_used`/`add_pack` via `pack_cap`
  (P2) + P1 combat clones (combat/temp/win_branch/threshold,
  `b17_effective_cs`) + P2 toggles/offers/`b17_require_meal`/
  `b17_pay_gold`/pack-loss helpers + P3 wizards (New/Vet dispatcher, kit, carry-over, Laumspur offer)
  + `b17_special_count` + Vet inert toggles.
- Generated `book17_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored P0 ingest metadata (no prose).

R3 review: Dessi no-stack guard vs the R2 Somm double at sects110/167
(x4 clones; completes the P2 single-double ruling), sect77 spike-fight
Somm suppression (conditional sixth barred sect), survivor Lost prints
for 35 draft-coded fixed END losses (LOUD Lost-any 45), label sweep x11
legs (sect136 elective Slow Fall disjunct superseding the R2 kept rank
leg, sects24/283 bow complements, sect254/180/117 forms, sects85/234,
Psi-surge mind legs x5), latent parity (has_1h/gwm_has_1h terms,
win_branch Evade gate, GWM undo clears), doc hygiene; public sync at
R3 per the B14-B16 pattern. See `decisions.log` r3-*.
