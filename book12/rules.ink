// rules.ink - Book 12 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0: header-only scaffold (Magnakai LIST + trivial compile-safe stubs).
// P1: real combat (B11-pattern re-derived for B12: combat/temp/win_branch) + b12_effective_cs (Weaponmastery+3/Psi/circles gates) + Bow RNT helper + Fire/Light/Solaris/Spirit hooks + venom-add/flat/ignore/no-damage/permanent-loss flags + Helshezag/Vashna plumbing. P0 pack/wizard kept.
// Real mechanics arrive with ports (P1 combat/RNT, P4 creation wizards).
// P2: inventory core (pack 8 incl Meals/Gnallia/VAR slots + weapons 2 incl Bow + Special pocket flags abstracting 12 + Gold 50 pouch + Kika side-pouch/stake) + takes/gates incl Helshezag/Vashna/Adgana-dose/wearables. Meal-consumption/Hunt/starve logic + Curing tick + heal offers remain P3 (P2 wires meal gate structure only).
// P3 (logical-P4 wizards): meal/heal (Curing tick + Hunt/plain require_meal incl Gnallia +2 fallback + Laumspur +4 win-only offer) + wizards (New 3/Superior + WM 3 + kit 6-of-11 incl 4-Meals entry + Quarterstaff/Axe, Veteran 9/Archmaster + WM 9 + carry, paged <=8, 9-deep undo). P5 danger section-side in enrich_p5 + Archmaster imprvdsc combat effects below (Psi-surge +6/-1/MB+3, Curing +20 once).

// P0: Magnakai disciplines (Kai-10 mastered, engine Disciplines untouched).
LIST Magnakai = Weaponmastery, AnimalControl, Curing, Invisibility, Huntmastery, Pathsmanship, PsiSurge, PsiScreen, Nexus, Divination
VAR magnakai = ()

=== function b12_has_disc(d) ===
~ return magnakai ? d

// P0/P2: multi-slot pack (toolkit calls pack_used/add_pack; pack LIST + meals + Gnallia + P2 VAR slots = 8).
=== function pack_used() ===
// P2: multi-slot count (cap 8 enforced at takes).
~ temp n12p = LIST_COUNT(pack) + meals + b12_gnallia_meals
{ b12_has_tobacco == 1:
    ~ n12p = n12p + 1
}
{ b12_has_wine == 1:
    ~ n12p = n12p + 1
}
{ b12_has_pipe == 1:
    ~ n12p = n12p + 1
}
{ b12_has_iron_key == 1:
    ~ n12p = n12p + 1
}
{ b12_has_blanket == 1:
    ~ n12p = n12p + 1
}
{ b12_has_black_key == 1:
    ~ n12p = n12p + 1
}
{ b12_has_black_cube == 1:
    ~ n12p = n12p + 1
}
{ b12_has_whip == 1:
    ~ n12p = n12p + 1
}
{ b12_has_lantern == 1:
    ~ n12p = n12p + 1
}
~ return n12p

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
LIST B12WM = WMAxe, WMSword, WMDagger, WMMace, WMQuarterstaff, WMSpear, WMWarhammer, WMBroadsword, WMBow
VAR b12_wm = ()

// P3: wizard undo stacks (9-deep: New 3 + Veteran 9 Magnakai/WM).
VAR b12_undo1 = ()
VAR b12_undo2 = ()
VAR b12_undo3 = ()
VAR b12_undo4 = ()
VAR b12_undo5 = ()
VAR b12_undo6 = ()
VAR b12_undo7 = ()
VAR b12_undo8 = ()
VAR b12_undo9 = ()
VAR b12_wm_undo1 = ()
VAR b12_wm_undo2 = ()
VAR b12_wm_undo3 = ()
VAR b12_wm_undo4 = ()
VAR b12_wm_undo5 = ()
VAR b12_wm_undo6 = ()
VAR b12_wm_undo7 = ()
VAR b12_wm_undo8 = ()
VAR b12_wm_undo9 = ()

// P1: state (Bow/ammo + combat flags + timed + circles + Darklord blades).
VAR b12_has_bow = 0
VAR b12_arrows = 0
VAR b12_psi_immune = 0
VAR b12_curing20_used = 0 // P5: Archmaster Curing once-per-book flag (imprvdsc restore20/100-days)
VAR b12_psychic_mult = 1 // P1: psychic bonus x2 (sect2/102/114/264/307 double, 1 normal; no triple setter in B12)
VAR b12_force_unarmed = 0
VAR b12_venom_add = 0 // P1: wound-only +1 per enemy wound (sect55/226/276); B12 has no venom-mult setter
VAR b12_win_rounds = 0
VAR b12_unarmed_rounds = 0
VAR b12_circle_applied = 0
VAR b12_has_vashna = 0 // P1: 0-safe (no B12 in-book take found; Veteran carryover decided at P4)
VAR b12_has_helshezag = 0 // P1: 0-safe (take at sect240 is P2; +5/+7 and permanent-loss plumbing here)
VAR b12_helshezag_active = 0 // P1: set by enrich where Helshezag is wielded; R2+ permanent -1 END/max per round
VAR b12_no_damage_rounds = 0 // P1: enemy takes 0 damage while round <= this (sect75 R1-3 unless Vashna)
VAR b12_ignore_lloss_rounds = 0 // P1: CRT LW losses ignored while round <= this (sect83/292 R1-2)
VAR b12_flat_lloss = 0 // P1: flat END loss every round regardless of CRT lloss (sect160/348 unless PsiScreen)
VAR b12_perm_r1_laggard = 0 // P1: if R1 lloss > eloss, later losses permanent (sect268; footnote-9 death rule)
VAR b12_adgana_ever_used = 0 // P1: 0-safe (prior-book dose memory decided at P4 wizard; dose use at P2)

// P2: takes/econ/wearables (Pack8 VAR slots vs Special pocket flags vs Vet-only 0-safe rings/Medal; Vashna/Helshezag flags above).
VAR b12_kika = 0 // P2: Kika side-pouch (uncapped in-book; 10K = 1GC equiv per sect79/271 et al; Gold Crowns stay in the 50-cap pouch)
VAR b12_stake = 0 // P2: sect61 stake held to sect225/265 (deducted at 61; double-credit win at 265, erase-on-lose at 225)
VAR b12_gnallia_meals = 0 // P2: Gnallia meal count (pack slot each; +2 END when eaten is P3 meal logic)
VAR b12_has_tobacco = 0
VAR b12_has_wine = 0
VAR b12_has_pipe = 0
VAR b12_has_iron_key = 0
VAR b12_has_blanket = 0
VAR b12_has_black_key = 0
VAR b12_has_black_cube = 0
VAR b12_has_whip = 0 // P2: Whip VAR slot (sect322 take; pack-8 counted)
VAR b12_has_lantern = 0 // P3: Lantern VAR slot (kit/veteran carry; pack-8 counted)
VAR b12_has_crystal_explosive = 0 // P2: Special pocket (sect166 forced take, sect76 use-consume, sect350 consume)
VAR b12_has_scabbard = 0 // P2: Korlinium Scabbard Special pocket (sect282; source cap-exempt, 12-max abstracted)
VAR b12_has_golden_amulet = 0 // P2: Special pocket (sect229 forced; source overcap-allowed, 12-max abstracted)
VAR b12_has_green_mask = 0 // P2: Special pocket (sect235 forced; source overcap-allowed, 12-max abstracted)
VAR b12_has_bronin = 0 // P2: Bronin Vest worn Special (sect159; +3 CS in b12_bonus_wearables, +1 END/max at take; not with Chainmail)
VAR b12_has_bracers = 0 // P2: Silver Bracers worn Special (sect159; +2 CS, +1 END/max at take)
VAR b12_has_kagonite = 0 // P2: Kagonite Chainmail worn (sect63 via sect317 take; +3 CS, +1 END/max; stacks under any armour)
VAR b12_has_quiver = 0 // P2: Quiver Special pocket (sect79/271; arrows capped 6 at takes)
VAR b12_has_zejar = 0 // P2: Zejar-dulaga Special in Quiver (sect187 take, sect238 use-consume; 1 arrow slot: discard 1 Arrow if at 6)
VAR b12_has_medal = 0 // P2: Medal bribe flag (no in-book take; Veteran toggle at P4, 0-safe; sect314 gate, sect269 lose)
VAR b12_has_psychic_ring = 0 // P2: Psychic Ring flag (no in-book take; Veteran toggle at P4, 0-safe; sect258 -3 route)
VAR b12_has_grey_ring = 0 // P2: Grey Crystal Ring flag (no in-book take; Veteran toggle at P4, 0-safe; sect258 -3 route)
VAR b12_has_adgana = 0 // P2: Adgana dose taken+used marker (sect145 gate for addiction roll; slot unstated in source, pocket abstract)
VAR b12_adgana_bonus = 0 // P2: pending CS for next combat (+6 first use / +3 if ever-used, sect145); cleared at combat exit
VAR b12_has_fireseed = 0 // P10: Fireseed flag (sect266 use gate; no B12 in-book take and no Veteran toggle named, 0-safe closed-but-present like rings)

=== function b12_circle_cs() ===
~ temp n = 0
{ b12_has_disc(Weaponmastery) and b12_has_disc(Huntmastery):
    ~ n = n + 1
}
{ b12_has_disc(Invisibility) and b12_has_disc(Huntmastery) and b12_has_disc(Pathsmanship):
    ~ n = n + 1
}
{ b12_has_disc(PsiSurge) and b12_has_disc(PsiScreen) and b12_has_disc(Nexus) and b12_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b12_circle_end() ===
~ temp n = 0
{ b12_has_disc(Weaponmastery) and b12_has_disc(Huntmastery):
    ~ n = n + 2
}
{ b12_has_disc(AnimalControl) and b12_has_disc(Curing):
    ~ n = n + 3
}
{ b12_has_disc(Invisibility) and b12_has_disc(Huntmastery) and b12_has_disc(Pathsmanship):
    ~ n = n + 3
}
{ b12_has_disc(PsiSurge) and b12_has_disc(PsiScreen) and b12_has_disc(Nexus) and b12_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b12_apply_circle_end() ===
{ b12_circle_applied != 0:
    ~ return 0
}
~ temp b = b12_circle_end()
{ b > 0:
    ~ lw_end_max = lw_end_max + b
    ~ lw_end = lw_end + b
    ~ b12_circle_applied = b
}
~ return b

=== function b12_revert_circle_end() ===
{ b12_circle_applied == 0:
    ~ return 0
}
~ lw_end_max = lw_end_max - b12_circle_applied
~ lw_end = lw_end - b12_circle_applied
{ lw_end < 1:
    ~ lw_end = 1
}
~ b12_circle_applied = 0
~ return 1

=== function b12_has_fire() ===
{ b12_has_disc(Weaponmastery) and b12_has_disc(Huntmastery):
    ~ return 1
}
~ return 0

=== function b12_has_light() ===
{ b12_has_disc(AnimalControl) and b12_has_disc(Curing):
    ~ return 1
}
~ return 0

=== function b12_has_solaris() ===
{ b12_has_disc(Invisibility) and b12_has_disc(Huntmastery) and b12_has_disc(Pathsmanship):
    ~ return 1
}
~ return 0

=== function b12_has_spirit() ===
{ b12_has_disc(PsiSurge) and b12_has_disc(PsiScreen) and b12_has_disc(Nexus) and b12_has_disc(Divination):
    ~ return 1
}
~ return 0

// P1: rank ladder by Magnakai count (rule pages: Primate4 Tutelary5 Principalin6 Mentora7 Scion8 Archmaster9).
=== function b12_is_primate() ===
{ LIST_COUNT(magnakai) >= 4:
    ~ return 1
}
~ return 0

=== function b12_is_tutelary() ===
{ LIST_COUNT(magnakai) >= 5:
    ~ return 1
}
~ return 0

=== function b12_is_principalin() ===
{ LIST_COUNT(magnakai) >= 6:
    ~ return 1
}
~ return 0

=== function b12_is_mentora() ===
{ LIST_COUNT(magnakai) >= 7:
    ~ return 1
}
~ return 0

=== function b12_is_scion() ===
{ LIST_COUNT(magnakai) >= 8:
    ~ return 1
}
~ return 0

=== function b12_is_archmaster() ===
{ LIST_COUNT(magnakai) >= 9:
    ~ return 1
}
~ return 0

=== function b12_wm_has_melee() ===
{ has_sommerswerd() == 1:
    { b12_wm ? WMSword or b12_wm ? WMBroadsword:
        ~ return 1
    }
    ~ return 0
}
{ b12_wm ? WMAxe and weapons ? Axe:
    ~ return 1
}
{ b12_wm ? WMSword and weapons ? Sword:
    ~ return 1
}
{ b12_wm ? WMSword and weapons ? BoneSword:
    ~ return 1
}
{ b12_wm ? WMDagger and weapons ? Dagger:
    ~ return 1
}
// P1: Vashna counts as Dagger for WM (B11 pattern; dagger by identity). Helshezag grants no WM mapping (explicit +5/+7 instead).
{ b12_wm ? WMDagger and b12_has_vashna == 1:
    ~ return 1
}
{ b12_wm ? WMMace and weapons ? Mace:
    ~ return 1
}
{ b12_wm ? WMQuarterstaff and weapons ? Quarterstaff:
    ~ return 1
}
{ b12_wm ? WMSpear and weapons ? Spear:
    ~ return 1
}
{ b12_wm ? WMWarhammer and weapons ? Warhammer:
    ~ return 1
}
{ b12_wm ? WMBroadsword and weapons ? Broadsword:
    ~ return 1
}
~ return 0

=== function b12_bonus_weaponmastery() ===
{ b12_has_disc(Weaponmastery) == 0:
    ~ return 0
}
{ b12_force_unarmed == 1:
    ~ return 0
}
{ b12_wm_has_melee() == 1:
    { b12_is_scion() == 1:
        ~ return 4
    }
    ~ return 3
}
~ return 0

// ---------- P1: Psi-surge / Mindblast (+4/-2 vs +2 free, exclusive) ----------
// P5/imprvdsc: Archmaster Psi-surge variant applied (strong +6/-1 vs +4/-2, Mindblast +3 free vs +2, surge gate END>4 vs >6; numbers re-verified imprvdsc.htm).

=== function b12_bonus_psi(immune_mb) ===
{ b12_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b12_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b12_psi_immune == 0:
    // P5: Archmaster strong +6 at END>4 (imprvdsc, vs +4 at END>6)
    { b12_is_archmaster() == 1 and lw_end > 4:
        ~ return 6 * b12_psychic_mult
    }
    { lw_end > 6:
        ~ return 4 * b12_psychic_mult
    }
    ~ return 0
}
{ immune_mb == 0 and b12_psi_immune == 1:
    // P5: Archmaster Mindblast +3 free (imprvdsc, vs +2)
    { b12_is_archmaster() == 1:
        ~ return 3 * b12_psychic_mult
    }
    ~ return 2 * b12_psychic_mult
}
{ immune_mb == 0 and b12_psi_immune == 0:
    // P5: Archmaster strong +6 at END>4, else Mindblast +3 free (imprvdsc)
    { b12_is_archmaster() == 1 and lw_end > 4:
        ~ return 6 * b12_psychic_mult
    }
    { lw_end > 6:
        ~ return 4 * b12_psychic_mult
    }
    { b12_is_archmaster() == 1:
        ~ return 3 * b12_psychic_mult
    }
    ~ return 2 * b12_psychic_mult
}
~ return 0

=== function b12_psi_active(immune_mb) ===
{ b12_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b12_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b12_psi_immune == 0:
    // P5: Archmaster surge active at END>4 (imprvdsc gate, vs >6), cost 1 in combat fns
    { b12_is_archmaster() == 1 and lw_end > 4:
        ~ return 1
    }
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
{ immune_mb == 0 and b12_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 0 and b12_psi_immune == 0:
    { b12_is_archmaster() == 1 and lw_end > 4:
        ~ return 1
    }
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
~ return 0

// ---------- P1: effective CS (toolkit base + WM + Psi + circles + rank-unarmed) ----------

=== function b12_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1: Darklord blades count as armed for the toolkit unarmed penalty (B11 Vashna/Ironheart pattern).
{ b12_has_vashna == 1 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
{ b12_has_helshezag == 1 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
{ b12_force_unarmed == 1:
    { has_sommerswerd() == 1 and suppress_unarmed == 0:
        ~ cs = cs - 8
    }
    { LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1 or special ? MagicSpear or b12_has_vashna == 1 or b12_has_helshezag == 1:
        ~ cs = cs - 4
    }
}
~ cs = cs + b12_bonus_weaponmastery()
~ cs = cs + b12_bonus_psi(immune_mb)
~ cs = cs + b12_circle_cs()
// P1: Tutelary unarmed -2 instead of -4 (Scion -1); toolkit -4 base adjusted here.
{ b12_is_tutelary() == 1 and b12_has_disc(Weaponmastery) == 1 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and ((LIST_COUNT(weapons) == 0 and b12_has_vashna == 0 and b12_has_helshezag == 0) or b12_force_unarmed == 1):
    { b12_is_scion() == 1:
        ~ cs = cs + 3
    - else:
        ~ cs = cs + 2
    }
}
// P2: worn armour (Bronin +3 unless Chainmail, Bracers +2, Kagonite +3) + pending Adgana dose bonus.
~ cs = cs + b12_bonus_wearables()
~ cs = cs + b12_adgana_bonus
~ return cs

// ---------- P1: Bow / ammo (strict held; 0-safe consume) ----------

=== function b12_bow_held() ===
{ b12_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b12_use_arrow() ===
{ b12_bow_held() == 0:
    ~ return 0
}
{ b12_arrows > 0:
    ~ b12_arrows = b12_arrows - 1
    ~ return 1
}
~ return 0

=== function b12_missile_bonus() ===
{ b12_bow_held() == 0:
    ~ return 0
}
{ b12_has_disc(Weaponmastery) == 0:
    ~ return 0
}
~ temp mb12 = 0
{ b12_wm ? WMBow:
    ~ mb12 = mb12 + 3
}
{ b12_is_mentora() == 1:
    ~ mb12 = mb12 + 2
}
~ return mb12

// ---------- P1: combat flag clearing (all exits) ----------

=== function b12_clear_combat_flags() ===
~ clear_potion()
~ clear_alether()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b12_psi_immune = 0
~ b12_force_unarmed = 0
~ b12_venom_add = 0
~ b12_unarmed_rounds = 0
~ b12_helshezag_active = 0
~ b12_no_damage_rounds = 0
~ b12_ignore_lloss_rounds = 0
~ b12_flat_lloss = 0
~ b12_perm_r1_laggard = 0
~ b12_psychic_mult = 1
~ b12_adgana_bonus = 0 // P2: dose bonus spent at combat exit (all exits)
~ return 1

// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
{ lw_dead == 1:
    ~ b12_win_rounds = 0 // R1: entry-dead exit must not leave stale timed-win rounds
    ~ b12_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b12_win_rounds = 0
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
~ temp perm_active = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b12_unarmed_rounds > 0:
    { round <= b12_unarmed_rounds:
        ~ b12_force_unarmed = 1
    - else:
        ~ b12_force_unarmed = 0
    }
}
~ ratio = b12_effective_cs(immune_mb) - ecs
~ psi_now = b12_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b12_no_damage_rounds > 0 and round <= b12_no_damage_rounds and eloss < 999:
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
{ b12_ignore_lloss_rounds > 0 and round <= b12_ignore_lloss_rounds and lloss < 999:
    ~ lloss = 0
}
{ b12_venom_add > 0 and lloss < 999 and lloss > 0:
    ~ lloss = lloss + b12_venom_add
}
{ b12_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b12_flat_lloss
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ b12_perm_r1_laggard == 1:
    { round == 1 and lloss < 999 and eloss < 999 and lloss > eloss:
        ~ perm_active = 1
    }
    { round > 1 and perm_active == 1 and lloss < 999 and lloss > 0 and lw_dead == 0:
        ~ lw_end_max = lw_end_max - lloss
        { lw_end_max <= 0:
            ~ lw_end = 0
        }
        {""}**Permanent loss: -{lloss} END Max (Max {lw_end_max}).**
        ~ check_death()
    }
}
~ psi_loss = 0
{ psi_now == 1 and lw_dead == 0:
    // P5: Archmaster Psi-surge cost 1/round (imprvdsc, vs 2)
    { b12_is_archmaster() == 1:
        ~ psi_loss = 1
    - else:
        ~ psi_loss = 2
    }
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b12_perm_r1_laggard == 1 and perm_active == 1 and round > 1 and psi_loss > 0 and lw_dead == 0:
    // R2: sect268 subsequent END losses permanent incl Psi-surge cost (raw any-subsequent-END wording)
    ~ lw_end_max = lw_end_max - psi_loss
    { lw_end_max <= 0:
        ~ lw_end = 0
    }
    {""}**Permanent loss: -{psi_loss} END Max (Max {lw_end_max}).**
    ~ check_death()
}
{ b12_helshezag_active == 1 and round >= 2 and lw_dead == 0:
    ~ lw_end = lw_end - 1
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max <= 0:
        ~ lw_end = 0
    }
    {""}**Permanent loss: -1 END Max (Max {lw_end_max}).**
    ~ check_death()
}
{ b12_is_archmaster() == 1 and b12_has_disc(Curing) == 1 and b12_curing20_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 6:
    // P5: Archmaster Curing (imprvdsc: END<=6 in combat -> restore 20, once/100 days = once/book; capped max)
    ~ b12_curing20_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Archmaster Curing +20 (END {lw_end}).**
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b12_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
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
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    ~ b12_win_rounds = 0 // R1: entry-dead exit must not leave stale timed-win rounds
    ~ b12_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b12_win_rounds = 0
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
~ temp perm_active = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b12_unarmed_rounds > 0:
    { round <= b12_unarmed_rounds:
        ~ b12_force_unarmed = 1
    - else:
        ~ b12_force_unarmed = 0
    }
}
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b12_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b12_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b12_no_damage_rounds > 0 and round <= b12_no_damage_rounds and eloss < 999:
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
{ b12_ignore_lloss_rounds > 0 and round <= b12_ignore_lloss_rounds and lloss < 999:
    ~ lloss = 0
}
{ b12_venom_add > 0 and lloss < 999 and lloss > 0:
    ~ lloss = lloss + b12_venom_add
}
{ b12_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b12_flat_lloss
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ b12_perm_r1_laggard == 1:
    { round == 1 and lloss < 999 and eloss < 999 and lloss > eloss:
        ~ perm_active = 1
    }
    { round > 1 and perm_active == 1 and lloss < 999 and lloss > 0 and lw_dead == 0:
        ~ lw_end_max = lw_end_max - lloss
        { lw_end_max <= 0:
            ~ lw_end = 0
        }
        {""}**Permanent loss: -{lloss} END Max (Max {lw_end_max}).**
        ~ check_death()
    }
}
~ psi_loss = 0
{ psi_now == 1 and lw_dead == 0:
    // P5: Archmaster Psi-surge cost 1/round (imprvdsc, vs 2)
    { b12_is_archmaster() == 1:
        ~ psi_loss = 1
    - else:
        ~ psi_loss = 2
    }
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b12_perm_r1_laggard == 1 and perm_active == 1 and round > 1 and psi_loss > 0 and lw_dead == 0:
    // R2: sect268 subsequent END losses permanent incl Psi-surge cost (raw any-subsequent-END wording)
    ~ lw_end_max = lw_end_max - psi_loss
    { lw_end_max <= 0:
        ~ lw_end = 0
    }
    {""}**Permanent loss: -{psi_loss} END Max (Max {lw_end_max}).**
    ~ check_death()
}
{ b12_helshezag_active == 1 and round >= 2 and lw_dead == 0:
    ~ lw_end = lw_end - 1
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max <= 0:
        ~ lw_end = 0
    }
    {""}**Permanent loss: -1 END Max (Max {lw_end_max}).**
    ~ check_death()
}
{ b12_is_archmaster() == 1 and b12_has_disc(Curing) == 1 and b12_curing20_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 6:
    // P5: Archmaster Curing (imprvdsc: END<=6 in combat -> restore 20, once/100 days = once/book; capped max)
    ~ b12_curing20_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Archmaster Curing +20 (END {lw_end}).**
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b12_effective_cs(immune_mb)+eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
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
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win-branch (timed win by rounds; no evade, timeout at max_rounds) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
{ lw_dead == 1:
    ~ b12_win_rounds = 0 // R1: entry-dead exit must not leave stale timed-win rounds
    ~ b12_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b12_win_rounds = 0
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
~ temp perm_active = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b12_unarmed_rounds > 0:
    { round <= b12_unarmed_rounds:
        ~ b12_force_unarmed = 1
    - else:
        ~ b12_force_unarmed = 0
    }
}
~ ratio = b12_effective_cs(immune_mb) - ecs
~ psi_now = b12_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b12_no_damage_rounds > 0 and round <= b12_no_damage_rounds and eloss < 999:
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
{ b12_ignore_lloss_rounds > 0 and round <= b12_ignore_lloss_rounds and lloss < 999:
    ~ lloss = 0
}
{ b12_venom_add > 0 and lloss < 999 and lloss > 0:
    ~ lloss = lloss + b12_venom_add
}
{ b12_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b12_flat_lloss
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ b12_perm_r1_laggard == 1:
    { round == 1 and lloss < 999 and eloss < 999 and lloss > eloss:
        ~ perm_active = 1
    }
    { round > 1 and perm_active == 1 and lloss < 999 and lloss > 0 and lw_dead == 0:
        ~ lw_end_max = lw_end_max - lloss
        { lw_end_max <= 0:
            ~ lw_end = 0
        }
        {""}**Permanent loss: -{lloss} END Max (Max {lw_end_max}).**
        ~ check_death()
    }
}
~ psi_loss = 0
{ psi_now == 1 and lw_dead == 0:
    // P5: Archmaster Psi-surge cost 1/round (imprvdsc, vs 2)
    { b12_is_archmaster() == 1:
        ~ psi_loss = 1
    - else:
        ~ psi_loss = 2
    }
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b12_perm_r1_laggard == 1 and perm_active == 1 and round > 1 and psi_loss > 0 and lw_dead == 0:
    // R2: sect268 subsequent END losses permanent incl Psi-surge cost (raw any-subsequent-END wording)
    ~ lw_end_max = lw_end_max - psi_loss
    { lw_end_max <= 0:
        ~ lw_end = 0
    }
    {""}**Permanent loss: -{psi_loss} END Max (Max {lw_end_max}).**
    ~ check_death()
}
{ b12_helshezag_active == 1 and round >= 2 and lw_dead == 0:
    ~ lw_end = lw_end - 1
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max <= 0:
        ~ lw_end = 0
    }
    {""}**Permanent loss: -1 END Max (Max {lw_end_max}).**
    ~ check_death()
}
{ b12_is_archmaster() == 1 and b12_has_disc(Curing) == 1 and b12_curing20_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 6:
    // P5: Archmaster Curing (imprvdsc: END<=6 in combat -> restore 20, once/100 days = once/book; capped max)
    ~ b12_curing20_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Archmaster Curing +20 (END {lw_end}).**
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b12_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b12_win_rounds = round
    ~ b12_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b12_win_rounds = round
        ~ b12_clear_combat_flags()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P2: wearables / weapons / Gnallia helpers ----------
// P3 deferred (not implemented at P2): b12_require_meal Hunt/plain consumption, Gnallia eat (+2 END) ordering, Curing tick, heal offers, wizard kits.

=== function b12_bonus_wearables() ===
// P2: Bronin Vest +3 (not with Chainmail Waistcoat), Silver Bracers +2, Kagonite Chainmail +3 (stacks under any armour).
~ temp bw12 = 0
{ b12_has_bronin == 1 and special ? Chainmail == 0:
    ~ bw12 = bw12 + 3
}
{ b12_has_bracers == 1:
    ~ bw12 = bw12 + 2
}
{ b12_has_kagonite == 1:
    ~ bw12 = bw12 + 3
}
~ return bw12

=== function b12_weapons_total() ===
// P2: 2-weapon cap counts the Bow (b12_has_bow) alongside LIST weapons.
~ return LIST_COUNT(weapons) + b12_has_bow

=== function b12_add_gnallia(n) ===
// P2: partial Gnallia add (pack slots incl Meals; returns count actually added; eating logic P3).
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
~ temp space12 = 8 - pack_used()
{ space12 <= 0:
    ~ return 0
}
{ space12 > n:
    ~ space12 = n
}
~ b12_gnallia_meals = b12_gnallia_meals + space12
~ return space12

// ---------- P2: weapon/bow offers (2-slot incl Bow; B11 pattern) ----------

=== b12_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b12_weapons_total() < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b12_weapons_total() >= 2 and b12_has_bow == 1 } [Swap Bow] **Swap Bow** ->
    ~ b12_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

=== b12_offer_bow ===
{ lw_dead == 1:
    ->->
}
{ b12_has_bow == 1:
    ->->
}
+ { b12_weapons_total() < 2 } [Take Bow] **Take Bow** ->
    ~ b12_has_bow = 1
    {""}**Took Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ b12_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ b12_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ b12_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ b12_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ b12_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ b12_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ b12_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ b12_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b12_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ b12_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->


// ---------- P3: meal/heal (Curing tick + Hunt/plain meals incl Gnallia +2 + Laumspur +4 win-only) ----------
// Toolkit require_meal inert B12 (Kai Hunting/Healing discarded; Magnakai Huntmastery/Curing via b12_ funcs).

=== function b12_require_meal() ===
// P3: Hunt-first wilderness (exempt, no tick) -> Meals -> Gnallia (+2 END) -> starve -3. 2 hunt / 1 meal / 4 gnallia / 0 starve.
{ b12_has_disc(Huntmastery):
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ b12_gnallia_meals > 0:
    ~ b12_gnallia_meals = b12_gnallia_meals - 1
    ~ lw_end = lw_end + 2
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ return 4
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

=== function b12_require_meal_plain() ===
// P3: plain (Hunt barred) Meals -> Gnallia (+2 END) -> starve -3. 1 meal / 4 gnallia / 0 starve.
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ b12_gnallia_meals > 0:
    ~ b12_gnallia_meals = b12_gnallia_meals - 1
    ~ lw_end = lw_end + 2
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ return 4
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// Curing +1 per non-combat section (fought==0 only; dead/full/disc guards).
=== function b12_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b12_has_disc(Curing) == 0:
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
=== function drink_b12_laumspur() ===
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

=== offer_b12_laumspur ===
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
    ~ drink_b12_laumspur()
    {""}**Used Laumspur Potion (+4 END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur Potion] **Keep Laumspur Potion** ->
    ->->


// ---------- P3/P4-logical: wizard helpers (rules-only, engine untouched; New 3 + Veteran 9, 9-deep undo) ----------
// page param unused (parity: paged UI passes current page but undo is global count-based).
=== function b12_can_undo(page) ===
{ LIST_COUNT(magnakai) == 0:
    ~ return 0
}
{ LIST_COUNT(magnakai) >= 9:
    ~ return 0
}
~ return 1

=== b12_learn(d) ===
~ temp n = LIST_COUNT(magnakai)
{ n == 0:
    ~ b12_undo1 = d
}
{ n == 1:
    ~ b12_undo2 = d
}
{ n == 2:
    ~ b12_undo3 = d
}
{ n == 3:
    ~ b12_undo4 = d
}
{ n == 4:
    ~ b12_undo5 = d
}
{ n == 5:
    ~ b12_undo6 = d
}
{ n == 6:
    ~ b12_undo7 = d
}
{ n == 7:
    ~ b12_undo8 = d
}
{ n == 8:
    ~ b12_undo9 = d
}
~ magnakai += d
->->

=== b12_undo_last_pick ===
~ temp n = LIST_COUNT(magnakai)
{ n == 9:
    ~ magnakai -= b12_undo9
    ~ b12_undo9 = ()
}
{ n == 8:
    ~ magnakai -= b12_undo8
    ~ b12_undo8 = ()
}
{ n == 7:
    ~ magnakai -= b12_undo7
    ~ b12_undo7 = ()
}
{ n == 6:
    ~ magnakai -= b12_undo6
    ~ b12_undo6 = ()
}
{ n == 5:
    ~ magnakai -= b12_undo5
    ~ b12_undo5 = ()
}
{ n == 4:
    ~ magnakai -= b12_undo4
    ~ b12_undo4 = ()
}
{ n == 3:
    ~ magnakai -= b12_undo3
    ~ b12_undo3 = ()
}
{ n == 2:
    ~ magnakai -= b12_undo2
    ~ b12_undo2 = ()
}
{ n == 1:
    ~ magnakai -= b12_undo1
    ~ b12_undo1 = ()
}
->->

// page param unused (parity: paged UI passes current page but undo is global count-based).
=== function b12_wm_can_undo(page) ===
{ LIST_COUNT(b12_wm) == 0:
    ~ return 0
}
{ LIST_COUNT(b12_wm) >= 9:
    ~ return 0
}
~ return 1

=== b12_wm_learn(w) ===
~ temp n = LIST_COUNT(b12_wm)
{ n == 0:
    ~ b12_wm_undo1 = w
}
{ n == 1:
    ~ b12_wm_undo2 = w
}
{ n == 2:
    ~ b12_wm_undo3 = w
}
{ n == 3:
    ~ b12_wm_undo4 = w
}
{ n == 4:
    ~ b12_wm_undo5 = w
}
{ n == 5:
    ~ b12_wm_undo6 = w
}
{ n == 6:
    ~ b12_wm_undo7 = w
}
{ n == 7:
    ~ b12_wm_undo8 = w
}
{ n == 8:
    ~ b12_wm_undo9 = w
}
~ b12_wm += w
->->

=== b12_wm_undo_last_pick ===
~ temp n = LIST_COUNT(b12_wm)
{ n == 9:
    ~ b12_wm -= b12_wm_undo9
    ~ b12_wm_undo9 = ()
}
{ n == 8:
    ~ b12_wm -= b12_wm_undo8
    ~ b12_wm_undo8 = ()
}
{ n == 7:
    ~ b12_wm -= b12_wm_undo7
    ~ b12_wm_undo7 = ()
}
{ n == 6:
    ~ b12_wm -= b12_wm_undo6
    ~ b12_wm_undo6 = ()
}
{ n == 5:
    ~ b12_wm -= b12_wm_undo5
    ~ b12_wm_undo5 = ()
}
{ n == 4:
    ~ b12_wm -= b12_wm_undo4
    ~ b12_wm_undo4 = ()
}
{ n == 3:
    ~ b12_wm -= b12_wm_undo3
    ~ b12_wm_undo3 = ()
}
{ n == 2:
    ~ b12_wm -= b12_wm_undo2
    ~ b12_wm_undo2 = ()
}
{ n == 1:
    ~ b12_wm -= b12_wm_undo1
    ~ b12_wm_undo1 = ()
}
->->

=== function b12_can_take_bow() ===
{ b12_bow_held() == 1:
    ~ return 0
}
{ b12_weapons_total() >= 2:
    ~ return 0
}
~ return 1

// ---------- P3-logical-P4: character creation (New 3/Superior + WM 3 + kit 6-of-11, Veteran 9/Archmaster + WM 9 + carry) ----------
// Ranks: Superior 3 (New) -> Primate 4 -> Tutelary 5 -> Principalin 6 -> Mentora 7 -> Scion-kai 8 -> Archmaster 9 (B12 Veteran from B11, +1 per Magnakai book).
// New: RNT CS+10/END+20/pouch+10 + pick 3/10 + WM 3/9 + kit 6-of-11 (Sword/Bow/Quiver6/Rope/Laumspur1/Lantern/Mace/4Meals/Dagger/Quarterstaff/Axe) + Map/Backpack free, no free Meals.
// Veteran: CS/END steppers 10-19/20-29 + carried Gold 0-50 (no pouch roll) + discard Kai + pick 9 fresh + WM 9 + weapons 2 + Bow/Quiver6 + Sommerswerd/Firesphere/Shield/SilverHelm + Backpack/Rope/Laumspur1/Lantern/Meals pack-aware + circles + Map. Medal/rings/Vashna/Adgana-ever: no creation grant in B12 text, flags stay 0-safe.
// Limits: 2 Weapons incl Bow, 8 Backpack incl Meals/Gnallia, 50GC pouch, Quiver pocket-Special. Hunt skip via b12_require_meal, not toolkit.
=== new_character ===
-> choose_path ->
->->

=== choose_path ===
{""}**New hero or Veteran hero from Book 11?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran from Book 11: manual carryover, 8 Magnakai fresh (Kai discarded), WM 8, steppers, toggles.
// Ranges: CS 10-19, END base 20-29, Gold carried 0-50 (no pouch). Rank Archmaster.
=== veteran_character ===
~ disciplines = ()
~ magnakai = ()
~ b12_wm = ()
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
~ b12_undo1 = ()
~ b12_undo2 = ()
~ b12_undo3 = ()
~ b12_undo4 = ()
~ b12_undo5 = ()
~ b12_undo6 = ()
~ b12_undo7 = ()
~ b12_undo8 = ()
~ b12_undo9 = ()
~ b12_wm_undo1 = ()
~ b12_wm_undo2 = ()
~ b12_wm_undo3 = ()
~ b12_wm_undo4 = ()
~ b12_wm_undo5 = ()
~ b12_wm_undo6 = ()
~ b12_wm_undo7 = ()
~ b12_wm_undo8 = ()
~ b12_wm_undo9 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b12_has_bow = 0
~ b12_arrows = 0
~ b12_psi_immune = 0
~ b12_curing20_used = 0 // P5: reset at creation (once/book)
~ b12_force_unarmed = 0
~ b12_venom_add = 0
~ b12_win_rounds = 0
~ b12_unarmed_rounds = 0
~ b12_psychic_mult = 1
~ b12_circle_applied = 0
~ b12_has_lantern = 0
~ b12_has_quiver = 0
~ b12_has_psychic_ring = 0
~ b12_has_grey_ring = 0
~ b12_has_vashna = 0
~ b12_has_helshezag = 0
~ b12_helshezag_active = 0
~ b12_no_damage_rounds = 0
~ b12_ignore_lloss_rounds = 0
~ b12_flat_lloss = 0
~ b12_perm_r1_laggard = 0
~ b12_adgana_ever_used = 0
~ b12_kika = 0
~ b12_stake = 0
~ b12_gnallia_meals = 0
~ b12_has_tobacco = 0
~ b12_has_wine = 0
~ b12_has_pipe = 0
~ b12_has_iron_key = 0
~ b12_has_blanket = 0
~ b12_has_black_key = 0
~ b12_has_black_cube = 0
~ b12_has_whip = 0
~ b12_has_crystal_explosive = 0
~ b12_has_scabbard = 0
~ b12_has_golden_amulet = 0
~ b12_has_green_mask = 0
~ b12_has_bronin = 0
~ b12_has_bracers = 0
~ b12_has_kagonite = 0
~ b12_has_zejar = 0
~ b12_has_medal = 0
~ b12_has_fireseed = 0
~ b12_has_adgana = 0
~ b12_adgana_bonus = 0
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
~ b12_revert_circle_end() // R1: steppers set base END; circle re-applied at vet_review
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
{ LIST_COUNT(magnakai) >= 9:
    -> vet_disc_review
}
~ b12_revert_circle_end()
// R1: clear stale WM when Weaponmastery absent (Back/Undo paths).
{ b12_has_disc(Weaponmastery) == 0:
    ~ b12_wm = ()
    ~ b12_wm_undo1 = ()
    ~ b12_wm_undo2 = ()
    ~ b12_wm_undo3 = ()
    ~ b12_wm_undo4 = ()
    ~ b12_wm_undo5 = ()
    ~ b12_wm_undo6 = ()
    ~ b12_wm_undo7 = ()
    ~ b12_wm_undo8 = ()
    ~ b12_wm_undo9 = ()
}
{""}**Veteran: choose 9 Magnakai (fresh, Kai discarded, +1 bonus). ({9 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b12_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b12_learn(Weaponmastery) -> vet_disc
+ { page == 0 and not b12_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b12_learn(AnimalControl) -> vet_disc
+ { page == 0 and not b12_has_disc(Curing) } [Curing] **Curing** -> b12_learn(Curing) -> vet_disc
+ { page == 0 and not b12_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b12_learn(Invisibility) -> vet_disc
+ { page == 0 and not b12_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b12_learn(Huntmastery) -> vet_disc
+ { page == 1 and not b12_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b12_learn(Pathsmanship) -> vet_disc
+ { page == 1 and not b12_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b12_learn(PsiSurge) -> vet_disc
+ { page == 1 and not b12_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b12_learn(PsiScreen) -> vet_disc
+ { page == 1 and not b12_has_disc(Nexus) } [Nexus] **Nexus** -> b12_learn(Nexus) -> vet_disc
+ { page == 1 and not b12_has_disc(Divination) } [Divination] **Divination** -> b12_learn(Divination) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b12_can_undo(page) == 1 } [Undo last] **Undo last** -> b12_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 9: {magnakai}. Kai discarded.**
+ [Keep 9] **Keep 9** -> vet_wm_check
+ [Undo last] **Undo last** -> b12_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_wm_check)
{ b12_has_disc(Weaponmastery):
    -> vet_wm_pick
- else:
    ~ b12_wm = ()
    ~ b12_wm_undo1 = ()
    ~ b12_wm_undo2 = ()
    ~ b12_wm_undo3 = ()
    ~ b12_wm_undo4 = ()
    ~ b12_wm_undo5 = ()
    ~ b12_wm_undo6 = ()
    ~ b12_wm_undo7 = ()
    ~ b12_wm_undo8 = ()
    ~ b12_wm_undo9 = ()
    -> vet_weapons
}
- (vet_wm_pick)
{ LIST_COUNT(b12_wm) >= 9:
    -> vet_wm_review
}
{""}**Weaponmastery: choose 9 weapons. ({9 - LIST_COUNT(b12_wm)} left.) Picked: {b12_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b12_wm ? WMAxe) } [Axe] **Axe** -> b12_wm_learn(WMAxe) -> vet_wm_pick
+ { wm_page == 0 and not (b12_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b12_wm_learn(WMSword) -> vet_wm_pick
+ { wm_page == 0 and not (b12_wm ? WMDagger) } [Dagger] **Dagger** -> b12_wm_learn(WMDagger) -> vet_wm_pick
+ { wm_page == 0 and not (b12_wm ? WMMace) } [Mace] **Mace** -> b12_wm_learn(WMMace) -> vet_wm_pick
+ { wm_page == 0 and not (b12_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b12_wm_learn(WMQuarterstaff) -> vet_wm_pick
+ { wm_page == 1 and not (b12_wm ? WMSpear) } [Spear] **Spear** -> b12_wm_learn(WMSpear) -> vet_wm_pick
+ { wm_page == 1 and not (b12_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b12_wm_learn(WMWarhammer) -> vet_wm_pick
+ { wm_page == 1 and not (b12_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b12_wm_learn(WMBroadsword) -> vet_wm_pick
+ { wm_page == 1 and not (b12_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b12_wm_learn(WMBow) -> vet_wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_wm_pick
+ { b12_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b12_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_wm_review)
{""}**Weaponmastery 9: {b12_wm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b12_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons (Bow counts). ({weapons} Bow {b12_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b12_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b12_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b12_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b12_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b12_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b12_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b12_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b12_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b12_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
+ { b12_has_bow == 1 or b12_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b12_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b12_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{ b12_weapons_total() == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b12_has_quiver = 1
    ~ b12_arrows = 6
    -> vet_special_sword
+ [No Quiver] **No Quiver** ->
    ~ b12_has_quiver = 0
    ~ b12_arrows = 0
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
    ~ b12_gnallia_meals = 0
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b12_has_lantern = 0
    -> vet_meals
+ [Back] **Back** -> vet_special_helm
- (vet_pack_rope)
{""}**Veteran: carry Rope? (Backpack)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Rope] **Yes Rope** ->
    ~ add_pack(Rope)
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    ~ pack -= Rope // R2: No clears stale Yes (Back->No path)
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack
- (vet_pack_laumspur)
{""}**Veteran: carry Laumspur Potion? (Backpack 1 dose +4)**
+ {has_backpack == 1 and laumspur_potion == 0 and pack_used() + 1 <= 8} [Yes Laumspur] **Yes Laumspur** ->
    ~ add_laumspur_potion(1)
    -> vet_pack_lantern
+ [No Laumspur] **No Laumspur** ->
    ~ laumspur_potion = 0 // R2: No clears stale Yes (Back->No path)
    ~ pack -= LaumspurPotion
    -> vet_pack_lantern
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_lantern)
{""}**Veteran: carry Lantern? (Backpack, light)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Lantern] **Yes Lantern** ->
    ~ b12_has_lantern = 1
    -> vet_meals
+ [No Lantern] **No Lantern** ->
    ~ b12_has_lantern = 0
    -> vet_meals
+ [Back] **Back** -> vet_pack_laumspur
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
+ [Back] **Back** -> vet_pack_lantern
- (vet_meals_nopack)
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_pack_lantern
- (vet_review)
~ b12_revert_circle_end()
~ b12_apply_circle_end()
{""}**Veteran hero ready. Magnakai: {magnakai}. WM {b12_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Weapons {weapons}. Bow {b12_has_bow}. Arrows {b12_arrows}. Rope {pack}. Laumspur {laumspur_potion}. Lantern {b12_has_lantern}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Rank Archmaster. Kai discarded.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b12_has_bow}, Arrows {b12_arrows}.**
{""}**Magnakai: {magnakai}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
~ disciplines = ()
~ magnakai = ()
~ b12_wm = ()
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
~ b12_undo1 = ()
~ b12_undo2 = ()
~ b12_undo3 = ()
~ b12_undo4 = ()
~ b12_undo5 = ()
~ b12_undo6 = ()
~ b12_undo7 = ()
~ b12_undo8 = ()
~ b12_undo9 = ()
~ b12_wm_undo1 = ()
~ b12_wm_undo2 = ()
~ b12_wm_undo3 = ()
~ b12_wm_undo4 = ()
~ b12_wm_undo5 = ()
~ b12_wm_undo6 = ()
~ b12_wm_undo7 = ()
~ b12_wm_undo8 = ()
~ b12_wm_undo9 = ()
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
~ b12_has_bow = 0
~ b12_arrows = 0
~ b12_psi_immune = 0
~ b12_curing20_used = 0 // P5: reset at creation (once/book)
~ b12_force_unarmed = 0
~ b12_venom_add = 0
~ b12_win_rounds = 0
~ b12_unarmed_rounds = 0
~ b12_psychic_mult = 1
~ b12_circle_applied = 0
~ b12_has_lantern = 0
~ b12_has_quiver = 0
~ b12_has_psychic_ring = 0
~ b12_has_grey_ring = 0
~ b12_has_vashna = 0
~ b12_has_helshezag = 0
~ b12_helshezag_active = 0
~ b12_no_damage_rounds = 0
~ b12_ignore_lloss_rounds = 0
~ b12_flat_lloss = 0
~ b12_perm_r1_laggard = 0
~ b12_adgana_ever_used = 0
~ b12_kika = 0
~ b12_stake = 0
~ b12_gnallia_meals = 0
~ b12_has_tobacco = 0
~ b12_has_wine = 0
~ b12_has_pipe = 0
~ b12_has_iron_key = 0
~ b12_has_blanket = 0
~ b12_has_black_key = 0
~ b12_has_black_cube = 0
~ b12_has_whip = 0
~ b12_has_crystal_explosive = 0
~ b12_has_scabbard = 0
~ b12_has_golden_amulet = 0
~ b12_has_green_mask = 0
~ b12_has_bronin = 0
~ b12_has_bracers = 0
~ b12_has_kagonite = 0
~ b12_has_zejar = 0
~ b12_has_medal = 0
~ b12_has_fireseed = 0
~ b12_has_adgana = 0
~ b12_adgana_bonus = 0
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
    ~ b12_revert_circle_end() // R2: clear stale circle END before new roll (armoury backtrack path)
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
{ b12_has_disc(Weaponmastery) == 0:
    ~ b12_wm = ()
    ~ b12_wm_undo1 = ()
    ~ b12_wm_undo2 = ()
    ~ b12_wm_undo3 = ()
    ~ b12_wm_undo4 = ()
    ~ b12_wm_undo5 = ()
    ~ b12_wm_undo6 = ()
    ~ b12_wm_undo7 = ()
    ~ b12_wm_undo8 = ()
    ~ b12_wm_undo9 = ()
}
{""}**Choose 3 Magnakai Disciplines. ({3 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b12_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b12_learn(Weaponmastery) -> pick
+ { page == 0 and not b12_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b12_learn(AnimalControl) -> pick
+ { page == 0 and not b12_has_disc(Curing) } [Curing] **Curing** -> b12_learn(Curing) -> pick
+ { page == 0 and not b12_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b12_learn(Invisibility) -> pick
+ { page == 0 and not b12_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b12_learn(Huntmastery) -> pick
+ { page == 1 and not b12_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b12_learn(Pathsmanship) -> pick
+ { page == 1 and not b12_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b12_learn(PsiSurge) -> pick
+ { page == 1 and not b12_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b12_learn(PsiScreen) -> pick
+ { page == 1 and not b12_has_disc(Nexus) } [Nexus] **Nexus** -> b12_learn(Nexus) -> pick
+ { page == 1 and not b12_has_disc(Divination) } [Divination] **Divination** -> b12_learn(Divination) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b12_can_undo(page) == 1 } [Undo last] **Undo last** -> b12_undo_last_pick -> pick
- (review)
{""}**Picked 3: {magnakai}.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b12_undo_last_pick -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b12_has_disc(Weaponmastery):
    -> wm_pick
- else:
    ~ b12_wm = ()
    ~ b12_wm_undo1 = ()
    ~ b12_wm_undo2 = ()
    ~ b12_wm_undo3 = ()
    ~ b12_wm_undo4 = ()
    ~ b12_wm_undo5 = ()
    ~ b12_wm_undo6 = ()
    ~ b12_wm_undo7 = ()
    ~ b12_wm_undo8 = ()
    ~ b12_wm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b12_wm) >= 3:
    -> wm_review
}
{""}**Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b12_wm)} left.) Picked: {b12_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b12_wm ? WMAxe) } [Axe] **Axe** -> b12_wm_learn(WMAxe) -> wm_pick
+ { wm_page == 0 and not (b12_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b12_wm_learn(WMSword) -> wm_pick
+ { wm_page == 0 and not (b12_wm ? WMDagger) } [Dagger] **Dagger** -> b12_wm_learn(WMDagger) -> wm_pick
+ { wm_page == 0 and not (b12_wm ? WMMace) } [Mace] **Mace** -> b12_wm_learn(WMMace) -> wm_pick
+ { wm_page == 0 and not (b12_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b12_wm_learn(WMQuarterstaff) -> wm_pick
+ { wm_page == 1 and not (b12_wm ? WMSpear) } [Spear] **Spear** -> b12_wm_learn(WMSpear) -> wm_pick
+ { wm_page == 1 and not (b12_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b12_wm_learn(WMWarhammer) -> wm_pick
+ { wm_page == 1 and not (b12_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b12_wm_learn(WMBroadsword) -> wm_pick
+ { wm_page == 1 and not (b12_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b12_wm_learn(WMBow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b12_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b12_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Weaponmastery 3: {b12_wm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b12_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b12_revert_circle_end()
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
~ b12_has_bow = 0
~ b12_arrows = 0
~ b12_has_quiver = 0
~ b12_has_lantern = 0
~ b12_has_psychic_ring = 0
~ b12_has_grey_ring = 0
~ b12_has_vashna = 0
~ b12_has_helshezag = 0
~ b12_helshezag_active = 0
~ b12_no_damage_rounds = 0
~ b12_ignore_lloss_rounds = 0
~ b12_flat_lloss = 0
~ b12_perm_r1_laggard = 0
~ b12_adgana_ever_used = 0
~ b12_kika = 0
~ b12_stake = 0
~ b12_gnallia_meals = 0
~ b12_has_tobacco = 0
~ b12_has_wine = 0
~ b12_has_pipe = 0
~ b12_has_iron_key = 0
~ b12_has_blanket = 0
~ b12_has_black_key = 0
~ b12_has_black_cube = 0
~ b12_has_whip = 0
~ b12_has_crystal_explosive = 0
~ b12_has_scabbard = 0
~ b12_has_golden_amulet = 0
~ b12_has_green_mask = 0
~ b12_has_bronin = 0
~ b12_has_bracers = 0
~ b12_has_kagonite = 0
~ b12_has_zejar = 0
~ b12_has_medal = 0
~ b12_has_fireseed = 0
~ b12_has_adgana = 0
~ b12_adgana_bonus = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 6:
    -> armoury_done
}
{""}**Outfitting: take up to 6 ({6 - kit_picks} left). Weapons {weapons}. Bow {b12_has_bow}. Arrows {b12_arrows}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) and b12_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b12_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b12_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) and b12_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Quarterstaff) and b12_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Axe) and b12_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Dagger) and b12_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b12_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b12_has_quiver = 1
    ~ b12_arrows = 6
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
+ { kit_page == 2 and b12_has_lantern == 0 and pack_used() + 1 <= 8 } [Lantern] **Lantern** ->
    ~ b12_has_lantern = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and meals == 0 and pack_used() + 4 <= 8 } [4 Meals] **4 Meals** ->
    ~ add_meals(4)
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
{ b12_has_bow == 1 and b12_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ b12_revert_circle_end()
~ b12_apply_circle_end()
{""}**Outfitting done. You keep a Backpack (no free Meals) and a Map. Rank Kai Master Superior.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b12_has_bow}, Arrows {b12_arrows}.**
{""}**Magnakai: {magnakai}. WM {b12_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 6} [Back to outfitting] **Back to outfitting** -> armoury_pick
+ {kit_picks > 0} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
