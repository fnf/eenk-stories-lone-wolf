# book18/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run;
p4 standalone reruns clean on post-P5 chunks at P6 verification).

P1: `enrich_p1.py` — combat coding (34 p.combat sects: plain x28 incl.
evade4 x3, combat_temp x5 conditional mace/somm/player-4,
combat_capped x1 sect303 loss-record, win-rounds sect33, psi_immune
x9, pre-END stanzas, sect98 restore-all-lost), RNT coding (33 sects:
silent30 with discipline/item/rank/END mods + loud3 sects128/296/325;
GWM-Bow sect297). No riddle diverts (sect344 footnote creates no edge).
P2: `enrich_p2.py` — gates/takes/losses/gold/meals/nav/evade rulings
+ readability splits sects121/238/270/271; TODO 129->0 (B17 P2 pattern
adapted to the B18 census: 13 forced meals, meal gains x3, gold
pays/gains + Lune 4:1 conversions, confiscations x3, shop sect339,
weapon/bow offers at saddle lists; R1 adds survivor Lost prints,
label honesty renames x58 (57 sids), honest Leave/shop/sect42 prints, and
forced-record sects89/202; R2 adds sect113/317 snapshot fixes,
confiscation per-category prints, shop Buy Bow bow_held gate, label
renames x17). R3 adds sect97 short-pay partition + sect202 Backpack guard +
label renames x6 + rules.ink Kai-blast psi fix (see book README R3). The sect345 conditional -10/-6
END loss (KaiScreen) was folded into this pass at the P6 numeric
sweep, superseding the draft unconditional -10 kept at P2.
P3: `enrich_p3.py` — meal/restore upgrades (13 hunted meal prints
loud, actual-delta restores sects19/51/59/98/103/210/346) + rules-
census validation of the P3 wizard block in `rules.ink` (New 4-of-12,
Veteran GrandThane any-9 CS30-39/END40-49/GWM7, kit Quarterstaff-in/
Broadsword-out, carry-overs incl. Platinum/SilverSeal/Oede/Matho,
Laumspur +4 tunnels x6 validated, Curing tick wired at R1 x316 via
generic_curing_pass in this pass (was not coded at P3)).
P4: `enrich_p4.py` — danger/notice (danger suffix sect232->251,
notice 0) + media (34 placements/31 distinct: 20 large ills +
14 small inserts, illstrat exact, cover-fit verified; packaging via
shared `tools/package_media.py`, not pipeline) + bow-strict (census
47: BOW1 x6 fire legs, entry erases x7 at sects178/192/243/297/334/
336/341, GWM-Bow x1 sect297, Silver Bow sync verified; B16
P5/P6/P9 mechanisms in one sectioned pass).
P5: `enrich_p5.py` — formal discipline-gate audit (B17 P5 pattern:
48 new visibility-only gates plain24/tier19/Somm3/item2 + heat
exemptions x5 (R1: survivor Lost prints inside the heat blocks),
renames x8 on new legs, census 72 gated
(disc29/tier25/item6/somm3/bow6/price3) + ruled-open history9/
healing1/END2/danger1, full 496-leg partition fail-loud;
GrandThane gate-unlock sole-inbound targets, talisman loop proof,
history open (no completed-books state), mind census 0).
P6: `enrich_p6.py` — final audit-only invariants (`// P6:` unused;
PATCHES empty, writes nothing, fail-loud; B16-P11 pattern: structure
350/496, combat34/RNT33, danger1 {232:251}, gates72/bow47 exact,
meals/gold/END-loss censuses incl. sect345 conditional, WIZ/VAR84/
media34 locks, MC+directed final locks, sect303 capped assert
corrected to B18 truth; R1 locks updated: curing tick316, loud
census Lost75/Left70, rnt_mix_skip[297], MC helm True cs2).

Pipeline (`book.json`, P6): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 -> fix_bold_cond ->
compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
Pipeline complete through P6 (= B16 P11 + QA-GATE).
