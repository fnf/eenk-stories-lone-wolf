# Book 26 — The Fall of Blood Mountain (26tfobm)

Complete through P6 + QA-GATE + R1/R2/R3 reviews (see `decisions.log` p0-*/p1-*/p2-*/p3-*/p4-*/p5-*/p6-*/qa-*/r1-*/r2-*/r3-*).

P1 (Dec 11): numeric triage locked — combat46 (CS33-56/
END30-70), RNT68 (23 draft rolls + 49 hand-rnt, overlap x4),
graph 582 edges / BFS 350/350 / `orphan_allow []`,
`mech_untodoed_allow [63, 73]` P2-debt (see `qa_config.py`
header). No puzzle diverts exist in Book 26 (explicit portal
sects270/53/260/21/281/90); `tools/enrich_p1.py` is
audit-only, fail-loud, idempotent.

P2 (Dec 11): mechanics coded in `tools/enrich_p2.py` +
`rules.ink` — rank gates (Sun Knight exact + "or higher" legs,
compound Bow legs, sects153/206), discipline/item/portal
possession gates, takes/erases (sect330 Bag capacity + worn
Vest, positional sects186/235, choice sects41/103/165),
forced GH meals x4, deterministic losses/restores, RNT
bands+mods x68 (sect166 bespoke-skipped in qa_config at P2;
QA-GATE moved it to `rnt_mix_skip` -- see QA-GATE below),
readability splits sects1/197. TODO after P2: 28 held
(immunity19/evade-deferred7/evade-rounds1/temp-mods1, P5-owned;
bow spends P4). See `decisions.log` p2-*.

P3 (Dec 11): creation wizard coded in `tools/enrich_p3.py` +
`rules.ink` — six veteran paths (Books 21-25 completions 0-5:
New Senior disc5/CS25-34/END30-39 through Sun Knight disc10/
CS30-39/END40-49, GWM quota 1+completions), paged discipline
(5+c of 16), GWM (1+c of 10), kit (5 of 10, max 2 Weapons,
equipmnt Broadsword-first order, Quiver grants 6 Arrows) and
Kai Weapon (1 of 10) pickers with Back-chains, GC pouch
RNT+20 cap 50 (carried + fresh roll for veterans), improved
disciplines flags-only x16 incl. the new Sun Knight tier,
full reset-union on wizard entry/restart, meal hunted prints
loud x4 and generic Curing tick x304 (cap 10/adventure).
TODO after P3: 28 held (P5-owned). See `decisions.log` p3-*.

P4 (Dec 11): bow/danger/media coded in `tools/enrich_p4.py` +
`rules.ink` bow helpers — strict fire gates x6 (BOW2 x1 at
sect222, dest sect146 fire-twice) + compound tightening x3
(sects32/228/251; sect243 held no-shot) + arrow spends x7
spend-1 and x1 spend-2 (sect146, explicit erase-2); danger
census asserted (terminals 104/149/249/271/329 + finale 350,
0 genuine choice legs, factual sect316->271 held for P5,
`danger_choices {}`/`notice_texts {}` locked); media38
(ill20 verified 1:1 + 18 small inserts/12 distinct, sect35
carries two). TODO after P4: 28 held (P5-owned). See
`decisions.log` p4-*.

P5 (Dec 11): combat specials coded in `tools/enrich_p5.py` +
`rules.ink` (real combat clone replacing the P0 placeholder:
psychic helpers, weaponmastery/Kai/alt-weapon/vest terms,
post-combat Laumspur Potion tunnel) — immunity F1 (Mindblast-only)
x11 / F3 (all-psychic) x6 / FP sects54/147, evade census (cannot x5,
Tomb anytime x2, after-3 sect136, deferred pre-combat choices x7),
win-in-N-rounds gated legs x13 (sect316 slow-win ->271 now forced
routing, danger `{}` held), invulnerable-first-2 sects146/215,
Leomin ally +5 sect109, Tomb no-psychic x2, Kai named triggers
(Magnara +3, Raumas +1, sect299 Magnara-route ruling, Illuminatus
standing underground +2 from sect318 footnote), alt-weapon
wield-assumed max-term ruling, sect118 Magnara gate audit. TODO
after P5: 0 (first full-green qa_full). See `decisions.log` p5-*.

P6: final audit (`tools/enrich_p6.py`, AUDIT-ONLY, PATCHES empty;
1418 fail-loud checks re-derived from source XHTML + post-P5
chunks + rules.ink): structure 350 knots / 582 diverts / BFS
350-350 / terminals [104,149,249,271,329,350], combat46 tuples +
setter families (F1x11/F3x6, cannot-evade x5, Tomb anytime x2,
after-3 sect136, invuln-first-2 x2, ally sect109, no-psychic Tomb
x2, win-rounds x13, Magnara/Raumas/sect299, Illuminatus
underground, alt-weapon max-term, vest reader), RNT68 bands +
every mod line (incl. rank sects184/268, END sects15/38, GH
sect166, parity 48/158/262, picked sect44), END losses 50 sects/
53 occ + capped restores 63/190/315, meals x4 GH-exempt, GC sect
0, danger {}/notice {} unmoved, gated sect legs x121 cond dict
exact (plain56/outcome26/bow9/sunknight8/guardian6/defender4/
item4/superior3/portal3/rankband1/kaiweapon1), bow strict gates +
spends x8, loud census, VAR 93/91/16 (at P6; 92/90/16 from R2) + reset-union + 6-path
quotas, healing 304/46, media38 + cover 480x800, labels clean,
pool completeness (documented Sun-crystal/Vest special-pool
exclusions). No live book defect found; no chunk/rules change.
qa_config values held at P6 stage (directed none, MC OFF) —
QA-GATE flips them below. See `decisions.log` p6-*.

QA-GATE (Dec 11): `directed_b26` in shared `tools/qa/qa_fuzz.py`
(`directed_test "directed_b26"`: census121 exact leg-identical to
enrich_p6 gated121, optimal plain Senior5 per-disc presets x12,
SunKnight10 exact x8 + Guardian9/Defender8/Superior6 tier presets
with rank negatives (sect206 rank-only, sect153 three-way
115/309/347), portal legs x3 + complements/chain/sect90 six
permutations, item toggles x4, bow fire legs x9 (pure/BOW2/
compound) perfect route, Magnara sect118->299 + complement,
win-rounds partitions x13 low/high routes incl sect316->255/271,
NULL visited199, all-on miss14 (outcome-low13 + sect153 rank-band
complements), victory searches 4368/8008/11440/12870/11440/8008
combos reach 350, legal union 350/350 nodes / 121 gated /
6 terminals, no orphan exception) and Monte Carlo enabled with
N2000 probes (`mc_expect` blocks46/knots46, evAllow3/temp0/
all-else 0, FAILMID46 allowlist (all 46 combat sects, mids
0.0-0.7), timeouts True, evdead/sword/dbl/shield/helm/waist held
False on flip-probe evidence, helm cs/end 0/0). Sect166 ruling
(config-only, B24 sect339 precedent): `rnt_mix_skip [166]` /
`rnt_bespoke_skip []` (qa_fuzz bespoke branch is book03-hardcoded
and mix_skip is checked first there; qa_full honours both skips;
no shared-logic change, RNT_UNIT 68/68, enrich_p6 sect166 band
frag-locks retained). Root README/TOOLCHAIN/CONTRIBUTING enumerations
bumped to 26 at R1 (deferred at QA-GATE per B25-landing
precedent). `eenk-converter.json` lonewolf26 `lastUpdateTime`
recomputed from git history post-landing (`4630a66` committer
time 2026-12-11T22:02:21Z, commit 9aff30d). p6 checks 1438
at R1 (1420 at landing +18 R1 locks).
Landing finals (superseded by R1/R2 below): JSON 806901B `1322d571`/plain BIN 661616B `c8d1812c`
deterministic x2 (SDE-pinned), snapshot BIN `8350970c`/.media
`a886adf1`/.eenk `ab0527ab` verified (`package_media --check`
PASS) then plain restored (sidecars deleted first); B25
regression qa_fuzz + qa_full PASS (directed_b25 untouched,
additive-only qa_fuzz diff for directed_b26).

Book 26 is the sixth New Order book: 350 sections, single Gold-Crown
pouch economy.

Recorded P0 rulings (coded P2-P5; see `decisions.log` p0-rulings):

- A: veteran variable paths 0-5 completions (New Senior 5 discs
  through Sun Knight 10, GWM quota 1+completions max 6) — wizard at P3.
- B: currency Gold Crowns only, pouch cap 50, Ain label only, no sect
  gold — economy at P2/P3.
- C: Kai Weapon named triggers only (Magnara/Raumas + sect299 route)
  — combat at P5.
- D: improved disciplines flags-only, rank gates printed `>=`
  semantics — at P2/P3.

P1-verified graph (see p1-graph): 582 maintext edges, terminals
104/149/249/271/329 + finale 350, indegree-0 only sect1, all 350
sections reachable from sect1 (`orphan_allow []`).

Final contents: `book.json` (pipeline gen_crt -> ingest -> draft ->
enrich_p1..p6 -> fix_bold_cond -> compile -> qa; qa_full + qa_fuzz +
qa_montecarlo), `rules.ink` (P2 mechanics + P3 wizard + P4 bow
helpers + P5 combat clone), `qa_config.py` (P0 reset +
P1 census locks + P2 locks + P4 danger/notice locks;
directed_b26, Monte Carlo on -- QA-GATE finals), `tools/README.md` (enrich passes
land per-phase; enrich_p1 audit-only at P1), `decisions.log`, thin
`build.sh` wrapper (`bash build.sh` — git mode 100644 per Book 25
precedent).

Pipeline note: `tools/build.py --book 26` passes gen_crt -> ingest
-> draft -> enrich_p1..enrich_p6 (audit-only, 1461 checks at R3) ->
fix_bold_cond -> compile (JSON 814165B md5 d5d371003af8813d4fb6f13ec2325f71 /
plain BIN 666448B md5 144d2f041ccf20ebe974e98e943096d5 at R3,
deterministic x2 + plain restore after snapshot; snapshot BIN
510eaef0/.media a886adf1 (unchanged)/.eenk 6945b6b5) -> qa_full PASS -> qa_fuzz PASS
(RNT_UNIT 68/68 + DIRECTED_BOOK26=OK) -> qa_montecarlo PASS
(ASSERT PASS). First full run had stopped at qa_fuzz RNT_UNIT
67/68 (sect166 bespoke top band, GH+2-only) -- resolved at QA-GATE
config-only via rnt_mix_skip (see decisions.log p6-baseline +
qa-sect166).

R1 review (Dec 11): 4 parallel audits parent-verified. Fixes:
sect6 GH RNT mod +2->+1; Bow in sect235 lose pool; Kai Weapon
in special count; Quiver-loss arrows clear; Ashexa wired into
the post-combat offer tunnel (was 0-caller, unusable); wizard
Backs (vet_cs->completions, name stages); label sweep x103
(Use-it x46 incl. P5-gated sect118, possess complements x10,
bare complements x31, attack/evade creature x10, shop leave
x6); root-doc enumerations to 26 + stale-final hygiene; dead
code x5 removed; p6 locks strengthened (1438 checks).
Graph/prose/media audits exact (582 DAG, 0 drops, media38).
Finals: JSON 810627B cb1a8afc / plain BIN 664816B 71986324
deterministic x2 + snapshot/plain-restore; qa_full/fuzz/MC
PASS, B25 regression PASS. See decisions.log r1-*.

R2 review (Dec 11): 4 parallel audits parent-verified (fresh angles:
clone parity, wizard/VAR integrity, residual labels, locks/docs).
Fixes: veteran completions-shrink over-quota disc/GWM lists now
clear at repick (undo stacks + imp re-sync) instead of routing to
an unconditional Keep; Bone Sword GWM Sword-type legs restored
(B23-B25 parity); reset_gear Bag cap revert + wiz_reset preset
order; Ashexa rank guard moved into the drink helper; dead code
removed (b26_lose_one_pack_item, b26_wm_has_melee, b26_rank,
write-only b26_pouch_rolled -> VAR 92/90/16); label sweep x27
(Yet complements x18, compound-leg fragments, sects83/194/206);
stale predecessor-sect comments repointed to B26 facts; p6 locks
strengthened (1455 checks). Clone-parity/graph/prose/media audits
exact otherwise. Finals: JSON 813587B 1a2b6a0a / plain BIN
666032B e13e5a3e deterministic x2 + snapshot/plain-restore;
qa_full/fuzz/MC PASS, B25 regression PASS. See decisions.log r2-*.

R3 review (Dec 11): 4 parallel audits parent-verified (fresh angles: state/VAR dynamic integrity, rebuild ownership/idempotency, boundary inequalities, residual docs/labels/locks). Fixes: sect74 Curing tick now after the -2 cost (p3 template generic pass; was tick-then-cost, so at END=2 the coded route survived where cost-first dies -- the one live defect); sect1 Sun-crystal toggle only on the record path (p2 crystal_ok guard, latent unreachable); combat-entry KaiSurge reset in the p5 template (named-delta intentionally not entry-reset -- sect-side setters run before the call); sect109 readability split (39.0 wrapped sole near-limit knot; cut3 via split_pass IMAGE-anchor fallback, readability_focus [1,109,197]); Bag-loss over-capacity ruled-kept documented in helper/tunnel comments (cap revert only, gains gated, no invented excess loss); p6 locks +6 net (1461 checks). Ownership/idempotency audit exact (p3/p5 splice regions byte-identical to templates at R2, no hand-only content at risk; pipeline descriptions agree). Boundary audit exact otherwise (END thresholds x18 comparisons, rank mods 184/268, picked/parity 44/48/158/262, evade timing, win-rounds x13, invuln-first-2, Curing guards, meals x4). Finals: JSON 814165B d5d37100 / plain BIN 666448B 144d2f04 deterministic x2 (SDE-pinned) + snapshot/plain-restore (snapshot BIN 510eaef0/.media a886adf1 unchanged/.eenk 6945b6b5); qa_full/fuzz/MC PASS (FAILMID46 unchanged), B25 regression PASS. See decisions.log r3-*.
