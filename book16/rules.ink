// rules.ink - Book 16 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0: header scaffold (GrandMaster LIST 12 + Retained LIST + b16_has_gm/
// b16_has_retained + Guardian helper + pack_used/add_pack single-slot via
// pack_cap + auto-win combat stub + trivial new_character setting
// pack_cap=10). B15 P0 precedent, renamed b15_->b16_.
// P1: real combat (B15-pattern clones: combat/temp/win_branch(evade ext) +
// b16_effective_cs with Grand Weaponmastery +5 replacing retained +3, retained
// Psi-surge/Mindblast, GM Kai-surge toggle +8/-1 exclusive, GM Deliverance +20
// at END<=8 once-per-book) + GM/retained state + GWM slots + minimal Bow helpers
// + Sun Knight helper (>=6) + Sun Lord helper (>=7, 0 P1 call sites) + psychic
// double/halve/immune + flat/ignore-first flags (parity) + Deathstaff sect345
// suppression flag. No threshold/capped/surprise/rnt_trap clones (0 B16 sects).
// P2: multi-slot pack_used (per-book VAR toggles 1 slot each) + item toggles
// (Backpack: Rope/Wine/Tinderbox/Spyglass/Ruby Ring/Comb/Pipe/Blanket; Special:
// Quiver/Deathstaff/Black Token/Platinum+Black Amulets/Runic Disc/Korlinium/
// Vashna/Helshezag carry-overs) + weapons total/offers + basic meal + gold-pay
// + deterministic lose-one-pack/weapon helpers. Wizards set pack_cap=10 and
// must reset these toggles (gear reset at wizard phase).
// P3: meal-variant upgrades (GH hunt-first prints loud x8 sects; plain/GHGN
// variants have 0 B16 source sects and are not cloned) + retained Curing
// tick +1/non-combat section (B15 P3 semantics) + explicit restore
// actual-delta prints (enrich_p3: fixed sects58/89/117/155/207/293 +
// full sects46/335). Laumspur/Alether/Wine heal machinery NOT cloned:
// Laumspur 0 sects (frontmatter-only item entry, dose deferral to the
// wizard phase), Alether 0 hits book-wide, Wine 0 effect tokens.
// WIZ: New/Veteran creation wizards (B15 final pattern clone-adapt at end of file;
// both paths set pack_cap=10 before any pack offer; gear reset clears all P2 toggles
// incl 4 new Vet carry-over toggles; Sun Lord tier coded as helpers/gates only,
// no auto combat term (0 invocation sects, see decisions.log wiz-sunlord);
// Laumspur kit dose coded (+4 after combat, drink/offer in WIZ block).

// P0: Grand Master disciplines (12; the grand_master LIST is the 12 discipline
// booleans, all default absent; populated by the wizard phase later. All
// Kai+Magnakai retained in the Retained list below, populated by default;
// toolkit disciplines stays ()).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy
VAR grand_master = ()

=== function b16_has_gm(d) ===
~ return grand_master ? d

// Guardian rank helper (5+ GM disciplines). B16 ranks: Defender=4 (New start),
// Guardian=5, Sun Lord=7 (Veteran start); Sun Lord tier refinements land at
// wizard/P10 phases.
=== function b16_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b16_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// Sun Knight rank helper (6+ GM disciplines; Veteran start, New=4 never).
// P1: used by combat temp sects11/99/208 + RNT sect246 mod.
=== function b16_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Sun Lord rank helper (7+ GM disciplines; Veteran n=3 start).
// P1: coded for tier completeness (Kai-blast/ignited-edge attack mechanics
// deferred WIZ/P10, see decisions.log p1-sunlord); R1: gate call sites at
// sects30/60/111/153/205/283/349 (visibility gates only, no attack hooks).
=== function b16_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B15 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b16_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each). Toolkit calls pack_used/add_pack; cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b16_has_rope + b16_has_wine + b16_has_tinderbox + b16_has_spyglass + b16_has_ruby_ring + b16_has_comb + b16_has_pipe + b16_has_blanket + b16_has_sack + b16_has_mitts + b16_has_wolfskin_cloak + b16_has_wildcat_pelt + b16_has_bearskin_cloak + b16_has_white_wolf_pelt + b16_has_kalkoth_hide + b16_has_corvayl_cloak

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

// ---------- P1: combat machinery (B15 clone, renamed b16_; see decisions.log p1-*) ----------

// P1: Grand Weaponmastery mastered-weapon slots (later wizard populates; default none).
// 10 slots; Short Sword maps to Sword at match time (no ShortSword weapon in the toolkit Armory).
LIST B16GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b16_gwm = ()

// P1: state (combat flags + GM hooks + Bow/ammo wiring; spends coded at P9 entry erases).
VAR b16_psi_immune = 0 // P1: Psi-surge ineffective this combat (set by enrich; cleared at exit)
VAR b16_kai_immune = 0 // P1: all psychic attack ineffective this combat (set by enrich; cleared at exit)
VAR b16_force_unarmed = 0
VAR b16_unarmed_rounds = 0 // P1: forced-unarmed rounds at combat start (clone parity; never set nonzero in B16 P1 census)
VAR b16_win_rounds = 0
VAR b16_kai_surge = 0 // P1: Kai-surge toggle (auto-enabled at combat entry if KaiSurge held; cleared at exit)
VAR b16_kai_bonus = 8 // P1/R3: Kai-surge CS bonus (constant 8 in B16, 0 sect setters; reset to 8 at combat exit)
VAR b16_deliverance_used = 0 // P1: Deliverance once-per-book flag (source once/20-days simplified; no day counter exists)
VAR b16_has_bow = 0 // P1: Bow-held flag (set by P2 offers + WIZ wizards; via b16_bow_held)
VAR b16_arrows = 0 // P1: arrow count (cap 6 via Quiver takes/wizards; spends at P9 entry erases)
VAR b16_has_silver_bow = 0 // WIZ: Silver Bow of Duadon (Vet Special carry-over; counts Weapons/Bow-held below; firing strictness P9)
VAR b16_has_silver_bracers = 0 // WIZ: Silver Bracers (Vet Special carry-over, inert in B16)
VAR b16_has_jewelled_mace = 0 // WIZ: Jewelled Mace (Vet Special carry-over, inert in B16)
VAR b16_has_kagonite = 0 // WIZ: Kagonite Chainmail (Vet Special carry-over, inert in B16)
VAR b16_psychic_double = 0 // P1 parity: double all psychic CS bonuses this combat (0 B16 setters; reader only, cleared at exit)
VAR b16_guardian_double = 0 // P1 parity: double psychic bonuses only if Guardian+KaiSurge (0 B16 setters; reader only, cleared at exit)
VAR b16_kai_half = 0 // P1: psychic CS bonus halved this combat (sects97/132) (set by enrich; cleared at exit)
VAR b16_flat_lloss = 0 // P1 parity: flat END loss every round added to CRT loss (0 B16 setters; readers in combat/temp/win_branch, cleared at exit)
VAR b16_ignore_first_lloss = 0 // P1: ignore all END loss in round 1 (B8 flag pattern; 0 B16 setters, parity; R3: reader in combat() only, temp/win_branch clones omit it)
VAR b16_deathstaff_active = 0 // P1: Deathstaff wielded this combat (sect345 election; suppresses WM/GWM in b16_bonus_weaponmastery; cleared at exit)

// R3: MagicSpear terms in b16_wm_has_melee/b16_gwm_has_melee are parity-dead
// in B16 (0 grants book-wide; held Spear falls through to weapons ? Spear).
=== function b16_wm_has_melee() ===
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

=== function b16_gwm_has_melee() ===
{ weapons ? Axe and b16_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b16_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b16_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b16_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b16_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b16_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b16_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b16_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b16_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b16_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b16_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b16_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b16_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b16_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b16_bonus_weaponmastery() ===
// P1: Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
{ b16_deathstaff_active == 1:
    ~ return 0
}
{ b16_force_unarmed == 1:
    ~ return 0
}
{ b16_has_gm(GrandWeaponmastery) == 1 and b16_gwm_has_melee() == 1:
    ~ return 5
}
{ b16_has_retained(RetWeaponmastery) == 1 and b16_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b16_gwm_bow() ===
// P1: Grand Weaponmastery with Bow mastered (bow-shot RNT sects add their sect number).
{ b16_has_gm(GrandWeaponmastery) == 1 and b16_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P1: psychic bonuses (Kai-surge / Psi-surge / Mindblast, mutually exclusive) ----------

=== function b16_kai_active(immune_mb) ===
{ b16_kai_surge == 0:
    ~ return 0
}
{ b16_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b16_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b16_psi_active(immune_mb) ===
{ b16_kai_active(immune_mb) == 1:
    ~ return 0
}
{ b16_has_gm(KaiSurge) == 1 and immune_mb == 0 and b16_kai_immune == 0:
    ~ return 0
}
{ b16_psi_immune == 1:
    ~ return 0
}
{ b16_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b16_bonus_psychic(immune_mb) ===
// P1 priority (never simultaneous): Kai-surge toggle +8, else GM Kai-surge Mindblast +4 free,
// else retained Psi-surge +4 (cost 2/round in combat fns), else retained Mindblast +2 free.
// Gates: surge needs END>6; per-combat immunity flags above; immune_mb arg blocks Mindblast only.
// Sect variants: kai_half halves any psychic bonus (B16 sects97/132 wording); psychic_double doubles any psychic bonus;
// guardian_double doubles any psychic bonus only at Guardian rank with KaiSurge held.
~ temp base = 0
~ temp is_kai = 0
{ b16_kai_active(immune_mb) == 1:
    ~ base = b16_kai_bonus
    ~ is_kai = 1
}
{ is_kai == 0 and b16_has_gm(KaiSurge) == 1 and immune_mb == 0 and b16_kai_immune == 0 and b16_psi_immune == 0:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and b16_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and immune_mb == 0 and b16_kai_immune == 0 and b16_psi_immune == 0:
    ~ base = 2
}
{ b16_kai_half == 1:
    ~ base = base / 2
}
{ b16_psychic_double == 1:
    ~ base = base * 2
}
{ b16_guardian_double == 1 and b16_is_guardian() == 1 and b16_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b16_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1/R2: forced-unarmed rounds or Deathstaff wielded (sect345 Use leg): weapon bonuses
// off (Sommerswerd +8 cancelled here; WM/GWM suppressed in b16_bonus_weaponmastery).
{ b16_force_unarmed == 1 or b16_deathstaff_active == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1: retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B16, 0 grants), not already suppressed).
{ b16_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and b16_deathstaff_active == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b16_bonus_weaponmastery()
~ cs = cs + b16_bonus_psychic(immune_mb)
~ return cs

// ---------- P1: Bow / ammo helpers (takes wired P2/WIZ; strict-fire gates/spends coded P9) ----------

=== function b16_bow_held() ===
// WIZ: plain Bow or Vet Silver Bow (bow_held sync at WIZ; strict firing gates/spends remain P9).
{ b16_has_bow == 1:
    ~ return 1
}
{ b16_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b16_use_arrow() ===
{ b16_bow_held() == 0:
    ~ return 0
}
{ b16_arrows > 0:
    ~ b16_arrows = b16_arrows - 1
    ~ return 1
}
~ return 0

// P10: silver-retention ruling (R1-amended): every B16 pack/weapon loss
// touches only the pack pool, the weapons LIST, or a source-named erase
// (see decisions.log p10-silver / r1-bow). Silver-named Vet carry-overs
// (Silver Bow of Duadon, Silver Helm, Silver Bracers, Jewelled Mace) and
// the Quiver flag are never cleared in a section knot; the plain Bow flag
// is cleared ONLY at the two source-named sects109 (Bow bursts into
// flames) and 308 (wielded weapon disintegrated, Bow branch) at R1.
// All other clears are wizard/reset/picker state in this file.

=== function b16_wielding_bow_or_qs() ===
// P10: sect236 weapon-class leg (Bow-or-Quarterstaff wielding) coded as a
// possession proxy: no held/wielded-weapon state exists in B16 rules or the
// toolkit (weapons LIST + Bow flags track possession only; B15 sect238
// weapon-in-hand precedent, B16 lose-one-weapon precedence comment). Silver
// Bow counts as a Bow via b16_bow_held (P9 ruling). Visibility-only: the
// sect236 sibling leg stays open, so possess-but-not-wielding players can
// still self-declare either leg.
{ b16_bow_held() == 1:
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ return 1
}
~ return 0

// ---------- P2: item toggles (B16 census in decisions.log p2-items) ----------
// Backpack toggles (1 slot each, counted in pack_used):
VAR b16_has_rope = 0 // P2: Rope (Backpack, 1 space; takes sects289/329 (P10); kit pick at wizard phase)
VAR b16_has_wine = 0 // P2: Bottle of Wine (Backpack, 1 space; takes sects247/289; no effect stated)
VAR b16_has_tinderbox = 0 // P2: Tinderbox (Backpack, 1 space; take sect289)
VAR b16_has_spyglass = 0 // P2: Spyglass (Backpack, 1 space; takes sects188/247)
VAR b16_has_ruby_ring = 0 // P2: Ruby Ring (Backpack, 1 space; take sect247)
VAR b16_has_comb = 0 // P2: Comb (Backpack, 1 space; take sect188; exact-word item, combat substring elsewhere unrelated)
VAR b16_has_pipe = 0 // P2: Pipe (Backpack, 1 space; take sect188)
VAR b16_has_blanket = 0 // P2: Blanket (Backpack, 1 space; take sect188)
VAR b16_has_sack = 0 // P10: Sack (Backpack, 1 slot; take sect329 list item only)
VAR b16_has_mitts = 0 // R1: Coney-skin Mitts (Backpack; fur shop sect226, 5 GC)
VAR b16_has_wolfskin_cloak = 0 // R1: Wolfskin Cloaks (Backpack; sect226, 12 GC)
VAR b16_has_wildcat_pelt = 0 // R1: Wildcat Pelts (Backpack; sect226, 12 GC)
VAR b16_has_bearskin_cloak = 0 // R1: Bearskin Cloaks (Backpack; sect226, 16 GC)
VAR b16_has_white_wolf_pelt = 0 // R1: White Wolf Pelts (Backpack; sect226, 18 GC)
VAR b16_has_kalkoth_hide = 0 // R1: Kalkoth Hides (Backpack; sect226, 20 GC)
VAR b16_has_corvayl_cloak = 0 // R1: Black Corvayl Cloaks (Backpack; sect226, 35 GC)
// Special toggles (Special pockets; cap 12 not enforced, B15 P2 precedent):
VAR b16_has_quiver = 0 // P2: Quiver (Special pocket; Arrows cap 6; takes sects24/188/247/289/329 (P10) + arrow takes set it)
VAR b16_has_scroll = 0 // R1: Scroll (Special, no space; forced record sect1)
VAR b16_has_deathstaff = 0 // P2: Deathstaff (Special slot; takes sects57/92/157/225 + sect34-grab route via sect94; destroys Helshezag fn7/fn9/fn12; erased sect350; sect345 election P1)
VAR b16_has_black_token = 0 // P2: Black Token (Special pocket; forced take sect199; gate sect218; consumed sect316)
VAR b16_has_platinum_amulet = 0 // P2: Platinum Amulet (Special worn; forced take sect45)
VAR b16_has_black_amulet = 0 // P2: Black Amulet (Special pocket; forced take sect84; shown sects294/323)
VAR b16_has_runic_disc = 0 // P2: Runic Disc (Special pocket; forced take sect70; RNT mods sects143/150; possession legs sects219/243 stay open at P2, formalized P10)
VAR b16_has_korlinium = 0 // P2: Korlinium Scabbard (Special carry-over only, 0 take sects; sect150 mod condition wired, wizard phase may set)
VAR b16_has_vashna = 0 // P2: Dagger of Vashna (Vet Special carry-over toggle; wizard phase sets; erased sect273)
VAR b16_has_helshezag = 0 // P2: Helshezag (Vet Special carry-over toggle; wizard phase sets; destroyed by Deathstaff sects57/92/157/94)
VAR b16_last_starve = 3 // P2: actual END lost by last starve (clamped when END<3)
VAR b16_lost_item = "" // P2: named-loss report set by b16_lose_one_pack_item (caller prints it)

// ---------- P2: weapons total / offers (2-slot incl Bow) ----------

=== function b16_weapons_total() ===
// P2: 2-weapon cap counts the Bow alongside LIST weapons. WIZ: Vet Silver Bow
// toggle synced here (firing strictness remains P9).
~ return LIST_COUNT(weapons) + b16_has_bow + b16_has_silver_bow

=== b16_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b16_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b16_weapons_total() >= 2 and b16_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b16_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->

=== b16_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P9). R3: early-exit
// on b16_bow_held() so a Silver-Bow-only Veteran is not offered a plain Bow.
{ lw_dead == 1:
    ->->
}
{ b16_bow_held() == 1:
    ->->
}
+ { b16_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b16_has_bow = 1
    {""}**Took Bow.**
    ->->
+ [Leave Bow.] **Leave Bow.** ->
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b16_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b16_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b16_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b16_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b16_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b16_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b16_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b16_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b16_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b16_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->

// ---------- P2: basic meal structure (exempt -> Meals -> starve -3; P3 upgrades variants) ----------

=== function b16_require_meal() ===
// P2: Grand Huntmastery hunt (2, no meal eaten) -> Meals (1) -> starve -3 END (0).
// P3: all 8 B16 forced-meal sects (91/112/159/207/222/248/297/347; sect112
// double-call) share the raw Grand Huntmastery-exempt template, so this
// single fn is the variant upgrade (hunted print loud at P3); plain-eat
// forced sects 0 and Grand Nexus+meal same-sentence sects 0 (sects +
// frontmatter census), so no plain/GHGN clone is coded. Sect122 give-food
// deduction stays separate. Laumspur/Alether offers are NOT coded here
// (Alether/Wine 0-census rulings in decisions.log p3-alether/p3-wine-others;
// Laumspur dose coded at WIZ: drink_b16_laumspur +4 post-combat offer).
{ b16_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b16_last_starve = 3
- else:
    ~ b16_last_starve = lw_end
}
~ lw_end = lw_end - b16_last_starve
~ check_death()
~ return 0

// ---------- P3: retained Curing tick ----------

// P3: Curing +1 per non-combat section (fought==0 only; dead/full/retained
// guards, capped at max). B15 P3 semantics cloned: B16 discplnz/gamerulz
// Curing entries are qualitative only (0 numeric tick amounts censused
// in B16 frontmatter; retained list verified in gamerulz/discplnz),
// amount 1 per the Book01 Healing entry precedent recorded at B14/B15
// p3-curing. Toolkit end_section_healing stays inert here (disciplines
// owned by the wizards; has_disc healing reads the empty toolkit list),
// so the tick is wired explicitly by enrich_p3 after every
// end_section_healing(0) (314 knots; healing(1) 35 knots disjoint).
=== function b16_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b16_has_retained(RetCuring) == 0:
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

// ---------- P2: gold payment (clamped; returns actual paid) ----------

=== function b16_pay_gold(n) ===
// P2: pay up to n Gold Crowns (add_gold clamps at 0); returns actual paid.
~ temp before = gold
~ temp neg = 0 - n
~ add_gold(neg)
~ return before - gold

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b16_lose_one_pack_item() ===
// P2 deterministic order; sets b16_lost_item (caller prints it loud). Exact
// list-position losses (sects18/210/272 second item, sect108 top item) are
// inexpressible with unordered toggles: deterministic first-held ruling
// (B15 sect203 precedent). Meals are the last-resort loss pool.
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b16_lost_item = "Laumspur"
    ~ return 1
}
{ b16_has_rope == 1:
    ~ b16_has_rope = 0
    ~ b16_lost_item = "Rope"
    ~ return 1
}
{ b16_has_wine == 1:
    ~ b16_has_wine = 0
    ~ b16_lost_item = "Bottle of Wine"
    ~ return 1
}
{ b16_has_tinderbox == 1:
    ~ b16_has_tinderbox = 0
    ~ b16_lost_item = "Tinderbox"
    ~ return 1
}
{ b16_has_spyglass == 1:
    ~ b16_has_spyglass = 0
    ~ b16_lost_item = "Spyglass"
    ~ return 1
}
{ b16_has_ruby_ring == 1:
    ~ b16_has_ruby_ring = 0
    ~ b16_lost_item = "Ruby Ring"
    ~ return 1
}
{ b16_has_comb == 1:
    ~ b16_has_comb = 0
    ~ b16_lost_item = "Comb"
    ~ return 1
}
{ b16_has_pipe == 1:
    ~ b16_has_pipe = 0
    ~ b16_lost_item = "Pipe"
    ~ return 1
}
{ b16_has_blanket == 1:
    ~ b16_has_blanket = 0
    ~ b16_lost_item = "Blanket"
    ~ return 1
}
{ b16_has_sack == 1:
    ~ b16_has_sack = 0
    ~ b16_lost_item = "Sack"
    ~ return 1
}
{ b16_has_mitts == 1:
    ~ b16_has_mitts = 0
    ~ b16_lost_item = "Coney-skin Mitts"
    ~ return 1
}
{ b16_has_wolfskin_cloak == 1:
    ~ b16_has_wolfskin_cloak = 0
    ~ b16_lost_item = "Wolfskin Cloaks"
    ~ return 1
}
{ b16_has_wildcat_pelt == 1:
    ~ b16_has_wildcat_pelt = 0
    ~ b16_lost_item = "Wildcat Pelts"
    ~ return 1
}
{ b16_has_bearskin_cloak == 1:
    ~ b16_has_bearskin_cloak = 0
    ~ b16_lost_item = "Bearskin Cloaks"
    ~ return 1
}
{ b16_has_white_wolf_pelt == 1:
    ~ b16_has_white_wolf_pelt = 0
    ~ b16_lost_item = "White Wolf Pelts"
    ~ return 1
}
{ b16_has_kalkoth_hide == 1:
    ~ b16_has_kalkoth_hide = 0
    ~ b16_lost_item = "Kalkoth Hides"
    ~ return 1
}
{ b16_has_corvayl_cloak == 1:
    ~ b16_has_corvayl_cloak = 0
    ~ b16_lost_item = "Black Corvayl Cloaks"
    ~ return 1
}
// R3: fallback unreachable in B16 (pack LIST only ever holds Herbs, handled
// above; kept as toolkit-parity pool step).
{ remove_one_pack_item() == 1:
    ~ b16_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b16_lost_item = "Meal"
    ~ return 1
}
~ b16_lost_item = ""
~ return 0

=== b16_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b16_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b16_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b16_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

=== b16_lose_one_weapon ===
// P2: erase one hand weapon (sect131 disintegration; sect308 = inline R1
// wielded-class proxy in enrich_p2, no helper call), deterministic
// precedence (no held-weapon state; Bow flag excluded as not a LIST weapon).
{ weapons ? Broadsword:
    ~ weapons -= Broadsword
    {""}**Broadsword destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Warhammer:
    ~ weapons -= Warhammer
    {""}**Warhammer destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Axe:
    ~ weapons -= Axe
    {""}**Axe destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Sword:
    ~ weapons -= Sword
    {""}**Sword destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? BoneSword:
    ~ weapons -= BoneSword
    {""}**BoneSword destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Spear:
    ~ weapons -= Spear
    {""}**Spear destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Mace:
    ~ weapons -= Mace
    {""}**Mace destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Quarterstaff:
    ~ weapons -= Quarterstaff
    {""}**Quarterstaff destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Dagger:
    ~ weapons -= Dagger
    {""}**Dagger destroyed. Weapons: {weapons}.**
    ->->
}
{""}**No weapon to lose.**
->->

=== function b16_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b16_psi_immune = 0
~ b16_kai_immune = 0
~ b16_force_unarmed = 0
~ b16_unarmed_rounds = 0
~ b16_kai_surge = 0
~ b16_kai_bonus = 8
~ b16_psychic_double = 0
~ b16_guardian_double = 0
~ b16_kai_half = 0
~ b16_flat_lloss = 0
~ b16_ignore_first_lloss = 0
~ b16_deathstaff_active = 0
~ return 1

// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// P1: cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b16_win_rounds = 0
    ~ b16_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b16_win_rounds = 0
{ b16_has_gm(KaiSurge) == 1:
    ~ b16_kai_surge = 1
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
{ b16_unarmed_rounds > 0:
    { round <= b16_unarmed_rounds:
        ~ b16_force_unarmed = 1
    - else:
        ~ b16_force_unarmed = 0
    }
}
~ cs_now = b16_effective_cs(immune_mb)
~ ratio = b16_effective_cs(immune_mb) - ecs
~ kai_now = b16_kai_active(immune_mb)
~ psi_now = b16_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b16_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b16_flat_lloss
}
{ b16_ignore_first_lloss == 1 and round == 1:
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
{ b16_has_gm(Deliverance) == 1 and b16_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b16_deliverance_used = 1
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
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "win"
    -> b16_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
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
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    ~ b16_win_rounds = 0
    ~ b16_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b16_win_rounds = 0
{ b16_has_gm(KaiSurge) == 1:
    ~ b16_kai_surge = 1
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
- (loop)
~ round = round + 1
{ b16_unarmed_rounds > 0:
    { round <= b16_unarmed_rounds:
        ~ b16_force_unarmed = 1
    - else:
        ~ b16_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b16_effective_cs(immune_mb) + eff_delta
~ ratio = b16_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b16_kai_active(immune_mb)
~ psi_now = b16_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b16_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b16_flat_lloss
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
{ b16_has_gm(Deliverance) == 1 and b16_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b16_deliverance_used = 1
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
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "win"
    -> b16_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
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
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win-branch (timed win by rounds; B16 evade extension for sect14) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds, allow_evade, evade_rounds) ===
{ lw_dead == 1:
    ~ b16_win_rounds = 0
    ~ b16_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b16_win_rounds = 0
{ b16_has_gm(KaiSurge) == 1:
    ~ b16_kai_surge = 1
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
{ b16_unarmed_rounds > 0:
    { round <= b16_unarmed_rounds:
        ~ b16_force_unarmed = 1
    - else:
        ~ b16_force_unarmed = 0
    }
}
~ cs_now = b16_effective_cs(immune_mb)
~ ratio = b16_effective_cs(immune_mb) - ecs
~ kai_now = b16_kai_active(immune_mb)
~ psi_now = b16_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b16_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b16_flat_lloss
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
{ b16_has_gm(Deliverance) == 1 and b16_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b16_deliverance_used = 1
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
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "win"
    -> b16_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and round < max_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b16_win_rounds = round
    ~ b16_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b16_win_rounds = round
        ~ b16_clear_combat_flags()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- WIZ: character creation (New 4-of-12 GM + GWM 2-of-10 + kit 4-of-9, Veteran 7-of-12 + GWM 5 + carry-over) ----------
// Source numbers (frontmatter): New CS 25+RNT, END 30+RNT, Gold 20+RNT (RNT 0 counts 0);
// pick exactly 4 of 12 Grand Master Disciplines (rank Defender); Grand Weaponmastery
// exactly 2 mastered weapons at Defender (+1 per completed GM-series book);
// kit exactly 4 of 9 + Map/Backpack free (Sword/Bow/Quiver-6-Arrows/Axe/2-Meals/Rope/
// Laumspur-1-dose/Quarterstaff/Dagger; Weapons cap 2, Backpack cap 10).
// Veteran (canonical sequential entry: 3 completed GM-series books, 7 disciplines =
// Sun Lord): CS/END steppers 28-37/36-45 (= New ranges 25-34/30-39 + excess bonus
// +3 CS/+6 END for 7-vs-4 disciplines, +1 CS/+2 END per completed book folded into
// bounds, see decisions.log wiz-stepper-bounds); carried Gold 0-50 + pouch roll
// RNT+20 capped 50; fresh pick 7 GM + GWM 5 (all Kai/Magnakai retained); Weapons <=2 +
// Bow/Quiver6; 10 Special carry-overs (gamerulz list) Yes/No chain; Backpack Rope/
// Laumspur-1/Meals stepper (pack cap 10; other P2 Backpack toggles are in-book finds).
// Both paths: pack_cap=10 before any pack offer, retained populated, Deliverance/Kai-surge flags reset.
// B16 wizard clone-adapt (B15 final pattern, b16_ prefix): dispatcher choose_path, paged
// pickers (visible <=8), undo stacks, steppers. Rank labels from levels frontmatter:
// New Kai Grand Defender (4), Veteran Sun Lord (7). Kika absent in B16 (0 hits).
// Sun Lord improved tier: no auto combat term cloned (B15 pattern: tier terms only
// where sects invoke them; 0 B16 invocation sects, see decisions.log wiz-sunlord).

VAR b16_undo1 = ()
VAR b16_undo2 = ()
VAR b16_undo3 = ()
VAR b16_undo4 = ()
VAR b16_undo5 = ()
VAR b16_undo6 = ()
VAR b16_undo7 = () // WIZ: GM undo stack slot 7 (Veteran pick 7 of 7)
VAR b16_gwm_undo1 = ()
VAR b16_gwm_undo2 = ()
VAR b16_gwm_undo3 = ()
VAR b16_gwm_undo4 = ()
VAR b16_gwm_undo5 = () // WIZ: GWM undo stack slot 5 (Veteran pick 5 of 5)
VAR b16_pouch_rolled = 0 // WIZ: Veteran pouch RNT+20 roll-once flag (Back loops must not re-roll)

// WIZ: rank is discipline-count derived (levels list; Defender 4, Guardian 5,
// Sun Knight 6, Sun Lord 7). P1/P2 helpers b16_gm_count/b16_is_guardian (count>=5)/
// b16_is_sun_knight (count>=6)/b16_is_sun_lord (count>=7) cover rank use;
// no rank stepper (B15 pattern).

// WIZ: Special Items held count (toolkit special LIST + per-book Special toggles incl inert Vet toggles).
=== function b16_special_count() ===
~ temp sc16 = LIST_COUNT(special)
{ b16_has_quiver == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_deathstaff == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_black_token == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_platinum_amulet == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_black_amulet == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_runic_disc == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_korlinium == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_vashna == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_helshezag == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_scroll == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_silver_bracers == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_jewelled_mace == 1:
    ~ sc16 = sc16 + 1
}
{ b16_has_kagonite == 1:
    ~ sc16 = sc16 + 1
}
~ return sc16

// WIZ: Laumspur dose drink (+4 END after combat only; equipmnt item entry and
// rules summary both state the +4-after-combat dose effect, 1 dose; kit/Vet
// grant in the wizards below). Never pre-combat; caller win-gates (combat
// clones tunnel here on their win exits). Toolkit eat_laumspur (+3) NOT used.
=== function drink_b16_laumspur() ===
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

=== b16_offer_laumspur ===
// WIZ: post-combat offer (the 3 combat clones tunnel here on win before
// returning to the caller knot; instant at 0 doses or full END; loops).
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
    ~ temp lb_before16 = lw_end
    ~ drink_b16_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before16} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

// WIZ: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b16_reset_gear() ===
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
~ b16_has_bow = 0
~ b16_arrows = 0
~ b16_has_quiver = 0
~ b16_has_deathstaff = 0
~ b16_has_black_token = 0
~ b16_has_platinum_amulet = 0
~ b16_has_black_amulet = 0
~ b16_has_runic_disc = 0
~ b16_has_korlinium = 0
~ b16_has_vashna = 0
~ b16_has_helshezag = 0
~ b16_has_silver_bow = 0
~ b16_has_silver_bracers = 0
~ b16_has_jewelled_mace = 0
~ b16_has_kagonite = 0
~ b16_has_rope = 0
~ b16_has_wine = 0
~ b16_has_tinderbox = 0
~ b16_has_spyglass = 0
~ b16_has_ruby_ring = 0
~ b16_has_comb = 0
~ b16_has_pipe = 0
~ b16_has_blanket = 0
~ b16_has_sack = 0
~ b16_has_mitts = 0
~ b16_has_wolfskin_cloak = 0
~ b16_has_wildcat_pelt = 0
~ b16_has_bearskin_cloak = 0
~ b16_has_white_wolf_pelt = 0
~ b16_has_kalkoth_hide = 0
~ b16_has_corvayl_cloak = 0
~ b16_has_scroll = 0
~ b16_lost_item = ""
~ b16_last_starve = 3
~ return 1

// WIZ: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b16_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b16_gwm = ()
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
~ b16_undo1 = ()
~ b16_undo2 = ()
~ b16_undo3 = ()
~ b16_undo4 = ()
~ b16_undo5 = ()
~ b16_undo6 = ()
~ b16_undo7 = ()
~ b16_gwm_undo1 = ()
~ b16_gwm_undo2 = ()
~ b16_gwm_undo3 = ()
~ b16_gwm_undo4 = ()
~ b16_gwm_undo5 = ()
~ b16_pouch_rolled = 0
~ b16_psi_immune = 0
~ b16_kai_immune = 0
~ b16_force_unarmed = 0
~ b16_unarmed_rounds = 0
~ b16_win_rounds = 0
~ b16_kai_surge = 0
~ b16_kai_bonus = 8
~ b16_deliverance_used = 0
~ b16_psychic_double = 0
~ b16_guardian_double = 0
~ b16_kai_half = 0
~ b16_flat_lloss = 0
~ b16_ignore_first_lloss = 0 // WIZ: wiz-reset combat-flag clear (all combat flags cleared both paths)
~ b16_deathstaff_active = 0 // WIZ: sect345 election flag (B16-only; B15 clone had none)
~ b16_reset_gear()
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b16_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b16_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b16_undo1 = d
}
{ n == 1:
    ~ b16_undo2 = d
}
{ n == 2:
    ~ b16_undo3 = d
}
{ n == 3:
    ~ b16_undo4 = d
}
{ n == 4:
    ~ b16_undo5 = d
}
{ n == 5:
    ~ b16_undo6 = d
}
{ n == 6:
    ~ b16_undo7 = d
}
~ grand_master += d
->->

=== b16_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 7:
    ~ grand_master -= b16_undo7
    ~ b16_undo7 = ()
}
{ n == 6:
    ~ grand_master -= b16_undo6
    ~ b16_undo6 = ()
}
{ n == 5:
    ~ grand_master -= b16_undo5
    ~ b16_undo5 = ()
}
{ n == 4:
    ~ grand_master -= b16_undo4
    ~ b16_undo4 = ()
}
{ n == 3:
    ~ grand_master -= b16_undo3
    ~ b16_undo3 = ()
}
{ n == 2:
    ~ grand_master -= b16_undo2
    ~ b16_undo2 = ()
}
{ n == 1:
    ~ grand_master -= b16_undo1
    ~ b16_undo1 = ()
}
->->

=== function b16_gwm_can_undo(quota) ===
{ LIST_COUNT(b16_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b16_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b16_gwm_learn(w) ===
~ temp n = LIST_COUNT(b16_gwm)
{ n == 0:
    ~ b16_gwm_undo1 = w
}
{ n == 1:
    ~ b16_gwm_undo2 = w
}
{ n == 2:
    ~ b16_gwm_undo3 = w
}
{ n == 3:
    ~ b16_gwm_undo4 = w
}
{ n == 4:
    ~ b16_gwm_undo5 = w
}
~ b16_gwm += w
->->

=== b16_gwm_undo ===
~ temp n = LIST_COUNT(b16_gwm)
{ n == 5:
    ~ b16_gwm -= b16_gwm_undo5
    ~ b16_gwm_undo5 = ()
}
{ n == 4:
    ~ b16_gwm -= b16_gwm_undo4
    ~ b16_gwm_undo4 = ()
    ~ b16_gwm_undo5 = ()
}
{ n == 3:
    ~ b16_gwm -= b16_gwm_undo3
    ~ b16_gwm_undo3 = ()
    ~ b16_gwm_undo4 = ()
}
{ n == 2:
    ~ b16_gwm -= b16_gwm_undo2
    ~ b16_gwm_undo2 = ()
}
{ n == 1:
    ~ b16_gwm -= b16_gwm_undo1
    ~ b16_gwm_undo1 = ()
}
->->

=== function b16_wiz_weapons_total() ===
// WIZ: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b16_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b16_has_bow + b16_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b16_can_take_bow() ===
{ b16_bow_held() == 1:
    ~ return 0
}
{ b16_wiz_weapons_total() >= 2:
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

// Veteran: CS/END steppers (28-37/36-45) + carried Gold 0-50 + pouch RNT+20 (once, cap 50)
// + fresh 7 GM + GWM 5 + Weapons <=2 + Bow/Quiver6 + 10 Specials Yes/No + Rope/Laumspur/Meals.
=== veteran_character ===
~ b16_wiz_reset()
~ veteran_mode = 1
~ lw_cs = 28
~ lw_end_max = 36
~ lw_end = 36
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (28-37).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 28:
        ~ lw_cs = 28
    }
    { lw_cs > 37:
        ~ lw_cs = 37
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 28:
        ~ lw_cs = 28
    }
    { lw_cs > 37:
        ~ lw_cs = 37
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 28:
        ~ lw_cs = 28
    }
    { lw_cs > 37:
        ~ lw_cs = 37
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 28:
        ~ lw_cs = 28
    }
    { lw_cs > 37:
        ~ lw_cs = 37
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (36-45).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 36:
        ~ lw_end_max = 36
    }
    { lw_end_max > 45:
        ~ lw_end_max = 45
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 36:
        ~ lw_end_max = 36
    }
    { lw_end_max > 45:
        ~ lw_end_max = 45
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 36:
        ~ lw_end_max = 36
    }
    { lw_end_max > 45:
        ~ lw_end_max = 45
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 36:
        ~ lw_end_max = 36
    }
    { lw_end_max > 45:
        ~ lw_end_max = 45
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
~ temp pouch_before16 = gold
{ b16_pouch_rolled == 0:
    ~ pouch = roll_rnt() + 20
    ~ add_gold(pouch)
    ~ b16_pouch_rolled = 1
    { gold - pouch_before16 > 0:
        {""}**Pouch +{gold - pouch_before16} Gold Crowns. Gold {gold}/50.**
    }
    { gold - pouch_before16 == 0:
        {""}**Pouch full. Gold {gold}/50.**
    }
}
-> vet_disc
- (vet_disc)
{ LIST_COUNT(grand_master) >= 7:
    -> vet_disc_review
}
// WIZ: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b16_has_gm(GrandWeaponmastery) == 0:
    ~ b16_gwm = ()
    ~ b16_gwm_undo1 = ()
    ~ b16_gwm_undo2 = ()
    ~ b16_gwm_undo3 = ()
    ~ b16_gwm_undo4 = ()
    ~ b16_gwm_undo5 = ()
}
{""}**Veteran: choose 7 Grand Master Disciplines. ({7 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Sun Lord.**
+ { page == 0 and not b16_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b16_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b16_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b16_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b16_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b16_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b16_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b16_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b16_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b16_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b16_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b16_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b16_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b16_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b16_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b16_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b16_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b16_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b16_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b16_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b16_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b16_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b16_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b16_learn_gm(KaiAlchemy) -> vet_disc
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
+ { b16_gm_can_undo(7) == 1 } [Undo last] **Undo last** -> b16_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 7: {grand_master}. Rank Sun Lord.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b16_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b16_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b16_gwm = ()
    ~ b16_gwm_undo1 = ()
    ~ b16_gwm_undo2 = ()
    ~ b16_gwm_undo3 = ()
    ~ b16_gwm_undo4 = ()
    ~ b16_gwm_undo5 = ()
    -> vet_weapons
}
- (vet_gwm_pick)
{ LIST_COUNT(b16_gwm) >= 5:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 5 weapons. ({5 - LIST_COUNT(b16_gwm)} left.) Picked: {b16_gwm}.**
+ { wm_page == 0 and not (b16_gwm ? GWM_Axe) } [Axe] **Axe** -> b16_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_Sword) } [Sword] **Sword** -> b16_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b16_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b16_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_Mace) } [Mace] **Mace** -> b16_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b16_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Spear) } [Spear] **Spear** -> b16_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b16_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b16_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b16_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b16_gwm_can_undo(5) == 1 } [Undo last] **Undo last** -> b16_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 5: {b16_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b16_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow and Silver Bow count). ({weapons} Bow {b16_has_bow} Silver Bow {b16_has_silver_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b16_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b16_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b16_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b16_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b16_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b16_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b16_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b16_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b16_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b16_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b16_has_bow == 1 or b16_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b16_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b16_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b16_has_quiver = 1
    ~ b16_arrows = 6
    -> vet_sp_somm
+ [No Quiver] **No Quiver** ->
    ~ b16_has_quiver = 0
    ~ b16_arrows = 0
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
    ~ b16_has_vashna = 1
    -> vet_sp_bracers
+ [No Dagger of Vashna] **No Dagger of Vashna** ->
    ~ b16_has_vashna = 0
    -> vet_sp_bracers
+ [Back] **Back** -> vet_sp_crystal
- (vet_sp_bracers)
{""}**Veteran: carry Silver Bracers? (Special)**
+ [Yes Silver Bracers] **Yes Silver Bracers** ->
    ~ b16_has_silver_bracers = 1
    -> vet_sp_jewelmace
+ [No Silver Bracers] **No Silver Bracers** ->
    ~ b16_has_silver_bracers = 0
    -> vet_sp_jewelmace
+ [Back] **Back** -> vet_sp_vashna
- (vet_sp_jewelmace)
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Jewelled Mace] **Yes Jewelled Mace** ->
    ~ b16_has_jewelled_mace = 1
    -> vet_sp_silverbow
+ [No Jewelled Mace] **No Jewelled Mace** ->
    ~ b16_has_jewelled_mace = 0
    -> vet_sp_silverbow
+ [Back] **Back** -> vet_sp_bracers
- (vet_sp_silverbow)
~ temp wiz_weap_silver = b16_wiz_weapons_total()
{""}**Veteran: carry Silver Bow of Duadon? (counts to 2 Weapon slots, used {wiz_weap_silver}/2.)**
+ { b16_wiz_weapons_total() < 2 or b16_has_silver_bow == 1 } [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b16_has_silver_bow = 1
    -> vet_sp_helshezag
+ [No Silver Bow] **No Silver Bow** ->
    ~ b16_has_silver_bow = 0
    -> vet_sp_helshezag
+ [Back] **Back** -> vet_sp_jewelmace
- (vet_sp_helshezag)
{""}**Veteran: carry Helshezag? (Special)**
+ [Yes Helshezag] **Yes Helshezag** ->
    ~ b16_has_helshezag = 1
    -> vet_sp_kagonite
+ [No Helshezag] **No Helshezag** ->
    ~ b16_has_helshezag = 0
    -> vet_sp_kagonite
+ [Back] **Back** -> vet_sp_silverbow
- (vet_sp_kagonite)
{""}**Veteran: carry Kagonite Chainmail? (Special)**
+ [Yes Kagonite Chainmail] **Yes Kagonite Chainmail** ->
    ~ b16_has_kagonite = 1
    -> vet_sp_korlinium
+ [No Kagonite Chainmail] **No Kagonite Chainmail** ->
    ~ b16_has_kagonite = 0
    -> vet_sp_korlinium
+ [Back] **Back** -> vet_sp_helshezag
- (vet_sp_korlinium)
{""}**Veteran: carry Korlinium Scabbard? (Special)**
+ [Yes Korlinium Scabbard] **Yes Korlinium Scabbard** ->
    ~ b16_has_korlinium = 1
    -> vet_pack_rope
+ [No Korlinium Scabbard] **No Korlinium Scabbard** ->
    ~ b16_has_korlinium = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_kagonite
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b16_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b16_has_rope = 1
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    ~ b16_has_rope = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_sp_korlinium
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion? (Backpack, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (laumspur > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    { laumspur == 0:
        ~ add_laumspur(1)
    }
    -> vet_meals
+ [No Laumspur] **No Laumspur** ->
    ~ laumspur = 0
    ~ pack -= Herbs
    -> vet_meals
+ [Back] **Back** -> vet_pack_rope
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
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b16_bow_held() == 1 and b16_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b16_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Weapons {weapons}. Bow {b16_has_bow}. Silver Bow {b16_has_silver_bow}. Arrows {b16_arrows}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b16_special_count()} incl. toggles). Rank Sun Lord.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b16_special_count()} incl. toggles), Weapons {weapons}, Bow {b16_has_bow}, Silver Bow {b16_has_silver_bow}, Arrows {b16_arrows}. Laumspur doses {laumspur}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Rank Sun Lord.**
->->

// New: RNT CS 25+/END 30+/Gold 20+ (reroll at stats) + pick 4 GM + GWM 2 + kit exactly 4-of-9 + Map.
=== new_character_new ===
~ b16_wiz_reset()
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
{ b16_has_gm(GrandWeaponmastery) == 0:
    ~ b16_gwm = ()
    ~ b16_gwm_undo1 = ()
    ~ b16_gwm_undo2 = ()
    ~ b16_gwm_undo3 = ()
    ~ b16_gwm_undo4 = ()
    ~ b16_gwm_undo5 = ()
}
{""}**Choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
+ { page == 0 and not b16_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b16_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b16_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b16_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b16_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b16_learn_gm(Deliverance) -> pick
+ { page == 0 and not b16_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b16_learn_gm(Assimilance) -> pick
+ { page == 1 and not b16_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b16_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b16_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b16_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b16_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b16_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b16_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b16_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b16_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b16_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b16_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b16_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b16_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b16_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b16_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b16_learn_gm(KaiAlchemy) -> pick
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
+ { b16_gm_can_undo(4) == 1 } [Undo last] **Undo last** -> b16_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b16_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b16_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b16_gwm = ()
    ~ b16_gwm_undo1 = ()
    ~ b16_gwm_undo2 = ()
    ~ b16_gwm_undo3 = ()
    ~ b16_gwm_undo4 = ()
    ~ b16_gwm_undo5 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b16_gwm) >= 2:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b16_gwm)} left.) Picked: {b16_gwm}.**
+ { wm_page == 0 and not (b16_gwm ? GWM_Axe) } [Axe] **Axe** -> b16_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_Sword) } [Sword] **Sword** -> b16_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b16_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b16_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b16_gwm ? GWM_Mace) } [Mace] **Mace** -> b16_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b16_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Spear) } [Spear] **Spear** -> b16_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b16_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b16_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b16_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b16_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b16_gwm_can_undo(2) == 1 } [Undo last] **Undo last** -> b16_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 2: {b16_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b16_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b16_reset_gear()
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 4:
    -> armoury_done
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b16_special_count()
{""}**Outfitting: choose exactly 4 of 9 ({4 - kit_picks} left). Weapons {weapons}. Bow {b16_has_bow}. Arrows {b16_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks.**
+ { kit_page == 0 and not (weapons ? Sword) and b16_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b16_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b16_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b16_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b16_has_quiver = 1
    ~ b16_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Axe) and b16_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b16_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope] **Rope** ->
    ~ b16_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Quarterstaff) and b16_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Dagger) and b16_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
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
{ b16_bow_held() == 1 and b16_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Defender.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b16_special_count()} incl. toggles), Weapons {weapons}, Bow {b16_has_bow}, Silver Bow {b16_has_silver_bow}, Arrows {b16_arrows}.**
{""}**Grand Master: {grand_master}. GWM {b16_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Rank Kai Grand Defender.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
