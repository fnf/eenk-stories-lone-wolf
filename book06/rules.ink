// rules.ink - Book 06 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P1: real combat (B5 port: combat/capped/surprise/temp/win_branch/rnt_trap) + b6_effective_cs (Weaponmastery+3/Psi/Circles/Shield/Sword gates) + Bow RNT helper + Nexus/Hunt hooks. No B5 bleed/shops/puzzles port.
// P3: Curing tick + Hunt meal + Alether offer/clear + Laumspur/Rendalim/Taunor heal-post + B6-aware loss + combat_threshold/win_branch_evade.
// P0 pack_used/add_pack kept (single-slot, P2 multi-VAR). P4: New/Veteran wizards (pick-3/10 + WM 3-pick + kit 5/12 + carryover), WM mastered-3 replaces assume-Bow, Bow strict, circles max.
// P5: Bow-counts-to-2 (total+wrappers+wizards+Bronin) + Quiver counts 212 + arrow rulings + 295 gating notes. Engine untouched.
// P6: Helmet/Chainmail/Waistcoat END-revert on 212 give (b6_remove_*). WM pretty deferred (no string-concat precedent, cosmetic). Engine untouched.
// P8: trap>dead (26 Jakan immediate), Bronin clear on Warhammer swap/sell (no leak to ordinary).

// P0: Magnakai disciplines (Kai-10 mastered, engine Disciplines untouched).
LIST Magnakai = Weaponmastery, AnimalControl, Curing, Invisibility, Huntmastery, Pathsmanship, PsiSurge, PsiScreen, Nexus, Divination
VAR magnakai = ()
=== function b6_has_disc(d) ===
~ return magnakai ? d

// ---------- Book06 P1: state ----------
VAR b6_has_bow = 0
VAR b6_arrows = 0
VAR b6_has_silverbow = 0
VAR b6_has_jakan = 0
VAR b6_jakan_broken = 0
VAR b6_no_shield = 0
VAR b6_no_sword = 0
VAR b6_bow_combat = 0
VAR b6_psi_immune = 0
VAR b6_cold_drain = 0
VAR b6_evade_max = 0
VAR b6_win_rounds = 0
VAR b6_saved_end = 0
VAR b6_saved_max = 0

// ---------- Book06 P2: gates+bulk inventory/economy ----------
// Short Sword aliased to Sword (Armory has no ShortSword; B1/B2/B3 precedent).
// P4: Quiver is b6_has_quiver + b6_arrows 6 (Special slung, not Backpack; not counted in b6_count_specials). Waistcoat is toolkit Special +2END via b6_add_waistcoat.
// Small Silver Key is Special pocket (VAR, not pack SilverKey). Varetta Map is Special (VAR).
// Tekaro/Sommerlund/Luyen Maps + Taunor + Alether + Wine + Mirror + Rendalim are Backpack slots (VARs counted in pack_used).
VAR b6_wager = 0
VAR b6_has_cess = 0
VAR b6_has_small_key = 0
VAR b6_has_whistle = 0
VAR b6_has_varetta_map = 0
VAR b6_has_map_tekaro = 0
VAR b6_has_map_sommerlund = 0
VAR b6_has_map_luyen = 0
VAR b6_has_rubyring = 0
VAR b6_has_silverbrooch = 0
VAR b6_has_bronin = 0
VAR b6_has_taunor = 0
VAR b6_alether = 0
VAR b6_alether_active = 0
VAR b6_borrowed_bow = 0
VAR b6_tourney_mod = 0
VAR b6_212_silver = 0
VAR b6_has_lorestone = 0
VAR b6_has_wine = 0
VAR b6_has_mirror = 0
VAR b6_rendalim_n = 0

// ---------- Book06 P4: Weaponmastery mastered-3 + wizard state ----------
// B6WM mastered list (Kai Master Superior picks 3; +1 per Magnakai book future). WMSword covers Short Sword (98 alias, no Armory entry) + BoneSword (toolkit WS precedent) + Sommerswerd.
// WMBow gates melee-bow (26) + RNT +3 strict (replaces P1 assume-Bow-mastered).
LIST B6WM = WMAxe, WMSword, WMDagger, WMMace, WMQuarterstaff, WMSpear, WMWarhammer, WMBroadsword, WMBow
VAR b6_wm = ()
VAR b6_undo1 = ()
VAR b6_undo2 = ()
VAR b6_undo3 = ()
VAR b6_wm_undo1 = ()
VAR b6_wm_undo2 = ()
VAR b6_wm_undo3 = ()
VAR b6_circle_applied = 0
VAR b6_has_quiver = 0
VAR b6_safekept = 0
VAR b6_vet_carried = 0
VAR b6_vet_pouch = -1 // P11: sticky pouch roll (reroll farm via Back).

=== function b6_bonus_bronin() ===
// Bronin Warhammer +1 CS when wielded (207/276). P9: suppressed in bow final (26 footnote bars other-weapon). P11: suppressed when Sword wielded (one-weapon, Sword +8 wins).
{ b6_bow_combat == 1:
    ~ return 0
}
{ has_sommerswerd() == 1 and b6_no_sword == 0:
    ~ return 0
}
{ weapons ? Warhammer and b6_has_bronin == 1:
    ~ return 1
}
~ return 0

=== function b6_bonus_alether() ===
// Alether-berries +2 CS this combat (toolkit alether_active is +4, never reused).
{ b6_alether_active == 1:
    ~ return 2
}
~ return 0

=== function b6_bonus_tourney() ===
// Tourney -2 (Jakan 298) / -4 (bone 214) for 26 bow final only.
{ b6_bow_combat == 1:
    ~ return b6_tourney_mod
}
~ return 0

=== function b6_count_specials() ===
// Toolkit specials + B6 Special flags (Cess/Ring/Brooch/Key/Whistle/Varetta). Starting Map counts (mild generosity).
// P3: + Silver Bow (Special per 252; needed for 212 2-for-horse).
// P5: + Quiver (Special slung per equipmnt; 212 horse 2-Specials counts Quiver as 1).
~ temp n = LIST_COUNT(special)
~ n = n + b6_has_cess + b6_has_rubyring + b6_has_silverbrooch + b6_has_small_key + b6_has_whistle + b6_has_varetta_map + b6_has_silverbow + b6_has_quiver
~ return n

=== function b6_rank() ===
// Magnakai rank ~= discs held (Kai Master Superior 3+; Guardian/Warmarn/Savant future). Unused B6 (no rank gates).
~ return LIST_COUNT(magnakai)

// ---------- Book06 P4: wizard helpers (rules-only, engine untouched) ----------
=== function b6_can_undo(page) ===
{ LIST_COUNT(magnakai) == 0:
    ~ return 0
}
{ LIST_COUNT(magnakai) >= 3:
    ~ return 0
}
~ return 1

=== b6_learn(d) ===
~ temp n = LIST_COUNT(magnakai)
{ n == 0:
    ~ b6_undo1 = d
}
{ n == 1:
    ~ b6_undo2 = d
}
{ n == 2:
    ~ b6_undo3 = d
}
~ magnakai += d
->->

=== b6_undo_last_pick ===
~ temp n = LIST_COUNT(magnakai)
{ n == 3:
    ~ magnakai -= b6_undo3
    ~ b6_undo3 = ()
}
{ n == 2:
    ~ magnakai -= b6_undo2
    ~ b6_undo2 = ()
}
{ n == 1:
    ~ magnakai -= b6_undo1
    ~ b6_undo1 = ()
}
->->

=== function b6_wm_can_undo(page) ===
{ LIST_COUNT(b6_wm) == 0:
    ~ return 0
}
{ LIST_COUNT(b6_wm) >= 3:
    ~ return 0
}
~ return 1

=== b6_wm_learn(w) ===
~ temp n = LIST_COUNT(b6_wm)
{ n == 0:
    ~ b6_wm_undo1 = w
}
{ n == 1:
    ~ b6_wm_undo2 = w
}
{ n == 2:
    ~ b6_wm_undo3 = w
}
~ b6_wm += w
->->

=== b6_wm_undo_last_pick ===
~ temp n = LIST_COUNT(b6_wm)
{ n == 3:
    ~ b6_wm -= b6_wm_undo3
    ~ b6_wm_undo3 = ()
}
{ n == 2:
    ~ b6_wm -= b6_wm_undo2
    ~ b6_wm_undo2 = ()
}
{ n == 1:
    ~ b6_wm -= b6_wm_undo1
    ~ b6_wm_undo1 = ()
}
->->

=== function b6_wm_has_bow() ===
{ b6_wm ? WMBow:
    ~ return 1
}
~ return 0

=== function b6_wm_has_melee() ===
// P4: mastered melee held? Sword covers Short/Bone/Sommerswerd; Broadsword distinct except Sword also covers Sommerswerd.
// P11: Sword wielded (Special) blocks non-Sword WM (B2 bonus_weaponskill precedent, one-weapon).
{ has_sommerswerd() == 1 and b6_no_sword == 0:
    { b6_wm ? WMSword or b6_wm ? WMBroadsword:
        ~ return 1
    }
    ~ return 0
}
{ b6_wm ? WMAxe and weapons ? Axe:
    ~ return 1
}
{ b6_wm ? WMSword and weapons ? Sword:
    ~ return 1
}
{ b6_wm ? WMSword and weapons ? BoneSword:
    ~ return 1
}
{ b6_wm ? WMDagger and weapons ? Dagger:
    ~ return 1
}
{ b6_wm ? WMMace and weapons ? Mace:
    ~ return 1
}
{ b6_wm ? WMQuarterstaff and weapons ? Quarterstaff:
    ~ return 1
}
{ b6_wm ? WMSpear and weapons ? Spear:
    ~ return 1
}
{ b6_wm ? WMWarhammer and weapons ? Warhammer:
    ~ return 1
}
{ b6_wm ? WMBroadsword and weapons ? Broadsword:
    ~ return 1
}
{ (b6_wm ? WMSword or b6_wm ? WMBroadsword) and has_sommerswerd() == 1 and b6_no_sword == 0:
    ~ return 1
}
~ return 0

=== function b6_add_waistcoat() ===
// P4: Waistcoat Special +2END (B3 pattern, dead/dup guards).
{ lw_dead == 1:
    ~ return 0
}
{ special ? Waistcoat:
    ~ return 0
}
~ special += Waistcoat
~ lw_end_max = lw_end_max + 2
~ lw_end = lw_end + 2
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== function b6_remove_helmet() ===
// P6: Helmet give at 212 reverts +2END (Veteran carry auto-END parity, dead/no-op guards).
{ special ? Helmet == 0:
    ~ return 0
}
~ special -= Helmet
~ lw_end_max = lw_end_max - 2
~ lw_end = lw_end - 2
{ lw_end < 1:
    ~ lw_end = 1
}
~ return 1

=== function b6_remove_chainmail() ===
// P6: Chainmail give at 212 reverts +4END (Veteran carry auto-END parity, dead/no-op guards).
{ special ? Chainmail == 0:
    ~ return 0
}
~ special -= Chainmail
~ lw_end_max = lw_end_max - 4
~ lw_end = lw_end - 4
{ lw_end < 1:
    ~ lw_end = 1
}
~ return 1

=== function b6_remove_waistcoat() ===
// P6: Waistcoat give at 212 reverts +2END (b6_add_waistcoat inverse, B3 P13 pattern, no-op guard).
{ special ? Waistcoat == 0:
    ~ return 0
}
~ special -= Waistcoat
~ lw_end_max = lw_end_max - 2
~ lw_end = lw_end - 2
{ lw_end < 1:
    ~ lw_end = 1
}
~ return 1

=== function b6_revert_circle_end() ===
// P4: revert circles END (Back-loop hygiene, finish_kit/vet_disc entry + review idempotent).
{ b6_circle_applied == 0:
    ~ return 0
}
~ lw_end_max = lw_end_max - b6_circle_applied
~ lw_end = lw_end - b6_circle_applied
{ lw_end < 1:
    ~ lw_end = 1
}
~ b6_circle_applied = 0
~ return 1

=== function b6_drink_taunor() ===
// Taunor Water +6 capped, clears flag. Returns 1 if drunk.
{ b6_has_taunor == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b6_has_taunor = 0
~ lw_end = lw_end + 6
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== function b6_swallow_alether() ===
// P3: swallow 1 handful (123) OR 1 shop potion (2) pre-combat for +2 one combat. Returns 1 if swallowed.
{ lw_dead == 1:
    ~ return 0
}
{ b6_alether_active == 1:
    ~ return 0
}
{ pack ? AletherPotion:
    ~ pack -= AletherPotion
    ~ b6_alether_active = 1
    ~ return 1
}
{ b6_alether <= 0:
    ~ return 0
}
~ b6_alether = b6_alether - 1
~ b6_alether_active = 1
~ return 1

=== b6_offer_bronin ===
// Bronin Warhammer offer (207/276 twins). Sets +1 flag on take/swap.
// P5: Bow-counts-to-2 via b6_weapons_total + swap-Bow.
{ lw_dead == 1:
    ->->
}
{ weapons ? Warhammer and b6_has_bronin == 1:
    ->->
}
+ { b6_weapons_total() < 2 and weapons ? Warhammer == 0 } [Take Bronin Warhammer] **Take Bronin Warhammer** ->
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Took Bronin Warhammer (+1 CS).**
    ->->
+ { weapons ? Warhammer and b6_has_bronin == 0 } [Swap for Bronin Warhammer] **Swap for Bronin Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? Axe } [Swap Axe for Bronin] **Swap Axe for Bronin** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Axe for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? Sword } [Swap Sword for Bronin] **Swap Sword for Bronin** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Sword for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? Dagger } [Swap Dagger for Bronin] **Swap Dagger for Bronin** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Dagger for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? Mace } [Swap Mace for Bronin] **Swap Mace for Bronin** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Mace for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? Quarterstaff } [Swap Quarterstaff for Bronin] **Swap Quarterstaff for Bronin** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Quarterstaff for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? Spear } [Swap Spear for Bronin] **Swap Spear for Bronin** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Spear for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? Broadsword } [Swap Broadsword for Bronin] **Swap Broadsword for Bronin** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Broadsword for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and weapons ? BoneSword } [Swap BoneSword for Bronin] **Swap BoneSword for Bronin** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped BoneSword for Bronin Warhammer (+1 CS).**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer == 0 and b6_has_bow == 1 } [Swap Bow for Bronin] **Swap Bow for Bronin** ->
    ~ b6_has_bow = 0
    ~ add_weapon(Warhammer)
    ~ b6_has_bronin = 1
    {""}**Swapped Bow for Bronin Warhammer (+1 CS).**
    ->->
+ [Leave Warhammer] **Leave Warhammer** ->
    ->->

// P5: Bow-aware weapon offers (toolkit ignore Bow; B6 wrappers enforce total<2 + swap-Bow, engine untouched).
=== b6_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b6_weapons_total() < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ b6_has_bronin = 0
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and b6_has_bow == 1 } [Swap Bow] **Swap Bow** ->
    ~ b6_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

=== b6_offer_buy_weapon(w, price) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
{ gold < price:
    ->->
}
+ { b6_weapons_total() < 2 } [Buy {w} {price}GC] **Buy {w} {price}GC** ->
    ~ add_gold(0 - price)
    ~ add_weapon(w)
    {""}**Bought {w} for {price}GC. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Axe } [Buy {w}, swap Axe] **Buy {w}, swap Axe** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Axe. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Sword } [Buy {w}, swap Sword] **Buy {w}, swap Sword** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Sword. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Dagger } [Buy {w}, swap Dagger] **Buy {w}, swap Dagger** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Dagger. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Mace } [Buy {w}, swap Mace] **Buy {w}, swap Mace** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Mace. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Quarterstaff } [Buy {w}, swap Quarterstaff] **Buy {w}, swap Quarterstaff** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Quarterstaff. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Spear } [Buy {w}, swap Spear] **Buy {w}, swap Spear** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Spear. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Warhammer } [Buy {w}, swap Warhammer] **Buy {w}, swap Warhammer** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Warhammer)
    ~ b6_has_bronin = 0
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Warhammer. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? Broadsword } [Buy {w}, swap Broadsword] **Buy {w}, swap Broadsword** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Broadsword. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and weapons ? BoneSword } [Buy {w}, swap BoneSword] **Buy {w}, swap BoneSword** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped BoneSword. Weapons: {weapons}.**
    ->->
+ { b6_weapons_total() >= 2 and b6_has_bow == 1 } [Buy {w}, swap Bow] **Buy {w}, swap Bow** ->
    ~ add_gold(0 - price)
    ~ b6_has_bow = 0
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Bow. Weapons: {weapons}.**
    ->->
+ [Skip] **Skip** ->
    ->->

=== b6_offer_taunor ===
{ lw_dead == 1:
    ->->
}
+ [Drink Taunor Water now (+6)] **Drink Taunor Water now (+6)** ->
    ~ lw_end = lw_end + 6
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Restored to {lw_end}/{lw_end_max}.**
    ->->
+ { b6_has_taunor == 0 and has_backpack == 1 and pack_used() < 8 } [Keep Water in Backpack] **Keep Water in Backpack** ->
    ~ b6_has_taunor = 1
    {""}**Kept Taunor Water (6 END, 1 dose).**
    ->->
+ [Leave Water] **Leave Water** ->
    ->->

// ---------- Book06 P3: Curing/Hunt/Alether/healing/consumables ----------
=== function b6_curing_tick(fought) ===
// P3: Curing +1/section non-combat, distinct from Kai Healing (inert B6: disciplines empty).
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b6_has_disc(Curing) == 0:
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

=== function b6_require_meal(is_wilderness) ===
// P3: Hunt first (unconditional, even desert/wasteland ignores wilderness flag), then Meal, else -3. No Laumspur-as-Meal (unlike toolkit).
{ b6_has_disc(Huntmastery):
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

=== offer_b6_alether ===
// P3: pre-combat Alether (berries handful OR shop potion) +2 one combat.
{ lw_dead == 1:
    ->->
}
{ pack ? AletherPotion == 0 and b6_alether <= 0:
    ->->
}
{ b6_alether_active == 1:
    ->->
}
+ [Swallow Alether] **Swallow Alether** ->
    ~ b6_swallow_alether()
    {""}**Swallowed Alether (+2 CS this combat).**
    ->->
+ [Keep Alether] **Keep Alether** ->
    ->->

// P3: Laumspur Potion +4 (B5 port without bleed; toolkit has pickup only, no drink/offer).
=== function drink_laumspur_potion() ===
{ lw_dead == 1:
    ~ return 0
}
{ laumspur_potion <= 0:
    ~ return 0
}
{ pack ? LaumspurPotion == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ laumspur_potion = laumspur_potion - 1
~ lw_end = lw_end + 4
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ laumspur_potion == 0:
    ~ pack -= LaumspurPotion
}
~ return 1

=== offer_laumspur_potion ===
// P3: post-combat only (B5 port, loop). Do not offer pre-combat.
{ lw_dead == 1:
    ->->
}
{ laumspur_potion <= 0:
    ->->
}
{ pack ? LaumspurPotion == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ laumspur_potion <= 0:
    ->->
}
{ pack ? LaumspurPotion == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur_potion} doses.**
+ [Drink Laumspur Potion] **Drink Laumspur Potion** ->
    ~ drink_laumspur_potion()
    -> loop
+ [Keep Laumspur Potion] **Keep Laumspur Potion** ->
    ->->

// P3: Rendalim +6 (capped, after-combat only). Backpack per-dose slots (P2 pack_used).
=== function b6_drink_rendalim() ===
{ lw_dead == 1:
    ~ return 0
}
{ b6_rendalim_n <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b6_rendalim_n = b6_rendalim_n - 1
~ lw_end = lw_end + 6
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b6_rendalim ===
{ lw_dead == 1:
    ->->
}
{ b6_rendalim_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b6_rendalim_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Rendalim {b6_rendalim_n} doses.**
+ [Drink Rendalim] **Drink Rendalim** ->
    ~ b6_drink_rendalim()
    -> loop
+ [Keep Rendalim] **Keep Rendalim** ->
    ->->

// P3: Taunor drink-from-Backpack (pickup is b6_offer_taunor; this is heal-post).
=== offer_b6_taunor_drink ===
{ lw_dead == 1:
    ->->
}
{ b6_has_taunor == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b6_has_taunor == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Taunor Water.**
+ [Drink Taunor Water] **Drink Taunor Water** ->
    ~ b6_drink_taunor()
    -> loop
+ [Keep Taunor Water] **Keep Taunor Water** ->
    ->->

// P3: B6-aware single-item loss (toolkit first, then B6 VARs least-critical-first). Wine/Mirror triage: take-only per source (no drink), counted + removable here.
=== function b6_remove_one_pack_item() ===
// P11: B6 useless (Mirror/Wine take-only) before toolkit heals (was toolkit-first lost Laumspur+4 keeping Wine).
{ b6_has_mirror == 1:
    ~ b6_has_mirror = 0
    ~ return 1
}
{ b6_has_wine == 1:
    ~ b6_has_wine = 0
    ~ return 1
}
~ temp r = remove_one_pack_item()
{ r == 1:
    ~ return 1
}
{ b6_has_map_luyen == 1:
    ~ b6_has_map_luyen = 0
    ~ return 1
}
{ b6_has_map_sommerlund == 1:
    ~ b6_has_map_sommerlund = 0
    ~ return 1
}
{ b6_has_map_tekaro == 1:
    ~ b6_has_map_tekaro = 0
    ~ return 1
}
{ b6_has_taunor == 1:
    ~ b6_has_taunor = 0
    ~ return 1
}
{ b6_rendalim_n > 0:
    ~ b6_rendalim_n = b6_rendalim_n - 1
    ~ return 1
}
{ b6_alether > 0:
    ~ b6_alether = b6_alether - 1
    ~ return 1
}
~ return 0

=== function b6_remove_one_backpack_item_or_meal() ===
// P3: B6-aware barter/loss (pack VARs + meals + weapon). P9: clear Bronin if Warhammer gone. P11: Bow last (counts to 2).
~ temp r = b6_remove_one_pack_item()
{ r == 1:
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ temp w = remove_one_weapon()
{ weapons ? Warhammer == 0:
    ~ b6_has_bronin = 0
}
{ w == 1:
    ~ return 1
}
{ b6_has_bow == 1:
    ~ b6_has_bow = 0
    ~ return 1
}
~ return 0

// ---------- Book06 P1: Lore-circles ----------
// Fire: Weaponmastery+Huntmastery +1CS+2END; Light: AnimalControl+Curing +0CS+3END;
// Solaris: Invisibility+Huntmastery+Pathsmanship +1CS+3END; Spirit: PsiSurge+PsiScreen+Nexus+Divination +3CS+3END.
// RULING Fire/Light primary (pick-3 can complete Fire/Light/Solaris; Spirit needs 4, impossible B6). All four coded, Spirit inert B6.
=== function b6_circle_cs() ===
~ temp n = 0
{ b6_has_disc(Weaponmastery) and b6_has_disc(Huntmastery):
    ~ n = n + 1
}
{ b6_has_disc(Invisibility) and b6_has_disc(Huntmastery) and b6_has_disc(Pathsmanship):
    ~ n = n + 1
}
{ b6_has_disc(PsiSurge) and b6_has_disc(PsiScreen) and b6_has_disc(Nexus) and b6_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b6_circle_end() ===
~ temp n = 0
{ b6_has_disc(Weaponmastery) and b6_has_disc(Huntmastery):
    ~ n = n + 2
}
{ b6_has_disc(AnimalControl) and b6_has_disc(Curing):
    ~ n = n + 3
}
{ b6_has_disc(Invisibility) and b6_has_disc(Huntmastery) and b6_has_disc(Pathsmanship):
    ~ n = n + 3
}
{ b6_has_disc(PsiSurge) and b6_has_disc(PsiScreen) and b6_has_disc(Nexus) and b6_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b6_apply_circle_end() ===
// P4: idempotent via b6_circle_applied (revert before re-apply on Back loops). Raises max (lorecrcl bonuses are additions to basic scores).
{ b6_circle_applied != 0:
    ~ return 0
}
~ temp b = b6_circle_end()
{ b > 0:
    ~ lw_end_max = lw_end_max + b
    ~ lw_end = lw_end + b
    ~ b6_circle_applied = b
}
~ return b

// ---------- Book06 P1: Weaponmastery +3 ----------
// P4: mastered-3 strict (replaces P1 assume-any/Bow). Melee +3 iff held weapon matches b6_wm (Sword covers Short/Bone/Sommerswerd; Bow alone still -4 via toolkit unarmed). Bow combat (26) +3 iff WMBow + bow held.
=== function b6_bonus_weaponmastery() ===
{ b6_has_disc(Weaponmastery) == 0:
    ~ return 0
}
{ b6_bow_combat == 1:
    { b6_wm ? WMBow and b6_bow_held() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b6_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

// ---------- Book06 P1: Psi-surge / Mindblast ----------
// PsiSurge discipline gives Psi-surge +4/-2END per round (needs END>6, not immune) exclusive with Mindblast +2 free (needs not immune). Cannot use simultaneously. Per-enemy immune via immune_mb (Mindblast) + b6_psi_immune (Psi-surge caller flag).
// RULING: Psi needs END>6 at round start (discplnz); Mindblast free, no END gate (discplnz gates Psi only). 77: immune_mb=1 blocks Mindblast, b6_psi_immune=0 allows Psi. 270/344/156: both immune.
=== function b6_bonus_psi(immune_mb) ===
// P11: TARGET-pool gate uses saved real END (26 bow final lw_end is TARGET 50, real END unchanged).
~ temp psi_end = lw_end
{ b6_bow_combat == 1:
    ~ psi_end = b6_saved_end
}
{ b6_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b6_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b6_psi_immune == 0:
    { psi_end > 6:
        ~ return 4
    }
    ~ return 0
}
{ immune_mb == 0 and b6_psi_immune == 1:
    ~ return 2
}
{ immune_mb == 0 and b6_psi_immune == 0:
    { psi_end > 6:
        ~ return 4
    }
    ~ return 2
}
~ return 0

=== function b6_psi_active(immune_mb) ===
{ b6_bonus_psi(immune_mb) == 4:
    ~ return 1
}
~ return 0

// ---------- Book06 P1: effective CS ----------
// Base toolkit effective_cs (Kai inert B6: disciplines empty; Shield/Sword/Potion/Alether/Unarmed live) + Magnakai Weaponmastery+3 + Psi/Mindblast + Circles, minus Shield/Sword suppress for 26 TARGET.
// RULING Jakan: bow-only, never cancels unarmed in melee (B5 Jakan was bone club; B6 Jakan is longbow, equipmnt Bow-alone still -4). No B5 one-arm/Alether-2/Kwaraz bleed.
=== function b6_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
{ b6_no_shield == 1 and special ? Shield:
    ~ cs = cs - 2
}
// P10: Sword subtract only when toolkit bonus live (suppress_unarmed already zeroes it; 26 bow final sets both, was -8 double).
{ b6_no_sword == 1 and has_sommerswerd() == 1 and suppress_unarmed == 0:
    ~ cs = cs - 8
}
~ cs = cs + b6_bonus_weaponmastery()
~ cs = cs + b6_bonus_psi(immune_mb)
~ cs = cs + b6_circle_cs()
// P2: Bronin +1 (Warhammer) + Alether-berries +2 + tourney -2/-4 (26 bow final only).
~ cs = cs + b6_bonus_bronin()
~ cs = cs + b6_bonus_alether()
~ cs = cs + b6_bonus_tourney()
~ return cs

// ---------- Book06 P1: Bow / ammo ----------
=== function b6_bow_held() ===
{ b6_has_bow == 1:
    ~ return 1
}
{ b6_has_silverbow == 1:
    ~ return 1
}
{ b6_has_jakan == 1 and b6_jakan_broken == 0:
    ~ return 1
}
// P2: borrowed tourney bow (60/214/298) counts as held for 340/26.
{ b6_borrowed_bow == 1:
    ~ return 1
}
~ return 0

// P5: Bow-counts-to-2 helpers (equipmnt max 2 Weapons, Bow is Weapons; Silverbow Special excluded, borrowed/Jakan tourney-only excluded).
=== function b6_weapons_total() ===
~ temp n = LIST_COUNT(weapons)
{ b6_has_bow == 1:
    ~ n = n + 1
}
~ return n

=== function b6_can_take_bow() ===
{ b6_bow_held() == 1:
    ~ return 0
}
{ b6_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== function b6_has_arrows() ===
{ b6_arrows > 0:
    ~ return 1
}
~ return 0

// Bow RNT bonus: Weaponmastery Bow +3 strict (P4 mastered-3: WM + WMBow + bow held) + Silver Bow +3 (stacks to +6 per 252 footnote, no WM needed). Huntmastery +1 caller-added (170 only). Arrows not checked here (tourney provides; b6_use_arrow strict tracks).
// P5 ruling: bonus ignores arrows (340 provides 3, 26 need-not-erase); field legs gate on Bow+Arrow, 141 tourney Bow-only.
=== function b6_bow_bonus() ===
~ temp b = 0
{ b6_has_disc(Weaponmastery) and b6_wm ? WMBow and b6_bow_held() == 1:
    ~ b = b + 3
}
{ b6_has_silverbow == 1:
    ~ b = b + 3
}
~ return b

// Ammo strict (P4): erase 1 if held, else 0 (Quiver 6 via wizard; 98 buy 2-for-1 cap6). Sections ignore return (tourney provides), fuzz-safe.
// P5: 340 provides 3 (no erase), 26 need-not-erase, field 95/170/178/243/268/301 erase 1 each (301 added P5).
=== function b6_use_arrow() ===
{ b6_arrows > 0:
    ~ b6_arrows = b6_arrows - 1
    ~ return 1
}
~ return 0

// ---------- Book06 P1: Huntmastery / Nexus hooks ----------
// Huntmastery ignores surprise/ambush CS loss (254/270 conditional). Nexus withstands heat/cold END loss (270 cold drain gate).
=== function b6_hunt_negates() ===
{ b6_has_disc(Huntmastery):
    ~ return 1
}
~ return 0

=== function b6_nexus_protects() ===
{ b6_has_disc(Nexus):
    ~ return 1
}
~ return 0


=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// Book06 P1: B5 port + B6 deltas (combat; Psi-surge cost, Nexus cold, evade-max, Shield/Sword gates).
// Book03 P12: dead-entry guard (combat, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b6_effective_cs(immune_mb) - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book02 P2: undead double (caller sets double_eloss=1; K/0 unaffected)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Capped combat (win-within-N vs still-after-N; P2) ----------
// Same as combat() but if neither side is dead after max_rounds rounds,
// sets combat_result = "timeout" and returns (caller diverts to still-target).
// Evade offered once before forcing timeout (no extra round).

=== combat_capped(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds) ===
// Book06 P1: B5 port + B6 deltas (capped; Psi-surge cost, Nexus cold, evade-max, Shield/Sword gates).
// Book03 P12: dead-entry guard (combat_capped, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
// P8: clamp max_rounds >= 1 (max==0 would timeout after 1 round unexpectedly).
{ max_rounds < 1:
    ~ max_rounds = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b6_effective_cs(immune_mb) - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book02 P2: undead double (caller sets double_eloss=1; K/0 unaffected)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max):
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0 // P8: hygiene
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book02 P6: combat with free surprise rounds ----------
// Same as combat() + free_rounds (ignore all LW losses incl K when round<=free).
// free_rounds: number of opening rounds with no LW damage (e.g., 2).

=== combat_surprise(name, ecs, eend, allow_evade, evade_rounds, immune_mb, free_rounds) ===
// Book06 P1: B5 port + B6 deltas (surprise free-R1-2; Psi-surge cost, Nexus cold, evade-max, Shield/Sword gates).
// Book03 P12: dead-entry guard (combat_surprise, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
// Book02 P7: clamp free_rounds >= 0 (mirror capped clamp)
{ free_rounds < 0:
    ~ free_rounds = 0
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b6_effective_cs(immune_mb) - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book02 P6: free surprise rounds (ignore all LW losses incl K)
{ round <= free_rounds:
    ~ lloss = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book04 P1: combat with temporary CS delta (first N rounds) ----------
// Same as combat() + cs_delta added to the ratio while round <= temp_rounds.
// cs_delta: signed CS shift (e.g., -2). temp_rounds: opening rounds covered.
// Mutual kill -> dead (win requires foe<=0 and lw_dead==0).

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// Book06 P1: B5 port + B6 deltas (temp CS-delta; Psi-surge cost, Nexus cold, evade-max, Shield/Sword gates).
// Book04 P1: dead-entry guard (combat_temp, parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book04 P1: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book04 P1: stale-clear (capped, carry-chain hygiene)
{ temp_rounds < 0:
    ~ temp_rounds = 0
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b6_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 1 and eff_delta != 0:
    {""}**R{round}: temp CS {eff_delta}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb) + eff_delta} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eff_delta != 0:
    {""}**Temp CS {eff_delta} (round {round}/{temp_rounds}).**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book04 P1: single-round combat (exposed CRT, no loop) ----------
// Exactly one CRT round, no Press-on/auto choices. Raw round losses land in
// oneround_eloss/oneround_lloss (K=999) for caller 3-way routing; the knot
// still applies both losses (K handling) and reports win/dead only.
VAR oneround_eloss = 0
VAR oneround_lloss = 0

=== combat_rnt_trap(name, ecs, eend, allow_evade, evade_rounds, immune_mb, trap_rnt) ===
// Book06 P1: B5 port + B6 deltas (rnt-trap Jakan-0; Psi-surge cost, Nexus cold, evade-max, Shield/Sword gates).
// Book05 P1: dead-entry guard (combat_rnt_trap, parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b6_effective_cs(immune_mb) - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book02 P2: undead double (caller sets double_eloss=1; K/0 unaffected)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ rnt == trap_rnt: // P8: trap wins even if TARGET-dead (trapped>dead>win per 26 immediately; B5 dead>trapped differs)
    {""}**Trapped! (RNT {rnt})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "trapped"
    ->->
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
// Book06 P1: B5 port + B6 deltas (win_branch capped3; Psi-surge cost, Nexus cold, evade-max, Shield/Sword gates).
// P10: dead-entry guard + stale-clears (parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b6_win_rounds = 0
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b6_effective_cs(immune_mb) - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b6_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b6_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// Same as combat_win_branch() + R1 eloss=0 (incl K). Used sect4 (parry).

// ---------- Book06 P3: threshold + win_branch_evade ----------
=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, threshold) ===
// P3: early-stop win when foe_end <= threshold (78 Roark 11, 344 Dakomyd 25). Else combat() identical.
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
{ threshold < 0:
    ~ threshold = 0
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b6_effective_cs(immune_mb) - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

=== combat_win_branch_evade(name, ecs, eend, immune_mb, max_rounds, allow_evade, evade_rounds) ===
// P3: win_branch (records b6_win_rounds, fights to win) + mid-combat evade (92 pirate: evade at any time ->286, win<=3->77 slow->215).
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b6_win_rounds = 0
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp cold_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b6_effective_cs(immune_mb) - ecs
~ psi_now = b6_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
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
~ cold_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b6_cold_drain > 0 and lw_dead == 0 and b6_has_disc(Nexus) == 0:
    ~ cold_loss = b6_cold_drain
    ~ lw_end = lw_end - cold_loss
    ~ check_death()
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b6_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and cold_loss > 0:
    {""}**Cold -{cold_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b6_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b6_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b6_evade_max == 0 or round <= b6_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b6_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b6_psi_immune = 0
    ~ b6_no_shield = 0
    ~ b6_no_sword = 0
    ~ b6_bow_combat = 0
    ~ b6_cold_drain = 0
    ~ b6_evade_max = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

=== function pack_used() ===
// P2: toolkit pack + meals + B6 Backpack VAR slots (Tekaro/Sommerlund/Luyen maps + Taunor + Alether + Wine + Mirror + Rendalim).
~ return LIST_COUNT(pack) + meals + b6_has_map_tekaro + b6_has_map_sommerlund + b6_has_map_luyen + b6_has_taunor + b6_alether + b6_has_wine + b6_has_mirror + b6_rendalim_n

=== function add_pack(item) ===
// P0 single-slot (multi-slot reject arrives with ports). Toolkit calls this (VordakGem).
{ has_backpack == 0:
    ~ return 0
}
{ pack ? item:
    ~ return 0
}
{ pack_used() >= 8:
    ~ return 0
}
~ pack += item
~ return 1

// ---------- Book06 P4: character creation (New pick-3 + WM 3-pick + kit 5/12 + Veteran carryover) ----------
// B5 pattern, rules-only. Engine untouched. Rank Kai Master Superior (3 Magnakai). Kai-10 mastered inert (disciplines stays empty).
// New: RNT CS/END/gold + pick 3/10 + WM 3/9 (Bow gates RNT) + kit 5/12 (Sword covers Short, Bow counts, Quiver 6 Special, Waistcoat +2END, Rations 4) + circles max + Map/Backpack free.
// Veteran: CS/END steppers + carried Gold + RNT+10 pouch cap50 safekept + discard Kai + pick 3 fresh + WM 3-pick + weapons 2 total + Bow/Quiver + Shield/Sword/Firesphere/Waistcoat/Crystals + Backpack/Meals + circles max + Map.
// Backpack/Meals ruling: New Backpack free, Meals via Rations; Veteran Backpack Yes/No (No clears pack/meals/B6 pack VARs), Meals stepper pack-aware. Hunt skip via b6_require_meal (P3), not toolkit.
// Sommerswerd: Special-not-Weapon (+8 toolkit, undead-double 270, 295 gated P5 (Sword->321 else attack/flee), 212 can give). Crystals (Crystal/GlowingCrystal): 212 2-Specials only.
// Small Silver Key/Whistle/Varetta/Cess/Ring/Brooch/Lorestone are B6 adventure finds (reset 0, not Veteran carryover).
=== new_character ===
-> choose_path ->
->->

// Book06 P4: choose_path (New vs Veteran Books1-5).
=== choose_path ===
{""}**New hero or Veteran hero from Books 1-5?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Book06 P4: veteran_character (manual carryover; 3 Magnakai fresh, WM 3-pick, steppers, toggles).
// Ranges: CS 10-19, END base 20-29, Gold carried 0-50 + RNT+10 pouch cap50 safekeeping. Kai discarded (disciplines=(), mastered inert). Rank Kai Master Superior.
// Weapons up to 2 + Bow/Quiver separate (P5 Bow counts to 2 via total, Quiver Special slung). Specials: Helmet/Chainmail/Shield/Sword/Firesphere/Waistcoat/Crystal/GlowingCrystal.
=== veteran_character ===
~ disciplines = ()
~ magnakai = ()
~ b6_wm = ()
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
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ oneround_eloss = 0
~ oneround_lloss = 0
~ ws_weapon = Sword
~ lw_cs = 10
~ lw_end_max = 20
~ lw_end = 20
~ gold = 10
~ creation_bonus = -1
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ undo6 = ()
~ undo7 = ()
~ b6_undo1 = ()
~ b6_undo2 = ()
~ b6_undo3 = ()
~ b6_wm_undo1 = ()
~ b6_wm_undo2 = ()
~ b6_wm_undo3 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b6_has_bow = 0
~ b6_arrows = 0
~ b6_has_quiver = 0
~ b6_has_silverbow = 0
~ b6_has_jakan = 0
~ b6_jakan_broken = 0
~ b6_no_shield = 0
~ b6_no_sword = 0
~ b6_bow_combat = 0
~ b6_psi_immune = 0
~ b6_cold_drain = 0
~ b6_evade_max = 0
~ b6_win_rounds = 0
~ b6_saved_end = 0
~ b6_saved_max = 0
~ b6_wager = 0
~ b6_has_cess = 0
~ b6_has_small_key = 0
~ b6_has_whistle = 0
~ b6_has_varetta_map = 0
~ b6_has_map_tekaro = 0
~ b6_has_map_sommerlund = 0
~ b6_has_map_luyen = 0
~ b6_has_rubyring = 0
~ b6_has_silverbrooch = 0
~ b6_has_bronin = 0
~ b6_has_taunor = 0
~ b6_alether = 0
~ b6_alether_active = 0
~ b6_borrowed_bow = 0
~ b6_tourney_mod = 0
~ b6_212_silver = 0
~ b6_has_lorestone = 0
~ b6_has_wine = 0
~ b6_has_mirror = 0
~ b6_rendalim_n = 0
~ b6_circle_applied = 0
~ b6_safekept = 0
~ b6_vet_carried = 0
~ b6_vet_pouch = -1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (10-19, Shield auto +2 excluded).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set base ENDURANCE {lw_end_max} (20-29, gear/circles auto-add).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold {gold} (0-50, before +RNT+10 pouch).**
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
+ [Keep Gold] **Keep Gold** ->
    ~ b6_vet_carried = gold
    -> vet_gold_pouch
+ [Back] **Back** -> vet_end
- (vet_gold_pouch)
// P11: sticky pouch (roll once, Back reuses).
{ b6_vet_pouch == -1:
    ~ b6_vet_pouch = roll_rnt() + 10
}
~ temp pouch = b6_vet_pouch
~ temp total = gold + pouch
~ b6_safekept = 0
{ total > 50:
    ~ b6_safekept = total - 50
    ~ gold = 50
- else:
    ~ gold = total
}
{""}**Pouch RNT+10 = {pouch}. Carried {b6_vet_carried} + pouch = {total}, Pouch {gold}, Safekept {b6_safekept} (max 50, excess at Monastery).**
+ [Keep pouch] **Keep pouch** -> vet_disc
+ [Back to carried] **Back to carried** ->
    ~ gold = b6_vet_carried
    ~ b6_safekept = 0
    -> vet_gold
- (vet_disc)
{ LIST_COUNT(magnakai) >= 3:
    -> vet_disc_review
}
~ b6_revert_circle_end()
{""}**Veteran: choose 3 Magnakai (fresh, Kai discarded). ({3 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b6_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b6_learn(Weaponmastery) -> vet_disc
+ { page == 0 and not b6_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b6_learn(AnimalControl) -> vet_disc
+ { page == 0 and not b6_has_disc(Curing) } [Curing] **Curing** -> b6_learn(Curing) -> vet_disc
+ { page == 0 and not b6_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b6_learn(Invisibility) -> vet_disc
+ { page == 0 and not b6_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b6_learn(Huntmastery) -> vet_disc
+ { page == 1 and not b6_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b6_learn(Pathsmanship) -> vet_disc
+ { page == 1 and not b6_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b6_learn(PsiSurge) -> vet_disc
+ { page == 1 and not b6_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b6_learn(PsiScreen) -> vet_disc
+ { page == 1 and not b6_has_disc(Nexus) } [Nexus] **Nexus** -> b6_learn(Nexus) -> vet_disc
+ { page == 1 and not b6_has_disc(Divination) } [Divination] **Divination** -> b6_learn(Divination) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b6_can_undo(page) == 1 } [Undo last] **Undo last** -> b6_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b6_vet_carried
    ~ b6_safekept = 0
    -> vet_gold
- (vet_disc_review)
{""}**Picked 3: {magnakai}. Kai discarded.**
+ [Keep 3] **Keep 3** -> vet_wm_check
+ [Undo last] **Undo last** -> b6_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b6_vet_carried
    ~ b6_safekept = 0
    -> vet_gold
- (vet_wm_check)
{ b6_has_disc(Weaponmastery):
    -> vet_wm_pick
- else:
    -> vet_weapons
}
- (vet_wm_pick)
{ LIST_COUNT(b6_wm) >= 3:
    -> vet_wm_review
}
{""}**Veteran Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b6_wm)} left.) Picked: {b6_wm}.**
+ { wm_page == 0 and not (b6_wm ? WMAxe) } [Axe] **Axe** -> b6_wm_learn(WMAxe) -> vet_wm_pick
+ { wm_page == 0 and not (b6_wm ? WMSword) } [Sword (covers Short Sword)] **Sword (covers Short Sword)** -> b6_wm_learn(WMSword) -> vet_wm_pick
+ { wm_page == 0 and not (b6_wm ? WMDagger) } [Dagger] **Dagger** -> b6_wm_learn(WMDagger) -> vet_wm_pick
+ { wm_page == 0 and not (b6_wm ? WMMace) } [Mace] **Mace** -> b6_wm_learn(WMMace) -> vet_wm_pick
+ { wm_page == 0 and not (b6_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b6_wm_learn(WMQuarterstaff) -> vet_wm_pick
+ { wm_page == 1 and not (b6_wm ? WMSpear) } [Spear] **Spear** -> b6_wm_learn(WMSpear) -> vet_wm_pick
+ { wm_page == 1 and not (b6_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b6_wm_learn(WMWarhammer) -> vet_wm_pick
+ { wm_page == 1 and not (b6_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b6_wm_learn(WMBroadsword) -> vet_wm_pick
+ { wm_page == 1 and not (b6_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b6_wm_learn(WMBow) -> vet_wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_wm_pick
+ { b6_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b6_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_wm_review)
{""}**Weaponmastery 3: {b6_wm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b6_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons (Bow counts). ({weapons} Bow {b6_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b6_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b6_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b6_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b6_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b6_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b6_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b6_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b6_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
// P10: BoneSword carry (B3 Bone Sword, WMSword-mapped, 98 sells/swaps; page1 5+3=8 visible, loop-safe).
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b6_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
    ~ add_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 0 } [More weapons...] **More weapons...** ->
    ~ w_page = 1
    -> vet_weapons
+ { w_page == 1 } [First weapons...] **First weapons...** ->
    ~ w_page = 0
    -> vet_weapons
+ [Done] **Done** -> vet_weapons_done
+ [Back] **Back** -> vet_disc_review
- (vet_weapons_done)
// P11: warn moved to vet_quiver (after Bow, was premature for future Bow-only).
-> vet_bow
- (vet_bow)
{""}**Veteran: carry Bow? (counts to 2, needs Quiver+Arrow to use).**
// P11: Yes allowed when already hold Bow (Back-loop wipe).
+ { b6_has_bow == 1 or b6_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b6_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b6_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
// P11: no-weapons warn here (total incl Bow).
{ b6_weapons_total() == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b6_has_quiver = 1
    ~ b6_arrows = 6
    -> vet_special_helmet
+ [No Quiver] **No Quiver** ->
    ~ b6_has_quiver = 0
    ~ b6_arrows = 0
    -> vet_special_helmet
+ [Back] **Back** -> vet_bow
- (vet_special_helmet)
{""}**Veteran: carry Helmet? (auto +2 END)**
+ [Yes Helmet] **Yes Helmet** ->
    { special ? Helmet == 0:
        ~ special += Helmet
        ~ lw_end_max = lw_end_max + 2
        ~ lw_end = lw_end + 2
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_special_chain
+ [No Helmet] **No Helmet** ->
    { special ? Helmet:
        ~ special -= Helmet
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_chain
+ [Back] **Back** -> vet_quiver
- (vet_special_chain)
{""}**Veteran: carry Chainmail? (auto +4 END)**
+ [Yes Chainmail] **Yes Chainmail** ->
    { special ? Chainmail == 0:
        ~ special += Chainmail
        ~ lw_end_max = lw_end_max + 4
        ~ lw_end = lw_end + 4
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_special_shield
+ [No Chainmail] **No Chainmail** ->
    { special ? Chainmail:
        ~ special -= Chainmail
        ~ lw_end_max = lw_end_max - 4
        ~ lw_end = lw_end - 4
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_shield
+ [Back] **Back** -> vet_special_helmet
- (vet_special_shield)
{""}**Veteran: carry Shield? (Book2 Armoury +2 CS, 142 gate)**
+ [Yes Shield] **Yes Shield** ->
    ~ special += Shield
    -> vet_special_sword
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_special_sword
+ [Back] **Back** -> vet_special_chain
- (vet_special_sword)
{""}**Veteran: carry Sommerswerd? (+8 CS, Special-not-Weapon, 270 double, 295/321)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_special_fire
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_special_fire
+ [Back] **Back** -> vet_special_shield
- (vet_special_fire)
{""}**Veteran: carry Firesphere? (339 light)**
+ [Yes Firesphere] **Yes Firesphere** ->
    ~ special += Firesphere
    -> vet_special_waistcoat
+ [No Firesphere] **No Firesphere** ->
    ~ special -= Firesphere
    -> vet_special_waistcoat
+ [Back] **Back** -> vet_special_sword
- (vet_special_waistcoat)
{""}**Veteran: carry Waistcoat? (auto +2 END, 212)**
+ [Yes Waistcoat] **Yes Waistcoat** ->
    { special ? Waistcoat == 0:
        ~ special += Waistcoat
        ~ lw_end_max = lw_end_max + 2
        ~ lw_end = lw_end + 2
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_special_crystal
+ [No Waistcoat] **No Waistcoat** ->
    { special ? Waistcoat:
        ~ special -= Waistcoat
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_crystal
+ [Back] **Back** -> vet_special_fire
- (vet_special_crystal)
{""}**Veteran: carry Crystal? (212 horse 2-Specials)**
+ [Yes Crystal] **Yes Crystal** ->
    ~ special += Crystal
    -> vet_special_glow
+ [No Crystal] **No Crystal** ->
    ~ special -= Crystal
    -> vet_special_glow
+ [Back] **Back** -> vet_special_waistcoat
- (vet_special_glow)
{""}**Veteran: carry Glowing Crystal? (212 horse)**
+ [Yes Glowing Crystal] **Yes Glowing Crystal** ->
    ~ special += GlowingCrystal
    -> vet_pack
+ [No Glowing Crystal] **No Glowing Crystal** ->
    ~ special -= GlowingCrystal
    -> vet_pack
+ [Back] **Back** -> vet_special_crystal
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_meals
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b6_has_map_tekaro = 0
    ~ b6_has_map_sommerlund = 0
    ~ b6_has_map_luyen = 0
    ~ b6_has_taunor = 0
    ~ b6_alether = 0
    ~ b6_rendalim_n = 0
    ~ b6_has_wine = 0
    ~ b6_has_mirror = 0
    -> vet_meals
+ [Back] **Back** -> vet_special_glow
- (vet_meals)
{ has_backpack == 0:
    -> vet_meals_nopack
}
{ pack_used() > 8:
    ~ meals = meals - (pack_used() - 8)
}
{ meals < 0:
    ~ meals = 0
}
~ temp pack_now_vet = pack_used()
~ temp max_meals_vet = 8 - (pack_now_vet - meals)
{""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/8).**
+ [Meals -5] **Meals -5** ->
    ~ meals = meals - 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Meals -1] **Meals -1** ->
    ~ meals = meals - 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Meals +1] **Meals +1** ->
    ~ meals = meals + 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Meals +5] **Meals +5** ->
    ~ meals = meals + 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Keep Meals] **Keep Meals** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_meals_nopack)
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_review)
~ b6_revert_circle_end()
~ b6_apply_circle_end()
{""}**Veteran hero ready. Magnakai: {magnakai}. WM {b6_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} (Safekept {b6_safekept}). Weapons {weapons}. Bow {b6_has_bow}. Arrows {b6_arrows}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Rank Kai Master Superior. Kai discarded.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ special -= Seal
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b6_has_bow}, Arrows {b6_arrows}.**
{""}**Magnakai: {magnakai}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
// Book06 P4: full reset for restart/re-entry.
~ disciplines = ()
~ magnakai = ()
~ b6_wm = ()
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
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ oneround_eloss = 0
~ oneround_lloss = 0
~ ws_weapon = Sword
~ lw_cs = roll_rnt() + 10
~ lw_end_max = roll_rnt() + 20
~ lw_end = lw_end_max
~ gold = roll_rnt() + 10
~ creation_bonus = -1
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ undo6 = ()
~ undo7 = ()
~ b6_undo1 = ()
~ b6_undo2 = ()
~ b6_undo3 = ()
~ b6_wm_undo1 = ()
~ b6_wm_undo2 = ()
~ b6_wm_undo3 = ()
~ veteran_mode = 0
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b6_has_bow = 0
~ b6_arrows = 0
~ b6_has_quiver = 0
~ b6_has_silverbow = 0
~ b6_has_jakan = 0
~ b6_jakan_broken = 0
~ b6_no_shield = 0
~ b6_no_sword = 0
~ b6_bow_combat = 0
~ b6_psi_immune = 0
~ b6_cold_drain = 0
~ b6_evade_max = 0
~ b6_win_rounds = 0
~ b6_saved_end = 0
~ b6_saved_max = 0
~ b6_wager = 0
~ b6_has_cess = 0
~ b6_has_small_key = 0
~ b6_has_whistle = 0
~ b6_has_varetta_map = 0
~ b6_has_map_tekaro = 0
~ b6_has_map_sommerlund = 0
~ b6_has_map_luyen = 0
~ b6_has_rubyring = 0
~ b6_has_silverbrooch = 0
~ b6_has_bronin = 0
~ b6_has_taunor = 0
~ b6_alether = 0
~ b6_alether_active = 0
~ b6_borrowed_bow = 0
~ b6_tourney_mod = 0
~ b6_212_silver = 0
~ b6_has_lorestone = 0
~ b6_has_wine = 0
~ b6_has_mirror = 0
~ b6_rendalim_n = 0
~ b6_circle_applied = 0
~ b6_safekept = 0
~ b6_vet_carried = 0
~ b6_vet_pouch = -1
~ temp page = 0
~ temp wm_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns. You are Kai Master Superior (pick 3 Magnakai).**
+ [Back to path] **Back to path** -> choose_path
+ [Keep stats] **Keep stats** -> pick
+ [Reroll stats] **Reroll stats** ->
    ~ lw_cs = roll_rnt() + 10
    ~ lw_end_max = roll_rnt() + 20
    ~ lw_end = lw_end_max
    ~ gold = roll_rnt() + 10
    ~ creation_bonus = -1
    -> stats_stage
- (pick)
{ LIST_COUNT(magnakai) >= 3:
    -> review
}
{""}**Choose 3 Magnakai Disciplines. ({3 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b6_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b6_learn(Weaponmastery) -> pick
+ { page == 0 and not b6_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b6_learn(AnimalControl) -> pick
+ { page == 0 and not b6_has_disc(Curing) } [Curing] **Curing** -> b6_learn(Curing) -> pick
+ { page == 0 and not b6_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b6_learn(Invisibility) -> pick
+ { page == 0 and not b6_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b6_learn(Huntmastery) -> pick
+ { page == 1 and not b6_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b6_learn(Pathsmanship) -> pick
+ { page == 1 and not b6_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b6_learn(PsiSurge) -> pick
+ { page == 1 and not b6_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b6_learn(PsiScreen) -> pick
+ { page == 1 and not b6_has_disc(Nexus) } [Nexus] **Nexus** -> b6_learn(Nexus) -> pick
+ { page == 1 and not b6_has_disc(Divination) } [Divination] **Divination** -> b6_learn(Divination) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b6_can_undo(page) == 1 } [Undo last] **Undo last** -> b6_undo_last_pick -> pick
- (review)
{""}**Picked 3: {magnakai}.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b6_undo_last_pick -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b6_has_disc(Weaponmastery):
    -> wm_pick
- else:
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b6_wm) >= 3:
    -> wm_review
}
{""}**Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b6_wm)} left.) Picked: {b6_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b6_wm ? WMAxe) } [Axe] **Axe** -> b6_wm_learn(WMAxe) -> wm_pick
+ { wm_page == 0 and not (b6_wm ? WMSword) } [Sword (covers Short Sword)] **Sword (covers Short Sword)** -> b6_wm_learn(WMSword) -> wm_pick
+ { wm_page == 0 and not (b6_wm ? WMDagger) } [Dagger] **Dagger** -> b6_wm_learn(WMDagger) -> wm_pick
+ { wm_page == 0 and not (b6_wm ? WMMace) } [Mace] **Mace** -> b6_wm_learn(WMMace) -> wm_pick
+ { wm_page == 0 and not (b6_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b6_wm_learn(WMQuarterstaff) -> wm_pick
+ { wm_page == 1 and not (b6_wm ? WMSpear) } [Spear] **Spear** -> b6_wm_learn(WMSpear) -> wm_pick
+ { wm_page == 1 and not (b6_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b6_wm_learn(WMWarhammer) -> wm_pick
+ { wm_page == 1 and not (b6_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b6_wm_learn(WMBroadsword) -> wm_pick
+ { wm_page == 1 and not (b6_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b6_wm_learn(WMBow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b6_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b6_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Weaponmastery 3: {b6_wm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b6_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
{ special ? Waistcoat:
    ~ special -= Waistcoat
    ~ lw_end_max = lw_end_max - 2
    ~ lw_end = lw_end - 2
    { lw_end < 1:
        ~ lw_end = 1
    }
}
~ b6_revert_circle_end()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ special -= Pendant
~ special -= Seal
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b6_has_bow = 0
~ b6_arrows = 0
~ b6_has_quiver = 0
~ b6_has_silverbow = 0
~ b6_has_jakan = 0
~ b6_jakan_broken = 0
~ b6_borrowed_bow = 0
~ b6_tourney_mod = 0
~ b6_has_bronin = 0
~ b6_has_taunor = 0
~ b6_alether = 0
~ b6_alether_active = 0
~ b6_has_map_tekaro = 0
~ b6_has_map_sommerlund = 0
~ b6_has_map_luyen = 0
~ b6_has_wine = 0
~ b6_has_mirror = 0
~ b6_rendalim_n = 0
~ b6_has_cess = 0
~ b6_has_small_key = 0
~ b6_has_whistle = 0
~ b6_has_varetta_map = 0
~ b6_has_rubyring = 0
~ b6_has_silverbrooch = 0
~ b6_has_lorestone = 0
~ b6_wager = 0
~ b6_212_silver = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
{""}**Outfitting: take up to 5 ({5 - kit_picks} left). Weapons {weapons}. Bow {b6_has_bow}. Arrows {b6_arrows}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) and b6_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b6_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Axe) and b6_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Warhammer) and b6_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b6_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b6_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b6_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b6_has_quiver = 1
    ~ b6_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (special ? Waistcoat) } [Waistcoat (+2 END)] **Waistcoat (+2 END)** ->
    ~ b6_add_waistcoat()
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur_potion == 0 and pack_used() + 1 <= 8 } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur_potion(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and meals == 0 and pack_used() + 4 <= 8 } [4 Special Rations] **4 Special Rations** ->
    ~ add_meals(4)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and pack ? Rope == 0 and pack_used() + 1 <= 8 } [Rope] **Rope** ->
    ~ add_pack(Rope)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and pack ? Tinderbox == 0 and pack_used() + 1 <= 8 } [Tinderbox] **Tinderbox** ->
    ~ add_pack(Tinderbox)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and not (weapons ? Quarterstaff) and b6_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 } [More gear...] **More gear...** ->
    ~ kit_page = 1
    -> armoury_pick
+ { kit_page == 0 } [Done] **Done** -> armoury_done
+ { kit_page == 0 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 1 } [More gear...] **More gear...** ->
    ~ kit_page = 2
    -> armoury_pick
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Done] **Done** -> armoury_done
+ { kit_page == 1 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 2 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 2 } [Done] **Done** -> armoury_done
+ { kit_page == 2 } [Back to disciplines] **Back to disciplines** -> review
- (armoury_done)
{ LIST_COUNT(weapons) == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{ b6_has_bow == 1 and b6_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - buy Arrows at 98 or find Quiver.**
}
~ b6_revert_circle_end()
~ b6_apply_circle_end()
{""}**Outfitting done. You keep a Backpack and a Map of the Stornlands. Rank Kai Master Superior.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b6_has_bow}, Arrows {b6_arrows}.**
{""}**Magnakai: {magnakai}. WM {b6_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 5} [Back to outfitting] **Back to outfitting** -> armoury_pick
// P11: Restart allowed when picks>0 (was >=5 only, no undo for early misclick).
+ {kit_picks > 0} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
