// === Book 27 rules.ink — P2 mechanics (see decisions.log p2-*) ===
// B27 P2 re-derived from Vampirium source Dec 11 (equipmnt/gamerulz/
// levels/discplnz/imprvdsc + sect maintexts; predecessor logic
// mirrored from Book 26 P2, all values B27-censused): rank contract
// b27_rank_level (Senior5/Superior6/Sentinel7/Defender8/Guardian9/
// SunKnight10/SunLord11; P3 wizard sets 5-11 per ruling A, P2 gates
// read the helpers only, printed "or higher" = >= and
// named-rank-alone == per ruling D), Grand Master discipline toggles
// via b27_has_gm over the grand_master LIST (P3 wizard-synced),
// improved-discipline flags-only per ruling D (b27_imp_* VARs, no
// sect/combat readers at P2), single Gold-Crown pouch cap 50 on the
// shared `gold` VAR (ruling B: Ren converted 10:1 at pay points --
// robe prices sects2/181/258/343 gate+pay, bridge toll sects159/133/241/280, loot Ren sects80/311 gained as GC equivalents; sects80/311
// census = free loot, NO buy/sell prices anywhere in source),
// meal helper b27_require_meal (Grand Huntmastery-exempt forced
// meals x8 sects20/27/31/128/291/314/322/327, all -3 starve; census:
// every forced meal carries the GH exemption sentence, so no
// no-exemption variant exists), B27 item toggles wired into
// pack_used / b27_special_count / lose pools (Backpack: Red Key,
// Poghlam, Rope, Laumspur doses, Klorva doses, Omaldro doses;
// Special counted: Claw of Naar, Siyenese Compass, Gold Talisman,
// Eye of Lhaz, Quiver, Kai Weapon; Special cap-exempt: Tiger Ring
// per sect120 print), Claw-of-Naar Kai-Weapon-bonus penalty state
// b27_claw_kai_penalty (setter per sects46/122/248/323; P5 combat
// applies it to the Kai Weapon bonus, P2 records state only).
// Bow firing gates/spends coded at P4 (legs kept open at P2);
// wizard (grand_master, b27_gwm, Kai Weapon, kit toggles incl.
// b27_has_rope/b27_has_bow/b27_has_quiver/pouch, rank level) is
// P3-owned; combat clone is P5-owned (placeholder tunnel kept).

// Grand Master discipline pool (16 names identical to Book 26 per
// parent-verified facts; P3 wizard writes grand_master).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship
VAR grand_master = ()

=== function b27_has_gm(d) ===
~ return grand_master ? d

// Rank level VAR (levels.htm order: Senior 5 discs / Superior 6 /
// Sentinel 7 / Defender 8 / Guardian 9 / Sun Knight 10 / Sun Lord
// 11; P3 wizard sets the VAR per ruling A ladder 5-11). P2 gates
// read these helpers with printed semantics per ruling D.
VAR b27_rank_level = 5

=== function b27_is_superior() ===
// Superior-or-higher helper (rank level >= 6). Reader: sect261
// Assimilance leg ("Kai Grand Master Superior or higher" print).
{ b27_rank_level >= 6:
    ~ return 1
}
~ return 0

=== function b27_is_sentinel() ===
// Sentinel-or-higher helper (rank level >= 7). Readers: sect240
// Elementalism leg, sect272 Grand Pathsmanship leg (both prints
// "or higher"); RNT rank mods at sects56/69/92/266 read the VAR
// inline (+1 per rank above Grand Sentinel).
{ b27_rank_level >= 7:
    ~ return 1
}
~ return 0

=== function b27_is_defender() ===
// Defender-or-higher helper (rank level >= 8). Reader: sect261
// Elementalism leg ("Kai Grand Defender or higher" print).
{ b27_rank_level >= 8:
    ~ return 1
}
~ return 0

=== function b27_is_guardian() ===
// Guardian-or-higher helper (rank level >= 9). Readers: sects22/
// 290 Kai-surge leg, sect317 Magi-magic leg ("or higher" prints);
// RNT rank mod sect224 reads the VAR inline (baseline Guardian).
{ b27_rank_level >= 9:
    ~ return 1
}
~ return 0

=== function b27_is_sun_lord() ===
// Sun Lord helper (rank level == 11 exactly; ruling D
// named-rank-alone prints at sects22/23/115/290/318 carry no
// "or higher", and 11 is the maximum attainable rank at B27
// start per ruling A, so == and >= coincide on reachable states).
{ b27_rank_level == 11:
    ~ return 1
}
~ return 0

// ---------- P2: Grand Weaponmastery weapon types (P3 wizard sets) ----------
LIST B27GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b27_gwm = ()

=== function b27_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (sect54 RNT +5 mod prints
// "Grand Weaponmastery with Bow"; proficiency, not mere GWM).
{ b27_has_gm(GrandWeaponmastery) == 1 and b27_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

=== function b27_gwm_with_kai_type() ===
// Interface for the P5 combat clone (Grand Weaponmastery held for
// the wielded Kai Weapon TYPE; Short Sword mastery counts for a
// Sword-type Kai Weapon). No P2 sect reader (sect54 reads the Bow
// form above); declared so the P3 wizard/P5 clone share one form.
{ b27_has_gm(GrandWeaponmastery) == 0:
    ~ return 0
}
{ b27_kai_weapon_type == "Axe" and b27_gwm ? GWM_Axe:
    ~ return 1
}
{ b27_kai_weapon_type == "Sword" and b27_gwm ? GWM_Sword:
    ~ return 1
}
{ b27_kai_weapon_type == "Sword" and b27_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b27_kai_weapon_type == "Broadsword" and b27_gwm ? GWM_Broadsword:
    ~ return 1
}
~ return 0

// ---------- P2(B27): state VARs (wizard-set at P3 where noted) ----------
VAR b27_kai_weapon = "" // Kai Weapon name (equipmnt table; empty = none held); P3 wizard choice, P2 reader sect106 Magnara gate, P5 named-trigger readers
VAR b27_kai_weapon_type = "" // Kai Weapon type Axe/Sword/Broadsword; P3 wizard choice
VAR b27_has_bow = 0 // Bow held (Weapons-list adjunct, counts in b27_weapons_total); P3 kit / sect311 loot; firing spends P4 (helpers below)
VAR b27_arrows = 0 // Arrows held (Quiver starts with 6 per equipmnt); sect311 loot +5 (no Quiver in that list -- quiver rule P4), sect131 erase-half
VAR b27_has_quiver = 0 // Quiver (Special Item per equipmnt kit print; counted in b27_special_count); P3 kit only at P2
VAR b27_imp_grand_weaponmastery = 0 // Improved-discipline flag only (ruling D; P3 wizard sync writes, no P2 readers)
VAR b27_imp_animal_mastery = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_deliverance = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_assimilance = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_grand_huntmastery = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_grand_pathsmanship = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_kai_surge = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_kai_screen = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_grand_nexus = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_telegnosis = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_magi_magic = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_kai_alchemy = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_astrology = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_herbmastery = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_elementalism = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
VAR b27_imp_bardsmanship = 0 // Improved-discipline flag only (ruling D; P3 sync, no P2 readers)
// Backpack toggles (1 pack slot each; wired into pack_used/lose pools):
VAR b27_has_red_key = 0 // P2(B27): Red Key (Backpack; take sect76 optional; gate sect86 ->166; retained after use at sect166 -- source states no erase)
VAR b27_has_poghlam = 0 // P2(B27): Poghlam (Backpack powder, 1 dose; take sect76 optional; gate sect117 ->175; drunk sects5/175 restore 4 END, consumed)
VAR b27_has_rope = 0 // P2(B27): Rope (Backpack; P3 kit choice per equipmnt; sect80 loot; no possession gate in B27 source -- rope legs are NPC rangers)
VAR b27_has_flute = 0 // P3(B27): Flute (Backpack kit item per equipmnt; no B27 sect reader -- state recorded + pack-counted, B26 kit pattern)
VAR b27_laumspur_potions = 0 // P2(B27): Laumspur doses (1 pack slot while >0; kit 1 dose P3, gain sect311 +3; each dose restores 4 END after combat per equipmnt/sect311)
VAR b27_klorva_doses = 0 // P2(B27): Klorva doses (1 pack slot while >0; pick sect205, 1 dose; restores 6 END when swallowed per sect205)
VAR b27_omaldro_doses = 0 // P2(B27): Omaldro doses (1 pack slot while >0; pick sect305, 1 dose; swallowed: CS+2 for one combat per sect305, reader P5)
VAR b27_omaldro_active = 0 // P2(B27): Omaldro swallowed for the next combat (set by b27_swallow_omaldro, P5 combat reader/clearer; +2 CS)
// Special toggles (counted in b27_special_count; cap 12):
VAR b27_has_claw_of_naar = 0 // P2(B27): Claw of Naar (Special; record sects103/228 pair or sect246 restore, discard-if-max; erased sect72)
VAR b27_has_siyenese_compass = 0 // P2(B27): Siyenese Compass (Special; record sects103/228 pair, discard-if-max; retained after Claw loss sect72)
VAR b27_has_gold_talisman = 0 // P2(B27): Gold Talisman (Special, worn on cord; optional take sect80; gate sect207 ->87)
VAR b27_has_eye_of_lhaz = 0 // P2(B27): Eye of Lhaz (Special per sect130 gate print; NO acquisition in B27 maintext -- mentioned sect130 only; P3 wizard does not grant it, reset clears it)
VAR b27_has_tiger_ring = 0 // P2(B27): Tiger Ring (Special worn; forced record sect120 CAP-EXEMPT per print need-not-discard -- excluded from b27_special_count and the discard pool; gate sect207 ->320)
VAR b27_claw_kai_penalty = 0 // P2(B27): permanent Kai Weapon COMBAT SKILL bonus reduction from Claw strikes (setter per sect46=2/122=1/248=1/323=2; P5 combat applies to the Kai Weapon bonus; at most one sect visitable per run, setter form -- see decisions.log p2-claw)
VAR b27_last_starve = 3 // P2(B27): actual END lost on last starved meal (sect-side print)
VAR b27_lost_item = "" // P2(B27): item name set by lose helpers (sect-side loud prints)
VAR b27_lost_count = 0 // P2(B27): choice-erase tunnel counter (sect72 lose tunnel; reset at tunnel entry)
VAR b27_robe_price = 0 // P2(B27): robe full price in GC set on the afford legs sects2=15/181=12/258=12/343=16, paid at sects218/286 (predecessor-dependent amount, single destination knot sect286)
VAR b27_loot80_page = 0 // P2(B27): sect80 loot tunnel page (0 weapons+gold / 1 backpack+special+meals; visibility paging keeps <=7 choices visible)
VAR b27_loot311_page = 0 // P2(B27): sect311 loot tunnel page (0 weapons / 1 doses+meals+arrows+gold)
// Loot one-shot flags (sect-coded tunnels fire once each):
VAR b27_took80_gc = 0 // P2(B27): sect80 Ren->GC gain flag
VAR b27_took80_meals = 0 // P2(B27): sect80 Meals gain flag
VAR b27_took311_gc = 0 // P2(B27): sect311 Ren->GC gain flag
VAR b27_took311_meals = 0 // P2(B27): sect311 Meals gain flag
VAR b27_took311_arrows = 0 // P2(B27): sect311 Arrows gain flag
VAR b27_took311_laumspur = 0 // P2(B27): sect311 Laumspur doses gain flag

// ---------- P2(B27): dose slot counts (1 slot per potion set while >0) ----------
// Hand-owned sole copy (no template generates this P2 region;
// presence locked in enrich_p6, R2 ownership note).
=== function b27_laumspur_potion_slots() ===
{ b27_laumspur_potions > 0:
    ~ return 1
}
~ return 0

=== function b27_klorva_slots() ===
{ b27_klorva_doses > 0:
    ~ return 1
}
~ return 0

=== function b27_omaldro_slots() ===
{ b27_omaldro_doses > 0:
    ~ return 1
}
~ return 0

// ---------- Toolkit-required pack interfaces (P2 counts) ----------
// Per-book Backpack toggles + dose slots join the shared toolkit
// pack + meals; cap via pack_cap (P3 wizard sets 10).
=== function pack_used() ===
// Tail terms: Backpack toggles (Red Key/Poghlam/Rope/Flute) + Laumspur slot + Klorva slot + Omaldro slot -- comment must never sit mid-expression (Ink // truncates the line).
~ return LIST_COUNT(pack) + meals + b27_has_red_key + b27_has_poghlam + b27_has_rope + b27_has_flute + b27_laumspur_potion_slots() + b27_klorva_slots() + b27_omaldro_slots()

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

=== function b27_weapons_total() ===
// P2: 2-weapon cap counts the Bow alongside LIST weapons
// (Kai Weapon sits outside the 2-weapon cap -- excluded).
~ return LIST_COUNT(weapons) + b27_has_bow

// ---------- P4(B27): Bow firing helpers (equipmnt quiver+arrow
// rule; strict gates/spends coded in enrich_p4) ----------
=== function b27_bow_held() ===
{ b27_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b27_use_arrow() ===
{ b27_bow_held() == 0:
    ~ return 0
}
{ b27_arrows > 0:
    ~ b27_arrows = b27_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2(B27): Special Items held count (cap 12) ----------
=== function b27_special_count() ===
// P2(B27): Special Items held count (toolkit special LIST + per-book
// Special toggles). The toolkit Map token is excluded (a Map is not
// a Special Item). Tiger Ring is EXCLUDED (sect120 record print is
// cap-exempt: need not discard any other Special Item in its favour).
~ temp sc27 = LIST_COUNT(special)
{ special ? Map:
    ~ sc27 = sc27 - 1
}
{ b27_has_quiver == 1:
    ~ sc27 = sc27 + 1
}
{ b27_has_claw_of_naar == 1:
    ~ sc27 = sc27 + 1
}
{ b27_has_siyenese_compass == 1:
    ~ sc27 = sc27 + 1
}
{ b27_has_gold_talisman == 1:
    ~ sc27 = sc27 + 1
}
{ b27_has_eye_of_lhaz == 1:
    ~ sc27 = sc27 + 1
}
{ b27_kai_weapon != "":
    ~ sc27 = sc27 + 1
}
~ return sc27

// ---------- P2(B27): gold pouch helpers (ruling B; cap 50) ----------
=== function b27_gain_gold(n) ===
// Gain up to n Gold Crowns (cap 50); returns actual gained.
~ temp before27 = gold
~ gold = gold + n
{ gold > 50:
    ~ gold = 50
}
{ gold < 0:
    ~ gold = 0
}
~ return gold - before27

=== function b27_pay_gold(n) ===
// Pay up to n Gold Crowns (floor 0); returns actual paid.
~ temp before27p = gold
~ gold = gold - n
{ gold < 0:
    ~ gold = 0
}
{ gold > 50:
    ~ gold = 50
}
~ return before27p - gold

// ---------- P2(B27): meal structure (GH-exempt forced meals) ----------
=== function b27_require_meal() ===
// Grand Huntmastery hunt (return 2, no meal eaten) -> carried
// Meal (1) -> starve -3 END (0, actual delta in b27_last_starve).
// B27 census (p2-meals): exactly 8 forced-meal sects carry the
// "unless you possess Grand Huntmastery" sentence (sects20/27/31/
// 128/291/314/322/327, all lose 3), terrain-agnostic, so no
// no-exemption variant exists.
{ lw_dead == 1:
    ~ return 0
}
{ b27_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b27_last_starve = 3
- else:
    ~ b27_last_starve = lw_end
}
~ lw_end = lw_end - b27_last_starve
~ check_death()
~ return 0

// ---------- P2(B27): potion dose helpers (use after injury/combat) ----------
=== function b27_drink_laumspur_potion() ===
// Swallow 1 Laumspur dose (+4 END capped, per equipmnt kit print
// and sect311 dose print); returns actual healed (0 if none/dead/
// full). Sect-side P5 post-combat tunnel is the caller.
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b27_laumspur_potions <= 0:
    ~ return 0
}
~ temp heal27 = lw_end + 4
{ heal27 > lw_end_max:
    ~ heal27 = lw_end_max
}
~ temp healed27 = heal27 - lw_end
~ lw_end = heal27
~ b27_laumspur_potions = b27_laumspur_potions - 1
~ return healed27

=== function b27_drink_klorva() ===
// Swallow 1 Klorva dose (+6 END capped, per sect205 print);
// returns actual healed (0 if none/dead/full).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b27_klorva_doses <= 0:
    ~ return 0
}
~ temp heal27k = lw_end + 6
{ heal27k > lw_end_max:
    ~ heal27k = lw_end_max
}
~ temp healed27k = heal27k - lw_end
~ lw_end = heal27k
~ b27_klorva_doses = b27_klorva_doses - 1
~ return healed27k

=== function b27_swallow_omaldro() ===
// Swallow 1 Omaldro dose (sect305 print: COMBAT SKILL +2 for the
// duration of one combat); sets b27_omaldro_active for the P5
// combat reader (cleared after that combat). Returns 1 if
// swallowed, 0 if none/dead/already active.
{ lw_dead == 1:
    ~ return 0
}
{ b27_omaldro_doses <= 0:
    ~ return 0
}
{ b27_omaldro_active == 1:
    ~ return 0
}
~ b27_omaldro_doses = b27_omaldro_doses - 1
~ b27_omaldro_active = 1
~ return 1

// ---------- P2(B27): deterministic lose pools (hybrid toggle pack) ----------
// Chart order is not recorded by the hybrid LIST+toggle pack, so
// positional losses resolve in this fixed deterministic order
// (predecessor ruling); the player-choice loss (sect72) uses a
// choice tunnel instead.
=== function b27_lose_one_weapon() ===
// Deterministic first-held hand Weapon by Armory precedence
// (robes sects45/83 "erase 1 Weapon" -- which Weapon is unstated
// in source); sets b27_lost_item. Pool: 9 LIST hand Weapons by
// precedence, then Bow last. Kai Weapon excluded.
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b27_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b27_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b27_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b27_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b27_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b27_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b27_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b27_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b27_lost_item = "Bone Sword"
    ~ return 1
}
{ b27_has_bow == 1:
    ~ b27_has_bow = 0
    ~ b27_lost_item = "Bow"
    ~ return 1
}
~ b27_lost_item = ""
~ return 0

=== function b27_lose_last_pack_item() ===
// Deterministic last-held Backpack item (reverse of the B27-live
// toggle order, then generic pack LIST, then Meals). Readers:
// robes sects45/83 (erase 1 Backpack Item), sects9/48 erase-all
// loop. Sets b27_lost_item; returns 1/0. Dose counters clear as
// one slot (predecessor 1-slot ruling).
{ b27_omaldro_doses > 0:
    ~ b27_omaldro_doses = 0
    ~ b27_omaldro_active = 0
    ~ b27_lost_item = "Omaldro"
    ~ return 1
}
{ b27_klorva_doses > 0:
    ~ b27_klorva_doses = 0
    ~ b27_lost_item = "Klorva"
    ~ return 1
}
{ b27_laumspur_potions > 0:
    ~ b27_laumspur_potions = 0
    ~ b27_lost_item = "Potions of Laumspur"
    ~ return 1
}
{ b27_has_flute == 1:
    ~ b27_has_flute = 0
    ~ b27_lost_item = "Flute"
    ~ return 1
}
{ b27_has_rope == 1:
    ~ b27_has_rope = 0
    ~ b27_lost_item = "Rope"
    ~ return 1
}
{ b27_has_poghlam == 1:
    ~ b27_has_poghlam = 0
    ~ b27_lost_item = "Poghlam"
    ~ return 1
}
{ b27_has_red_key == 1:
    ~ b27_has_red_key = 0
    ~ b27_lost_item = "Red Key"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b27_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b27_lost_item = "Meal"
    ~ return 1
}
~ b27_lost_item = ""
~ return 0

=== function b27_lose_second_pack_item() ===
// Deterministic second-held Backpack item (sect52 "erase the
// second item recorded" -- chart order is unrecorded in the
// hybrid pack, so a fixed precedence walk stands in: Red Key,
// Poghlam, Rope, Flute, Laumspur, Klorva, Omaldro, generic PackGear,
// Meal; the second held entry is erased (R2: when just one
// entry is carried nothing is erased -- no second item exists).
// R3: Meals/generic PackGear walk per unit (pack_used slot model),
// so a lone multi-unit category can itself hold the second item.
// Sets b27_lost_item; returns 1/0.
~ temp pos27 = 0
{ b27_has_red_key == 1:
    ~ pos27 = pos27 + 1
    { pos27 == 2:
        ~ b27_has_red_key = 0
        ~ b27_lost_item = "Red Key"
        ~ return 1
    }
}
{ b27_has_poghlam == 1:
    ~ pos27 = pos27 + 1
    { pos27 == 2:
        ~ b27_has_poghlam = 0
        ~ b27_lost_item = "Poghlam"
        ~ return 1
    }
}
{ b27_has_rope == 1:
    ~ pos27 = pos27 + 1
    { pos27 == 2:
        ~ b27_has_rope = 0
        ~ b27_lost_item = "Rope"
        ~ return 1
    }
}
{ b27_has_flute == 1:
    ~ pos27 = pos27 + 1
    { pos27 == 2:
        ~ b27_has_flute = 0
        ~ b27_lost_item = "Flute"
        ~ return 1
    }
}
{ b27_laumspur_potions > 0:
    ~ pos27 = pos27 + 1
    { pos27 == 2:
        ~ b27_laumspur_potions = 0
        ~ b27_lost_item = "Potions of Laumspur"
        ~ return 1
    }
}
{ b27_klorva_doses > 0:
    ~ pos27 = pos27 + 1
    { pos27 == 2:
        ~ b27_klorva_doses = 0
        ~ b27_lost_item = "Klorva"
        ~ return 1
    }
}
{ b27_omaldro_doses > 0:
    ~ pos27 = pos27 + 1
    { pos27 == 2:
        ~ b27_omaldro_doses = 0
        ~ b27_omaldro_active = 0
        ~ b27_lost_item = "Omaldro"
        ~ return 1
    }
}
{ LIST_COUNT(pack) > 0:
    ~ pos27 = pos27 + LIST_COUNT(pack)
    { pos27 == 2:
        ~ temp rm27 = remove_one_pack_item()
        ~ b27_lost_item = "Backpack Item"
        ~ return 1
    }
}
{ meals > 0:
    ~ pos27 = pos27 + meals
    { pos27 == 2:
        ~ meals = meals - 1
        ~ b27_lost_item = "Meal"
        ~ return 1
    }
}
~ b27_lost_item = ""
~ return 0

=== function b27_lose_one_special() ===
// Deterministic first-held discardable Special by fixed
// precedence (discard-if-max pool for Claw/Compass records);
// sets b27_lost_item. Excludes the Tiger Ring (cap-exempt worn
// ring) and the Kai Weapon (never discarded).
{ b27_has_siyenese_compass == 1:
    ~ b27_has_siyenese_compass = 0
    ~ b27_lost_item = "Siyenese Compass"
    ~ return 1
}
{ b27_has_gold_talisman == 1:
    ~ b27_has_gold_talisman = 0
    ~ b27_lost_item = "Gold Talisman"
    ~ return 1
}
{ b27_has_eye_of_lhaz == 1:
    ~ b27_has_eye_of_lhaz = 0
    ~ b27_lost_item = "Eye of Lhaz"
    ~ return 1
}
{ b27_has_claw_of_naar == 1:
    ~ b27_has_claw_of_naar = 0
    ~ b27_lost_item = "Claw of Naar"
    ~ return 1
}
{ b27_has_quiver == 1:
    ~ b27_has_quiver = 0
    ~ b27_arrows = 0
    ~ b27_lost_item = "Quiver"
    ~ return 1
}
~ b27_lost_item = ""
~ return 0

=== function b27_has_losable_pack_item() ===
// 1 if any Backpack item is losable (sect72 forced-loss tunnel
// gates its leave leg on == 0; sects9/48 erase-all loop).
{ b27_has_red_key == 1:
    ~ return 1
}
{ b27_has_poghlam == 1:
    ~ return 1
}
{ b27_has_rope == 1:
    ~ return 1
}
{ b27_has_flute == 1:
    ~ return 1
}
{ b27_laumspur_potions > 0:
    ~ return 1
}
{ b27_klorva_doses > 0:
    ~ return 1
}
{ b27_omaldro_doses > 0:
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
// ---------- P5(B27): combat clone (replaces the P0 placeholder) ----------
// Lean B27 clone mirroring the B26 pattern (sect-side setters before
// the call, b27_clear_combat_flags at every exit, b27_win_rounds
// recorded at exit for caller routing). B27-live readers only:
// psychic immunity F1 (immune_mb arg) + F3 (b27_kai_immune setter),
// flat CS mod (b27_combat_cs_mod setter, companion sects37/186/297
// +2), named Kai deltas over the +5 base (b27_kai_named_delta
// setters: Ulnarias +4 sects97/315, Raumas +1 sect126, Valiance +3
// sect270), Claw of Naar permanent Kai-bonus penalty
// (b27_claw_kai_penalty setter sects46/122/248/323, read on the Kai
// term below), Omaldro +2 for one combat (b27_omaldro_active,
// swallowed via the pre-combat offer tunnel, cleared at exits),
// Grand Weaponmastery +5 / retained bare-handed cancel (no retained
// numeric term in B27 frontmatter), Kai-surge toggle +8 / GM
// Mindblast +4 / retained Psi-surge +4 / retained Mindblast +2
// (B26 priority form), Deliverance +20 once per adventure, and the
// post-combat Laumspur Potion tunnel (B27 doses, not toolkit Herbs).

VAR b27_kai_immune = 0 // P5(B27): enemy immune to ALL psychic forms this combat (F3 setter sect338; cleared at combat exits)
VAR b27_kai_named_delta = 0 // P5(B27): named Kai Weapon trigger extra over the +5 base (Ulnarias +4 / Raumas +1 / Valiance +3; sect-side conditional setters, cleared at combat exits)
VAR b27_combat_cs_mod = 0 // P5(B27): sect-side flat CS mod this combat (companion sects37/186/297 = 2; cleared at combat exits)
VAR b27_win_rounds = 0 // P5(B27): kill round recorded at clone exit (win-rounds caller legs read it after return; reset at clone entry, NOT cleared at exits)
VAR b27_kai_surge = 0 // P5(B27): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at combat exits)
VAR b27_kai_bonus = 8 // P5(B27): Kai-surge CS bonus (discplnz +8)
VAR b27_kai_cost = 1 // P5(B27): Kai-surge ENDURANCE cost per round (discplnz 1)
VAR b27_deliverance_used = 0 // P5(B27): Deliverance +20 emergency heal spent this adventure (discplnz once per 20 days; B26 once-per-adventure form; cleared at creation resets)

=== function b27_clear_combat_flags() ===
~ b27_kai_immune = 0
~ b27_kai_named_delta = 0
~ b27_combat_cs_mod = 0
~ b27_omaldro_active = 0
~ b27_kai_surge = 0
~ b27_kai_bonus = 8
~ b27_kai_cost = 1
~ return 1

=== function b27_kai_active(immune_mb) ===
// Kai-surge +8 toggle: GM KaiSurge held (toggle set at clone entry),
// END>6, enemy not F3-immune. The F1 immune_mb arg does NOT block
// Kai-surge ("but not Kai-surge").
{ b27_kai_surge == 0:
    ~ return 0
}
{ b27_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b27_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b27_psi_active(immune_mb) ===
// Retained Psi-surge (+4, cost 2/round in the clone): stacks with
// Kai-surge; when Kai-surge is inactive the GM Mindblast fallback
// (+4 free) keeps precedence (B26 form). Blocked by F3 immunity;
// F1 immune_mb leaves Psi-surge open.
{ b27_kai_immune == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b27_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b27_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b27_bonus_psychic(immune_mb) ===
// Priority (B26 clone form): Kai-surge toggle +8 AND retained
// Psi-surge +4 stack; else GM Kai-surge Mindblast +4 free (lesser
// form, exclusive with Kai-surge); else retained Psi-surge +4;
// else retained Mindblast +2 free (all Grand Masters retain the
// basic discipline). Surges need END>6; F3 kai_immune blocks every
// form; immune_mb blocks Mindblast forms only (GM +4 branch and
// retained +2 branch test it).
~ temp base = 0
{ b27_kai_active(immune_mb) == 1:
    ~ base = base + b27_kai_bonus
    { b27_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b27_has_gm(KaiSurge) == 1 and immune_mb == 0 and b27_kai_immune == 0:
    ~ base = 4
}
{ base == 0 and b27_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b27_kai_immune == 0:
    ~ base = 2
}
~ return base

=== function b27_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in the
// weapons LIST, or the Kai Weapon TYPE mastered
// (b27_gwm_with_kai_type, P2 helper). Bone Sword counts as a Sword
// type (toolkit WS rule; B26 gwm form).
{ weapons ? Axe and b27_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b27_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b27_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b27_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b27_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b27_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b27_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b27_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b27_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b27_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b27_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b27_gwm_with_kai_type() == 1:
    ~ return 1
}
~ return 0

=== function b27_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered melee weapon (discplnz /
// equipmnt). Retained Weaponmastery prints NO numeric term in B27
// frontmatter (proficiency + bare-handed no-loss only -- the cancel
// lives in b27_effective_cs), so no retained term is added here.
{ b27_has_gm(GrandWeaponmastery) == 1 and b27_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b27_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms are inert
// 0 in B27: disciplines LIST empty at wizard sync, no Shield/Silver
// grants; unarmed -4 applies when the weapons LIST is empty) plus
// the B27-live terms below. Kai Weapon +5 base while possessed
// (equipmnt; possession proxy, no wield state) plus the sect-side
// named delta, minus the permanent Claw of Naar penalty
// (b27_claw_kai_penalty, floored at 0 -- p5-claw ruling), plus the
// sect-side flat combat_cs_mod (companion support), plus the
// one-combat Omaldro +2 while b27_omaldro_active. The held Kai
// weapon (or retained Weaponmastery) cancels the toolkit unarmed
// -4 (exactly one +4: Kai cancel only without retained
// Weaponmastery, retained cancel otherwise -- B26 form).
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b27_bonus_weaponmastery()
~ cs = cs + b27_bonus_psychic(immune_mb)
~ temp kai_term = 0
{ b27_kai_weapon != "":
    ~ kai_term = 5 + b27_kai_named_delta - b27_claw_kai_penalty
    { kai_term < 0:
        ~ kai_term = 0
    }
}
~ cs = cs + kai_term
{ b27_combat_cs_mod != 0:
    ~ cs = cs + b27_combat_cs_mod
}
{ b27_omaldro_active == 1:
    ~ cs = cs + 2
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0:
    { b27_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { b27_kai_weapon != "" and b27_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== b27_offer_omaldro ===
// P5(B27): pre-combat Omaldro swallow offer (sect305 print: swallowed
// Omaldro boosts COMBAT SKILL by 2 for the duration of one combat).
// Drinking erases the dose via b27_swallow_omaldro (P2 helper) and
// sets b27_omaldro_active; the +2 is read in b27_effective_cs and
// cleared at every combat exit. Single-shot knot (B23/B25 Alether
// offer form): the guards at entry cover the whole offer, so the
// offer is free when no dose is held or one is already active.
{ lw_dead == 1:
    ->->
}
{ b27_omaldro_doses <= 0:
    ->->
}
{ b27_omaldro_active == 1:
    ->->
}
+ [Swallow Omaldro.] **Swallow Omaldro.** ->
    ~ b27_swallow_omaldro()
    {""}**Swallowed Omaldro (+2 CS this combat). (END: {lw_end})**
    ->->
+ [Keep Omaldro.] **Keep Omaldro.** ->
    ->->

=== b27_offer_laumspur ===
// Post-combat offer (win exits tunnel here): B27 Laumspur Potion
// doses (+4 END each via b27_drink_laumspur_potion) and Klorva
// doses (+6 END each via b27_drink_klorva; R1: helper was 0-caller
// at landing, dose unusable -- B26 Ashexa-offer form). Toolkit
// Herbs laumspur is unused in B27 (P2 ruling). Guards mirror at
// entry and loop top (dead / full END / no Laumspur AND no Klorva
// doses).
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b27_laumspur_potions <= 0 and b27_klorva_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b27_laumspur_potions <= 0 and b27_klorva_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur Potion doses {b27_laumspur_potions}, Klorva doses {b27_klorva_doses}.**
+ { b27_laumspur_potions > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b27_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b27_klorva_doses > 0 } [Drink Klorva.] **Drink Klorva.** ->
    ~ temp kl_before = lw_end
    ~ b27_drink_klorva()
    {""}**Drank Klorva (+{lw_end - kl_before} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Round counting:
// round increments at loop top; b27_win_rounds = kill round, so
// "win in five rounds or less" reads win_rounds <= 5 (B27 sect37).
{ lw_dead == 1:
    ~ b27_win_rounds = 0
    ~ b27_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b27_win_rounds = 0
~ b27_kai_surge = 0
// R3: surge reset at entry (named-delta/combat_cs_mod NOT reset here -- their sect-side setters run before this call)
{ b27_has_gm(KaiSurge) == 1:
    ~ b27_kai_surge = 1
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
~ cs_now = b27_effective_cs(immune_mb)
~ ratio = b27_effective_cs(immune_mb) - ecs
~ kai_now = b27_kai_active(immune_mb)
~ psi_now = b27_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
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
    ~ kai_loss = b27_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b27_has_gm(Deliverance) == 1 and b27_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b27_deliverance_used = 1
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
    ~ b27_win_rounds = round
    ~ b27_clear_combat_flags()
    ~ combat_result = "win"
    -> b27_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b27_win_rounds = round
    ~ b27_clear_combat_flags()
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
    ~ b27_win_rounds = round
    ~ b27_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
// P5 COMBAT END

// P3 WIZARD BEGIN
// ---------- P3(B27): creation wizard (generated by enrich_p3.py; do not hand-edit between the markers) ----------
// Retained prior Kai disciplines (discplnz: proficient in all basic Kai/Magnakai disciplines);
// the Curing tick reads RetCuring. Undo stacks serve the max quotas (GM 11 / GWM 7).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)
VAR b27_undo1 = ()
VAR b27_undo2 = ()
VAR b27_undo3 = ()
VAR b27_undo4 = ()
VAR b27_undo5 = ()
VAR b27_undo6 = ()
VAR b27_undo7 = ()
VAR b27_undo8 = ()
VAR b27_undo9 = ()
VAR b27_undo10 = ()
VAR b27_undo11 = ()
VAR b27_gwm_undo1 = ()
VAR b27_gwm_undo2 = ()
VAR b27_gwm_undo3 = ()
VAR b27_gwm_undo4 = ()
VAR b27_gwm_undo5 = ()
VAR b27_gwm_undo6 = ()
VAR b27_gwm_undo7 = ()
VAR b27_vet_pouch_raw = -1
VAR b27_wiz_completions = 0
VAR b27_disc_quota = 5
VAR b27_gwm_quota = 1
VAR b27_cs_min = 25
VAR b27_cs_max = 34
VAR b27_end_min = 30
VAR b27_end_max = 39
VAR b27_carried_gc = 0
VAR b27_fresh_gc = 0
VAR b27_kai_name = ""
VAR b27_curing_used = 0

=== function b27_has_retained(d) ===
~ return retained ? d

=== function b27_curing_tick(fought) ===
// P3(B27): Curing restores 1 END per section passed through with no
// further combat, max 10 END per adventure (discplnz Curing entry).
// Wired by the enrich_p3 generic pass on every healing(0) knot.
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b27_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b27_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b27_curing_used = b27_curing_used + 1
~ return 1

=== function b27_reset_gear() ===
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
~ b27_has_bow = 0
~ b27_arrows = 0
~ b27_kai_weapon = ""
~ b27_kai_weapon_type = ""
~ b27_has_quiver = 0
~ b27_has_red_key = 0
~ b27_has_poghlam = 0
~ b27_has_rope = 0
~ b27_has_flute = 0
~ b27_has_claw_of_naar = 0
~ b27_has_siyenese_compass = 0
~ b27_has_gold_talisman = 0
~ b27_has_eye_of_lhaz = 0
~ b27_has_tiger_ring = 0
~ b27_laumspur_potions = 0
~ b27_klorva_doses = 0
~ b27_omaldro_doses = 0
~ b27_omaldro_active = 0
~ b27_claw_kai_penalty = 0
~ b27_robe_price = 0
~ b27_loot80_page = 0
~ b27_loot311_page = 0
~ b27_last_starve = 3
~ b27_lost_item = ""
~ b27_lost_count = 0
~ b27_took80_gc = 0
~ b27_took80_meals = 0
~ b27_took311_gc = 0
~ b27_took311_meals = 0
~ b27_took311_arrows = 0
~ b27_took311_laumspur = 0
~ b27_kai_immune = 0
~ b27_kai_named_delta = 0
~ b27_combat_cs_mod = 0
~ b27_win_rounds = 0
~ b27_kai_surge = 0
~ b27_kai_bonus = 8
~ b27_kai_cost = 1
~ b27_deliverance_used = 0
~ return 1

=== function b27_wiz_reset() ===
~ disciplines = ()
~ grand_master = ()
~ b27_gwm = ()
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
~ b27_undo1 = ()
~ b27_undo2 = ()
~ b27_undo3 = ()
~ b27_undo4 = ()
~ b27_undo5 = ()
~ b27_undo6 = ()
~ b27_undo7 = ()
~ b27_undo8 = ()
~ b27_undo9 = ()
~ b27_undo10 = ()
~ b27_undo11 = ()
~ b27_gwm_undo1 = ()
~ b27_gwm_undo2 = ()
~ b27_gwm_undo3 = ()
~ b27_gwm_undo4 = ()
~ b27_gwm_undo5 = ()
~ b27_gwm_undo6 = ()
~ b27_gwm_undo7 = ()
~ b27_vet_pouch_raw = -1
~ b27_wiz_completions = 0
~ b27_disc_quota = 5
~ b27_gwm_quota = 1
~ b27_cs_min = 25
~ b27_cs_max = 34
~ b27_end_min = 30
~ b27_end_max = 39
~ b27_carried_gc = 0
~ b27_fresh_gc = 0
~ gold = 0
~ b27_rank_level = 5
~ b27_curing_used = 0
~ b27_kai_name = ""
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b27_imp_animal_mastery = 0
~ b27_imp_assimilance = 0
~ b27_imp_astrology = 0
~ b27_imp_herbmastery = 0
~ b27_imp_elementalism = 0
~ b27_imp_bardsmanship = 0
~ b27_imp_grand_weaponmastery = 0
~ b27_imp_grand_pathsmanship = 0
~ b27_imp_deliverance = 0
~ b27_imp_telegnosis = 0
~ b27_imp_grand_huntmastery = 0
~ b27_imp_kai_surge = 0
~ b27_imp_kai_screen = 0
~ b27_imp_magi_magic = 0
~ b27_imp_grand_nexus = 0
~ b27_imp_kai_alchemy = 0
~ b27_reset_gear()
~ pack_cap = 10
~ return 1

=== function b27_sync_new_discs() ===
// Improved-discipline flags only (ruling D; imprvdsc tiers, cumulative):
// Superior tier on any veteran path, then Sentinel/Defender/Guardian
// tiers gated on rank, then the Sun Knight tier (Grand Nexus and
// Kai-alchemy flags; its Grand Weaponmastery, Grand Pathsmanship,
// Deliverance, Telegnosis, Astrology and Bardsmanship entries share
// the cumulative flags above), then the Sun Lord tier re-asserted
// below with no else branch (its 8 imprvdsc disciplines share
// cumulative flags; setting 1 at rank >= 11 never clears a
// lower-tier flag). No sect/combat reader consumes them.
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b27_imp_animal_mastery = 1
- else:
    ~ b27_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b27_imp_assimilance = 1
- else:
    ~ b27_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b27_imp_astrology = 1
- else:
    ~ b27_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b27_imp_herbmastery = 1
- else:
    ~ b27_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b27_imp_elementalism = 1
- else:
    ~ b27_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b27_imp_bardsmanship = 1
- else:
    ~ b27_imp_bardsmanship = 0
}
{ b27_rank_level >= 7 and grand_master ? GrandWeaponmastery:
    ~ b27_imp_grand_weaponmastery = 1
- else:
    ~ b27_imp_grand_weaponmastery = 0
}
{ b27_rank_level >= 7 and grand_master ? GrandPathsmanship:
    ~ b27_imp_grand_pathsmanship = 1
- else:
    ~ b27_imp_grand_pathsmanship = 0
}
{ b27_rank_level >= 8 and grand_master ? Deliverance:
    ~ b27_imp_deliverance = 1
- else:
    ~ b27_imp_deliverance = 0
}
{ b27_rank_level >= 8 and grand_master ? Telegnosis:
    ~ b27_imp_telegnosis = 1
- else:
    ~ b27_imp_telegnosis = 0
}
{ b27_rank_level >= 9 and grand_master ? GrandHuntmastery:
    ~ b27_imp_grand_huntmastery = 1
- else:
    ~ b27_imp_grand_huntmastery = 0
}
{ b27_rank_level >= 9 and grand_master ? KaiSurge:
    ~ b27_imp_kai_surge = 1
- else:
    ~ b27_imp_kai_surge = 0
}
{ b27_rank_level >= 9 and grand_master ? KaiScreen:
    ~ b27_imp_kai_screen = 1
- else:
    ~ b27_imp_kai_screen = 0
}
{ b27_rank_level >= 9 and grand_master ? MagiMagic:
    ~ b27_imp_magi_magic = 1
- else:
    ~ b27_imp_magi_magic = 0
}
{ b27_rank_level >= 10 and grand_master ? GrandNexus:
    ~ b27_imp_grand_nexus = 1
- else:
    ~ b27_imp_grand_nexus = 0
}
{ b27_rank_level >= 10 and grand_master ? KaiAlchemy:
    ~ b27_imp_kai_alchemy = 1
- else:
    ~ b27_imp_kai_alchemy = 0
}
{ b27_rank_level >= 11 and grand_master ? GrandWeaponmastery:
    ~ b27_imp_grand_weaponmastery = 1
}
{ b27_rank_level >= 11 and grand_master ? Herbmastery:
    ~ b27_imp_herbmastery = 1
}
{ b27_rank_level >= 11 and grand_master ? Assimilance:
    ~ b27_imp_assimilance = 1
}
{ b27_rank_level >= 11 and grand_master ? GrandHuntmastery:
    ~ b27_imp_grand_huntmastery = 1
}
{ b27_rank_level >= 11 and grand_master ? KaiSurge:
    ~ b27_imp_kai_surge = 1
}
{ b27_rank_level >= 11 and grand_master ? Telegnosis:
    ~ b27_imp_telegnosis = 1
}
{ b27_rank_level >= 11 and grand_master ? MagiMagic:
    ~ b27_imp_magi_magic = 1
}
{ b27_rank_level >= 11 and grand_master ? Bardsmanship:
    ~ b27_imp_bardsmanship = 1
}
~ return 1

=== function b27_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b27_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b27_undo1 = d
}
{ n == 1:
    ~ b27_undo2 = d
}
{ n == 2:
    ~ b27_undo3 = d
}
{ n == 3:
    ~ b27_undo4 = d
}
{ n == 4:
    ~ b27_undo5 = d
}
{ n == 5:
    ~ b27_undo6 = d
}
{ n == 6:
    ~ b27_undo7 = d
}
{ n == 7:
    ~ b27_undo8 = d
}
{ n == 8:
    ~ b27_undo9 = d
}
{ n == 9:
    ~ b27_undo10 = d
}
{ n == 10:
    ~ b27_undo11 = d
}
~ grand_master += d
->->

=== b27_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 11:
    ~ grand_master -= b27_undo11
    ~ b27_undo11 = ()
}
{ n == 10:
    ~ grand_master -= b27_undo10
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 9:
    ~ grand_master -= b27_undo9
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 8:
    ~ grand_master -= b27_undo8
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 7:
    ~ grand_master -= b27_undo7
    ~ b27_undo7 = ()
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 6:
    ~ grand_master -= b27_undo6
    ~ b27_undo6 = ()
    ~ b27_undo7 = ()
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 5:
    ~ grand_master -= b27_undo5
    ~ b27_undo5 = ()
    ~ b27_undo6 = ()
    ~ b27_undo7 = ()
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 4:
    ~ grand_master -= b27_undo4
    ~ b27_undo4 = ()
    ~ b27_undo5 = ()
    ~ b27_undo6 = ()
    ~ b27_undo7 = ()
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 3:
    ~ grand_master -= b27_undo3
    ~ b27_undo3 = ()
    ~ b27_undo4 = ()
    ~ b27_undo5 = ()
    ~ b27_undo6 = ()
    ~ b27_undo7 = ()
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 2:
    ~ grand_master -= b27_undo2
    ~ b27_undo2 = ()
    ~ b27_undo3 = ()
    ~ b27_undo4 = ()
    ~ b27_undo5 = ()
    ~ b27_undo6 = ()
    ~ b27_undo7 = ()
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
{ n == 1:
    ~ grand_master -= b27_undo1
    ~ b27_undo1 = ()
    ~ b27_undo2 = ()
    ~ b27_undo3 = ()
    ~ b27_undo4 = ()
    ~ b27_undo5 = ()
    ~ b27_undo6 = ()
    ~ b27_undo7 = ()
    ~ b27_undo8 = ()
    ~ b27_undo9 = ()
    ~ b27_undo10 = ()
    ~ b27_undo11 = ()
}
->->

=== function b27_gwm_can_undo(quota) ===
{ LIST_COUNT(b27_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b27_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b27_gwm_learn(w) ===
~ temp n = LIST_COUNT(b27_gwm)
{ n == 0:
    ~ b27_gwm_undo1 = w
}
{ n == 1:
    ~ b27_gwm_undo2 = w
}
{ n == 2:
    ~ b27_gwm_undo3 = w
}
{ n == 3:
    ~ b27_gwm_undo4 = w
}
{ n == 4:
    ~ b27_gwm_undo5 = w
}
{ n == 5:
    ~ b27_gwm_undo6 = w
}
{ n == 6:
    ~ b27_gwm_undo7 = w
}
~ b27_gwm += w
->->

=== b27_gwm_undo ===
~ temp n = LIST_COUNT(b27_gwm)
{ n == 7:
    ~ b27_gwm -= b27_gwm_undo7
    ~ b27_gwm_undo7 = ()
}
{ n == 6:
    ~ b27_gwm -= b27_gwm_undo6
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
{ n == 5:
    ~ b27_gwm -= b27_gwm_undo5
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
{ n == 4:
    ~ b27_gwm -= b27_gwm_undo4
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
{ n == 3:
    ~ b27_gwm -= b27_gwm_undo3
    ~ b27_gwm_undo3 = ()
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
{ n == 2:
    ~ b27_gwm -= b27_gwm_undo2
    ~ b27_gwm_undo2 = ()
    ~ b27_gwm_undo3 = ()
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
{ n == 1:
    ~ b27_gwm -= b27_gwm_undo1
    ~ b27_gwm_undo1 = ()
    ~ b27_gwm_undo2 = ()
    ~ b27_gwm_undo3 = ()
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
->->

=== function b27_wiz_weapons_total() ===
~ return LIST_COUNT(weapons) + b27_has_bow

=== function b27_can_take_bow() ===
{ b27_has_bow == 1:
    ~ return 0
}
{ b27_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// Creation dispatcher: pack cap 10 set here and again in b27_wiz_reset.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero, or Veteran hero from completed Books 21-26?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran: manual reconstruction of a completer of Books 21-26 (no
// cross-book save import): completions 1-6 set disc quota 5+c, GWM
// quota 1+c, CS stepper 25-34 folded +1/completion, END stepper
// 30-39 folded +2/completion, rank_level 5+c (Superior/Sentinel/
// Defender/Guardian/Sun Knight/Sun Lord). Carried Gold Crowns stepper 0-50
// plus one fresh pouch roll RNT+20 capped 50, carried Kai Weapon
// picker, Weapons <=2 + Bow/Quiver, Pack Rope/Flute/1 Laumspur dose/
// Meals stepper. NO kit repick, NO pocket-Specials pages (B27 P2
// declared no carryover specials; none invented).
=== veteran_character ===
~ b27_wiz_reset()
~ veteran_mode = 1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_completions
- (vet_completions)
{""}**Veteran: how many previous New Order adventures (Books 21-26) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines). Five completions: Sun Knight rank (10 Disciplines). Six completions: Sun Lord rank (11 Disciplines).**
+ [Completed 1 previous adventure] **Completed 1 previous adventure** ->
    ~ b27_wiz_completions = 1
    ~ b27_disc_quota = 6
    ~ b27_gwm_quota = 2
    ~ b27_cs_min = 26
    ~ b27_cs_max = 35
    ~ b27_end_min = 32
    ~ b27_end_max = 41
    ~ b27_rank_level = 6
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    { LIST_COUNT(grand_master) > b27_disc_quota:
        ~ grand_master = ()
        ~ b27_undo1 = ()
        ~ b27_undo2 = ()
        ~ b27_undo3 = ()
        ~ b27_undo4 = ()
        ~ b27_undo5 = ()
        ~ b27_undo6 = ()
        ~ b27_undo7 = ()
        ~ b27_undo8 = ()
        ~ b27_undo9 = ()
        ~ b27_undo10 = ()
        ~ b27_undo11 = ()
    }
    { LIST_COUNT(b27_gwm) > b27_gwm_quota:
        ~ b27_gwm = ()
        ~ b27_gwm_undo1 = ()
        ~ b27_gwm_undo2 = ()
        ~ b27_gwm_undo3 = ()
        ~ b27_gwm_undo4 = ()
        ~ b27_gwm_undo5 = ()
        ~ b27_gwm_undo6 = ()
        ~ b27_gwm_undo7 = ()
    }
    ~ b27_sync_new_discs()
    -> vet_cs
+ [Completed 2 previous adventures] **Completed 2 previous adventures** ->
    ~ b27_wiz_completions = 2
    ~ b27_disc_quota = 7
    ~ b27_gwm_quota = 3
    ~ b27_cs_min = 27
    ~ b27_cs_max = 36
    ~ b27_end_min = 34
    ~ b27_end_max = 43
    ~ b27_rank_level = 7
    ~ lw_cs = 27
    ~ lw_end_max = 34
    ~ lw_end = 34
    { LIST_COUNT(grand_master) > b27_disc_quota:
        ~ grand_master = ()
        ~ b27_undo1 = ()
        ~ b27_undo2 = ()
        ~ b27_undo3 = ()
        ~ b27_undo4 = ()
        ~ b27_undo5 = ()
        ~ b27_undo6 = ()
        ~ b27_undo7 = ()
        ~ b27_undo8 = ()
        ~ b27_undo9 = ()
        ~ b27_undo10 = ()
        ~ b27_undo11 = ()
    }
    { LIST_COUNT(b27_gwm) > b27_gwm_quota:
        ~ b27_gwm = ()
        ~ b27_gwm_undo1 = ()
        ~ b27_gwm_undo2 = ()
        ~ b27_gwm_undo3 = ()
        ~ b27_gwm_undo4 = ()
        ~ b27_gwm_undo5 = ()
        ~ b27_gwm_undo6 = ()
        ~ b27_gwm_undo7 = ()
    }
    ~ b27_sync_new_discs()
    -> vet_cs
+ [Completed 3 previous adventures] **Completed 3 previous adventures** ->
    ~ b27_wiz_completions = 3
    ~ b27_disc_quota = 8
    ~ b27_gwm_quota = 4
    ~ b27_cs_min = 28
    ~ b27_cs_max = 37
    ~ b27_end_min = 36
    ~ b27_end_max = 45
    ~ b27_rank_level = 8
    ~ lw_cs = 28
    ~ lw_end_max = 36
    ~ lw_end = 36
    { LIST_COUNT(grand_master) > b27_disc_quota:
        ~ grand_master = ()
        ~ b27_undo1 = ()
        ~ b27_undo2 = ()
        ~ b27_undo3 = ()
        ~ b27_undo4 = ()
        ~ b27_undo5 = ()
        ~ b27_undo6 = ()
        ~ b27_undo7 = ()
        ~ b27_undo8 = ()
        ~ b27_undo9 = ()
        ~ b27_undo10 = ()
        ~ b27_undo11 = ()
    }
    { LIST_COUNT(b27_gwm) > b27_gwm_quota:
        ~ b27_gwm = ()
        ~ b27_gwm_undo1 = ()
        ~ b27_gwm_undo2 = ()
        ~ b27_gwm_undo3 = ()
        ~ b27_gwm_undo4 = ()
        ~ b27_gwm_undo5 = ()
        ~ b27_gwm_undo6 = ()
        ~ b27_gwm_undo7 = ()
    }
    ~ b27_sync_new_discs()
    -> vet_cs
+ [Completed 4 previous adventures] **Completed 4 previous adventures** ->
    ~ b27_wiz_completions = 4
    ~ b27_disc_quota = 9
    ~ b27_gwm_quota = 5
    ~ b27_cs_min = 29
    ~ b27_cs_max = 38
    ~ b27_end_min = 38
    ~ b27_end_max = 47
    ~ b27_rank_level = 9
    ~ lw_cs = 29
    ~ lw_end_max = 38
    ~ lw_end = 38
    { LIST_COUNT(grand_master) > b27_disc_quota:
        ~ grand_master = ()
        ~ b27_undo1 = ()
        ~ b27_undo2 = ()
        ~ b27_undo3 = ()
        ~ b27_undo4 = ()
        ~ b27_undo5 = ()
        ~ b27_undo6 = ()
        ~ b27_undo7 = ()
        ~ b27_undo8 = ()
        ~ b27_undo9 = ()
        ~ b27_undo10 = ()
        ~ b27_undo11 = ()
    }
    { LIST_COUNT(b27_gwm) > b27_gwm_quota:
        ~ b27_gwm = ()
        ~ b27_gwm_undo1 = ()
        ~ b27_gwm_undo2 = ()
        ~ b27_gwm_undo3 = ()
        ~ b27_gwm_undo4 = ()
        ~ b27_gwm_undo5 = ()
        ~ b27_gwm_undo6 = ()
        ~ b27_gwm_undo7 = ()
    }
    ~ b27_sync_new_discs()
    -> vet_cs
+ [Completed 5 previous adventures] **Completed 5 previous adventures** ->
    ~ b27_wiz_completions = 5
    ~ b27_disc_quota = 10
    ~ b27_gwm_quota = 6
    ~ b27_cs_min = 30
    ~ b27_cs_max = 39
    ~ b27_end_min = 40
    ~ b27_end_max = 49
    ~ b27_rank_level = 10
    ~ lw_cs = 30
    ~ lw_end_max = 40
    ~ lw_end = 40
    { LIST_COUNT(grand_master) > b27_disc_quota:
        ~ grand_master = ()
        ~ b27_undo1 = ()
        ~ b27_undo2 = ()
        ~ b27_undo3 = ()
        ~ b27_undo4 = ()
        ~ b27_undo5 = ()
        ~ b27_undo6 = ()
        ~ b27_undo7 = ()
        ~ b27_undo8 = ()
        ~ b27_undo9 = ()
        ~ b27_undo10 = ()
        ~ b27_undo11 = ()
    }
    { LIST_COUNT(b27_gwm) > b27_gwm_quota:
        ~ b27_gwm = ()
        ~ b27_gwm_undo1 = ()
        ~ b27_gwm_undo2 = ()
        ~ b27_gwm_undo3 = ()
        ~ b27_gwm_undo4 = ()
        ~ b27_gwm_undo5 = ()
        ~ b27_gwm_undo6 = ()
        ~ b27_gwm_undo7 = ()
    }
    ~ b27_sync_new_discs()
    -> vet_cs
+ [Completed all 6 previous adventures] **Completed all 6 previous adventures** ->
    ~ b27_wiz_completions = 6
    ~ b27_disc_quota = 11
    ~ b27_gwm_quota = 7
    ~ b27_cs_min = 31
    ~ b27_cs_max = 40
    ~ b27_end_min = 42
    ~ b27_end_max = 51
    ~ b27_rank_level = 11
    ~ lw_cs = 31
    ~ lw_end_max = 42
    ~ lw_end = 42
    { LIST_COUNT(grand_master) > b27_disc_quota:
        ~ grand_master = ()
        ~ b27_undo1 = ()
        ~ b27_undo2 = ()
        ~ b27_undo3 = ()
        ~ b27_undo4 = ()
        ~ b27_undo5 = ()
        ~ b27_undo6 = ()
        ~ b27_undo7 = ()
        ~ b27_undo8 = ()
        ~ b27_undo9 = ()
        ~ b27_undo10 = ()
        ~ b27_undo11 = ()
    }
    { LIST_COUNT(b27_gwm) > b27_gwm_quota:
        ~ b27_gwm = ()
        ~ b27_gwm_undo1 = ()
        ~ b27_gwm_undo2 = ()
        ~ b27_gwm_undo3 = ()
        ~ b27_gwm_undo4 = ()
        ~ b27_gwm_undo5 = ()
        ~ b27_gwm_undo6 = ()
        ~ b27_gwm_undo7 = ()
    }
    ~ b27_sync_new_discs()
    -> vet_cs
+ [Back to path] **Back to path** -> choose_path
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} ({b27_cs_min}-{b27_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < b27_cs_min:
        ~ lw_cs = b27_cs_min
    }
    { lw_cs > b27_cs_max:
        ~ lw_cs = b27_cs_max
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < b27_cs_min:
        ~ lw_cs = b27_cs_min
    }
    { lw_cs > b27_cs_max:
        ~ lw_cs = b27_cs_max
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < b27_cs_min:
        ~ lw_cs = b27_cs_min
    }
    { lw_cs > b27_cs_max:
        ~ lw_cs = b27_cs_max
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < b27_cs_min:
        ~ lw_cs = b27_cs_min
    }
    { lw_cs > b27_cs_max:
        ~ lw_cs = b27_cs_max
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to completions] **Back to completions** -> vet_completions
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} ({b27_end_min}-{b27_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < b27_end_min:
        ~ lw_end_max = b27_end_min
    }
    { lw_end_max > b27_end_max:
        ~ lw_end_max = b27_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < b27_end_min:
        ~ lw_end_max = b27_end_min
    }
    { lw_end_max > b27_end_max:
        ~ lw_end_max = b27_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < b27_end_min:
        ~ lw_end_max = b27_end_min
    }
    { lw_end_max > b27_end_max:
        ~ lw_end_max = b27_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < b27_end_min:
        ~ lw_end_max = b27_end_min
    }
    { lw_end_max > b27_end_max:
        ~ lw_end_max = b27_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold Crowns {b27_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**
+ [Gold -5] **Gold -5** ->
    ~ b27_carried_gc = b27_carried_gc - 5
    { b27_carried_gc < 0:
        ~ b27_carried_gc = 0
    }
    { b27_carried_gc > 50:
        ~ b27_carried_gc = 50
    }
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ b27_carried_gc = b27_carried_gc - 1
    { b27_carried_gc < 0:
        ~ b27_carried_gc = 0
    }
    { b27_carried_gc > 50:
        ~ b27_carried_gc = 50
    }
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ b27_carried_gc = b27_carried_gc + 1
    { b27_carried_gc < 0:
        ~ b27_carried_gc = 0
    }
    { b27_carried_gc > 50:
        ~ b27_carried_gc = 50
    }
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ b27_carried_gc = b27_carried_gc + 5
    { b27_carried_gc < 0:
        ~ b27_carried_gc = 0
    }
    { b27_carried_gc > 50:
        ~ b27_carried_gc = 50
    }
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
{ b27_fresh_gc == 0:
    ~ b27_fresh_gc = roll_rnt() + 20
}
~ gold = 0
~ temp total_gc_vet = b27_carried_gc + b27_fresh_gc
{ total_gc_vet > 50:
    ~ total_gc_vet = 50
}
~ temp gold_gain_vet = b27_gain_gold(total_gc_vet)
{ (b27_carried_gc + b27_fresh_gc) != b27_vet_pouch_raw:
    ~ b27_vet_pouch_raw = b27_carried_gc + b27_fresh_gc
    {""}**Pouch +{gold_gain_vet} Gold Crowns (carried {b27_carried_gc} Gold Crowns + fresh roll {b27_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**
}
-> vet_disc
- (vet_disc)
~ b27_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b27_has_gm(GrandWeaponmastery) == 0:
    ~ b27_gwm = ()
    ~ b27_gwm_undo1 = ()
    ~ b27_gwm_undo2 = ()
    ~ b27_gwm_undo3 = ()
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
{ LIST_COUNT(grand_master) >= b27_disc_quota:
    -> vet_disc_review
}
{""}**Veteran: choose {b27_disc_quota} Grand Master Disciplines (5 carried + {b27_wiz_completions} new, one per completed adventure). ({b27_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
{ b27_rank_level >= 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b27_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b27_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b27_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b27_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b27_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ { page == 0 and not b27_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b27_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b27_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b27_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b27_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b27_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b27_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b27_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b27_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b27_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b27_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b27_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b27_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b27_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b27_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b27_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b27_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b27_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b27_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b27_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b27_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b27_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b27_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b27_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b27_has_gm(Astrology) } [Astrology] **Astrology** -> b27_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b27_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b27_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b27_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b27_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b27_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b27_learn_gm(Bardsmanship) -> vet_disc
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
+ { b27_gm_can_undo(b27_disc_quota) == 1 } [Undo last] **Undo last** -> b27_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b27_sync_new_discs()
{ b27_rank_level >= 11:
{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Lord.**
}
{ b27_rank_level == 10:
{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Knight.**
}
{ b27_rank_level == 9:
{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**
}
{ b27_rank_level == 8:
{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**
}
{ b27_rank_level == 7:
{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**
}
{ b27_rank_level <= 6:
{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**
}
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b27_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b27_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b27_gwm = ()
    ~ b27_gwm_undo1 = ()
    ~ b27_gwm_undo2 = ()
    ~ b27_gwm_undo3 = ()
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b27_gwm) >= b27_gwm_quota:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose {b27_gwm_quota} weapons (1 Senior mastery + {b27_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b27_gwm_quota - LIST_COUNT(b27_gwm)} left.) Picked: {b27_gwm}.**
+ { wm_page == 0 and not (b27_gwm ? GWM_Axe) } [Axe] **Axe** -> b27_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_Sword) } [Sword] **Sword** -> b27_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b27_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b27_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_Mace) } [Mace] **Mace** -> b27_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b27_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Spear) } [Spear] **Spear** -> b27_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b27_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b27_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b27_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b27_gwm_can_undo(b27_gwm_quota) == 1 } [Undo last] **Undo last** -> b27_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery {b27_gwm_quota}: {b27_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b27_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b27_kai_weapon = "Spawnsmite"
    ~ b27_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b27_kai_weapon = "Alema"
    ~ b27_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b27_kai_weapon = "Magnara"
    ~ b27_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b27_kai_weapon = "Sunstrike"
    ~ b27_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b27_kai_weapon = "Kaistar"
    ~ b27_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b27_kai_weapon = "Valiance"
    ~ b27_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b27_kai_weapon = "Ulnarias"
    ~ b27_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b27_kai_weapon = "Raumas"
    ~ b27_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b27_kai_weapon = "Illuminatus"
    ~ b27_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b27_kai_weapon = "Firefall"
    ~ b27_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b27_kai_weapon_type} {b27_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b27_kai_weapon = ""
    ~ b27_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b27_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b27_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b27_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b27_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b27_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b27_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b27_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b27_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b27_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b27_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b27_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b27_has_bow == 1 or b27_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b27_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b27_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b27_has_quiver = 1
    ~ b27_arrows = 6
    -> vet_pack_rope
+ [No Quiver] **No Quiver** ->
    ~ b27_has_quiver = 0
    ~ b27_arrows = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_bow
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b27_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b27_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b27_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_quiver
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b27_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b27_has_flute = 1
    -> vet_pack_laumspur
+ [No Flute] **No Flute** ->
    ~ b27_has_flute = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion doses? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (b27_laumspur_potions > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    ~ b27_laumspur_potions = 1
    -> vet_meals
+ [No Laumspur] **No Laumspur** ->
    ~ b27_laumspur_potions = 0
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
~ b27_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and b27_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b27_has_bow == 1 and b27_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b27_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b27_has_bow}. Arrows {b27_arrows}. Kai Weapon {b27_kai_weapon_type} {b27_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b27_special_count()} incl. toggles). Flute {b27_has_flute}.**
{ b27_rank_level >= 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b27_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b27_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b27_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b27_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b27_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b27_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b27_special_count()} incl. toggles), Weapons {weapons}, Bow {b27_has_bow}, Arrows {b27_arrows}. Laumspur potion doses {b27_laumspur_potions}. Flute {b27_has_flute}. Kai Weapon {b27_kai_weapon_type} {b27_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**
{""}**Improved disciplines recorded (flags only, no mechanical effects): Animal Mastery {b27_imp_animal_mastery}, Assimilance {b27_imp_assimilance}, Astrology {b27_imp_astrology}, Herbmastery {b27_imp_herbmastery}, Elementalism {b27_imp_elementalism}, Bardsmanship {b27_imp_bardsmanship}, Grand Weaponmastery {b27_imp_grand_weaponmastery}, Grand Pathsmanship {b27_imp_grand_pathsmanship}, Deliverance {b27_imp_deliverance}, Telegnosis {b27_imp_telegnosis}, Grand Huntmastery {b27_imp_grand_huntmastery}, Kai Surge {b27_imp_kai_surge}, Kai Screen {b27_imp_kai_screen}, Magi Magic {b27_imp_magi_magic}, Grand Nexus {b27_imp_grand_nexus}, Kai Alchemy {b27_imp_kai_alchemy}.**
{ b27_rank_level >= 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b27_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b27_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b27_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b27_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b27_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
->->

// Senior creation in print order (gamerulz stats -> discplnz 5-of-16 ->
// GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo slots above the New
// quotas serve the Veteran quotas. Pouch credited via b27_gain_gold
// from gold = 0 (entry + reroll assign-over).
=== new_character_new ===
~ b27_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = 0
~ b27_gain_gold(roll_rnt() + 20)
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
    ~ b27_gain_gold(roll_rnt() + 20)
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ [Back to stats] **Back to stats** -> stats_stage
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b27_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b27_kai_name = ""
{ kai_name_pre == 0:
    ~ b27_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b27_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b27_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b27_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b27_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b27_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b27_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b27_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b27_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b27_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b27_kai_name = b27_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b27_kai_name = b27_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b27_kai_name = b27_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b27_kai_name = b27_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b27_kai_name = b27_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b27_kai_name = b27_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b27_kai_name = b27_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b27_kai_name = b27_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b27_kai_name = b27_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b27_kai_name = b27_kai_name + "Shield"
}
{""}**Your Kai name is {b27_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b27_kai_name = "your own Kai name"
    -> pick
+ [Back to name choices] **Back to name choices** -> name_stage
- (pick)
~ b27_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b27_has_gm(GrandWeaponmastery) == 0:
    ~ b27_gwm = ()
    ~ b27_gwm_undo1 = ()
    ~ b27_gwm_undo2 = ()
    ~ b27_gwm_undo3 = ()
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b27_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b27_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b27_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b27_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b27_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b27_learn_gm(Deliverance) -> pick
+ { page == 0 and not b27_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b27_learn_gm(Assimilance) -> pick
+ { page == 1 and not b27_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b27_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b27_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b27_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b27_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b27_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b27_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b27_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b27_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b27_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b27_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b27_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b27_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b27_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b27_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b27_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b27_has_gm(Astrology) } [Astrology] **Astrology** -> b27_learn_gm(Astrology) -> pick
+ { page == 3 and not b27_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b27_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b27_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b27_learn_gm(Elementalism) -> pick
+ { page == 3 and not b27_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b27_learn_gm(Bardsmanship) -> pick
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
+ { b27_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b27_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b27_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b27_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b27_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b27_gwm = ()
    ~ b27_gwm_undo1 = ()
    ~ b27_gwm_undo2 = ()
    ~ b27_gwm_undo3 = ()
    ~ b27_gwm_undo4 = ()
    ~ b27_gwm_undo5 = ()
    ~ b27_gwm_undo6 = ()
    ~ b27_gwm_undo7 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b27_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b27_gwm)} left.) Picked: {b27_gwm}.**
+ { wm_page == 0 and not (b27_gwm ? GWM_Axe) } [Axe] **Axe** -> b27_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_Sword) } [Sword] **Sword** -> b27_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b27_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b27_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b27_gwm ? GWM_Mace) } [Mace] **Mace** -> b27_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b27_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Spear) } [Spear] **Spear** -> b27_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b27_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b27_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b27_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b27_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b27_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b27_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b27_reset_gear()
~ b27_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b27_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b27_has_bow}. Arrows {b27_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Broadsword) and b27_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b27_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b27_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b27_has_quiver = 1
    ~ b27_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b27_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b27_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b27_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b27_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b27_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b27_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b27_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b27_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b27_laumspur_potions == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ b27_laumspur_potions = 1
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
    ~ b27_kai_weapon = "Spawnsmite"
    ~ b27_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b27_kai_weapon = "Alema"
    ~ b27_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b27_kai_weapon = "Magnara"
    ~ b27_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b27_kai_weapon = "Sunstrike"
    ~ b27_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b27_kai_weapon = "Kaistar"
    ~ b27_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b27_kai_weapon = "Valiance"
    ~ b27_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b27_kai_weapon = "Ulnarias"
    ~ b27_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b27_kai_weapon = "Raumas"
    ~ b27_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b27_kai_weapon = "Illuminatus"
    ~ b27_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b27_kai_weapon = "Firefall"
    ~ b27_kai_weapon_type = "Broadsword"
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
{""}**Kai Weapon: {b27_kai_weapon_type} {b27_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b27_kai_weapon = ""
    ~ b27_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b27_kai_weapon = ""
~ b27_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b27_kai_weapon = "Spawnsmite"
    ~ b27_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b27_kai_weapon = "Alema"
    ~ b27_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b27_kai_weapon = "Magnara"
    ~ b27_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b27_kai_weapon = "Sunstrike"
    ~ b27_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b27_kai_weapon = "Kaistar"
    ~ b27_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b27_kai_weapon = "Valiance"
    ~ b27_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b27_kai_weapon = "Ulnarias"
    ~ b27_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b27_kai_weapon = "Raumas"
    ~ b27_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b27_kai_weapon = "Illuminatus"
    ~ b27_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b27_kai_weapon = "Firefall"
    ~ b27_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b27_kai_weapon_type} {b27_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and b27_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b27_has_bow == 1 and b27_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b27_special_count()} incl. toggles), Weapons {weapons}, Bow {b27_has_bow}, Arrows {b27_arrows}, Flute {b27_has_flute}, Kai Weapon {b27_kai_weapon_type} {b27_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b27_gwm}. Kai name {b27_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
// P3 WIZARD END
