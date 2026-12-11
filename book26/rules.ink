// === Book 26 rules.ink — P2 mechanics + R1 review fixes (see decisions.log p2-*/r1-*) ===
// B26 P2 re-derived from The Fall of Blood Mountain source Dec 11
// (levels/discplnz/imprvdsc/equipmnt/gamerulz + sect maintexts):
// rank contract b26_rank_level (Senior5/Superior6/Sentinel7/
// Defender8/Guardian9/SunKnight10; P3 wizard sets 5-10 per Books
// 21-25 completions per ruling A, veteran ladder; P2 gates read the
// helpers only, printed "or higher" = >= and named-rank-alone =
// == per ruling D), Grand Master discipline toggles via
// b26_has_gm over the grand_master LIST (P3 wizard-synced; no
// per-discipline mirror VARs at B26 -- single source of truth),
// improved-discipline flags-only per ruling D (b26_imp_* VARs,
// wizard-synced at P3 per imprvdsc tiers, no sect/combat readers
// at P2), single Gold-Crown pouch cap 50 on the shared `gold` VAR
// (ruling B: NO shops anywhere and zero sect gold amounts in B26
// maintext; helpers b26_gain_gold/b26_pay_gold clamp 0..50 and
// return ACTUAL deltas, P3 pouch interface, 0 sect callers at P2),
// meal helper b26_require_meal (Grand Huntmastery-exempt forced
// meals sects37/290/315/332 -- B26 census: no no-exemption forced
// meal exists, so no _forced variant is declared), B26 item
// toggles wired into pack_used / b26_special_count / lose pools
// (Backpack: Tinderbox, Jug of Vinegar, Phosphor Bomb, Copper
// Key, Rope, Flute, Bottle of Bor Brew, Drodarin Bag of Holding;
// Special: Sun-crystal counted sect1, Bronze Disc, Korlinium
// Vest worn +2 CS, Sunderer, Andarin Warhammer, Andarin
// Bloodstone, Quiver), Laumspur potion doses (b26_laumspur_potions,
// +4 END per dose after combat per equipmnt/sect73 -- NOT the
// toolkit Herbs +3 form, which B26 does not use) and Ashexa doses
// (b26_ashexa_doses; +5 with an equal Laumspur potion dose, or
// alone on the Grand Defender+ route sect77 -- see drink helpers).
// NO asterisk/confiscation anywhere in B26 source (no lifecycle
// coded). Bow firing gates/spends coded at P4 (enrich_p4); Kai Weapon named
// triggers (Magnara/Raumas) and combat specials coded at P5; the
// P0 combat() placeholder was replaced by the real P5 combat
// clone below (new_character wizard is P3-owned; wizard sets
// grand_master, b26_gwm, b26_kai_weapon(+type),
// b26_has_bow/b26_arrows/b26_has_quiver, b26_has_flute/rope kit
// toggles, laumspur potion dose, pouch; creation kit per
// equipmnt: Broadsword/Sword/Quiver+6 Arrows/Flute/Dagger/Axe/
// Bow/2 Meals/Rope/Laumspur potion, pick 5 max 2 Weapons).
//
// Grand Master discipline pool (discplnz: 12 prior pool +
// Astrology/Herbmastery/Elementalism/Bardsmanship; P3 wizard
// writes grand_master -- all P2 gates read b26_has_gm directly).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship
VAR grand_master = ()

=== function b26_has_gm(d) ===
~ return grand_master ? d

// Rank level VAR (levels.htm order: Senior 5 discs / Superior 6 /
// Sentinel 7 / Defender 8 / Guardian 9 / Sun Knight 10; P3 wizard
// sets the VAR per Books21-25 completions (New Senior 5 through
// Sun Knight 10; ruling A). P2 gates read these helpers with
// printed semantics per ruling D: "or higher" prints read >=;
// named-rank-alone prints (every B26 Sun Knight gate) read ==.
VAR b26_rank_level = 5

=== function b26_is_superior() ===
// Superior-or-higher helper (rank level >= 6). Readers: sect69/182
// Elementalism legs, sect277 Assimilance leg ("Grand Master
// Superior or higher" prints).
{ b26_rank_level >= 6:
    ~ return 1
}
~ return 0

=== function b26_is_sentinel() ===
// Sentinel-or-higher helper (rank level >= 7; P2 readers: sects184/
// 268 RNT mods add +1 per rank above Grand Sentinel, coded inline
// on b26_rank_level there).
{ b26_rank_level >= 7:
    ~ return 1
}
~ return 0

=== function b26_is_defender() ===
// Defender-or-higher helper (rank level >= 8). Readers: sect206
// pure-rank leg, sect68/319 Deliverance legs, sect83
// Elementalism leg ("Kai Grand Defender or higher" prints).
{ b26_rank_level >= 8:
    ~ return 1
}
~ return 0

=== function b26_is_guardian() ===
// Guardian-or-higher helper (rank level >= 9). Readers: sect153/
// 250/83 Assimilance legs, sect267 Kai-screen leg, sect289
// Kai-surge leg, compound Bow legs ("Grand Guardian or higher").
{ b26_rank_level >= 9:
    ~ return 1
}
~ return 0

=== function b26_is_sun_knight() ===
// Sun Knight helper (rank level == 10 exactly; ruling D named-
// alone prints at sects11/103/118/134/170/194/221/258 carry no
// "or higher", and 10 is the maximum attainable rank at B26
// start, so == and >= coincide on reachable states).
{ b26_rank_level == 10:
    ~ return 1
}
~ return 0

// ---------- P2: Grand Weaponmastery weapon types (P3 wizard sets) ----------
LIST B26GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b26_gwm = ()

=== function b26_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (sects164/259 RNT +5 mods
// print "Grand Weaponmastery with a Bow"; B25 R1 ruling: GWM-with-
// Bow proficiency, not mere GWM-any-weapon).
{ b26_has_gm(GrandWeaponmastery) == 1 and b26_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

=== function b26_gwm_with_kai_type() ===
// P2(B26): Grand Weaponmastery held for the wielded Kai Weapon
// TYPE (sect192 RNT +3 mod: "Grand Weaponmastery with the type of
// Kai Weapon you are using"). Mirrors the Kai Weapon terms of the
// B25 helper (Short Sword mastery counts for a Sword-type Kai
// Weapon). B26 has no asterisk state, so no lost-weapon guard.
{ b26_has_gm(GrandWeaponmastery) == 0:
    ~ return 0
}
{ b26_kai_weapon_type == "Axe" and b26_gwm ? GWM_Axe:
    ~ return 1
}
{ b26_kai_weapon_type == "Sword" and b26_gwm ? GWM_Sword:
    ~ return 1
}
{ b26_kai_weapon_type == "Sword" and b26_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b26_kai_weapon_type == "Broadsword" and b26_gwm ? GWM_Broadsword:
    ~ return 1
}
~ return 0

// ---------- P2(B26): state VARs (wizard-set at P3 where noted) ----------
VAR b26_kai_weapon = "" // Kai Weapon name (equipmnt table; empty = none held); P3 wizard choice, P5 named-trigger readers (Magnara/Raumas per ruling C)
VAR b26_kai_weapon_type = "" // Kai Weapon type Axe/Sword/Broadsword; P3 wizard choice
VAR b26_has_bow = 0 // Bow held (Weapons-list adjunct, counts in b26_weapons_total); P3 kit / loot sects37/144/167/238; firing spends P4 (helpers below)
VAR b26_arrows = 0 // Arrows held (Quiver starts with 6 per equipmnt); loot sects37/144/167/238 crafted +1/+3/+3/+6, erase sect165 (-2), clear sect235; firing spends P4 (helpers below)
VAR b26_has_quiver = 0 // Quiver (Special Item per sect238 print; counted in b26_special_count, B25 pattern); P3 kit or loot
VAR b26_imp_grand_weaponmastery = 0 // Improved-discipline flag only (ruling D; imprvdsc tiers, P3 wizard sync writes, no P2 readers)
VAR b26_imp_animal_mastery = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_deliverance = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_assimilance = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_grand_huntmastery = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_grand_pathsmanship = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_kai_surge = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_kai_screen = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_grand_nexus = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_telegnosis = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_magi_magic = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_kai_alchemy = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_astrology = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_herbmastery = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_elementalism = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b26_imp_bardsmanship = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
// Backpack toggles (1 pack slot each; wired into pack_used/lose pools):
VAR b26_has_tinderbox = 0 // P2(B26): Tinderbox (Backpack; take sect167 implied-loot tunnel; gate sect51 ->23; retained after use at sect23 -- source states no erase)
VAR b26_has_vinegar = 0 // P2(B26): Jug of Vinegar (Backpack; take sect73 implied-loot tunnel; gate sect95 ->187; erased sect298 failure branch only -- sect152 success branch states no erase, retained there per source-literal ruling)
VAR b26_has_phosphor_bomb = 0 // P2(B26): Phosphor Bomb (Backpack; take sect345 optional record; gate sect250 ->84 wish leg; retained after use at sect84 -- source states no erase)
VAR b26_has_copper_key = 0 // P2(B26): Copper Key (Backpack; loot-only sect144 table item; NO gate/use/erase anywhere in B26 source -- do not invent; not the sect158/264 crystal runestone key)
VAR b26_has_rope = 0 // P2(B26): Rope (Backpack; P3 kit choice per equipmnt; RNT +1 mod sect180 reads this toggle; no sect take in B26)
VAR b26_has_flute = 0 // P2(B26): Flute (Backpack musical instrument; P3 kit choice per equipmnt; gate sect295 ->145 "musical instrument" reads this toggle)
VAR b26_has_bor_brew = 0 // P2(B26): Bottle of Bor Brew (Backpack; sect217 fill-a-bottle optional take "(= 1 Backpack Item)"; no END effect stated anywhere in B26)
VAR b26_has_bag_of_holding = 0 // P2(B26): Drodarin Bag of Holding (Backpack Item per its own sect330 parenthetical -- specific print wins over the closing "Special Items" lump, ruling p2-bag; occupies 1 pack slot and +5 pack_cap on take, reverted if lost via lose pools/choice tunnels)
// Special toggles (counted in b26_special_count; cap 12):
VAR b26_has_sun_crystal = 0 // P2(B26): Sun-crystal (Special, tunic pocket; forced record sect1 COUNTED against cap 12, discard-if-max coded sect-side -- NOT cap-exempt, unlike B25 Platinum Amulet)
VAR b26_has_bronze_disc = 0 // P2(B26): Bronze Disc (Special; forced record sect139 "need not discard" if at max; gates sects53/260 ->21; retained after portal use at sect21 -- source states no erase)
VAR b26_has_korlinium_vest = 0 // P2(B26): Korlinium Chainmail Vest (Special, sect330 loot; worn flag below)
VAR b26_vest_worn = 0 // P2(B26): vest worn beneath tunic (set 1 on take at sect330 -- no unwear mechanic in series; +2 CS via b26_bonus_vest, combat reader P5)
VAR b26_has_sunderer = 0 // P2(B26): Sunderer (Special Drodarin battle-axe, sect330 loot; +5 CS alternative to Kai Weapon, combat reader P5)
VAR b26_has_andarin_warhammer = 0 // P2(B26): Andarin Warhammer (Special; optional keeps sects110/341; +5 CS alternative to Kai Weapon, combat reader P5; sect2 grab fails in source -- no take there)
VAR b26_has_bloodstone = 0 // P2(B26): Andarin Bloodstone (Special on chain; forced record sect323 "need not discard" if at max; erased sect350 on return)
VAR b26_laumspur_potions = 0 // P2(B26): Potions of Laumspur doses (1 pack slot while >0; kit 1 dose P3, gain sect73 +2; each swallowed after combat restores 4 END per equipmnt/sect73 via b26_drink_laumspur_potion)
VAR b26_ashexa_doses = 0 // P2(B26): Ashexa potion doses (1 pack slot while >0; pick sect206 or keep sect77, enough for 2; drink helpers below)
VAR b26_last_starve = 3 // P2(B26): actual END lost on last starved meal (sect-side print)
VAR b26_lost_item = "" // P2(B26): item name set by lose helpers (sect-side loud prints)
VAR b26_lost_count = 0 // P2(B26): choice-erase tunnel counter (sects41/103/165 tunnels; reset at tunnel entry)
// Loot one-shot flags (sect-coded tunnels fire once each):
VAR b26_took37_arrows = 0 // P2(B26): sect37 loot tunnel Arrow gain flag
VAR b26_took332_arrows = 0 // P2(B26): sect332 loot tunnel Arrow gain flag (sect37/332 print identical find)
VAR b26_took144_arrows = 0 // P2(B26): sect144 loot tunnel Arrows gain flag
VAR b26_took144_meals = 0 // P2(B26): sect144 loot tunnel Meals gain flag
VAR b26_took167_arrows = 0 // P2(B26): sect167 loot tunnel Arrows gain flag
VAR b26_took238_arrows = 0 // P2(B26): sect238 loot tunnel Arrows gain flag
VAR b26_took73_meals = 0 // P2(B26): sect73 loot tunnel Meals gain flag
VAR b26_took73_laumspur = 0 // P2(B26): sect73 loot tunnel Laumspur gain flag

// ---------- P2(B26): dose slot counts (1 slot per potion set while >0) ----------
=== function b26_laumspur_potion_slots() ===
{ b26_laumspur_potions > 0:
    ~ return 1
}
~ return 0

=== function b26_ashexa_slots() ===
{ b26_ashexa_doses > 0:
    ~ return 1
}
~ return 0

// ---------- Toolkit-required pack interfaces (P2 counts) ----------
// Per-book Backpack toggles + dose slots join the shared toolkit
// pack + meals; cap via pack_cap (P3 wizard sets 10; Bag of
// Holding take adds +5 sect-side at sect330).
=== function pack_used() ===
// Tail terms: Backpack toggles (Tinderbox/Vinegar/Phosphor Bomb/Copper Key/Rope/Flute/Bor Brew/Bag of Holding) + Laumspur-potion slot + Ashexa slot -- comment must never sit mid-expression (Ink // truncates the line).
~ return LIST_COUNT(pack) + meals + b26_has_tinderbox + b26_has_vinegar + b26_has_phosphor_bomb + b26_has_copper_key + b26_has_rope + b26_has_flute + b26_has_bor_brew + b26_has_bag_of_holding + b26_laumspur_potion_slots() + b26_ashexa_slots()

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

=== function b26_weapons_total() ===
// P2: 2-weapon cap counts the Bow alongside LIST weapons
// (Sunderer/Andarin Warhammer are Special alternatives to the Kai
// Weapon, which itself sits outside the 2-weapon cap -- excluded).
~ return LIST_COUNT(weapons) + b26_has_bow

// ---------- P4(B26): Bow firing helpers (equipmnt quiver+arrow
// rule; strict gates/spends coded in enrich_p4) ----------
=== function b26_bow_held() ===
{ b26_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b26_use_arrow() ===
{ b26_bow_held() == 0:
    ~ return 0
}
{ b26_arrows > 0:
    ~ b26_arrows = b26_arrows - 1
    ~ return 1
}
~ return 0

=== function b26_use_two_arrows() ===
{ b26_bow_held() == 0:
    ~ return 0
}
{ b26_arrows >= 2:
    ~ b26_arrows = b26_arrows - 2
    ~ return 2
}
{ b26_arrows == 1:
    ~ b26_arrows = b26_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2(B26): Special Items held count (cap 12) ----------
=== function b26_special_count() ===
// P2(B26): Special Items held count (toolkit special LIST + per-book
// Special toggles). The toolkit Map token is excluded (a Map is not
// a Special Item). Sun-crystal IS counted (sect1 print carries no
// cap exception -- discard-if-max coded at sect1). Bronze Disc and
// Bloodstone records carry source "need not discard" sentences but
// still count here (display count; their record code sets the
// toggle regardless of the count).
~ temp sc26 = LIST_COUNT(special)
{ special ? Map:
    ~ sc26 = sc26 - 1
}
{ b26_has_quiver == 1:
    ~ sc26 = sc26 + 1
}
{ b26_has_sun_crystal == 1:
    ~ sc26 = sc26 + 1
}
{ b26_has_bronze_disc == 1:
    ~ sc26 = sc26 + 1
}
{ b26_has_korlinium_vest == 1:
    ~ sc26 = sc26 + 1
}
{ b26_has_sunderer == 1:
    ~ sc26 = sc26 + 1
}
{ b26_has_andarin_warhammer == 1:
    ~ sc26 = sc26 + 1
}
{ b26_has_bloodstone == 1:
    ~ sc26 = sc26 + 1
}
{ b26_kai_weapon != "":
    ~ sc26 = sc26 + 1
}
~ return sc26

// ---------- P2(B26): gold pouch helpers (ruling B; 0 sect callers) ----------
=== function b26_gain_gold(n) ===
// Gain up to n Gold Crowns (cap 50); returns actual gained.
// (0 sect callers in B26: zero sect gold amounts in source; P3
// creation pouch interface, asserted at P3.)
~ temp before26 = gold
~ gold = gold + n
{ gold > 50:
    ~ gold = 50
}
{ gold < 0:
    ~ gold = 0
}
~ return gold - before26

=== function b26_pay_gold(n) ===
// Pay up to n Gold Crowns (floor 0); returns actual paid.
// (0 callers in B26: no shops/prices; interface parity.)
~ temp before26p = gold
~ gold = gold - n
{ gold < 0:
    ~ gold = 0
}
{ gold > 50:
    ~ gold = 50
}
~ return before26p - gold

// ---------- P2(B26): basic meal structure (GH-exempt forced meals) ----------
=== function b26_require_meal() ===
// Grand Huntmastery hunt (return 2, no meal eaten) -> carried
// Meal (1) -> starve -3 END (0, actual delta in b26_last_starve).
// B26 census (p2-meals): exactly 4 forced-meal sects carry the
// "unless you possess Grand Huntmastery" sentence (sects37/290/
// 315/332, all lose 3), so no no-exemption variant exists.
// R2 guard: lw_dead mirrors the drink helpers (unreachable here --
// meal sects entered alive -- uniformity only).
{ lw_dead == 1:
    ~ return 0
}
{ b26_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b26_last_starve = 3
- else:
    ~ b26_last_starve = lw_end
}
~ lw_end = lw_end - b26_last_starve
~ check_death()
~ return 0

// ---------- P2(B26): Laumspur / Ashexa potion dose helpers (use-anytime) ----------
=== function b26_drink_laumspur_potion() ===
// Swallow 1 Potion of Laumspur (+4 END capped, per equipmnt kit
// print and sect73 "restore 4 ENDURANCE points when swallowed
// following combat"); returns actual healed (0 if none/dead/full).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b26_laumspur_potions <= 0:
    ~ return 0
}
~ temp heal26 = lw_end + 4
{ heal26 > lw_end_max:
    ~ heal26 = lw_end_max
}
~ temp healed26 = heal26 - lw_end
~ lw_end = heal26
~ b26_laumspur_potions = b26_laumspur_potions - 1
~ return healed26

=== function b26_drink_ashexa_with_laumspur() ===
// Swallow 1 dose Ashexa WITH an equal quantity of Laumspur
// (sect206 route: Ashexa is poisonous unless so consumed; each
// dose restores 5 END "in addition to" the Laumspur restore --
// B26 Laumspur potion value is +4, so +9 total before cap, ruling
// p2-ashexa). Consumes 1 of each; returns actual healed.
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b26_ashexa_doses <= 0:
    ~ return 0
}
{ b26_laumspur_potions <= 0:
    ~ return 0
}
~ temp heal26w = lw_end + 9
{ heal26w > lw_end_max:
    ~ heal26w = lw_end_max
}
~ temp healed26w = heal26w - lw_end
~ lw_end = heal26w
~ b26_ashexa_doses = b26_ashexa_doses - 1
~ b26_laumspur_potions = b26_laumspur_potions - 1
~ return healed26w

=== function b26_drink_ashexa() ===
// Swallow 1 dose Ashexa alone (+5 END capped; sect77 route for
// Grand Defender+ readers: "You do not need to consume an equal
// quantity of Laumspur"). Consumes Ashexa only; returns actual
// healed (0 if none/dead/full).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b26_ashexa_doses <= 0:
    ~ return 0
}
{ b26_is_defender() == 0:
    ~ return 0
}
~ temp heal26a = lw_end + 5
{ heal26a > lw_end_max:
    ~ heal26a = lw_end_max
}
~ temp healed26a = heal26a - lw_end
~ lw_end = heal26a
~ b26_ashexa_doses = b26_ashexa_doses - 1
~ return healed26a

=== function b26_bonus_vest() ===
// Korlinium Chainmail Vest worn bonus (+2 CS; combat reader P5).
{ b26_vest_worn == 1:
    ~ return 2
}
~ return 0

// ---------- P2(B26): deterministic lose pools (hybrid toggle pack) ----------
// Chart order is not recorded by the hybrid LIST+toggle pack, so
// positional losses (sect186 last item, sect235 last two) resolve
// in this fixed deterministic order (B16/B19/B25 ruling); choice
// losses (sects41/103/165) use player-choice tunnels instead.
=== function b26_lose_one_weapon() ===
// Deterministic first-held hand Weapon by Armory precedence
// (sect235 "erase one Weapon" -- which Weapon is unstated in
// source; own-choice inexpressible with LIST state); sets
// b26_lost_item. Pool: 9 LIST hand Weapons by precedence, then
// Bow last (R1: sect235 mandates erasing one Weapon and the
// source carries NO Bow exclusion here; Bow counts in
// b26_weapons_total). Kai Weapon/Sunderer/Warhammer excluded.
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b26_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b26_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b26_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b26_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b26_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b26_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b26_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b26_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b26_lost_item = "Bone Sword"
    ~ return 1
}
{ b26_has_bow == 1:
    ~ b26_has_bow = 0
    ~ b26_lost_item = "Bow"
    ~ return 1
}
~ b26_lost_item = ""
~ return 0

=== function b26_lose_last_pack_item() ===
// P2(B26): deterministic last-held Backpack item (reverse of the
// B26-live toggle order, then generic pack LIST,
// then Meals). Readers: sect186 (erase last Backpack item),
// sect235 (erase last two). Sets b26_lost_item; returns 1/0.
{ b26_ashexa_doses > 0:
    ~ b26_ashexa_doses = 0
    ~ b26_lost_item = "Ashexa Potions"
    ~ return 1
}
{ b26_laumspur_potions > 0:
    ~ b26_laumspur_potions = 0
    ~ b26_lost_item = "Potions of Laumspur"
    ~ return 1
}
{ b26_has_bag_of_holding == 1:
    ~ b26_has_bag_of_holding = 0
    // R3: cap revert only; over-capacity persists until attrition
    // (all gains gated pack_used()<pack_cap) -- no invented excess loss.
    ~ pack_cap = pack_cap - 5
    ~ b26_lost_item = "Drodarin Bag of Holding"
    ~ return 1
}
{ b26_has_bor_brew == 1:
    ~ b26_has_bor_brew = 0
    ~ b26_lost_item = "Bottle of Bor Brew"
    ~ return 1
}
{ b26_has_flute == 1:
    ~ b26_has_flute = 0
    ~ b26_lost_item = "Flute"
    ~ return 1
}
{ b26_has_rope == 1:
    ~ b26_has_rope = 0
    ~ b26_lost_item = "Rope"
    ~ return 1
}
{ b26_has_copper_key == 1:
    ~ b26_has_copper_key = 0
    ~ b26_lost_item = "Copper Key"
    ~ return 1
}
{ b26_has_phosphor_bomb == 1:
    ~ b26_has_phosphor_bomb = 0
    ~ b26_lost_item = "Phosphor Bomb"
    ~ return 1
}
{ b26_has_vinegar == 1:
    ~ b26_has_vinegar = 0
    ~ b26_lost_item = "Jug of Vinegar"
    ~ return 1
}
{ b26_has_tinderbox == 1:
    ~ b26_has_tinderbox = 0
    ~ b26_lost_item = "Tinderbox"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b26_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b26_lost_item = "Meal"
    ~ return 1
}
~ b26_lost_item = ""
~ return 0

=== function b26_lose_one_special() ===
// P2(B26): deterministic first-held discardable Special by fixed
// precedence (sect1 Sun-crystal discard-if-max pool); sets
// b26_lost_item. Excludes the Sun-crystal itself and the worn
// Korlinium Vest (worn armour is never in the discard pool).
{ b26_has_bronze_disc == 1:
    ~ b26_has_bronze_disc = 0
    ~ b26_lost_item = "Bronze Disc"
    ~ return 1
}
{ b26_has_bloodstone == 1:
    ~ b26_has_bloodstone = 0
    ~ b26_lost_item = "Andarin Bloodstone"
    ~ return 1
}
{ b26_has_andarin_warhammer == 1:
    ~ b26_has_andarin_warhammer = 0
    ~ b26_lost_item = "Andarin Warhammer"
    ~ return 1
}
{ b26_has_sunderer == 1:
    ~ b26_has_sunderer = 0
    ~ b26_lost_item = "Sunderer"
    ~ return 1
}
{ b26_has_quiver == 1:
    ~ b26_has_quiver = 0
    ~ b26_arrows = 0
    ~ b26_lost_item = "Quiver"
    ~ return 1
}
~ b26_lost_item = ""
~ return 0

=== function b26_has_losable_pack_item() ===
// P2(B26): 1 if any Backpack item is losable (choice-erase
// tunnels sects41/103 gate their leave leg on == 0 so a forced
// loss stays forced while anything is held).
{ b26_has_tinderbox == 1:
    ~ return 1
}
{ b26_has_vinegar == 1:
    ~ return 1
}
{ b26_has_phosphor_bomb == 1:
    ~ return 1
}
{ b26_has_copper_key == 1:
    ~ return 1
}
{ b26_has_rope == 1:
    ~ return 1
}
{ b26_has_flute == 1:
    ~ return 1
}
{ b26_has_bor_brew == 1:
    ~ return 1
}
{ b26_has_bag_of_holding == 1:
    ~ return 1
}
{ b26_laumspur_potions > 0:
    ~ return 1
}
{ b26_ashexa_doses > 0:
    ~ return 1
}
{ LIST_COUNT(pack) > 0:
    ~ return 1
}
{ meals > 0:
    ~ return 1
}
~ return 0

// P5 COMBAT BEGIN
// ---------- P5(B26): combat clone (replaces the P0 placeholder) ----------
// Lean B26 clone mirroring the B25 pattern (sect-side setters before
// the call, b26_clear_combat_flags at every exit, b26_win_rounds
// recorded at exit for caller routing). B26-live readers only:
// psychic immunity F1 (immune_mb arg) + F3 (b26_kai_immune setter),
// Tomb no-psychic (b26_no_psychic setter), enemy-ignore rounds 1-2
// (b26_ignore_eloss_rounds setter, sects146/215), flat CS mod
// (b26_combat_cs_mod setter, sect109 +5), named Kai deltas over the
// +5 base (b26_kai_named_delta setters: Magnara +3, Raumas +1,
// sect299 Magnara +3 ruling), Illuminatus standing underground
// extra +2 (b26_underground set at sect318), Korlinium Vest worn
// +2 (b26_bonus_vest, reader wired here at P5), alternative-weapon
// max term (Warhammer/Sunderer +5, p5-altweapon ruling), Grand
// Weaponmastery +5 / retained bare-handed cancel (no retained
// numeric term in B26 frontmatter), Kai-surge toggle +8 / GM
// Mindblast +4 / retained Psi-surge +4 / retained Mindblast +2
// (B25 priority form), Deliverance +20 once per adventure, and the
// post-combat Laumspur Potion tunnel (B26 doses, not toolkit Herbs).

VAR b26_kai_immune = 0 // P5(B26): enemy immune to ALL psychic forms this combat (F3 setters sects33/50/113/282/328/340; cleared at combat exits)
VAR b26_no_psychic = 0 // P5(B26): player may not use psychic attacks this combat (Tomb setters sects27/299; cleared at combat exits)
VAR b26_kai_named_delta = 0 // P5(B26): named Kai Weapon trigger extra over the +5 base (Magnara +3, Raumas +1; sect-side conditional setters, cleared at combat exits)
VAR b26_combat_cs_mod = 0 // P5(B26): sect-side flat CS mod this combat (sect109 Leomin ally +5; cleared at combat exits)
VAR b26_ignore_eloss_rounds = 0 // P5(B26): enemy ENDURANCE losses ignored for the first N rounds (sects146/215 = 2); cleared at combat exits
VAR b26_win_rounds = 0 // P5(B26): kill round recorded at clone exit (win-rounds caller legs read it after return; reset at clone entry, NOT cleared at exits)
VAR b26_kai_surge = 0 // P5(B26): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at combat exits)
VAR b26_kai_bonus = 8 // P5(B26): Kai-surge CS bonus (discplnz +8)
VAR b26_kai_cost = 1 // P5(B26): Kai-surge ENDURANCE cost per round (discplnz 1)
VAR b26_deliverance_used = 0 // P5(B26): Deliverance +20 emergency heal spent this adventure (discplnz once per 20 days; B25 once-per-adventure form; cleared at creation resets)
VAR b26_underground = 0 // P5(B26): underground standing flag (set sect318 footnote 8; Illuminatus +7-total reader below; never cleared in combat)

=== function b26_clear_combat_flags() ===
~ b26_kai_immune = 0
~ b26_no_psychic = 0
~ b26_kai_named_delta = 0
~ b26_combat_cs_mod = 0
~ b26_ignore_eloss_rounds = 0
~ b26_kai_surge = 0
~ b26_kai_bonus = 8
~ b26_kai_cost = 1
~ return 1

=== function b26_kai_active(immune_mb) ===
// Kai-surge +8 toggle: GM KaiSurge held (toggle set at clone entry),
// END>6, enemy not F3-immune, player not Tomb-suppressed. The F1
// immune_mb arg does NOT block Kai-surge ("but not Kai-surge").
{ b26_kai_surge == 0:
    ~ return 0
}
{ b26_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b26_kai_immune == 1:
    ~ return 0
}
{ b26_no_psychic == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b26_psi_active(immune_mb) ===
// Retained Psi-surge (+4, cost 2/round in the clone): stacks with
// Kai-surge; when Kai-surge is inactive the GM Mindblast fallback
// (+4 free) keeps precedence (B25 form). Blocked by F3 immunity and
// by Tomb no-psychic; F1 immune_mb leaves Psi-surge open.
{ b26_kai_immune == 1:
    ~ return 0
}
{ b26_no_psychic == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b26_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b26_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b26_bonus_psychic(immune_mb) ===
// Priority (B25 clone form): Kai-surge toggle +8 AND retained
// Psi-surge +4 stack; else GM Kai-surge Mindblast +4 free (lesser
// form, exclusive with Kai-surge); else retained Psi-surge +4;
// else retained Mindblast +2 free (all Grand Masters retain the
// basic discipline). Surges need END>6; F3 kai_immune and Tomb
// no_psychic block every form; immune_mb blocks Mindblast forms
// only (GM +4 branch and retained +2 branch test it).
~ temp base = 0
{ b26_kai_active(immune_mb) == 1:
    ~ base = base + b26_kai_bonus
    { b26_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b26_has_gm(KaiSurge) == 1 and immune_mb == 0 and b26_kai_immune == 0 and b26_no_psychic == 0:
    ~ base = 4
}
{ base == 0 and b26_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b26_kai_immune == 0 and b26_no_psychic == 0:
    ~ base = 2
}
~ return base

=== function b26_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in the
// weapons LIST, the Kai Weapon TYPE mastered (b26_gwm_with_kai_type,
// P2 helper), or a mastered alternative weapon (Sunderer = Axe type,
// Andarin Warhammer = Warhammer type). Bone Sword counts as a
// Sword type (toolkit WS rule; B23-B25 gwm legs, R2 parity fix).
{ weapons ? Axe and b26_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b26_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b26_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b26_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b26_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b26_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b26_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b26_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b26_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b26_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b26_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b26_gwm_with_kai_type() == 1:
    ~ return 1
}
{ b26_has_sunderer == 1 and b26_gwm ? GWM_Axe:
    ~ return 1
}
{ b26_has_andarin_warhammer == 1 and b26_gwm ? GWM_Warhammer:
    ~ return 1
}
~ return 0

=== function b26_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered melee weapon (discplnz /
// equipmnt). Retained Weaponmastery prints NO numeric term in B26
// frontmatter (proficiency + bare-handed no-loss only -- the cancel
// lives in b26_effective_cs), so no retained term is added here.
{ b26_has_gm(GrandWeaponmastery) == 1 and b26_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b26_bonus_alt_weapon() ===
// Alternative-weapon flat term: Andarin Warhammer / Sunderer +5 vs
// any enemy when possessed (sects110/341/330 prints). Combined with
// the Kai term by max() in b26_effective_cs (equipmnt: Kai bonuses
// are not cumulative, the higher applies; alt wording: usable "as
// an alternative to your Kai Weapon" -- wield-assumed, no stacking).
{ b26_has_sunderer == 1:
    ~ return 5
}
{ b26_has_andarin_warhammer == 1:
    ~ return 5
}
~ return 0

=== function b26_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms are inert
// 0 in B26: disciplines LIST empty at wizard sync, no Shield/Silver
// grants; unarmed -4 applies when the weapons LIST is empty) plus
// the B26-live terms below. Kai Weapon +5 base while possessed
// (equipmnt; possession proxy, no wield state) plus the sect-side
// named delta, plus the Illuminatus underground standing extra
// (total +7 => +2 over base, sect318 footnote), then max() against
// the alternative-weapon +5. The held Kai/alternative weapon
// cancels the toolkit unarmed -4 (exactly one +4: Kai cancel only
// without retained Weaponmastery, retained cancel otherwise --
// B25 form); Korlinium Vest worn +2 via b26_bonus_vest().
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b26_bonus_weaponmastery()
~ cs = cs + b26_bonus_psychic(immune_mb)
~ cs = cs + b26_bonus_vest()
~ temp kai_term = 0
{ b26_kai_weapon != "":
    ~ kai_term = 5 + b26_kai_named_delta
    { b26_kai_weapon == "Illuminatus" and b26_underground == 1:
        ~ kai_term = kai_term + 2
    }
}
~ temp alt_term = b26_bonus_alt_weapon()
{ alt_term > kai_term:
    ~ cs = cs + alt_term
- else:
    ~ cs = cs + kai_term
}
{ b26_combat_cs_mod != 0:
    ~ cs = cs + b26_combat_cs_mod
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0:
    { b26_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { (b26_kai_weapon != "" or b26_has_sunderer == 1 or b26_has_andarin_warhammer == 1) and b26_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== b26_offer_laumspur ===
// Post-combat offer (win exits tunnel here): B26 Laumspur Potion
// doses (+4 END each via b26_drink_laumspur_potion) and Ashexa
// doses (R1: sects77/206 routes wired here -- with-Laumspur +9
// total via b26_drink_ashexa_with_laumspur, or alone +5 for
// Grand Defender+ via b26_drink_ashexa; both helpers were
// 0-caller at landing, doses unusable). Toolkit Herbs laumspur
// is unused in B26 (P2 ruling). Guards mirror at entry and loop
// top (dead / full END / no Laumspur AND no Ashexa doses).
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b26_laumspur_potions <= 0 and b26_ashexa_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b26_laumspur_potions <= 0 and b26_ashexa_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur Potion doses {b26_laumspur_potions}, Ashexa doses {b26_ashexa_doses}.**
+ { b26_laumspur_potions > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b26_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b26_ashexa_doses > 0 and b26_laumspur_potions > 0 } [Drink Ashexa with Laumspur.] **Drink Ashexa with Laumspur.** ->
    ~ temp aw_healed = b26_drink_ashexa_with_laumspur()
    {""}**Drank Ashexa with Laumspur (+{aw_healed} END). (END: {lw_end})**
    -> loop
+ { b26_ashexa_doses > 0 and b26_is_defender() == 1 } [Drink Ashexa.] **Drink Ashexa.** ->
    ~ temp a_healed = b26_drink_ashexa()
    {""}**Drank Ashexa (+{a_healed} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Round counting:
// round increments at loop top; b26_win_rounds = kill round, so
// "win in N rounds or less" reads win_rounds <= N (B26 win-rounds x13: <=3 x9 / <=4 x4).
{ lw_dead == 1:
    ~ b26_win_rounds = 0
    ~ b26_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b26_win_rounds = 0
~ b26_kai_surge = 0
// R3: surge reset at entry (named-delta NOT reset here -- its sect-side setters run before this call)
{ b26_has_gm(KaiSurge) == 1:
    ~ b26_kai_surge = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ cs_now = b26_effective_cs(immune_mb)
~ ratio = b26_effective_cs(immune_mb) - ecs
~ kai_now = b26_kai_active(immune_mb)
~ psi_now = b26_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b26_ignore_eloss_rounds > 0 and round <= b26_ignore_eloss_rounds:
    ~ eloss = 0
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
~ psi_loss = 0
~ kai_loss = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss = b26_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b26_has_gm(Deliverance) == 1 and b26_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b26_deliverance_used = 1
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
{ auto == 1 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b26_win_rounds = round
    ~ b26_clear_combat_flags()
    ~ combat_result = "win"
    -> b26_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b26_win_rounds = round
    ~ b26_clear_combat_flags()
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
    ~ b26_win_rounds = round
    ~ b26_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
// P5 COMBAT END

// P3 WIZARD BEGIN
// ---------- P3(B26): creation wizard (generated by enrich_p3.py; do not hand-edit between the markers) ----------
// Retained prior Kai disciplines (discplnz: proficient in all basic Kai/Magnakai disciplines);
// the Curing tick reads RetCuring. Undo stacks serve the max quotas (GM 10 / GWM 6).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)
VAR b26_undo1 = ()
VAR b26_undo2 = ()
VAR b26_undo3 = ()
VAR b26_undo4 = ()
VAR b26_undo5 = ()
VAR b26_undo6 = ()
VAR b26_undo7 = ()
VAR b26_undo8 = ()
VAR b26_undo9 = ()
VAR b26_undo10 = ()
VAR b26_gwm_undo1 = ()
VAR b26_gwm_undo2 = ()
VAR b26_gwm_undo3 = ()
VAR b26_gwm_undo4 = ()
VAR b26_gwm_undo5 = ()
VAR b26_gwm_undo6 = ()
VAR b26_vet_pouch_raw = -1
VAR b26_wiz_completions = 0
VAR b26_disc_quota = 5
VAR b26_gwm_quota = 1
VAR b26_cs_min = 25
VAR b26_cs_max = 34
VAR b26_end_min = 30
VAR b26_end_max = 39
VAR b26_carried_gc = 0
VAR b26_fresh_gc = 0
VAR b26_kai_name = ""
VAR b26_curing_used = 0

=== function b26_has_retained(d) ===
~ return retained ? d

=== function b26_curing_tick(fought) ===
// P3(B26): Curing restores 1 END per section passed through with no
// further combat, max 10 END per adventure (discplnz Curing entry).
// Wired by the enrich_p3 generic pass on every healing(0) knot.
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b26_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b26_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b26_curing_used = b26_curing_used + 1
~ return 1

=== function b26_reset_gear() ===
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
~ b26_has_bow = 0
~ b26_arrows = 0
~ b26_kai_weapon = ""
~ b26_kai_weapon_type = ""
~ b26_has_quiver = 0
{ b26_has_bag_of_holding == 1:
    ~ pack_cap = pack_cap - 5
}
~ b26_has_tinderbox = 0
~ b26_has_vinegar = 0
~ b26_has_phosphor_bomb = 0
~ b26_has_copper_key = 0
~ b26_has_rope = 0
~ b26_has_flute = 0
~ b26_has_bor_brew = 0
~ b26_has_bag_of_holding = 0
~ b26_has_sun_crystal = 0
~ b26_has_bronze_disc = 0
~ b26_has_korlinium_vest = 0
~ b26_has_sunderer = 0
~ b26_has_andarin_warhammer = 0
~ b26_has_bloodstone = 0
~ b26_vest_worn = 0
~ b26_laumspur_potions = 0
~ b26_ashexa_doses = 0
~ b26_last_starve = 3
~ b26_lost_item = ""
~ b26_lost_count = 0
~ b26_took37_arrows = 0
~ b26_took332_arrows = 0
~ b26_took144_arrows = 0
~ b26_took144_meals = 0
~ b26_took167_arrows = 0
~ b26_took238_arrows = 0
~ b26_took73_meals = 0
~ b26_took73_laumspur = 0
~ b26_kai_immune = 0
~ b26_no_psychic = 0
~ b26_kai_named_delta = 0
~ b26_combat_cs_mod = 0
~ b26_ignore_eloss_rounds = 0
~ b26_win_rounds = 0
~ b26_kai_surge = 0
~ b26_kai_bonus = 8
~ b26_kai_cost = 1
~ b26_deliverance_used = 0
~ b26_underground = 0
~ return 1

=== function b26_wiz_reset() ===
~ disciplines = ()
~ grand_master = ()
~ b26_gwm = ()
~ retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)
~ veteran_mode = 0
~ lw_dead = 0
~ suppress_unarmed = 0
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
~ b26_undo1 = ()
~ b26_undo2 = ()
~ b26_undo3 = ()
~ b26_undo4 = ()
~ b26_undo5 = ()
~ b26_undo6 = ()
~ b26_undo7 = ()
~ b26_undo8 = ()
~ b26_undo9 = ()
~ b26_undo10 = ()
~ b26_gwm_undo1 = ()
~ b26_gwm_undo2 = ()
~ b26_gwm_undo3 = ()
~ b26_gwm_undo4 = ()
~ b26_gwm_undo5 = ()
~ b26_gwm_undo6 = ()
~ b26_vet_pouch_raw = -1
~ b26_wiz_completions = 0
~ b26_disc_quota = 5
~ b26_gwm_quota = 1
~ b26_cs_min = 25
~ b26_cs_max = 34
~ b26_end_min = 30
~ b26_end_max = 39
~ b26_carried_gc = 0
~ b26_fresh_gc = 0
~ gold = 0
~ b26_rank_level = 5
~ b26_curing_used = 0
~ b26_kai_name = ""
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b26_imp_animal_mastery = 0
~ b26_imp_assimilance = 0
~ b26_imp_astrology = 0
~ b26_imp_herbmastery = 0
~ b26_imp_elementalism = 0
~ b26_imp_bardsmanship = 0
~ b26_imp_grand_weaponmastery = 0
~ b26_imp_grand_pathsmanship = 0
~ b26_imp_deliverance = 0
~ b26_imp_telegnosis = 0
~ b26_imp_grand_huntmastery = 0
~ b26_imp_kai_surge = 0
~ b26_imp_kai_screen = 0
~ b26_imp_magi_magic = 0
~ b26_imp_grand_nexus = 0
~ b26_imp_kai_alchemy = 0
~ b26_reset_gear()
~ pack_cap = 10
~ return 1

=== function b26_sync_new_discs() ===
// Improved-discipline flags only (ruling D; imprvdsc tiers, cumulative):
// Superior tier on any veteran path, then Sentinel/Defender/Guardian
// tiers gated on rank, then the Sun Knight tier (Grand Nexus and
// Kai-alchemy flags; its Grand Weaponmastery, Grand Pathsmanship,
// Deliverance, Telegnosis, Astrology and Bardsmanship entries share
// the cumulative flags above). No sect/combat reader consumes them.
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b26_imp_animal_mastery = 1
- else:
    ~ b26_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b26_imp_assimilance = 1
- else:
    ~ b26_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b26_imp_astrology = 1
- else:
    ~ b26_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b26_imp_herbmastery = 1
- else:
    ~ b26_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b26_imp_elementalism = 1
- else:
    ~ b26_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b26_imp_bardsmanship = 1
- else:
    ~ b26_imp_bardsmanship = 0
}
{ b26_rank_level >= 7 and grand_master ? GrandWeaponmastery:
    ~ b26_imp_grand_weaponmastery = 1
- else:
    ~ b26_imp_grand_weaponmastery = 0
}
{ b26_rank_level >= 7 and grand_master ? GrandPathsmanship:
    ~ b26_imp_grand_pathsmanship = 1
- else:
    ~ b26_imp_grand_pathsmanship = 0
}
{ b26_rank_level >= 8 and grand_master ? Deliverance:
    ~ b26_imp_deliverance = 1
- else:
    ~ b26_imp_deliverance = 0
}
{ b26_rank_level >= 8 and grand_master ? Telegnosis:
    ~ b26_imp_telegnosis = 1
- else:
    ~ b26_imp_telegnosis = 0
}
{ b26_rank_level >= 9 and grand_master ? GrandHuntmastery:
    ~ b26_imp_grand_huntmastery = 1
- else:
    ~ b26_imp_grand_huntmastery = 0
}
{ b26_rank_level >= 9 and grand_master ? KaiSurge:
    ~ b26_imp_kai_surge = 1
- else:
    ~ b26_imp_kai_surge = 0
}
{ b26_rank_level >= 9 and grand_master ? KaiScreen:
    ~ b26_imp_kai_screen = 1
- else:
    ~ b26_imp_kai_screen = 0
}
{ b26_rank_level >= 9 and grand_master ? MagiMagic:
    ~ b26_imp_magi_magic = 1
- else:
    ~ b26_imp_magi_magic = 0
}
{ b26_rank_level >= 10 and grand_master ? GrandNexus:
    ~ b26_imp_grand_nexus = 1
- else:
    ~ b26_imp_grand_nexus = 0
}
{ b26_rank_level >= 10 and grand_master ? KaiAlchemy:
    ~ b26_imp_kai_alchemy = 1
- else:
    ~ b26_imp_kai_alchemy = 0
}
~ return 1

=== function b26_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b26_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b26_undo1 = d
}
{ n == 1:
    ~ b26_undo2 = d
}
{ n == 2:
    ~ b26_undo3 = d
}
{ n == 3:
    ~ b26_undo4 = d
}
{ n == 4:
    ~ b26_undo5 = d
}
{ n == 5:
    ~ b26_undo6 = d
}
{ n == 6:
    ~ b26_undo7 = d
}
{ n == 7:
    ~ b26_undo8 = d
}
{ n == 8:
    ~ b26_undo9 = d
}
{ n == 9:
    ~ b26_undo10 = d
}
~ grand_master += d
->->

=== b26_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 10:
    ~ grand_master -= b26_undo10
    ~ b26_undo10 = ()
}
{ n == 9:
    ~ grand_master -= b26_undo9
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 8:
    ~ grand_master -= b26_undo8
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 7:
    ~ grand_master -= b26_undo7
    ~ b26_undo7 = ()
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 6:
    ~ grand_master -= b26_undo6
    ~ b26_undo6 = ()
    ~ b26_undo7 = ()
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 5:
    ~ grand_master -= b26_undo5
    ~ b26_undo5 = ()
    ~ b26_undo6 = ()
    ~ b26_undo7 = ()
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 4:
    ~ grand_master -= b26_undo4
    ~ b26_undo4 = ()
    ~ b26_undo5 = ()
    ~ b26_undo6 = ()
    ~ b26_undo7 = ()
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 3:
    ~ grand_master -= b26_undo3
    ~ b26_undo3 = ()
    ~ b26_undo4 = ()
    ~ b26_undo5 = ()
    ~ b26_undo6 = ()
    ~ b26_undo7 = ()
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 2:
    ~ grand_master -= b26_undo2
    ~ b26_undo2 = ()
    ~ b26_undo3 = ()
    ~ b26_undo4 = ()
    ~ b26_undo5 = ()
    ~ b26_undo6 = ()
    ~ b26_undo7 = ()
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
{ n == 1:
    ~ grand_master -= b26_undo1
    ~ b26_undo1 = ()
    ~ b26_undo2 = ()
    ~ b26_undo3 = ()
    ~ b26_undo4 = ()
    ~ b26_undo5 = ()
    ~ b26_undo6 = ()
    ~ b26_undo7 = ()
    ~ b26_undo8 = ()
    ~ b26_undo9 = ()
    ~ b26_undo10 = ()
}
->->

=== function b26_gwm_can_undo(quota) ===
{ LIST_COUNT(b26_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b26_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b26_gwm_learn(w) ===
~ temp n = LIST_COUNT(b26_gwm)
{ n == 0:
    ~ b26_gwm_undo1 = w
}
{ n == 1:
    ~ b26_gwm_undo2 = w
}
{ n == 2:
    ~ b26_gwm_undo3 = w
}
{ n == 3:
    ~ b26_gwm_undo4 = w
}
{ n == 4:
    ~ b26_gwm_undo5 = w
}
{ n == 5:
    ~ b26_gwm_undo6 = w
}
~ b26_gwm += w
->->

=== b26_gwm_undo ===
~ temp n = LIST_COUNT(b26_gwm)
{ n == 6:
    ~ b26_gwm -= b26_gwm_undo6
    ~ b26_gwm_undo6 = ()
}
{ n == 5:
    ~ b26_gwm -= b26_gwm_undo5
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
}
{ n == 4:
    ~ b26_gwm -= b26_gwm_undo4
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
}
{ n == 3:
    ~ b26_gwm -= b26_gwm_undo3
    ~ b26_gwm_undo3 = ()
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
}
{ n == 2:
    ~ b26_gwm -= b26_gwm_undo2
    ~ b26_gwm_undo2 = ()
    ~ b26_gwm_undo3 = ()
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
}
{ n == 1:
    ~ b26_gwm -= b26_gwm_undo1
    ~ b26_gwm_undo1 = ()
    ~ b26_gwm_undo2 = ()
    ~ b26_gwm_undo3 = ()
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
}
->->

=== function b26_wiz_weapons_total() ===
~ return LIST_COUNT(weapons) + b26_has_bow

=== function b26_can_take_bow() ===
{ b26_has_bow == 1:
    ~ return 0
}
{ b26_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// Creation dispatcher: pack cap 10 set here and again in b26_wiz_reset.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero, or Veteran hero from completed Books 21-25?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran: manual reconstruction of a completer of Books 21-25 (no
// cross-book save import): completions 1-5 set disc quota 5+c, GWM
// quota 1+c, CS stepper 25-34 folded +1/completion, END stepper
// 30-39 folded +2/completion, rank_level 5+c (Superior/Sentinel/
// Defender/Guardian/Sun Knight). Carried Gold Crowns stepper 0-50
// plus one fresh pouch roll RNT+20 capped 50, carried Kai Weapon
// picker, Weapons <=2 + Bow/Quiver, Pack Rope/Flute/1 Laumspur dose/
// Meals stepper. NO kit repick, NO pocket-Specials pages (B26 P2
// declared no carryover specials; none invented).
=== veteran_character ===
~ b26_wiz_reset()
~ veteran_mode = 1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_completions
- (vet_completions)
{""}**Veteran: how many previous New Order adventures (Books 21-25) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines). Five completions: Sun Knight rank (10 Disciplines).**
+ [Completed 1 previous adventure] **Completed 1 previous adventure** ->
    ~ b26_wiz_completions = 1
    ~ b26_disc_quota = 6
    ~ b26_gwm_quota = 2
    ~ b26_cs_min = 26
    ~ b26_cs_max = 35
    ~ b26_end_min = 32
    ~ b26_end_max = 41
    ~ b26_rank_level = 6
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    { LIST_COUNT(grand_master) > b26_disc_quota:
        ~ grand_master = ()
        ~ b26_undo1 = ()
        ~ b26_undo2 = ()
        ~ b26_undo3 = ()
        ~ b26_undo4 = ()
        ~ b26_undo5 = ()
        ~ b26_undo6 = ()
        ~ b26_undo7 = ()
        ~ b26_undo8 = ()
        ~ b26_undo9 = ()
        ~ b26_undo10 = ()
    }
    { LIST_COUNT(b26_gwm) > b26_gwm_quota:
        ~ b26_gwm = ()
        ~ b26_gwm_undo1 = ()
        ~ b26_gwm_undo2 = ()
        ~ b26_gwm_undo3 = ()
        ~ b26_gwm_undo4 = ()
        ~ b26_gwm_undo5 = ()
        ~ b26_gwm_undo6 = ()
    }
    ~ b26_sync_new_discs()
    -> vet_cs
+ [Completed 2 previous adventures] **Completed 2 previous adventures** ->
    ~ b26_wiz_completions = 2
    ~ b26_disc_quota = 7
    ~ b26_gwm_quota = 3
    ~ b26_cs_min = 27
    ~ b26_cs_max = 36
    ~ b26_end_min = 34
    ~ b26_end_max = 43
    ~ b26_rank_level = 7
    ~ lw_cs = 27
    ~ lw_end_max = 34
    ~ lw_end = 34
    { LIST_COUNT(grand_master) > b26_disc_quota:
        ~ grand_master = ()
        ~ b26_undo1 = ()
        ~ b26_undo2 = ()
        ~ b26_undo3 = ()
        ~ b26_undo4 = ()
        ~ b26_undo5 = ()
        ~ b26_undo6 = ()
        ~ b26_undo7 = ()
        ~ b26_undo8 = ()
        ~ b26_undo9 = ()
        ~ b26_undo10 = ()
    }
    { LIST_COUNT(b26_gwm) > b26_gwm_quota:
        ~ b26_gwm = ()
        ~ b26_gwm_undo1 = ()
        ~ b26_gwm_undo2 = ()
        ~ b26_gwm_undo3 = ()
        ~ b26_gwm_undo4 = ()
        ~ b26_gwm_undo5 = ()
        ~ b26_gwm_undo6 = ()
    }
    ~ b26_sync_new_discs()
    -> vet_cs
+ [Completed 3 previous adventures] **Completed 3 previous adventures** ->
    ~ b26_wiz_completions = 3
    ~ b26_disc_quota = 8
    ~ b26_gwm_quota = 4
    ~ b26_cs_min = 28
    ~ b26_cs_max = 37
    ~ b26_end_min = 36
    ~ b26_end_max = 45
    ~ b26_rank_level = 8
    ~ lw_cs = 28
    ~ lw_end_max = 36
    ~ lw_end = 36
    { LIST_COUNT(grand_master) > b26_disc_quota:
        ~ grand_master = ()
        ~ b26_undo1 = ()
        ~ b26_undo2 = ()
        ~ b26_undo3 = ()
        ~ b26_undo4 = ()
        ~ b26_undo5 = ()
        ~ b26_undo6 = ()
        ~ b26_undo7 = ()
        ~ b26_undo8 = ()
        ~ b26_undo9 = ()
        ~ b26_undo10 = ()
    }
    { LIST_COUNT(b26_gwm) > b26_gwm_quota:
        ~ b26_gwm = ()
        ~ b26_gwm_undo1 = ()
        ~ b26_gwm_undo2 = ()
        ~ b26_gwm_undo3 = ()
        ~ b26_gwm_undo4 = ()
        ~ b26_gwm_undo5 = ()
        ~ b26_gwm_undo6 = ()
    }
    ~ b26_sync_new_discs()
    -> vet_cs
+ [Completed 4 previous adventures] **Completed 4 previous adventures** ->
    ~ b26_wiz_completions = 4
    ~ b26_disc_quota = 9
    ~ b26_gwm_quota = 5
    ~ b26_cs_min = 29
    ~ b26_cs_max = 38
    ~ b26_end_min = 38
    ~ b26_end_max = 47
    ~ b26_rank_level = 9
    ~ lw_cs = 29
    ~ lw_end_max = 38
    ~ lw_end = 38
    { LIST_COUNT(grand_master) > b26_disc_quota:
        ~ grand_master = ()
        ~ b26_undo1 = ()
        ~ b26_undo2 = ()
        ~ b26_undo3 = ()
        ~ b26_undo4 = ()
        ~ b26_undo5 = ()
        ~ b26_undo6 = ()
        ~ b26_undo7 = ()
        ~ b26_undo8 = ()
        ~ b26_undo9 = ()
        ~ b26_undo10 = ()
    }
    { LIST_COUNT(b26_gwm) > b26_gwm_quota:
        ~ b26_gwm = ()
        ~ b26_gwm_undo1 = ()
        ~ b26_gwm_undo2 = ()
        ~ b26_gwm_undo3 = ()
        ~ b26_gwm_undo4 = ()
        ~ b26_gwm_undo5 = ()
        ~ b26_gwm_undo6 = ()
    }
    ~ b26_sync_new_discs()
    -> vet_cs
+ [Completed all 5 previous adventures] **Completed all 5 previous adventures** ->
    ~ b26_wiz_completions = 5
    ~ b26_disc_quota = 10
    ~ b26_gwm_quota = 6
    ~ b26_cs_min = 30
    ~ b26_cs_max = 39
    ~ b26_end_min = 40
    ~ b26_end_max = 49
    ~ b26_rank_level = 10
    ~ lw_cs = 30
    ~ lw_end_max = 40
    ~ lw_end = 40
    { LIST_COUNT(grand_master) > b26_disc_quota:
        ~ grand_master = ()
        ~ b26_undo1 = ()
        ~ b26_undo2 = ()
        ~ b26_undo3 = ()
        ~ b26_undo4 = ()
        ~ b26_undo5 = ()
        ~ b26_undo6 = ()
        ~ b26_undo7 = ()
        ~ b26_undo8 = ()
        ~ b26_undo9 = ()
        ~ b26_undo10 = ()
    }
    { LIST_COUNT(b26_gwm) > b26_gwm_quota:
        ~ b26_gwm = ()
        ~ b26_gwm_undo1 = ()
        ~ b26_gwm_undo2 = ()
        ~ b26_gwm_undo3 = ()
        ~ b26_gwm_undo4 = ()
        ~ b26_gwm_undo5 = ()
        ~ b26_gwm_undo6 = ()
    }
    ~ b26_sync_new_discs()
    -> vet_cs
+ [Back to path] **Back to path** -> choose_path
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} ({b26_cs_min}-{b26_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < b26_cs_min:
        ~ lw_cs = b26_cs_min
    }
    { lw_cs > b26_cs_max:
        ~ lw_cs = b26_cs_max
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < b26_cs_min:
        ~ lw_cs = b26_cs_min
    }
    { lw_cs > b26_cs_max:
        ~ lw_cs = b26_cs_max
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < b26_cs_min:
        ~ lw_cs = b26_cs_min
    }
    { lw_cs > b26_cs_max:
        ~ lw_cs = b26_cs_max
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < b26_cs_min:
        ~ lw_cs = b26_cs_min
    }
    { lw_cs > b26_cs_max:
        ~ lw_cs = b26_cs_max
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to completions] **Back to completions** -> vet_completions
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} ({b26_end_min}-{b26_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < b26_end_min:
        ~ lw_end_max = b26_end_min
    }
    { lw_end_max > b26_end_max:
        ~ lw_end_max = b26_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < b26_end_min:
        ~ lw_end_max = b26_end_min
    }
    { lw_end_max > b26_end_max:
        ~ lw_end_max = b26_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < b26_end_min:
        ~ lw_end_max = b26_end_min
    }
    { lw_end_max > b26_end_max:
        ~ lw_end_max = b26_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < b26_end_min:
        ~ lw_end_max = b26_end_min
    }
    { lw_end_max > b26_end_max:
        ~ lw_end_max = b26_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold Crowns {b26_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**
+ [Gold -5] **Gold -5** ->
    ~ b26_carried_gc = b26_carried_gc - 5
    { b26_carried_gc < 0:
        ~ b26_carried_gc = 0
    }
    { b26_carried_gc > 50:
        ~ b26_carried_gc = 50
    }
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ b26_carried_gc = b26_carried_gc - 1
    { b26_carried_gc < 0:
        ~ b26_carried_gc = 0
    }
    { b26_carried_gc > 50:
        ~ b26_carried_gc = 50
    }
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ b26_carried_gc = b26_carried_gc + 1
    { b26_carried_gc < 0:
        ~ b26_carried_gc = 0
    }
    { b26_carried_gc > 50:
        ~ b26_carried_gc = 50
    }
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ b26_carried_gc = b26_carried_gc + 5
    { b26_carried_gc < 0:
        ~ b26_carried_gc = 0
    }
    { b26_carried_gc > 50:
        ~ b26_carried_gc = 50
    }
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
{ b26_fresh_gc == 0:
    ~ b26_fresh_gc = roll_rnt() + 20
}
~ gold = 0
~ temp total_gc_vet = b26_carried_gc + b26_fresh_gc
{ total_gc_vet > 50:
    ~ total_gc_vet = 50
}
~ temp gold_gain_vet = b26_gain_gold(total_gc_vet)
{ (b26_carried_gc + b26_fresh_gc) != b26_vet_pouch_raw:
    ~ b26_vet_pouch_raw = b26_carried_gc + b26_fresh_gc
    {""}**Pouch +{gold_gain_vet} Gold Crowns (carried {b26_carried_gc} Gold Crowns + fresh roll {b26_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**
}
-> vet_disc
- (vet_disc)
~ b26_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b26_has_gm(GrandWeaponmastery) == 0:
    ~ b26_gwm = ()
    ~ b26_gwm_undo1 = ()
    ~ b26_gwm_undo2 = ()
    ~ b26_gwm_undo3 = ()
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
}
{ LIST_COUNT(grand_master) >= b26_disc_quota:
    -> vet_disc_review
}
{""}**Veteran: choose {b26_disc_quota} Grand Master Disciplines (5 carried + {b26_wiz_completions} new, one per completed adventure). ({b26_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
{ b26_rank_level >= 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b26_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b26_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b26_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b26_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ { page == 0 and not b26_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b26_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b26_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b26_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b26_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b26_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b26_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b26_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b26_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b26_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b26_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b26_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b26_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b26_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b26_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b26_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b26_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b26_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b26_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b26_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b26_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b26_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b26_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b26_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b26_has_gm(Astrology) } [Astrology] **Astrology** -> b26_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b26_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b26_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b26_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b26_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b26_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b26_learn_gm(Bardsmanship) -> vet_disc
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
+ { b26_gm_can_undo(b26_disc_quota) == 1 } [Undo last] **Undo last** -> b26_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b26_sync_new_discs()
{ b26_rank_level >= 10:
{""}**Picked {b26_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Knight.**
}
{ b26_rank_level == 9:
{""}**Picked {b26_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**
}
{ b26_rank_level == 8:
{""}**Picked {b26_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**
}
{ b26_rank_level == 7:
{""}**Picked {b26_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**
}
{ b26_rank_level <= 6:
{""}**Picked {b26_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**
}
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b26_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b26_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b26_gwm = ()
    ~ b26_gwm_undo1 = ()
    ~ b26_gwm_undo2 = ()
    ~ b26_gwm_undo3 = ()
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b26_gwm) >= b26_gwm_quota:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose {b26_gwm_quota} weapons (1 Senior mastery + {b26_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b26_gwm_quota - LIST_COUNT(b26_gwm)} left.) Picked: {b26_gwm}.**
+ { wm_page == 0 and not (b26_gwm ? GWM_Axe) } [Axe] **Axe** -> b26_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_Sword) } [Sword] **Sword** -> b26_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b26_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b26_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_Mace) } [Mace] **Mace** -> b26_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b26_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Spear) } [Spear] **Spear** -> b26_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b26_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b26_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b26_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b26_gwm_can_undo(b26_gwm_quota) == 1 } [Undo last] **Undo last** -> b26_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery {b26_gwm_quota}: {b26_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b26_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b26_kai_weapon = "Spawnsmite"
    ~ b26_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b26_kai_weapon = "Alema"
    ~ b26_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b26_kai_weapon = "Magnara"
    ~ b26_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b26_kai_weapon = "Sunstrike"
    ~ b26_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b26_kai_weapon = "Kaistar"
    ~ b26_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b26_kai_weapon = "Valiance"
    ~ b26_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b26_kai_weapon = "Ulnarias"
    ~ b26_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b26_kai_weapon = "Raumas"
    ~ b26_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b26_kai_weapon = "Illuminatus"
    ~ b26_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b26_kai_weapon = "Firefall"
    ~ b26_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b26_kai_weapon_type} {b26_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b26_kai_weapon = ""
    ~ b26_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b26_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b26_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b26_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b26_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b26_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b26_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b26_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b26_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b26_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b26_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b26_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b26_has_bow == 1 or b26_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b26_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b26_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b26_has_quiver = 1
    ~ b26_arrows = 6
    -> vet_pack_rope
+ [No Quiver] **No Quiver** ->
    ~ b26_has_quiver = 0
    ~ b26_arrows = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_bow
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b26_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b26_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b26_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_quiver
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b26_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b26_has_flute = 1
    -> vet_pack_laumspur
+ [No Flute] **No Flute** ->
    ~ b26_has_flute = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion doses? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (b26_laumspur_potions > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    ~ b26_laumspur_potions = 1
    -> vet_meals
+ [No Laumspur] **No Laumspur** ->
    ~ b26_laumspur_potions = 0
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
~ b26_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and b26_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b26_has_bow == 1 and b26_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b26_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b26_has_bow}. Arrows {b26_arrows}. Kai Weapon {b26_kai_weapon_type} {b26_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b26_special_count()} incl. toggles). Flute {b26_has_flute}.**
{ b26_rank_level >= 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b26_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b26_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b26_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b26_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b26_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b26_special_count()} incl. toggles), Weapons {weapons}, Bow {b26_has_bow}, Arrows {b26_arrows}. Laumspur potion doses {b26_laumspur_potions}. Flute {b26_has_flute}. Kai Weapon {b26_kai_weapon_type} {b26_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**
{""}**Improved disciplines recorded (flags only, no mechanical effects): Animal Mastery {b26_imp_animal_mastery}, Assimilance {b26_imp_assimilance}, Astrology {b26_imp_astrology}, Herbmastery {b26_imp_herbmastery}, Elementalism {b26_imp_elementalism}, Bardsmanship {b26_imp_bardsmanship}, Grand Weaponmastery {b26_imp_grand_weaponmastery}, Grand Pathsmanship {b26_imp_grand_pathsmanship}, Deliverance {b26_imp_deliverance}, Telegnosis {b26_imp_telegnosis}, Grand Huntmastery {b26_imp_grand_huntmastery}, Kai Surge {b26_imp_kai_surge}, Kai Screen {b26_imp_kai_screen}, Magi Magic {b26_imp_magi_magic}, Grand Nexus {b26_imp_grand_nexus}, Kai Alchemy {b26_imp_kai_alchemy}.**
{ b26_rank_level >= 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b26_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b26_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b26_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b26_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
->->

// Senior creation in print order (gamerulz stats -> discplnz 5-of-16 ->
// GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo slots above the New
// quotas serve the Veteran quotas. Pouch credited via b26_gain_gold
// from gold = 0 (entry + reroll assign-over).
=== new_character_new ===
~ b26_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = 0
~ b26_gain_gold(roll_rnt() + 20)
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
    ~ b26_gain_gold(roll_rnt() + 20)
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ [Back to stats] **Back to stats** -> stats_stage
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b26_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b26_kai_name = ""
{ kai_name_pre == 0:
    ~ b26_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b26_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b26_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b26_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b26_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b26_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b26_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b26_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b26_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b26_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b26_kai_name = b26_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b26_kai_name = b26_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b26_kai_name = b26_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b26_kai_name = b26_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b26_kai_name = b26_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b26_kai_name = b26_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b26_kai_name = b26_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b26_kai_name = b26_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b26_kai_name = b26_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b26_kai_name = b26_kai_name + "Shield"
}
{""}**Your Kai name is {b26_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b26_kai_name = "your own Kai name"
    -> pick
+ [Back to name choices] **Back to name choices** -> name_stage
- (pick)
~ b26_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b26_has_gm(GrandWeaponmastery) == 0:
    ~ b26_gwm = ()
    ~ b26_gwm_undo1 = ()
    ~ b26_gwm_undo2 = ()
    ~ b26_gwm_undo3 = ()
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b26_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b26_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b26_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b26_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b26_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b26_learn_gm(Deliverance) -> pick
+ { page == 0 and not b26_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b26_learn_gm(Assimilance) -> pick
+ { page == 1 and not b26_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b26_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b26_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b26_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b26_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b26_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b26_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b26_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b26_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b26_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b26_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b26_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b26_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b26_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b26_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b26_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b26_has_gm(Astrology) } [Astrology] **Astrology** -> b26_learn_gm(Astrology) -> pick
+ { page == 3 and not b26_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b26_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b26_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b26_learn_gm(Elementalism) -> pick
+ { page == 3 and not b26_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b26_learn_gm(Bardsmanship) -> pick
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
+ { b26_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b26_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b26_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b26_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b26_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b26_gwm = ()
    ~ b26_gwm_undo1 = ()
    ~ b26_gwm_undo2 = ()
    ~ b26_gwm_undo3 = ()
    ~ b26_gwm_undo4 = ()
    ~ b26_gwm_undo5 = ()
    ~ b26_gwm_undo6 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b26_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b26_gwm)} left.) Picked: {b26_gwm}.**
+ { wm_page == 0 and not (b26_gwm ? GWM_Axe) } [Axe] **Axe** -> b26_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_Sword) } [Sword] **Sword** -> b26_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b26_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b26_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b26_gwm ? GWM_Mace) } [Mace] **Mace** -> b26_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b26_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Spear) } [Spear] **Spear** -> b26_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b26_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b26_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b26_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b26_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b26_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b26_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b26_reset_gear()
~ b26_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b26_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b26_has_bow}. Arrows {b26_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Broadsword) and b26_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b26_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b26_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b26_has_quiver = 1
    ~ b26_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b26_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b26_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b26_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b26_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b26_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b26_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b26_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b26_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b26_laumspur_potions == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ b26_laumspur_potions = 1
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
    ~ b26_kai_weapon = "Spawnsmite"
    ~ b26_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b26_kai_weapon = "Alema"
    ~ b26_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b26_kai_weapon = "Magnara"
    ~ b26_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b26_kai_weapon = "Sunstrike"
    ~ b26_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b26_kai_weapon = "Kaistar"
    ~ b26_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b26_kai_weapon = "Valiance"
    ~ b26_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b26_kai_weapon = "Ulnarias"
    ~ b26_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b26_kai_weapon = "Raumas"
    ~ b26_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b26_kai_weapon = "Illuminatus"
    ~ b26_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b26_kai_weapon = "Firefall"
    ~ b26_kai_weapon_type = "Broadsword"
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
{""}**Kai Weapon: {b26_kai_weapon_type} {b26_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b26_kai_weapon = ""
    ~ b26_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b26_kai_weapon = ""
~ b26_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b26_kai_weapon = "Spawnsmite"
    ~ b26_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b26_kai_weapon = "Alema"
    ~ b26_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b26_kai_weapon = "Magnara"
    ~ b26_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b26_kai_weapon = "Sunstrike"
    ~ b26_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b26_kai_weapon = "Kaistar"
    ~ b26_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b26_kai_weapon = "Valiance"
    ~ b26_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b26_kai_weapon = "Ulnarias"
    ~ b26_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b26_kai_weapon = "Raumas"
    ~ b26_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b26_kai_weapon = "Illuminatus"
    ~ b26_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b26_kai_weapon = "Firefall"
    ~ b26_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b26_kai_weapon_type} {b26_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and b26_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b26_has_bow == 1 and b26_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b26_special_count()} incl. toggles), Weapons {weapons}, Bow {b26_has_bow}, Arrows {b26_arrows}, Flute {b26_has_flute}, Kai Weapon {b26_kai_weapon_type} {b26_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b26_gwm}. Kai name {b26_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
// P3 WIZARD END
