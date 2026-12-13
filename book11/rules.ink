// rules.ink - Book 11 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0: header-only scaffold (Magnakai LIST + trivial compile-safe stubs).
// P1: real combat (B09-pattern: combat/temp/win_branch/threshold) + b11_effective_cs (Weaponmastery+3/Psi/circles/Shield gates) + Bow RNT helper + Fire/Solaris/Spirit hooks + venom-add/unarmed/timed. P0 pack/wizard kept.
// P2: inventory core (multi-slot pack 8 incl Meals/Senara + 2 weapons incl Bow + 50GC pouch, takes/econ as B11 needs, stash/remove, offers, light/meal helpers, Baylon-visited flag).
// P3: meal/heal (Curing tick + Hunt/plain require_meal + Laumspur +4 + Haina +5 + Flask +4 win-only).
// P4 (logical): wizards rules-only (New 3/Superior + WM 3 + kit 6/9, Veteran 8/Scion + WM 8 + carry, paged <=8, 8-deep undo; added chrono-P3, enrich skips P4/P7/P8 per book.json; chrono-P4 sections-only danger/ills).
// P5: rank bonuses (Scion WM+4/unarmed-1, Mentora missile+2, Tutelary unarmed-2 verified).
// Real mechanics arrive with ports (P1 combat/RNT, P4 creation wizards).

// P0: Magnakai disciplines (Kai-10 mastered, engine Disciplines untouched).
LIST Magnakai = Weaponmastery, AnimalControl, Curing, Invisibility, Huntmastery, Pathsmanship, PsiSurge, PsiScreen, Nexus, Divination
VAR magnakai = ()

=== function b11_has_disc(d) ===
~ return magnakai ? d

// P2: multi-slot pack (toolkit LIST + meals + b11 Senara count + b11 backpack VARs; Quiver/Special pocket excluded).
=== function pack_used() ===
~ temp n = LIST_COUNT(pack) + meals + b11_senara_meals
{ b11_has_khetu == 1:
    ~ n = n + 1
}
{ b11_has_haina == 1:
    ~ n = n + 1
}
{ b11_has_fungi == 1:
    ~ n = n + 1
}
{ b11_has_conch == 1:
    ~ n = n + 1
}
{ b11_has_lantern == 1:
    ~ n = n + 1
}
{ b11_flask_doses > 0:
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

// P1: Weaponmastery mastered list (P4 wizards populate; strict checks).
LIST B11WM = WMAxe, WMSword, WMDagger, WMMace, WMQuarterstaff, WMSpear, WMWarhammer, WMBroadsword, WMBow
VAR b11_wm = ()

// P4: wizard undo stacks (8-deep: New 3 + Veteran 8).
VAR b11_undo1 = ()
VAR b11_undo2 = ()
VAR b11_undo3 = ()
VAR b11_undo4 = ()
VAR b11_undo5 = ()
VAR b11_undo6 = ()
VAR b11_undo7 = ()
VAR b11_undo8 = ()
VAR b11_wm_undo1 = ()
VAR b11_wm_undo2 = ()
VAR b11_wm_undo3 = ()
VAR b11_wm_undo4 = ()
VAR b11_wm_undo5 = ()
VAR b11_wm_undo6 = ()
VAR b11_wm_undo7 = ()
VAR b11_wm_undo8 = ()

// P1: state (Bow/ammo + combat flags + timed + circles).
VAR b11_has_bow = 0
VAR b11_arrows = 0
VAR b11_psi_immune = 0
VAR b11_psychic_mult = 1 // P1: psychic bonus x2 (227 double-only, 1 normal; R1 double, no triple setter)
VAR b11_halve_lloss = 0 // Parity-only: halve LW END losses (B10-172 Jarel pattern; B11 sect172 non-combat, 0 setters, plumbing dead)
VAR b11_no_shield = 0
VAR b11_no_sword = 0
VAR b11_force_unarmed = 0
VAR b11_venom_mult = 0 // Parity-only: B11 uses venom_add (+2), never mult; combat plumbing kept.
VAR b11_win_rounds = 0
VAR b11_unarmed_rounds = 0
VAR b11_no_shield_rounds = 0 // Parity-only: B11 uses no_shield whole-combat, never rounds; combat plumbing kept.
VAR b11_circle_applied = 0
// P1: B11 extras (venom-add +2, mind-combat 270, Ironheart +8, rings, missile).
VAR b11_venom_add = 0
VAR b11_mind_combat = 0
VAR b11_has_ironheart = 0
VAR b11_has_psychic_ring = 0
VAR b11_has_grey_ring = 0
// R2: rings ungranted (no B11 take, no Vet toggle, 0-safe checks only; B10-SkeletonKey parity, 338 legs closed-but-present)
// P1: dummies for B10-pattern parity (Alether dummy-0 unused; Vashna 0-safe ungranted plumbing, 0 takes, branches dead).
VAR b11_has_vashna = 0
VAR b11_alether_active = 0
// R1: Fireseeds pocket-Special count (B07 precedent; B11 Vet-carry only, no New kit, no in-book take; 272/331 throw -> 2 consumes 1).
VAR b11_fireseeds = 0

// P2: takes/econ/flags (Backpack-counted VARs vs Special pocket split; no B11 side-currencies, toolkit gold 0-50 only).
VAR b11_has_khetu = 0
VAR b11_has_haina = 0
VAR b11_has_fungi = 0
VAR b11_has_conch = 0
VAR b11_has_lantern = 0
VAR b11_flask_doses = 0
VAR b11_senara_meals = 0
VAR b11_has_charm = 0
VAR b11_has_rod = 0
VAR b11_has_seal = 0
VAR b11_has_quiver = 0
VAR b11_baylon_visited = 0
VAR b11_stashed_bow = 0
VAR b11_stashed_arrows = 0
VAR b11_stashed_quiver = 0
VAR b11_stashed_khetu = 0
VAR b11_stashed_haina = 0
VAR b11_stashed_fungi = 0
VAR b11_stashed_conch = 0
VAR b11_stashed_lantern = 0
VAR b11_stashed_flask = 0
VAR b11_stashed_senara = 0
VAR b11_stashed_charm = 0
VAR b11_stashed_rod = 0
VAR b11_stashed_seal = 0
VAR b11_stashed_ironheart = 0
VAR b11_stashed_psychic = 0
VAR b11_stashed_grey = 0
VAR b11_stashed_vashna = 0
VAR b11_stashed_weapons = ()
VAR b11_stashed_pack = ()
VAR b11_stashed_special = ()
// tunnel-sweep: win_branch save/restore promoted temp->VAR (temp read in an
// assignment after tunnel return + conditionals crashes inkcpp_cl
// 'Could not find variable'; sect201 restores lw_cs from this)
VAR b11_saved201 = 0

=== function b11_circle_cs() ===
~ temp n = 0
{ b11_has_disc(Weaponmastery) and b11_has_disc(Huntmastery):
    ~ n = n + 1
}
{ b11_has_disc(Invisibility) and b11_has_disc(Huntmastery) and b11_has_disc(Pathsmanship):
    ~ n = n + 1
}
{ b11_has_disc(PsiSurge) and b11_has_disc(PsiScreen) and b11_has_disc(Nexus) and b11_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b11_circle_end() ===
~ temp n = 0
{ b11_has_disc(Weaponmastery) and b11_has_disc(Huntmastery):
    ~ n = n + 2
}
{ b11_has_disc(AnimalControl) and b11_has_disc(Curing):
    ~ n = n + 3
}
{ b11_has_disc(Invisibility) and b11_has_disc(Huntmastery) and b11_has_disc(Pathsmanship):
    ~ n = n + 3
}
{ b11_has_disc(PsiSurge) and b11_has_disc(PsiScreen) and b11_has_disc(Nexus) and b11_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b11_apply_circle_end() ===
{ b11_circle_applied != 0:
    ~ return 0
}
~ temp b = b11_circle_end()
{ b > 0:
    ~ lw_end_max = lw_end_max + b
    ~ lw_end = lw_end + b
    ~ b11_circle_applied = b
}
~ return b

=== function b11_revert_circle_end() ===
{ b11_circle_applied == 0:
    ~ return 0
}
~ lw_end_max = lw_end_max - b11_circle_applied
~ lw_end = lw_end - b11_circle_applied
{ lw_end < 1:
    ~ lw_end = 1
}
~ b11_circle_applied = 0
~ return 1

=== function b11_has_fire() ===
{ b11_has_disc(Weaponmastery) and b11_has_disc(Huntmastery):
    ~ return 1
}
~ return 0

=== function b11_has_solaris() ===
{ b11_has_disc(Invisibility) and b11_has_disc(Huntmastery) and b11_has_disc(Pathsmanship):
    ~ return 1
}
~ return 0

=== function b11_has_spirit() ===
{ b11_has_disc(PsiSurge) and b11_has_disc(PsiScreen) and b11_has_disc(Nexus) and b11_has_disc(Divination):
    ~ return 1
}
~ return 0

=== function b11_is_primate() ===
{ LIST_COUNT(magnakai) >= 4:
    ~ return 1
}
~ return 0

=== function b11_is_tutelary() ===
{ LIST_COUNT(magnakai) >= 5:
    ~ return 1
}
~ return 0

// R1: live (117/228 Hunt+Principalin gates); ladder parity otherwise.
=== function b11_is_principalin() ===
{ LIST_COUNT(magnakai) >= 6:
    ~ return 1
}
~ return 0

// R1: Fireseed possession (count >0; gates 272/331 Throw).
=== function b11_has_fireseed() ===
{ b11_fireseeds > 0:
    ~ return 1
}
~ return 0

// ---------- P2: weapons/light/stash helpers ----------

// Parity-only: 1H check unused in B11 sections (toolkit covers armed/unarmed; kept for engine parity).
=== function b11_has_1h() ===
{ has_sommerswerd() == 1:
    ~ return 1
}
// R1: Vashna 0-safe ungranted counts 1-hand (Dagger; B10-P21 pattern)
{ b11_has_vashna == 1:
    ~ return 1
}
{ weapons ? Axe or weapons ? Sword or weapons ? Dagger or weapons ? Mace or weapons ? Warhammer or weapons ? BoneSword:
    ~ return 1
}
~ return 0

=== function b11_wm_has_melee() ===
{ has_sommerswerd() == 1 and b11_no_sword == 0:
    { b11_wm ? WMSword or b11_wm ? WMBroadsword:
        ~ return 1
    }
    ~ return 0
}
{ b11_wm ? WMAxe and weapons ? Axe:
    ~ return 1
}
{ b11_wm ? WMSword and weapons ? Sword:
    ~ return 1
}
{ b11_wm ? WMSword and weapons ? BoneSword:
    ~ return 1
}
{ b11_wm ? WMDagger and weapons ? Dagger:
    ~ return 1
}
// R1: Vashna 0-safe ungranted counts Dagger for WM (B10-P21 pattern)
{ b11_wm ? WMDagger and b11_has_vashna == 1:
    ~ return 1
}
{ b11_wm ? WMMace and weapons ? Mace:
    ~ return 1
}
{ b11_wm ? WMQuarterstaff and weapons ? Quarterstaff:
    ~ return 1
}
{ b11_wm ? WMSpear and weapons ? Spear:
    ~ return 1
}
{ b11_wm ? WMWarhammer and weapons ? Warhammer:
    ~ return 1
}
{ b11_wm ? WMBroadsword and weapons ? Broadsword:
    ~ return 1
}
// R1: Ironheart counts Broadsword for WM (Special-slot, Broadsword-only, not WMSword; stacks with 204 +8).
{ b11_has_ironheart == 1 and b11_wm ? WMBroadsword:
    ~ return 1
}
{ (b11_wm ? WMSword or b11_wm ? WMBroadsword) and has_sommerswerd() == 1 and b11_no_sword == 0:
    ~ return 1
}
~ return 0

=== function b11_bonus_weaponmastery() ===
{ b11_has_disc(Weaponmastery) == 0:
    ~ return 0
}
{ b11_mind_combat == 1:
    ~ return 0
}
{ b11_force_unarmed == 1:
    ~ return 0
}
{ b11_wm_has_melee() == 1:
    // P5: Scion-kai +4 mastered (was flat +3, imprvdsc)
    { b11_is_scion() == 1:
        ~ return 4
    }
    ~ return 3
}
~ return 0

// ---------- P1: Psi-surge / Mindblast (+4/-2 vs +2 free, exclusive) ----------

=== function b11_bonus_psi(immune_mb) ===
{ b11_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b11_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b11_psi_immune == 0:
    { lw_end > 6:
        ~ return 4 * b11_psychic_mult
    }
    ~ return 0
}
{ immune_mb == 0 and b11_psi_immune == 1:
    ~ return 2 * b11_psychic_mult
}
{ immune_mb == 0 and b11_psi_immune == 0:
    { lw_end > 6:
        ~ return 4 * b11_psychic_mult
    }
    ~ return 2 * b11_psychic_mult
}
~ return 0

=== function b11_psi_active(immune_mb) ===
{ b11_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b11_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b11_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
{ immune_mb == 0 and b11_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 0 and b11_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
~ return 0

// ---------- P1: effective CS (toolkit base + WM + Psi + circles - suppressions) ----------

=== function b11_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
{ b11_no_shield == 1 and special ? Shield:
    ~ cs = cs - 2
}
{ b11_no_sword == 1 and has_sommerswerd() == 1 and suppress_unarmed == 0:
    ~ cs = cs - 8
}
// R1: Vashna 0-safe ungranted armed (cancel toolkit -4 when Vashna-only; B10-P21 pattern)
{ b11_has_vashna == 1 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// R2: Ironheart armed (cancel toolkit -4 when Ironheart-only; Special-slot Broadsword, mirrors Vashna)
{ b11_has_ironheart == 1 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
{ b11_force_unarmed == 1:
    { has_sommerswerd() == 1 and b11_no_sword == 0 and suppress_unarmed == 0:
        ~ cs = cs - 8
    }
    { LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1 or special ? MagicSpear or b11_has_vashna == 1 or b11_has_ironheart == 1:
        ~ cs = cs - 4
    }
}
~ cs = cs + b11_bonus_weaponmastery()
~ cs = cs + b11_bonus_psi(immune_mb)
~ cs = cs + b11_circle_cs()
~ cs = cs + b11_bonus_alether()
// P1: WM gate (fn14 requires Weaponmastery for -2 vs -4; B10-P18 pattern)
// P5: Scion-kai unarmed -1 (Tutelary -2 kept, imprvdsc; toolkit -4 base)
// R1: psi stays active in mind combat (psychic, not Weaponskill; raw bars Weaponskill/Shield/Alether/Somm/armour only, Helm excepted).
{ b11_mind_combat == 0 and b11_is_tutelary() == 1 and b11_has_disc(Weaponmastery) == 1 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and ((LIST_COUNT(weapons) == 0 and b11_has_vashna == 0 and b11_has_ironheart == 0) or b11_force_unarmed == 1): // R1: Vashna 0-safe ungranted armed excludes +2 (forced still +2) + R2 Ironheart armed excludes
    { b11_is_scion() == 1:
        ~ cs = cs + 3
    - else:
        ~ cs = cs + 2
    }
}
~ return cs

// ---------- P1: Bow / ammo (strict held; 0-safe consume) ----------

=== function b11_bow_held() ===
{ b11_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b11_use_arrow() ===
{ b11_arrows > 0:
    ~ b11_arrows = b11_arrows - 1
    ~ return 1
}
~ return 0

=== function b11_bonus_alether() ===
{ b11_alether_active == 1:
    ~ return 2
}
~ return 0

=== function b11_missile_bonus() ===
{ b11_has_disc(Weaponmastery) == 0:
    ~ return 0
}
// P5: Mentora +2 missile stacks with WMBow +3 (imprvdsc; any bow/thrown RNT)
~ temp mb11 = 0
{ b11_wm ? WMBow:
    ~ mb11 = mb11 + 3
}
{ b11_is_mentora() == 1:
    ~ mb11 = mb11 + 2
}
~ return mb11

=== function b11_is_mentora() ===
{ LIST_COUNT(magnakai) >= 7:
    ~ return 1
}
~ return 0

=== function b11_is_scion() ===
{ LIST_COUNT(magnakai) >= 8:
    ~ return 1
}
~ return 0

// Parity-only: Archmaster 9 never reached in B11 (max Scion 8); ladder completeness, B10 precedent.
=== function b11_is_archmaster() ===
{ LIST_COUNT(magnakai) >= 9:
    ~ return 1
}
~ return 0

// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
{ lw_dead == 1:
    // P1: clear flags on entry-dead (parity with other exits; B10-P19 pattern)
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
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
{ b11_unarmed_rounds > 0:
    { round <= b11_unarmed_rounds:
        ~ b11_force_unarmed = 1
    - else:
        ~ b11_force_unarmed = 0
    }
}
{ b11_no_shield_rounds > 0:
    { round <= b11_no_shield_rounds:
        ~ b11_no_shield = 1
    - else:
        ~ b11_no_shield = 0
    }
}
~ ratio = b11_effective_cs(immune_mb) - ecs
~ psi_now = b11_psi_active(immune_mb)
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
{ b11_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b11_venom_mult
}
{ b11_venom_add > 0 and lloss < 999 and lloss > 0:
    ~ lloss = lloss + b11_venom_add
}
{ b11_halve_lloss == 1 and lloss < 999 and lloss > 0: // Parity-only: B10-172 halve LW losses (rounded down; B11 0 setters, dead)
    ~ lloss = INT(lloss / 2)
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b11_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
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
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------


=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    // P1: clear flags on entry-dead (parity with other exits; B10-P19 pattern)
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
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
{ b11_unarmed_rounds > 0:
    { round <= b11_unarmed_rounds:
        ~ b11_force_unarmed = 1
    - else:
        ~ b11_force_unarmed = 0
    }
}
{ b11_no_shield_rounds > 0:
    { round <= b11_no_shield_rounds:
        ~ b11_no_shield = 1
    - else:
        ~ b11_no_shield = 0
    }
}
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b11_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b11_psi_active(immune_mb)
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
{ b11_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b11_venom_mult
}
{ b11_venom_add > 0 and lloss < 999 and lloss > 0:
    ~ lloss = lloss + b11_venom_add
}
{ b11_halve_lloss == 1 and lloss < 999 and lloss > 0: // Parity-only: B10-172 halve LW losses (rounded down; B11 0 setters, dead)
    ~ lloss = INT(lloss / 2)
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
    // P1: display eff+delta (ratio already includes delta; B10-P19 pattern)
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b11_effective_cs(immune_mb)+eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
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
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: capped (timeout after max_rounds) ----------


=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
{ lw_dead == 1:
    // P1: clear flags on entry-dead (parity with other exits; B10-P19 pattern)
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b11_win_rounds = 0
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
{ b11_unarmed_rounds > 0:
    { round <= b11_unarmed_rounds:
        ~ b11_force_unarmed = 1
    - else:
        ~ b11_force_unarmed = 0
    }
}
{ b11_no_shield_rounds > 0:
    { round <= b11_no_shield_rounds:
        ~ b11_no_shield = 1
    - else:
        ~ b11_no_shield = 0
    }
}
~ ratio = b11_effective_cs(immune_mb) - ecs
~ psi_now = b11_psi_active(immune_mb)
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
{ b11_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b11_venom_mult
}
{ b11_venom_add > 0 and lloss < 999 and lloss > 0:
    ~ lloss = lloss + b11_venom_add
}
{ b11_halve_lloss == 1 and lloss < 999 and lloss > 0: // Parity-only: B10-172 halve LW losses (rounded down; B11 0 setters, dead)
    ~ lloss = INT(lloss / 2)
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b11_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b11_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b11_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b11_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b11_win_rounds = round
        ~ clear_potion()
        ~ clear_alether()
        ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b11_psi_immune = 0
        ~ b11_no_shield = 0
        ~ b11_no_sword = 0
        ~ b11_force_unarmed = 0
        ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
        ~ b11_unarmed_rounds = 0
        ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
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



// P5: B6-shape 7-arg (allow/evade unused, B11 thresholds non-evadeable; shared MC parses 7-arg)
=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, threshold) ===
{ lw_dead == 1:
    // P1: clear flags on entry-dead (parity with other exits; B10-P19 pattern)
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b11_win_rounds = 0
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
{ b11_unarmed_rounds > 0:
    { round <= b11_unarmed_rounds:
        ~ b11_force_unarmed = 1
    - else:
        ~ b11_force_unarmed = 0
    }
}
{ b11_no_shield_rounds > 0:
    { round <= b11_no_shield_rounds:
        ~ b11_no_shield = 1
    - else:
        ~ b11_no_shield = 0
    }
}
~ ratio = b11_effective_cs(immune_mb) - ecs
~ psi_now = b11_psi_active(immune_mb)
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
{ b11_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b11_venom_mult
}
{ b11_venom_add > 0 and lloss < 999 and lloss > 0:
    ~ lloss = lloss + b11_venom_add
}
{ b11_halve_lloss == 1 and lloss < 999 and lloss > 0: // Parity-only: B10-172 halve LW losses (rounded down; B11 0 setters, dead)
    ~ lloss = INT(lloss / 2)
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b11_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ eloss >= 999 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b11_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "win"
    ->->
}
{ foe_end <= threshold and eloss < 999 and lw_dead == 0:
    {""}**{name} staggered! (END left: {lw_end})**
    ~ b11_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
    ~ combat_result = "threshold"
    ->->
}
{ lw_dead == 1:
    ~ b11_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b11_alether_active = 0 // P3: Alether one-combat clear parity-only dead-clear (B11 0 setters)
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b11_psi_immune = 0
    ~ b11_no_shield = 0
    ~ b11_no_sword = 0
    ~ b11_force_unarmed = 0
    ~ b11_venom_mult = 0
    ~ b11_venom_add = 0
    ~ b11_mind_combat = 0
    ~ b11_unarmed_rounds = 0
    ~ b11_no_shield_rounds = 0
    ~ b11_psychic_mult = 1 // P1: clear (B10-P20 pattern)
    ~ b11_halve_lloss = 0 // P1: clear (B10-P20 pattern)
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

// ---------- P2: weapons/light/meal/stash helpers ----------

=== function b11_weapons_total() ===
~ return LIST_COUNT(weapons) + b11_has_bow

// Parity-only: weapon strip unused in B11 (no mass-confiscation; 198 manual Backpack-only, stash 0 calls).
=== function b11_remove_one_weapon() ===
{ LIST_COUNT(weapons) == 0 and b11_has_bow == 0 and special ? MagicSpear == 0:
    ~ return 0
}
{ weapons ? Axe and not (b11_has_disc(Weaponmastery) and b11_wm ? WMAxe):
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger and not (b11_has_disc(Weaponmastery) and b11_wm ? WMDagger):
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace and not (b11_has_disc(Weaponmastery) and b11_wm ? WMMace):
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff and not (b11_has_disc(Weaponmastery) and b11_wm ? WMQuarterstaff):
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear and not (b11_has_disc(Weaponmastery) and b11_wm ? WMSpear):
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer and not (b11_has_disc(Weaponmastery) and b11_wm ? WMWarhammer):
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword and not (b11_has_disc(Weaponmastery) and b11_wm ? WMSword):
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword and not (b11_has_disc(Weaponmastery) and b11_wm ? WMBroadsword):
    ~ weapons -= Broadsword
    ~ return 1
}
{ weapons ? BoneSword and not (b11_has_disc(Weaponmastery) and b11_wm ? WMSword):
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
{ b11_has_bow == 1:
    ~ b11_has_bow = 0
    ~ return 1
}
{ special ? MagicSpear:
    ~ special -= MagicSpear
    ~ return 1
}
~ return 0

=== function b11_remove_one_pack_item() ===
~ temp r0 = remove_one_pack_item()
{ r0 == 1:
    ~ return 1
}
{ b11_has_khetu == 1:
    ~ b11_has_khetu = 0
    ~ return 1
}
{ b11_has_haina == 1:
    ~ b11_has_haina = 0
    ~ return 1
}
{ b11_has_fungi == 1:
    ~ b11_has_fungi = 0
    ~ return 1
}
{ b11_has_conch == 1:
    ~ b11_has_conch = 0
    ~ return 1
}
{ b11_has_lantern == 1:
    ~ b11_has_lantern = 0
    ~ return 1
}
{ b11_flask_doses > 0:
    ~ b11_flask_doses = 0
    ~ return 1
}
{ b11_senara_meals > 0:
    ~ b11_senara_meals = b11_senara_meals - 1
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return 0

=== function b11_has_light() ===
{ special ? Firesphere:
    ~ return 1
}
{ b11_has_lantern == 1:
    ~ return 1
}
{ pack ? Torch and pack ? Tinderbox:
    ~ return 1
}
~ return 0

=== function b11_require_meal() ===
{ b11_has_disc(Huntmastery):
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ b11_senara_meals > 0:
    ~ b11_senara_meals = b11_senara_meals - 1
    ~ lw_end = lw_end + 3
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ return 3
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

=== function b11_require_meal_plain() ===
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ b11_senara_meals > 0:
    ~ b11_senara_meals = b11_senara_meals - 1
    ~ lw_end = lw_end + 3
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ return 3
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

=== function b11_add_senara(n) ===
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
~ temp space = 8 - pack_used()
{ space <= 0:
    ~ return 0
}
{ space > n:
    ~ space = n
}
~ b11_senara_meals = b11_senara_meals + space
~ return space

// ---------- P3: meal/heal (Curing tick + Hunt/plain meals + Laumspur +4 + Haina +5 + Flask +4 win-only) ----------
// Toolkit require_meal inert B11 (Herbs/laumspur never granted; Senara via b11_require_meal).
// Toolkit alether_active (+4) never reused B11 (B11 has no Alether; b11_alether_active dummy 0).

// Curing +1 per non-combat section (fought==0 only; dead/full/disc guards).
=== function b11_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b11_has_disc(Curing) == 0:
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

// Laumspur Potion +4 (kit 1 dose Backpack; after-combat only, never pre-combat).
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
// P3: post-combat only (win-only caller gates). Do not offer pre-combat.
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
    {""}**Used Laumspur Potion (+4 END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur Potion] **Keep Laumspur Potion** ->
    ->->

// Haina +5 (74 Backpack 1 slot; after-combat only, single use).
=== function drink_b11_haina() ===
{ lw_dead == 1:
    ~ return 0
}
{ b11_has_haina == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b11_has_haina = 0
~ lw_end = lw_end + 5
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b11_haina ===
// P3: post-combat only (win-only caller gates). Single use.
{ lw_dead == 1:
    ->->
}
{ b11_has_haina == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
+ [Use Haina] **Use Haina** ->
    ~ drink_b11_haina()
    {""}**Used Haina (+5 END). (END: {lw_end})**
    ->->
+ [Keep Haina] **Keep Haina** ->
    ->->

// Flask +4/draught (261 Backpack 1 slot 2 doses; after-combat win-only).
=== function drink_b11_flask() ===
{ lw_dead == 1:
    ~ return 0
}
{ b11_flask_doses <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b11_flask_doses = b11_flask_doses - 1
~ lw_end = lw_end + 4
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b11_flask ===
// P3: post-combat only (win-only caller gates).
{ lw_dead == 1:
    ->->
}
{ b11_flask_doses <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b11_flask_doses <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Flask {b11_flask_doses} doses.**
+ [Drink Flask] **Drink Flask** ->
    ~ drink_b11_flask()
    {""}**Used Flask (+4 END). (END: {lw_end})**
    -> loop
+ [Keep Flask] **Keep Flask** ->
    ->->

// Parity-only: stash/restore defined, 0 section calls in B11 (198 manual, no mass-confiscation to restore).
=== function b11_stash_all() ===
~ b11_stashed_weapons = weapons
~ b11_stashed_pack = pack
~ b11_stashed_special = special
~ b11_stashed_bow = b11_has_bow
~ b11_stashed_arrows = b11_arrows
~ b11_stashed_quiver = b11_has_quiver
~ b11_stashed_khetu = b11_has_khetu
~ b11_stashed_haina = b11_has_haina
~ b11_stashed_fungi = b11_has_fungi
~ b11_stashed_conch = b11_has_conch
~ b11_stashed_lantern = b11_has_lantern
~ b11_stashed_flask = b11_flask_doses
~ b11_stashed_senara = b11_senara_meals
~ b11_stashed_charm = b11_has_charm
~ b11_stashed_rod = b11_has_rod
~ b11_stashed_seal = b11_has_seal
~ b11_stashed_ironheart = b11_has_ironheart
~ b11_stashed_psychic = b11_has_psychic_ring
~ b11_stashed_grey = b11_has_grey_ring
~ b11_stashed_vashna = b11_has_vashna
~ return 1

=== function b11_restore_all() ===
~ weapons = weapons + b11_stashed_weapons
~ pack = pack + b11_stashed_pack
~ special = special + b11_stashed_special
{ b11_stashed_bow == 1:
    ~ b11_has_bow = 1
}
~ b11_arrows = b11_arrows + b11_stashed_arrows
{ b11_stashed_quiver == 1:
    ~ b11_has_quiver = 1
}
{ b11_stashed_khetu == 1:
    ~ b11_has_khetu = 1
}
{ b11_stashed_haina == 1:
    ~ b11_has_haina = 1
}
{ b11_stashed_fungi == 1:
    ~ b11_has_fungi = 1
}
{ b11_stashed_conch == 1:
    ~ b11_has_conch = 1
}
{ b11_stashed_lantern == 1:
    ~ b11_has_lantern = 1
}
~ b11_flask_doses = b11_flask_doses + b11_stashed_flask
~ b11_senara_meals = b11_senara_meals + b11_stashed_senara
{ b11_stashed_charm == 1:
    ~ b11_has_charm = 1
}
{ b11_stashed_rod == 1:
    ~ b11_has_rod = 1
}
{ b11_stashed_seal == 1:
    ~ b11_has_seal = 1
}
{ b11_stashed_ironheart == 1:
    ~ b11_has_ironheart = 1
}
{ b11_stashed_psychic == 1:
    ~ b11_has_psychic_ring = 1
}
{ b11_stashed_grey == 1:
    ~ b11_has_grey_ring = 1
}
{ b11_stashed_vashna == 1:
    ~ b11_has_vashna = 1
}
~ b11_stashed_weapons = ()
~ b11_stashed_pack = ()
~ b11_stashed_special = ()
~ b11_stashed_bow = 0
~ b11_stashed_arrows = 0
~ b11_stashed_quiver = 0
~ b11_stashed_khetu = 0
~ b11_stashed_haina = 0
~ b11_stashed_fungi = 0
~ b11_stashed_conch = 0
~ b11_stashed_lantern = 0
~ b11_stashed_flask = 0
~ b11_stashed_senara = 0
~ b11_stashed_charm = 0
~ b11_stashed_rod = 0
~ b11_stashed_seal = 0
~ b11_stashed_ironheart = 0
~ b11_stashed_psychic = 0
~ b11_stashed_grey = 0
~ b11_stashed_vashna = 0
~ return 1

=== b11_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b11_weapons_total() < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b11_weapons_total() >= 2 and b11_has_bow == 1 } [Swap Bow] **Swap Bow** ->
    ~ b11_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

=== b11_offer_bow ===
{ lw_dead == 1:
    ->->
}
{ b11_has_bow == 1:
    ->->
}
+ { b11_weapons_total() < 2 } [Take Bow] **Take Bow** ->
    ~ b11_has_bow = 1
    {""}**Took Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ b11_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ b11_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ b11_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ b11_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ b11_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ b11_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ b11_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ b11_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b11_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ b11_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ [Leave Bow] **Leave Bow** ->
    ->->

// ---------- P4: wizard helpers (rules-only, engine untouched) ----------
// page param unused (parity: paged UI passes current page but undo is global count-based).
=== function b11_can_undo(page) ===
{ LIST_COUNT(magnakai) == 0:
    ~ return 0
}
{ LIST_COUNT(magnakai) >= 8:
    ~ return 0
}
~ return 1

=== b11_learn(d) ===
~ temp n = LIST_COUNT(magnakai)
{ n == 0:
    ~ b11_undo1 = d
}
{ n == 1:
    ~ b11_undo2 = d
}
{ n == 2:
    ~ b11_undo3 = d
}
{ n == 3:
    ~ b11_undo4 = d
}
{ n == 4:
    ~ b11_undo5 = d
}
{ n == 5:
    ~ b11_undo6 = d
}
{ n == 6:
    ~ b11_undo7 = d
}
{ n == 7:
    ~ b11_undo8 = d
}
~ magnakai += d
->->

=== b11_undo_last_pick ===
~ temp n = LIST_COUNT(magnakai)
{ n == 8:
    ~ magnakai -= b11_undo8
    ~ b11_undo8 = ()
}
{ n == 7:
    ~ magnakai -= b11_undo7
    ~ b11_undo7 = ()
}
{ n == 6:
    ~ magnakai -= b11_undo6
    ~ b11_undo6 = ()
}
{ n == 5:
    ~ magnakai -= b11_undo5
    ~ b11_undo5 = ()
}
{ n == 4:
    ~ magnakai -= b11_undo4
    ~ b11_undo4 = ()
}
{ n == 3:
    ~ magnakai -= b11_undo3
    ~ b11_undo3 = ()
}
{ n == 2:
    ~ magnakai -= b11_undo2
    ~ b11_undo2 = ()
}
{ n == 1:
    ~ magnakai -= b11_undo1
    ~ b11_undo1 = ()
}
->->

// page param unused (parity: paged UI passes current page but undo is global count-based).
=== function b11_wm_can_undo(page) ===
{ LIST_COUNT(b11_wm) == 0:
    ~ return 0
}
{ LIST_COUNT(b11_wm) >= 8:
    ~ return 0
}
~ return 1

=== b11_wm_learn(w) ===
~ temp n = LIST_COUNT(b11_wm)
{ n == 0:
    ~ b11_wm_undo1 = w
}
{ n == 1:
    ~ b11_wm_undo2 = w
}
{ n == 2:
    ~ b11_wm_undo3 = w
}
{ n == 3:
    ~ b11_wm_undo4 = w
}
{ n == 4:
    ~ b11_wm_undo5 = w
}
{ n == 5:
    ~ b11_wm_undo6 = w
}
{ n == 6:
    ~ b11_wm_undo7 = w
}
{ n == 7:
    ~ b11_wm_undo8 = w
}
~ b11_wm += w
->->

=== b11_wm_undo_last_pick ===
~ temp n = LIST_COUNT(b11_wm)
{ n == 8:
    ~ b11_wm -= b11_wm_undo8
    ~ b11_wm_undo8 = ()
}
{ n == 7:
    ~ b11_wm -= b11_wm_undo7
    ~ b11_wm_undo7 = ()
}
{ n == 6:
    ~ b11_wm -= b11_wm_undo6
    ~ b11_wm_undo6 = ()
}
{ n == 5:
    ~ b11_wm -= b11_wm_undo5
    ~ b11_wm_undo5 = ()
}
{ n == 4:
    ~ b11_wm -= b11_wm_undo4
    ~ b11_wm_undo4 = ()
}
{ n == 3:
    ~ b11_wm -= b11_wm_undo3
    ~ b11_wm_undo3 = ()
}
{ n == 2:
    ~ b11_wm -= b11_wm_undo2
    ~ b11_wm_undo2 = ()
}
{ n == 1:
    ~ b11_wm -= b11_wm_undo1
    ~ b11_wm_undo1 = ()
}
->->

=== function b11_can_take_bow() ===
{ b11_bow_held() == 1:
    ~ return 0
}
{ b11_weapons_total() >= 2:
    ~ return 0
}
~ return 1

// ---------- P4: character creation (New 3/Superior + WM 3 + kit 6/9, Veteran 8/Scion + WM 8 + carry) ----------
// Ranks: Superior 3 (New) -> Primate 4 -> Tutelary 5 -> Principalin 6 -> Mentora 7 -> Scion-kai 8 (B11 Veteran from B10, +1 per Magnakai book).
// New: RNT CS/END/gold + pick 3/10 + WM 3/9 + kit 6/9 (Sword/Bow/Quiver6/Rope/Laumspur1/Lantern/Mace/Meals3/Dagger) + 2 Meals free + circles + Map/Backpack free.
// Veteran: CS/END steppers + carried Gold 0-50 (no pouch, no safekeeping) + discard Kai + pick 8 fresh + WM 8 + weapons 2 + Bow/Quiver6 + Sommerswerd/Firesphere/Shield/SilverHelm + Backpack/Rope/Laumspur1/Lantern/Meals pack-aware + circles + Map.
// Limits: 2 Weapons incl Bow, 8 Backpack incl Meals/Senara, 50GC pouch, Quiver pocket-Special. Hunt skip via b11_require_meal, not toolkit.
=== new_character ===
-> choose_path ->
->->

=== choose_path ===
{""}**New hero or Veteran hero from Book 10?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran from Book 10: manual carryover, 8 Magnakai fresh (Kai discarded), WM 8, steppers, toggles.
// Ranges: CS 10-19, END base 20-29, Gold carried 0-50 (no pouch). Rank Scion-kai.
=== veteran_character ===
~ disciplines = ()
~ magnakai = ()
~ b11_wm = ()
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
~ b11_undo1 = ()
~ b11_undo2 = ()
~ b11_undo3 = ()
~ b11_undo4 = ()
~ b11_undo5 = ()
~ b11_undo6 = ()
~ b11_undo7 = ()
~ b11_undo8 = ()
~ b11_wm_undo1 = ()
~ b11_wm_undo2 = ()
~ b11_wm_undo3 = ()
~ b11_wm_undo4 = ()
~ b11_wm_undo5 = ()
~ b11_wm_undo6 = ()
~ b11_wm_undo7 = ()
~ b11_wm_undo8 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b11_has_bow = 0
~ b11_arrows = 0
~ b11_psi_immune = 0
~ b11_no_shield = 0
~ b11_no_sword = 0
~ b11_force_unarmed = 0
~ b11_venom_mult = 0
~ b11_venom_add = 0
~ b11_mind_combat = 0
~ b11_win_rounds = 0
~ b11_unarmed_rounds = 0
~ b11_no_shield_rounds = 0
~ b11_psychic_mult = 1
~ b11_halve_lloss = 0
~ b11_circle_applied = 0
~ b11_alether_active = 0
~ b11_has_khetu = 0
~ b11_has_haina = 0
~ b11_has_fungi = 0
~ b11_has_conch = 0
~ b11_has_lantern = 0
~ b11_flask_doses = 0
~ b11_senara_meals = 0
~ b11_has_charm = 0
~ b11_has_rod = 0
~ b11_has_seal = 0
~ b11_has_quiver = 0
~ b11_has_ironheart = 0
~ b11_has_psychic_ring = 0
~ b11_has_grey_ring = 0
~ b11_has_vashna = 0
~ b11_fireseeds = 0
~ b11_baylon_visited = 0
~ b11_stashed_bow = 0
~ b11_stashed_arrows = 0
~ b11_stashed_quiver = 0
~ b11_stashed_khetu = 0
~ b11_stashed_haina = 0
~ b11_stashed_fungi = 0
~ b11_stashed_conch = 0
~ b11_stashed_lantern = 0
~ b11_stashed_flask = 0
~ b11_stashed_senara = 0
~ b11_stashed_charm = 0
~ b11_stashed_rod = 0
~ b11_stashed_seal = 0
~ b11_stashed_ironheart = 0
~ b11_stashed_psychic = 0
~ b11_stashed_grey = 0
~ b11_stashed_vashna = 0
~ b11_stashed_weapons = ()
~ b11_stashed_pack = ()
~ b11_stashed_special = ()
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
{""}**Veteran: set carried Gold {gold} (0-50, no pouch).**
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
+ [Keep Gold] **Keep Gold** -> vet_disc
+ [Back] **Back** -> vet_end
- (vet_disc)
{ LIST_COUNT(magnakai) >= 8:
    -> vet_disc_review
}
~ b11_revert_circle_end()
// R1: clear stale WM when Weaponmastery absent (Back/Undo paths).
{ b11_has_disc(Weaponmastery) == 0:
    ~ b11_wm = ()
    ~ b11_wm_undo1 = ()
    ~ b11_wm_undo2 = ()
    ~ b11_wm_undo3 = ()
    ~ b11_wm_undo4 = ()
    ~ b11_wm_undo5 = ()
    ~ b11_wm_undo6 = ()
    ~ b11_wm_undo7 = ()
    ~ b11_wm_undo8 = ()
}
{""}**Veteran: choose 8 Magnakai (fresh, Kai discarded, +1 bonus). ({8 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b11_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b11_learn(Weaponmastery) -> vet_disc
+ { page == 0 and not b11_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b11_learn(AnimalControl) -> vet_disc
+ { page == 0 and not b11_has_disc(Curing) } [Curing] **Curing** -> b11_learn(Curing) -> vet_disc
+ { page == 0 and not b11_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b11_learn(Invisibility) -> vet_disc
+ { page == 0 and not b11_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b11_learn(Huntmastery) -> vet_disc
+ { page == 1 and not b11_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b11_learn(Pathsmanship) -> vet_disc
+ { page == 1 and not b11_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b11_learn(PsiSurge) -> vet_disc
+ { page == 1 and not b11_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b11_learn(PsiScreen) -> vet_disc
+ { page == 1 and not b11_has_disc(Nexus) } [Nexus] **Nexus** -> b11_learn(Nexus) -> vet_disc
+ { page == 1 and not b11_has_disc(Divination) } [Divination] **Divination** -> b11_learn(Divination) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b11_can_undo(page) == 1 } [Undo last] **Undo last** -> b11_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 8: {magnakai}. Kai discarded.**
+ [Keep 8] **Keep 8** -> vet_wm_check
+ [Undo last] **Undo last** -> b11_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_wm_check)
{ b11_has_disc(Weaponmastery):
    -> vet_wm_pick
- else:
    ~ b11_wm = ()
    ~ b11_wm_undo1 = ()
    ~ b11_wm_undo2 = ()
    ~ b11_wm_undo3 = ()
    ~ b11_wm_undo4 = ()
    ~ b11_wm_undo5 = ()
    ~ b11_wm_undo6 = ()
    ~ b11_wm_undo7 = ()
    ~ b11_wm_undo8 = ()
    -> vet_weapons
}
- (vet_wm_pick)
{ LIST_COUNT(b11_wm) >= 8:
    -> vet_wm_review
}
{""}**Weaponmastery: choose 8 weapons. ({8 - LIST_COUNT(b11_wm)} left.) Picked: {b11_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b11_wm ? WMAxe) } [Axe] **Axe** -> b11_wm_learn(WMAxe) -> vet_wm_pick
+ { wm_page == 0 and not (b11_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b11_wm_learn(WMSword) -> vet_wm_pick
+ { wm_page == 0 and not (b11_wm ? WMDagger) } [Dagger] **Dagger** -> b11_wm_learn(WMDagger) -> vet_wm_pick
+ { wm_page == 0 and not (b11_wm ? WMMace) } [Mace] **Mace** -> b11_wm_learn(WMMace) -> vet_wm_pick
+ { wm_page == 0 and not (b11_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b11_wm_learn(WMQuarterstaff) -> vet_wm_pick
+ { wm_page == 1 and not (b11_wm ? WMSpear) } [Spear] **Spear** -> b11_wm_learn(WMSpear) -> vet_wm_pick
+ { wm_page == 1 and not (b11_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b11_wm_learn(WMWarhammer) -> vet_wm_pick
+ { wm_page == 1 and not (b11_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b11_wm_learn(WMBroadsword) -> vet_wm_pick
+ { wm_page == 1 and not (b11_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b11_wm_learn(WMBow) -> vet_wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_wm_pick
+ { b11_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b11_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_wm_review)
{""}**Weaponmastery 8: {b11_wm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b11_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons (Bow counts). ({weapons} Bow {b11_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b11_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b11_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b11_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b11_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b11_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b11_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b11_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b11_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b11_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
+ { b11_has_bow == 1 or b11_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b11_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b11_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{ b11_weapons_total() == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b11_has_quiver = 1
    ~ b11_arrows = 6
    -> vet_special_sword
+ [No Quiver] **No Quiver** ->
    ~ b11_has_quiver = 0
    ~ b11_arrows = 0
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
    -> vet_special_helm
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_special_helm
+ [Back] **Back** -> vet_special_fire
- (vet_special_helm)
{""}**Veteran: carry Silver Helm? (+2 CS)**
+ [Yes Silver Helm] **Yes Silver Helm** ->
    ~ special += SilverHelm
    -> vet_pack
+ [No Silver Helm] **No Silver Helm** ->
    ~ special -= SilverHelm
    -> vet_pack
+ [Back] **Back** -> vet_special_shield
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_pack_rope
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b11_has_lantern = 0
    -> vet_fireseed
+ [Back] **Back** -> vet_special_helm
- (vet_pack_rope)
{""}**Veteran: carry Rope? (Backpack)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Rope] **Yes Rope** ->
    ~ add_pack(Rope)
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack
- (vet_pack_laumspur)
{""}**Veteran: carry Laumspur Potion? (Backpack 1 dose +4)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Laumspur] **Yes Laumspur** ->
    ~ add_laumspur_potion(1)
    -> vet_pack_lantern
+ [No Laumspur] **No Laumspur** ->
    -> vet_pack_lantern
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_lantern)
{""}**Veteran: carry Lantern? (Backpack, light)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Lantern] **Yes Lantern** ->
    ~ b11_has_lantern = 1
    -> vet_fireseed
+ [No Lantern] **No Lantern** ->
    ~ b11_has_lantern = 0
    -> vet_fireseed
+ [Back] **Back** -> vet_pack_laumspur
- (vet_fireseed)
{""}**Veteran: carry Fireseed? (pocket-Special, 272/331 throw)**
+ [Yes Fireseed] **Yes Fireseed** ->
    ~ b11_fireseeds = 1
    -> vet_meals
+ [No Fireseed] **No Fireseed** ->
    ~ b11_fireseeds = 0
    -> vet_meals
+ [Back] **Back** -> vet_pack_lantern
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
+ [Back] **Back** -> vet_fireseed
- (vet_meals_nopack)
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_fireseed
- (vet_review)
~ b11_revert_circle_end()
~ b11_apply_circle_end()
{""}**Veteran hero ready. Magnakai: {magnakai}. WM {b11_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Weapons {weapons}. Bow {b11_has_bow}. Arrows {b11_arrows}. Rope {pack}. Laumspur {laumspur_potion}. Lantern {b11_has_lantern}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Rank Scion-kai. Kai discarded.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b11_has_bow}, Arrows {b11_arrows}.**
{""}**Magnakai: {magnakai}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
~ disciplines = ()
~ magnakai = ()
~ b11_wm = ()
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
~ b11_undo1 = ()
~ b11_undo2 = ()
~ b11_undo3 = ()
~ b11_undo4 = ()
~ b11_undo5 = ()
~ b11_undo6 = ()
~ b11_undo7 = ()
~ b11_undo8 = ()
~ b11_wm_undo1 = ()
~ b11_wm_undo2 = ()
~ b11_wm_undo3 = ()
~ b11_wm_undo4 = ()
~ b11_wm_undo5 = ()
~ b11_wm_undo6 = ()
~ b11_wm_undo7 = ()
~ b11_wm_undo8 = ()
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
~ b11_has_bow = 0
~ b11_arrows = 0
~ b11_psi_immune = 0
~ b11_no_shield = 0
~ b11_no_sword = 0
~ b11_force_unarmed = 0
~ b11_venom_mult = 0
~ b11_venom_add = 0
~ b11_mind_combat = 0
~ b11_win_rounds = 0
~ b11_unarmed_rounds = 0
~ b11_no_shield_rounds = 0
~ b11_psychic_mult = 1
~ b11_halve_lloss = 0
~ b11_circle_applied = 0
~ b11_alether_active = 0
~ b11_has_khetu = 0
~ b11_has_haina = 0
~ b11_has_fungi = 0
~ b11_has_conch = 0
~ b11_has_lantern = 0
~ b11_flask_doses = 0
~ b11_senara_meals = 0
~ b11_has_charm = 0
~ b11_has_rod = 0
~ b11_has_seal = 0
~ b11_has_quiver = 0
~ b11_has_ironheart = 0
~ b11_has_psychic_ring = 0
~ b11_has_grey_ring = 0
~ b11_has_vashna = 0
~ b11_fireseeds = 0
~ b11_baylon_visited = 0
~ b11_stashed_bow = 0
~ b11_stashed_arrows = 0
~ b11_stashed_quiver = 0
~ b11_stashed_khetu = 0
~ b11_stashed_haina = 0
~ b11_stashed_fungi = 0
~ b11_stashed_conch = 0
~ b11_stashed_lantern = 0
~ b11_stashed_flask = 0
~ b11_stashed_senara = 0
~ b11_stashed_charm = 0
~ b11_stashed_rod = 0
~ b11_stashed_seal = 0
~ b11_stashed_ironheart = 0
~ b11_stashed_psychic = 0
~ b11_stashed_grey = 0
~ b11_stashed_vashna = 0
~ b11_stashed_weapons = ()
~ b11_stashed_pack = ()
~ b11_stashed_special = ()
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
// R1: clear stale WM when Weaponmastery absent (Back/Undo paths).
{ b11_has_disc(Weaponmastery) == 0:
    ~ b11_wm = ()
    ~ b11_wm_undo1 = ()
    ~ b11_wm_undo2 = ()
    ~ b11_wm_undo3 = ()
    ~ b11_wm_undo4 = ()
    ~ b11_wm_undo5 = ()
    ~ b11_wm_undo6 = ()
    ~ b11_wm_undo7 = ()
    ~ b11_wm_undo8 = ()
}
{""}**Choose 3 Magnakai Disciplines. ({3 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b11_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b11_learn(Weaponmastery) -> pick
+ { page == 0 and not b11_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b11_learn(AnimalControl) -> pick
+ { page == 0 and not b11_has_disc(Curing) } [Curing] **Curing** -> b11_learn(Curing) -> pick
+ { page == 0 and not b11_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b11_learn(Invisibility) -> pick
+ { page == 0 and not b11_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b11_learn(Huntmastery) -> pick
+ { page == 1 and not b11_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b11_learn(Pathsmanship) -> pick
+ { page == 1 and not b11_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b11_learn(PsiSurge) -> pick
+ { page == 1 and not b11_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b11_learn(PsiScreen) -> pick
+ { page == 1 and not b11_has_disc(Nexus) } [Nexus] **Nexus** -> b11_learn(Nexus) -> pick
+ { page == 1 and not b11_has_disc(Divination) } [Divination] **Divination** -> b11_learn(Divination) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b11_can_undo(page) == 1 } [Undo last] **Undo last** -> b11_undo_last_pick -> pick
- (review)
{""}**Picked 3: {magnakai}.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b11_undo_last_pick -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b11_has_disc(Weaponmastery):
    -> wm_pick
- else:
    ~ b11_wm = ()
    ~ b11_wm_undo1 = ()
    ~ b11_wm_undo2 = ()
    ~ b11_wm_undo3 = ()
    ~ b11_wm_undo4 = ()
    ~ b11_wm_undo5 = ()
    ~ b11_wm_undo6 = ()
    ~ b11_wm_undo7 = ()
    ~ b11_wm_undo8 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b11_wm) >= 3:
    -> wm_review
}
{""}**Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b11_wm)} left.) Picked: {b11_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b11_wm ? WMAxe) } [Axe] **Axe** -> b11_wm_learn(WMAxe) -> wm_pick
+ { wm_page == 0 and not (b11_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b11_wm_learn(WMSword) -> wm_pick
+ { wm_page == 0 and not (b11_wm ? WMDagger) } [Dagger] **Dagger** -> b11_wm_learn(WMDagger) -> wm_pick
+ { wm_page == 0 and not (b11_wm ? WMMace) } [Mace] **Mace** -> b11_wm_learn(WMMace) -> wm_pick
+ { wm_page == 0 and not (b11_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b11_wm_learn(WMQuarterstaff) -> wm_pick
+ { wm_page == 1 and not (b11_wm ? WMSpear) } [Spear] **Spear** -> b11_wm_learn(WMSpear) -> wm_pick
+ { wm_page == 1 and not (b11_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b11_wm_learn(WMWarhammer) -> wm_pick
+ { wm_page == 1 and not (b11_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b11_wm_learn(WMBroadsword) -> wm_pick
+ { wm_page == 1 and not (b11_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b11_wm_learn(WMBow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b11_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b11_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Weaponmastery 3: {b11_wm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b11_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b11_revert_circle_end()
~ weapons = ()
~ pack = ()
~ meals = 2
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b11_has_bow = 0
~ b11_arrows = 0
~ b11_has_quiver = 0
~ b11_alether_active = 0
~ b11_has_khetu = 0
~ b11_has_haina = 0
~ b11_has_fungi = 0
~ b11_has_conch = 0
~ b11_has_lantern = 0
~ b11_flask_doses = 0
~ b11_senara_meals = 0
~ b11_has_charm = 0
~ b11_has_rod = 0
~ b11_has_seal = 0
~ b11_has_ironheart = 0
~ b11_has_psychic_ring = 0
~ b11_has_grey_ring = 0
~ b11_has_vashna = 0
~ b11_fireseeds = 0
~ b11_baylon_visited = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 6:
    -> armoury_done
}
{""}**Outfitting: take up to 6 ({6 - kit_picks} left). Weapons {weapons}. Bow {b11_has_bow}. Arrows {b11_arrows}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) and b11_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b11_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b11_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) and b11_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Dagger) and b11_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b11_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b11_has_quiver = 1
    ~ b11_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and pack ? Rope == 0 and pack_used() + 1 <= 8 } [Rope] **Rope** ->
    ~ add_pack(Rope)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and laumspur_potion == 0 and pack_used() + 1 <= 8 } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur_potion(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and b11_has_lantern == 0 and pack_used() + 1 <= 8 } [Lantern] **Lantern** ->
    ~ b11_has_lantern = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and meals == 2 and pack_used() + 3 <= 8 } [3 Meals] **3 Meals** ->
    ~ add_meals(3)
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
{ b11_has_bow == 1 and b11_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ b11_revert_circle_end()
~ b11_apply_circle_end()
{""}**Outfitting done. You keep a Backpack with 2 Meals and a Map. Rank Kai Master Superior.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b11_has_bow}, Arrows {b11_arrows}.**
{""}**Magnakai: {magnakai}. WM {b11_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 6} [Back to outfitting] **Back to outfitting** -> armoury_pick
+ {kit_picks > 0} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
