# Book 24 — Rune War (24rw)

Complete through P6 + QA-GATE + R1-R3 reviews (see `decisions.log` p6-*/qa-*/r1-*/r2-*/r3-*).
Print-faithful 4-path veteran wizard per ruling A (New Senior 5 discs /
1-completion Superior 6 / 2-completion Sentinel 7 / 3-completion
Defender 8, GWM quota 1/2/3/4 scaling, +1 disc/+1CS/+2END per
completion; improved disciplines flags-only incl. Defender tier per
ruling D, rank gates as >= rank level); Gold Crowns only, pouch cap 50
per ruling B (B22 pattern); Kai Weapon named-triggers-only per ruling C
(Spawnsmite/Kaistar/Alema/Illuminatus — the four weapons B24 sects name).
P1 coded: puzzle diverts sect297->40 / sect148->280 / sect158->221
(+ hub319 Grand-Nexus gate coded at P2; combat36/RNT38 census locks,
547 diverts, 350/350 reachable).
P2 coded: rank gates x15 entries (Defender x5 sects5/23/35/82/141,
Sentinel-or-higher+GrandPathsmanship x8 clones ->51 else->294,
Superior sect70 + sect174 Assimilance) + danger sect321 RNT rank branch,
discipline/item possession gates, GC economy (fixed pays sects45/203,
bribe gates sects65/159, lodging sects328/234, buy-only armoury sect237
price list, no sell leg), takes/erases (lab potions sects128/274, vials
sects256/349, Ghilev sect225, tools/vault/chalice/keys sects), RNT
bands x38, forced meals x23, deterministic losses/restores +
readability splits x11.
P3 coded: 4-path wizard (New Senior5 / Superior6 / Sentinel7 /
Defender8 with completions/GWM quotas and CS/END bounds scaling, GC
creation pouch, B24 kit Axe/Broadsword/Lute in), meal loud prints x19
GH-exempt, generic Curing x314 (healing 314/36 disjoint).
P4 coded: bow-strict fire gates x5 + entry arrow spends x6 (dest sects
6/238/242/262/291/293; arrows>=2 absent), sect66 guarded replenish-to-6
(see `decisions.log` p6-sect66), danger suffixes sects46/116/243 ->
{229,134} (notice {} census-verified), media46 (20 ill kept 1:1 +
26 small inserts / 24 sects / 12 distinct; frontmatter PNGs unpacked).
P5 coded: combat specials (immunity F1 Mindblast-only x2 + F2
all-but-Kai x1 + F3 all-forms x8, KaiScreen cs_mod +3/-3 conditionals +
sect154 -7, Zorkaan survive-3 vial variants via hub175 sects182/136/
154/75, sect80 single-round loss comparison, GuardDog enemy-loss-ignore
x3 + unarmed sects101/312 only, Farmer's Son enemy losses halved
sect53, surprise ignore sects9/138/185/211 + sect206, win-rounds
sects52/160/299, Kai named deltas Spawnsmite+1/Kaistar+2/Alema+2/
Illuminatus+2), formal gate audit +37 legs across 26 sects (TODO 18 -> 0).
P6: final audit (`tools/enrich_p6.py`, 1281 fail-loud checks (1171 at P6 + 87 R1 locks + 12 R2 locks + 10 R3 locks +1 tunnel-sweep lock):
structure 350 knots/547 diverts, terminals 7, combat36 tuples + all
P5 setter families, RNT38 bands + roll-mods, END losses 31 sects/32
occ + sect226 restore, meals x23, GC pays occ14/4 sects + gains occ0,
danger {46,116,243}/notice {} unmoved, gated101 cond dict exact
(plain49/neither2/defender5/sentinel8/superior2/newdisc3/bow5/gold2/
outcome8/item17 + tunnel gates shop237/labs/vials/tools/vault/lodging),
P5 LEGS x37 lock, vial routing + rank complements, bow census + sect66
lock, loud census, 4-path wizard/VAR233 (233 declared VARs / 231 b24_ /
123 b24_has_, declaration counts) audits, capped Curing x314, media46
(ill1-20 + small1-12, frontmatter PNGs unpacked) + cover 480x800,
labels <=85/digit-free, pool-completeness locks (pack pool complete
since R3; sect67 Kai Clothes exclusion is a caller-local stash), qa_config finals asserted).
R1 review: 4 parallel audits parent-verified -- numeric re-derivation 0 defects
(END 34/34, RNT 38/38, GC/meals exact), gated census exact 101/101, combat36
stats/immunity/Kai-deltas/clone-parity exact; fixes: Kai Clothes discard-enough
sects156/348 (pack 9 discards 1 item not 2), label sweep x83 via enrich_p5
R1_RENAMES (unnamed gated Use-it x23 named, bare/generic/yet-to-attain/
choose-not complements x56 honest incl. garbled sect35 fragment, Pay-guard
amounts x2, aim-knot terminators sects56/113 x2), dead-entry last-loss resets
x3 clones in rules.ink (latent), TUNNEL_CONDS sect91 lock added. Ruled-kept:
shop237 Arrow buys uncapped (B23 precedent; sect66 preserves stock >6),
sects56/113 inherited sect231 gates (labels clarified only), sect66 refill.
No shared/engine change (rules.ink is book24-local).
R2 review: 4 fresh audits parent-verified -- wizard quotas/caps/Back-chains
+ VAR233 census clean, directed coverage all rank positives + victory
C(16,k) ceilings, shop/gain edges, doc hygiene; fixes: sect39 weapon pool
excludes Bow/Silver Bow per source "neither a Bow, nor your Kai Weapon"
(Bow-only holder keeps Bow, loud no-weapon print), sect344 Herbmastery
gate reads the wizard-synced toggle like its sibling toggle gates (census
recategorised plain49/newdisc3 in enrich_p6 + directed_b24), meal helpers
gain the missing lw_dead guards (latent), Seota Dust comments corrected
(reachable via veteran declaration only with 0 sect setters -- behaviour
kept at B22/B23 parity, Cowana stays inert; machine-locked), rules.ink
stale-comment sweep (B24 immunity census, sect80 clone comments,
Karvas/timed inert, force-unarmed sects101/312), END denominator annotated
(34 = 32 sect losses + sect80 surge + sect226 restore).
R3 review: 4 fresh audits parent-verified -- sect graph is a pure DAG
(0 cycles/self-loops; every within-knot loop gated/bounded; fan-out diff
vs source fully explained by puzzles + footnote cf. links), prose fidelity
bookwide (60,810 source <p> words; 0 narrative sentences dropped -- see
below), item/VAR lifecycles + pool token-sets re-derived, wizard state
machine traced exhaustively for all 4 paths (Back symmetry, GWM/item caps,
toggle sync, terminal verdicts all clean); fixes: Kai Clothes join the
generic pack lose pool (sect67's "excluding your Kai Clothes" exclusion
had been over-generalised to sects284/333, whose source has no exclusion
-- clothes-only packs falsely printed "No Backpack items to lose") with
the sect67 exclusion now a caller-local stash/restore in enrich_p2, and
the duplicate dead Gallowbrush pool branch removed; source <ol> lists
printed in place at sects148 (three puzzle questions), 128/274 (potion
effect descriptors), 79/237/292 (tool/price/vault lists) -- shared
draft.py SectParser captures <p>/<h3> only, so <li> content was dropped
with dangling "following/above" references (book24-local restore; shared
parser fix deferred -- it would regenerate every book); dangling
conditionals completed at sects222/224 (draft turn-to stripping left
"If ... lower." / "If you have survived this painful fall." fragments);
armoury Back-to-disciplines choices now warn "(kit picks reset)" (the
New-path finish_kit gear reset silently discarded kit picks made before
going Back). Ruled-kept: ->-> leave choices in take/forfeit sects (inkcpp
choice THREAD frames make the pop land on the post-choice gather --
verified in the fnf/inkcpp eenk-patches runner source), sects134/229
-> game_over terminal print (series death-terminal convention via
draft/P4 DEATH_TERMS; the 4 END death terminals carry the mission-
accomplished para), dead Special-loss/offer helpers (0 callers, no
source Special-erase sect in B24), declarable-only Specials with no
B24 readers (series veteran parity).
AUDIT-ONLY at P6: no coded chunk change (PATCHES empty) — the source
possess-turn audit found every positive possession leg already gated
at P2/P4/P5 (the 37 P5 gates were the last genuine misses; remaining
hits are neither/yet-to-attain complements kept open).
RNT loud-shape derivation locked at QA-GATE: rnt_mix_skip [339] (sect339
else band mod-reachable only) / rnt_bespoke_skip [] (every other RNT
sect partitions clean; sect62 single-dest auto-passes).
QA-GATE: `directed_b24` in shared `tools/qa/qa_fuzz.py`
(`directed_test "directed_b24"`: census101 exact, optimal plain
Senior5 + Defender8 per-disc presets, new-disc/Superior/Sentinel/
Defender tier presets with rank read from the b24_rank_level VAR,
puzzle edges + wrong arms, hub175 per-vial routes ->209 + decline
->75, rank-gate spot sect5->286, danger321 both arms (textual lock),
shop237 buy leg + bow fire legs (win-high preset), outcome partitions
win-rounds sects52/160/299 + sect80 lloss/eloss, NULL visited227,
all-on miss6 ev-false, victory search 4368/4368 Senior5 + 8008/8008
Superior6 + 11440/11440 Sentinel7 + 12870/12870 Defender8 combos reach
350, legal union 350 nodes / 101 gated / 7 terminals) and Monte Carlo
enabled with N2000 probes (`mc_expect` blocks36/knots36, evAllow0/
temp0/all-else 0, FAILMID32 allowlist, timeouts check True,
evdead/sword/dbl/shield/helm/waist held False, helm cs/end 0/0).
`eenk-converter.json` lonewolf24 `lastUpdateTime` was the P0-cloned
placeholder 2026-12-11T12:28:22Z at P6; recomputed from git history in
29270da/7c23bcd/3d27cf3 + the R3 follow-up (value = committer time of
the last output-determining commit at each step; see `decisions.log`
p6-converter + r2-docs + r3-baseline).

Locked at P1: 350 sections; terminals
[42, 111, 134, 229, 267, 300, 350]; puzzles sects297/148/158
(numbered-entry diverts to sects40/280/221). `qa_config.py` locks:
expects 36/36/38 + lists, orphan_allow [], danger_choices
{46: [229, 134], 116: [229, 134], 243: [229, 134]}, notice_texts {},
readability_focus 11 locked sects, mech allows []/[], rnt skips
[339]/[]/[].

Deterministic JSON 1079706B `396a967e` (R3), plain BIN 892256B
`d72367c6` (SDE-pinned; byte-identical on rebuild), snapshot BIN
892256B `8d2df64b` (header stamp differs in media mode), .media
748748B `0e99b6e2` (unchanged by R1-R3), .eenk 713521B `c8347cbb` —
snapshot verified, then plain restored (sidecars deleted first).
Build artefacts stay gitignored in `build/` (see `decisions.log`
p6-baseline/p6-final + r1-baseline/r2-baseline/r3-baseline).

## Building

```bash
PYTHON=py SOURCE_DATE_EPOCH=1700000000 INKCPP_CL=<path-to-inkcpp_cl.exe> bash book24/build.sh
```

Set `SOURCE_DATE_EPOCH` (1700000000 in the recorded finals) for a
reproducible `.bin` hash; without it the inkcpp header stamp drifts
(the `.json` stays deterministic either way).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
The full pipeline passes end-to-end at P6+QA-GATE (see
`decisions.log` p6-baseline). Without `inkcpp_cl` on
PATH/`$INKCPP_CL` the `.bin` step WARNs and keeps any stale `.bin`
(build still RC0, `.json` always rebuilt). For the device `.bin`,
point `INKCPP_CL` at eenky's `inkcpp_cl.exe` (see `../TOOLCHAIN.md`).

## Inputs (local-only, never commit)

`../Materials/24 - Rune War/xhtml/en/xhtml/lw/24rw/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: `cover_epub` 24rw.epub (`cover_src` cover.jpg fallback name only).

## Outputs

- Generated `book24_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored ingest metadata (no prose).
