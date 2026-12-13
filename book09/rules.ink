// rules.ink - Book 09 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P1: real combat (B08-pattern: combat/capped/surprise/temp/win_branch) + b9_effective_cs (Weaponmastery+3/Psi/circles/Shield gates) + Bow RNT helper + Fire/Solaris hooks + venom/unarmed/timed. P0 pack/wizard kept.
// P2: gates/bulk (Lune + backpack/special takes + combo/riddle flags + stash + offers + light/rank helpers).
// P4: meal/heal (Curing tick + Hunt/plain require_meal + Laumspur +4 post-combat win-only) + New/Veteran wizards (New 3/Superior + WM 3 + kit 5/10, Veteran 6/Principalin + WM 6 + carry + circles max, paged <=8).
// P16 R1: generic Special helpers (count/remove 32 canonical) + restore OR-merge + MagicSpear unarmed -4.
// P17 R2: restore OR-merge all VARs + additive counts + wager stash (204/50/302) + Torch guard helper note.
// P18 R3: stolen stash (201/273->155) + Tutelary WM gate.
// P19 R4: Laumspur stash/remove/restore + combat_temp display + entry-dead clears.

// P0: Magnakai disciplines (Kai-10 mastered, engine Disciplines untouched).
LIST Magnakai = Weaponmastery, AnimalControl, Curing, Invisibility, Huntmastery, Pathsmanship, PsiSurge, PsiScreen, Nexus, Divination
VAR magnakai = ()

// P1: Weaponmastery mastered list (P4 wizards populate; strict checks).
LIST B9WM = WMAxe, WMSword, WMDagger, WMMace, WMQuarterstaff, WMSpear, WMWarhammer, WMBroadsword, WMBow
VAR b9_wm = ()

// P4: wizard undo stacks (6-deep: New 3 + Veteran 6) + Veteran pouch state.
VAR b9_undo1 = ()
VAR b9_undo2 = ()
VAR b9_undo3 = ()
VAR b9_undo4 = ()
VAR b9_undo5 = ()
VAR b9_undo6 = ()
VAR b9_wm_undo1 = ()
VAR b9_wm_undo2 = ()
VAR b9_wm_undo3 = ()
VAR b9_wm_undo4 = ()
VAR b9_wm_undo5 = ()
VAR b9_wm_undo6 = ()
VAR b9_safekept = 0
VAR b9_vet_carried = 0
VAR b9_vet_pouch = -1

// P1: state (Bow/ammo + combat flags + timed + steal + circles).
VAR b9_has_bow = 0
VAR b9_arrows = 0
VAR b9_psi_immune = 0
VAR b9_no_shield = 0
VAR b9_no_sword = 0
VAR b9_force_unarmed = 0
VAR b9_venom_mult = 0
VAR b9_win_rounds = 0
VAR b9_unarmed_rounds = 0
VAR b9_no_shield_rounds = 0
VAR b9_circle_applied = 0
VAR b9_stolen_roll = -1

// P2: economy + takes + flags (backpack-counted vs Special pocket split).
VAR b9_lune = 0
VAR b9_has_lantern = 0
VAR b9_has_blanket = 0
VAR b9_has_comb = 0
VAR b9_has_mirror = 0
VAR b9_has_whistle = 0
VAR b9_has_candlestick = 0
VAR b9_has_goblet = 0
VAR b9_has_jacket = 0
VAR b9_has_decanter = 0
VAR b9_has_bowl = 0
VAR b9_has_golddust = 0
VAR b9_has_altarcloth = 0
VAR b9_has_scroll_honour = 0
VAR b9_has_anklets = 0
VAR b9_has_bluepills = 0
VAR b9_sabito_doses = 0
VAR b9_has_boza = 0
VAR b9_has_quiver = 0
VAR b9_has_invitation = 0
VAR b9_has_receipt = 0
VAR b9_has_psychic_ring = 0
VAR b9_fireseeds = 0
VAR b9_has_vashna = 0
VAR b9_has_lorestone = 0
VAR b9_knows_top = 0
VAR b9_knows_bottom = 0
VAR b9_seen_token = 0
VAR b9_stripped = 0
VAR b9_stashed_bow = 0
VAR b9_stashed_arrows = 0
VAR b9_stashed_quiver = 0
VAR b9_stashed_lantern = 0
VAR b9_stashed_blanket = 0
VAR b9_stashed_comb = 0
VAR b9_stashed_mirror = 0
VAR b9_stashed_whistle = 0
VAR b9_stashed_candlestick = 0
VAR b9_stashed_goblet = 0
VAR b9_stashed_jacket = 0
VAR b9_stashed_decanter = 0
VAR b9_stashed_bowl = 0
VAR b9_stashed_golddust = 0
VAR b9_stashed_altarcloth = 0
VAR b9_stashed_scroll_honour = 0
VAR b9_stashed_anklets = 0
VAR b9_stashed_bluepills = 0
VAR b9_stashed_sabito = 0
VAR b9_stashed_boza = 0
VAR b9_stashed_invitation = 0
VAR b9_stashed_receipt = 0
VAR b9_stashed_ring = 0
VAR b9_stashed_fireseeds = 0
VAR b9_stashed_vashna = 0
VAR b9_stashed_lorestone = 0
VAR b9_stashed_weapons = ()
VAR b9_stashed_pack = ()
VAR b9_stashed_special = ()
// P17: wager stash (204 forfeit -> 50 win-back, 302 lose). Separate from prison stash.
VAR b9_wager_special = ()
VAR b9_wager_pack = ()
VAR b9_wager_meals = 0
VAR b9_wager_invitation = 0
VAR b9_wager_receipt = 0
VAR b9_wager_ring = 0
VAR b9_wager_fireseeds = 0
VAR b9_wager_vashna = 0
VAR b9_wager_lantern = 0
VAR b9_wager_blanket = 0
VAR b9_wager_comb = 0
VAR b9_wager_mirror = 0
VAR b9_wager_whistle = 0
VAR b9_wager_candlestick = 0
VAR b9_wager_goblet = 0
VAR b9_wager_jacket = 0
VAR b9_wager_decanter = 0
VAR b9_wager_bowl = 0
VAR b9_wager_golddust = 0
VAR b9_wager_altarcloth = 0
VAR b9_wager_scroll_honour = 0
VAR b9_wager_anklets = 0
VAR b9_wager_bluepills = 0
VAR b9_wager_sabito = 0
VAR b9_wager_boza = 0
VAR b9_wager_laumspur = 0
// P18: stolen stash (201/273 steal -> 155 win-back). Separate from prison/wager stash.
VAR b9_stolen_special = ()
VAR b9_stolen_pack = ()
VAR b9_stolen_meals = 0
VAR b9_stolen_invitation = 0
VAR b9_stolen_receipt = 0
VAR b9_stolen_ring = 0
VAR b9_stolen_fireseeds = 0
VAR b9_stolen_vashna = 0
VAR b9_stolen_lantern = 0
VAR b9_stolen_blanket = 0
VAR b9_stolen_comb = 0
VAR b9_stolen_mirror = 0
VAR b9_stolen_whistle = 0
VAR b9_stolen_candlestick = 0
VAR b9_stolen_goblet = 0
VAR b9_stolen_jacket = 0
VAR b9_stolen_decanter = 0
VAR b9_stolen_bowl = 0
VAR b9_stolen_golddust = 0
VAR b9_stolen_altarcloth = 0
VAR b9_stolen_scroll_honour = 0
VAR b9_stolen_anklets = 0
VAR b9_stolen_bluepills = 0
VAR b9_stolen_sabito = 0
VAR b9_stolen_boza = 0
VAR b9_stolen_laumspur = 0
// tunnel-sweep: win_branch save/restore promoted temp->VAR (temp read in an
// assignment after tunnel return + conditionals crashes inkcpp_cl
// 'Could not find variable'; sects82/104/244 restore lw_cs from these)
VAR b9_saved82 = 0
VAR b9_saved104 = 0
VAR b9_saved244 = 0

=== function b9_has_disc(d) ===
~ return magnakai ? d

// P2: multi-slot pack (toolkit LIST + meals + b9 backpack VARs; Quiver/Special pocket excluded).
=== function pack_used() ===
~ temp n = LIST_COUNT(pack) + meals
{ b9_has_lantern == 1:
    ~ n = n + 1
}
{ b9_has_blanket == 1:
    ~ n = n + 1
}
{ b9_has_comb == 1:
    ~ n = n + 1
}
{ b9_has_mirror == 1:
    ~ n = n + 1
}
{ b9_has_whistle == 1:
    ~ n = n + 1
}
{ b9_has_candlestick == 1:
    ~ n = n + 1
}
{ b9_has_goblet == 1:
    ~ n = n + 1
}
{ b9_has_jacket == 1:
    ~ n = n + 1
}
{ b9_has_decanter == 1:
    ~ n = n + 1
}
{ b9_has_bowl == 1:
    ~ n = n + 1
}
{ b9_has_golddust == 1:
    ~ n = n + 1
}
{ b9_has_altarcloth == 1:
    ~ n = n + 1
}
{ b9_has_scroll_honour == 1:
    ~ n = n + 1
}
{ b9_has_anklets == 1:
    ~ n = n + 1
}
{ b9_has_bluepills == 1:
    ~ n = n + 1
}
{ b9_sabito_doses > 0:
    ~ n = n + 1
}
{ b9_has_boza == 1:
    ~ n = n + 1
}
~ return n

=== function add_pack(item) ===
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

// ---------- P1: Lore-circles (Fire +1/+2, Light +0/+3, Solaris +1/+3, Spirit +3/+3) ----------
=== function b9_circle_cs() ===
~ temp n = 0
{ b9_has_disc(Weaponmastery) and b9_has_disc(Huntmastery):
    ~ n = n + 1
}
{ b9_has_disc(Invisibility) and b9_has_disc(Huntmastery) and b9_has_disc(Pathsmanship):
    ~ n = n + 1
}
{ b9_has_disc(PsiSurge) and b9_has_disc(PsiScreen) and b9_has_disc(Nexus) and b9_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b9_circle_end() ===
~ temp n = 0
{ b9_has_disc(Weaponmastery) and b9_has_disc(Huntmastery):
    ~ n = n + 2
}
{ b9_has_disc(AnimalControl) and b9_has_disc(Curing):
    ~ n = n + 3
}
{ b9_has_disc(Invisibility) and b9_has_disc(Huntmastery) and b9_has_disc(Pathsmanship):
    ~ n = n + 3
}
{ b9_has_disc(PsiSurge) and b9_has_disc(PsiScreen) and b9_has_disc(Nexus) and b9_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b9_apply_circle_end() ===
{ b9_circle_applied != 0:
    ~ return 0
}
~ temp b = b9_circle_end()
{ b > 0:
    ~ lw_end_max = lw_end_max + b
    ~ lw_end = lw_end + b
    ~ b9_circle_applied = b
}
~ return b

=== function b9_revert_circle_end() ===
{ b9_circle_applied == 0:
    ~ return 0
}
~ lw_end_max = lw_end_max - b9_circle_applied
~ lw_end = lw_end - b9_circle_applied
{ lw_end < 1:
    ~ lw_end = 1
}
~ b9_circle_applied = 0
~ return 1

=== function b9_has_fire() ===
{ b9_has_disc(Weaponmastery) and b9_has_disc(Huntmastery):
    ~ return 1
}
~ return 0

=== function b9_has_solaris() ===
{ b9_has_disc(Invisibility) and b9_has_disc(Huntmastery) and b9_has_disc(Pathsmanship):
    ~ return 1
}
~ return 0

=== function b9_has_spirit() ===
{ b9_has_disc(PsiSurge) and b9_has_disc(PsiScreen) and b9_has_disc(Nexus) and b9_has_disc(Divination):
    ~ return 1
}
~ return 0

=== function b9_is_primate() ===
{ LIST_COUNT(magnakai) >= 4:
    ~ return 1
}
~ return 0

=== function b9_is_tutelary() ===
{ LIST_COUNT(magnakai) >= 5:
    ~ return 1
}
~ return 0

=== function b9_is_principalin() ===
{ LIST_COUNT(magnakai) >= 6:
    ~ return 1
}
~ return 0

// ---------- P2: weapons/light/stash helpers ----------
=== function b9_weapons_total() ===
~ return LIST_COUNT(weapons) + b9_has_bow

=== function b9_remove_one_weapon() ===
{ LIST_COUNT(weapons) == 0 and b9_has_bow == 0:
    ~ return 0
}
{ weapons ? Axe and not (b9_has_disc(Weaponmastery) and b9_wm ? WMAxe):
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger and not (b9_has_disc(Weaponmastery) and b9_wm ? WMDagger):
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace and not (b9_has_disc(Weaponmastery) and b9_wm ? WMMace):
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff and not (b9_has_disc(Weaponmastery) and b9_wm ? WMQuarterstaff):
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear and not (b9_has_disc(Weaponmastery) and b9_wm ? WMSpear):
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer and not (b9_has_disc(Weaponmastery) and b9_wm ? WMWarhammer):
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword and not (b9_has_disc(Weaponmastery) and b9_wm ? WMSword):
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword and not (b9_has_disc(Weaponmastery) and b9_wm ? WMBroadsword):
    ~ weapons -= Broadsword
    ~ return 1
}
{ weapons ? BoneSword and not (b9_has_disc(Weaponmastery) and b9_wm ? WMSword):
    ~ weapons -= BoneSword
    ~ return 1
}
{ weapons ? Axe:
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger:
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace:
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear:
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer:
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword:
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword:
    ~ weapons -= Broadsword
    ~ return 1
}
{ weapons ? BoneSword:
    ~ weapons -= BoneSword
    ~ return 1
}
{ b9_has_bow == 1:
    ~ b9_has_bow = 0
    ~ return 1
}
~ return 0

=== function b9_remove_one_pack_item() ===
{ pack ? Rope:
    ~ pack -= Rope
    ~ return 1
}
{ pack ? Flask:
    ~ pack -= Flask
    ~ return 1
}
{ pack ? Torch:
    ~ pack -= Torch
    ~ return 1
}
{ pack ? Tinderbox:
    ~ pack -= Tinderbox
    ~ return 1
}
{ pack ? Key:
    ~ pack -= Key
    ~ return 1
}
{ pack ? Scroll:
    ~ pack -= Scroll
    ~ return 1
}
{ pack ? Gem:
    ~ pack -= Gem
    ~ return 1
}
{ pack ? Amulet:
    ~ pack -= Amulet
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ return 1
}
{ pack ? CrystalStar:
    ~ pack -= CrystalStar
    ~ return 1
}
{ pack ? Potion:
    ~ pack -= Potion
    ~ return 1
}
// P19: Laumspur 1-slot Backpack (kit 1 dose, else H1 strand)
{ pack ? LaumspurPotion:
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ return 1
}
{ b9_has_comb == 1:
    ~ b9_has_comb = 0
    ~ return 1
}
{ b9_has_blanket == 1:
    ~ b9_has_blanket = 0
    ~ return 1
}
{ b9_has_bowl == 1:
    ~ b9_has_bowl = 0
    ~ return 1
}
{ b9_has_golddust == 1:
    ~ b9_has_golddust = 0
    ~ return 1
}
{ b9_has_altarcloth == 1:
    ~ b9_has_altarcloth = 0
    ~ return 1
}
{ b9_has_scroll_honour == 1:
    ~ b9_has_scroll_honour = 0
    ~ return 1
}
{ b9_has_anklets == 1:
    ~ b9_has_anklets = 0
    ~ return 1
}
{ b9_has_candlestick == 1:
    ~ b9_has_candlestick = 0
    ~ return 1
}
{ b9_has_goblet == 1:
    ~ b9_has_goblet = 0
    ~ return 1
}
{ b9_has_jacket == 1:
    ~ b9_has_jacket = 0
    ~ return 1
}
{ b9_has_decanter == 1:
    ~ b9_has_decanter = 0
    ~ return 1
}
{ b9_has_whistle == 1:
    ~ b9_has_whistle = 0
    ~ return 1
}
{ b9_has_boza == 1:
    ~ b9_has_boza = 0
    ~ return 1
}
{ b9_has_bluepills == 1:
    ~ b9_has_bluepills = 0
    ~ return 1
}
{ b9_sabito_doses > 0:
    ~ b9_sabito_doses = 0
    ~ return 1
}
{ b9_has_mirror == 1:
    ~ b9_has_mirror = 0
    ~ return 1
}
{ b9_has_lantern == 1:
    ~ b9_has_lantern = 0
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return 0

=== function b9_has_light() ===
{ special ? Firesphere:
    ~ return 1
}
{ b9_has_lantern == 1:
    ~ return 1
}
{ pack ? Torch and pack ? Tinderbox:
    ~ return 1
}
~ return 0

=== function b9_stash_all() ===
{ b9_stripped == 1:
    ~ return 0
}
~ b9_stashed_weapons = weapons
~ b9_stashed_pack = pack
~ b9_stashed_special = special
~ b9_stashed_bow = b9_has_bow
~ b9_stashed_arrows = b9_arrows
~ b9_stashed_quiver = b9_has_quiver
~ b9_stashed_lantern = b9_has_lantern
~ b9_stashed_blanket = b9_has_blanket
~ b9_stashed_comb = b9_has_comb
~ b9_stashed_mirror = b9_has_mirror
~ b9_stashed_whistle = b9_has_whistle
~ b9_stashed_candlestick = b9_has_candlestick
~ b9_stashed_goblet = b9_has_goblet
~ b9_stashed_jacket = b9_has_jacket
~ b9_stashed_decanter = b9_has_decanter
~ b9_stashed_bowl = b9_has_bowl
~ b9_stashed_golddust = b9_has_golddust
~ b9_stashed_altarcloth = b9_has_altarcloth
~ b9_stashed_scroll_honour = b9_has_scroll_honour
~ b9_stashed_anklets = b9_has_anklets
~ b9_stashed_bluepills = b9_has_bluepills
~ b9_stashed_sabito = b9_sabito_doses
~ b9_stashed_boza = b9_has_boza
~ b9_stashed_invitation = b9_has_invitation
~ b9_stashed_receipt = b9_has_receipt
~ b9_stashed_ring = b9_has_psychic_ring
~ b9_stashed_fireseeds = b9_fireseeds
~ b9_stashed_vashna = b9_has_vashna
~ b9_stashed_lorestone = b9_has_lorestone
~ weapons = ()
~ pack = ()
~ special = ()
~ b9_has_bow = 0
~ b9_arrows = 0
~ b9_has_quiver = 0
~ b9_has_lantern = 0
~ b9_has_blanket = 0
~ b9_has_comb = 0
~ b9_has_mirror = 0
~ b9_has_whistle = 0
~ b9_has_candlestick = 0
~ b9_has_goblet = 0
~ b9_has_jacket = 0
~ b9_has_decanter = 0
~ b9_has_bowl = 0
~ b9_has_golddust = 0
~ b9_has_altarcloth = 0
~ b9_has_scroll_honour = 0
~ b9_has_anklets = 0
~ b9_has_bluepills = 0
~ b9_sabito_doses = 0
~ b9_has_boza = 0
~ b9_has_invitation = 0
~ b9_has_receipt = 0
~ b9_has_psychic_ring = 0
~ b9_fireseeds = 0
~ b9_has_vashna = 0
~ b9_has_lorestone = 0
~ b9_stripped = 1
~ return 1

=== function b9_restore_all() ===
{ b9_stripped == 0:
    ~ return 0
}
~ weapons = weapons + b9_stashed_weapons
~ pack = pack + b9_stashed_pack
~ special = special + b9_stashed_special
// P16: OR-merge Bow/Quiver (keep 177 rearm, don't wipe)
{ b9_stashed_bow == 1:
    ~ b9_has_bow = 1
}
~ b9_arrows = b9_arrows + b9_stashed_arrows
{ b9_stashed_quiver == 1:
    ~ b9_has_quiver = 1
}
// P17: OR-merge all VARs (keep interim takes, don't wipe) + additive counts
{ b9_stashed_lantern == 1:
    ~ b9_has_lantern = 1
}
{ b9_stashed_blanket == 1:
    ~ b9_has_blanket = 1
}
{ b9_stashed_comb == 1:
    ~ b9_has_comb = 1
}
{ b9_stashed_mirror == 1:
    ~ b9_has_mirror = 1
}
{ b9_stashed_whistle == 1:
    ~ b9_has_whistle = 1
}
{ b9_stashed_candlestick == 1:
    ~ b9_has_candlestick = 1
}
{ b9_stashed_goblet == 1:
    ~ b9_has_goblet = 1
}
{ b9_stashed_jacket == 1:
    ~ b9_has_jacket = 1
}
{ b9_stashed_decanter == 1:
    ~ b9_has_decanter = 1
}
{ b9_stashed_bowl == 1:
    ~ b9_has_bowl = 1
}
{ b9_stashed_golddust == 1:
    ~ b9_has_golddust = 1
}
{ b9_stashed_altarcloth == 1:
    ~ b9_has_altarcloth = 1
}
{ b9_stashed_scroll_honour == 1:
    ~ b9_has_scroll_honour = 1
}
{ b9_stashed_anklets == 1:
    ~ b9_has_anklets = 1
}
{ b9_stashed_bluepills == 1:
    ~ b9_has_bluepills = 1
}
~ b9_sabito_doses = b9_sabito_doses + b9_stashed_sabito
{ b9_sabito_doses > 2:
    ~ b9_sabito_doses = 2
}
{ b9_stashed_boza == 1:
    ~ b9_has_boza = 1
}
{ b9_stashed_invitation == 1:
    ~ b9_has_invitation = 1
}
{ b9_stashed_receipt == 1:
    ~ b9_has_receipt = 1
}
{ b9_stashed_ring == 1:
    ~ b9_has_psychic_ring = 1
}
~ b9_fireseeds = b9_fireseeds + b9_stashed_fireseeds
{ b9_stashed_vashna == 1:
    ~ b9_has_vashna = 1
}
{ b9_stashed_lorestone == 1:
    ~ b9_has_lorestone = 1
}
~ b9_stashed_weapons = ()
~ b9_stashed_pack = ()
~ b9_stashed_special = ()
~ b9_stashed_bow = 0
~ b9_stashed_arrows = 0
~ b9_stashed_quiver = 0
~ b9_stashed_lantern = 0
~ b9_stashed_blanket = 0
~ b9_stashed_comb = 0
~ b9_stashed_mirror = 0
~ b9_stashed_whistle = 0
~ b9_stashed_candlestick = 0
~ b9_stashed_goblet = 0
~ b9_stashed_jacket = 0
~ b9_stashed_decanter = 0
~ b9_stashed_bowl = 0
~ b9_stashed_golddust = 0
~ b9_stashed_altarcloth = 0
~ b9_stashed_scroll_honour = 0
~ b9_stashed_anklets = 0
~ b9_stashed_bluepills = 0
~ b9_stashed_sabito = 0
~ b9_stashed_boza = 0
~ b9_stashed_invitation = 0
~ b9_stashed_receipt = 0
~ b9_stashed_ring = 0
~ b9_stashed_fireseeds = 0
~ b9_stashed_vashna = 0
~ b9_stashed_lorestone = 0
~ b9_stripped = 0
~ return 1

=== function b9_restore_nonweapon() ===
{ b9_stripped == 0:
    ~ return 0
}
~ temp keepSword = 0
~ temp keepSpear = 0
{ b9_stashed_special ? Sommerswerd:
    ~ keepSword = 1
}
{ b9_stashed_special ? MagicSpear:
    ~ keepSpear = 1
}
~ temp rs = b9_stashed_special
~ rs -= Sommerswerd
~ rs -= MagicSpear
~ pack = pack + b9_stashed_pack
~ special = special + rs
// P17: OR-merge (keep 259 interim Key/weapons + any VAR takes)
{ b9_stashed_lantern == 1:
    ~ b9_has_lantern = 1
}
{ b9_stashed_blanket == 1:
    ~ b9_has_blanket = 1
}
{ b9_stashed_comb == 1:
    ~ b9_has_comb = 1
}
{ b9_stashed_mirror == 1:
    ~ b9_has_mirror = 1
}
{ b9_stashed_whistle == 1:
    ~ b9_has_whistle = 1
}
{ b9_stashed_candlestick == 1:
    ~ b9_has_candlestick = 1
}
{ b9_stashed_goblet == 1:
    ~ b9_has_goblet = 1
}
{ b9_stashed_jacket == 1:
    ~ b9_has_jacket = 1
}
{ b9_stashed_decanter == 1:
    ~ b9_has_decanter = 1
}
{ b9_stashed_bowl == 1:
    ~ b9_has_bowl = 1
}
{ b9_stashed_golddust == 1:
    ~ b9_has_golddust = 1
}
{ b9_stashed_altarcloth == 1:
    ~ b9_has_altarcloth = 1
}
{ b9_stashed_scroll_honour == 1:
    ~ b9_has_scroll_honour = 1
}
{ b9_stashed_anklets == 1:
    ~ b9_has_anklets = 1
}
{ b9_stashed_bluepills == 1:
    ~ b9_has_bluepills = 1
}
~ b9_sabito_doses = b9_sabito_doses + b9_stashed_sabito
{ b9_sabito_doses > 2:
    ~ b9_sabito_doses = 2
}
{ b9_stashed_boza == 1:
    ~ b9_has_boza = 1
}
{ b9_stashed_invitation == 1:
    ~ b9_has_invitation = 1
}
{ b9_stashed_receipt == 1:
    ~ b9_has_receipt = 1
}
{ b9_stashed_ring == 1:
    ~ b9_has_psychic_ring = 1
}
~ b9_fireseeds = b9_fireseeds + b9_stashed_fireseeds
{ b9_stashed_lorestone == 1:
    ~ b9_has_lorestone = 1
}
~ b9_stashed_pack = ()
~ b9_stashed_special = ()
{ keepSword == 1:
    ~ b9_stashed_special += Sommerswerd
}
{ keepSpear == 1:
    ~ b9_stashed_special += MagicSpear
}
~ b9_stashed_lantern = 0
~ b9_stashed_blanket = 0
~ b9_stashed_comb = 0
~ b9_stashed_mirror = 0
~ b9_stashed_whistle = 0
~ b9_stashed_candlestick = 0
~ b9_stashed_goblet = 0
~ b9_stashed_jacket = 0
~ b9_stashed_decanter = 0
~ b9_stashed_bowl = 0
~ b9_stashed_golddust = 0
~ b9_stashed_altarcloth = 0
~ b9_stashed_scroll_honour = 0
~ b9_stashed_anklets = 0
~ b9_stashed_bluepills = 0
~ b9_stashed_sabito = 0
~ b9_stashed_boza = 0
~ b9_stashed_invitation = 0
~ b9_stashed_receipt = 0
~ b9_stashed_ring = 0
~ b9_stashed_fireseeds = 0
~ b9_stashed_lorestone = 0
~ return 1

=== function b9_restore_weaponlike() ===
{ b9_stripped == 0:
    ~ return 0
}
~ weapons = weapons + b9_stashed_weapons
~ special = special + b9_stashed_special
// P17: OR-merge Bow/Quiver/Vashna (keep 177 rearm, don't wipe)
{ b9_stashed_bow == 1:
    ~ b9_has_bow = 1
}
~ b9_arrows = b9_arrows + b9_stashed_arrows
{ b9_stashed_quiver == 1:
    ~ b9_has_quiver = 1
}
{ b9_stashed_vashna == 1:
    ~ b9_has_vashna = 1
}
~ b9_stashed_weapons = ()
~ b9_stashed_special = ()
~ b9_stashed_bow = 0
~ b9_stashed_arrows = 0
~ b9_stashed_quiver = 0
~ b9_stashed_vashna = 0
~ b9_stripped = 0
~ return 1


// ---------- P16: generic Special helpers (Map-assume fix) ----------
=== function b9_special_count() ===
~ temp n = LIST_COUNT(special)
{ b9_has_invitation == 1:
    ~ n = n + 1
}
{ b9_has_receipt == 1:
    ~ n = n + 1
}
{ b9_has_psychic_ring == 1:
    ~ n = n + 1
}
{ b9_fireseeds > 0:
    ~ n = n + 1
}
{ b9_has_vashna == 1:
    ~ n = n + 1
}
~ return n

=== function b9_remove_one_special() ===
// Removes first present Special in fixed priority (player-order simplified).
// Returns 1 if removed, 0 if none. Covers b9 VARs + SpecialGear LIST.
{ b9_has_psychic_ring == 1:
    ~ b9_has_psychic_ring = 0
    ~ return 1
}
{ b9_fireseeds > 0:
    ~ b9_fireseeds = 0
    ~ return 1
}
{ b9_has_invitation == 1:
    ~ b9_has_invitation = 0
    ~ return 1
}
{ b9_has_receipt == 1:
    ~ b9_has_receipt = 0
    ~ return 1
}
{ b9_has_vashna == 1:
    ~ b9_has_vashna = 0
    ~ return 1
}
{ special ? Map:
    ~ special -= Map
    ~ return 1
}
{ special ? Shield:
    ~ special -= Shield
    ~ return 1
}
{ special ? Sommerswerd:
    ~ special -= Sommerswerd
    ~ return 1
}
{ special ? MagicSpear:
    ~ special -= MagicSpear
    ~ return 1
}
{ special ? Firesphere:
    ~ special -= Firesphere
    ~ return 1
}
{ special ? Crystal:
    ~ special -= Crystal
    ~ return 1
}
{ special ? Medallion:
    ~ special -= Medallion
    ~ return 1
}
{ special ? WhitePass:
    ~ special -= WhitePass
    ~ return 1
}
{ special ? RedPass:
    ~ special -= RedPass
    ~ return 1
}
{ special ? Ring:
    ~ special -= Ring
    ~ return 1
}
{ special ? Statuette:
    ~ special -= Statuette
    ~ return 1
}
{ special ? Orb:
    ~ special -= Orb
    ~ return 1
}
{ special ? Cloak:
    ~ special -= Cloak
    ~ return 1
}
{ special ? Pendant:
    ~ special -= Pendant
    ~ return 1
}
{ special ? Helmet:
    ~ special -= Helmet
    ~ return 1
}
{ special ? Chainmail:
    ~ special -= Chainmail
    ~ return 1
}
{ special ? Ticket:
    ~ special -= Ticket
    ~ return 1
}
{ special ? Seal:
    ~ special -= Seal
    ~ return 1
}
{ special ? OrnateKey:
    ~ special -= OrnateKey
    ~ return 1
}
{ special ? GlowingCrystal:
    ~ special -= GlowingCrystal
    ~ return 1
}
{ special ? Diamond:
    ~ special -= Diamond
    ~ return 1
}
{ special ? BlueDisc:
    ~ special -= BlueDisc
    ~ return 1
}
{ special ? BlueTriangle:
    ~ special -= BlueTriangle
    ~ return 1
}
{ special ? Effigy:
    ~ special -= Effigy
    ~ return 1
}
{ special ? Bracelet:
    ~ special -= Bracelet
    ~ return 1
}
{ special ? SilverHelm:
    ~ special -= SilverHelm
    ~ return 1
}
{ special ? Waistcoat:
    ~ special -= Waistcoat
    ~ return 1
}
~ return 0


// ---------- P17: wager stash (204 forfeit -> 50 win-back, 302 lose) ----------
// Moves (not deletes) so 50 can return. Priority matches remove_one_* (Rope-first/meals-last, Ring-first).
// Quiver/Lorestone excluded by design (Quiver slung worn, Lorestone acquired post-steals unreachable).
=== function b9_stash_wager_special() ===
{ b9_has_psychic_ring == 1:
    ~ b9_has_psychic_ring = 0
    ~ b9_wager_ring = 1
    ~ return 1
}
{ b9_fireseeds > 0:
    ~ b9_wager_fireseeds = b9_fireseeds
    ~ b9_fireseeds = 0
    ~ return 1
}
{ b9_has_invitation == 1:
    ~ b9_has_invitation = 0
    ~ b9_wager_invitation = 1
    ~ return 1
}
{ b9_has_receipt == 1:
    ~ b9_has_receipt = 0
    ~ b9_wager_receipt = 1
    ~ return 1
}
{ b9_has_vashna == 1:
    ~ b9_has_vashna = 0
    ~ b9_wager_vashna = 1
    ~ return 1
}
{ special ? Map:
    ~ special -= Map
    ~ b9_wager_special += Map
    ~ return 1
}
{ special ? Shield:
    ~ special -= Shield
    ~ b9_wager_special += Shield
    ~ return 1
}
{ special ? Sommerswerd:
    ~ special -= Sommerswerd
    ~ b9_wager_special += Sommerswerd
    ~ return 1
}
{ special ? MagicSpear:
    ~ special -= MagicSpear
    ~ b9_wager_special += MagicSpear
    ~ return 1
}
{ special ? Firesphere:
    ~ special -= Firesphere
    ~ b9_wager_special += Firesphere
    ~ return 1
}
{ special ? Crystal:
    ~ special -= Crystal
    ~ b9_wager_special += Crystal
    ~ return 1
}
{ special ? Medallion:
    ~ special -= Medallion
    ~ b9_wager_special += Medallion
    ~ return 1
}
{ special ? WhitePass:
    ~ special -= WhitePass
    ~ b9_wager_special += WhitePass
    ~ return 1
}
{ special ? RedPass:
    ~ special -= RedPass
    ~ b9_wager_special += RedPass
    ~ return 1
}
{ special ? Ring:
    ~ special -= Ring
    ~ b9_wager_special += Ring
    ~ return 1
}
{ special ? Statuette:
    ~ special -= Statuette
    ~ b9_wager_special += Statuette
    ~ return 1
}
{ special ? Orb:
    ~ special -= Orb
    ~ b9_wager_special += Orb
    ~ return 1
}
{ special ? Cloak:
    ~ special -= Cloak
    ~ b9_wager_special += Cloak
    ~ return 1
}
{ special ? Pendant:
    ~ special -= Pendant
    ~ b9_wager_special += Pendant
    ~ return 1
}
{ special ? Helmet:
    ~ special -= Helmet
    ~ b9_wager_special += Helmet
    ~ return 1
}
{ special ? Chainmail:
    ~ special -= Chainmail
    ~ b9_wager_special += Chainmail
    ~ return 1
}
{ special ? Ticket:
    ~ special -= Ticket
    ~ b9_wager_special += Ticket
    ~ return 1
}
{ special ? Seal:
    ~ special -= Seal
    ~ b9_wager_special += Seal
    ~ return 1
}
{ special ? OrnateKey:
    ~ special -= OrnateKey
    ~ b9_wager_special += OrnateKey
    ~ return 1
}
{ special ? GlowingCrystal:
    ~ special -= GlowingCrystal
    ~ b9_wager_special += GlowingCrystal
    ~ return 1
}
{ special ? Diamond:
    ~ special -= Diamond
    ~ b9_wager_special += Diamond
    ~ return 1
}
{ special ? BlueDisc:
    ~ special -= BlueDisc
    ~ b9_wager_special += BlueDisc
    ~ return 1
}
{ special ? BlueTriangle:
    ~ special -= BlueTriangle
    ~ b9_wager_special += BlueTriangle
    ~ return 1
}
{ special ? Effigy:
    ~ special -= Effigy
    ~ b9_wager_special += Effigy
    ~ return 1
}
{ special ? Bracelet:
    ~ special -= Bracelet
    ~ b9_wager_special += Bracelet
    ~ return 1
}
{ special ? SilverHelm:
    ~ special -= SilverHelm
    ~ b9_wager_special += SilverHelm
    ~ return 1
}
{ special ? Waistcoat:
    ~ special -= Waistcoat
    ~ b9_wager_special += Waistcoat
    ~ return 1
}
~ return 0

=== function b9_stash_wager_pack() ===
{ pack ? Rope:
    ~ pack -= Rope
    ~ b9_wager_pack += Rope
    ~ return 1
}
{ pack ? Flask:
    ~ pack -= Flask
    ~ b9_wager_pack += Flask
    ~ return 1
}
{ pack ? Torch:
    ~ pack -= Torch
    ~ b9_wager_pack += Torch
    ~ return 1
}
{ pack ? Tinderbox:
    ~ pack -= Tinderbox
    ~ b9_wager_pack += Tinderbox
    ~ return 1
}
{ pack ? Key:
    ~ pack -= Key
    ~ b9_wager_pack += Key
    ~ return 1
}
{ pack ? Scroll:
    ~ pack -= Scroll
    ~ b9_wager_pack += Scroll
    ~ return 1
}
{ pack ? Gem:
    ~ pack -= Gem
    ~ b9_wager_pack += Gem
    ~ return 1
}
{ pack ? Amulet:
    ~ pack -= Amulet
    ~ b9_wager_pack += Amulet
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ b9_wager_pack += Herbs
    ~ return 1
}
{ pack ? CrystalStar:
    ~ pack -= CrystalStar
    ~ b9_wager_pack += CrystalStar
    ~ return 1
}
{ pack ? Potion:
    ~ pack -= Potion
    ~ b9_wager_pack += Potion
    ~ return 1
}
// P19: Laumspur stash (LIST + doses, else H1 strand)
{ pack ? LaumspurPotion:
    ~ pack -= LaumspurPotion
    ~ b9_wager_pack += LaumspurPotion
    ~ b9_wager_laumspur = laumspur_potion
    ~ laumspur_potion = 0
    ~ return 1
}
{ b9_has_comb == 1:
    ~ b9_has_comb = 0
    ~ b9_wager_comb = 1
    ~ return 1
}
{ b9_has_blanket == 1:
    ~ b9_has_blanket = 0
    ~ b9_wager_blanket = 1
    ~ return 1
}
{ b9_has_bowl == 1:
    ~ b9_has_bowl = 0
    ~ b9_wager_bowl = 1
    ~ return 1
}
{ b9_has_golddust == 1:
    ~ b9_has_golddust = 0
    ~ b9_wager_golddust = 1
    ~ return 1
}
{ b9_has_altarcloth == 1:
    ~ b9_has_altarcloth = 0
    ~ b9_wager_altarcloth = 1
    ~ return 1
}
{ b9_has_scroll_honour == 1:
    ~ b9_has_scroll_honour = 0
    ~ b9_wager_scroll_honour = 1
    ~ return 1
}
{ b9_has_anklets == 1:
    ~ b9_has_anklets = 0
    ~ b9_wager_anklets = 1
    ~ return 1
}
{ b9_has_candlestick == 1:
    ~ b9_has_candlestick = 0
    ~ b9_wager_candlestick = 1
    ~ return 1
}
{ b9_has_goblet == 1:
    ~ b9_has_goblet = 0
    ~ b9_wager_goblet = 1
    ~ return 1
}
{ b9_has_jacket == 1:
    ~ b9_has_jacket = 0
    ~ b9_wager_jacket = 1
    ~ return 1
}
{ b9_has_decanter == 1:
    ~ b9_has_decanter = 0
    ~ b9_wager_decanter = 1
    ~ return 1
}
{ b9_has_whistle == 1:
    ~ b9_has_whistle = 0
    ~ b9_wager_whistle = 1
    ~ return 1
}
{ b9_has_boza == 1:
    ~ b9_has_boza = 0
    ~ b9_wager_boza = 1
    ~ return 1
}
{ b9_has_bluepills == 1:
    ~ b9_has_bluepills = 0
    ~ b9_wager_bluepills = 1
    ~ return 1
}
{ b9_sabito_doses > 0:
    ~ b9_wager_sabito = b9_sabito_doses
    ~ b9_sabito_doses = 0
    ~ return 1
}
{ b9_has_mirror == 1:
    ~ b9_has_mirror = 0
    ~ b9_wager_mirror = 1
    ~ return 1
}
{ b9_has_lantern == 1:
    ~ b9_has_lantern = 0
    ~ b9_wager_lantern = 1
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b9_wager_meals = b9_wager_meals + 1
    ~ return 1
}
~ return 0

=== function b9_restore_wager() ===
~ temp n = LIST_COUNT(b9_wager_special) + LIST_COUNT(b9_wager_pack) + b9_wager_meals
{ b9_wager_invitation == 1:
    ~ n = n + 1
}
{ b9_wager_receipt == 1:
    ~ n = n + 1
}
{ b9_wager_ring == 1:
    ~ n = n + 1
}
{ b9_wager_fireseeds > 0:
    ~ n = n + 1
}
{ b9_wager_vashna == 1:
    ~ n = n + 1
}
{ b9_wager_lantern == 1:
    ~ n = n + 1
}
{ b9_wager_blanket == 1:
    ~ n = n + 1
}
{ b9_wager_comb == 1:
    ~ n = n + 1
}
{ b9_wager_mirror == 1:
    ~ n = n + 1
}
{ b9_wager_whistle == 1:
    ~ n = n + 1
}
{ b9_wager_candlestick == 1:
    ~ n = n + 1
}
{ b9_wager_goblet == 1:
    ~ n = n + 1
}
{ b9_wager_jacket == 1:
    ~ n = n + 1
}
{ b9_wager_decanter == 1:
    ~ n = n + 1
}
{ b9_wager_bowl == 1:
    ~ n = n + 1
}
{ b9_wager_golddust == 1:
    ~ n = n + 1
}
{ b9_wager_altarcloth == 1:
    ~ n = n + 1
}
{ b9_wager_scroll_honour == 1:
    ~ n = n + 1
}
{ b9_wager_anklets == 1:
    ~ n = n + 1
}
{ b9_wager_bluepills == 1:
    ~ n = n + 1
}
{ b9_wager_sabito > 0:
    ~ n = n + 1
}
{ b9_wager_boza == 1:
    ~ n = n + 1
}
{ n == 0:
    ~ return 0
}
~ special = special + b9_wager_special
~ pack = pack + b9_wager_pack
~ laumspur_potion = laumspur_potion + b9_wager_laumspur
~ meals = meals + b9_wager_meals
{ b9_wager_invitation == 1:
    ~ b9_has_invitation = 1
}
{ b9_wager_receipt == 1:
    ~ b9_has_receipt = 1
}
{ b9_wager_ring == 1:
    ~ b9_has_psychic_ring = 1
}
~ b9_fireseeds = b9_fireseeds + b9_wager_fireseeds
{ b9_wager_vashna == 1:
    ~ b9_has_vashna = 1
}
{ b9_wager_lantern == 1:
    ~ b9_has_lantern = 1
}
{ b9_wager_blanket == 1:
    ~ b9_has_blanket = 1
}
{ b9_wager_comb == 1:
    ~ b9_has_comb = 1
}
{ b9_wager_mirror == 1:
    ~ b9_has_mirror = 1
}
{ b9_wager_whistle == 1:
    ~ b9_has_whistle = 1
}
{ b9_wager_candlestick == 1:
    ~ b9_has_candlestick = 1
}
{ b9_wager_goblet == 1:
    ~ b9_has_goblet = 1
}
{ b9_wager_jacket == 1:
    ~ b9_has_jacket = 1
}
{ b9_wager_decanter == 1:
    ~ b9_has_decanter = 1
}
{ b9_wager_bowl == 1:
    ~ b9_has_bowl = 1
}
{ b9_wager_golddust == 1:
    ~ b9_has_golddust = 1
}
{ b9_wager_altarcloth == 1:
    ~ b9_has_altarcloth = 1
}
{ b9_wager_scroll_honour == 1:
    ~ b9_has_scroll_honour = 1
}
{ b9_wager_anklets == 1:
    ~ b9_has_anklets = 1
}
{ b9_wager_bluepills == 1:
    ~ b9_has_bluepills = 1
}
~ b9_sabito_doses = b9_sabito_doses + b9_wager_sabito
{ b9_sabito_doses > 2:
    ~ b9_sabito_doses = 2
}
{ b9_wager_boza == 1:
    ~ b9_has_boza = 1
}
~ b9_wager_special = ()
~ b9_wager_pack = ()
~ b9_wager_meals = 0
~ b9_wager_invitation = 0
~ b9_wager_receipt = 0
~ b9_wager_ring = 0
~ b9_wager_fireseeds = 0
~ b9_wager_vashna = 0
~ b9_wager_lantern = 0
~ b9_wager_blanket = 0
~ b9_wager_comb = 0
~ b9_wager_mirror = 0
~ b9_wager_whistle = 0
~ b9_wager_candlestick = 0
~ b9_wager_goblet = 0
~ b9_wager_jacket = 0
~ b9_wager_decanter = 0
~ b9_wager_bowl = 0
~ b9_wager_golddust = 0
~ b9_wager_altarcloth = 0
~ b9_wager_scroll_honour = 0
~ b9_wager_anklets = 0
~ b9_wager_bluepills = 0
~ b9_wager_sabito = 0
~ b9_wager_boza = 0
~ b9_wager_laumspur = 0
~ return 1

=== function b9_clear_wager() ===
~ b9_wager_special = ()
~ b9_wager_pack = ()
~ b9_wager_meals = 0
~ b9_wager_invitation = 0
~ b9_wager_receipt = 0
~ b9_wager_ring = 0
~ b9_wager_fireseeds = 0
~ b9_wager_vashna = 0
~ b9_wager_lantern = 0
~ b9_wager_blanket = 0
~ b9_wager_comb = 0
~ b9_wager_mirror = 0
~ b9_wager_whistle = 0
~ b9_wager_candlestick = 0
~ b9_wager_goblet = 0
~ b9_wager_jacket = 0
~ b9_wager_decanter = 0
~ b9_wager_bowl = 0
~ b9_wager_golddust = 0
~ b9_wager_altarcloth = 0
~ b9_wager_scroll_honour = 0
~ b9_wager_anklets = 0
~ b9_wager_bluepills = 0
~ b9_wager_sabito = 0
~ b9_wager_boza = 0
~ b9_wager_laumspur = 0
~ return 1

// P18: stolen stash pack (201/273 -> 155). Mirrors wager pack, separate VARs.
=== function b9_stash_stolen_pack() ===
{ pack ? Rope:
    ~ pack -= Rope
    ~ b9_stolen_pack += Rope
    ~ return 1
}
{ pack ? Flask:
    ~ pack -= Flask
    ~ b9_stolen_pack += Flask
    ~ return 1
}
{ pack ? Torch:
    ~ pack -= Torch
    ~ b9_stolen_pack += Torch
    ~ return 1
}
{ pack ? Tinderbox:
    ~ pack -= Tinderbox
    ~ b9_stolen_pack += Tinderbox
    ~ return 1
}
{ pack ? Key:
    ~ pack -= Key
    ~ b9_stolen_pack += Key
    ~ return 1
}
{ pack ? Scroll:
    ~ pack -= Scroll
    ~ b9_stolen_pack += Scroll
    ~ return 1
}
{ pack ? Gem:
    ~ pack -= Gem
    ~ b9_stolen_pack += Gem
    ~ return 1
}
{ pack ? Amulet:
    ~ pack -= Amulet
    ~ b9_stolen_pack += Amulet
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ b9_stolen_pack += Herbs
    ~ return 1
}
{ pack ? CrystalStar:
    ~ pack -= CrystalStar
    ~ b9_stolen_pack += CrystalStar
    ~ return 1
}
{ pack ? Potion:
    ~ pack -= Potion
    ~ b9_stolen_pack += Potion
    ~ return 1
}
// P19: Laumspur stash (LIST + doses, else H1 strand)
{ pack ? LaumspurPotion:
    ~ pack -= LaumspurPotion
    ~ b9_stolen_pack += LaumspurPotion
    ~ b9_stolen_laumspur = laumspur_potion
    ~ laumspur_potion = 0
    ~ return 1
}
{ b9_has_comb == 1:
    ~ b9_has_comb = 0
    ~ b9_stolen_comb = 1
    ~ return 1
}
{ b9_has_blanket == 1:
    ~ b9_has_blanket = 0
    ~ b9_stolen_blanket = 1
    ~ return 1
}
{ b9_has_bowl == 1:
    ~ b9_has_bowl = 0
    ~ b9_stolen_bowl = 1
    ~ return 1
}
{ b9_has_golddust == 1:
    ~ b9_has_golddust = 0
    ~ b9_stolen_golddust = 1
    ~ return 1
}
{ b9_has_altarcloth == 1:
    ~ b9_has_altarcloth = 0
    ~ b9_stolen_altarcloth = 1
    ~ return 1
}
{ b9_has_scroll_honour == 1:
    ~ b9_has_scroll_honour = 0
    ~ b9_stolen_scroll_honour = 1
    ~ return 1
}
{ b9_has_anklets == 1:
    ~ b9_has_anklets = 0
    ~ b9_stolen_anklets = 1
    ~ return 1
}
{ b9_has_candlestick == 1:
    ~ b9_has_candlestick = 0
    ~ b9_stolen_candlestick = 1
    ~ return 1
}
{ b9_has_goblet == 1:
    ~ b9_has_goblet = 0
    ~ b9_stolen_goblet = 1
    ~ return 1
}
{ b9_has_jacket == 1:
    ~ b9_has_jacket = 0
    ~ b9_stolen_jacket = 1
    ~ return 1
}
{ b9_has_decanter == 1:
    ~ b9_has_decanter = 0
    ~ b9_stolen_decanter = 1
    ~ return 1
}
{ b9_has_whistle == 1:
    ~ b9_has_whistle = 0
    ~ b9_stolen_whistle = 1
    ~ return 1
}
{ b9_has_boza == 1:
    ~ b9_has_boza = 0
    ~ b9_stolen_boza = 1
    ~ return 1
}
{ b9_has_bluepills == 1:
    ~ b9_has_bluepills = 0
    ~ b9_stolen_bluepills = 1
    ~ return 1
}
{ b9_sabito_doses > 0:
    ~ b9_stolen_sabito = b9_sabito_doses
    ~ b9_sabito_doses = 0
    ~ return 1
}
{ b9_has_mirror == 1:
    ~ b9_has_mirror = 0
    ~ b9_stolen_mirror = 1
    ~ return 1
}
{ b9_has_lantern == 1:
    ~ b9_has_lantern = 0
    ~ b9_stolen_lantern = 1
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b9_stolen_meals = b9_stolen_meals + 1
    ~ return 1
}
~ return 0

// P18: restore stolen (155 win-back). Mirrors wager restore, separate VARs.
=== function b9_restore_stolen() ===
~ temp n = LIST_COUNT(b9_stolen_special) + LIST_COUNT(b9_stolen_pack) + b9_stolen_meals
{ b9_stolen_invitation == 1:
    ~ n = n + 1
}
{ b9_stolen_receipt == 1:
    ~ n = n + 1
}
{ b9_stolen_ring == 1:
    ~ n = n + 1
}
{ b9_stolen_fireseeds > 0:
    ~ n = n + 1
}
{ b9_stolen_vashna == 1:
    ~ n = n + 1
}
{ b9_stolen_lantern == 1:
    ~ n = n + 1
}
{ b9_stolen_blanket == 1:
    ~ n = n + 1
}
{ b9_stolen_comb == 1:
    ~ n = n + 1
}
{ b9_stolen_mirror == 1:
    ~ n = n + 1
}
{ b9_stolen_whistle == 1:
    ~ n = n + 1
}
{ b9_stolen_candlestick == 1:
    ~ n = n + 1
}
{ b9_stolen_goblet == 1:
    ~ n = n + 1
}
{ b9_stolen_jacket == 1:
    ~ n = n + 1
}
{ b9_stolen_decanter == 1:
    ~ n = n + 1
}
{ b9_stolen_bowl == 1:
    ~ n = n + 1
}
{ b9_stolen_golddust == 1:
    ~ n = n + 1
}
{ b9_stolen_altarcloth == 1:
    ~ n = n + 1
}
{ b9_stolen_scroll_honour == 1:
    ~ n = n + 1
}
{ b9_stolen_anklets == 1:
    ~ n = n + 1
}
{ b9_stolen_bluepills == 1:
    ~ n = n + 1
}
{ b9_stolen_sabito > 0:
    ~ n = n + 1
}
{ b9_stolen_boza == 1:
    ~ n = n + 1
}
{ n == 0:
    ~ return 0
}
~ special = special + b9_stolen_special
~ pack = pack + b9_stolen_pack
~ laumspur_potion = laumspur_potion + b9_stolen_laumspur
~ meals = meals + b9_stolen_meals
{ b9_stolen_invitation == 1:
    ~ b9_has_invitation = 1
}
{ b9_stolen_receipt == 1:
    ~ b9_has_receipt = 1
}
{ b9_stolen_ring == 1:
    ~ b9_has_psychic_ring = 1
}
~ b9_fireseeds = b9_fireseeds + b9_stolen_fireseeds
{ b9_stolen_vashna == 1:
    ~ b9_has_vashna = 1
}
{ b9_stolen_lantern == 1:
    ~ b9_has_lantern = 1
}
{ b9_stolen_blanket == 1:
    ~ b9_has_blanket = 1
}
{ b9_stolen_comb == 1:
    ~ b9_has_comb = 1
}
{ b9_stolen_mirror == 1:
    ~ b9_has_mirror = 1
}
{ b9_stolen_whistle == 1:
    ~ b9_has_whistle = 1
}
{ b9_stolen_candlestick == 1:
    ~ b9_has_candlestick = 1
}
{ b9_stolen_goblet == 1:
    ~ b9_has_goblet = 1
}
{ b9_stolen_jacket == 1:
    ~ b9_has_jacket = 1
}
{ b9_stolen_decanter == 1:
    ~ b9_has_decanter = 1
}
{ b9_stolen_bowl == 1:
    ~ b9_has_bowl = 1
}
{ b9_stolen_golddust == 1:
    ~ b9_has_golddust = 1
}
{ b9_stolen_altarcloth == 1:
    ~ b9_has_altarcloth = 1
}
{ b9_stolen_scroll_honour == 1:
    ~ b9_has_scroll_honour = 1
}
{ b9_stolen_anklets == 1:
    ~ b9_has_anklets = 1
}
{ b9_stolen_bluepills == 1:
    ~ b9_has_bluepills = 1
}
~ b9_sabito_doses = b9_sabito_doses + b9_stolen_sabito
{ b9_sabito_doses > 2:
    ~ b9_sabito_doses = 2
}
{ b9_stolen_boza == 1:
    ~ b9_has_boza = 1
}
~ b9_stolen_special = ()
~ b9_stolen_pack = ()
~ b9_stolen_meals = 0
~ b9_stolen_invitation = 0
~ b9_stolen_receipt = 0
~ b9_stolen_ring = 0
~ b9_stolen_fireseeds = 0
~ b9_stolen_vashna = 0
~ b9_stolen_lantern = 0
~ b9_stolen_blanket = 0
~ b9_stolen_comb = 0
~ b9_stolen_mirror = 0
~ b9_stolen_whistle = 0
~ b9_stolen_candlestick = 0
~ b9_stolen_goblet = 0
~ b9_stolen_jacket = 0
~ b9_stolen_decanter = 0
~ b9_stolen_bowl = 0
~ b9_stolen_golddust = 0
~ b9_stolen_altarcloth = 0
~ b9_stolen_scroll_honour = 0
~ b9_stolen_anklets = 0
~ b9_stolen_bluepills = 0
~ b9_stolen_sabito = 0
~ b9_stolen_boza = 0
~ b9_stolen_laumspur = 0
~ return 1


// ---------- P1: Weaponmastery +3 (strict mastered; P4 populates b9_wm) ----------
=== function b9_has_1h() ===
{ has_sommerswerd() == 1:
    ~ return 1
}
{ weapons ? Axe or weapons ? Sword or weapons ? Dagger or weapons ? Mace or weapons ? Warhammer or weapons ? BoneSword:
    ~ return 1
}
~ return 0

=== function b9_wm_has_melee() ===
{ has_sommerswerd() == 1 and b9_no_sword == 0:
    { b9_wm ? WMSword or b9_wm ? WMBroadsword:
        ~ return 1
    }
    ~ return 0
}
{ b9_wm ? WMAxe and weapons ? Axe:
    ~ return 1
}
{ b9_wm ? WMSword and weapons ? Sword:
    ~ return 1
}
{ b9_wm ? WMSword and weapons ? BoneSword:
    ~ return 1
}
{ b9_wm ? WMDagger and weapons ? Dagger:
    ~ return 1
}
{ b9_wm ? WMMace and weapons ? Mace:
    ~ return 1
}
{ b9_wm ? WMQuarterstaff and weapons ? Quarterstaff:
    ~ return 1
}
{ b9_wm ? WMSpear and weapons ? Spear:
    ~ return 1
}
{ b9_wm ? WMWarhammer and weapons ? Warhammer:
    ~ return 1
}
{ b9_wm ? WMBroadsword and weapons ? Broadsword:
    ~ return 1
}
{ (b9_wm ? WMSword or b9_wm ? WMBroadsword) and has_sommerswerd() == 1 and b9_no_sword == 0:
    ~ return 1
}
~ return 0

=== function b9_bonus_weaponmastery() ===
{ b9_has_disc(Weaponmastery) == 0:
    ~ return 0
}
{ b9_force_unarmed == 1:
    ~ return 0
}
{ b9_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

// ---------- P1: Psi-surge / Mindblast (+4/-2 vs +2 free, exclusive) ----------
=== function b9_bonus_psi(immune_mb) ===
{ b9_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b9_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b9_psi_immune == 0:
    { lw_end > 6:
        ~ return 4
    }
    ~ return 0
}
{ immune_mb == 0 and b9_psi_immune == 1:
    ~ return 2
}
{ immune_mb == 0 and b9_psi_immune == 0:
    { lw_end > 6:
        ~ return 4
    }
    ~ return 2
}
~ return 0

=== function b9_psi_active(immune_mb) ===
{ b9_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b9_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b9_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
{ immune_mb == 0 and b9_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 0 and b9_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
~ return 0

// ---------- P1: effective CS (toolkit base + WM + Psi + circles - suppressions) ----------
=== function b9_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
{ b9_no_shield == 1 and special ? Shield:
    ~ cs = cs - 2
}
{ b9_no_sword == 1 and has_sommerswerd() == 1 and suppress_unarmed == 0:
    ~ cs = cs - 8
}
{ b9_force_unarmed == 1:
    { has_sommerswerd() == 1 and b9_no_sword == 0 and suppress_unarmed == 0:
        ~ cs = cs - 8
    }
    { LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1 or special ? MagicSpear:
        ~ cs = cs - 4
    }
}
~ cs = cs + b9_bonus_weaponmastery()
~ cs = cs + b9_bonus_psi(immune_mb)
~ cs = cs + b9_circle_cs()
// P18: WM gate (was missing, fn14 requires Weaponmastery for -2 vs -4)
{ LIST_COUNT(magnakai) >= 5 and b9_has_disc(Weaponmastery) == 1 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and (LIST_COUNT(weapons) == 0 or b9_force_unarmed == 1):
    ~ cs = cs + 2
}
~ return cs

// ---------- P1: Bow / ammo (strict held; 0-safe consume) ----------
=== function b9_bow_held() ===
{ b9_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b9_use_arrow() ===
{ b9_arrows > 0:
    ~ b9_arrows = b9_arrows - 1
    ~ return 1
}
~ return 0

// ---------- P1: combat ----------
=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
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
~ combat_result = ""
- (loop)
~ round = round + 1
{ b9_unarmed_rounds > 0:
    { round <= b9_unarmed_rounds:
        ~ b9_force_unarmed = 1
    - else:
        ~ b9_force_unarmed = 0
    }
}
{ b9_no_shield_rounds > 0:
    { round <= b9_no_shield_rounds:
        ~ b9_no_shield = 1
    - else:
        ~ b9_no_shield = 0
    }
}
~ ratio = b9_effective_cs(immune_mb) - ecs
~ psi_now = b9_psi_active(immune_mb)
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
{ b9_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b9_venom_mult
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b9_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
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
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------
=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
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
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b9_unarmed_rounds > 0:
    { round <= b9_unarmed_rounds:
        ~ b9_force_unarmed = 1
    - else:
        ~ b9_force_unarmed = 0
    }
}
{ b9_no_shield_rounds > 0:
    { round <= b9_no_shield_rounds:
        ~ b9_no_shield = 1
    - else:
        ~ b9_no_shield = 0
    }
}
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b9_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b9_psi_active(immune_mb)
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
{ b9_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b9_venom_mult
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    // P19: display eff+delta (was eff only, ratio already includes delta)
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b9_effective_cs(immune_mb)+eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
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
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: capped (timeout after max_rounds) ----------
=== combat_capped(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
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
~ combat_result = ""
- (loop)
~ round = round + 1
{ b9_unarmed_rounds > 0:
    { round <= b9_unarmed_rounds:
        ~ b9_force_unarmed = 1
    - else:
        ~ b9_force_unarmed = 0
    }
}
{ b9_no_shield_rounds > 0:
    { round <= b9_no_shield_rounds:
        ~ b9_no_shield = 1
    - else:
        ~ b9_no_shield = 0
    }
}
~ ratio = b9_effective_cs(immune_mb) - ecs
~ psi_now = b9_psi_active(immune_mb)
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
{ b9_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b9_venom_mult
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b9_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
        ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b9_psi_immune = 0
        ~ b9_no_shield = 0
        ~ b9_no_sword = 0
        ~ b9_force_unarmed = 0
        ~ b9_venom_mult = 0
        ~ b9_unarmed_rounds = 0
        ~ b9_no_shield_rounds = 0
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: surprise (free opening rounds ignore LW loss) ----------
=== combat_surprise(name, ecs, eend, allow_evade, evade_rounds, immune_mb, free_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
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
~ combat_result = ""
- (loop)
~ round = round + 1
{ b9_unarmed_rounds > 0:
    { round <= b9_unarmed_rounds:
        ~ b9_force_unarmed = 1
    - else:
        ~ b9_force_unarmed = 0
    }
}
{ b9_no_shield_rounds > 0:
    { round <= b9_no_shield_rounds:
        ~ b9_no_shield = 1
    - else:
        ~ b9_no_shield = 0
    }
}
~ ratio = b9_effective_cs(immune_mb) - ecs
~ psi_now = b9_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ round <= free_rounds:
    ~ lloss = 0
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
{ b9_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b9_venom_mult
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b9_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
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
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win_branch (timed-win via b9_win_rounds, no evade) ----------
=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b9_win_rounds = 0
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
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b9_unarmed_rounds > 0:
    { round <= b9_unarmed_rounds:
        ~ b9_force_unarmed = 1
    - else:
        ~ b9_force_unarmed = 0
    }
}
{ b9_no_shield_rounds > 0:
    { round <= b9_no_shield_rounds:
        ~ b9_no_shield = 1
    - else:
        ~ b9_no_shield = 0
    }
}
~ ratio = b9_effective_cs(immune_mb) - ecs
~ psi_now = b9_psi_active(immune_mb)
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
{ b9_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b9_venom_mult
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b9_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b9_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b9_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b9_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b9_psi_immune = 0
    ~ b9_no_shield = 0
    ~ b9_no_sword = 0
    ~ b9_force_unarmed = 0
    ~ b9_venom_mult = 0
    ~ b9_unarmed_rounds = 0
    ~ b9_no_shield_rounds = 0
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b9_win_rounds = round
        ~ clear_potion()
        ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b9_psi_immune = 0
        ~ b9_no_shield = 0
        ~ b9_no_sword = 0
        ~ b9_force_unarmed = 0
        ~ b9_venom_mult = 0
        ~ b9_unarmed_rounds = 0
        ~ b9_no_shield_rounds = 0
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P2: weapon/bow offers (2-slot incl Bow) ----------
=== b9_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b9_weapons_total() < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b9_weapons_total() >= 2 and b9_has_bow == 1 } [Swap Bow] **Swap Bow** ->
    ~ b9_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

=== b9_offer_bow ===
{ lw_dead == 1:
    ->->
}
{ b9_has_bow == 1:
    ->->
}
+ { b9_weapons_total() < 2 } [Take Bow] **Take Bow** ->
    ~ b9_has_bow = 1
    {""}**Took Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ b9_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ b9_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ b9_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ b9_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ b9_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ b9_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ b9_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ b9_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b9_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ b9_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ [Leave Bow] **Leave Bow** ->
    ->->

// ---------- P4: meal/heal (Curing tick + Hunt/plain meals + Laumspur +4 win-only) ----------
// Curing +1 per non-combat section (discplnz; fought==0 only; dead/full/disc guards).
=== function b9_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b9_has_disc(Curing) == 0:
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

// Hunt-first meal (Zaaryx 11/175/218: Hunt forages even in wasteland). No Laumspur-as-Meal.
// Returns 2=hunted 1=ate 0=starved(-3).
=== function b9_require_meal() ===
{ b9_has_disc(Huntmastery):
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// Plain meal (surface 63/247/252: no Hunt exemption in section text). No Laumspur-as-Meal.
// Returns 1=ate 0=starved(-3).
=== function b9_require_meal_plain() ===
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// Laumspur Potion +4 (kit 1 dose Backpack; equipmnt after-combat only).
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
// P4: post-combat only (win-only caller gates). Do not offer pre-combat.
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

// ---------- P4: wizard helpers (rules-only, engine untouched) ----------
=== function b9_can_undo(page) ===
{ LIST_COUNT(magnakai) == 0:
    ~ return 0
}
{ LIST_COUNT(magnakai) >= 6:
    ~ return 0
}
~ return 1

=== b9_learn(d) ===
~ temp n = LIST_COUNT(magnakai)
{ n == 0:
    ~ b9_undo1 = d
}
{ n == 1:
    ~ b9_undo2 = d
}
{ n == 2:
    ~ b9_undo3 = d
}
{ n == 3:
    ~ b9_undo4 = d
}
{ n == 4:
    ~ b9_undo5 = d
}
{ n == 5:
    ~ b9_undo6 = d
}
~ magnakai += d
->->

=== b9_undo_last_pick ===
~ temp n = LIST_COUNT(magnakai)
{ n == 6:
    ~ magnakai -= b9_undo6
    ~ b9_undo6 = ()
}
{ n == 5:
    ~ magnakai -= b9_undo5
    ~ b9_undo5 = ()
}
{ n == 4:
    ~ magnakai -= b9_undo4
    ~ b9_undo4 = ()
}
{ n == 3:
    ~ magnakai -= b9_undo3
    ~ b9_undo3 = ()
}
{ n == 2:
    ~ magnakai -= b9_undo2
    ~ b9_undo2 = ()
}
{ n == 1:
    ~ magnakai -= b9_undo1
    ~ b9_undo1 = ()
}
->->

=== function b9_wm_can_undo(page) ===
{ LIST_COUNT(b9_wm) == 0:
    ~ return 0
}
{ LIST_COUNT(b9_wm) >= 6:
    ~ return 0
}
~ return 1

=== b9_wm_learn(w) ===
~ temp n = LIST_COUNT(b9_wm)
{ n == 0:
    ~ b9_wm_undo1 = w
}
{ n == 1:
    ~ b9_wm_undo2 = w
}
{ n == 2:
    ~ b9_wm_undo3 = w
}
{ n == 3:
    ~ b9_wm_undo4 = w
}
{ n == 4:
    ~ b9_wm_undo5 = w
}
{ n == 5:
    ~ b9_wm_undo6 = w
}
~ b9_wm += w
->->

=== b9_wm_undo_last_pick ===
~ temp n = LIST_COUNT(b9_wm)
{ n == 6:
    ~ b9_wm -= b9_wm_undo6
    ~ b9_wm_undo6 = ()
}
{ n == 5:
    ~ b9_wm -= b9_wm_undo5
    ~ b9_wm_undo5 = ()
}
{ n == 4:
    ~ b9_wm -= b9_wm_undo4
    ~ b9_wm_undo4 = ()
}
{ n == 3:
    ~ b9_wm -= b9_wm_undo3
    ~ b9_wm_undo3 = ()
}
{ n == 2:
    ~ b9_wm -= b9_wm_undo2
    ~ b9_wm_undo2 = ()
}
{ n == 1:
    ~ b9_wm -= b9_wm_undo1
    ~ b9_wm_undo1 = ()
}
->->

=== function b9_can_take_bow() ===
{ b9_bow_held() == 1:
    ~ return 0
}
{ b9_weapons_total() >= 2:
    ~ return 0
}
~ return 1

// ---------- P4: character creation (New 3/Superior + WM 3 + kit 5/10, Veteran 6/Principalin + WM 6 + carry) ----------
// Ranks: Superior 3 (New) -> Primate 4 -> Tutelary 5 -> Principalin 6 (B9 Veteran from B8, +1 per Magnakai book).
// New: RNT CS/END/gold + pick 3/10 + WM 3/9 + kit 5/10 (Sword/Bow/Quiver6/Rope/Laumspur1/Lantern/Mace/Meals3/Dagger/Fireseeds3) + circles max + Map/Backpack free.
// Veteran: CS/END steppers + carried Gold + RNT+10 pouch cap50 safekept + discard Kai + pick 6 fresh + WM 6 + weapons 2 + Bow/Quiver + Sword/Firesphere/Shield/Vashna + Backpack/Lantern/Mirror/Fireseeds/Lune/Meals + circles max + Map.
// Limits: 2 Weapons incl Bow, 8 Backpack incl Meals, 50GC pouch + Lune side-pouch, Quiver/Fireseeds/Vashna pocket-Special. Hunt skip via b9_require_meal (P3), not toolkit.
=== new_character ===
-> choose_path ->
->->

=== choose_path ===
{""}**New hero or Veteran hero from Book 8?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran from Book 8: manual carryover, 6 Magnakai fresh (Kai discarded), WM 6, steppers, toggles.
// Ranges: CS 10-19, END base 20-29, Gold carried 0-50 + pouch RNT+10 cap50. Rank Principalin.
=== veteran_character ===
~ disciplines = ()
~ magnakai = ()
~ b9_wm = ()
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
~ b9_undo1 = ()
~ b9_undo2 = ()
~ b9_undo3 = ()
~ b9_undo4 = ()
~ b9_undo5 = ()
~ b9_undo6 = ()
~ b9_wm_undo1 = ()
~ b9_wm_undo2 = ()
~ b9_wm_undo3 = ()
~ b9_wm_undo4 = ()
~ b9_wm_undo5 = ()
~ b9_wm_undo6 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b9_has_bow = 0
~ b9_arrows = 0
~ b9_psi_immune = 0
~ b9_no_shield = 0
~ b9_no_sword = 0
~ b9_force_unarmed = 0
~ b9_venom_mult = 0
~ b9_win_rounds = 0
~ b9_unarmed_rounds = 0
~ b9_no_shield_rounds = 0
~ b9_circle_applied = 0
~ b9_stolen_roll = -1
~ b9_lune = 0
~ b9_has_lantern = 0
~ b9_has_blanket = 0
~ b9_has_comb = 0
~ b9_has_mirror = 0
~ b9_has_whistle = 0
~ b9_has_candlestick = 0
~ b9_has_goblet = 0
~ b9_has_jacket = 0
~ b9_has_decanter = 0
~ b9_has_bowl = 0
~ b9_has_golddust = 0
~ b9_has_altarcloth = 0
~ b9_has_scroll_honour = 0
~ b9_has_anklets = 0
~ b9_has_bluepills = 0
~ b9_sabito_doses = 0
~ b9_has_boza = 0
~ b9_has_quiver = 0
~ b9_has_invitation = 0
~ b9_has_receipt = 0
~ b9_has_psychic_ring = 0
~ b9_fireseeds = 0
~ b9_has_vashna = 0
~ b9_has_lorestone = 0
~ b9_knows_top = 0
~ b9_knows_bottom = 0
~ b9_seen_token = 0
~ b9_stripped = 0
~ b9_stashed_bow = 0
~ b9_stashed_arrows = 0
~ b9_stashed_quiver = 0
~ b9_stashed_lantern = 0
~ b9_stashed_blanket = 0
~ b9_stashed_comb = 0
~ b9_stashed_mirror = 0
~ b9_stashed_whistle = 0
~ b9_stashed_candlestick = 0
~ b9_stashed_goblet = 0
~ b9_stashed_jacket = 0
~ b9_stashed_decanter = 0
~ b9_stashed_bowl = 0
~ b9_stashed_golddust = 0
~ b9_stashed_altarcloth = 0
~ b9_stashed_scroll_honour = 0
~ b9_stashed_anklets = 0
~ b9_stashed_bluepills = 0
~ b9_stashed_sabito = 0
~ b9_stashed_boza = 0
~ b9_stashed_invitation = 0
~ b9_stashed_receipt = 0
~ b9_stashed_ring = 0
~ b9_stashed_fireseeds = 0
~ b9_stashed_vashna = 0
~ b9_stashed_lorestone = 0
~ b9_stashed_weapons = ()
~ b9_stashed_pack = ()
~ b9_stashed_special = ()
~ b9_safekept = 0
~ b9_vet_carried = 0
~ b9_vet_pouch = -1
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
{""}**Veteran: set base ENDURANCE {lw_end_max} (20-29, circles auto-add).**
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
    ~ b9_vet_carried = gold
    -> vet_gold_pouch
+ [Back] **Back** -> vet_end
- (vet_gold_pouch)
{ b9_vet_pouch == -1:
    ~ b9_vet_pouch = roll_rnt() + 10
}
~ temp pouch = b9_vet_pouch
~ temp total = gold + pouch
~ b9_safekept = 0
{ total > 50:
    ~ b9_safekept = total - 50
    ~ gold = 50
- else:
    ~ gold = total
}
{""}**Pouch RNT+10 = {pouch}. Carried {b9_vet_carried} + pouch = {total}, Pouch {gold}, Safekept {b9_safekept} (max 50, excess at Monastery).**
+ [Keep pouch] **Keep pouch** -> vet_disc
+ [Back to carried] **Back to carried** ->
    ~ gold = b9_vet_carried
    ~ b9_safekept = 0
    -> vet_gold
- (vet_disc)
{ LIST_COUNT(magnakai) >= 6:
    -> vet_disc_review
}
~ b9_revert_circle_end()
{""}**Veteran: choose 6 Magnakai (fresh, Kai discarded, +1 bonus). ({6 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b9_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b9_learn(Weaponmastery) -> vet_disc
+ { page == 0 and not b9_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b9_learn(AnimalControl) -> vet_disc
+ { page == 0 and not b9_has_disc(Curing) } [Curing] **Curing** -> b9_learn(Curing) -> vet_disc
+ { page == 0 and not b9_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b9_learn(Invisibility) -> vet_disc
+ { page == 0 and not b9_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b9_learn(Huntmastery) -> vet_disc
+ { page == 1 and not b9_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b9_learn(Pathsmanship) -> vet_disc
+ { page == 1 and not b9_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b9_learn(PsiSurge) -> vet_disc
+ { page == 1 and not b9_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b9_learn(PsiScreen) -> vet_disc
+ { page == 1 and not b9_has_disc(Nexus) } [Nexus] **Nexus** -> b9_learn(Nexus) -> vet_disc
+ { page == 1 and not b9_has_disc(Divination) } [Divination] **Divination** -> b9_learn(Divination) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b9_can_undo(page) == 1 } [Undo last] **Undo last** -> b9_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b9_vet_carried
    ~ b9_safekept = 0
    -> vet_gold
- (vet_disc_review)
{""}**Picked 6: {magnakai}. Kai discarded.**
+ [Keep 6] **Keep 6** -> vet_wm_check
+ [Undo last] **Undo last** -> b9_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b9_vet_carried
    ~ b9_safekept = 0
    -> vet_gold
- (vet_wm_check)
{ b9_has_disc(Weaponmastery):
    -> vet_wm_pick
- else:
    -> vet_weapons
}
- (vet_wm_pick)
{ LIST_COUNT(b9_wm) >= 6:
    -> vet_wm_review
}
{""}**Weaponmastery: choose 6 weapons. ({6 - LIST_COUNT(b9_wm)} left.) Picked: {b9_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b9_wm ? WMAxe) } [Axe] **Axe** -> b9_wm_learn(WMAxe) -> vet_wm_pick
+ { wm_page == 0 and not (b9_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b9_wm_learn(WMSword) -> vet_wm_pick
+ { wm_page == 0 and not (b9_wm ? WMDagger) } [Dagger] **Dagger** -> b9_wm_learn(WMDagger) -> vet_wm_pick
+ { wm_page == 0 and not (b9_wm ? WMMace) } [Mace] **Mace** -> b9_wm_learn(WMMace) -> vet_wm_pick
+ { wm_page == 0 and not (b9_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b9_wm_learn(WMQuarterstaff) -> vet_wm_pick
+ { wm_page == 1 and not (b9_wm ? WMSpear) } [Spear] **Spear** -> b9_wm_learn(WMSpear) -> vet_wm_pick
+ { wm_page == 1 and not (b9_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b9_wm_learn(WMWarhammer) -> vet_wm_pick
+ { wm_page == 1 and not (b9_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b9_wm_learn(WMBroadsword) -> vet_wm_pick
+ { wm_page == 1 and not (b9_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b9_wm_learn(WMBow) -> vet_wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_wm_pick
+ { b9_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b9_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_wm_review)
{""}**Weaponmastery 6: {b9_wm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b9_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons (Bow counts). ({weapons} Bow {b9_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b9_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b9_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b9_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b9_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b9_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b9_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b9_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b9_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b9_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
-> vet_bow
- (vet_bow)
{""}**Veteran: carry Bow? (counts to 2, needs Quiver+Arrow to use).**
+ { b9_has_bow == 1 or b9_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b9_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b9_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{ b9_weapons_total() == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b9_has_quiver = 1
    ~ b9_arrows = 6
    -> vet_special_sword
+ [No Quiver] **No Quiver** ->
    ~ b9_has_quiver = 0
    ~ b9_arrows = 0
    -> vet_special_sword
+ [Back] **Back** -> vet_bow
- (vet_special_sword)
{""}**Veteran: carry Sommerswerd? (+8 CS, Special-not-Weapon)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_special_fire
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_special_fire
+ [Back] **Back** -> vet_quiver
- (vet_special_fire)
{""}**Veteran: carry Firesphere? (light)**
+ [Yes Firesphere] **Yes Firesphere** ->
    ~ special += Firesphere
    -> vet_special_shield
+ [No Firesphere] **No Firesphere** ->
    ~ special -= Firesphere
    -> vet_special_shield
+ [Back] **Back** -> vet_special_sword
- (vet_special_shield)
{""}**Veteran: carry Shield? (+2 CS)**
+ [Yes Shield] **Yes Shield** ->
    ~ special += Shield
    -> vet_special_vashna
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_special_vashna
+ [Back] **Back** -> vet_special_fire
- (vet_special_vashna)
{""}**Veteran: carry Dagger of Vashna? (pocket-Special)**
+ [Yes Vashna] **Yes Vashna** ->
    ~ b9_has_vashna = 1
    -> vet_pack
+ [No Vashna] **No Vashna** ->
    ~ b9_has_vashna = 0
    -> vet_pack
+ [Back] **Back** -> vet_special_shield
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_pack_lantern
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b9_has_lantern = 0
    ~ b9_has_blanket = 0
    ~ b9_has_comb = 0
    ~ b9_has_mirror = 0
    ~ b9_has_whistle = 0
    ~ b9_has_candlestick = 0
    ~ b9_has_goblet = 0
    ~ b9_has_jacket = 0
    ~ b9_has_decanter = 0
    ~ b9_has_bowl = 0
    ~ b9_has_golddust = 0
    ~ b9_has_altarcloth = 0
    ~ b9_has_scroll_honour = 0
    ~ b9_has_anklets = 0
    ~ b9_has_bluepills = 0
    ~ b9_sabito_doses = 0
    ~ b9_has_boza = 0
    -> vet_fireseeds
+ [Back] **Back** -> vet_special_vashna
- (vet_pack_lantern)
{""}**Veteran: carry Lantern? (Backpack, light)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Lantern] **Yes Lantern** ->
    ~ b9_has_lantern = 1
    -> vet_pack_mirror
+ [No Lantern] **No Lantern** ->
    ~ b9_has_lantern = 0
    -> vet_pack_mirror
+ [Back] **Back** -> vet_pack
- (vet_pack_mirror)
{""}**Veteran: carry Mirror? (Backpack)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Mirror] **Yes Mirror** ->
    ~ b9_has_mirror = 1
    -> vet_fireseeds
+ [No Mirror] **No Mirror** ->
    ~ b9_has_mirror = 0
    -> vet_fireseeds
+ [Back] **Back** -> vet_pack_lantern
- (vet_fireseeds)
{""}**Veteran: set Fireseeds {b9_fireseeds} (0-6, pocket-Special).**
+ [Fireseeds -3] **Fireseeds -3** ->
    ~ b9_fireseeds = b9_fireseeds - 3
    { b9_fireseeds < 0:
        ~ b9_fireseeds = 0
    }
    -> vet_fireseeds
+ [Fireseeds -1] **Fireseeds -1** ->
    ~ b9_fireseeds = b9_fireseeds - 1
    { b9_fireseeds < 0:
        ~ b9_fireseeds = 0
    }
    -> vet_fireseeds
+ [Fireseeds +1] **Fireseeds +1** ->
    ~ b9_fireseeds = b9_fireseeds + 1
    { b9_fireseeds > 6:
        ~ b9_fireseeds = 6
    }
    -> vet_fireseeds
+ [Fireseeds +3] **Fireseeds +3** ->
    ~ b9_fireseeds = b9_fireseeds + 3
    { b9_fireseeds > 6:
        ~ b9_fireseeds = 6
    }
    -> vet_fireseeds
+ [Keep Fireseeds] **Keep Fireseeds** -> vet_lune
+ [Back] **Back** -> vet_pack_mirror
- (vet_lune)
{""}**Veteran: set Lune {b9_lune} (0-50, side-pouch 4L=1C).**
+ [Lune -5] **Lune -5** ->
    ~ b9_lune = b9_lune - 5
    { b9_lune < 0:
        ~ b9_lune = 0
    }
    -> vet_lune
+ [Lune -1] **Lune -1** ->
    ~ b9_lune = b9_lune - 1
    { b9_lune < 0:
        ~ b9_lune = 0
    }
    -> vet_lune
+ [Lune +1] **Lune +1** ->
    ~ b9_lune = b9_lune + 1
    { b9_lune > 50:
        ~ b9_lune = 50
    }
    -> vet_lune
+ [Lune +5] **Lune +5** ->
    ~ b9_lune = b9_lune + 5
    { b9_lune > 50:
        ~ b9_lune = 50
    }
    -> vet_lune
+ [Keep Lune] **Keep Lune** -> vet_meals
+ [Back] **Back** -> vet_fireseeds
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
+ [Back] **Back** -> vet_lune
- (vet_meals_nopack)
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_lune
- (vet_review)
~ b9_revert_circle_end()
~ b9_apply_circle_end()
{""}**Veteran hero ready. Magnakai: {magnakai}. WM {b9_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} (Safekept {b9_safekept}). Weapons {weapons}. Bow {b9_has_bow}. Arrows {b9_arrows}. Fireseeds {b9_fireseeds}. Lune {b9_lune}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Rank Principalin. Kai discarded.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b9_has_bow}, Arrows {b9_arrows}.**
{""}**Magnakai: {magnakai}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
~ disciplines = ()
~ magnakai = ()
~ b9_wm = ()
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
~ b9_undo1 = ()
~ b9_undo2 = ()
~ b9_undo3 = ()
~ b9_undo4 = ()
~ b9_undo5 = ()
~ b9_undo6 = ()
~ b9_wm_undo1 = ()
~ b9_wm_undo2 = ()
~ b9_wm_undo3 = ()
~ b9_wm_undo4 = ()
~ b9_wm_undo5 = ()
~ b9_wm_undo6 = ()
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
~ b9_has_bow = 0
~ b9_arrows = 0
~ b9_psi_immune = 0
~ b9_no_shield = 0
~ b9_no_sword = 0
~ b9_force_unarmed = 0
~ b9_venom_mult = 0
~ b9_win_rounds = 0
~ b9_unarmed_rounds = 0
~ b9_no_shield_rounds = 0
~ b9_circle_applied = 0
~ b9_stolen_roll = -1
~ b9_lune = 0
~ b9_has_lantern = 0
~ b9_has_blanket = 0
~ b9_has_comb = 0
~ b9_has_mirror = 0
~ b9_has_whistle = 0
~ b9_has_candlestick = 0
~ b9_has_goblet = 0
~ b9_has_jacket = 0
~ b9_has_decanter = 0
~ b9_has_bowl = 0
~ b9_has_golddust = 0
~ b9_has_altarcloth = 0
~ b9_has_scroll_honour = 0
~ b9_has_anklets = 0
~ b9_has_bluepills = 0
~ b9_sabito_doses = 0
~ b9_has_boza = 0
~ b9_has_quiver = 0
~ b9_has_invitation = 0
~ b9_has_receipt = 0
~ b9_has_psychic_ring = 0
~ b9_fireseeds = 0
~ b9_has_vashna = 0
~ b9_has_lorestone = 0
~ b9_knows_top = 0
~ b9_knows_bottom = 0
~ b9_seen_token = 0
~ b9_stripped = 0
~ b9_stashed_bow = 0
~ b9_stashed_arrows = 0
~ b9_stashed_quiver = 0
~ b9_stashed_lantern = 0
~ b9_stashed_blanket = 0
~ b9_stashed_comb = 0
~ b9_stashed_mirror = 0
~ b9_stashed_whistle = 0
~ b9_stashed_candlestick = 0
~ b9_stashed_goblet = 0
~ b9_stashed_jacket = 0
~ b9_stashed_decanter = 0
~ b9_stashed_bowl = 0
~ b9_stashed_golddust = 0
~ b9_stashed_altarcloth = 0
~ b9_stashed_scroll_honour = 0
~ b9_stashed_anklets = 0
~ b9_stashed_bluepills = 0
~ b9_stashed_sabito = 0
~ b9_stashed_boza = 0
~ b9_stashed_invitation = 0
~ b9_stashed_receipt = 0
~ b9_stashed_ring = 0
~ b9_stashed_fireseeds = 0
~ b9_stashed_vashna = 0
~ b9_stashed_lorestone = 0
~ b9_stashed_weapons = ()
~ b9_stashed_pack = ()
~ b9_stashed_special = ()
~ b9_safekept = 0
~ b9_vet_carried = 0
~ b9_vet_pouch = -1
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
+ { page == 0 and not b9_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b9_learn(Weaponmastery) -> pick
+ { page == 0 and not b9_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b9_learn(AnimalControl) -> pick
+ { page == 0 and not b9_has_disc(Curing) } [Curing] **Curing** -> b9_learn(Curing) -> pick
+ { page == 0 and not b9_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b9_learn(Invisibility) -> pick
+ { page == 0 and not b9_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b9_learn(Huntmastery) -> pick
+ { page == 1 and not b9_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b9_learn(Pathsmanship) -> pick
+ { page == 1 and not b9_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b9_learn(PsiSurge) -> pick
+ { page == 1 and not b9_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b9_learn(PsiScreen) -> pick
+ { page == 1 and not b9_has_disc(Nexus) } [Nexus] **Nexus** -> b9_learn(Nexus) -> pick
+ { page == 1 and not b9_has_disc(Divination) } [Divination] **Divination** -> b9_learn(Divination) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b9_can_undo(page) == 1 } [Undo last] **Undo last** -> b9_undo_last_pick -> pick
- (review)
{""}**Picked 3: {magnakai}.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b9_undo_last_pick -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b9_has_disc(Weaponmastery):
    -> wm_pick
- else:
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b9_wm) >= 3:
    -> wm_review
}
{""}**Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b9_wm)} left.) Picked: {b9_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b9_wm ? WMAxe) } [Axe] **Axe** -> b9_wm_learn(WMAxe) -> wm_pick
+ { wm_page == 0 and not (b9_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b9_wm_learn(WMSword) -> wm_pick
+ { wm_page == 0 and not (b9_wm ? WMDagger) } [Dagger] **Dagger** -> b9_wm_learn(WMDagger) -> wm_pick
+ { wm_page == 0 and not (b9_wm ? WMMace) } [Mace] **Mace** -> b9_wm_learn(WMMace) -> wm_pick
+ { wm_page == 0 and not (b9_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b9_wm_learn(WMQuarterstaff) -> wm_pick
+ { wm_page == 1 and not (b9_wm ? WMSpear) } [Spear] **Spear** -> b9_wm_learn(WMSpear) -> wm_pick
+ { wm_page == 1 and not (b9_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b9_wm_learn(WMWarhammer) -> wm_pick
+ { wm_page == 1 and not (b9_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b9_wm_learn(WMBroadsword) -> wm_pick
+ { wm_page == 1 and not (b9_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b9_wm_learn(WMBow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b9_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b9_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Weaponmastery 3: {b9_wm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b9_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b9_revert_circle_end()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b9_has_bow = 0
~ b9_arrows = 0
~ b9_has_quiver = 0
~ b9_fireseeds = 0
~ b9_has_lantern = 0
~ b9_has_blanket = 0
~ b9_has_comb = 0
~ b9_has_mirror = 0
~ b9_has_whistle = 0
~ b9_has_candlestick = 0
~ b9_has_goblet = 0
~ b9_has_jacket = 0
~ b9_has_decanter = 0
~ b9_has_bowl = 0
~ b9_has_golddust = 0
~ b9_has_altarcloth = 0
~ b9_has_scroll_honour = 0
~ b9_has_anklets = 0
~ b9_has_bluepills = 0
~ b9_sabito_doses = 0
~ b9_has_boza = 0
~ b9_has_invitation = 0
~ b9_has_receipt = 0
~ b9_has_psychic_ring = 0
~ b9_has_vashna = 0
~ b9_has_lorestone = 0
~ b9_lune = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
{""}**Outfitting: take up to 5 ({5 - kit_picks} left). Weapons {weapons}. Bow {b9_has_bow}. Arrows {b9_arrows}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) and b9_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) and b9_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b9_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b9_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b9_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b9_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b9_has_quiver = 1
    ~ b9_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and pack ? Rope == 0 and pack_used() + 1 <= 8 } [Rope] **Rope** ->
    ~ add_pack(Rope)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur_potion == 0 and pack_used() + 1 <= 8 } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur_potion(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and b9_has_lantern == 0 and pack_used() + 1 <= 8 } [Lantern] **Lantern** ->
    ~ b9_has_lantern = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and meals == 0 and pack_used() + 3 <= 8 } [3 Meals] **3 Meals** ->
    ~ add_meals(3)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and b9_fireseeds == 0 } [3 Fireseeds] **3 Fireseeds** ->
    ~ b9_fireseeds = 3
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
{ b9_has_bow == 1 and b9_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ b9_revert_circle_end()
~ b9_apply_circle_end()
{""}**Outfitting done. You keep a Backpack and a Map of Anari. Rank Kai Master Superior.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b9_has_bow}, Arrows {b9_arrows}.**
{""}**Magnakai: {magnakai}. WM {b9_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 5} [Back to outfitting] **Back to outfitting** -> armoury_pick
+ {kit_picks > 0} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
