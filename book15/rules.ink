// rules.ink - Book 15 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0: header scaffold (GrandMaster LIST 12 + Retained LIST + b15_has_gm/
// b15_has_retained + Guardian helper + pack_used/add_pack single-slot via
// pack_cap + trivial new_character setting pack_cap=10). B14 P0 precedent,
// renamed b14_->b15_.
// P1: real combat (B14-pattern clones: combat/temp/win_branch + b15_effective_cs
// with Grand Weaponmastery +5 replacing retained Weaponmastery +3, retained
// Psi-surge/Mindblast, GM Kai-surge toggle +8/-1 exclusive, GM Deliverance +20
// at END<=8 once-per-book) + GM/retained discipline state + GWM mastered slots
// + minimal Bow/ammo helpers + Guardian helper (count>=5; Veteran=6/Sun Knight
// in B15, so Guardian-true for Veterans; Sun-Knight tier refinements at WIZ/P10)
// + psychic double/half + flat round-drain flags + round-1 ignore flag
// (sect census in decisions.log). No threshold/capped/surprise/rnt_trap forms:
// B15 source has none of those shapes (sects198/232 use the round-1 ignore flag
// inside combat() instead of a separate surprise clone).
// P2: multi-slot pack_used (per-book VAR toggles 1 slot each; Laumspur doses
// via pack LIST Herbs slot) + B15 item toggles/doses + b15_offer_weapon/bow
// (basic; bow-strict firing is P9) + basic meals (GH-exempt; P3 upgrades
// variants) + lose-one/special losses + Kika side-pouch + sect238
// weapon-class mod + b15_is_sun_knight helper (count>=6).
// P3: meal-variant upgrades (GH hunt-first prints loud; plain/GHGN variants
// have 0 B15 source sects and are not cloned) + retained Curing tick
// +1/non-combat section (B14 P3 semantics) + Laumspur +4 END post-combat
// offer + Alether +2 CS/one-combat pending (sect46 list; toolkit +4
// rejected) + Floroa/explicit restore actual-delta prints (enrich_p3).
// WIZ: New/Veteran creation wizards (B14 pattern clone-adapt at end of file; both
// paths set pack_cap=10 before any pack offer; gear reset clears all P2/P3 toggles
// incl Alether pending/active + Kika). Real bow firing incl GWM-Bow +5 is P9.

// P0: Grand Master disciplines (12; the grand_master LIST is the 12 discipline
// booleans, all default absent; populated by the WIZ wizards later. All
// Kai+Magnakai retained in the Retained list below, populated by default;
// toolkit disciplines stays ()).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy
VAR grand_master = ()

=== function b15_has_gm(d) ===
~ return grand_master ? d

// Guardian rank helper (5+ GM disciplines). B15 ranks: Defender=4 (New start),
// Guardian=5, Sun Knight=6 (Veteran start), so this is Guardian-true for
// Veterans; Sun-Knight tier refinements (count>=6 distinctions) land at WIZ/P10.
=== function b15_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b15_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// P2: Sun Knight rank helper (6+ GM disciplines; Veteran start, New=4 never).
=== function b15_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B14 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b15_has_retained(d) ===
~ return retained ? d

// P0/P1: pack count (toolkit calls pack_used/add_pack).
// P2: multi-slot count (pack LIST + meals + P2 VAR toggles below, 1 slot each;
// Floroa dose counts 1 slot while held; Laumspur doses via Herbs LIST slot).
=== function pack_used() ===
~ temp used15 = LIST_COUNT(pack) + meals
{ b15_has_rope == 1:
    ~ used15 = used15 + 1
}
{ b15_has_signet_ring == 1:
    ~ used15 = used15 + 1
}
{ b15_has_hourglass == 1:
    ~ used15 = used15 + 1
}
{ b15_has_brass_key == 1:
    ~ used15 = used15 + 1
}
{ b15_has_green_key == 1:
    ~ used15 = used15 + 1
}
{ b15_has_lantern == 1:
    ~ used15 = used15 + 1
}
{ b15_has_wine == 1:
    ~ used15 = used15 + 1
}
{ b15_has_bottle == 1:
    ~ used15 = used15 + 1
}
{ b15_has_string == 1:
    ~ used15 = used15 + 1
}
{ b15_has_bowstring == 1:
    ~ used15 = used15 + 1
}
{ b15_has_boar_whip == 1:
    ~ used15 = used15 + 1
}
{ b15_has_alether == 1:
    ~ used15 = used15 + 1
}
{ b15_dose_floroa > 0:
    ~ used15 = used15 + 1
}
{ b15_has_oede_sabito == 1:
    ~ used15 = used15 + 1
}
~ return used15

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

// ---------- P1: combat machinery (B14 clone, renamed b15_; see decisions.log) ----------

// P1: Grand Weaponmastery mastered-weapon slots (later wizard populates; default none).
// 10 slots; Short Sword maps to Sword at match time (no ShortSword weapon in the toolkit Armory).
LIST B15GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b15_gwm = ()

// P1: state (combat flags + GM hooks + Bow/ammo wiring; spends coded at P9 entry erases).
VAR b15_psi_immune = 0 // P1: Psi-surge ineffective this combat (set by enrich; cleared at exit)
VAR b15_kai_immune = 0 // P1: all psychic attack ineffective this combat (set by enrich; cleared at exit)
VAR b15_force_unarmed = 0
VAR b15_unarmed_rounds = 0 // P1: forced-unarmed rounds at combat start (clone parity; never set nonzero in B15 P1 census)
VAR b15_win_rounds = 0
VAR b15_kai_surge = 0 // P1: Kai-surge toggle (auto-enabled at combat entry if KaiSurge held; cleared at exit)
VAR b15_kai_bonus = 8 // P1: Kai-surge CS bonus (reset to 8 at combat exit)
VAR b15_deliverance_used = 0 // P1: Deliverance once-per-book flag (source once/20-days simplified; no day counter exists)
VAR b15_has_bow = 0 // P1: Bow-held flag (set by P2 offers + WIZ wizards; via b15_bow_held)
VAR b15_arrows = 0 // P1: arrow count (cap 6 via Quiver takes/wizards; spends at P9 entry erases)
VAR b15_psychic_double = 0 // P1: double all psychic CS bonuses this combat (set by enrich; cleared at exit)
VAR b15_guardian_double = 0 // P1: double psychic bonuses only if Guardian+KaiSurge (set by enrich; cleared at exit)
VAR b15_kai_half = 0 // P1: Kai-surge CS bonus halved this combat (set by enrich; cleared at exit)
VAR b15_flat_lloss = 0 // P1: flat END loss every round added to CRT loss (set by enrich; cleared at exit)
VAR b15_ignore_first_lloss = 0 // P1: ignore all END loss in round 1 (sects198/232 surprise shape; B8 flag pattern; cleared at exit)
VAR b15_has_rope = 0 // P2: Rope (Backpack, 1 space; take sect96; gate sect37; RNT mod sect193)

// ---------- P2: item toggles / doses / flags (B15 census in decisions.log) ----------

VAR b15_has_signet_ring = 0 // P2: Signet Ring (Backpack, 1 space; takes sects10/213/344; gate sect204)
VAR b15_has_hourglass = 0 // P2: Hourglass (Backpack, 1 space; takes sects10/96/213/344)
VAR b15_has_brass_key = 0 // P2: Brass Key (Backpack, 1 space; takes sects10/213/344)
VAR b15_has_green_key = 0 // P2: Green Key (Backpack, 1 space; carry-over only, 0 take sects; gates sects109/212, use sect304 retained)
VAR b15_has_lantern = 0 // P2: Lantern (Backpack, 1 space; take sect96)
VAR b15_has_wine = 0 // P2: Bottle of Wine (Backpack, 1 space; take sect46; no effect stated)
VAR b15_has_bottle = 0 // P2: Bottle empty (Backpack, 1 space; takes sects247/299)
VAR b15_has_string = 0 // P2: Ball of String (Backpack, 1 space; takes sects247/299)
VAR b15_has_bowstring = 0 // P2: Bowstring (Backpack, 1 space; take sect46; no effect stated)
VAR b15_has_boar_whip = 0 // P2: Boar Whip (Backpack, 1 space; take sect306)
VAR b15_has_alether = 0 // P2: Potion of Alether (Backpack, 1 slot, 1 dose; take sect46; P3 drink: +2 CS/one combat pending, slot freed on drink)
VAR b15_alether_pending = 0 // P3: Alether drunk pre-combat (transfers to active at combat entry, cleared there)
VAR b15_alether_active = 0 // P3: Alether +2 CS this fight (cleared by b15_clear_combat_flags at every combat exit)
VAR b15_dose_floroa = 0 // P2: Floroa dose (Backpack, 1 slot while >0; take sect33 after the immediate +3 eat; no later use sect in B15 census, held inert)
VAR b15_has_oede_sabito = 0 // R2: Oede-or-Sabito dose (Backpack, 1 slot while held; Vet carry-over only, 0 in-book gains book-wide; sect292 gate, consumed at sect212)
VAR b15_has_quiver = 0 // P2: Quiver (Special pocket; Arrows cap 6; take sect23 + quiver-free arrow takes set it)
VAR b15_has_silver_rod = 0 // P2: Silver Rod (Special pocket; takes sects247/299)
VAR b15_has_jadin_amulet = 0 // P2: Jadin Amulet (Special worn; take sect323; +1 missile-avoidance RNT helper below)
VAR b15_has_vashna = 0 // P2: Dagger of Vashna (Vet Special carry-over toggle; wizard phase sets; sect238 mod)
VAR b15_has_helshezag = 0 // P2: Helshezag (Vet Special carry-over toggle; wizard phase sets; sect238 mod)
VAR b15_has_jewelled_mace = 0 // P2: Jewelled Mace (Vet Special carry-over toggle; wizard phase sets; sect238 mod)
VAR b15_has_silver_bow = 0 // P2: Silver Bow of Duadon (Vet Special carry-over toggle; wizard phase sets; counted in weapons_total; firing sync is P9)
VAR b15_kika = 0 // P2: Kika side-pouch (uncapped in-book; 40 each sects247/299; 10K=1GC equiv only, no conversion/spend sect in B15)
VAR b15_last_starve = 3 // P2: actual END lost by last starve (clamped when END<3)
VAR b15_lost_item = "" // P2: named-loss report set by b15_lose_one_* (caller prints it)

// ---------- P1: weapon bonuses ----------

=== function b15_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ has_sommerswerd() == 1:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b15_gwm_has_melee() ===
{ weapons ? Axe and b15_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b15_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b15_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b15_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b15_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b15_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b15_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b15_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b15_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b15_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b15_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b15_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b15_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b15_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b15_bonus_weaponmastery() ===
// P1: Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
{ b15_force_unarmed == 1:
    ~ return 0
}
{ b15_has_gm(GrandWeaponmastery) == 1 and b15_gwm_has_melee() == 1:
    ~ return 5
}
{ b15_has_retained(RetWeaponmastery) == 1 and b15_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b15_gwm_bow() ===
// P1: Grand Weaponmastery with Bow mastered (bow-shot RNT sects add their sect number).
{ b15_has_gm(GrandWeaponmastery) == 1 and b15_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P1: psychic bonuses (Kai-surge / Psi-surge / Mindblast, mutually exclusive) ----------

=== function b15_kai_active(immune_mb) ===
{ b15_kai_surge == 0:
    ~ return 0
}
{ b15_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b15_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b15_psi_active(immune_mb) ===
{ b15_kai_active(immune_mb) == 1:
    ~ return 0
}
{ b15_has_gm(KaiSurge) == 1 and immune_mb == 0 and b15_kai_immune == 0:
    ~ return 0
}
{ b15_psi_immune == 1:
    ~ return 0
}
{ b15_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0


=== function b15_bonus_psychic(immune_mb) ===
// P1 priority (never simultaneous): Kai-surge toggle +8, else GM Kai-surge Mindblast +4 free,
// else retained Psi-surge +4 (cost 2/round in combat fns), else retained Mindblast +2 free.
// Gates: surge needs END>6; per-combat immunity flags above; immune_mb arg blocks Mindblast only.
// Sect variants: kai_half halves the Kai-surge bonus; psychic_double doubles any psychic bonus;
// guardian_double doubles any psychic bonus only at Guardian rank with KaiSurge held.
~ temp base = 0
~ temp is_kai = 0
{ b15_kai_active(immune_mb) == 1:
    ~ base = b15_kai_bonus
    ~ is_kai = 1
}
{ is_kai == 0 and b15_has_gm(KaiSurge) == 1 and immune_mb == 0 and b15_kai_immune == 0 and b15_psi_immune == 0:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and b15_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and immune_mb == 0 and b15_kai_immune == 0 and b15_psi_immune == 0:
    ~ base = 2
}
{ is_kai == 1 and b15_kai_half == 1:
    ~ base = base / 2
}
{ b15_psychic_double == 1:
    ~ base = base * 2
}
{ b15_guardian_double == 1 and b15_is_guardian() == 1 and b15_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b15_bonus_alether() ===
// P3: Alether +2 CS for one combat (sect46 list statement). Local pending->
// active transfer at combat entry; toolkit bonus_alether (+4) never used
// here (alether_active toolkit flag stays 0 in this book).
{ b15_alether_active == 1:
    ~ return 2
}
~ return 0

// ---------- P1: effective CS ----------

=== function b15_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1: forced-unarmed rounds: weapon bonuses off (Sommerswerd +8 cancelled here; WM/GWM
// suppressed in b15_bonus_weaponmastery).
{ b15_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1: retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear, not
// already suppressed).
{ b15_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b15_bonus_weaponmastery()
~ cs = cs + b15_bonus_psychic(immune_mb)
~ cs = cs + b15_bonus_alether()
// WIZ: Strength spell +5 CS while b15_str_active (sects121/297 election).
{ b15_str_active == 1:
    ~ cs = cs + 5
}
~ return cs

// ---------- P1: Bow / ammo helpers (takes wired P2/WIZ; strict-fire gates/spends coded P9) ----------

=== function b15_bow_held() ===
// WIZ: plain Bow or Vet Silver Bow (B14 clone sync; strict firing gates/spends coded at P9).
// P10: silver-retention ruling (sect203 sacrifice shape; decisions.log p10-silver):
// the sect203 sacrifice clause names the plain Bow and a Special Item
// (Silver Bow sentences 0 book-wide in section files, quiver token 0).
// The Bow sacrifice leg therefore clears only b15_has_bow; the Silver
// Bow can be lost only via the Special sacrifice leg when the player
// chooses it and the deterministic Special-pool order reaches it.
// Quiver is untouched by the Bow leg.
{ b15_has_bow == 1:
    ~ return 1
}
{ b15_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b15_use_arrow() ===
{ b15_bow_held() == 0:
    ~ return 0
}
{ b15_arrows > 0:
    ~ b15_arrows = b15_arrows - 1
    ~ return 1
}
~ return 0

// ---------- P2: weapons total / offers (2-slot incl Bow + Vet Silver Bow) ----------

=== function b15_weapons_total() ===
// P2: 2-weapon cap counts the Bow and Vet Silver Bow alongside LIST weapons.
~ return LIST_COUNT(weapons) + b15_has_bow + b15_has_silver_bow

=== b15_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b15_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon.] **Leave Weapon.** ->
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and b15_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b15_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b15_weapons_total() >= 2 and b15_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b15_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow of Duadon for {w}. Weapons: {weapons}.**
    ->->

=== b15_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P9; silver-bow swap synced).
{ lw_dead == 1:
    ->->
}
{ b15_has_bow == 1:
    ->->
}
+ { b15_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b15_has_bow = 1
    {""}**Took Bow.**
    ->->
+ [Leave Weapon.] **Leave Weapon.** ->
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b15_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b15_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b15_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b15_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b15_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b15_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b15_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b15_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b15_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ { b15_weapons_total() >= 2 and b15_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b15_has_silver_bow = 0
    ~ b15_has_bow = 1
    {""}**Swapped Silver Bow of Duadon for Bow.**
    ->->

// ---------- P2: basic meal structure (exempt -> Meals -> starve -3; P3 upgrades variants) ----------

=== function b15_require_meal() ===
// P2: Grand Huntmastery hunt (2, no meal eaten) -> Meals (1) -> starve -3 END (0).
// P3: all 10 B15 forced-meal sects (38/72/144/148/185/189/216/277/303/349)
// share the raw Grand Huntmastery-exempt template, so this single fn is the
// variant upgrade (hunted print loud at P3); plain-eat forced sects 0 and
// Grand Nexus+meal same-sentence sects 0 (sects + frontmatter census), so
// no plain/GHGN clone is coded. Sect68 companion deduction stays separate.
{ b15_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b15_last_starve = 3
- else:
    ~ b15_last_starve = lw_end
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// ---------- P3: retained Curing tick + Laumspur/Alether dose use ----------

// P3: Curing +1 per non-combat section (fought==0 only; dead/full/retained
// guards, capped at max). B14 P3 semantics cloned: B15 discplnz/gamerulz/
// imprvdsc Curing+Healing entries are qualitative only (0 numeric tick
// amounts censused in B15 frontmatter), amount 1 per the Book01 Healing
// entry precedent recorded at B14 p3-curing. Toolkit end_section_healing
// stays inert here (disciplines owned by the wizards; has_disc(Healing)
// reads the empty toolkit list), so the tick is wired explicitly by
// enrich_p3 after every end_section_healing(0).
=== function b15_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b15_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ lw_end = lw_end + 1
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

// P3: Laumspur +4 END after combat only (equipmnt item entry and rules
// summary both state the +4-after-combat dose effect; takes sects10/213/344
// x2 doses at P2, Herbs slot). Never pre-combat; caller win-gates. Toolkit
// eat_laumspur (+3) is NOT used in this book.
=== function drink_b15_laumspur() ===
{ lw_dead == 1:
    ~ return 0
}
{ laumspur <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ laumspur = laumspur - 1
~ lw_end = lw_end + 4
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ laumspur == 0:
    ~ pack -= Herbs
}
~ return 1

=== offer_b15_laumspur ===
// P3: post-combat offer (win-only caller gate in knots). Returns instantly
// at 0 doses or full END; loops until doses spent or END full.
{ lw_dead == 1:
    ->->
}
{ laumspur <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ laumspur <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur} doses.**
+ { laumspur > 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before15 = lw_end
    ~ drink_b15_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before15} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

=== offer_b15_alether ===
// P3: pre-combat offer (enrich_p3 injects before every combat call except
// sect244, excluded R1: source bars potions prior to that fight; 33 offers;
// inert at 0 doses). One dose total (sect46 take); drinking sets pending, which
// transfers to active (+2 CS) at the next combat entry and clears at exit.
{ lw_dead == 1:
    ->->
}
{ b15_has_alether == 0:
    ->->
}
{ b15_alether_pending == 1:
    ->->
}
- (loop)
{ b15_has_alether == 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Potion of Alether 1 dose.**
+ { b15_has_alether == 1 and b15_alether_pending == 0 } [Drink Alether.] **Drink Alether.** ->
    ~ b15_has_alether = 0
    ~ b15_alether_pending = 1
    {""}**Drank Alether (+2 CS this combat).**
    -> loop
+ [Fight on.] **Fight on.** ->
    ->->

// ---------- P2: pack/special item losses (deterministic order, named print) ----------

=== function b15_lose_one_pack_item() ===
// P2 deterministic order; sets b15_lost_item (caller prints it loud). Exact
// list-position losses (sect203 1st/4th) are inexpressible: toggles unordered.
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b15_lost_item = "Laumspur"
    ~ return 1
}
{ b15_has_rope == 1:
    ~ b15_has_rope = 0
    ~ b15_lost_item = "Rope"
    ~ return 1
}
{ b15_has_signet_ring == 1:
    ~ b15_has_signet_ring = 0
    ~ b15_lost_item = "Signet Ring"
    ~ return 1
}
{ b15_has_brass_key == 1:
    ~ b15_has_brass_key = 0
    ~ b15_lost_item = "Brass Key"
    ~ return 1
}
{ b15_has_green_key == 1:
    ~ b15_has_green_key = 0
    ~ b15_lost_item = "Green Key"
    ~ return 1
}
{ b15_has_lantern == 1:
    ~ b15_has_lantern = 0
    ~ b15_lost_item = "Lantern"
    ~ return 1
}
{ b15_has_hourglass == 1:
    ~ b15_has_hourglass = 0
    ~ b15_lost_item = "Hourglass"
    ~ return 1
}
{ b15_has_wine == 1:
    ~ b15_has_wine = 0
    ~ b15_lost_item = "Bottle of Wine"
    ~ return 1
}
{ b15_has_bottle == 1:
    ~ b15_has_bottle = 0
    ~ b15_lost_item = "Bottle (empty)"
    ~ return 1
}
{ b15_has_string == 1:
    ~ b15_has_string = 0
    ~ b15_lost_item = "Ball of String"
    ~ return 1
}
{ b15_has_bowstring == 1:
    ~ b15_has_bowstring = 0
    ~ b15_lost_item = "Bowstring"
    ~ return 1
}
{ b15_has_boar_whip == 1:
    ~ b15_has_boar_whip = 0
    ~ b15_lost_item = "Boar Whip"
    ~ return 1
}
{ b15_has_alether == 1:
    ~ b15_has_alether = 0
    ~ b15_lost_item = "Potion of Alether"
    ~ return 1
}
{ b15_dose_floroa > 0:
    ~ b15_dose_floroa = 0
    ~ b15_lost_item = "Floroa"
    ~ return 1
}
{ b15_has_oede_sabito == 1:
    ~ b15_has_oede_sabito = 0
    ~ b15_lost_item = "Oede/Sabito"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b15_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b15_lost_item = "Meal"
    ~ return 1
}
~ b15_lost_item = ""
~ return 0

=== function b15_has_any_special() ===
// P2: any Special Item held (toggles incl Quiver/Silver Bow, or toolkit special LIST).
{ b15_has_quiver == 1:
    ~ return 1
}
{ b15_has_silver_rod == 1:
    ~ return 1
}
{ b15_has_jadin_amulet == 1:
    ~ return 1
}
{ b15_has_vashna == 1:
    ~ return 1
}
{ b15_has_helshezag == 1:
    ~ return 1
}
{ b15_has_jewelled_mace == 1:
    ~ return 1
}
{ b15_has_silver_bow == 1:
    ~ return 1
}
{ LIST_COUNT(special) > 0:
    ~ return 1
}
~ return 0

=== function b15_lose_one_special_item() ===
// P2 deterministic order for sect203 sacrifice; sets b15_lost_item (caller prints).
{ b15_has_silver_rod == 1:
    ~ b15_has_silver_rod = 0
    ~ b15_lost_item = "Silver Rod"
    ~ return 1
}
{ b15_has_jadin_amulet == 1:
    ~ b15_has_jadin_amulet = 0
    ~ b15_lost_item = "Jadin Amulet"
    ~ return 1
}
{ b15_has_quiver == 1:
    ~ b15_has_quiver = 0
    ~ b15_lost_item = "Quiver"
    ~ return 1
}
{ b15_has_vashna == 1:
    ~ b15_has_vashna = 0
    ~ b15_lost_item = "Dagger of Vashna"
    ~ return 1
}
{ b15_has_helshezag == 1:
    ~ b15_has_helshezag = 0
    ~ b15_lost_item = "Helshezag"
    ~ return 1
}
{ b15_has_jewelled_mace == 1:
    ~ b15_has_jewelled_mace = 0
    ~ b15_lost_item = "Jewelled Mace"
    ~ return 1
}
{ b15_has_silver_bow == 1:
    ~ b15_has_silver_bow = 0
    ~ b15_lost_item = "Silver Bow of Duadon"
    ~ return 1
}
{ has_sommerswerd() == 1:
    ~ special -= Sommerswerd
    ~ b15_lost_item = "Sommerswerd"
    ~ return 1
}
{ special ? MagicSpear:
    ~ special -= MagicSpear
    ~ b15_lost_item = "Magic Spear"
    ~ return 1
}
{ special ? Map:
    ~ special -= Map
    ~ b15_lost_item = "Map"
    ~ return 1
}
~ b15_lost_item = ""
~ return 0

// ---------- P2: sect238 weapon-class RNT mod + sect323 amulet helper ----------

=== function b15_weapon_class_mod() ===
// P2 sect238 cumulative: Special Item weapon +2; Mace/Warhammer/Axe/Broadsword
// +1; Dagger/Quarterstaff/Short Sword -1 (source example: Dagger of Vashna +1).
// No held-weapon state exists in the engine (combat assumes any/best possessed
// weapon), so ruling: deterministic precedence proxy - Special weapons first
// (Jewelled Mace +3 cum, Helshezag +2 flat with class unstated in B15 sources,
// Sommerswerd/MagicSpear +2, Vashna +1 cum), then +1-class LIST weapons, then
// neutral LIST weapons (Sword/BoneSword/Spear; toolkit Sword is not treated as
// Short Sword), then -1-class LIST weapons. Bow/Silver Bow excluded (not drawn
// for the melee attack at sect238). Sole Dagger therefore gives -1 correctly.
{ b15_has_jewelled_mace == 1:
    ~ return 3
}
{ b15_has_helshezag == 1:
    ~ return 2
}
{ has_sommerswerd() == 1:
    ~ return 2
}
{ special ? MagicSpear:
    ~ return 2
}
{ b15_has_vashna == 1:
    ~ return 1
}
{ weapons ? Axe:
    ~ return 1
}
{ weapons ? Mace:
    ~ return 1
}
{ weapons ? Warhammer:
    ~ return 1
}
{ weapons ? Broadsword:
    ~ return 1
}
{ weapons ? Sword:
    ~ return 0
}
{ weapons ? BoneSword:
    ~ return 0
}
{ weapons ? Spear:
    ~ return 0
}
{ weapons ? Dagger:
    ~ return -1
}
{ weapons ? Quarterstaff:
    ~ return -1
}
~ return 0

=== function b15_missile_rnt_bonus() ===
// P2 sect323: Jadin Amulet +1 to RNT picks when avoiding normal missiles.
// No in-book RNT sect states a missile-avoidance pick (RNT census sects list),
// so the helper is coded here with 0 application sites in B15 at P2.
{ b15_has_jadin_amulet == 1:
    ~ return 1
}
~ return 0

// ---------- P1: combat flag clearing (all exits) ----------

=== function b15_clear_combat_flags() ===
~ clear_potion()
~ clear_alether()
~ b15_alether_active = 0
~ b15_alether_pending = 0
~ suppress_unarmed = 0
~ double_eloss = 0
~ b15_psi_immune = 0
~ b15_kai_immune = 0
~ b15_force_unarmed = 0
~ b15_unarmed_rounds = 0
~ b15_kai_surge = 0
~ b15_kai_bonus = 8
~ b15_psychic_double = 0
~ b15_guardian_double = 0
~ b15_kai_half = 0
~ b15_flat_lloss = 0
~ b15_ignore_first_lloss = 0
~ return 1

// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// P1: cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b15_win_rounds = 0
    ~ b15_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b15_win_rounds = 0
{ b15_has_gm(KaiSurge) == 1:
    ~ b15_kai_surge = 1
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
~ b15_alether_active = b15_alether_pending
~ b15_alether_pending = 0
- (loop)
~ round = round + 1
{ b15_unarmed_rounds > 0:
    { round <= b15_unarmed_rounds:
        ~ b15_force_unarmed = 1
    - else:
        ~ b15_force_unarmed = 0
    }
}
~ cs_now = b15_effective_cs(immune_mb)
~ ratio = b15_effective_cs(immune_mb) - ecs
~ kai_now = b15_kai_active(immune_mb)
~ psi_now = b15_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b15_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b15_flat_lloss
}
{ b15_ignore_first_lloss == 1 and round == 1:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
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
    ~ kai_loss = 1
    ~ lw_end = lw_end - 1
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b15_has_gm(Deliverance) == 1 and b15_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b15_deliverance_used = 1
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
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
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
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    ~ b15_win_rounds = 0
    ~ b15_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b15_win_rounds = 0
{ b15_has_gm(KaiSurge) == 1:
    ~ b15_kai_surge = 1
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
~ temp eff_delta = 0
~ combat_result = ""
~ b15_alether_active = b15_alether_pending
~ b15_alether_pending = 0
- (loop)
~ round = round + 1
{ b15_unarmed_rounds > 0:
    { round <= b15_unarmed_rounds:
        ~ b15_force_unarmed = 1
    - else:
        ~ b15_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b15_effective_cs(immune_mb) + eff_delta
~ ratio = b15_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b15_kai_active(immune_mb)
~ psi_now = b15_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b15_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b15_flat_lloss
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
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
    ~ kai_loss = 1
    ~ lw_end = lw_end - 1
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b15_has_gm(Deliverance) == 1 and b15_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b15_deliverance_used = 1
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
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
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
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win-branch (timed win by rounds; no evade) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
{ lw_dead == 1:
    ~ b15_win_rounds = 0
    ~ b15_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b15_win_rounds = 0
{ b15_has_gm(KaiSurge) == 1:
    ~ b15_kai_surge = 1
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
~ b15_alether_active = b15_alether_pending
~ b15_alether_pending = 0
- (loop)
~ round = round + 1
{ b15_unarmed_rounds > 0:
    { round <= b15_unarmed_rounds:
        ~ b15_force_unarmed = 1
    - else:
        ~ b15_force_unarmed = 0
    }
}
~ cs_now = b15_effective_cs(immune_mb)
~ ratio = b15_effective_cs(immune_mb) - ecs
~ kai_now = b15_kai_active(immune_mb)
~ psi_now = b15_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b15_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b15_flat_lloss
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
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
    ~ kai_loss = 1
    ~ lw_end = lw_end - 1
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b15_has_gm(Deliverance) == 1 and b15_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b15_deliverance_used = 1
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
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b15_win_rounds = round
    ~ b15_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b15_win_rounds = round
        ~ b15_clear_combat_flags()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- WIZ: character creation (New 4-of-12 GM + GWM 2-of-10 + kit 5-of-9, Veteran 6-of-12 + GWM 4 + carry-over) ----------
// Source numbers (frontmatter): New CS 25+RNT, END 30+RNT, Gold 20+RNT (RNT 0 counts 0);
// pick exactly 4 of 12 Grand Master Disciplines (rank Defender); Grand Weaponmastery
// picks exactly 2 mastered weapons of 10; kit exactly 5 of 9 + Map/Backpack free (Quiver 6 Arrows,
// 4 Meals, Rope, Laumspur 1 dose, Sword/Bow/Axe/Spear/Dagger; Weapons cap 2, Backpack cap 10).
// Veteran (canonical sequential entry: 2 completed GM-series books, 6 disciplines = Sun Knight):
// CS/END steppers 27-36/34-43 (= New ranges 25-34/30-39 + excess-discipline bonus +2 CS/+4 END for
// 6-vs-4 disciplines folded into bounds, see decisions.log wiz-stepper-bounds); carried Gold 0-50 +
// pouch roll RNT+20 capped 50; fresh pick 6 GM + GWM 4 (all Kai/Magnakai retained); Weapons <=2 +
// Bow/Quiver6; 10 Special carry-overs (gamerulz list) Yes/No chain; Backpack Rope/Laumspur1/
// GreenKey/OedeSabito/Meals stepper (pack cap 10; Torch not a B15 item, omitted;
// Oede/Sabito dose: Vet carry-over only per gamerulz Backpack carry-over, R2 sect292 gate; 0 in-book gains).
// Kika start 0 on both paths (frontmatter states only the 10:1 rate, no starting amount).
// Both paths: pack_cap=10 before any pack offer, retained populated, Deliverance/Kai-surge flags reset.
// B15 wizard clone-adapt (B14 pattern, b15_ prefix): dispatcher choose_path, paged pickers
// (visible <=8), undo stacks, steppers. Rank labels from levels frontmatter: New Kai Grand
// Defender (4), Veteran Sun Knight (6).

VAR b15_undo1 = ()
VAR b15_undo2 = ()
VAR b15_undo3 = ()
VAR b15_undo4 = ()
VAR b15_gwm_undo1 = ()
VAR b15_gwm_undo2 = ()
VAR b15_pouch_rolled = 0 // WIZ: Veteran pouch RNT+20 roll-once flag (Back loops must not re-roll)
VAR b15_undo5 = ()
VAR b15_gwm_undo3 = ()
VAR b15_undo6 = () // WIZ: GM undo stack slot 6 (Veteran pick 6 of 6)
VAR b15_gwm_undo4 = () // WIZ: GWM undo stack slot 4 (Veteran pick 4 of 4)
VAR b15_str_active = 0 // WIZ: Strength spell active this combat (sects121/297 election; sect post-combat code clears it and restores END, not b15_clear_combat_flags)
// P9: b15_has_silver_bow VAR declared early (near b15_has_bow) so b15_bow_held/weapons_total can read it; WIZ toggle code below unchanged.
VAR b15_has_silver_bracers = 0 // WIZ: Silver Bracers (Vet Special carry-over, inert in B15)
VAR b15_has_kagonite = 0 // WIZ: Kagonite Chainmail (Vet Special carry-over, inert in B15)
VAR b15_has_scabbard = 0 // WIZ: Korlinium Scabbard (Vet Special carry-over, inert in B15)

// WIZ: rank is discipline-count derived (levels list; Defender 4, Guardian 5, Sun Knight 6).
// P1/P2 helpers b15_gm_count/b15_is_guardian (count>=5)/b15_is_sun_knight (count>=6) cover rank use;
// no rank stepper (B14 pattern).

// WIZ: Special Items held count (toolkit special LIST + per-book Special toggles incl inert Vet toggles).
=== function b15_special_count() ===
~ temp sc15 = LIST_COUNT(special)
{ b15_has_quiver == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_silver_rod == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_jadin_amulet == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_vashna == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_helshezag == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_jewelled_mace == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_silver_bow == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_silver_bracers == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_kagonite == 1:
    ~ sc15 = sc15 + 1
}
{ b15_has_scabbard == 1:
    ~ sc15 = sc15 + 1
}
~ return sc15

// WIZ: Strength election offer (sects121/297; Sun Knight + KaiAlchemy only, optional).
// Casting sets b15_str_active +5 CS (b15_effective_cs) and +5 END/max for this combat;
// the sect post-combat code (enrich_p1) removes the END bonus (-5, clamp min 1) loud.
=== offer_b15_strength ===
{ lw_dead == 1:
    ->->
}
{ b15_has_gm(KaiAlchemy) == 0:
    ->->
}
{ b15_is_sun_knight() == 0:
    ->->
}
{ b15_str_active == 1:
    ->->
}
{""}**Kai-alchemy Strength available (+5 CS, +5 END this combat; -5 END after).**
+ [Cast Strength.] **Cast Strength.** ->
    ~ b15_str_active = 1
    ~ lw_end = lw_end + 5
    ~ lw_end_max = lw_end_max + 5
    {""}**Cast Strength (+5 CS, END {lw_end}/{lw_end_max}).**
    ->->
+ [Fight on.] **Fight on.** ->
    ->->

// WIZ: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b15_reset_gear() ===
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b15_has_bow = 0
~ b15_arrows = 0
~ b15_has_quiver = 0
~ b15_has_rope = 0
~ b15_has_signet_ring = 0
~ b15_has_hourglass = 0
~ b15_has_brass_key = 0
~ b15_has_green_key = 0
~ b15_has_lantern = 0
~ b15_has_wine = 0
~ b15_has_bottle = 0
~ b15_has_string = 0
~ b15_has_bowstring = 0
~ b15_has_boar_whip = 0
~ b15_has_alether = 0
~ b15_alether_pending = 0
~ b15_alether_active = 0
~ b15_str_active = 0
~ b15_dose_floroa = 0
~ b15_has_oede_sabito = 0
~ b15_has_silver_rod = 0
~ b15_has_jadin_amulet = 0
~ b15_has_vashna = 0
~ b15_has_helshezag = 0
~ b15_has_jewelled_mace = 0
~ b15_has_silver_bow = 0
~ b15_has_silver_bracers = 0
~ b15_has_kagonite = 0
~ b15_has_scabbard = 0
~ b15_kika = 0
~ b15_lost_item = ""
~ b15_last_starve = 3
~ return 1

// WIZ: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b15_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b15_gwm = ()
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
~ b15_undo1 = ()
~ b15_undo2 = ()
~ b15_undo3 = ()
~ b15_undo4 = ()
~ b15_undo5 = ()
~ b15_undo6 = ()
~ b15_gwm_undo1 = ()
~ b15_gwm_undo2 = ()
~ b15_gwm_undo3 = ()
~ b15_gwm_undo4 = ()
~ b15_pouch_rolled = 0
~ b15_psi_immune = 0
~ b15_kai_immune = 0
~ b15_force_unarmed = 0
~ b15_unarmed_rounds = 0
~ b15_win_rounds = 0
~ b15_kai_surge = 0
~ b15_kai_bonus = 8
~ b15_deliverance_used = 0
~ b15_psychic_double = 0
~ b15_guardian_double = 0
~ b15_kai_half = 0
~ b15_flat_lloss = 0
~ b15_ignore_first_lloss = 0 // R1: wiz-reset clear (sole combat-flag gap; B14 R3 class)
~ b15_alether_pending = 0
~ b15_alether_active = 0
~ b15_str_active = 0
~ b15_reset_gear()
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b15_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b15_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b15_undo1 = d
}
{ n == 1:
    ~ b15_undo2 = d
}
{ n == 2:
    ~ b15_undo3 = d
}
{ n == 3:
    ~ b15_undo4 = d
}
{ n == 4:
    ~ b15_undo5 = d
}
{ n == 5:
    ~ b15_undo6 = d
}
~ grand_master += d
->->

=== b15_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 6:
    ~ grand_master -= b15_undo6
    ~ b15_undo6 = ()
}
{ n == 5:
    ~ grand_master -= b15_undo5
    ~ b15_undo5 = ()
}
{ n == 4:
    ~ grand_master -= b15_undo4
    ~ b15_undo4 = ()
}
{ n == 3:
    ~ grand_master -= b15_undo3
    ~ b15_undo3 = ()
}
{ n == 2:
    ~ grand_master -= b15_undo2
    ~ b15_undo2 = ()
}
{ n == 1:
    ~ grand_master -= b15_undo1
    ~ b15_undo1 = ()
}
->->

=== function b15_gwm_can_undo(quota) ===
{ LIST_COUNT(b15_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b15_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b15_gwm_learn(w) ===
~ temp n = LIST_COUNT(b15_gwm)
{ n == 0:
    ~ b15_gwm_undo1 = w
}
{ n == 1:
    ~ b15_gwm_undo2 = w
}
{ n == 2:
    ~ b15_gwm_undo3 = w
}
{ n == 3:
    ~ b15_gwm_undo4 = w
}
~ b15_gwm += w
->->

=== b15_gwm_undo ===
~ temp n = LIST_COUNT(b15_gwm)
{ n == 4:
    ~ b15_gwm -= b15_gwm_undo4
    ~ b15_gwm_undo4 = ()
}
{ n == 3:
    ~ b15_gwm -= b15_gwm_undo3
    ~ b15_gwm_undo3 = ()
    ~ b15_gwm_undo4 = ()
}
{ n == 2:
    ~ b15_gwm -= b15_gwm_undo2
    ~ b15_gwm_undo2 = ()
}
{ n == 1:
    ~ b15_gwm -= b15_gwm_undo1
    ~ b15_gwm_undo1 = ()
}
->->

=== function b15_wiz_weapons_total() ===
// WIZ/P9: wizard-local 2-slot count incl. Vet Silver Bow (formula synced identical to b15_weapons_total at P9; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b15_has_bow + b15_has_silver_bow

// R2 latent note: sole caller is the New kit Bow pick (Silver Bow always 0
// there); adventure b15_offer_bow syncs on plain Bow only. Divergence kept (unreachable).
=== function b15_can_take_bow() ===
{ b15_bow_held() == 1:
    ~ return 0
}
{ b15_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

// ---------- WIZ: dispatcher (draft flow: start -> new_character -> sect1) ----------

=== new_character ===
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero or Veteran hero?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran: CS/END steppers (27-36/34-43) + carried Gold 0-50 + pouch RNT+20 (once, cap 50)
// + fresh 6 GM + GWM 4 + Weapons <=2 + Bow/Quiver6 + 10 Specials Yes/No + Rope/Laumspur/GreenKey/Meals.
=== veteran_character ===
~ b15_wiz_reset()
~ veteran_mode = 1
~ lw_cs = 27
~ lw_end_max = 34
~ lw_end = 34
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (27-36).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 27:
        ~ lw_cs = 27
    }
    { lw_cs > 36:
        ~ lw_cs = 36
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 27:
        ~ lw_cs = 27
    }
    { lw_cs > 36:
        ~ lw_cs = 36
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 27:
        ~ lw_cs = 27
    }
    { lw_cs > 36:
        ~ lw_cs = 36
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 27:
        ~ lw_cs = 27
    }
    { lw_cs > 36:
        ~ lw_cs = 36
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (34-43).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 34:
        ~ lw_end_max = 34
    }
    { lw_end_max > 43:
        ~ lw_end_max = 43
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 34:
        ~ lw_end_max = 34
    }
    { lw_end_max > 43:
        ~ lw_end_max = 43
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 34:
        ~ lw_end_max = 34
    }
    { lw_end_max > 43:
        ~ lw_end_max = 43
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 34:
        ~ lw_end_max = 34
    }
    { lw_end_max > 43:
        ~ lw_end_max = 43
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold {gold} (0-50). Pouch roll on Keep.**
+ [Gold -5] **Gold -5** ->
    ~ add_gold(-5)
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ add_gold(-1)
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ add_gold(1)
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ add_gold(5)
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
~ temp pouch = 0
~ temp pouch_before15 = gold
{ b15_pouch_rolled == 0:
    ~ pouch = roll_rnt() + 20
    ~ add_gold(pouch)
    ~ b15_pouch_rolled = 1
    {""}**Pouch +{gold - pouch_before15} Gold Crowns. Gold {gold}/50.**
}
-> vet_disc
- (vet_disc)
{ LIST_COUNT(grand_master) >= 6:
    -> vet_disc_review
}
// WIZ: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b15_has_gm(GrandWeaponmastery) == 0:
    ~ b15_gwm = ()
    ~ b15_gwm_undo1 = ()
    ~ b15_gwm_undo2 = ()
    ~ b15_gwm_undo3 = ()
    ~ b15_gwm_undo4 = ()
}
{""}**Veteran: choose 6 Grand Master Disciplines. ({6 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Sun Knight.**
+ { page == 0 and not b15_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b15_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b15_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b15_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b15_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b15_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b15_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b15_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b15_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b15_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b15_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b15_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b15_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b15_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b15_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b15_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b15_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b15_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b15_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b15_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b15_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b15_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b15_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b15_learn_gm(KaiAlchemy) -> vet_disc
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
+ { b15_gm_can_undo(6) == 1 } [Undo last] **Undo last** -> b15_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 6: {grand_master}. Rank Sun Knight.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b15_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b15_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b15_gwm = ()
    ~ b15_gwm_undo1 = ()
    ~ b15_gwm_undo2 = ()
    ~ b15_gwm_undo3 = ()
    ~ b15_gwm_undo4 = ()
    -> vet_weapons
}
- (vet_gwm_pick)
{ LIST_COUNT(b15_gwm) >= 4:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 4 weapons. ({4 - LIST_COUNT(b15_gwm)} left.) Picked: {b15_gwm}.**
+ { wm_page == 0 and not (b15_gwm ? GWM_Axe) } [Axe] **Axe** -> b15_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_Sword) } [Sword] **Sword** -> b15_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b15_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b15_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_Mace) } [Mace] **Mace** -> b15_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b15_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Spear) } [Spear] **Spear** -> b15_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b15_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b15_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b15_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b15_gwm_can_undo(4) == 1 } [Undo last] **Undo last** -> b15_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 4: {b15_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b15_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow and Silver Bow count). ({weapons} Bow {b15_has_bow} Silver Bow {b15_has_silver_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b15_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b15_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b15_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b15_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b15_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b15_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b15_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b15_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b15_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
    ~ add_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 0 } [More weapons...] **More weapons...** ->
    ~ w_page = 1
    -> vet_weapons
+ { w_page == 1 } [First weapons...] **First weapons...** ->
    ~ w_page = 0
    -> vet_weapons
+ [Done] **Done** -> vet_bow
+ [Back] **Back** -> vet_disc_review
- (vet_bow)
~ temp wiz_weap_bow = b15_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b15_has_bow == 1 or b15_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b15_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b15_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b15_has_quiver = 1
    ~ b15_arrows = 6
    -> vet_sp_somm
+ [No Quiver] **No Quiver** ->
    ~ b15_has_quiver = 0
    ~ b15_arrows = 0
    -> vet_sp_somm
+ [Back] **Back** -> vet_bow
- (vet_sp_somm)
{""}**Veteran: carry Sommerswerd? (+8 CS, Special)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_sp_helm
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_sp_helm
+ [Back] **Back** -> vet_quiver
- (vet_sp_helm)
{""}**Veteran: carry Silver Helm? (+2 CS, Special)**
+ [Yes Silver Helm] **Yes Silver Helm** ->
    ~ special += SilverHelm
    -> vet_sp_crystal
+ [No Silver Helm] **No Silver Helm** ->
    ~ special -= SilverHelm
    -> vet_sp_crystal
+ [Back] **Back** -> vet_sp_somm
- (vet_sp_crystal)
{""}**Veteran: carry Crystal Star Pendant? (Special)**
+ [Yes Crystal Star Pendant] **Yes Crystal Star Pendant** ->
    ~ special += Pendant
    -> vet_sp_vashna
+ [No Crystal Star Pendant] **No Crystal Star Pendant** ->
    ~ special -= Pendant
    -> vet_sp_vashna
+ [Back] **Back** -> vet_sp_helm
- (vet_sp_vashna)
{""}**Veteran: carry Dagger of Vashna? (Special)**
+ [Yes Dagger of Vashna] **Yes Dagger of Vashna** ->
    ~ b15_has_vashna = 1
    -> vet_sp_bracers
+ [No Dagger of Vashna] **No Dagger of Vashna** ->
    ~ b15_has_vashna = 0
    -> vet_sp_bracers
+ [Back] **Back** -> vet_sp_crystal
- (vet_sp_bracers)
{""}**Veteran: carry Silver Bracers? (Special)**
+ [Yes Silver Bracers] **Yes Silver Bracers** ->
    ~ b15_has_silver_bracers = 1
    -> vet_sp_jewelmace
+ [No Silver Bracers] **No Silver Bracers** ->
    ~ b15_has_silver_bracers = 0
    -> vet_sp_jewelmace
+ [Back] **Back** -> vet_sp_vashna
- (vet_sp_jewelmace)
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Jewelled Mace] **Yes Jewelled Mace** ->
    ~ b15_has_jewelled_mace = 1
    -> vet_sp_silverbow
+ [No Jewelled Mace] **No Jewelled Mace** ->
    ~ b15_has_jewelled_mace = 0
    -> vet_sp_silverbow
+ [Back] **Back** -> vet_sp_bracers
- (vet_sp_silverbow)
~ temp wiz_weap_silver = b15_wiz_weapons_total()
{""}**Veteran: carry Silver Bow of Duadon? (counts to 2 Weapon slots, used {wiz_weap_silver}/2.)**
+ { b15_wiz_weapons_total() < 2 or b15_has_silver_bow == 1 } [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b15_has_silver_bow = 1
    -> vet_sp_helshezag
+ [No Silver Bow] **No Silver Bow** ->
    ~ b15_has_silver_bow = 0
    -> vet_sp_helshezag
+ [Back] **Back** -> vet_sp_jewelmace
- (vet_sp_helshezag)
{""}**Veteran: carry Helshezag? (Special)**
+ [Yes Helshezag] **Yes Helshezag** ->
    ~ b15_has_helshezag = 1
    -> vet_sp_kagonite
+ [No Helshezag] **No Helshezag** ->
    ~ b15_has_helshezag = 0
    -> vet_sp_kagonite
+ [Back] **Back** -> vet_sp_silverbow
- (vet_sp_kagonite)
{""}**Veteran: carry Kagonite Chainmail? (Special)**
+ [Yes Kagonite Chainmail] **Yes Kagonite Chainmail** ->
    ~ b15_has_kagonite = 1
    -> vet_sp_scabbard
+ [No Kagonite Chainmail] **No Kagonite Chainmail** ->
    ~ b15_has_kagonite = 0
    -> vet_sp_scabbard
+ [Back] **Back** -> vet_sp_helshezag
- (vet_sp_scabbard)
{""}**Veteran: carry Korlinium Scabbard? (Special)**
+ [Yes Korlinium Scabbard] **Yes Korlinium Scabbard** ->
    ~ b15_has_scabbard = 1
    -> vet_pack_rope
+ [No Korlinium Scabbard] **No Korlinium Scabbard** ->
    ~ b15_has_scabbard = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_kagonite
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b15_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b15_has_rope = 1
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    ~ b15_has_rope = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_sp_scabbard
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion? (Backpack, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (laumspur > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    { laumspur == 0:
        ~ add_laumspur(1)
    }
    -> vet_pack_greenkey
+ [No Laumspur] **No Laumspur** ->
    ~ laumspur = 0
    ~ pack -= Herbs
    -> vet_pack_greenkey
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_greenkey)
~ temp pack_now_gk = pack_used()
{""}**Veteran: carry Green Key? (Backpack, Pack {pack_now_gk}/10)**
+ { has_backpack == 1 and (b15_has_green_key == 1 or pack_used() + 1 <= pack_cap) } [Yes Green Key] **Yes Green Key** ->
    ~ b15_has_green_key = 1
    -> vet_pack_oede
+ [No Green Key] **No Green Key** ->
    ~ b15_has_green_key = 0
    -> vet_pack_oede
+ [Back] **Back** -> vet_pack_laumspur
- (vet_pack_oede)
~ temp pack_now_oede = pack_used()
{""}**Veteran: carry Oede or Sabito? (Backpack, 1 dose, Pack {pack_now_oede}/10)**
+ { has_backpack == 1 and (b15_has_oede_sabito == 1 or pack_used() + 1 <= pack_cap) } [Yes Oede/Sabito] **Yes Oede/Sabito** ->
    ~ b15_has_oede_sabito = 1
    -> vet_meals
+ [No Oede/Sabito] **No Oede/Sabito** ->
    ~ b15_has_oede_sabito = 0
    -> vet_meals
+ [Back] **Back** -> vet_pack_greenkey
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
+ [Back] **Back** -> vet_pack_oede
- (vet_review)
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b15_bow_held() == 1 and b15_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b15_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Kika {b15_kika}. Weapons {weapons}. Bow {b15_has_bow}. Silver Bow {b15_has_silver_bow}. Arrows {b15_arrows}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b15_special_count()}). Rank Sun Knight.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b15_special_count()}), Weapons {weapons}, Bow {b15_has_bow}, Silver Bow {b15_has_silver_bow}, Arrows {b15_arrows}. Green Key {b15_has_green_key}. Oede/Sabito {b15_has_oede_sabito}. Laumspur doses {laumspur}. Kika {b15_kika}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Rank Sun Knight.**
->->

// New: RNT CS 25+/END 30+/Gold 20+ (reroll at stats) + pick 4 GM + GWM 2 + kit exactly 5-of-9 + Map.
=== new_character_new ===
~ b15_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = roll_rnt() + 20
~ temp page = 0
~ temp wm_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns. You are Kai Grand Defender (choose 4 Grand Master Disciplines).**
+ [Back to path] **Back to path** -> choose_path
+ [Keep stats] **Keep stats** -> pick
+ [Reroll stats] **Reroll stats** ->
    ~ lw_cs = roll_rnt() + 25
    ~ lw_end_max = roll_rnt() + 30
    ~ lw_end = lw_end_max
    ~ gold = roll_rnt() + 20
    -> stats_stage
- (pick)
{ LIST_COUNT(grand_master) >= 4:
    -> review
}
// WIZ: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b15_has_gm(GrandWeaponmastery) == 0:
    ~ b15_gwm = ()
    ~ b15_gwm_undo1 = ()
    ~ b15_gwm_undo2 = ()
    ~ b15_gwm_undo3 = ()
    ~ b15_gwm_undo4 = ()
}
{""}**Choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
+ { page == 0 and not b15_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b15_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b15_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b15_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b15_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b15_learn_gm(Deliverance) -> pick
+ { page == 0 and not b15_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b15_learn_gm(Assimilance) -> pick
+ { page == 1 and not b15_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b15_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b15_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b15_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b15_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b15_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b15_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b15_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b15_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b15_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b15_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b15_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b15_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b15_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b15_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b15_learn_gm(KaiAlchemy) -> pick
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
+ { b15_gm_can_undo(4) == 1 } [Undo last] **Undo last** -> b15_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b15_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b15_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b15_gwm = ()
    ~ b15_gwm_undo1 = ()
    ~ b15_gwm_undo2 = ()
    ~ b15_gwm_undo3 = ()
    ~ b15_gwm_undo4 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b15_gwm) >= 2:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b15_gwm)} left.) Picked: {b15_gwm}.**
+ { wm_page == 0 and not (b15_gwm ? GWM_Axe) } [Axe] **Axe** -> b15_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_Sword) } [Sword] **Sword** -> b15_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b15_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b15_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b15_gwm ? GWM_Mace) } [Mace] **Mace** -> b15_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b15_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Spear) } [Spear] **Spear** -> b15_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b15_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b15_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b15_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b15_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b15_gwm_can_undo(2) == 1 } [Undo last] **Undo last** -> b15_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 2: {b15_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b15_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b15_reset_gear()
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b15_special_count()
{""}**Outfitting: choose exactly 5 of 9 ({5 - kit_picks} left). Weapons {weapons}. Bow {b15_has_bow}. Arrows {b15_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm}). Map/Backpack are not kit picks.**
+ { kit_page == 0 and not (weapons ? Sword) and b15_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b15_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b15_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b15_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b15_has_quiver = 1
    ~ b15_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Axe) and b15_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and meals == 0 and pack_used() + 4 <= pack_cap } [4 Meals] **4 Meals** ->
    ~ add_meals(4)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b15_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope] **Rope** ->
    ~ b15_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Spear) and b15_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Dagger) and b15_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 } [More gear...] **More gear...** ->
    ~ kit_page = 1
    -> armoury_pick
+ { kit_page == 0 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Back to disciplines] **Back to disciplines** -> review
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b15_bow_held() == 1 and b15_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Defender.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b15_special_count()}), Weapons {weapons}, Bow {b15_has_bow}, Silver Bow {b15_has_silver_bow}, Arrows {b15_arrows}.**
{""}**Grand Master: {grand_master}. GWM {b15_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Kika {b15_kika}. Rank Kai Grand Defender.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
