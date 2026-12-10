# Book 18 — The Dawn of the Dragons (18dotd)

P1: scaffold (Book 17 P0 pattern) + P1 combat/RNT overrides
(`tools/enrich_p1.py`, 34 combats: plain28 / temp5 conditional mace/
Somm/player-4 / capped1 sect303 loss-record clone, psi_immune x9,
evade x3; 33 RNT incl. GWM-Bow sect297; 0 riddle diverts — the
sect344 footnote edge to sect98 creates no graph edge). P2:
gates/takes/meals/gold/nav (`tools/enrich_p2.py`, TODO 129->0; 13
forced GrandHuntmastery-exempt meals, meal gains sects109/202/270,
gold pays/gains + Lune 4:1 GC conversions with no Lune wallet,
confiscations sects236/290/335 keeping Special Items, shop sect339
at sign prices with speculative Helmet/Chainmail END bonuses
NO-HOOK, weapon/bow offers at saddle lists) + `rules.ink` P2
item/meal/gold/loss helpers + GrandThane gate helper + readability
splits sects121/238/270/271. P3: wizards + meal/restore upgrades
(`tools/enrich_p3.py` meal hunted prints x13 + actual-delta restores
sects19/51/59/98/103/210/346; `rules.ink` New 4-of-12 with
Quarterstaff-in kit + Veteran GrandThane any-9 (CS 30-39 / END
40-49 / GWM 7) and Platinum/SilverSeal/Oede/Matho carry-overs;
Laumspur +4 offer tunnels validated; Curing tick wired at R1 x316).
P4: danger/notice + media + bow-strict (`tools/enrich_p4.py`:
danger 1 leg sect232->251 ungated-coded, notice 0, media 34
placements/31 distinct (20 ill + 14 small), bow census 47 with
BOW1 x6 + entry erases x7, GWM-Bow x1 at sect297, Silver Bow sync;
`rules.ink` unchanged, helpers from P1/P3). P5: formal
discipline-gate audit (`tools/enrich_p5.py`, B17-P5 pattern: 48 new
visibility gates + heat exemptions x5, gated census 72 =
disc29/tier25/item6/somm3/bow6/price3, full 496-leg partition
fail-loud, history9/healing1/END2 legs ruled open, GrandThane entry
gates gate-unlock only, Sommerswerd barred nowhere; `rules.ink`
unchanged). P6: final audit + QA-GATE (`tools/enrich_p6.py`
audit-only invariants, B16-P11 pattern: 496 diverts, gates72 exact,
bow47, VAR84 locks; numeric source sweep with 1 fix — sect345
conditional -10/-6 loss folded into `enrich_p2`; directed_b18 both
wizard paths, Monte Carlo enabled mirroring the B17-initial policy
with all check flags held False except helm, flipped True cs2 at R1). See `decisions.log`.

Pipeline complete through P6 (= B16 P11 + QA-GATE): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 -> fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo;
`directed_test "b18_gm"`, Monte Carlo enabled — timeouts/evdead/sword/dbl/shield/waist held False, helm flipped True cs2 at R1 on N2000+N10000 probe evidence).
No later phase scoped; residual is device QA only.

R1 review (Dec 10): sect297 RNT middle band corrected <=8-><=9 (source
8–9; `rnt_mix_skip=[297]`); Curing tick wired x316 (enrich_p3 generic
pass, superseding the P3 non-coding per B17 r1-curing precedent);
survivor Lost prints for draft-coded losses (generic x23 incl. sect34 -4, heat x5 in enrich_p5 incl. sect34 second
loss, + sect345 variable -6/-10); label honesty sweep
x58 renames (57 sids) complements named (incl. sect280 never-visited leg, sect232
danger label kept <=85 with suffix); print honesty — sect42 short-pay,
shop339 sells print gold actually received, owned-item Leave prints,
sect89/202 forced-record weapons via `b18_forced_weapon`/`b18_forced_bow`
(swap if hands full, no Leave leg); `special_count` excludes the Map
token; stale B17-clone comments swept in rules.ink. Deterministic
JSON 970584B e6034d4a / BIN 810320B dd97f385 (SDE1700000000);
qa_full/qa_fuzz/qa_montecarlo PASS, B16/B17 regressions PASS.

R2 review (Dec 10): snapshot-before-mutation fixes -- sect113 both-held
now consumes Oede only (was both potions plus a false nothing-to-erase
print), sect317 bribe fallback gates on `short317` captured before the
pay (was gold<20 re-tested after paying, double-charging 20-39 GC
holders with half-pack + Special losses on top of the 20 GC); confiscation
prints per-category (Weapons/Backpack snapshot-gated lines, was one
umbrella claiming all three); shop339 Buy Bow gated on
`b18_bow_held()` (no plain Bow bought beside a Silver Bow);
`b18_offer_weapon` gains Swap Bow/Silver Bow legs (forced-helper parity);
gold-take Took lines partition full vs partial and sect234 prints
paid==5/<5; label honesty round 2 x17 renames (sects206/301 rank terms
named, sects23/64/132/189/285 lumped complements named, history decliners
sects56/90/112/194/240/308 places named, armoury decliners sects77/177/327,
sect157 companion named); clone/doc comment hygiene (stale B17 sect
citations in rules comments, MC helm banner lines, Lost census corrected
to 75 occ/46 sids). Deterministic JSON 972613B 5d2539ed / BIN 811872B
c217c463 (SDE1700000000); qa_full/qa_fuzz/qa_montecarlo PASS, enrich
reruns idempotent, B16/B17 regressions PASS.

R3 review (Dec 10): GM Kai-blast +4 no longer blocked by `b18_psi_immune`
in `rules.ink` `b18_bonus_psychic` (all 9 immune sects except Kai-surge/
Kai-blast in source; retained Mindblast +2 stays blocked; live at END<=6
with KaiSurge held); sect97 pay print partitioned ==2/==0/short (sect42
form, paid==0 wording added to the shared `_pay_print_short`), sect296
raw pick printed before the 0=10 remap, sect202 Backpack record guarded
`has_backpack==0`; label honesty round 3 x6 renames (sects80/200/203
decliners naming the not-possess case, sects64/285 verb-formed
complements, sect232 danger complement shortened under the cap);
doc/census hygiene (p4 gated-legs census 24 at stage, p6 + qa_config
helm/mix pointers, R1 renames x58 on 57 sids, deferred annotations
marked landed). Combat/RNT numeric re-sweep 0 new discrepancies
(sect303 capped tie counting + sect163 both-held +6 kept as coded,
decisions r3-*). Deterministic JSON 973790B 3ea2647a / BIN 812880B
42ad072f (SDE1700000000); qa_full/qa_fuzz/qa_montecarlo PASS, enrich
reruns idempotent, B16/B17 regressions PASS. Public snapshot taken
at R3 into `public-repo/` (see that repo's log).

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1–12);
this book's `b18_wiz_reset` sets `pack_cap = 10` on both wizard paths
before any pack offer (Weapons 2 / Special 12 / Gold 50 / Quiver 6
unchanged; dispatcher sets it at entry). See `decisions.log`
(`pack_cap`, `wiz-reset`).

## Inputs (local-only, never commit)

`../Materials/18 - Dawn of the Dragons/xhtml/en/xhtml/lw/18dotd/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: no loose `cover.jpg` in materials root or source dir; `cover_epub`
18dotd.epub is present in Materials (`cover_src` cover.jpg fallback name
only).

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (unchanged
  by this book; `gen_crt` regenerates `crt.ink` byte-identical).
- `rules.ink` — GrandMaster LIST 12 + Retained LIST +
  `b18_has_gm`/`b18_has_retained` + rank helpers (Guardian/Sun Knight/
  Sun Lord/Sun Thane/Grand Thane) + multi-slot `pack_used`/`add_pack` via
  `pack_cap` (P2) + P1 combat clones (combat/temp/capped,
  `b18_effective_cs`) + P2 toggles/offers/`b18_require_meal`/
  `b18_pay_gold`/pack-loss helpers + P3 wizards (New/Veteran dispatcher,
  kit, carry-over, Laumspur offer) + `b18_special_count` + Vet inert
  toggles.
- Generated `book18_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored P0 ingest metadata (no prose).
