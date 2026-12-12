// === Book 29 rules.ink — P2 bulk mechanics (see decisions.log p2-*) ===
// B29 P2 re-derived from 29tsoc source Dec 12 (equipmnt/gamerulz/
// levels/discplnz/imprvdsc + sect maintexts; logic mirrored from
// Book 28 P2, all values B29-censused): rank contract
// b29_rank_level (Senior5/Superior6/Sentinel7/Defender8/Guardian9/
// SunKnight10/SunLord11/SunThane12/GrandThane13; P3 wizard sets
// 5-13 per ruling A, P2 gates read >= helpers per ruling D with
// ==12 partition legs x3 sects25/56/269), Grand Master toggles via
// b29_has_gm over grand_master LIST (P3 wizard-synced), single GC
// pouch cap 50 on shared `gold` VAR (ruling B corrected: Ren 10:1
// at pay/gain points -- Ren digit legs x119, GC x112, non-divisible
// Ren x1 sect187 amount4 NPC token, no player leg), forced meal
// sect55 (lose3 form; GH branch helper-uniform, GH meal-word
// intersection x0), item toggles wired into pack_used/
// special_count (Backpack 15 toggles + 8 dose counters + berries
// margin x1; Special counted x6 + Quiver + KaiWeapon; Weapon
// adjuncts Bow/Kirusami), Kai Weapon possession state
// b29_kai_weapon/type (P3 wizard sets; steal/lose/restore chart
// events x0; named combat bonuses Spawnsmite/Valiance sects
// [2,51,100,230,319] are P5 readers). Bow firing/arrow spends
// are P4 (possession state only here); wizard is P3; combat
// clone is P5 (P5 COMBAT markers below).

// Grand Master discipline pool (16 names, same set as Books
// 23-28; the P3 wizard writes grand_master).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship
VAR grand_master = ()

=== function b29_has_gm(d) ===
// P2 discipline readers (gates/RNT mods) over grand_master (P3 sync).
~ return grand_master ? d

// Rank level VAR (Senior 5 / Superior 6 / Sentinel 7 / Defender 8
// / Guardian 9 / Sun Knight 10 / Sun Lord 11 / Sun Thane 12 /
// Grand Thane 13; P3 wizard sets per ruling A). P2 gates read >=
// helpers (ruling D: reached / or-higher prints keep >= semantics;
// Sun-Thane-partition legs sects25/56/269 read ==12).
VAR b29_rank_level = 5

=== function b29_is_superior() ===
{ b29_rank_level >= 6:
    ~ return 1
}
~ return 0

=== function b29_is_sentinel() ===
{ b29_rank_level >= 7:
    ~ return 1
}
~ return 0

=== function b29_is_defender() ===
{ b29_rank_level >= 8:
    ~ return 1
}
~ return 0

=== function b29_is_guardian() ===
{ b29_rank_level >= 9:
    ~ return 1
}
~ return 0

=== function b29_is_sun_knight() ===
{ b29_rank_level >= 10:
    ~ return 1
}
~ return 0

=== function b29_is_sun_lord() ===
{ b29_rank_level >= 11:
    ~ return 1
}
~ return 0

=== function b29_is_sun_thane() ===
{ b29_rank_level >= 12:
    ~ return 1
}
~ return 0

=== function b29_is_grand_thane() ===
// Grand Thane tier (rank >= 13, ladder top; ==13 prints in source).
{ b29_rank_level >= 13:
    ~ return 1
}
~ return 0

// ---------- P2: Grand Weaponmastery weapon types (P3 wizard sets) ----------
LIST B29GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b29_gwm = ()

=== function b29_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (RNT mods sects18/91/159/
// 189/211/234/333 print proficiency, not mere GWM). Bow firing P4.
{ b29_has_gm(GrandWeaponmastery) == 1 and b29_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P2(B29): state VARs (wizard-set at P3 where noted) ----------
VAR b29_kai_weapon = "" // Kai Weapon name (equipmnt table x10; empty = none held); P3 wizard choice; P5 named-trigger readers Spawnsmite/Valiance sects[2,51,100,230,319]; chart steal/lose/restore events x0
VAR b29_kai_weapon_type = "" // Kai Weapon type; P3 wizard choice
VAR b29_has_bow = 0 // Bow held (Weapons adjunct, counts in b29_weapons_total); P3 kit / shops sects71/124/325 / armoury sect344; firing spends P4 (helpers below)
VAR b29_arrows = 0 // Arrows held (kit 6 per equipmnt; shops +1ea; armoury sect344 fill-to-12; spends P4)
VAR b29_has_quiver = 0 // Quiver (Special counted; P3 kit / armoury sect344; capacity 12 arrows per sect344 print)
VAR b29_has_flute = 0 // Flute (Backpack kit choice per equipmnt; pack-counted state only)
VAR b29_has_rope = 0 // Rope (Backpack; kit / shops / find sect76)
VAR b29_has_lantern = 0 // Lantern (Backpack; shops sects13/45/73/171/245 / find sect76)
VAR b29_has_candles = 0 // Candles (Backpack; shop sect13)
VAR b29_has_manacles = 0 // Manacles (Backpack; shop sect13)
VAR b29_has_whetstone = 0 // Whetstone (Backpack; shop sect13)
VAR b29_has_compass = 0 // Compass (Backpack; shops sects13/73 / find sect76)
VAR b29_has_mortar_pestle = 0 // Mortar and Pestle (Backpack; shop sect45)
VAR b29_has_chisel = 0 // Chisel (Backpack; shop sect45)
VAR b29_has_hammer = 0 // Hammer (Backpack; shops sects45/245)
VAR b29_has_telescope = 0 // Telescope (Backpack; shop sect45)
VAR b29_has_crowbar = 0 // Crowbar (Backpack; shop sect245)
VAR b29_has_iron_pot = 0 // Iron Pot (Backpack; shop sect245)
VAR b29_has_spyglass = 0 // Spyglass (Backpack; shop sect245)
VAR b29_has_blanket = 0 // Blanket (Backpack; shop sect73)
// Potion dose counters (1 pack slot per set while >0):
VAR b29_laumspur_doses = 0 // Laumspur doses (sect46/275 print +4 after combat, Eye-loss cap = actual lost; kit 1 dose P3; drink helper for P5 offer caller)
VAR b29_laumwort_doses = 0 // Laumwort doses (shop sect185 2GC; print +2 anytime; drink helper for P5 offer caller)
VAR b29_oxydine_doses = 0 // Oxydine doses (shops sects105/185; print +2 anytime + Korovax cure (cure leg x0 state, print-only); drink helper for P5 offer caller)
VAR b29_alether_doses = 0 // Alether doses (shops sects43/105/185/258; print +2CS 1 combat -- P5 reader; counter only here)
VAR b29_malavan_doses = 0 // Malavan doses (shops sects43/105/185; print +2CS+psi 1 combat -- P5 reader; counter only here)
VAR b29_tazheng_doses = 0 // Tazheng doses (shops sects38/200/339; swallow sect84 via gate sect35; counter + administer here)
VAR b29_sabito_doses = 0 // Tincture of Sabito Root doses (shops sects38/43/200/339; swallow sect232 via gate sect334; counter + administer here)
VAR b29_karmo_doses = 0 // Karmo doses (shops sects38/185/200/339; consume + RNT loss coded at those sects; sell sect105 20GC leg)
VAR b29_alether_berries = 0 // Alether Berries doses (margin item, 0 pack slots per sect226 print; gain sect226 x1; print +2CS 1 combat -- P5 reader)
// Special toggles counted (cap 12, discard-if-max pool):
VAR b29_has_tracker_gem = 0 // Tracker-Gem (Special counted; record sect1)
VAR b29_has_samor_queen = 0 // Samor Queen (Special counted; record sect15 win / exchange sect128; gate sect179)
VAR b29_has_wardstone = 0 // Wardstone (Special counted; exchange sect128 / buy sect241 20GC; foe-CS-vs-Undead print is P5 reader)
VAR b29_has_consulate_pass = 0 // Consulate Pass (Special counted; record sect36; shown sect231 retained; gates sects155/212/289)
VAR b29_has_eye = 0 // Eye of Agarash (Special counted; record sect192 discard-if-max; cannot-discard-for-Ring sect72; handover sect350; drain-cap readers sects20/46/86/134/235/236/275/287 coded P2, combat drains P5)
VAR b29_has_kenga_ring = 0 // Kenga Ring (Special counted; optional take sect72 discard-if-max; drain-reduce flag b29_ring_active set sect72)
// Weapon adjunct (counts in b29_weapons_total; +1CS / undead-x2 / first-use-3 prints are P5 readers):
VAR b29_has_kirusami = 0 // Kirusami (Weapon adjunct recorded in Weapons section per sect125 print; take sect125; gates sects130/140/160)
VAR b29_kirusami_enhanced = 0 // R1(B29): sect119 transmutation (undead x3; round-1 cost 4; wizard/gear resets 0)
VAR b29_last_starve = 3 // Actual END lost on last starved meal (sect-side print)
VAR b29_lost_item = "" // Item name set by lose helpers (sect-side loud prints)
VAR b29_wager = 0 // Wager stake stash (set at confirm sects62/114/291/314; cleared at payout/lose sects5/12/41/132/147/187/320)
VAR b29_ring_active = 0 // Kenga Ring drain-reduce armed (set sect72 on RNT 6-9; consumed by next P2 drain sect; combat drains read at P5)
VAR b29_armoury_page = 0 // P2(B29): sect344 armoury tunnel page (0 LIST weapons / 1 adjuncts+specials; visibility paging)
VAR b29_shop13_page = 0 // R1(B29): sect13 shop buy paging (page0 buys 0-3 / page1 buys 4-6; menu<=8)
VAR b29_shop45_page = 0 // R1(B29): sect45 shop buy paging (page0 buys 0-3 / page1 buys 4-6; menu<=8)
VAR b29_shop245_page = 0 // R1(B29): sect245 shop buy paging (page0 buys 0-3 / page1 buys 4-6; menu<=8)
VAR b29_stock258_laumspur = 2 // P2(B29): sect258 Laumspur stock x2 (decrement per buy)
VAR b29_stock336_laumspur = 3 // P2(B29): sect336 Laumspur stock x3 (decrement per buy)
VAR b29_stock199_laumwort = 2 // P2(B29): sect199 free-take stock (decrement per take)
VAR b29_stock199_laumspur = 3 // P2(B29): sect199 free-take stock (decrement per take)
VAR b29_stock199_oxydine = 1 // P2(B29): sect199 free-take stock (decrement per take)
VAR b29_stock199_alether = 1 // P2(B29): sect199 free-take stock (decrement per take)
VAR b29_stock199_malavan = 1 // P2(B29): sect199 free-take stock (decrement per take)

// ---------- P2(B29): dose slot counts (1 slot per potion set while >0) ----------
=== function b29_laumspur_slots() ===
{ b29_laumspur_doses > 0:
    ~ return 1
}
~ return 0

=== function b29_laumwort_slots() ===
{ b29_laumwort_doses > 0:
    ~ return 1
}
~ return 0

=== function b29_oxydine_slots() ===
{ b29_oxydine_doses > 0:
    ~ return 1
}
~ return 0

=== function b29_alether_slots() ===
{ b29_alether_doses > 0:
    ~ return 1
}
~ return 0

=== function b29_malavan_slots() ===
{ b29_malavan_doses > 0:
    ~ return 1
}
~ return 0

=== function b29_tazheng_slots() ===
{ b29_tazheng_doses > 0:
    ~ return 1
}
~ return 0

=== function b29_sabito_slots() ===
{ b29_sabito_doses > 0:
    ~ return 1
}
~ return 0

=== function b29_karmo_slots() ===
{ b29_karmo_doses > 0:
    ~ return 1
}
~ return 0

// ---------- Toolkit-required pack interfaces (P2 counts) ----------
// Per-book Backpack toggles + dose slots join shared pack + meals;
// cap via pack_cap (P3 wizard sets 10). Kai Weapon counts as a
// Special Item, never in pack space. Alether Berries = 0 slots.
=== function pack_used() ===
// Tail terms: toggles Rope/Flute/Lantern/Candles/Manacles/Whetstone/Compass/MortarPestle/Chisel/Hammer/Telescope/Crowbar/IronPot/Spyglass/Blanket + 8 dose slots -- comment must never sit mid-expression (Ink // truncates the line).
~ return LIST_COUNT(pack) + meals + b29_has_flute + b29_has_rope + b29_has_lantern + b29_has_candles + b29_has_manacles + b29_has_whetstone + b29_has_compass + b29_has_mortar_pestle + b29_has_chisel + b29_has_hammer + b29_has_telescope + b29_has_crowbar + b29_has_iron_pot + b29_has_spyglass + b29_has_blanket + b29_laumspur_slots() + b29_laumwort_slots() + b29_oxydine_slots() + b29_alether_slots() + b29_malavan_slots() + b29_tazheng_slots() + b29_sabito_slots() + b29_karmo_slots()

=== function add_pack(item) ===
{ has_backpack == 0:
    ~ return 0
}
{ pack ? item:
    ~ return 0
}
{ pack_used() >= pack_cap:
    ~ return 0
}
~ pack += item
~ return 1

=== function b29_weapons_total() ===
// P2: 2-weapon cap counts Bow + Kirusami alongside LIST weapons
// (Kai Weapon sits outside the 2-weapon cap -- excluded).
~ return LIST_COUNT(weapons) + b29_has_bow + b29_has_kirusami

// ---------- P4(B29): Bow firing helpers (equipmnt quiver+arrow
// rule; strict gates/spends coded in enrich_p4) ----------
=== function b29_bow_held() ===
{ b29_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b29_use_arrow() ===
{ b29_bow_held() == 0:
    ~ return 0
}
{ b29_arrows > 0:
    ~ b29_arrows = b29_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2(B29): Special Items held count (cap 12) ----------
=== function b29_special_count() ===
// P2(B29): Special Items held count (toolkit special LIST +
// per-book Special toggles). The toolkit Map token is excluded
// (a Map is not a Special Item). Kirusami is EXCLUDED (recorded
// in the Weapons section per sect125 print, not Special Items).
~ temp sc29 = LIST_COUNT(special)
{ special ? Map:
    ~ sc29 = sc29 - 1
}
{ b29_has_quiver == 1:
    ~ sc29 = sc29 + 1
}
{ b29_has_tracker_gem == 1:
    ~ sc29 = sc29 + 1
}
{ b29_has_samor_queen == 1:
    ~ sc29 = sc29 + 1
}
{ b29_has_wardstone == 1:
    ~ sc29 = sc29 + 1
}
{ b29_has_consulate_pass == 1:
    ~ sc29 = sc29 + 1
}
{ b29_has_eye == 1:
    ~ sc29 = sc29 + 1
}
{ b29_has_kenga_ring == 1:
    ~ sc29 = sc29 + 1
}
{ b29_kai_weapon != "":
    ~ sc29 = sc29 + 1
}
~ return sc29

// ---------- P2(B29): gold pouch helpers (ruling B; cap 50) ----------
=== function b29_gain_gold(n) ===
// Gain up to n Gold Crowns (cap 50); returns actual gained.
~ temp before29 = gold
~ gold = gold + n
{ gold > 50:
    ~ gold = 50
}
{ gold < 0:
    ~ gold = 0
}
~ return gold - before29

=== function b29_pay_gold(n) ===
// Pay up to n Gold Crowns (floor 0); returns actual paid.
~ temp before29p = gold
~ gold = gold - n
{ gold < 0:
    ~ gold = 0
}
{ gold > 50:
    ~ gold = 50
}
~ return before29p - gold

// ---------- P2(B29): meal structure (forced meal sect55 only) ----------
=== function b29_eat_meal() ===
// Eat 1 carried Meal (guarded); returns 1 if eaten, 0 if none held.
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return 0

=== function b29_require_meal(lose_n) ===
// Grand Huntmastery hunt (return 2, no meal eaten) -> carried
// Meal (1) -> starve -lose_n END (0, actual delta in
// b29_last_starve). B29 census (p2-meals): exactly 1 forced-meal
// sect carries the unless-you-have-a-Meal sentence (sect55, lose
// 3); GH meal-word intersection x0 bookwide, so the GH branch is
// helper-uniform only (unreachable in B29 maintext, P6 locks).
{ lw_dead == 1:
    ~ return 0
}
{ b29_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > lose_n:
    ~ b29_last_starve = lose_n
- else:
    ~ b29_last_starve = lw_end
}
~ lw_end = lw_end - b29_last_starve
~ check_death()
~ return 0

// ---------- P2(B29): potion dose helpers (drink forms; P5 offer caller) ----------
=== function b29_drink_laumspur_potion() ===
// Swallow 1 Laumspur dose (+4 END capped, per sect46/275 prints;
// Eye-loss use restores only the actual points lost -- caller
// context is P5); returns actual healed (0 if none/dead/full --
// full guard precedes consumption, no silent consume). Caller
// is the P5 post-combat offer tunnel (no P2 sect caller).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b29_laumspur_doses <= 0:
    ~ return 0
}
~ temp heal29 = lw_end + 4
{ heal29 > lw_end_max:
    ~ heal29 = lw_end_max
}
~ temp healed29 = heal29 - lw_end
~ lw_end = heal29
~ b29_laumspur_doses = b29_laumspur_doses - 1
~ return healed29

=== function b29_drink_laumwort() ===
// Swallow 1 Laumwort dose (+2 END capped, per sect185 print);
// returns actual healed (0 if none/dead/full). Caller is the P5
// post-combat offer tunnel (no P2 sect caller).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b29_laumwort_doses <= 0:
    ~ return 0
}
~ temp heal29w = lw_end + 2
{ heal29w > lw_end_max:
    ~ heal29w = lw_end_max
}
~ temp healed29w = heal29w - lw_end
~ lw_end = heal29w
~ b29_laumwort_doses = b29_laumwort_doses - 1
~ return healed29w

=== function b29_drink_oxydine() ===
// Swallow 1 Oxydine dose (+2 END capped, per sect185 print);
// returns actual healed (0 if none/dead/full). Caller is the P5
// post-combat offer tunnel (no P2 sect caller).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b29_oxydine_doses <= 0:
    ~ return 0
}
~ temp heal29o = lw_end + 2
{ heal29o > lw_end_max:
    ~ heal29o = lw_end_max
}
~ temp healed29o = heal29o - lw_end
~ lw_end = heal29o
~ b29_oxydine_doses = b29_oxydine_doses - 1
~ return healed29o

// ---------- P2(B29): deterministic lose pools (hybrid toggle pack) ----------
// Chart order is not recorded by the hybrid LIST+toggle pack, so
// positional losses resolve in this fixed deterministic order
// (predecessor ruling).
=== function b29_lose_one_pack() ===
// Deterministic first-held Backpack slot by fixed precedence
// (sects32/79/123/232/315 positional erases + sects57/75 slot
// picks + shop sell legs); sets b29_lost_item. Dose counters
// clear as one slot (predecessor 1-slot ruling). Pool order:
// Sabito/Tazheng/Karmo/Malavan/Alether/Oxydine/Laumwort/Laumspur
// dose sets, then toggles, then generic pack LIST, then Meals.
{ b29_sabito_doses > 0:
    ~ b29_sabito_doses = 0
    ~ b29_lost_item = "Tincture of Sabito Root"
    ~ return 1
}
{ b29_tazheng_doses > 0:
    ~ b29_tazheng_doses = 0
    ~ b29_lost_item = "Tazheng"
    ~ return 1
}
{ b29_karmo_doses > 0:
    ~ b29_karmo_doses = 0
    ~ b29_lost_item = "Karmo"
    ~ return 1
}
{ b29_malavan_doses > 0:
    ~ b29_malavan_doses = 0
    ~ b29_lost_item = "Malavan"
    ~ return 1
}
{ b29_alether_doses > 0:
    ~ b29_alether_doses = 0
    ~ b29_lost_item = "Alether"
    ~ return 1
}
{ b29_oxydine_doses > 0:
    ~ b29_oxydine_doses = 0
    ~ b29_lost_item = "Oxydine"
    ~ return 1
}
{ b29_laumwort_doses > 0:
    ~ b29_laumwort_doses = 0
    ~ b29_lost_item = "Laumwort"
    ~ return 1
}
{ b29_laumspur_doses > 0:
    ~ b29_laumspur_doses = 0
    ~ b29_lost_item = "Laumspur"
    ~ return 1
}
{ b29_has_rope == 1:
    ~ b29_has_rope = 0
    ~ b29_lost_item = "Rope"
    ~ return 1
}
{ b29_has_flute == 1:
    ~ b29_has_flute = 0
    ~ b29_lost_item = "Flute"
    ~ return 1
}
{ b29_has_lantern == 1:
    ~ b29_has_lantern = 0
    ~ b29_lost_item = "Lantern"
    ~ return 1
}
{ b29_has_candles == 1:
    ~ b29_has_candles = 0
    ~ b29_lost_item = "Candles"
    ~ return 1
}
{ b29_has_manacles == 1:
    ~ b29_has_manacles = 0
    ~ b29_lost_item = "Manacles"
    ~ return 1
}
{ b29_has_whetstone == 1:
    ~ b29_has_whetstone = 0
    ~ b29_lost_item = "Whetstone"
    ~ return 1
}
{ b29_has_compass == 1:
    ~ b29_has_compass = 0
    ~ b29_lost_item = "Compass"
    ~ return 1
}
{ b29_has_mortar_pestle == 1:
    ~ b29_has_mortar_pestle = 0
    ~ b29_lost_item = "Mortar and Pestle"
    ~ return 1
}
{ b29_has_chisel == 1:
    ~ b29_has_chisel = 0
    ~ b29_lost_item = "Chisel"
    ~ return 1
}
{ b29_has_hammer == 1:
    ~ b29_has_hammer = 0
    ~ b29_lost_item = "Hammer"
    ~ return 1
}
{ b29_has_telescope == 1:
    ~ b29_has_telescope = 0
    ~ b29_lost_item = "Telescope"
    ~ return 1
}
{ b29_has_crowbar == 1:
    ~ b29_has_crowbar = 0
    ~ b29_lost_item = "Crowbar"
    ~ return 1
}
{ b29_has_iron_pot == 1:
    ~ b29_has_iron_pot = 0
    ~ b29_lost_item = "Iron Pot"
    ~ return 1
}
{ b29_has_spyglass == 1:
    ~ b29_has_spyglass = 0
    ~ b29_lost_item = "Spyglass"
    ~ return 1
}
{ b29_has_blanket == 1:
    ~ b29_has_blanket = 0
    ~ b29_lost_item = "Blanket"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b29_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b29_lost_item = "Meal"
    ~ return 1
}
~ b29_lost_item = ""
~ return 0

=== function b29_lose_one_special() ===
// Deterministic first-held discardable Special by fixed precedence
// (discard-if-max pool for Tracker-Gem/Queen/Wardstone/Pass/Eye/
// Ring records); sets b29_lost_item. Excludes the Eye of Agarash
// (sect72 cannot-discard print) and the Kai Weapon (never
// discarded). Generic LIST specials have no pool branch: B29
// attainable generic set is toolkit Map (excluded) only at P2.
{ b29_has_consulate_pass == 1:
    ~ b29_has_consulate_pass = 0
    ~ b29_lost_item = "Consulate Pass"
    ~ return 1
}
{ b29_has_wardstone == 1:
    ~ b29_has_wardstone = 0
    ~ b29_lost_item = "Wardstone"
    ~ return 1
}
{ b29_has_samor_queen == 1:
    ~ b29_has_samor_queen = 0
    ~ b29_lost_item = "Samor Queen"
    ~ return 1
}
{ b29_has_tracker_gem == 1:
    ~ b29_has_tracker_gem = 0
    ~ b29_lost_item = "Tracker-Gem"
    ~ return 1
}
{ b29_has_quiver == 1:
    ~ b29_has_quiver = 0
    ~ b29_arrows = 0
    ~ b29_lost_item = "Quiver"
    ~ return 1
}
{ b29_has_kenga_ring == 1:
    ~ b29_has_kenga_ring = 0
    ~ b29_lost_item = "Kenga Ring"
    ~ return 1
}
~ b29_lost_item = ""
~ return 0

=== function b29_lose_one_weapon() ===
// Deterministic first-held hand Weapon by Armory precedence
// (sect101 erase-1-Weapon); sets b29_lost_item. Pool: 9 LIST hand
// Weapons by precedence, then Kirusami, then Bow (Bow branch also
// clears Arrows per sect101 print). Kai Weapon excluded.
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b29_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b29_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b29_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b29_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b29_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b29_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b29_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b29_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b29_lost_item = "Bone Sword"
    ~ return 1
}
{ b29_has_kirusami == 1:
    ~ b29_has_kirusami = 0
    ~ b29_lost_item = "Kirusami"
    ~ return 1
}
{ b29_has_bow == 1:
    ~ b29_has_bow = 0
    ~ b29_arrows = 0
    ~ b29_lost_item = "Bow"
    ~ return 1
}
~ b29_lost_item = ""
~ return 0

// ---------- P2(B29): dose sell pool (sect105 sell leg) ----------
=== function b29_dose_total_excl_karmo() ===
// Count of non-Karmo potion doses held (sect105 sell gate).
~ return b29_laumspur_doses + b29_laumwort_doses + b29_oxydine_doses + b29_alether_doses + b29_malavan_doses + b29_tazheng_doses + b29_sabito_doses

=== function b29_sell_one_dose() ===
// Deterministic first-held non-Karmo potion dose by fixed
// precedence (sect105 sell-any-potion leg, 1 dose); sets
// b29_lost_item. Karmo has its own 20GC leg (not in this pool).
{ b29_malavan_doses > 0:
    ~ b29_malavan_doses = b29_malavan_doses - 1
    ~ b29_lost_item = "Malavan"
    ~ return 1
}
{ b29_alether_doses > 0:
    ~ b29_alether_doses = b29_alether_doses - 1
    ~ b29_lost_item = "Alether"
    ~ return 1
}
{ b29_oxydine_doses > 0:
    ~ b29_oxydine_doses = b29_oxydine_doses - 1
    ~ b29_lost_item = "Oxydine"
    ~ return 1
}
{ b29_laumwort_doses > 0:
    ~ b29_laumwort_doses = b29_laumwort_doses - 1
    ~ b29_lost_item = "Laumwort"
    ~ return 1
}
{ b29_laumspur_doses > 0:
    ~ b29_laumspur_doses = b29_laumspur_doses - 1
    ~ b29_lost_item = "Laumspur"
    ~ return 1
}
{ b29_tazheng_doses > 0:
    ~ b29_tazheng_doses = b29_tazheng_doses - 1
    ~ b29_lost_item = "Tazheng"
    ~ return 1
}
{ b29_sabito_doses > 0:
    ~ b29_sabito_doses = b29_sabito_doses - 1
    ~ b29_lost_item = "Tincture of Sabito Root"
    ~ return 1
}
~ b29_lost_item = ""
~ return 0

// P5 COMBAT BEGIN
// ---------- P5(B29): combat clone (replaces the P0 stub) ----------
// B29 clone mirroring the B28 pattern (sect-side setters before
// the call, b29_clear_combat_flags at every exit). B29-live
// readers only: flat CS mod (b29_combat_cs_mod: add x4/deduct
// x4/sect101 -2/sect347 conditional +2), first-round mod
// (sects83/161/296/328), round-2 companion mod (sect131),
// ignore-player-loss rounds (sects28/83/109/158/161/174/207/
// 296/328), ignore-enemy-loss rounds (sects54/257), one-combat
// Kai-weapon loss (sect257), weapon-term suppression
// (sects70/101/116/222), psychic modes (0 generic / 1 Psi-only
// sect116 / 2 none sect101 / 3 Kai-only sects70/100/121/222/256
// with surge bonus-cost setters), named Kai deltas
// (Spawnsmite +1 / Valiance +3 either-or sects2/51/100/230/319,
// possession gated), foe-undead + Wardstone foe mod (sects
// 2/28/51/150/174/207/230/262/304/319), Kirusami +1 CS / double
// vs undead / -3 first-round price (sect125 take print),
// per-round drain (sects60/100), big-hit bonus (sect342),
// round-7 foe stats (sect100), abort exits (sects48/66/157/194/
// 265/324), win_rounds + round-1 loss recorders (B27 form; reset at
// entry, NOT cleared at exits), Alether/Malavan active terms
// (offer tunnel before every call), Deliverance +20 once per
// adventure, and the post-combat potion offer tunnel (Laumspur
// after-combat prints; Laumwort/Oxydine anytime prints). No
// immunity VAR is carried: sect100 Mindblast block rides the
// draft immune_mb=1 arg, sects121/256 ride psychic mode 3.
// Sect100 Kai-blast (P6 amendment): sect-side b29_foe_end_delta
// setter (=-damage, blast path only) applied at clone entry as
// eend+delta; entry foe<=0 is a win exit (win_rounds=0).

VAR b29_combat_cs_mod = 0 // P5(B29): sect-side flat CS mod this combat (cleared at exits)
VAR b29_kai_named_delta = 0 // P5(B29): named Kai trigger extra over +5 base (Spawnsmite +1 sects2/51/100/230/319 / Valiance +3 same sects; conditional setters, cleared at exits)
VAR b29_foe_cs_mod = 0 // P5(B29): sect-side foe CS mod this combat (Wardstone -3 conditional setters at undead sects; cleared at exits)
VAR b29_foe_end_delta = 0 // P5(B29): sect-side foe END offset this combat (sect100 Kai-blast -damage setter; clone entry applies eend+delta; cleared at exits)
VAR b29_ignore_eloss_rounds = 0 // P5(B29): enemy ENDURANCE losses ignored first N rounds (sects54=1/257=2; cleared at exits)
VAR b29_ignore_lloss_rounds = 0 // P5(B29): player ENDURANCE losses ignored first N rounds (sects28/83/109/158/161/207/296/328=1, sect174=2; cleared at exits)
VAR b29_kai_weapon_loss = 0 // P5(B29): Kai Weapon unavailable this combat (sect257 setter; possession VAR held; cleared at exits)
VAR b29_suppress_terms = 0 // P5(B29): Kai/GWM/Kirusami weapon terms suppressed this combat (sects70/101/116/222 setters; cleared at exits)
VAR b29_psychic_mode = 0 // P5(B29): psychic reader mode (0 generic, 1 Psi-only sect116, 2 none sect101, 3 Kai-surge-only sects70/100/121/222/256; cleared at exits)
VAR b29_surge_bonus = 8 // P5(B29): Kai-surge CS bonus this combat (discplnz +8; sect setters 100->4, 121/256->3; restored at exits)
VAR b29_surge_cost = 1 // P5(B29): Kai-surge ENDURANCE cost per round (discplnz 1; sect70 improved form ->0; restored at exits)
VAR b29_psi_bonus = 4 // P5(B29): retained Psi-surge CS bonus (sect116 print +6 setter; restored at exits)
VAR b29_kai_surge = 0 // P5(B29): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at exits)
VAR b29_first_round_mod = 0 // P5(B29): CS mod in round 1 only (sects83/161/296/328 +3 setters; cleared at exits)
VAR b29_round2_mod = 0 // P5(B29): CS mod from round 2 (sect131 companion +5 setter; cleared at exits)
VAR b29_r1_extra_lloss = 0 // P5(B29): extra player loss in round 1 (sect54 surprise +1 setter; cleared at exits)
VAR b29_round_drain = 0 // P5(B29): player ENDURANCE drain per round (sect60 setter / sect100 Eye-conditional setter; cleared at exits)
VAR b29_abort_after_rounds = 0 // P5(B29): abort exit after this many calculated rounds (sects66/265=3, sects48/157/194/324=1 setters; 0 = none; cleared at exits)
VAR b29_foe_undead = 0 // P5(B29): foe is undead this combat (sect-side setters x10; Kirusami readers; cleared at exits)
VAR b29_big_hit_bonus = 0 // P5(B29): foe loss >3 deals +1 more (sect342 setter; cleared at exits)
VAR b29_r7_foe_cs = 0 // P5(B29): foe CS bonus in round 7 only (sect100 setter +5; cleared at exits)
VAR b29_r7_foe_end = 0 // P5(B29): foe END bonus added at round 7 (sect100 setter +5 permanent; cleared at exits)
VAR b29_alether_active = 0 // P5(B29): Alether/Alether-Berries dose swallowed for this combat (+2 CS; offer tunnel setter; cleared at exits)
VAR b29_malavan_active = 0 // P5(B29): Malavan dose swallowed for this combat (+2 to a yielding psychic form; offer tunnel setter; cleared at exits)
VAR b29_win_rounds = 0 // P5(B29): kill/last round recorded at clone exits (win/abort caller legs read it after return; reset at clone entry, NOT cleared at exits)
VAR b29_karmo_active = 0 // R1(B29): Karmo dose drunk (sect-side consume tunnel); clone entry doubles END for this combat only; cleared at exits
VAR b29_karmo_snap = 0 // R1(B29): pre-doubling END snapshot (restored at alive exits; reset at clone entry, NOT cleared at exits)
VAR b29_r1_eloss = 0 // P5(B29): round-1 enemy loss recorded (single-round caller legs sects48/157/194/324; reset at clone entry, NOT cleared at exits)
VAR b29_r1_lloss = 0 // P5(B29): round-1 player loss recorded (single-round caller legs sects48/157/194/324; reset at clone entry, NOT cleared at exits)
VAR b29_deliverance_used = 0 // P5(B29): Deliverance +20 emergency heal spent this adventure (discplnz; once-per-adventure form; NOT cleared at combat exits, cleared at creation resets)

=== function b29_clear_combat_flags() ===
// Clears every per-combat setter at every clone exit. NOT cleared
// here (by design): b29_win_rounds / b29_r1_eloss / b29_r1_lloss
// (recorded for caller legs; reset at clone entry) and
// b29_deliverance_used (adventure-standing; creation resets) and
// b29_karmo_snap (R1 restore snapshot; alive exits restore via
// b29_karmo_restore AFTER this clear, then zero it).
~ b29_combat_cs_mod = 0
~ b29_kai_named_delta = 0
~ b29_foe_cs_mod = 0
~ b29_foe_end_delta = 0
~ b29_ignore_eloss_rounds = 0
~ b29_ignore_lloss_rounds = 0
~ b29_kai_weapon_loss = 0
~ b29_suppress_terms = 0
~ b29_psychic_mode = 0
~ b29_surge_bonus = 8
~ b29_surge_cost = 1
~ b29_psi_bonus = 4
~ b29_kai_surge = 0
~ b29_first_round_mod = 0
~ b29_round2_mod = 0
~ b29_r1_extra_lloss = 0
~ b29_round_drain = 0
~ b29_abort_after_rounds = 0
~ b29_foe_undead = 0
~ b29_big_hit_bonus = 0
~ b29_r7_foe_cs = 0
~ b29_r7_foe_end = 0
~ b29_alether_active = 0
~ b29_malavan_active = 0
~ b29_karmo_active = 0
~ return 1

=== function b29_karmo_restore() ===
// R1(B29): undo the Karmo combat doubling (subtract the entry
// snapshot from the doubled pool, so combat gains/losses net
// through). Returns 1 iff the restore leaves LW dead (caller
// routes game_over); 0 when no doubling was active. Dead
// combat exits never call this (game_over anyway).
{ b29_karmo_snap > 0:
    ~ lw_end = lw_end - b29_karmo_snap
    ~ b29_karmo_snap = 0
    ~ check_death()
    { lw_end < 0:
        ~ lw_end = 0
    }
    {""}**Karmo ends. (END: {lw_end})**
    { lw_dead == 1:
        ~ return 1
    }
    ~ return 0
}
~ return 0

=== function b29_kai_active(immune_mb) ===
// Kai-surge toggle: GM KaiSurge held (toggle set at clone entry),
// END>6 (discplnz block). Modes 1 (Psi-only) and 2 (none) block
// Kai-surge outright; immune_mb never blocks Kai-surge (sect100
// partial resistance is the bonus-4 setter, sects121/256 the
// bonus-3 setter).
{ b29_psychic_mode == 2:
    ~ return 0
}
{ b29_psychic_mode == 1:
    ~ return 0
}
{ b29_kai_surge == 0:
    ~ return 0
}
{ b29_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b29_psi_active(immune_mb) ===
// Retained Psi-surge (+b29_psi_bonus, cost 2/round in the clone):
// mode 1 (sect116 print form) fires alone; generic mode 0 stacks
// with Kai-surge (B28 form); modes 2/3 block it (sect101 ban /
// Kai-only sects).
{ lw_end <= 6:
    ~ return 0
}
{ b29_psychic_mode == 1:
    ~ return 1
}
{ b29_psychic_mode != 0:
    ~ return 0
}
{ b29_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b29_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b29_bonus_psychic(immune_mb) ===
// Mode reader: 1 = Psi-surge print bonus (sect116 +6); 3 =
// Kai-surge-only at the sect-set bonus (sects70 +8/100 +4/
// 121+256 +3/222 +8); 2 = no psychic bonus (sect101); 0 =
// generic priority (Kai-surge toggle + retained Psi stack, else
// GM Mindblast +4 free, else retained Psi, else retained
// Mindblast +2; immune_mb blocks Mindblast forms only, sect100
// draft arg). Malavan active adds +2 when the form yields >0.
~ temp base = 0
{ b29_psychic_mode == 1:
    { b29_psi_active(immune_mb) == 1:
        ~ base = b29_psi_bonus
    }
}
{ b29_psychic_mode == 3:
    { b29_kai_active(immune_mb) == 1:
        ~ base = b29_surge_bonus
    }
}
{ b29_psychic_mode == 0:
    { b29_kai_active(immune_mb) == 1:
        ~ base = base + b29_surge_bonus
        { b29_psi_active(immune_mb) == 1:
            ~ base = base + b29_psi_bonus
        }
    }
    { base == 0 and b29_has_gm(KaiSurge) == 1 and immune_mb == 0:
        ~ base = 4
    }
    { base == 0 and b29_psi_active(immune_mb) == 1:
        ~ base = b29_psi_bonus
    }
    { base == 0 and immune_mb == 0:
        ~ base = 2
    }
}
{ b29_malavan_active == 1 and base > 0:
    ~ base = base + 2
}
~ return base

=== function b29_kai_term() ===
// Kai Weapon term: +5 base while possessed plus the sect-side
// named delta (Spawnsmite +1 / Valiance +3 either-or blocks),
// whole term 0 while suppressed (sects70/101/116/222) or the
// one-combat loss flag is set (sect257) -- possession VAR itself
// is held throughout. Floored at 0.
~ temp kai_term = 0
{ b29_suppress_terms == 0 and b29_kai_weapon != "" and b29_kai_weapon_loss == 0:
    ~ kai_term = 5 + b29_kai_named_delta
    { kai_term < 0:
        ~ kai_term = 0
    }
}
~ return kai_term

=== function b29_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in
// the weapons LIST, or the Kai Weapon TYPE mastered
// (b29_gwm_with_kai_type, P3 helper). Bone Sword counts as a
// Sword type (toolkit WS rule). Suppressed while the Kai weapon
// is one-combat-lost (B28 form; LIST legs stand in
// b29_bonus_weaponmastery only when not suppressed/lost).
{ weapons ? Axe and b29_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b29_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b29_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b29_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b29_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b29_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b29_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b29_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b29_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b29_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b29_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b29_kai_weapon_loss == 0 and b29_gwm_with_kai_type() == 1:
    ~ return 1
}
~ return 0

=== function b29_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered melee weapon held
// (discplnz/equipmnt). Suppressed entirely while weapon terms
// are suppressed (sects70/101/116/222 prints) or the Kai weapon
// is one-combat-lost (sect257, B28 form).
{ b29_suppress_terms == 1:
    ~ return 0
}
{ b29_kai_weapon_loss == 1:
    ~ return 0
}
{ b29_has_gm(GrandWeaponmastery) == 1 and b29_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b29_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms inert
// 0 in B29: disciplines LIST empty at wizard sync; unarmed -4
// applies when the weapons LIST is empty) plus the B29-live
// terms: GWM bonus, psychic mode bonus, Kai term, flat
// combat_cs_mod, Kirusami held +1 (sect125 take print;
// suppressed with the weapon terms), Alether active +2. The
// held Kai weapon (or retained Weaponmastery) cancels the
// toolkit unarmed -4 exactly once (B28 form; both legs
// suppressed while the Kai weapon is one-combat-lost).
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b29_bonus_weaponmastery()
~ cs = cs + b29_bonus_psychic(immune_mb)
~ cs = cs + b29_kai_term()
{ b29_combat_cs_mod != 0:
    ~ cs = cs + b29_combat_cs_mod
}
{ b29_has_kirusami == 1 and b29_suppress_terms == 0:
    ~ cs = cs + 1
}
{ b29_alether_active == 1:
    ~ cs = cs + 2
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and b29_kai_weapon_loss == 0:
    { b29_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { b29_kai_weapon != "" and b29_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== function b29_foe_term() ===
// Foe CS term for the clone ratio: the sect-side Wardstone
// conditional mod (b29_foe_cs_mod = -3 at undead sects while
// the Wardstone is possessed, sects128/241 prints). No floor.
~ temp foe_term = b29_foe_cs_mod
~ return foe_term

=== b29_offer_elixirs ===
// Pre-combat swallow offer (every combat call head tunnels
// here): Alether dose (+2 CS this combat via b29_alether_active;
// shop prints sects43/105/185/258 + Alether Berries sect226
// berries counter form) and Malavan dose (+2 to a yielding
// psychic form via b29_malavan_active; shop prints
// sects43/105/185/199). Single-shot knot (B27 offer form):
// entry guards cover the whole offer, so the offer is free
// when no dose is held or both forms are already active.
{ lw_dead == 1:
    ->->
}
{ b29_alether_doses <= 0 and b29_alether_berries <= 0 and b29_malavan_doses <= 0:
    ->->
}
{ b29_alether_active == 1 and b29_malavan_active == 1:
    ->->
}
+ { (b29_alether_doses > 0 or b29_alether_berries > 0) and b29_alether_active == 0 } [Swallow Alether.] **Swallow Alether.** ->
    { b29_alether_doses > 0:
        ~ b29_alether_doses = b29_alether_doses - 1
    - else:
        ~ b29_alether_berries = b29_alether_berries - 1
    }
    ~ b29_alether_active = 1
    {""}**Swallowed Alether (+2 CS this combat). (END: {lw_end})**
    ->->
+ { b29_malavan_doses > 0 and b29_malavan_active == 0 } [Swallow Malavan.] **Swallow Malavan.** ->
    ~ b29_malavan_doses = b29_malavan_doses - 1
    ~ b29_malavan_active = 1
    {""}**Swallowed Malavan (+2 psychic this combat). (END: {lw_end})**
    ->->
+ [Keep elixirs.] **Keep elixirs.** ->
    ->->

=== b29_offer_potions ===
// Post-combat offer (win exits tunnel here): Laumspur doses
// (+4 END each via b29_drink_laumspur_potion; after-combat
// prints sects43/105/185/258 + equipmnt), Laumwort doses (+2
// END each via b29_drink_laumwort; sect185 anytime print) and
// Oxydine doses (+2 END each via b29_drink_oxydine; sect185
// anytime print). Guards mirror at entry and loop top (dead /
// full END / no doses of any kind); helpers carry the same
// guards, so a full-END win never silently consumes.
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b29_laumspur_doses <= 0 and b29_laumwort_doses <= 0 and b29_oxydine_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b29_laumspur_doses <= 0 and b29_laumwort_doses <= 0 and b29_oxydine_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur doses {b29_laumspur_doses}, Laumwort doses {b29_laumwort_doses}, Oxydine doses {b29_oxydine_doses}.**
+ { b29_laumspur_doses > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b29_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b29_laumwort_doses > 0 } [Drink Laumwort.] **Drink Laumwort.** ->
    ~ temp lw_before = lw_end
    ~ b29_drink_laumwort()
    {""}**Drank Laumwort (+{lw_end - lw_before} END). (END: {lw_end})**
    -> loop
+ { b29_oxydine_doses > 0 } [Drink Oxydine.] **Drink Oxydine.** ->
    ~ temp ox_before = lw_end
    ~ b29_drink_oxydine()
    {""}**Drank Oxydine (+{lw_end - ox_before} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Foe CS is
// ecs + b29_foe_term() (+ round-7 bonus at round 7, sect100).
// Round counting: round increments at loop top; b29_win_rounds
// records the exit round (abort records the last calculated
// round); round-1 losses record into b29_r1_eloss/b29_r1_lloss
// after the ignore/multiplier adjustments. Abort exits fire at
// loop top before that round is calculated (sects48/66/157/194/
// 265/324// prints). Round-7 foe END bonus applies once at round 7
// (sect100/50 print).
{ lw_dead == 1:
    ~ b29_win_rounds = 0
    ~ b29_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b29_kai_surge = 0
~ b29_win_rounds = 0
~ b29_r1_eloss = 0
~ b29_r1_lloss = 0
// Surge reset at entry (named-delta/combat_cs_mod/foe_cs_mod/
// ignore/suppress/mode setters deliberately NOT reset here --
// their sect-side setters run before this call).
{ b29_has_gm(KaiSurge) == 1:
    ~ b29_kai_surge = 1
}
// R1(B29): Karmo dose drunk pre-combat doubles END for this
// combat only (source combat-duration form; snapshot VAR
// survives b29_clear_combat_flags, restored at alive exits).
// R2(B29): win exits restore BEFORE the potion offer
// (dead-restore -> game_over, no offer); abort/evade
// exits restore only, never offer.
~ b29_karmo_snap = 0
{ b29_karmo_active == 1:
    ~ b29_karmo_snap = lw_end
    ~ lw_end = lw_end * 2
    {""}**Karmo doubles your ENDURANCE for this combat. (END: {lw_end})**
}
~ temp karmo_rest = 0
~ temp foe_end = eend + b29_foe_end_delta
{ foe_end <= 0:
    {""}**Kai-blast damage fells {name}! (Foe END: 0)**
    ~ foe_end = 0
    ~ b29_win_rounds = 0
    ~ b29_clear_combat_flags()
    ~ combat_result = "win"
    // R2(B29): Karmo restore BEFORE the potion offer -- a
    // dead-restore routes game_over immediately, no offer.
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    -> b29_offer_potions ->
    ->->
}
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp foe_cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss_now = 0
~ temp extra_loss = 0
~ temp r7done = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b29_abort_after_rounds > 0 and round > b29_abort_after_rounds:
    ~ b29_win_rounds = round - 1
    ~ b29_clear_combat_flags()
    ~ combat_result = "aborted"
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    ->->
}
{ round == 7 and b29_r7_foe_end > 0 and r7done == 0:
    ~ foe_end = foe_end + b29_r7_foe_end
    ~ r7done = 1
    {""}**Zashnor END +{b29_r7_foe_end} (round 7). (Foe END: {foe_end})**
}
~ cs_now = b29_effective_cs(immune_mb)
{ round == 1 and b29_first_round_mod != 0:
    ~ cs_now = cs_now + b29_first_round_mod
}
{ round >= 2 and b29_round2_mod != 0:
    ~ cs_now = cs_now + b29_round2_mod
}
~ foe_cs_now = ecs + b29_foe_term()
{ round == 7 and b29_r7_foe_cs != 0:
    ~ foe_cs_now = foe_cs_now + b29_r7_foe_cs
}
~ ratio = cs_now - foe_cs_now
~ kai_now = b29_kai_active(immune_mb)
~ psi_now = b29_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b29_ignore_eloss_rounds > 0 and round <= b29_ignore_eloss_rounds:
    ~ eloss = 0
}
{ b29_big_hit_bonus == 1 and eloss > 3 and eloss < 999:
    ~ eloss = eloss + 1
}
{ b29_has_kirusami == 1 and b29_foe_undead == 1 and eloss > 0 and eloss < 999:
    { b29_kirusami_enhanced == 1:
        ~ eloss = eloss * 3
    }
    { b29_kirusami_enhanced == 0:
        ~ eloss = eloss * 2
    }
}
{ b29_ignore_lloss_rounds > 0 and round <= b29_ignore_lloss_rounds:
    ~ lloss = 0
}
{ round == 1:
    ~ b29_r1_eloss = eloss
    ~ b29_r1_lloss = lloss
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ extra_loss = 0
{ round == 1 and lw_dead == 0:
    { b29_r1_extra_lloss > 0:
        ~ extra_loss = extra_loss + b29_r1_extra_lloss
    }
    { b29_has_kirusami == 1 and b29_suppress_terms == 0:
        { b29_kirusami_enhanced == 1:
            ~ extra_loss = extra_loss + 4
        }
        { b29_kirusami_enhanced == 0:
            ~ extra_loss = extra_loss + 3
        }
    }
    { extra_loss > 0:
        ~ lw_end = lw_end - extra_loss
        ~ check_death()
    }
}
{ b29_round_drain > 0 and lw_dead == 0:
    ~ lw_end = lw_end - b29_round_drain
    ~ check_death()
}
~ psi_loss = 0
~ kai_loss_now = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss_now = b29_surge_cost
    ~ lw_end = lw_end - kai_loss_now
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b29_has_gm(Deliverance) == 1 and b29_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b29_deliverance_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Deliverance +20 (END {lw_end}).**
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and extra_loss > 0:
    {""}**First-round loss -{extra_loss}.**
}
{ auto == 1 and b29_round_drain > 0:
    {""}**Drain -{b29_round_drain}.**
}
{ auto == 1 and kai_loss_now > 0:
    {""}**Kai-surge -{kai_loss_now}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{foe_cs_now} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**You fall! Foe -{eloss}.**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and extra_loss > 0:
    {""}**First-round loss -{extra_loss}.**
}
{ auto == 0 and b29_round_drain > 0:
    {""}**Drain -{b29_round_drain}.**
}
{ auto == 0 and kai_loss_now > 0:
    {""}**Kai-surge -{kai_loss_now}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b29_win_rounds = round
    ~ b29_clear_combat_flags()
    ~ combat_result = "win"
    // R2(B29): Karmo restore BEFORE the potion offer -- a
    // dead-restore routes game_over immediately, no offer.
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    -> b29_offer_potions ->
    ->->
}
{ lw_dead == 1:
    ~ b29_win_rounds = round
    ~ b29_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b29_win_rounds = round
    ~ b29_clear_combat_flags()
    ~ combat_result = "evaded"
    ~ karmo_rest = b29_karmo_restore()
    { karmo_rest == 1:
        -> game_over
    }
    ->->
+ [Press on] **Press on** ->
    -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
// P5 COMBAT END

// P3 WIZARD BEGIN
// ---------- P3(B29): creation wizard (generated by enrich_p3.py; do not hand-edit between the markers) ----------
// Retained prior Kai disciplines (discplnz: proficient in all basic Kai/Magnakai disciplines);
// the Curing tick reads RetCuring. Undo stacks serve the max quotas (GM 13 / GWM 9).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)
VAR b29_undo1 = ()
VAR b29_undo2 = ()
VAR b29_undo3 = ()
VAR b29_undo4 = ()
VAR b29_undo5 = ()
VAR b29_undo6 = ()
VAR b29_undo7 = ()
VAR b29_undo8 = ()
VAR b29_undo9 = ()
VAR b29_undo10 = ()
VAR b29_undo11 = ()
VAR b29_undo12 = ()
VAR b29_undo13 = ()
VAR b29_gwm_undo1 = ()
VAR b29_gwm_undo2 = ()
VAR b29_gwm_undo3 = ()
VAR b29_gwm_undo4 = ()
VAR b29_gwm_undo5 = ()
VAR b29_gwm_undo6 = ()
VAR b29_gwm_undo7 = ()
VAR b29_gwm_undo8 = ()
VAR b29_gwm_undo9 = ()
VAR b29_vet_pouch_raw = -1
VAR b29_wiz_completions = 0
VAR b29_disc_quota = 5
VAR b29_gwm_quota = 1
VAR b29_cs_min = 25
VAR b29_cs_max = 34
VAR b29_end_min = 30
VAR b29_end_max = 39
VAR b29_carried_gc = 0
VAR b29_fresh_gc = 0
VAR b29_kai_name = ""
VAR b29_curing_used = 0
VAR b29_imp_animal_mastery = 0
VAR b29_imp_assimilance = 0
VAR b29_imp_astrology = 0
VAR b29_imp_herbmastery = 0
VAR b29_imp_elementalism = 0
VAR b29_imp_bardsmanship = 0
VAR b29_imp_grand_weaponmastery = 0
VAR b29_imp_grand_pathsmanship = 0
VAR b29_imp_deliverance = 0
VAR b29_imp_telegnosis = 0
VAR b29_imp_grand_huntmastery = 0
VAR b29_imp_kai_surge = 0
VAR b29_imp_kai_screen = 0
VAR b29_imp_magi_magic = 0
VAR b29_imp_grand_nexus = 0
VAR b29_imp_kai_alchemy = 0

=== function b29_has_retained(d) ===
~ return retained ? d

=== function b29_gwm_with_kai_type() ===
// Interface for the P5 combat clone (Grand Weaponmastery held for
// the wielded Kai Weapon TYPE; Short Sword mastery counts for a
// Sword-type Kai Weapon). No P2 sect reader. Name guard kept as
// the form (B29 kai-weapon steal/lose/restore chart events x0 at
// P2; a retained TYPE must not grant the bonus while the name
// is empty).
{ b29_has_gm(GrandWeaponmastery) == 0:
    ~ return 0
}
{ b29_kai_weapon == "":
    ~ return 0
}
{ b29_kai_weapon_type == "Axe" and b29_gwm ? GWM_Axe:
    ~ return 1
}
{ b29_kai_weapon_type == "Sword" and b29_gwm ? GWM_Sword:
    ~ return 1
}
{ b29_kai_weapon_type == "Sword" and b29_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b29_kai_weapon_type == "Broadsword" and b29_gwm ? GWM_Broadsword:
    ~ return 1
}
~ return 0

=== function b29_curing_tick(fought) ===
// P3(B29): Curing restores 1 END per section passed through with no
// further combat, max 10 END per adventure (discplnz Curing entry).
// Wired by the enrich_p3 generic pass on every healing(0) knot.
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b29_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b29_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b29_curing_used = b29_curing_used + 1
~ return 1

=== function b29_reset_gear() ===
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ potion_active = 0
~ alether_active = 0
~ b29_kai_weapon = ""
~ b29_kai_weapon_type = ""
~ b29_has_bow = 0
~ b29_arrows = 0
~ b29_has_quiver = 0
~ b29_has_flute = 0
~ b29_has_rope = 0
~ b29_has_lantern = 0
~ b29_has_candles = 0
~ b29_has_manacles = 0
~ b29_has_whetstone = 0
~ b29_has_compass = 0
~ b29_has_mortar_pestle = 0
~ b29_has_chisel = 0
~ b29_has_hammer = 0
~ b29_has_telescope = 0
~ b29_has_crowbar = 0
~ b29_has_iron_pot = 0
~ b29_has_spyglass = 0
~ b29_has_blanket = 0
~ b29_laumspur_doses = 0
~ b29_laumwort_doses = 0
~ b29_oxydine_doses = 0
~ b29_alether_doses = 0
~ b29_malavan_doses = 0
~ b29_tazheng_doses = 0
~ b29_sabito_doses = 0
~ b29_karmo_doses = 0
~ b29_alether_berries = 0
~ b29_has_tracker_gem = 0
~ b29_has_samor_queen = 0
~ b29_has_wardstone = 0
~ b29_has_consulate_pass = 0
~ b29_has_eye = 0
~ b29_has_kenga_ring = 0
~ b29_has_kirusami = 0
~ b29_kirusami_enhanced = 0
~ b29_last_starve = 3
~ b29_lost_item = ""
~ b29_wager = 0
~ b29_ring_active = 0
~ b29_armoury_page = 0
~ b29_shop13_page = 0
~ b29_shop45_page = 0
~ b29_shop245_page = 0
~ b29_stock258_laumspur = 2
~ b29_stock336_laumspur = 3
~ b29_stock199_laumwort = 2
~ b29_stock199_laumspur = 3
~ b29_stock199_oxydine = 1
~ b29_stock199_alether = 1
~ b29_stock199_malavan = 1
~ b29_combat_cs_mod = 0
~ b29_kai_named_delta = 0
~ b29_foe_cs_mod = 0
~ b29_foe_end_delta = 0
~ b29_ignore_eloss_rounds = 0
~ b29_ignore_lloss_rounds = 0
~ b29_kai_weapon_loss = 0
~ b29_suppress_terms = 0
~ b29_psychic_mode = 0
~ b29_surge_bonus = 8
~ b29_surge_cost = 1
~ b29_psi_bonus = 4
~ b29_kai_surge = 0
~ b29_first_round_mod = 0
~ b29_round2_mod = 0
~ b29_r1_extra_lloss = 0
~ b29_round_drain = 0
~ b29_abort_after_rounds = 0
~ b29_foe_undead = 0
~ b29_big_hit_bonus = 0
~ b29_r7_foe_cs = 0
~ b29_r7_foe_end = 0
~ b29_alether_active = 0
~ b29_malavan_active = 0
~ b29_win_rounds = 0
~ b29_karmo_active = 0
~ b29_karmo_snap = 0
~ b29_r1_eloss = 0
~ b29_r1_lloss = 0
~ b29_deliverance_used = 0
~ return 1

=== function b29_wiz_reset() ===
~ disciplines = ()
~ grand_master = ()
~ b29_gwm = ()
~ retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)
~ veteran_mode = 0
~ lw_dead = 0
~ suppress_unarmed = 0
~ lw_cs = 25
~ lw_end_max = 30
~ lw_end = 30
~ combat_result = ""
~ potion_active = 0
~ double_eloss = 0
~ baknar_oil = 0
~ bone_rib_plus = 0
~ capped_foe_end = 0
~ alether_active = 0
~ just_ate = 0
~ last_rnt = 0
~ last_ratio = 0
~ last_save = 0
~ got_238_token = 0
~ cart_won = 0
~ got_327_papers = 0
~ kalkoth1_end = 0
~ kalkoth2_end = 0
~ kalkoth3_end = 0
~ kalkoth_was2 = 0
~ kalkoth_foe_end = 0
~ ws_weapon = Sword
~ creation_bonus = -1
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ undo6 = ()
~ undo7 = ()
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b29_undo1 = ()
~ b29_undo2 = ()
~ b29_undo3 = ()
~ b29_undo4 = ()
~ b29_undo5 = ()
~ b29_undo6 = ()
~ b29_undo7 = ()
~ b29_undo8 = ()
~ b29_undo9 = ()
~ b29_undo10 = ()
~ b29_undo11 = ()
~ b29_undo12 = ()
~ b29_undo13 = ()
~ b29_gwm_undo1 = ()
~ b29_gwm_undo2 = ()
~ b29_gwm_undo3 = ()
~ b29_gwm_undo4 = ()
~ b29_gwm_undo5 = ()
~ b29_gwm_undo6 = ()
~ b29_gwm_undo7 = ()
~ b29_gwm_undo8 = ()
~ b29_gwm_undo9 = ()
~ b29_vet_pouch_raw = -1
~ b29_wiz_completions = 0
~ b29_disc_quota = 5
~ b29_gwm_quota = 1
~ b29_cs_min = 25
~ b29_cs_max = 34
~ b29_end_min = 30
~ b29_end_max = 39
~ b29_carried_gc = 0
~ b29_fresh_gc = 0
~ gold = 0
~ b29_rank_level = 5
~ b29_curing_used = 0
~ b29_kai_name = ""
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b29_imp_animal_mastery = 0
~ b29_imp_assimilance = 0
~ b29_imp_astrology = 0
~ b29_imp_herbmastery = 0
~ b29_imp_elementalism = 0
~ b29_imp_bardsmanship = 0
~ b29_imp_grand_weaponmastery = 0
~ b29_imp_grand_pathsmanship = 0
~ b29_imp_deliverance = 0
~ b29_imp_telegnosis = 0
~ b29_imp_grand_huntmastery = 0
~ b29_imp_kai_surge = 0
~ b29_imp_kai_screen = 0
~ b29_imp_magi_magic = 0
~ b29_imp_grand_nexus = 0
~ b29_imp_kai_alchemy = 0
~ b29_reset_gear()
~ pack_cap = 10
~ return 1

=== function b29_sync_new_discs() ===
// Improved-discipline flags only (ruling D; imprvdsc tiers, cumulative):
// Superior tier on any veteran path, then Sentinel/Defender/Guardian
// tiers gated on rank, then the Sun Knight tier (Grand Nexus and
// Kai-alchemy flags; its Grand Weaponmastery, Grand Pathsmanship,
// Deliverance, Telegnosis, Astrology and Bardsmanship entries share
// the cumulative flags above), then the Sun Lord tier re-asserted
// below with no else branch, then the Sun Thane tier re-asserted
// below with no else branch (its 8 imprvdsc disciplines share
// cumulative flags; setting 1 at rank >= 12 never clears a
// lower-tier flag). The Grand Thane tier is then re-asserted below
// with no else branch (its 9 imprvdsc disciplines share cumulative
// flags). No sect/combat reader consumes them.
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b29_imp_animal_mastery = 1
- else:
    ~ b29_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b29_imp_assimilance = 1
- else:
    ~ b29_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b29_imp_astrology = 1
- else:
    ~ b29_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b29_imp_herbmastery = 1
- else:
    ~ b29_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b29_imp_elementalism = 1
- else:
    ~ b29_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b29_imp_bardsmanship = 1
- else:
    ~ b29_imp_bardsmanship = 0
}
{ b29_rank_level >= 7 and grand_master ? GrandWeaponmastery:
    ~ b29_imp_grand_weaponmastery = 1
- else:
    ~ b29_imp_grand_weaponmastery = 0
}
{ b29_rank_level >= 7 and grand_master ? GrandPathsmanship:
    ~ b29_imp_grand_pathsmanship = 1
- else:
    ~ b29_imp_grand_pathsmanship = 0
}
{ b29_rank_level >= 8 and grand_master ? Deliverance:
    ~ b29_imp_deliverance = 1
- else:
    ~ b29_imp_deliverance = 0
}
{ b29_rank_level >= 8 and grand_master ? Telegnosis:
    ~ b29_imp_telegnosis = 1
- else:
    ~ b29_imp_telegnosis = 0
}
{ b29_rank_level >= 9 and grand_master ? GrandHuntmastery:
    ~ b29_imp_grand_huntmastery = 1
- else:
    ~ b29_imp_grand_huntmastery = 0
}
{ b29_rank_level >= 9 and grand_master ? KaiSurge:
    ~ b29_imp_kai_surge = 1
- else:
    ~ b29_imp_kai_surge = 0
}
{ b29_rank_level >= 9 and grand_master ? KaiScreen:
    ~ b29_imp_kai_screen = 1
- else:
    ~ b29_imp_kai_screen = 0
}
{ b29_rank_level >= 9 and grand_master ? MagiMagic:
    ~ b29_imp_magi_magic = 1
- else:
    ~ b29_imp_magi_magic = 0
}
{ b29_rank_level >= 10 and grand_master ? GrandNexus:
    ~ b29_imp_grand_nexus = 1
- else:
    ~ b29_imp_grand_nexus = 0
}
{ b29_rank_level >= 10 and grand_master ? KaiAlchemy:
    ~ b29_imp_kai_alchemy = 1
- else:
    ~ b29_imp_kai_alchemy = 0
}
{ b29_rank_level >= 11 and grand_master ? GrandWeaponmastery:
    ~ b29_imp_grand_weaponmastery = 1
}
{ b29_rank_level >= 11 and grand_master ? Herbmastery:
    ~ b29_imp_herbmastery = 1
}
{ b29_rank_level >= 11 and grand_master ? Assimilance:
    ~ b29_imp_assimilance = 1
}
{ b29_rank_level >= 11 and grand_master ? GrandHuntmastery:
    ~ b29_imp_grand_huntmastery = 1
}
{ b29_rank_level >= 11 and grand_master ? KaiSurge:
    ~ b29_imp_kai_surge = 1
}
{ b29_rank_level >= 11 and grand_master ? Telegnosis:
    ~ b29_imp_telegnosis = 1
}
{ b29_rank_level >= 11 and grand_master ? MagiMagic:
    ~ b29_imp_magi_magic = 1
}
{ b29_rank_level >= 11 and grand_master ? Bardsmanship:
    ~ b29_imp_bardsmanship = 1
}
{ b29_rank_level >= 12 and grand_master ? Astrology:
    ~ b29_imp_astrology = 1
}
{ b29_rank_level >= 12 and grand_master ? AnimalMastery:
    ~ b29_imp_animal_mastery = 1
}
{ b29_rank_level >= 12 and grand_master ? GrandHuntmastery:
    ~ b29_imp_grand_huntmastery = 1
}
{ b29_rank_level >= 12 and grand_master ? Deliverance:
    ~ b29_imp_deliverance = 1
}
{ b29_rank_level >= 12 and grand_master ? Elementalism:
    ~ b29_imp_elementalism = 1
}
{ b29_rank_level >= 12 and grand_master ? GrandPathsmanship:
    ~ b29_imp_grand_pathsmanship = 1
}
{ b29_rank_level >= 12 and grand_master ? KaiScreen:
    ~ b29_imp_kai_screen = 1
}
{ b29_rank_level >= 12 and grand_master ? KaiAlchemy:
    ~ b29_imp_kai_alchemy = 1
}
{ b29_rank_level >= 13 and grand_master ? GrandWeaponmastery:
    ~ b29_imp_grand_weaponmastery = 1
}
{ b29_rank_level >= 13 and grand_master ? AnimalMastery:
    ~ b29_imp_animal_mastery = 1
}
{ b29_rank_level >= 13 and grand_master ? Assimilance:
    ~ b29_imp_assimilance = 1
}
{ b29_rank_level >= 13 and grand_master ? KaiSurge:
    ~ b29_imp_kai_surge = 1
}
{ b29_rank_level >= 13 and grand_master ? KaiScreen:
    ~ b29_imp_kai_screen = 1
}
{ b29_rank_level >= 13 and grand_master ? GrandNexus:
    ~ b29_imp_grand_nexus = 1
}
{ b29_rank_level >= 13 and grand_master ? Telegnosis:
    ~ b29_imp_telegnosis = 1
}
{ b29_rank_level >= 13 and grand_master ? MagiMagic:
    ~ b29_imp_magi_magic = 1
}
{ b29_rank_level >= 13 and grand_master ? KaiAlchemy:
    ~ b29_imp_kai_alchemy = 1
}
~ return 1

=== function b29_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b29_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b29_undo1 = d
}
{ n == 1:
    ~ b29_undo2 = d
}
{ n == 2:
    ~ b29_undo3 = d
}
{ n == 3:
    ~ b29_undo4 = d
}
{ n == 4:
    ~ b29_undo5 = d
}
{ n == 5:
    ~ b29_undo6 = d
}
{ n == 6:
    ~ b29_undo7 = d
}
{ n == 7:
    ~ b29_undo8 = d
}
{ n == 8:
    ~ b29_undo9 = d
}
{ n == 9:
    ~ b29_undo10 = d
}
{ n == 10:
    ~ b29_undo11 = d
}
{ n == 11:
    ~ b29_undo12 = d
}
{ n == 12:
    ~ b29_undo13 = d
}
{ n < 13:
    ~ grand_master += d
}
->->

=== b29_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 13:
    ~ grand_master -= b29_undo13
    ~ b29_undo13 = ()
}
{ n == 12:
    ~ grand_master -= b29_undo12
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 11:
    ~ grand_master -= b29_undo11
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 10:
    ~ grand_master -= b29_undo10
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 9:
    ~ grand_master -= b29_undo9
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 8:
    ~ grand_master -= b29_undo8
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 7:
    ~ grand_master -= b29_undo7
    ~ b29_undo7 = ()
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 6:
    ~ grand_master -= b29_undo6
    ~ b29_undo6 = ()
    ~ b29_undo7 = ()
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 5:
    ~ grand_master -= b29_undo5
    ~ b29_undo5 = ()
    ~ b29_undo6 = ()
    ~ b29_undo7 = ()
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 4:
    ~ grand_master -= b29_undo4
    ~ b29_undo4 = ()
    ~ b29_undo5 = ()
    ~ b29_undo6 = ()
    ~ b29_undo7 = ()
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 3:
    ~ grand_master -= b29_undo3
    ~ b29_undo3 = ()
    ~ b29_undo4 = ()
    ~ b29_undo5 = ()
    ~ b29_undo6 = ()
    ~ b29_undo7 = ()
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 2:
    ~ grand_master -= b29_undo2
    ~ b29_undo2 = ()
    ~ b29_undo3 = ()
    ~ b29_undo4 = ()
    ~ b29_undo5 = ()
    ~ b29_undo6 = ()
    ~ b29_undo7 = ()
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
{ n == 1:
    ~ grand_master -= b29_undo1
    ~ b29_undo1 = ()
    ~ b29_undo2 = ()
    ~ b29_undo3 = ()
    ~ b29_undo4 = ()
    ~ b29_undo5 = ()
    ~ b29_undo6 = ()
    ~ b29_undo7 = ()
    ~ b29_undo8 = ()
    ~ b29_undo9 = ()
    ~ b29_undo10 = ()
    ~ b29_undo11 = ()
    ~ b29_undo12 = ()
    ~ b29_undo13 = ()
}
->->

=== function b29_gwm_can_undo(quota) ===
{ LIST_COUNT(b29_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b29_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b29_gwm_learn(w) ===
~ temp n = LIST_COUNT(b29_gwm)
{ n == 0:
    ~ b29_gwm_undo1 = w
}
{ n == 1:
    ~ b29_gwm_undo2 = w
}
{ n == 2:
    ~ b29_gwm_undo3 = w
}
{ n == 3:
    ~ b29_gwm_undo4 = w
}
{ n == 4:
    ~ b29_gwm_undo5 = w
}
{ n == 5:
    ~ b29_gwm_undo6 = w
}
{ n == 6:
    ~ b29_gwm_undo7 = w
}
{ n == 7:
    ~ b29_gwm_undo8 = w
}
{ n == 8:
    ~ b29_gwm_undo9 = w
}
{ n < 9:
    ~ b29_gwm += w
}
->->

=== b29_gwm_undo ===
~ temp n = LIST_COUNT(b29_gwm)
{ n == 9:
    ~ b29_gwm -= b29_gwm_undo9
    ~ b29_gwm_undo9 = ()
}
{ n == 8:
    ~ b29_gwm -= b29_gwm_undo8
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ n == 7:
    ~ b29_gwm -= b29_gwm_undo7
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ n == 6:
    ~ b29_gwm -= b29_gwm_undo6
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ n == 5:
    ~ b29_gwm -= b29_gwm_undo5
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ n == 4:
    ~ b29_gwm -= b29_gwm_undo4
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ n == 3:
    ~ b29_gwm -= b29_gwm_undo3
    ~ b29_gwm_undo3 = ()
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ n == 2:
    ~ b29_gwm -= b29_gwm_undo2
    ~ b29_gwm_undo2 = ()
    ~ b29_gwm_undo3 = ()
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ n == 1:
    ~ b29_gwm -= b29_gwm_undo1
    ~ b29_gwm_undo1 = ()
    ~ b29_gwm_undo2 = ()
    ~ b29_gwm_undo3 = ()
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
->->

=== function b29_wiz_weapons_total() ===
// P2 b29_weapons_total owns the cap truth (LIST + Bow + Kirusami).
~ return b29_weapons_total()

=== function b29_can_take_bow() ===
{ b29_has_bow == 1:
    ~ return 0
}
{ b29_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// Creation dispatcher: pack cap 10 set here and again in b29_wiz_reset.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero, or Veteran hero from completed Books 21-28?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran: manual reconstruction of a completer of Books 21-28 (no
// cross-book save import): completions 1-8 set disc quota 5+c, GWM
// quota 1+c, CS stepper 25-34 folded +1/completion, END stepper
// 30-39 folded +2/completion, rank_level 5+c (Superior/Sentinel/
// Defender/Guardian/Sun Knight/Sun Lord/Sun Thane/Grand Thane). Carried Gold Crowns stepper 0-50
// plus one fresh pouch roll RNT+20 capped 50, carried Kai Weapon
// picker, Weapons <=2 + Bow/Quiver, Pack Rope/Flute/1 Laumspur dose/
// Meals stepper. NO kit repick, NO pocket-Specials pages (B29 P2
// declared no carryover specials beyond Quiver/Kai Weapon/kit toggles; none invented).
=== veteran_character ===
~ b29_wiz_reset()
~ veteran_mode = 1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_completions
- (vet_completions)
{""}**Veteran: how many previous New Order adventures (Books 21-28) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines). Five completions: Sun Knight rank (10 Disciplines). Six completions: Sun Lord rank (11 Disciplines). Seven completions: Sun Thane rank (12 Disciplines). Eight completions: Grand Thane rank (13 Disciplines).**
+ { page == 0 } [Completed 1 previous adventure] **Completed 1 previous adventure** ->
    ~ b29_wiz_completions = 1
    ~ b29_disc_quota = 6
    ~ b29_gwm_quota = 2
    ~ b29_cs_min = 26
    ~ b29_cs_max = 35
    ~ b29_end_min = 32
    ~ b29_end_max = 41
    ~ b29_rank_level = 6
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 0 } [Completed 2 previous adventures] **Completed 2 previous adventures** ->
    ~ b29_wiz_completions = 2
    ~ b29_disc_quota = 7
    ~ b29_gwm_quota = 3
    ~ b29_cs_min = 27
    ~ b29_cs_max = 36
    ~ b29_end_min = 34
    ~ b29_end_max = 43
    ~ b29_rank_level = 7
    ~ lw_cs = 27
    ~ lw_end_max = 34
    ~ lw_end = 34
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 0 } [Completed 3 previous adventures] **Completed 3 previous adventures** ->
    ~ b29_wiz_completions = 3
    ~ b29_disc_quota = 8
    ~ b29_gwm_quota = 4
    ~ b29_cs_min = 28
    ~ b29_cs_max = 37
    ~ b29_end_min = 36
    ~ b29_end_max = 45
    ~ b29_rank_level = 8
    ~ lw_cs = 28
    ~ lw_end_max = 36
    ~ lw_end = 36
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 0 } [Completed 4 previous adventures] **Completed 4 previous adventures** ->
    ~ b29_wiz_completions = 4
    ~ b29_disc_quota = 9
    ~ b29_gwm_quota = 5
    ~ b29_cs_min = 29
    ~ b29_cs_max = 38
    ~ b29_end_min = 38
    ~ b29_end_max = 47
    ~ b29_rank_level = 9
    ~ lw_cs = 29
    ~ lw_end_max = 38
    ~ lw_end = 38
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 0 } [Completed 5 previous adventures] **Completed 5 previous adventures** ->
    ~ b29_wiz_completions = 5
    ~ b29_disc_quota = 10
    ~ b29_gwm_quota = 6
    ~ b29_cs_min = 30
    ~ b29_cs_max = 39
    ~ b29_end_min = 40
    ~ b29_end_max = 49
    ~ b29_rank_level = 10
    ~ lw_cs = 30
    ~ lw_end_max = 40
    ~ lw_end = 40
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 0 } [More completions...] **More completions...** ->
    ~ page = 1
    -> vet_completions
+ { page == 1 } [Completed 6 previous adventures] **Completed 6 previous adventures** ->
    ~ b29_wiz_completions = 6
    ~ b29_disc_quota = 11
    ~ b29_gwm_quota = 7
    ~ b29_cs_min = 31
    ~ b29_cs_max = 40
    ~ b29_end_min = 42
    ~ b29_end_max = 51
    ~ b29_rank_level = 11
    ~ lw_cs = 31
    ~ lw_end_max = 42
    ~ lw_end = 42
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 1 } [Completed 7 previous adventures] **Completed 7 previous adventures** ->
    ~ b29_wiz_completions = 7
    ~ b29_disc_quota = 12
    ~ b29_gwm_quota = 8
    ~ b29_cs_min = 32
    ~ b29_cs_max = 41
    ~ b29_end_min = 44
    ~ b29_end_max = 53
    ~ b29_rank_level = 12
    ~ lw_cs = 32
    ~ lw_end_max = 44
    ~ lw_end = 44
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 1 } [Completed all 8 previous adventures] **Completed all 8 previous adventures** ->
    ~ b29_wiz_completions = 8
    ~ b29_disc_quota = 13
    ~ b29_gwm_quota = 9
    ~ b29_cs_min = 33
    ~ b29_cs_max = 42
    ~ b29_end_min = 46
    ~ b29_end_max = 55
    ~ b29_rank_level = 13
    ~ lw_cs = 33
    ~ lw_end_max = 46
    ~ lw_end = 46
    { LIST_COUNT(grand_master) > b29_disc_quota:
        ~ grand_master = ()
        ~ b29_undo1 = ()
        ~ b29_undo2 = ()
        ~ b29_undo3 = ()
        ~ b29_undo4 = ()
        ~ b29_undo5 = ()
        ~ b29_undo6 = ()
        ~ b29_undo7 = ()
        ~ b29_undo8 = ()
        ~ b29_undo9 = ()
        ~ b29_undo10 = ()
        ~ b29_undo11 = ()
        ~ b29_undo12 = ()
        ~ b29_undo13 = ()
    }
    { LIST_COUNT(b29_gwm) > b29_gwm_quota:
        ~ b29_gwm = ()
        ~ b29_gwm_undo1 = ()
        ~ b29_gwm_undo2 = ()
        ~ b29_gwm_undo3 = ()
        ~ b29_gwm_undo4 = ()
        ~ b29_gwm_undo5 = ()
        ~ b29_gwm_undo6 = ()
        ~ b29_gwm_undo7 = ()
        ~ b29_gwm_undo8 = ()
        ~ b29_gwm_undo9 = ()
    }
    ~ b29_sync_new_discs()
    ~ page = 0
    -> vet_cs
+ { page == 1 } [Back to first completions.] **Back to first completions.** ->
    ~ page = 0
    -> vet_completions
+ [Back to path] **Back to path** -> choose_path
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} ({b29_cs_min}-{b29_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < b29_cs_min:
        ~ lw_cs = b29_cs_min
    }
    { lw_cs > b29_cs_max:
        ~ lw_cs = b29_cs_max
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < b29_cs_min:
        ~ lw_cs = b29_cs_min
    }
    { lw_cs > b29_cs_max:
        ~ lw_cs = b29_cs_max
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < b29_cs_min:
        ~ lw_cs = b29_cs_min
    }
    { lw_cs > b29_cs_max:
        ~ lw_cs = b29_cs_max
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < b29_cs_min:
        ~ lw_cs = b29_cs_min
    }
    { lw_cs > b29_cs_max:
        ~ lw_cs = b29_cs_max
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to completions] **Back to completions** ->
    ~ page = 0
    -> vet_completions
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} ({b29_end_min}-{b29_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < b29_end_min:
        ~ lw_end_max = b29_end_min
    }
    { lw_end_max > b29_end_max:
        ~ lw_end_max = b29_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < b29_end_min:
        ~ lw_end_max = b29_end_min
    }
    { lw_end_max > b29_end_max:
        ~ lw_end_max = b29_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < b29_end_min:
        ~ lw_end_max = b29_end_min
    }
    { lw_end_max > b29_end_max:
        ~ lw_end_max = b29_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < b29_end_min:
        ~ lw_end_max = b29_end_min
    }
    { lw_end_max > b29_end_max:
        ~ lw_end_max = b29_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold Crowns {b29_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**
+ [Gold -5] **Gold -5** ->
    ~ b29_carried_gc = b29_carried_gc - 5
    { b29_carried_gc < 0:
        ~ b29_carried_gc = 0
    }
    { b29_carried_gc > 50:
        ~ b29_carried_gc = 50
    }
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ b29_carried_gc = b29_carried_gc - 1
    { b29_carried_gc < 0:
        ~ b29_carried_gc = 0
    }
    { b29_carried_gc > 50:
        ~ b29_carried_gc = 50
    }
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ b29_carried_gc = b29_carried_gc + 1
    { b29_carried_gc < 0:
        ~ b29_carried_gc = 0
    }
    { b29_carried_gc > 50:
        ~ b29_carried_gc = 50
    }
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ b29_carried_gc = b29_carried_gc + 5
    { b29_carried_gc < 0:
        ~ b29_carried_gc = 0
    }
    { b29_carried_gc > 50:
        ~ b29_carried_gc = 50
    }
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
{ b29_fresh_gc == 0:
    ~ b29_fresh_gc = roll_rnt() + 20
}
~ gold = 0
~ temp total_gc_vet = b29_carried_gc + b29_fresh_gc
{ total_gc_vet > 50:
    ~ total_gc_vet = 50
}
~ temp gold_gain_vet = b29_gain_gold(total_gc_vet)
{ (b29_carried_gc + b29_fresh_gc) != b29_vet_pouch_raw:
    ~ b29_vet_pouch_raw = b29_carried_gc + b29_fresh_gc
    {""}**Pouch +{gold_gain_vet} Gold Crowns (carried {b29_carried_gc} Gold Crowns + fresh roll {b29_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**
}
-> vet_disc
- (vet_disc)
~ b29_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b29_has_gm(GrandWeaponmastery) == 0:
    ~ b29_gwm = ()
    ~ b29_gwm_undo1 = ()
    ~ b29_gwm_undo2 = ()
    ~ b29_gwm_undo3 = ()
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= b29_disc_quota:
    -> vet_disc_review
}
{""}**Veteran: choose {b29_disc_quota} Grand Master Disciplines (5 carried + {b29_wiz_completions} new, one per completed adventure). ({b29_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
{ b29_rank_level >= 13:
{""}**Rank Kai Grand Master Grand Thane.**
}
{ b29_rank_level >= 12:
{""}**Rank Kai Grand Master Sun Thane.**
}
{ b29_rank_level == 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b29_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b29_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b29_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b29_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b29_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ { page == 0 and not b29_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b29_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b29_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b29_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b29_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b29_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b29_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b29_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b29_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b29_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b29_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b29_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b29_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b29_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b29_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b29_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b29_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b29_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b29_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b29_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b29_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b29_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b29_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b29_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b29_has_gm(Astrology) } [Astrology] **Astrology** -> b29_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b29_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b29_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b29_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b29_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b29_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b29_learn_gm(Bardsmanship) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { page == 1 } [More disciplines...] **More disciplines...** ->
    ~ page = 2
    -> vet_disc
+ { page == 2 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { page == 2 } [More disciplines...] **More disciplines...** ->
    ~ page = 3
    -> vet_disc
+ { page == 3 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b29_gm_can_undo(b29_disc_quota) == 1 } [Undo last] **Undo last** -> b29_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b29_sync_new_discs()
{ b29_rank_level >= 13:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Grand Thane.**
}
{ b29_rank_level >= 12:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Thane.**
}
{ b29_rank_level == 11:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Lord.**
}
{ b29_rank_level == 10:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Knight.**
}
{ b29_rank_level == 9:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**
}
{ b29_rank_level == 8:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**
}
{ b29_rank_level == 7:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**
}
{ b29_rank_level <= 6:
{""}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**
}
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b29_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b29_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b29_gwm = ()
    ~ b29_gwm_undo1 = ()
    ~ b29_gwm_undo2 = ()
    ~ b29_gwm_undo3 = ()
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b29_gwm) >= b29_gwm_quota:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose {b29_gwm_quota} weapons (1 Senior mastery + {b29_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b29_gwm_quota - LIST_COUNT(b29_gwm)} left.) Picked: {b29_gwm}.**
+ { wm_page == 0 and not (b29_gwm ? GWM_Axe) } [Axe] **Axe** -> b29_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_Sword) } [Sword] **Sword** -> b29_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b29_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b29_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_Mace) } [Mace] **Mace** -> b29_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b29_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Spear) } [Spear] **Spear** -> b29_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b29_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b29_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b29_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b29_gwm_can_undo(b29_gwm_quota) == 1 } [Undo last] **Undo last** -> b29_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery {b29_gwm_quota}: {b29_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b29_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b29_kai_weapon = "Spawnsmite"
    ~ b29_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b29_kai_weapon = "Alema"
    ~ b29_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b29_kai_weapon = "Magnara"
    ~ b29_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b29_kai_weapon = "Sunstrike"
    ~ b29_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b29_kai_weapon = "Kaistar"
    ~ b29_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b29_kai_weapon = "Valiance"
    ~ b29_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b29_kai_weapon = "Ulnarias"
    ~ b29_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b29_kai_weapon = "Raumas"
    ~ b29_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b29_kai_weapon = "Illuminatus"
    ~ b29_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b29_kai_weapon = "Firefall"
    ~ b29_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b29_kai_weapon_type} {b29_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b29_kai_weapon = ""
    ~ b29_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b29_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b29_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b29_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b29_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b29_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b29_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b29_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b29_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b29_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b29_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
    ~ add_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 0 } [More weapons...] **More weapons...** ->
    ~ w_page = 1
    -> vet_weapons
+ { w_page == 1 } [First weapons...] **First weapons...** ->
    ~ w_page = 0
    -> vet_weapons
+ [Done] **Done** -> vet_bow
+ [Back] **Back** -> vet_kai_review
- (vet_bow)
~ temp wiz_weap_bow = b29_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b29_has_bow == 1 or b29_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b29_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b29_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b29_has_quiver = 1
    ~ b29_arrows = 6
    -> vet_pack_rope
+ [No Quiver] **No Quiver** ->
    ~ b29_has_quiver = 0
    ~ b29_arrows = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_bow
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b29_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b29_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b29_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_quiver
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b29_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b29_has_flute = 1
    -> vet_pack_laumspur
+ [No Flute] **No Flute** ->
    ~ b29_has_flute = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion doses? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (b29_laumspur_doses > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    ~ b29_laumspur_doses = 1
    -> vet_meals
+ [No Laumspur] **No Laumspur** ->
    ~ b29_laumspur_doses = 0
    -> vet_meals
+ [Back] **Back** -> vet_pack_flute
- (vet_meals)
{ pack_used() > pack_cap:
    ~ meals = meals - (pack_used() - pack_cap)
}
{ meals < 0:
    ~ meals = 0
}
~ temp pack_now_vet = pack_used()
~ temp max_meals_vet = pack_cap - (pack_now_vet - meals)
{""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/10).**
+ [Meals -5] **Meals -5** ->
    ~ meals = meals - 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Meals -1] **Meals -1** ->
    ~ meals = meals - 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Meals +1] **Meals +1** ->
    ~ meals = meals + 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Meals +5] **Meals +5** ->
    ~ meals = meals + 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Keep Meals] **Keep Meals** -> vet_review
+ [Back] **Back** -> vet_pack_laumspur
- (vet_review)
~ b29_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and b29_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b29_has_bow == 1 and b29_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b29_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b29_has_bow}. Arrows {b29_arrows}. Kai Weapon {b29_kai_weapon_type} {b29_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b29_special_count()} incl. toggles). Flute {b29_has_flute}.**
{ b29_rank_level >= 13:
{""}**Rank Kai Grand Master Grand Thane.**
}
{ b29_rank_level >= 12:
{""}**Rank Kai Grand Master Sun Thane.**
}
{ b29_rank_level == 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b29_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b29_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b29_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b29_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b29_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b29_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b29_special_count()} incl. toggles), Weapons {weapons}, Bow {b29_has_bow}, Arrows {b29_arrows}. Laumspur potion doses {b29_laumspur_doses}. Flute {b29_has_flute}. Kai Weapon {b29_kai_weapon_type} {b29_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**
{""}**Improved disciplines recorded (flags only, no mechanical effects): Animal Mastery {b29_imp_animal_mastery}, Assimilance {b29_imp_assimilance}, Astrology {b29_imp_astrology}, Herbmastery {b29_imp_herbmastery}, Elementalism {b29_imp_elementalism}, Bardsmanship {b29_imp_bardsmanship}, Grand Weaponmastery {b29_imp_grand_weaponmastery}, Grand Pathsmanship {b29_imp_grand_pathsmanship}, Deliverance {b29_imp_deliverance}, Telegnosis {b29_imp_telegnosis}, Grand Huntmastery {b29_imp_grand_huntmastery}, Kai Surge {b29_imp_kai_surge}, Kai Screen {b29_imp_kai_screen}, Magi Magic {b29_imp_magi_magic}, Grand Nexus {b29_imp_grand_nexus}, Kai Alchemy {b29_imp_kai_alchemy}.**
{ b29_rank_level >= 13:
{""}**Rank Kai Grand Master Grand Thane.**
}
{ b29_rank_level >= 12:
{""}**Rank Kai Grand Master Sun Thane.**
}
{ b29_rank_level == 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b29_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b29_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b29_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b29_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b29_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
->->

// Senior creation in print order (gamerulz stats -> discplnz 5-of-16 ->
// GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo slots above the New
// quotas serve the Veteran quotas. Pouch credited via b29_gain_gold
// from gold = 0 (entry + reroll assign-over).
=== new_character_new ===
~ b29_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = 0
~ b29_gain_gold(roll_rnt() + 20)
~ temp page = 0
~ temp wm_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
~ temp kai_page = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns (maximum 50). Rank Kai Grand Master Senior.**
+ [Back to path] **Back to path** -> choose_path
+ [Keep stats] **Keep stats** -> name_stage
+ [Reroll stats] **Reroll stats** ->
    ~ lw_cs = roll_rnt() + 25
    ~ lw_end_max = roll_rnt() + 30
    ~ lw_end = lw_end_max
    ~ gold = 0
    ~ b29_gain_gold(roll_rnt() + 20)
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ { b29_kai_name != "" } [Keep this name] **Keep this name** -> pick
+ [Back to stats] **Back to stats** -> stats_stage
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b29_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b29_kai_name = ""
{ kai_name_pre == 0:
    ~ b29_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b29_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b29_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b29_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b29_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b29_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b29_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b29_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b29_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b29_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b29_kai_name = b29_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b29_kai_name = b29_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b29_kai_name = b29_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b29_kai_name = b29_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b29_kai_name = b29_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b29_kai_name = b29_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b29_kai_name = b29_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b29_kai_name = b29_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b29_kai_name = b29_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b29_kai_name = b29_kai_name + "Shield"
}
{""}**Your Kai name is {b29_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b29_kai_name = "your own Kai name"
    -> pick
+ [Back to name choices] **Back to name choices** -> name_stage
- (pick)
~ b29_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b29_has_gm(GrandWeaponmastery) == 0:
    ~ b29_gwm = ()
    ~ b29_gwm_undo1 = ()
    ~ b29_gwm_undo2 = ()
    ~ b29_gwm_undo3 = ()
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b29_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b29_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b29_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b29_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b29_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b29_learn_gm(Deliverance) -> pick
+ { page == 0 and not b29_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b29_learn_gm(Assimilance) -> pick
+ { page == 1 and not b29_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b29_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b29_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b29_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b29_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b29_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b29_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b29_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b29_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b29_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b29_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b29_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b29_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b29_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b29_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b29_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b29_has_gm(Astrology) } [Astrology] **Astrology** -> b29_learn_gm(Astrology) -> pick
+ { page == 3 and not b29_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b29_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b29_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b29_learn_gm(Elementalism) -> pick
+ { page == 3 and not b29_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b29_learn_gm(Bardsmanship) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { page == 1 } [More disciplines...] **More disciplines...** ->
    ~ page = 2
    -> pick
+ { page == 2 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { page == 2 } [More disciplines...] **More disciplines...** ->
    ~ page = 3
    -> pick
+ { page == 3 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b29_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b29_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b29_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b29_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b29_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b29_gwm = ()
    ~ b29_gwm_undo1 = ()
    ~ b29_gwm_undo2 = ()
    ~ b29_gwm_undo3 = ()
    ~ b29_gwm_undo4 = ()
    ~ b29_gwm_undo5 = ()
    ~ b29_gwm_undo6 = ()
    ~ b29_gwm_undo7 = ()
    ~ b29_gwm_undo8 = ()
    ~ b29_gwm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b29_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b29_gwm)} left.) Picked: {b29_gwm}.**
+ { wm_page == 0 and not (b29_gwm ? GWM_Axe) } [Axe] **Axe** -> b29_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_Sword) } [Sword] **Sword** -> b29_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b29_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b29_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b29_gwm ? GWM_Mace) } [Mace] **Mace** -> b29_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b29_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Spear) } [Spear] **Spear** -> b29_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b29_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b29_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b29_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b29_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b29_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b29_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b29_reset_gear()
~ b29_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b29_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b29_has_bow}. Arrows {b29_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Broadsword) and b29_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b29_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b29_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b29_has_quiver = 1
    ~ b29_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b29_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b29_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b29_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b29_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b29_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b29_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b29_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b29_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b29_laumspur_doses == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ b29_laumspur_doses = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 } [More gear...] **More gear...** ->
    ~ kit_page = 1
    -> armoury_pick
+ { kit_page == 0 } [Back to disciplines (kit picks reset).] **Back to disciplines (kit picks reset).** -> review
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Back to disciplines (kit picks reset).] **Back to disciplines (kit picks reset).** -> review
- (kai_pick)
{""}**Kai Weapon: choose your own Kai Weapon, or generate one at random (pick from the Random Number Table). Each Kai Weapon adds +5 to your COMBAT SKILL when wielded and counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b29_kai_weapon = "Spawnsmite"
    ~ b29_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b29_kai_weapon = "Alema"
    ~ b29_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b29_kai_weapon = "Magnara"
    ~ b29_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b29_kai_weapon = "Sunstrike"
    ~ b29_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b29_kai_weapon = "Kaistar"
    ~ b29_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b29_kai_weapon = "Valiance"
    ~ b29_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b29_kai_weapon = "Ulnarias"
    ~ b29_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b29_kai_weapon = "Raumas"
    ~ b29_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b29_kai_weapon = "Illuminatus"
    ~ b29_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b29_kai_weapon = "Firefall"
    ~ b29_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> kai_pick
+ [Back to disciplines (kit picks reset).] **Back to disciplines (kit picks reset).** -> review
+ [Generate at random] **Generate at random** -> kai_gen
- (kai_review)
{""}**Kai Weapon: {b29_kai_weapon_type} {b29_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b29_kai_weapon = ""
    ~ b29_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b29_kai_weapon = ""
~ b29_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b29_kai_weapon = "Spawnsmite"
    ~ b29_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b29_kai_weapon = "Alema"
    ~ b29_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b29_kai_weapon = "Magnara"
    ~ b29_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b29_kai_weapon = "Sunstrike"
    ~ b29_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b29_kai_weapon = "Kaistar"
    ~ b29_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b29_kai_weapon = "Valiance"
    ~ b29_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b29_kai_weapon = "Ulnarias"
    ~ b29_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b29_kai_weapon = "Raumas"
    ~ b29_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b29_kai_weapon = "Illuminatus"
    ~ b29_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b29_kai_weapon = "Firefall"
    ~ b29_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b29_kai_weapon_type} {b29_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and b29_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b29_has_bow == 1 and b29_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b29_special_count()} incl. toggles), Weapons {weapons}, Bow {b29_has_bow}, Arrows {b29_arrows}, Flute {b29_has_flute}, Kai Weapon {b29_kai_weapon_type} {b29_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b29_gwm}. Kai name {b29_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
// P3 WIZARD END
