# book07/tools — enrich passes (P13 DONE, Issue #3 RNT loud)

- `enrich_p1.py` — combat/RNT mechanics (39/40, Adgana/venom/temp/win_branch; 62 sids).
- `enrich_p2.py` — gates+bulk (TODO 90→0, Magnakai/item/light/Bow gates, loot/loss, Lorestone/strip, puzzles 100/306→34; 99 sids).
- `enrich_p3.py` — meal/Sabito/Amulet/consumables + Sword 279/Solaris 216 + heal-post/Curing (12 explicit + generic 350 Curing/heal-post; Adgana audit 13/15 P7).
- `enrich_p5.py` — content gates 66/313/224/96/15 + Bow+Arrow 10 + arrows strict + danger4 P5-added (total danger11 keys/13 legs with P6 304 + P10 4 + P11 4)/notices2 (19 sids).
- `enrich_p6.py` — review1: Sword honesty 98/298/287/259 + Bow/disc gaps 69/295/276/164/265/117 + arrows 50/276 + labels (Prefer-strip 19 + verb honesty) + danger twin 304 + loud 122/Helmet/Waistcoat + small 14 placements.
- `enrich_p7.py` — review2: 26 WM-sword/27 mace-whole/214 Psi/233 choice/56 cap6/BoneSword + 14 disc gates + light nouns + loud33 (28 sids).
- `enrich_p9.py` — review3: Div 135/187 + Path 239 gates + 241 floor/131 Bow/15 cap6 + 107 label + 59/104 loud (8 sids).
- `enrich_p10.py` — review4: 27 auto + 178/221 fallback+gather + 250/200/309/315 danger + 5 loud/270 label/314+196+124+180 comments (13 sids).
- `enrich_p11.py` — review5: 214 Nexus-waive/43 convert-only + 161/236 rack offers + 2/46 danger both-arches + 314/196/232 comments (9 sids).
- `enrich_p12.py` — review6: 222 -3/131+32 WM-loss + 265/107/287 danger + 66 fatal/257 notice + 252 label + 5/27/43/79 comments (13 sids).
- `enrich_p13.py` — Issue #3 RNT loud: 241 0-damage + Adgana 13-site verify (1 sid + rules verify).

No p4 by design (rules-only: creation wizards + WM 9-pick + kit/carryover in `rules.ink`).
P6 also touches `rules.ink` (`// P6:` markers: Helmet/Waistcoat END-value prints).
P7 also touches `rules.ink` (`// P7:` markers: b7_mace_bonus/b7_stashed_spear/Adgana non-win checks).
P9 also touches `rules.ink` (`// P9:` markers: restore quiver cap6).
P10 touches sections only (no rules change).
P11 touches sections + rules comment (B6 P10 marker clarify, no logic change).
P12 touches sections + rules logic (`// P12:` markers: b7_remove_one_weapon WM-aware loss).
P13 touches sections (241 0-damage) + rules logic (`// P13:` markers: Adgana addicted/save VARs + function flags + 13 call-site prints).
END-revert: none Section-side (survey: no give/loss of END gear; 122/264/335 keep worn Specials).
VAR-pack swaps stay leave-only (B6 precedent).

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).
