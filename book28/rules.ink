// === Book 28 rules.ink — P2 bulk mechanics (see decisions.log p2-*) ===
// B28 P2 re-derived from 28thos source Dec 12 (equipmnt/gamerulz/
// levels/discplnz/imprvdsc + sect maintexts; logic mirrored from
// Book 27 P2, all values B28-censused): rank contract
// b28_rank_level (Senior5/Superior6/Sentinel7/Defender8/Guardian9/
// SunKnight10/SunLord11/SunThane12; P3 wizard sets 5-12 per ruling
// A, P2 gates read >= helpers per ruling D), Grand Master toggles
// via b28_has_gm over grand_master LIST (P3 wizard-synced),
// single GC pouch cap 50 on shared `gold` VAR (ruling B: Ren 10:1
// at pay/gain points -- shop124, trade192, Ren-win234, half-loss8),
// GH-exempt forced meals x6 sects7/9/89/97/154/295 (starve3),
// item toggles wired into pack_used/special_count (Backpack:
// Rope/Flute kit P3, Sabito, Andui, RiceWine, Gallowbrush, Ashexa,
// Laumspur/Klorva dose slots; Special counted: Tome, ArrowOf-
// Atonement, Quiver, KaiWeapon; Special cap-exempt: Xi-die,
// Angsei; Weapon adjuncts: Bow, Kirusami), Kai Weapon possession
// state b28_kai_weapon/type (P3 wizard sets; steal sect139 stash
// b28_kai_weapon_lost, restore sects12/128; named combat bonuses
// Magnara76/Valiance200 are P5 readers). Bow firing/arrow spends
// are P4 (possession state only here); wizard is P3; combat
// clone is P5 (P5 COMBAT markers below).

// Grand Master discipline pool (16 names, same set as Books 23-27;
// P3 wizard writes grand_master).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship
VAR grand_master = ()

=== function b28_has_gm(d) ===
// P2 discipline readers (gates/RNT mods) over grand_master (P3 sync).
~ return grand_master ? d

// Rank level VAR (Senior 5 / Superior 6 / Sentinel 7 / Defender 8 /
// Guardian 9 / Sun Knight 10 / Sun Lord 11 / Sun Thane 12; P3
// wizard sets per ruling A). P2 gates read >= helpers (ruling D:
// reached / or-higher prints keep >= semantics).
VAR b28_rank_level = 5

=== function b28_is_superior() ===
// Superior-or-higher (rank >= 6). Reader: sect147 Elementalism leg.
{ b28_rank_level >= 6:
    ~ return 1
}
~ return 0

=== function b28_is_sentinel() ===
// Sentinel-or-higher (rank >= 7). Reader: sect16 GWM leg.
{ b28_rank_level >= 7:
    ~ return 1
}
~ return 0

=== function b28_is_defender() ===
// Defender-or-higher (rank >= 8). Readers: sect178 leg, sect248
// Xi-die leg, sect289 leg (explicit or-higher print).
{ b28_rank_level >= 8:
    ~ return 1
}
~ return 0

=== function b28_is_guardian() ===
// Guardian-or-higher (rank >= 9). Readers: sects38/209/287 legs,
// sect103 Magi-magic+Bow compound leg (enrich_p4).
{ b28_rank_level >= 9:
    ~ return 1
}
~ return 0

=== function b28_is_sun_knight() ===
// Sun-Knight-or-higher (rank >= 10). Readers: sect36/95/248 legs.
{ b28_rank_level >= 10:
    ~ return 1
}
~ return 0

=== function b28_is_sun_lord() ===
// Sun-Lord-or-higher (rank >= 11). Readers: sect155/261 legs.
{ b28_rank_level >= 11:
    ~ return 1
}
~ return 0

=== function b28_is_sun_thane() ===
// Sun-Thane-or-higher (rank >= 12, ladder top). Readers:
// sects168/229 legs.
{ b28_rank_level >= 12:
    ~ return 1
}
~ return 0

// ---------- P2: Grand Weaponmastery weapon types (P3 wizard sets) ----------
LIST B28GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b28_gwm = ()

=== function b28_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (RNT +5 mods sects65/73
// print proficiency, not mere GWM). Bow firing itself is P4.
{ b28_has_gm(GrandWeaponmastery) == 1 and b28_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P2(B28): state VARs (wizard-set at P3 where noted) ----------
VAR b28_kai_weapon = "" // Kai Weapon name (equipmnt table; empty = none held); P3 wizard choice; P2 readers sect139 steal / sects12+128 restore / special count; P5 named-trigger readers Magnara76/Valiance200
VAR b28_kai_weapon_type = "" // Kai Weapon type Axe/Sword/Broadsword; P3 wizard choice
VAR b28_kai_weapon_lost = "" // Stolen Kai Weapon name stash (set sect139 on erase, restored sects12/128; graph-proven steal/restore pair)
VAR b28_has_bow = 0 // Bow held (Weapons adjunct, counts in b28_weapons_total); P3 kit / sect237 armoury; firing spends P4 (helpers below)
VAR b28_arrows = 0 // Arrows held (Quiver starts with 6 per equipmnt); sect124 shop buys / sect237 armoury +6; spend rules P4
VAR b28_has_quiver = 0 // Quiver (Special Item per equipmnt kit print; counted in b28_special_count); P3 kit / sect237 armoury
VAR b28_has_rope = 0 // Rope (Backpack; P3 kit choice per equipmnt; no B28 sect gate -- rope mentions are NPC/shelter narrative)
VAR b28_has_flute = 0 // Flute (Backpack kit choice per equipmnt; no B28 sect reader -- pack-counted state only)
// Backpack toggles (1 pack slot each; wired into pack_used):
VAR b28_has_sabito_root = 0 // Sabito Root (Backpack; buy/swap sect192; gate sect168 ->102; erase sect102 after use)
VAR b28_has_andui_flask = 0 // Andui Flask (Backpack; buy/swap sect192 only; no use sect in source -- inert take)
VAR b28_has_rice_wine = 0 // Rice Wine bottle (Backpack; buy sect124 only; no use sect in source -- inert take)
VAR b28_has_gallowbrush = 0 // Gallowbrush (Backpack dose, sleep potion; take sect87 only; no use sect -- inert take)
VAR b28_has_ashexa = 0 // Ashexa Concentrate (Backpack dose, restore-6 print sect87; take sect87 only; no use sect -- inert take)
// Potion dose counters (1 pack slot per set while >0):
VAR b28_laumspur_potions = 0 // Laumspur doses (kit 1 dose P3; take sect87 +2; administer sect297 consumes 1; drink +4 after combat per sect87/equipmnt, helper for P5 offer tunnel)
VAR b28_klorva_doses = 0 // Klorva doses (buy/swap sect192; administer sect120 consumes 1; drink +6 per sect192 print, helper for P5 offer tunnel)
// Special toggles counted (cap 12, discard-if-max pool):
VAR b28_has_tome_of_tzu = 0 // Tome of Tzu (Special counted; record sect265, discard-if-max per print silence on exemption)
VAR b28_has_arrow_of_atonement = 0 // Arrow of Atonement (Special counted; record sect267, discard-if-max per print; firing spend P4)
// Special toggles cap-EXEMPT (excluded from special_count + discard pool):
VAR b28_has_xi_die = 0 // Xi-die (Special pocket item, cap-exempt per sects34/153/190 prints need-not-discard; gate sect248)
VAR b28_has_angsei = 0 // Angsei waistcoat (Special worn, cap-exempt per sect237 print need-not-discard; enemy-CS effect P5 reader)
// Weapon adjunct (counts in b28_weapons_total, P5 +1 CS reader sect237 print):
VAR b28_has_kirusami = 0 // Kirusami / Chai Spear (Weapon adjunct; take sect237; gate sect233 ->213; combat +1 is P5)
VAR b28_last_starve = 3 // Actual END lost on last starved meal (sect-side print)
VAR b28_lost_item = "" // Item name set by lose helpers (sect-side loud prints)
// Tunnel flags/pages (sect-coded tunnels fire once each):
VAR b28_took87_laumspur = 0 // P2(B28): sect87 Laumspur +2 doses flag
VAR b28_took227_meals = 0 // P2(B28): sect227 surplus Meals flag
VAR b28_armoury_page = 0 // P2(B28): sect237 armoury tunnel page (0 LIST weapons / 1 adjuncts+specials; visibility paging)
VAR b28_took237_arrows = 0 // P2(B28): sect237 armoury 6-Arrows take flag

// ---------- P2(B28): dose slot counts (1 slot per potion set while >0) ----------
=== function b28_laumspur_slots() ===
{ b28_laumspur_potions > 0:
    ~ return 1
}
~ return 0

=== function b28_klorva_slots() ===
{ b28_klorva_doses > 0:
    ~ return 1
}
~ return 0

// ---------- Toolkit-required pack interfaces (P2 counts) ----------
// Per-book Backpack toggles + dose slots join shared pack + meals;
// cap via pack_cap (P3 wizard sets 10). Kai Weapon counts as a
// Special Item, never in pack space.
=== function pack_used() ===
// Tail terms: toggles Rope/Flute/Sabito/Andui/Wine/Gallowbrush/Ashexa + Laumspur slot + Klorva slot -- comment must never sit mid-expression (Ink // truncates the line).
~ return LIST_COUNT(pack) + meals + b28_has_rope + b28_has_flute + b28_has_sabito_root + b28_has_andui_flask + b28_has_rice_wine + b28_has_gallowbrush + b28_has_ashexa + b28_laumspur_slots() + b28_klorva_slots()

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

=== function b28_weapons_total() ===
// P2: 2-weapon cap counts Bow + Kirusami alongside LIST weapons
// (Kai Weapon sits outside the 2-weapon cap -- excluded).
~ return LIST_COUNT(weapons) + b28_has_bow + b28_has_kirusami

// ---------- P4(B28): Bow firing helpers (equipmnt quiver+arrow
// rule; strict gates/spends coded in enrich_p4) ----------
=== function b28_bow_held() ===
{ b28_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b28_use_arrow() ===
{ b28_bow_held() == 0:
    ~ return 0
}
{ b28_arrows > 0:
    ~ b28_arrows = b28_arrows - 1
    ~ return 1
}
~ return 0

=== function b28_fire_atonement() ===
// Arrow of Atonement firing spend (Special-Item token;
// sects65/6 releases, sects79/162 retrieval restores).
{ b28_has_arrow_of_atonement == 0:
    ~ return 0
}
~ b28_has_arrow_of_atonement = 0
~ return 1


=== function b28_can_take_all3() ===
// P2: sect192 all-three / swap pack gate -- enough free slots for
// every not-yet-held of Klorva dose slot / Sabito / Andui.
~ temp need28 = 0
{ b28_klorva_doses == 0:
    ~ need28 = need28 + 1
}
{ b28_has_sabito_root == 0:
    ~ need28 = need28 + 1
}
{ b28_has_andui_flask == 0:
    ~ need28 = need28 + 1
}
{ pack_used() + need28 <= pack_cap:
    ~ return 1
}
~ return 0

// ---------- P2(B28): Special Items held count (cap 12) ----------
=== function b28_special_count() ===
// P2(B28): Special Items held count (toolkit special LIST +
// per-book Special toggles). The toolkit Map token is excluded
// (a Map is not a Special Item). Xi-die + Angsei are EXCLUDED
// (record prints are cap-exempt: need not discard in their favour).
~ temp sc28 = LIST_COUNT(special)
{ special ? Map:
    ~ sc28 = sc28 - 1
}
{ b28_has_quiver == 1:
    ~ sc28 = sc28 + 1
}
{ b28_has_tome_of_tzu == 1:
    ~ sc28 = sc28 + 1
}
{ b28_has_arrow_of_atonement == 1:
    ~ sc28 = sc28 + 1
}
{ b28_kai_weapon != "":
    ~ sc28 = sc28 + 1
}
~ return sc28

// ---------- P2(B28): gold pouch helpers (ruling B; cap 50) ----------
=== function b28_gain_gold(n) ===
// Gain up to n Gold Crowns (cap 50); returns actual gained.
~ temp before28 = gold
~ gold = gold + n
{ gold > 50:
    ~ gold = 50
}
{ gold < 0:
    ~ gold = 0
}
~ return gold - before28

=== function b28_pay_gold(n) ===
// Pay up to n Gold Crowns (floor 0); returns actual paid.
~ temp before28p = gold
~ gold = gold - n
{ gold < 0:
    ~ gold = 0
}
{ gold > 50:
    ~ gold = 50
}
~ return before28p - gold

// ---------- P2(B28): meal structure (GH-exempt forced meals) ----------
=== function b28_require_meal() ===
// Grand Huntmastery hunt (return 2, no meal eaten) -> carried
// Meal (1) -> starve -3 END (0, actual delta in b28_last_starve).
// B28 census (p2-meals): exactly 6 forced-meal sects carry the
// unless-you-possess-Grand-Huntmastery sentence (sects7/9/89/97/
// 154/295, all lose 3), terrain-agnostic, no variant exists.
{ lw_dead == 1:
    ~ return 0
}
{ b28_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b28_last_starve = 3
- else:
    ~ b28_last_starve = lw_end
}
~ lw_end = lw_end - b28_last_starve
~ check_death()
~ return 0

// ---------- P2(B28): potion dose helpers (drink forms; P5 offer caller) ----------
=== function b28_drink_laumspur_potion() ===
// Swallow 1 Laumspur dose (+4 END capped, per sect87 print and
// equipmnt); returns actual healed (0 if none/dead/full -- full
// guard precedes consumption, no silent consume). Caller is the
// P5 post-combat offer tunnel (no P2 sect caller).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b28_laumspur_potions <= 0:
    ~ return 0
}
~ temp heal28 = lw_end + 4
{ heal28 > lw_end_max:
    ~ heal28 = lw_end_max
}
~ temp healed28 = heal28 - lw_end
~ lw_end = heal28
~ b28_laumspur_potions = b28_laumspur_potions - 1
~ return healed28

=== function b28_drink_klorva() ===
// Swallow 1 Klorva dose (+6 END capped, per sect192 print);
// returns actual healed (0 if none/dead/full -- full guard
// precedes consumption, no silent consume). Caller is the P5
// post-combat offer tunnel (no P2 sect caller).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b28_klorva_doses <= 0:
    ~ return 0
}
~ temp heal28k = lw_end + 6
{ heal28k > lw_end_max:
    ~ heal28k = lw_end_max
}
~ temp healed28k = heal28k - lw_end
~ lw_end = heal28k
~ b28_klorva_doses = b28_klorva_doses - 1
~ return healed28k

// ---------- P2(B28): deterministic lose pool (Kumal swap / records) ----------
// Chart order is not recorded by the hybrid LIST+toggle pack, so
// positional losses resolve in this fixed deterministic order
// (predecessor ruling).
=== function b28_lose_one_special() ===
// Deterministic first-held discardable Special by fixed precedence
// (sect192 swap erase-1-Special + discard-if-max pool for Tome /
// Arrow records); sets b28_lost_item. Excludes cap-exempt Xi-die /
// Angsei (worn/pocket, record prints) and the Kai Weapon (never
// discarded). Generic LIST specials have no pool branch: B28
// attainable generic set is toolkit Map (excluded) only at P2;
// P3 veteran carryover may extend this pool.
{ b28_has_tome_of_tzu == 1:
    ~ b28_has_tome_of_tzu = 0
    ~ b28_lost_item = "Tome of Tzu"
    ~ return 1
}
{ b28_has_arrow_of_atonement == 1:
    ~ b28_has_arrow_of_atonement = 0
    ~ b28_lost_item = "Arrow of Atonement"
    ~ return 1
}
{ b28_has_quiver == 1:
    ~ b28_has_quiver = 0
    ~ b28_arrows = 0
    ~ b28_lost_item = "Quiver"
    ~ return 1
}
~ b28_lost_item = ""
~ return 0

// P5 COMBAT BEGIN
// ---------- P5(B28): combat clone (replaces the P0 stub) ----------
// Lean B28 clone mirroring the B27 pattern (sect-side setters before
// the call, b28_clear_combat_flags at every exit). B28-live readers
// only: flat CS mod (b28_combat_cs_mod setter: add-digit x10,
// verb-only sect39 -4 / sect200 conditional +3), ignore-enemy-loss
// rounds (b28_ignore_eloss_rounds setter sects18=2/243=1), one-combat
// Kai-weapon loss (b28_kai_weapon_loss setter sects106/172/225),
// named Kai deltas over the +5 base (b28_kai_named_delta setters:
// Magnara +3 sect76, Valiance +3 sect200; possession+loss gated),
// FN7-9 judgement foe-CS mod (b28_foe_cs_mod setter sects71/136/254:
// Illuminatus +2 / Kaistar +2 / Valiance+Kai-alchemy-or-Magi-magic
// +3 on foe CS while held), Kirusami held +1 player CS / Angsei
// worn -2 foe CS (sect237 census, possession terms below), Grand
// Weaponmastery +5 / retained bare-handed cancel (no retained
// numeric term in B28 frontmatter), Kai-surge toggle +8 / GM
// Mindblast +4 / retained Psi-surge +4 / retained Mindblast +2
// (B27 priority form; NO immunity family proven in B28 -- immune_mb
// stays 0 at every call, every psychic form stays open), Deliverance
// +20 once per adventure, and the post-combat potion offer tunnel
// (Laumspur after-combat print; Klorva B27-offer form).

VAR b28_kai_named_delta = 0 // P5(B28): named Kai Weapon trigger extra over the +5 base (Magnara +3 sect76 / Valiance +3 sect200; sect-side conditional setters, cleared at combat exits)
VAR b28_combat_cs_mod = 0 // P5(B28): sect-side flat CS mod this combat (add-digit x10 / sect39 -4 / sect200 conditional +3; cleared at combat exits)
VAR b28_foe_cs_mod = 0 // P5(B28): sect-side foe CS mod this combat (FN7-9 judgement blocks sects71/136/254; cleared at combat exits)
VAR b28_ignore_eloss_rounds = 0 // P5(B28): enemy ENDURANCE losses ignored for the first N rounds (sects18=2/243=1; cleared at combat exits)
VAR b28_kai_weapon_loss = 0 // P5(B28): Kai Weapon unavailable this combat (sect-side setters sects106/172/225; possession VAR held; cleared at combat exits)
VAR b28_kai_surge = 0 // P5(B28): Kai-surge toggle (set at clone entry when GM KaiSurge held; cleared at combat exits)
VAR b28_kai_bonus = 8 // P5(B28): Kai-surge CS bonus (discplnz +8)
VAR b28_kai_cost = 1 // P5(B28): Kai-surge ENDURANCE cost per round (discplnz 1)
VAR b28_deliverance_used = 0 // P5(B28): Deliverance +20 emergency heal spent this adventure (discplnz; B27 once-per-adventure form; cleared at creation resets)

=== function b28_clear_combat_flags() ===
// Clears every per-combat setter at every clone exit. NOT cleared
// here (by design): b28_deliverance_used (adventure-standing;
// cleared at creation resets).
~ b28_kai_named_delta = 0
~ b28_combat_cs_mod = 0
~ b28_foe_cs_mod = 0
~ b28_ignore_eloss_rounds = 0
~ b28_kai_weapon_loss = 0
~ b28_kai_surge = 0
~ b28_kai_bonus = 8
~ b28_kai_cost = 1
~ return 1

=== function b28_kai_active(immune_mb) ===
// Kai-surge +8 toggle: GM KaiSurge held (toggle set at clone entry),
// END>6. No B28 immunity family blocks any psychic form
// (immune_mb is 0 at every call; postal form kept for B27 parity).
{ b28_kai_surge == 0:
    ~ return 0
}
{ b28_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b28_psi_active(immune_mb) ===
// Retained Psi-surge (+4, cost 2/round in the clone): stacks with
// Kai-surge; when Kai-surge is inactive the GM Mindblast fallback
// (+4 free) keeps precedence (B27 form). No immunity form blocks it
// in B28.
{ lw_end <= 6:
    ~ return 0
}
{ b28_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b28_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b28_bonus_psychic(immune_mb) ===
// Priority (B27 clone form): Kai-surge toggle +8 AND retained
// Psi-surge +4 stack; else GM Kai-surge Mindblast +4 free (lesser
// form, exclusive with Kai-surge); else retained Psi-surge +4;
// else retained Mindblast +2 free (all Grand Masters retain the
// basic discipline). Surges need END>6; immune_mb (0 at every B28
// call) would block Mindblast forms only.
~ temp base = 0
{ b28_kai_active(immune_mb) == 1:
    ~ base = base + b28_kai_bonus
    { b28_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b28_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ base = 4
}
{ base == 0 and b28_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0:
    ~ base = 2
}
~ return base

=== function b28_kai_term() ===
// Kai Weapon term: +5 base while possessed (b28_kai_weapon != "")
// plus the sect-side named delta, whole term 0 while the one-combat
// loss flag is set (sects106/172/225) -- possession VAR itself is
// held throughout, only the combat term is suppressed. Floored at 0
// (delta max(0) form: setters only ever add, the floor guards the
// term invariant).
~ temp kai_term = 0
{ b28_kai_weapon != "" and b28_kai_weapon_loss == 0:
    ~ kai_term = 5 + b28_kai_named_delta
    { kai_term < 0:
        ~ kai_term = 0
    }
}
~ return kai_term

=== function b28_gwm_has_melee() ===
// Grand Weaponmastery mastered melee held: a mastered type in the
// weapons LIST, or the Kai Weapon TYPE mastered
// (b28_gwm_with_kai_type, P3 helper). Bone Sword counts as a Sword
// type (toolkit WS rule; B27 gwm form). Suppressed while the Kai
// weapon is one-combat-lost (the type-mastery leg reads the held
// weapon; LIST legs stand on their own).
{ weapons ? Axe and b28_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b28_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b28_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b28_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b28_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b28_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b28_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b28_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b28_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b28_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b28_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b28_kai_weapon_loss == 0 and b28_gwm_with_kai_type() == 1:
    ~ return 1
}
~ return 0

=== function b28_bonus_weaponmastery() ===
// Weaponskill terms (B28 frontmatter governs): basic Weaponskill
// is retained proficiency (no numeric term printed in B28
// discplnz -- the toolkit bonus_weaponskill +2 is inert here:
// disciplines LIST empty at wizard sync, B27 evidence form); the
// retained term is the unarmed-penalty cancel only (in
// b28_effective_cs). Grand Weaponmastery +5 with a mastered melee
// weapon held (discplnz / equipmnt). Suppressed entirely while the
// Kai weapon is one-combat-lost (sects106/172/225 fight without
// the Kai Weapon: no GWM type term, no weaponskill term).
{ b28_kai_weapon_loss == 1:
    ~ return 0
}
{ b28_has_gm(GrandWeaponmastery) == 1 and b28_gwm_has_melee() == 1:
    ~ return 5
}
~ return 0

=== function b28_effective_cs(immune_mb) ===
// Toolkit base (Mindblast/Weaponskill/potion/shield terms are inert
// 0 in B28: disciplines LIST empty at wizard sync, no Shield/Silver
// grants; unarmed -4 applies when the weapons LIST is empty) plus
// the B28-live terms below. Kai Weapon term (possession + loss
// gated, see b28_kai_term) plus the sect-side flat combat_cs_mod,
// plus Kirusami held +1 (sect237 print, b28_has_kirusami). The held
// Kai weapon (or retained Weaponmastery) cancels the toolkit
// unarmed -4 (exactly one +4: Kai cancel only without retained
// Weaponmastery, retained cancel otherwise -- B27 form; both
// suppressed while the Kai weapon is one-combat-lost).
~ temp cs = effective_cs(immune_mb)
~ cs = cs + b28_bonus_weaponmastery()
~ cs = cs + b28_bonus_psychic(immune_mb)
~ cs = cs + b28_kai_term()
{ b28_combat_cs_mod != 0:
    ~ cs = cs + b28_combat_cs_mod
}
{ b28_has_kirusami == 1 and b28_kai_weapon_loss == 0:
    ~ cs = cs + 1
}
{ suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and b28_kai_weapon_loss == 0:
    { b28_has_retained(RetWeaponmastery) == 1:
        ~ cs = cs + 4
    }
    { b28_kai_weapon != "" and b28_has_retained(RetWeaponmastery) == 0:
        ~ cs = cs + 4
    }
}
~ return cs

=== function b28_foe_term() ===
// Foe CS term for the clone ratio: Angsei worn -2 (sect237 print,
// b28_has_angsei; cap-exempt worn Special) plus the sect-side
// FN7-9 judgement foe mod (sects71/136/254). No floor: printed
// digits only.
~ temp foe_term = b28_foe_cs_mod
{ b28_has_angsei == 1:
    ~ foe_term = foe_term - 2
}
~ return foe_term

=== b28_offer_potions ===
// Post-combat offer (win exits tunnel here): Laumspur doses (+4 END
// each via b28_drink_laumspur_potion; sect87 + equipmnt prints:
// swallowed after combat) and Klorva doses (+6 END each via
// b28_drink_klorva; B27 offer form). Guards mirror at entry and
// loop top (dead / full END / no Laumspur AND no Klorva doses);
// helpers carry the same guards, so a full-END win never silently
// consumes. Single looping gather, 3 choices.
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b28_laumspur_potions <= 0 and b28_klorva_doses <= 0:
    ->->
}
- (loop)
{ lw_dead == 1:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{ b28_laumspur_potions <= 0 and b28_klorva_doses <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur doses {b28_laumspur_potions}, Klorva doses {b28_klorva_doses}.**
+ { b28_laumspur_potions > 0 } [Drink a Potion of Laumspur.] **Drink a Potion of Laumspur.** ->
    ~ temp lp_before = lw_end
    ~ b28_drink_laumspur_potion()
    {""}**Drank Potion of Laumspur (+{lw_end - lp_before} END). (END: {lw_end})**
    -> loop
+ { b28_klorva_doses > 0 } [Drink Klorva.] **Drink Klorva.** ->
    ~ temp kl_before = lw_end
    ~ b28_drink_klorva()
    {""}**Drank Klorva (+{lw_end - kl_before} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must
// not recompute after round costs / Deliverance). Foe CS is
// ecs + b28_foe_term() (Angsei -2 / FN foe mod). Round counting:
// round increments at loop top (R1: win_rounds recorder removed,
// B28 has 0 win-in-N-rounds legs in source census).
{ lw_dead == 1:
    ~ b28_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b28_kai_surge = 0
// Surge reset at entry (named-delta/combat_cs_mod/foe_cs_mod/
// ignore-eloss/kai-loss setters deliberately NOT reset here --
// their sect-side setters run before this call).
{ b28_has_gm(KaiSurge) == 1:
    ~ b28_kai_surge = 1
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
~ cs_now = b28_effective_cs(immune_mb)
~ ratio = b28_effective_cs(immune_mb) - (ecs + b28_foe_term())
~ kai_now = b28_kai_active(immune_mb)
~ psi_now = b28_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b28_ignore_eloss_rounds > 0 and round <= b28_ignore_eloss_rounds:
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
    ~ kai_loss = b28_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b28_has_gm(Deliverance) == 1 and b28_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b28_deliverance_used = 1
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
    {""}**R{round} {name} C{ecs + b28_foe_term()} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b28_clear_combat_flags()
    ~ combat_result = "win"
    -> b28_offer_potions ->
    ->->
}
{ lw_dead == 1:
    ~ b28_clear_combat_flags()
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
    ~ b28_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop
// P5 COMBAT END

// P3 WIZARD BEGIN
// ---------- P3(B28): creation wizard (generated by enrich_p3.py; do not hand-edit between the markers) ----------
// Retained prior Kai disciplines (discplnz: proficient in all basic Kai/Magnakai disciplines);
// the Curing tick reads RetCuring. Undo stacks serve the max quotas (GM 12 / GWM 8).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)
VAR b28_undo1 = ()
VAR b28_undo2 = ()
VAR b28_undo3 = ()
VAR b28_undo4 = ()
VAR b28_undo5 = ()
VAR b28_undo6 = ()
VAR b28_undo7 = ()
VAR b28_undo8 = ()
VAR b28_undo9 = ()
VAR b28_undo10 = ()
VAR b28_undo11 = ()
VAR b28_undo12 = ()
VAR b28_gwm_undo1 = ()
VAR b28_gwm_undo2 = ()
VAR b28_gwm_undo3 = ()
VAR b28_gwm_undo4 = ()
VAR b28_gwm_undo5 = ()
VAR b28_gwm_undo6 = ()
VAR b28_gwm_undo7 = ()
VAR b28_gwm_undo8 = ()
VAR b28_vet_pouch_raw = -1
VAR b28_wiz_completions = 0
VAR b28_disc_quota = 5
VAR b28_gwm_quota = 1
VAR b28_cs_min = 25
VAR b28_cs_max = 34
VAR b28_end_min = 30
VAR b28_end_max = 39
VAR b28_carried_gc = 0
VAR b28_fresh_gc = 0
VAR b28_kai_name = ""
VAR b28_curing_used = 0
VAR b28_imp_animal_mastery = 0
VAR b28_imp_assimilance = 0
VAR b28_imp_astrology = 0
VAR b28_imp_herbmastery = 0
VAR b28_imp_elementalism = 0
VAR b28_imp_bardsmanship = 0
VAR b28_imp_grand_weaponmastery = 0
VAR b28_imp_grand_pathsmanship = 0
VAR b28_imp_deliverance = 0
VAR b28_imp_telegnosis = 0
VAR b28_imp_grand_huntmastery = 0
VAR b28_imp_kai_surge = 0
VAR b28_imp_kai_screen = 0
VAR b28_imp_magi_magic = 0
VAR b28_imp_grand_nexus = 0
VAR b28_imp_kai_alchemy = 0

=== function b28_has_retained(d) ===
~ return retained ? d

=== function b28_gwm_with_kai_type() ===
// Interface for the P5 combat clone (Grand Weaponmastery held for
// the wielded Kai Weapon TYPE; Short Sword mastery counts for a
// Sword-type Kai Weapon). No P2 sect reader. R2: name guard --
// the sect139 steal restores name-only (sects12/128), so the
// retained TYPE must not grant the bonus while name is empty
// (b28_kai_term possession-guard form).
{ b28_has_gm(GrandWeaponmastery) == 0:
    ~ return 0
}
{ b28_kai_weapon == "":
    ~ return 0
}
{ b28_kai_weapon_type == "Axe" and b28_gwm ? GWM_Axe:
    ~ return 1
}
{ b28_kai_weapon_type == "Sword" and b28_gwm ? GWM_Sword:
    ~ return 1
}
{ b28_kai_weapon_type == "Sword" and b28_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b28_kai_weapon_type == "Broadsword" and b28_gwm ? GWM_Broadsword:
    ~ return 1
}
~ return 0

=== function b28_curing_tick(fought) ===
// P3(B28): Curing restores 1 END per section passed through with no
// further combat, max 10 END per adventure (discplnz Curing entry).
// Wired by the enrich_p3 generic pass on every healing(0) knot.
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b28_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b28_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b28_curing_used = b28_curing_used + 1
~ return 1

=== function b28_reset_gear() ===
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
~ b28_has_bow = 0
~ b28_arrows = 0
~ b28_kai_weapon = ""
~ b28_kai_weapon_type = ""
~ b28_kai_weapon_lost = ""
~ b28_has_quiver = 0
~ b28_has_rope = 0
~ b28_has_flute = 0
~ b28_has_sabito_root = 0
~ b28_has_andui_flask = 0
~ b28_has_rice_wine = 0
~ b28_has_gallowbrush = 0
~ b28_has_ashexa = 0
~ b28_has_tome_of_tzu = 0
~ b28_has_arrow_of_atonement = 0
~ b28_has_xi_die = 0
~ b28_has_angsei = 0
~ b28_has_kirusami = 0
~ b28_laumspur_potions = 0
~ b28_klorva_doses = 0
~ b28_last_starve = 3
~ b28_lost_item = ""
~ b28_took87_laumspur = 0
~ b28_took227_meals = 0
~ b28_armoury_page = 0
~ b28_took237_arrows = 0
~ b28_kai_named_delta = 0
~ b28_combat_cs_mod = 0
~ b28_foe_cs_mod = 0
~ b28_ignore_eloss_rounds = 0
~ b28_kai_weapon_loss = 0
~ b28_kai_surge = 0
~ b28_kai_bonus = 8
~ b28_kai_cost = 1
~ b28_deliverance_used = 0
~ return 1

=== function b28_wiz_reset() ===
~ disciplines = ()
~ grand_master = ()
~ b28_gwm = ()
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
~ b28_undo1 = ()
~ b28_undo2 = ()
~ b28_undo3 = ()
~ b28_undo4 = ()
~ b28_undo5 = ()
~ b28_undo6 = ()
~ b28_undo7 = ()
~ b28_undo8 = ()
~ b28_undo9 = ()
~ b28_undo10 = ()
~ b28_undo11 = ()
~ b28_undo12 = ()
~ b28_gwm_undo1 = ()
~ b28_gwm_undo2 = ()
~ b28_gwm_undo3 = ()
~ b28_gwm_undo4 = ()
~ b28_gwm_undo5 = ()
~ b28_gwm_undo6 = ()
~ b28_gwm_undo7 = ()
~ b28_gwm_undo8 = ()
~ b28_vet_pouch_raw = -1
~ b28_wiz_completions = 0
~ b28_disc_quota = 5
~ b28_gwm_quota = 1
~ b28_cs_min = 25
~ b28_cs_max = 34
~ b28_end_min = 30
~ b28_end_max = 39
~ b28_carried_gc = 0
~ b28_fresh_gc = 0
~ gold = 0
~ b28_rank_level = 5
~ b28_curing_used = 0
~ b28_kai_name = ""
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b28_imp_animal_mastery = 0
~ b28_imp_assimilance = 0
~ b28_imp_astrology = 0
~ b28_imp_herbmastery = 0
~ b28_imp_elementalism = 0
~ b28_imp_bardsmanship = 0
~ b28_imp_grand_weaponmastery = 0
~ b28_imp_grand_pathsmanship = 0
~ b28_imp_deliverance = 0
~ b28_imp_telegnosis = 0
~ b28_imp_grand_huntmastery = 0
~ b28_imp_kai_surge = 0
~ b28_imp_kai_screen = 0
~ b28_imp_magi_magic = 0
~ b28_imp_grand_nexus = 0
~ b28_imp_kai_alchemy = 0
~ b28_reset_gear()
~ pack_cap = 10
~ return 1

=== function b28_sync_new_discs() ===
// Improved-discipline flags only (ruling D; imprvdsc tiers, cumulative):
// Superior tier on any veteran path, then Sentinel/Defender/Guardian
// tiers gated on rank, then the Sun Knight tier (Grand Nexus and
// Kai-alchemy flags; its Grand Weaponmastery, Grand Pathsmanship,
// Deliverance, Telegnosis, Astrology and Bardsmanship entries share
// the cumulative flags above), then the Sun Lord tier re-asserted
// below with no else branch, then the Sun Thane tier re-asserted
// below with no else branch (its 8 imprvdsc disciplines share
// cumulative flags; setting 1 at rank >= 12 never clears a
// lower-tier flag). No sect/combat reader consumes them.
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b28_imp_animal_mastery = 1
- else:
    ~ b28_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b28_imp_assimilance = 1
- else:
    ~ b28_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b28_imp_astrology = 1
- else:
    ~ b28_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b28_imp_herbmastery = 1
- else:
    ~ b28_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b28_imp_elementalism = 1
- else:
    ~ b28_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b28_imp_bardsmanship = 1
- else:
    ~ b28_imp_bardsmanship = 0
}
{ b28_rank_level >= 7 and grand_master ? GrandWeaponmastery:
    ~ b28_imp_grand_weaponmastery = 1
- else:
    ~ b28_imp_grand_weaponmastery = 0
}
{ b28_rank_level >= 7 and grand_master ? GrandPathsmanship:
    ~ b28_imp_grand_pathsmanship = 1
- else:
    ~ b28_imp_grand_pathsmanship = 0
}
{ b28_rank_level >= 8 and grand_master ? Deliverance:
    ~ b28_imp_deliverance = 1
- else:
    ~ b28_imp_deliverance = 0
}
{ b28_rank_level >= 8 and grand_master ? Telegnosis:
    ~ b28_imp_telegnosis = 1
- else:
    ~ b28_imp_telegnosis = 0
}
{ b28_rank_level >= 9 and grand_master ? GrandHuntmastery:
    ~ b28_imp_grand_huntmastery = 1
- else:
    ~ b28_imp_grand_huntmastery = 0
}
{ b28_rank_level >= 9 and grand_master ? KaiSurge:
    ~ b28_imp_kai_surge = 1
- else:
    ~ b28_imp_kai_surge = 0
}
{ b28_rank_level >= 9 and grand_master ? KaiScreen:
    ~ b28_imp_kai_screen = 1
- else:
    ~ b28_imp_kai_screen = 0
}
{ b28_rank_level >= 9 and grand_master ? MagiMagic:
    ~ b28_imp_magi_magic = 1
- else:
    ~ b28_imp_magi_magic = 0
}
{ b28_rank_level >= 10 and grand_master ? GrandNexus:
    ~ b28_imp_grand_nexus = 1
- else:
    ~ b28_imp_grand_nexus = 0
}
{ b28_rank_level >= 10 and grand_master ? KaiAlchemy:
    ~ b28_imp_kai_alchemy = 1
- else:
    ~ b28_imp_kai_alchemy = 0
}
{ b28_rank_level >= 11 and grand_master ? GrandWeaponmastery:
    ~ b28_imp_grand_weaponmastery = 1
}
{ b28_rank_level >= 11 and grand_master ? Herbmastery:
    ~ b28_imp_herbmastery = 1
}
{ b28_rank_level >= 11 and grand_master ? Assimilance:
    ~ b28_imp_assimilance = 1
}
{ b28_rank_level >= 11 and grand_master ? GrandHuntmastery:
    ~ b28_imp_grand_huntmastery = 1
}
{ b28_rank_level >= 11 and grand_master ? KaiSurge:
    ~ b28_imp_kai_surge = 1
}
{ b28_rank_level >= 11 and grand_master ? Telegnosis:
    ~ b28_imp_telegnosis = 1
}
{ b28_rank_level >= 11 and grand_master ? MagiMagic:
    ~ b28_imp_magi_magic = 1
}
{ b28_rank_level >= 11 and grand_master ? Bardsmanship:
    ~ b28_imp_bardsmanship = 1
}
{ b28_rank_level >= 12 and grand_master ? Astrology:
    ~ b28_imp_astrology = 1
}
{ b28_rank_level >= 12 and grand_master ? AnimalMastery:
    ~ b28_imp_animal_mastery = 1
}
{ b28_rank_level >= 12 and grand_master ? GrandHuntmastery:
    ~ b28_imp_grand_huntmastery = 1
}
{ b28_rank_level >= 12 and grand_master ? Deliverance:
    ~ b28_imp_deliverance = 1
}
{ b28_rank_level >= 12 and grand_master ? Elementalism:
    ~ b28_imp_elementalism = 1
}
{ b28_rank_level >= 12 and grand_master ? GrandPathsmanship:
    ~ b28_imp_grand_pathsmanship = 1
}
{ b28_rank_level >= 12 and grand_master ? KaiScreen:
    ~ b28_imp_kai_screen = 1
}
{ b28_rank_level >= 12 and grand_master ? KaiAlchemy:
    ~ b28_imp_kai_alchemy = 1
}
~ return 1

=== function b28_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b28_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b28_undo1 = d
}
{ n == 1:
    ~ b28_undo2 = d
}
{ n == 2:
    ~ b28_undo3 = d
}
{ n == 3:
    ~ b28_undo4 = d
}
{ n == 4:
    ~ b28_undo5 = d
}
{ n == 5:
    ~ b28_undo6 = d
}
{ n == 6:
    ~ b28_undo7 = d
}
{ n == 7:
    ~ b28_undo8 = d
}
{ n == 8:
    ~ b28_undo9 = d
}
{ n == 9:
    ~ b28_undo10 = d
}
{ n == 10:
    ~ b28_undo11 = d
}
{ n == 11:
    ~ b28_undo12 = d
}
{ n < 12:
    ~ grand_master += d
}
->->

=== b28_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 12:
    ~ grand_master -= b28_undo12
    ~ b28_undo12 = ()
}
{ n == 11:
    ~ grand_master -= b28_undo11
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 10:
    ~ grand_master -= b28_undo10
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 9:
    ~ grand_master -= b28_undo9
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 8:
    ~ grand_master -= b28_undo8
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 7:
    ~ grand_master -= b28_undo7
    ~ b28_undo7 = ()
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 6:
    ~ grand_master -= b28_undo6
    ~ b28_undo6 = ()
    ~ b28_undo7 = ()
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 5:
    ~ grand_master -= b28_undo5
    ~ b28_undo5 = ()
    ~ b28_undo6 = ()
    ~ b28_undo7 = ()
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 4:
    ~ grand_master -= b28_undo4
    ~ b28_undo4 = ()
    ~ b28_undo5 = ()
    ~ b28_undo6 = ()
    ~ b28_undo7 = ()
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 3:
    ~ grand_master -= b28_undo3
    ~ b28_undo3 = ()
    ~ b28_undo4 = ()
    ~ b28_undo5 = ()
    ~ b28_undo6 = ()
    ~ b28_undo7 = ()
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 2:
    ~ grand_master -= b28_undo2
    ~ b28_undo2 = ()
    ~ b28_undo3 = ()
    ~ b28_undo4 = ()
    ~ b28_undo5 = ()
    ~ b28_undo6 = ()
    ~ b28_undo7 = ()
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
{ n == 1:
    ~ grand_master -= b28_undo1
    ~ b28_undo1 = ()
    ~ b28_undo2 = ()
    ~ b28_undo3 = ()
    ~ b28_undo4 = ()
    ~ b28_undo5 = ()
    ~ b28_undo6 = ()
    ~ b28_undo7 = ()
    ~ b28_undo8 = ()
    ~ b28_undo9 = ()
    ~ b28_undo10 = ()
    ~ b28_undo11 = ()
    ~ b28_undo12 = ()
}
->->

=== function b28_gwm_can_undo(quota) ===
{ LIST_COUNT(b28_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b28_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b28_gwm_learn(w) ===
~ temp n = LIST_COUNT(b28_gwm)
{ n == 0:
    ~ b28_gwm_undo1 = w
}
{ n == 1:
    ~ b28_gwm_undo2 = w
}
{ n == 2:
    ~ b28_gwm_undo3 = w
}
{ n == 3:
    ~ b28_gwm_undo4 = w
}
{ n == 4:
    ~ b28_gwm_undo5 = w
}
{ n == 5:
    ~ b28_gwm_undo6 = w
}
{ n == 6:
    ~ b28_gwm_undo7 = w
}
{ n == 7:
    ~ b28_gwm_undo8 = w
}
{ n < 8:
    ~ b28_gwm += w
}
->->

=== b28_gwm_undo ===
~ temp n = LIST_COUNT(b28_gwm)
{ n == 8:
    ~ b28_gwm -= b28_gwm_undo8
    ~ b28_gwm_undo8 = ()
}
{ n == 7:
    ~ b28_gwm -= b28_gwm_undo7
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ n == 6:
    ~ b28_gwm -= b28_gwm_undo6
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ n == 5:
    ~ b28_gwm -= b28_gwm_undo5
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ n == 4:
    ~ b28_gwm -= b28_gwm_undo4
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ n == 3:
    ~ b28_gwm -= b28_gwm_undo3
    ~ b28_gwm_undo3 = ()
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ n == 2:
    ~ b28_gwm -= b28_gwm_undo2
    ~ b28_gwm_undo2 = ()
    ~ b28_gwm_undo3 = ()
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ n == 1:
    ~ b28_gwm -= b28_gwm_undo1
    ~ b28_gwm_undo1 = ()
    ~ b28_gwm_undo2 = ()
    ~ b28_gwm_undo3 = ()
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
->->

=== function b28_wiz_weapons_total() ===
~ return LIST_COUNT(weapons) + b28_has_bow

=== function b28_can_take_bow() ===
{ b28_has_bow == 1:
    ~ return 0
}
{ b28_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// Creation dispatcher: pack cap 10 set here and again in b28_wiz_reset.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero, or Veteran hero from completed Books 21-27?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran: manual reconstruction of a completer of Books 21-27 (no
// cross-book save import): completions 1-7 set disc quota 5+c, GWM
// quota 1+c, CS stepper 25-34 folded +1/completion, END stepper
// 30-39 folded +2/completion, rank_level 5+c (Superior/Sentinel/
// Defender/Guardian/Sun Knight/Sun Lord/Sun Thane). Carried Gold Crowns stepper 0-50
// plus one fresh pouch roll RNT+20 capped 50, carried Kai Weapon
// picker, Weapons <=2 + Bow/Quiver, Pack Rope/Flute/1 Laumspur dose/
// Meals stepper. NO kit repick, NO pocket-Specials pages (B28 P2
// declared no carryover specials beyond Quiver/Kai Weapon/kit toggles; none invented).
=== veteran_character ===
~ b28_wiz_reset()
~ veteran_mode = 1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_completions
- (vet_completions)
{""}**Veteran: how many previous New Order adventures (Books 21-27) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines). Five completions: Sun Knight rank (10 Disciplines). Six completions: Sun Lord rank (11 Disciplines). Seven completions: Sun Thane rank (12 Disciplines).**
+ [Completed 1 previous adventure] **Completed 1 previous adventure** ->
    ~ b28_wiz_completions = 1
    ~ b28_disc_quota = 6
    ~ b28_gwm_quota = 2
    ~ b28_cs_min = 26
    ~ b28_cs_max = 35
    ~ b28_end_min = 32
    ~ b28_end_max = 41
    ~ b28_rank_level = 6
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    { LIST_COUNT(grand_master) > b28_disc_quota:
        ~ grand_master = ()
        ~ b28_undo1 = ()
        ~ b28_undo2 = ()
        ~ b28_undo3 = ()
        ~ b28_undo4 = ()
        ~ b28_undo5 = ()
        ~ b28_undo6 = ()
        ~ b28_undo7 = ()
        ~ b28_undo8 = ()
        ~ b28_undo9 = ()
        ~ b28_undo10 = ()
        ~ b28_undo11 = ()
        ~ b28_undo12 = ()
    }
    { LIST_COUNT(b28_gwm) > b28_gwm_quota:
        ~ b28_gwm = ()
        ~ b28_gwm_undo1 = ()
        ~ b28_gwm_undo2 = ()
        ~ b28_gwm_undo3 = ()
        ~ b28_gwm_undo4 = ()
        ~ b28_gwm_undo5 = ()
        ~ b28_gwm_undo6 = ()
        ~ b28_gwm_undo7 = ()
        ~ b28_gwm_undo8 = ()
    }
    ~ b28_sync_new_discs()
    -> vet_cs
+ [Completed 2 previous adventures] **Completed 2 previous adventures** ->
    ~ b28_wiz_completions = 2
    ~ b28_disc_quota = 7
    ~ b28_gwm_quota = 3
    ~ b28_cs_min = 27
    ~ b28_cs_max = 36
    ~ b28_end_min = 34
    ~ b28_end_max = 43
    ~ b28_rank_level = 7
    ~ lw_cs = 27
    ~ lw_end_max = 34
    ~ lw_end = 34
    { LIST_COUNT(grand_master) > b28_disc_quota:
        ~ grand_master = ()
        ~ b28_undo1 = ()
        ~ b28_undo2 = ()
        ~ b28_undo3 = ()
        ~ b28_undo4 = ()
        ~ b28_undo5 = ()
        ~ b28_undo6 = ()
        ~ b28_undo7 = ()
        ~ b28_undo8 = ()
        ~ b28_undo9 = ()
        ~ b28_undo10 = ()
        ~ b28_undo11 = ()
        ~ b28_undo12 = ()
    }
    { LIST_COUNT(b28_gwm) > b28_gwm_quota:
        ~ b28_gwm = ()
        ~ b28_gwm_undo1 = ()
        ~ b28_gwm_undo2 = ()
        ~ b28_gwm_undo3 = ()
        ~ b28_gwm_undo4 = ()
        ~ b28_gwm_undo5 = ()
        ~ b28_gwm_undo6 = ()
        ~ b28_gwm_undo7 = ()
        ~ b28_gwm_undo8 = ()
    }
    ~ b28_sync_new_discs()
    -> vet_cs
+ [Completed 3 previous adventures] **Completed 3 previous adventures** ->
    ~ b28_wiz_completions = 3
    ~ b28_disc_quota = 8
    ~ b28_gwm_quota = 4
    ~ b28_cs_min = 28
    ~ b28_cs_max = 37
    ~ b28_end_min = 36
    ~ b28_end_max = 45
    ~ b28_rank_level = 8
    ~ lw_cs = 28
    ~ lw_end_max = 36
    ~ lw_end = 36
    { LIST_COUNT(grand_master) > b28_disc_quota:
        ~ grand_master = ()
        ~ b28_undo1 = ()
        ~ b28_undo2 = ()
        ~ b28_undo3 = ()
        ~ b28_undo4 = ()
        ~ b28_undo5 = ()
        ~ b28_undo6 = ()
        ~ b28_undo7 = ()
        ~ b28_undo8 = ()
        ~ b28_undo9 = ()
        ~ b28_undo10 = ()
        ~ b28_undo11 = ()
        ~ b28_undo12 = ()
    }
    { LIST_COUNT(b28_gwm) > b28_gwm_quota:
        ~ b28_gwm = ()
        ~ b28_gwm_undo1 = ()
        ~ b28_gwm_undo2 = ()
        ~ b28_gwm_undo3 = ()
        ~ b28_gwm_undo4 = ()
        ~ b28_gwm_undo5 = ()
        ~ b28_gwm_undo6 = ()
        ~ b28_gwm_undo7 = ()
        ~ b28_gwm_undo8 = ()
    }
    ~ b28_sync_new_discs()
    -> vet_cs
+ [Completed 4 previous adventures] **Completed 4 previous adventures** ->
    ~ b28_wiz_completions = 4
    ~ b28_disc_quota = 9
    ~ b28_gwm_quota = 5
    ~ b28_cs_min = 29
    ~ b28_cs_max = 38
    ~ b28_end_min = 38
    ~ b28_end_max = 47
    ~ b28_rank_level = 9
    ~ lw_cs = 29
    ~ lw_end_max = 38
    ~ lw_end = 38
    { LIST_COUNT(grand_master) > b28_disc_quota:
        ~ grand_master = ()
        ~ b28_undo1 = ()
        ~ b28_undo2 = ()
        ~ b28_undo3 = ()
        ~ b28_undo4 = ()
        ~ b28_undo5 = ()
        ~ b28_undo6 = ()
        ~ b28_undo7 = ()
        ~ b28_undo8 = ()
        ~ b28_undo9 = ()
        ~ b28_undo10 = ()
        ~ b28_undo11 = ()
        ~ b28_undo12 = ()
    }
    { LIST_COUNT(b28_gwm) > b28_gwm_quota:
        ~ b28_gwm = ()
        ~ b28_gwm_undo1 = ()
        ~ b28_gwm_undo2 = ()
        ~ b28_gwm_undo3 = ()
        ~ b28_gwm_undo4 = ()
        ~ b28_gwm_undo5 = ()
        ~ b28_gwm_undo6 = ()
        ~ b28_gwm_undo7 = ()
        ~ b28_gwm_undo8 = ()
    }
    ~ b28_sync_new_discs()
    -> vet_cs
+ [Completed 5 previous adventures] **Completed 5 previous adventures** ->
    ~ b28_wiz_completions = 5
    ~ b28_disc_quota = 10
    ~ b28_gwm_quota = 6
    ~ b28_cs_min = 30
    ~ b28_cs_max = 39
    ~ b28_end_min = 40
    ~ b28_end_max = 49
    ~ b28_rank_level = 10
    ~ lw_cs = 30
    ~ lw_end_max = 40
    ~ lw_end = 40
    { LIST_COUNT(grand_master) > b28_disc_quota:
        ~ grand_master = ()
        ~ b28_undo1 = ()
        ~ b28_undo2 = ()
        ~ b28_undo3 = ()
        ~ b28_undo4 = ()
        ~ b28_undo5 = ()
        ~ b28_undo6 = ()
        ~ b28_undo7 = ()
        ~ b28_undo8 = ()
        ~ b28_undo9 = ()
        ~ b28_undo10 = ()
        ~ b28_undo11 = ()
        ~ b28_undo12 = ()
    }
    { LIST_COUNT(b28_gwm) > b28_gwm_quota:
        ~ b28_gwm = ()
        ~ b28_gwm_undo1 = ()
        ~ b28_gwm_undo2 = ()
        ~ b28_gwm_undo3 = ()
        ~ b28_gwm_undo4 = ()
        ~ b28_gwm_undo5 = ()
        ~ b28_gwm_undo6 = ()
        ~ b28_gwm_undo7 = ()
        ~ b28_gwm_undo8 = ()
    }
    ~ b28_sync_new_discs()
    -> vet_cs
+ [Completed 6 previous adventures] **Completed 6 previous adventures** ->
    ~ b28_wiz_completions = 6
    ~ b28_disc_quota = 11
    ~ b28_gwm_quota = 7
    ~ b28_cs_min = 31
    ~ b28_cs_max = 40
    ~ b28_end_min = 42
    ~ b28_end_max = 51
    ~ b28_rank_level = 11
    ~ lw_cs = 31
    ~ lw_end_max = 42
    ~ lw_end = 42
    { LIST_COUNT(grand_master) > b28_disc_quota:
        ~ grand_master = ()
        ~ b28_undo1 = ()
        ~ b28_undo2 = ()
        ~ b28_undo3 = ()
        ~ b28_undo4 = ()
        ~ b28_undo5 = ()
        ~ b28_undo6 = ()
        ~ b28_undo7 = ()
        ~ b28_undo8 = ()
        ~ b28_undo9 = ()
        ~ b28_undo10 = ()
        ~ b28_undo11 = ()
        ~ b28_undo12 = ()
    }
    { LIST_COUNT(b28_gwm) > b28_gwm_quota:
        ~ b28_gwm = ()
        ~ b28_gwm_undo1 = ()
        ~ b28_gwm_undo2 = ()
        ~ b28_gwm_undo3 = ()
        ~ b28_gwm_undo4 = ()
        ~ b28_gwm_undo5 = ()
        ~ b28_gwm_undo6 = ()
        ~ b28_gwm_undo7 = ()
        ~ b28_gwm_undo8 = ()
    }
    ~ b28_sync_new_discs()
    -> vet_cs
+ [Completed all 7 previous adventures] **Completed all 7 previous adventures** ->
    ~ b28_wiz_completions = 7
    ~ b28_disc_quota = 12
    ~ b28_gwm_quota = 8
    ~ b28_cs_min = 32
    ~ b28_cs_max = 41
    ~ b28_end_min = 44
    ~ b28_end_max = 53
    ~ b28_rank_level = 12
    ~ lw_cs = 32
    ~ lw_end_max = 44
    ~ lw_end = 44
    { LIST_COUNT(grand_master) > b28_disc_quota:
        ~ grand_master = ()
        ~ b28_undo1 = ()
        ~ b28_undo2 = ()
        ~ b28_undo3 = ()
        ~ b28_undo4 = ()
        ~ b28_undo5 = ()
        ~ b28_undo6 = ()
        ~ b28_undo7 = ()
        ~ b28_undo8 = ()
        ~ b28_undo9 = ()
        ~ b28_undo10 = ()
        ~ b28_undo11 = ()
        ~ b28_undo12 = ()
    }
    { LIST_COUNT(b28_gwm) > b28_gwm_quota:
        ~ b28_gwm = ()
        ~ b28_gwm_undo1 = ()
        ~ b28_gwm_undo2 = ()
        ~ b28_gwm_undo3 = ()
        ~ b28_gwm_undo4 = ()
        ~ b28_gwm_undo5 = ()
        ~ b28_gwm_undo6 = ()
        ~ b28_gwm_undo7 = ()
        ~ b28_gwm_undo8 = ()
    }
    ~ b28_sync_new_discs()
    -> vet_cs
+ [Back to path] **Back to path** -> choose_path
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} ({b28_cs_min}-{b28_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < b28_cs_min:
        ~ lw_cs = b28_cs_min
    }
    { lw_cs > b28_cs_max:
        ~ lw_cs = b28_cs_max
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < b28_cs_min:
        ~ lw_cs = b28_cs_min
    }
    { lw_cs > b28_cs_max:
        ~ lw_cs = b28_cs_max
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < b28_cs_min:
        ~ lw_cs = b28_cs_min
    }
    { lw_cs > b28_cs_max:
        ~ lw_cs = b28_cs_max
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < b28_cs_min:
        ~ lw_cs = b28_cs_min
    }
    { lw_cs > b28_cs_max:
        ~ lw_cs = b28_cs_max
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to completions] **Back to completions** -> vet_completions
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} ({b28_end_min}-{b28_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < b28_end_min:
        ~ lw_end_max = b28_end_min
    }
    { lw_end_max > b28_end_max:
        ~ lw_end_max = b28_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < b28_end_min:
        ~ lw_end_max = b28_end_min
    }
    { lw_end_max > b28_end_max:
        ~ lw_end_max = b28_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < b28_end_min:
        ~ lw_end_max = b28_end_min
    }
    { lw_end_max > b28_end_max:
        ~ lw_end_max = b28_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < b28_end_min:
        ~ lw_end_max = b28_end_min
    }
    { lw_end_max > b28_end_max:
        ~ lw_end_max = b28_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold Crowns {b28_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**
+ [Gold -5] **Gold -5** ->
    ~ b28_carried_gc = b28_carried_gc - 5
    { b28_carried_gc < 0:
        ~ b28_carried_gc = 0
    }
    { b28_carried_gc > 50:
        ~ b28_carried_gc = 50
    }
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ b28_carried_gc = b28_carried_gc - 1
    { b28_carried_gc < 0:
        ~ b28_carried_gc = 0
    }
    { b28_carried_gc > 50:
        ~ b28_carried_gc = 50
    }
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ b28_carried_gc = b28_carried_gc + 1
    { b28_carried_gc < 0:
        ~ b28_carried_gc = 0
    }
    { b28_carried_gc > 50:
        ~ b28_carried_gc = 50
    }
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ b28_carried_gc = b28_carried_gc + 5
    { b28_carried_gc < 0:
        ~ b28_carried_gc = 0
    }
    { b28_carried_gc > 50:
        ~ b28_carried_gc = 50
    }
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
{ b28_fresh_gc == 0:
    ~ b28_fresh_gc = roll_rnt() + 20
}
~ gold = 0
~ temp total_gc_vet = b28_carried_gc + b28_fresh_gc
{ total_gc_vet > 50:
    ~ total_gc_vet = 50
}
~ temp gold_gain_vet = b28_gain_gold(total_gc_vet)
{ (b28_carried_gc + b28_fresh_gc) != b28_vet_pouch_raw:
    ~ b28_vet_pouch_raw = b28_carried_gc + b28_fresh_gc
    {""}**Pouch +{gold_gain_vet} Gold Crowns (carried {b28_carried_gc} Gold Crowns + fresh roll {b28_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**
}
-> vet_disc
- (vet_disc)
~ b28_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b28_has_gm(GrandWeaponmastery) == 0:
    ~ b28_gwm = ()
    ~ b28_gwm_undo1 = ()
    ~ b28_gwm_undo2 = ()
    ~ b28_gwm_undo3 = ()
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ LIST_COUNT(grand_master) >= b28_disc_quota:
    -> vet_disc_review
}
{""}**Veteran: choose {b28_disc_quota} Grand Master Disciplines (5 carried + {b28_wiz_completions} new, one per completed adventure). ({b28_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
{ b28_rank_level >= 12:
{""}**Rank Kai Grand Master Sun Thane.**
}
{ b28_rank_level == 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b28_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b28_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b28_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b28_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b28_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ { page == 0 and not b28_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b28_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b28_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b28_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b28_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b28_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b28_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b28_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b28_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b28_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b28_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b28_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b28_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b28_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b28_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b28_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b28_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b28_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b28_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b28_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b28_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b28_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b28_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b28_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b28_has_gm(Astrology) } [Astrology] **Astrology** -> b28_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b28_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b28_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b28_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b28_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b28_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b28_learn_gm(Bardsmanship) -> vet_disc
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
+ { b28_gm_can_undo(b28_disc_quota) == 1 } [Undo last] **Undo last** -> b28_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b28_sync_new_discs()
{ b28_rank_level >= 12:
{""}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Thane.**
}
{ b28_rank_level == 11:
{""}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Lord.**
}
{ b28_rank_level == 10:
{""}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Knight.**
}
{ b28_rank_level == 9:
{""}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**
}
{ b28_rank_level == 8:
{""}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**
}
{ b28_rank_level == 7:
{""}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**
}
{ b28_rank_level <= 6:
{""}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**
}
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b28_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b28_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b28_gwm = ()
    ~ b28_gwm_undo1 = ()
    ~ b28_gwm_undo2 = ()
    ~ b28_gwm_undo3 = ()
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b28_gwm) >= b28_gwm_quota:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose {b28_gwm_quota} weapons (1 Senior mastery + {b28_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b28_gwm_quota - LIST_COUNT(b28_gwm)} left.) Picked: {b28_gwm}.**
+ { wm_page == 0 and not (b28_gwm ? GWM_Axe) } [Axe] **Axe** -> b28_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_Sword) } [Sword] **Sword** -> b28_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b28_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b28_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_Mace) } [Mace] **Mace** -> b28_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b28_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Spear) } [Spear] **Spear** -> b28_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b28_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b28_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b28_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b28_gwm_can_undo(b28_gwm_quota) == 1 } [Undo last] **Undo last** -> b28_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery {b28_gwm_quota}: {b28_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b28_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b28_kai_weapon = "Spawnsmite"
    ~ b28_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b28_kai_weapon = "Alema"
    ~ b28_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b28_kai_weapon = "Magnara"
    ~ b28_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b28_kai_weapon = "Sunstrike"
    ~ b28_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b28_kai_weapon = "Kaistar"
    ~ b28_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b28_kai_weapon = "Valiance"
    ~ b28_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b28_kai_weapon = "Ulnarias"
    ~ b28_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b28_kai_weapon = "Raumas"
    ~ b28_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b28_kai_weapon = "Illuminatus"
    ~ b28_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b28_kai_weapon = "Firefall"
    ~ b28_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b28_kai_weapon_type} {b28_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b28_kai_weapon = ""
    ~ b28_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b28_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b28_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b28_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b28_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b28_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b28_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b28_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b28_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b28_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b28_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b28_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b28_has_bow == 1 or b28_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b28_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b28_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b28_has_quiver = 1
    ~ b28_arrows = 6
    -> vet_pack_rope
+ [No Quiver] **No Quiver** ->
    ~ b28_has_quiver = 0
    ~ b28_arrows = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_bow
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b28_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b28_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b28_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_quiver
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b28_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b28_has_flute = 1
    -> vet_pack_laumspur
+ [No Flute] **No Flute** ->
    ~ b28_has_flute = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion doses? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (b28_laumspur_potions > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    ~ b28_laumspur_potions = 1
    -> vet_meals
+ [No Laumspur] **No Laumspur** ->
    ~ b28_laumspur_potions = 0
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
~ b28_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and b28_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b28_has_bow == 1 and b28_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b28_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b28_has_bow}. Arrows {b28_arrows}. Kai Weapon {b28_kai_weapon_type} {b28_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b28_special_count()} incl. toggles). Flute {b28_has_flute}.**
{ b28_rank_level >= 12:
{""}**Rank Kai Grand Master Sun Thane.**
}
{ b28_rank_level == 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b28_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b28_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b28_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b28_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b28_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b28_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b28_special_count()} incl. toggles), Weapons {weapons}, Bow {b28_has_bow}, Arrows {b28_arrows}. Laumspur potion doses {b28_laumspur_potions}. Flute {b28_has_flute}. Kai Weapon {b28_kai_weapon_type} {b28_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**
{""}**Improved disciplines recorded (flags only, no mechanical effects): Animal Mastery {b28_imp_animal_mastery}, Assimilance {b28_imp_assimilance}, Astrology {b28_imp_astrology}, Herbmastery {b28_imp_herbmastery}, Elementalism {b28_imp_elementalism}, Bardsmanship {b28_imp_bardsmanship}, Grand Weaponmastery {b28_imp_grand_weaponmastery}, Grand Pathsmanship {b28_imp_grand_pathsmanship}, Deliverance {b28_imp_deliverance}, Telegnosis {b28_imp_telegnosis}, Grand Huntmastery {b28_imp_grand_huntmastery}, Kai Surge {b28_imp_kai_surge}, Kai Screen {b28_imp_kai_screen}, Magi Magic {b28_imp_magi_magic}, Grand Nexus {b28_imp_grand_nexus}, Kai Alchemy {b28_imp_kai_alchemy}.**
{ b28_rank_level >= 12:
{""}**Rank Kai Grand Master Sun Thane.**
}
{ b28_rank_level == 11:
{""}**Rank Kai Grand Master Sun Lord.**
}
{ b28_rank_level == 10:
{""}**Rank Kai Grand Master Sun Knight.**
}
{ b28_rank_level == 9:
{""}**Rank Kai Grand Master Guardian.**
}
{ b28_rank_level == 8:
{""}**Rank Kai Grand Master Defender.**
}
{ b28_rank_level == 7:
{""}**Rank Kai Grand Master Sentinel.**
}
{ b28_rank_level <= 6:
{""}**Rank Kai Grand Master Superior.**
}
->->

// Senior creation in print order (gamerulz stats -> discplnz 5-of-16 ->
// GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo slots above the New
// quotas serve the Veteran quotas. Pouch credited via b28_gain_gold
// from gold = 0 (entry + reroll assign-over).
=== new_character_new ===
~ b28_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = 0
~ b28_gain_gold(roll_rnt() + 20)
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
    ~ b28_gain_gold(roll_rnt() + 20)
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ { b28_kai_name != "" } [Keep this name] **Keep this name** -> pick
+ [Back to stats] **Back to stats** -> stats_stage
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b28_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b28_kai_name = ""
{ kai_name_pre == 0:
    ~ b28_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b28_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b28_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b28_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b28_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b28_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b28_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b28_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b28_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b28_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b28_kai_name = b28_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b28_kai_name = b28_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b28_kai_name = b28_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b28_kai_name = b28_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b28_kai_name = b28_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b28_kai_name = b28_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b28_kai_name = b28_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b28_kai_name = b28_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b28_kai_name = b28_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b28_kai_name = b28_kai_name + "Shield"
}
{""}**Your Kai name is {b28_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b28_kai_name = "your own Kai name"
    -> pick
+ [Back to name choices] **Back to name choices** -> name_stage
- (pick)
~ b28_sync_new_discs()
// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.
{ b28_has_gm(GrandWeaponmastery) == 0:
    ~ b28_gwm = ()
    ~ b28_gwm_undo1 = ()
    ~ b28_gwm_undo2 = ()
    ~ b28_gwm_undo3 = ()
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b28_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b28_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b28_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b28_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b28_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b28_learn_gm(Deliverance) -> pick
+ { page == 0 and not b28_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b28_learn_gm(Assimilance) -> pick
+ { page == 1 and not b28_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b28_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b28_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b28_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b28_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b28_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b28_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b28_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b28_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b28_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b28_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b28_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b28_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b28_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b28_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b28_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b28_has_gm(Astrology) } [Astrology] **Astrology** -> b28_learn_gm(Astrology) -> pick
+ { page == 3 and not b28_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b28_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b28_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b28_learn_gm(Elementalism) -> pick
+ { page == 3 and not b28_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b28_learn_gm(Bardsmanship) -> pick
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
+ { b28_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b28_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b28_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b28_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b28_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b28_gwm = ()
    ~ b28_gwm_undo1 = ()
    ~ b28_gwm_undo2 = ()
    ~ b28_gwm_undo3 = ()
    ~ b28_gwm_undo4 = ()
    ~ b28_gwm_undo5 = ()
    ~ b28_gwm_undo6 = ()
    ~ b28_gwm_undo7 = ()
    ~ b28_gwm_undo8 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b28_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b28_gwm)} left.) Picked: {b28_gwm}.**
+ { wm_page == 0 and not (b28_gwm ? GWM_Axe) } [Axe] **Axe** -> b28_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_Sword) } [Sword] **Sword** -> b28_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b28_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b28_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b28_gwm ? GWM_Mace) } [Mace] **Mace** -> b28_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b28_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Spear) } [Spear] **Spear** -> b28_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b28_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b28_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b28_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b28_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b28_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b28_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b28_reset_gear()
~ b28_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b28_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b28_has_bow}. Arrows {b28_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Broadsword) and b28_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b28_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b28_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b28_has_quiver = 1
    ~ b28_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b28_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b28_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b28_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b28_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b28_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b28_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b28_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b28_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b28_laumspur_potions == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ b28_laumspur_potions = 1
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
    ~ b28_kai_weapon = "Spawnsmite"
    ~ b28_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b28_kai_weapon = "Alema"
    ~ b28_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b28_kai_weapon = "Magnara"
    ~ b28_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b28_kai_weapon = "Sunstrike"
    ~ b28_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b28_kai_weapon = "Kaistar"
    ~ b28_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b28_kai_weapon = "Valiance"
    ~ b28_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b28_kai_weapon = "Ulnarias"
    ~ b28_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b28_kai_weapon = "Raumas"
    ~ b28_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b28_kai_weapon = "Illuminatus"
    ~ b28_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b28_kai_weapon = "Firefall"
    ~ b28_kai_weapon_type = "Broadsword"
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
{""}**Kai Weapon: {b28_kai_weapon_type} {b28_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b28_kai_weapon = ""
    ~ b28_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b28_kai_weapon = ""
~ b28_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b28_kai_weapon = "Spawnsmite"
    ~ b28_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b28_kai_weapon = "Alema"
    ~ b28_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b28_kai_weapon = "Magnara"
    ~ b28_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b28_kai_weapon = "Sunstrike"
    ~ b28_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b28_kai_weapon = "Kaistar"
    ~ b28_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b28_kai_weapon = "Valiance"
    ~ b28_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b28_kai_weapon = "Ulnarias"
    ~ b28_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b28_kai_weapon = "Raumas"
    ~ b28_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b28_kai_weapon = "Illuminatus"
    ~ b28_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b28_kai_weapon = "Firefall"
    ~ b28_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b28_kai_weapon_type} {b28_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and b28_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b28_has_bow == 1 and b28_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b28_special_count()} incl. toggles), Weapons {weapons}, Bow {b28_has_bow}, Arrows {b28_arrows}, Flute {b28_has_flute}, Kai Weapon {b28_kai_weapon_type} {b28_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b28_gwm}. Kai name {b28_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
// P3 WIZARD END
