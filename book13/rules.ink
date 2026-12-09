// rules.ink - Book 13 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0-P11 + R1 + R2: full implementation (scaffold header kept for history).
// P0 pack cap: engine/toolkit VAR pack_cap defaults 8 (Books 1-12); new_character below sets 10 for this book at start.
// P1: real combat (B12-pattern: combat/temp/win_branch/threshold clones) + b13_effective_cs
// (Grand Weaponmastery +5 replacing retained Weaponmastery +3, retained Psi-surge/Mindblast,
// GM Kai-surge toggle +8/-1 exclusive, GM Deliverance +20 at END<=8 once-per-book) + GM/retained
// discipline state + GWM mastered slots + Bow/ammo stub helpers for later phases. P0 pack_cap kept.
// WIZ: GM creation wizards at end of file (New 4-of-12 + Veteran; both paths set pack_cap=10 before any pack offer); danger/illustrations later phases.
// Other 8 GM disciplines are gate-only in this book (no numbers invented).

// P0/P1: Grand Master disciplines (12; the grand_master LIST is the 12 discipline booleans,
// all default absent; later wizard phase populates it. All Kai+Magnakai retained in the
// Retained list below, populated by default; toolkit disciplines stays ()).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy
VAR grand_master = ()

=== function b13_has_gm(d) ===
~ return grand_master ? d

// P1: retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master; B12 magnakai pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b13_has_retained(d) ===
~ return retained ? d

// P0/P2: pack count (toolkit calls pack_used/add_pack; pack LIST + meals + P2 VAR pack slots; cap is pack_cap=10 for this book).
=== function pack_used() ===
// P2: multi-slot count (Cener Robe 2 spaces; Mask/CopperKey/Mirror/JarBerries/Tobacco/Bowl 1 each; dose types 1 each).
~ temp n13p = LIST_COUNT(pack) + meals
{ b13_has_cener_robe == 1:
    ~ n13p = n13p + 2
}
{ b13_has_cener_mask == 1:
    ~ n13p = n13p + 1
}
{ b13_has_copper_key == 1:
    ~ n13p = n13p + 1
}
{ b13_has_mirror == 1:
    ~ n13p = n13p + 1
}
{ b13_has_jar_berries == 1:
    ~ n13p = n13p + 1
}
{ b13_has_tobacco == 1:
    ~ n13p = n13p + 1
}
{ b13_has_baylon_fungi == 1:
    ~ n13p = n13p + 1
}
{ b13_has_copper_bowl == 1:
    ~ n13p = n13p + 1
}
{ b13_dose_alether > 0:
    ~ n13p = n13p + 1
}
{ b13_dose_gallowbrush > 0:
    ~ n13p = n13p + 1
}
{ b13_dose_sabito > 0:
    ~ n13p = n13p + 1
}
{ b13_dose_laumwort > 0:
    ~ n13p = n13p + 1
}
{ b13_dose_oede > 0:
    ~ n13p = n13p + 1
}
~ return n13p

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

// P1: Grand Weaponmastery mastered-weapon slots (later wizard populates; default none).
// 10 slots; Short Sword maps to Sword at match time (no ShortSword weapon in the toolkit Armory).
LIST B13GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b13_gwm = ()

// P1: state (combat flags + GM hooks + Bow/ammo stubs for later phases).
VAR b13_psi_immune = 0 // P1: Psi-surge ineffective this combat (set by enrich; cleared at exit)
VAR b13_kai_immune = 0 // P1: all psychic attack ineffective this combat (set by enrich; cleared at exit)
VAR b13_force_unarmed = 0
VAR b13_unarmed_rounds = 0 // P1: forced-unarmed rounds at combat start (sect27 R1-3)
VAR b13_win_rounds = 0
VAR b13_kai_surge = 0 // P1: Kai-surge toggle (auto-enabled at combat entry if KaiSurge held; cleared at exit)
VAR b13_kai_bonus = 8 // P1: Kai-surge CS bonus (sect301 sets 10; reset to 8 at combat exit)
VAR b13_deliverance_used = 0 // P1: Deliverance once-per-book flag (source once/20-days simplified; no day counter exists)
VAR b13_has_bow = 0 // P1: Bow-held stub (later item/wizard phases set; bow-RNT sects fire by narrative)
VAR b13_arrows = 0 // P1: arrow count stub (later phases)

// ---------- P2: item toggles / doses (pack VAR slots vs Special pocket flags; Vet toggles inert until wizard phase) ----------
VAR b13_has_cener_robe = 0 // P2: Cener Robe (Backpack, 2 spaces)
VAR b13_has_cener_mask = 0 // P2: Cener Mask (Backpack, 1 space)
VAR b13_has_worn_robe = 0 // R1: Cener Robe worn (margin item, sects77/304/292; possession without Backpack space)
VAR b13_has_worn_mask = 0 // R1: Cener Mask worn (margin item, sects77/304/292; possession without Backpack space)
VAR b13_has_copper_key = 0 // P2: Copper Key (Backpack)
VAR b13_has_mirror = 0 // P2: Mirror (Backpack)
VAR b13_has_jar_berries = 0 // P2: Jar of Black Berries (Backpack)
VAR b13_has_tobacco = 0 // P2: Pouch of Tobacco (Backpack)
VAR b13_has_copper_bowl = 0 // P2: Copper Bowl (Backpack)
VAR b13_has_gold_key = 0 // P2: Gold Key (Special pocket)
VAR b13_has_map_mogaruith = 0 // P2: Map of Mogaruith (Special pocket)
VAR b13_has_quiver = 0 // P2: Quiver (Special pocket; arrows cap 6: Quiver contains six Arrows, equipmnt; P9 correction of P2 cap10)
VAR b13_has_restrainer = 0 // P2: Restrainer (Special pocket)
VAR b13_has_silver_bow = 0 // P2: Silver Bow of Duadon (Vet Special; fully wired: bow tunnels/gates)
VAR b13_has_jewelled_mace = 0 // P2: Jewelled Mace (Vet Special carry-over, inert in B13)
VAR b13_has_vashna = 0 // WIZ: Dagger of Vashna (Vet Special carry-over, inert in B13: 0 refs in P1-P3 helpers)
VAR b13_has_silver_bracers = 0 // WIZ: Silver Bracers (Vet Special carry-over, inert in B13)
VAR b13_has_helshezag = 0 // WIZ: Helshezag (Vet Special carry-over, inert toggle in B13: no P1-P3 mechanics read it)
VAR b13_has_kagonite = 0 // WIZ: Kagonite Chainmail (Vet Special carry-over, inert in B13)
VAR b13_has_scabbard = 0 // WIZ: Korlinium Scabbard (Vet Special carry-over, inert in B13)
VAR b13_cloud_immune = 0 // P2: sect277 cloud immunity flag (set in sect277; no combat effect coded)
VAR b13_dose_alether = 0 // P2: Alether doses held (R2: drink offers; Gallowbrush/Sabito inert-by-route)
VAR b13_dose_gallowbrush = 0 // P2: Gallowbrush doses held (R2: drink offers; Gallowbrush/Sabito inert-by-route)
VAR b13_dose_sabito = 0 // P2: Sabito doses held (R2: drink offers; Gallowbrush/Sabito inert-by-route)
VAR b13_dose_laumwort = 0 // P2: Laumwort doses held (R2: drink offers; Gallowbrush/Sabito inert-by-route)
VAR b13_dose_oede = 0 // P2: Oede doses held (R2: drink offers; Gallowbrush/Sabito inert-by-route)
VAR b13_alether_pending = 0 // R2: Alether drunk pre-combat (transfer to active at combat entry)
VAR b13_alether_active = 0 // R2: Alether +2 CS this fight (cleared by b13_clear_combat_flags)
VAR b13_last_starve = 3 // R2: actual END lost by last starve (clamped when END<3)
VAR b13_lost_item = "" // R1: named-loss report set by b13_lose_one_pack_item (sect prints it)

// ---------- P1: weapon bonuses ----------

=== function b13_wm_has_melee() ===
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

=== function b13_gwm_has_melee() ===
{ weapons ? Axe and b13_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b13_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b13_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b13_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b13_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b13_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b13_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b13_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b13_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b13_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b13_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b13_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b13_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b13_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b13_bonus_weaponmastery() ===
// P1: Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
{ b13_force_unarmed == 1:
    ~ return 0
}
{ b13_has_gm(GrandWeaponmastery) == 1 and b13_gwm_has_melee() == 1:
    ~ return 5
}
{ b13_has_retained(RetWeaponmastery) == 1 and b13_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b13_gwm_bow() ===
// P1: Grand Weaponmastery with Bow mastered (bow-shot RNT sects add their sect number).
{ b13_has_gm(GrandWeaponmastery) == 1 and b13_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P1: psychic bonuses (Kai-surge / Psi-surge / Mindblast, mutually exclusive) ----------

=== function b13_kai_active(immune_mb) ===
{ b13_kai_surge == 0:
    ~ return 0
}
{ b13_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b13_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b13_psi_active(immune_mb) ===
{ b13_kai_active(immune_mb) == 1:
    ~ return 0
}
{ b13_has_gm(KaiSurge) == 1 and immune_mb == 0 and b13_kai_immune == 0:
    ~ return 0
}
{ b13_psi_immune == 1:
    ~ return 0
}
{ b13_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b13_bonus_psychic(immune_mb) ===
// P1 priority (never simultaneous): Kai-surge toggle +8 (sect301 +10 via b13_kai_bonus),
// else GM Kai-surge Mindblast +4 free, else retained Psi-surge +4 (cost 2/round in combat fns),
// else retained Mindblast +2 free. Gates: surge needs END>6; per-combat immunity flags above;
// immune_mb arg blocks Mindblast only.
{ b13_kai_active(immune_mb) == 1:
    ~ return b13_kai_bonus
}
{ b13_has_gm(KaiSurge) == 1 and immune_mb == 0 and b13_kai_immune == 0:
    ~ return 4
}
{ b13_psi_active(immune_mb) == 1:
    ~ return 4
}
{ immune_mb == 0 and b13_kai_immune == 0:
    ~ return 2
}
~ return 0

=== function b13_bonus_alether() ===
// R2: Alether +2 CS for one fight (sect234/341 list); pending transfers at combat entry.
{ b13_alether_active == 1:
    ~ return 2
}
~ return 0

// ---------- P1: effective CS ----------

=== function b13_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1: forced-unarmed rounds: weapon bonuses off (Sommerswerd +8 cancelled here; WM/GWM
// suppressed in b13_bonus_weaponmastery).
{ b13_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// R1: retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear, not
// already suppressed) — not only in forced-unarmed rounds (P1 scope bug).
{ b13_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b13_bonus_weaponmastery()
~ cs = cs + b13_bonus_psychic(immune_mb)
~ cs = cs + b13_bonus_alether()
~ return cs

// ---------- P1: Bow / ammo helpers (takes wired P2; strict-fire gates P9) ----------

=== function b13_bow_held() ===
{ b13_has_bow == 1:
    ~ return 1
}
{ b13_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b13_use_arrow() ===
{ b13_bow_held() == 0:
    ~ return 0
}
{ b13_arrows > 0:
    ~ b13_arrows = b13_arrows - 1
    ~ return 1
}
~ return 0

// ---------- P1: combat flag clearing (all exits) ----------

=== function b13_clear_combat_flags() ===
~ clear_potion()
~ clear_alether()
~ b13_alether_active = 0
~ b13_alether_pending = 0
~ suppress_unarmed = 0
~ double_eloss = 0
~ b13_psi_immune = 0
~ b13_kai_immune = 0
~ b13_force_unarmed = 0
~ b13_unarmed_rounds = 0
~ b13_kai_surge = 0
~ b13_kai_bonus = 8
~ return 1

// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// R3: cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b13_win_rounds = 0
    ~ b13_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b13_win_rounds = 0
{ b13_has_gm(KaiSurge) == 1:
    ~ b13_kai_surge = 1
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
~ b13_alether_active = b13_alether_pending
~ b13_alether_pending = 0
- (loop)
~ round = round + 1
{ b13_unarmed_rounds > 0:
    { round <= b13_unarmed_rounds:
        ~ b13_force_unarmed = 1
    - else:
        ~ b13_force_unarmed = 0
    }
}
~ cs_now = b13_effective_cs(immune_mb)
~ ratio = b13_effective_cs(immune_mb) - ecs
~ kai_now = b13_kai_active(immune_mb)
~ psi_now = b13_psi_active(immune_mb)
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
{ b13_has_gm(Deliverance) == 1 and b13_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b13_deliverance_used = 1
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
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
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
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    ~ b13_win_rounds = 0
    ~ b13_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b13_win_rounds = 0
{ b13_has_gm(KaiSurge) == 1:
    ~ b13_kai_surge = 1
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
~ b13_alether_active = b13_alether_pending
~ b13_alether_pending = 0
- (loop)
~ round = round + 1
{ b13_unarmed_rounds > 0:
    { round <= b13_unarmed_rounds:
        ~ b13_force_unarmed = 1
    - else:
        ~ b13_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b13_effective_cs(immune_mb) + eff_delta
~ ratio = b13_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b13_kai_active(immune_mb)
~ psi_now = b13_psi_active(immune_mb)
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
{ b13_has_gm(Deliverance) == 1 and b13_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b13_deliverance_used = 1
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
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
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
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win-branch (timed win by rounds; no evade) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
{ lw_dead == 1:
    ~ b13_win_rounds = 0
    ~ b13_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b13_win_rounds = 0
{ b13_has_gm(KaiSurge) == 1:
    ~ b13_kai_surge = 1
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
~ b13_alether_active = b13_alether_pending
~ b13_alether_pending = 0
- (loop)
~ round = round + 1
{ b13_unarmed_rounds > 0:
    { round <= b13_unarmed_rounds:
        ~ b13_force_unarmed = 1
    - else:
        ~ b13_force_unarmed = 0
    }
}
~ cs_now = b13_effective_cs(immune_mb)
~ ratio = b13_effective_cs(immune_mb) - ecs
~ kai_now = b13_kai_active(immune_mb)
~ psi_now = b13_psi_active(immune_mb)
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
{ b13_has_gm(Deliverance) == 1 and b13_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b13_deliverance_used = 1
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
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b13_win_rounds = round
        ~ b13_clear_combat_flags()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: threshold-evade (elective evade once foe END <= threshold) ----------

=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, threshold) ===
{ lw_dead == 1:
    ~ b13_win_rounds = 0
    ~ b13_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b13_win_rounds = 0
{ b13_has_gm(KaiSurge) == 1:
    ~ b13_kai_surge = 1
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
~ b13_alether_active = b13_alether_pending
~ b13_alether_pending = 0
- (loop)
~ round = round + 1
{ b13_unarmed_rounds > 0:
    { round <= b13_unarmed_rounds:
        ~ b13_force_unarmed = 1
    - else:
        ~ b13_force_unarmed = 0
    }
}
~ cs_now = b13_effective_cs(immune_mb)
~ ratio = b13_effective_cs(immune_mb) - ecs
~ kai_now = b13_kai_active(immune_mb)
~ psi_now = b13_psi_active(immune_mb)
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
{ b13_has_gm(Deliverance) == 1 and b13_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b13_deliverance_used = 1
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
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and foe_end > threshold:
    -> loop
}
+ { allow_evade == 1 and foe_end <= threshold } [Evade!] **Evade!** ->
    ~ b13_win_rounds = round
    ~ b13_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P2: weapons total / offers (2-slot incl Bow; B12 pattern) ----------

=== function b13_weapons_total() ===
// P2: 2-weapon cap counts the Bow (and Vet Silver Bow) alongside LIST weapons.
~ return LIST_COUNT(weapons) + b13_has_bow + b13_has_silver_bow

=== b13_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b13_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon.] **Leave Weapon.** ->
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and b13_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b13_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b13_weapons_total() >= 2 and b13_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b13_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow of Duadon for {w}. Weapons: {weapons}.**
    ->->

=== b13_offer_bow ===
{ lw_dead == 1:
    ->->
}
{ b13_has_bow == 1:
    ->->
}
+ { b13_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b13_has_bow = 1
    {""}**Took Bow.**
    ->->
+ [Leave Weapon.] **Leave Weapon.** ->
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b13_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b13_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b13_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b13_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b13_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b13_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b13_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b13_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b13_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ { b13_weapons_total() >= 2 and b13_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b13_has_silver_bow = 0
    ~ b13_has_bow = 1
    {""}**Swapped Silver Bow of Duadon for Bow.**
    ->->

// ---------- P2: basic meal structure (Grand Huntmastery exempt; eat/starve consumption; P3 upgrades variants) ----------

=== function b13_require_meal() ===
// P2/P3: Grand Huntmastery hunt (2, no meal eaten) -> Meals (1) -> starve -3 END (0). Toolkit require_meal is inert here (Kai Hunting absent).
// P3: GH exemption unconditional per frontmatter (equipmnt/discplnz); sects name GH only (retained Huntmastery wording absent in meal sects), so no plain variant coded.
{ b13_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b13_last_starve = 3
- else:
    ~ b13_last_starve = lw_end
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// ---------- P3: retained Curing tick + Laumspur post-combat + Baylon consumable ----------

// P3: Curing +1 per non-combat section (fought==0 only; dead/full/retained guards).
// Amount 1 source: Book01 discplnz Healing entry (retained skill; B13 discplnz retained list qualitative only). Toolkit end_section_healing inert here (disciplines ()).
=== function b13_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b13_has_retained(RetCuring) == 0:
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

VAR b13_has_baylon_fungi = 0 // P3: Baylon's Bough Fungi (Backpack consumable, sect277; no take sect in B13, carry-over only, consumed in sect277 if held)

// P3: Laumspur +4 END after combat only (sects234/341 list + equipmnt; never pre-combat, caller win-gates). Doses tracked in toolkit laumspur (P2 offer_potions, 5 doses/jar).
=== function drink_b13_laumspur() ===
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

=== offer_b13_doses_pre ===
// R2: pre-combat dose offers (sect234/341 list: Alether +2 CS one fight only; Laumwort +2 END
// and Oede +10 END before or after combat). Returns instantly at 0 doses; choices loop.
{ lw_dead == 1:
    ->->
}
{ b13_dose_alether <= 0 and b13_dose_laumwort <= 0 and b13_dose_oede <= 0:
    ->->
}
- (loop)
{ b13_dose_alether <= 0 and b13_dose_laumwort <= 0 and b13_dose_oede <= 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Alether {b13_dose_alether}, Laumwort {b13_dose_laumwort}, Oede {b13_dose_oede} doses.**
+ { b13_dose_alether > 0 and b13_alether_pending == 0 } [Drink Alether.] **Drink Alether.** ->
    ~ b13_dose_alether = b13_dose_alether - 1
    ~ b13_alether_pending = 1
    {""}**Drank Alether (+2 CS this combat). Alether: {b13_dose_alether} doses.**
    -> loop
+ { b13_dose_laumwort > 0 and lw_end < lw_end_max } [Drink Laumwort.] **Drink Laumwort.** ->
    ~ temp lw13 = lw_end
    ~ b13_dose_laumwort = b13_dose_laumwort - 1
    ~ lw_end = lw_end + 2
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Drank Laumwort (+{lw_end - lw13} END). (END: {lw_end})**
    -> loop
+ { b13_dose_oede > 0 and lw_end < lw_end_max } [Drink Oede.] **Drink Oede.** ->
    ~ temp od13 = lw_end
    ~ b13_dose_oede = b13_dose_oede - 1
    ~ lw_end = lw_end + 10
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Drank Oede (+{lw_end - od13} END). (END: {lw_end})**
    -> loop
+ [Fight on.] **Fight on.** ->
    ->->

=== offer_b13_laumspur ===
// R2: post-combat offers (win-only caller gates in knots). Laumspur after combat only;
// Laumwort/Oede before-or-after per sect234/341 list. Loops until doses spent or END full.
{ lw_dead == 1:
    ->->
}
{ laumspur <= 0 and b13_dose_laumwort <= 0 and b13_dose_oede <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ laumspur <= 0 and b13_dose_laumwort <= 0 and b13_dose_oede <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur}, Laumwort {b13_dose_laumwort}, Oede {b13_dose_oede} doses.**
+ { laumspur > 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before13 = lw_end
    ~ drink_b13_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before13} END). (END: {lw_end})**
    -> loop
+ { b13_dose_laumwort > 0 } [Drink Laumwort.] **Drink Laumwort.** ->
    ~ temp lw13 = lw_end
    ~ b13_dose_laumwort = b13_dose_laumwort - 1
    ~ lw_end = lw_end + 2
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Drank Laumwort (+{lw_end - lw13} END). (END: {lw_end})**
    -> loop
+ { b13_dose_oede > 0 } [Drink Oede.] **Drink Oede.** ->
    ~ temp od13 = lw_end
    ~ b13_dose_oede = b13_dose_oede - 1
    ~ lw_end = lw_end + 10
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Drank Oede (+{lw_end - od13} END). (END: {lw_end})**
    -> loop
+ [Keep potions.] **Keep potions.** ->
    ->->

// ---------- P2: pack-item loss (lose two items; deterministic order) ----------

=== function b13_lose_one_pack_item() ===
// P2 deterministic order kept; R1: sets b13_lost_item (caller prints it loud) and dose
// jars join the pool (counted in pack_used but previously never losable).
// Positional exactness (sects63 3+4 / 249 2+4 / 329 1+3) impossible: toggles/doses are
// unordered VARs, player list order unrecorded (B9/B11 order-simplified precedent).
{ pack ? Rope:
    ~ b13_lost_item = "Rope"
    ~ remove_one_pack_item()
    ~ return 1
}
{ pack ? Herbs:
    ~ b13_lost_item = "Laumspur"
    ~ remove_one_pack_item()
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b13_lost_item = "Backpack Item"
    ~ return 1
}
{ b13_has_tobacco == 1:
    ~ b13_has_tobacco = 0
    ~ b13_lost_item = "Pouch of Tobacco"
    ~ return 1
}
{ b13_has_copper_bowl == 1:
    ~ b13_has_copper_bowl = 0
    ~ b13_lost_item = "Copper Bowl"
    ~ return 1
}
{ b13_has_jar_berries == 1:
    ~ b13_has_jar_berries = 0
    ~ b13_lost_item = "Jar of Black Berries"
    ~ return 1
}
{ b13_has_mirror == 1:
    ~ b13_has_mirror = 0
    ~ b13_lost_item = "Mirror"
    ~ return 1
}
{ b13_has_copper_key == 1:
    ~ b13_has_copper_key = 0
    ~ b13_lost_item = "Copper Key"
    ~ return 1
}
{ b13_has_cener_mask == 1:
    ~ b13_has_cener_mask = 0
    ~ b13_lost_item = "Cener Mask"
    ~ return 1
}
{ b13_has_cener_robe == 1:
    ~ b13_has_cener_robe = 0
    ~ b13_lost_item = "Cener Robe"
    ~ return 1
}
{ b13_has_baylon_fungi == 1:
    ~ b13_has_baylon_fungi = 0
    ~ b13_lost_item = "Baylon's Bough Fungi"
    ~ return 1
}
{ b13_dose_alether > 0:
    ~ b13_dose_alether = 0
    ~ b13_lost_item = "Alether"
    ~ return 1
}
{ b13_dose_gallowbrush > 0:
    ~ b13_dose_gallowbrush = 0
    ~ b13_lost_item = "Gallowbrush"
    ~ return 1
}
{ b13_dose_sabito > 0:
    ~ b13_dose_sabito = 0
    ~ b13_lost_item = "Sabito"
    ~ return 1
}
{ b13_dose_laumwort > 0:
    ~ b13_dose_laumwort = 0
    ~ b13_lost_item = "Laumwort"
    ~ return 1
}
{ b13_dose_oede > 0:
    ~ b13_dose_oede = 0
    ~ b13_lost_item = "Oede"
    ~ return 1
}
~ b13_lost_item = ""
~ return 0

// ---------- P2/R2: potion stock tunnel (sects 234/341; one-or-more jars; Laumspur top-up jar13) ----------

=== b13_offer_potions ===
// R1: raw allows keeping one OR MORE jars; tunnel loops to Leave (dup-gated takes).
// R2: Laumspur jar tops up existing doses (temp jar13 = one jar per visit).
{ lw_dead == 1:
    ->->
}
~ temp jar13 = 0
- (loop)
+ { jar13 == 0 and (laumspur > 0 or pack_used() < pack_cap) } [Take Laumspur.] **Take Laumspur.** ->
    ~ jar13 = 1
    ~ temp gotpot = add_laumspur(5)
    {""}**Took {gotpot} doses of Laumspur. Laumspur: {laumspur}.**
    -> loop
+ { b13_dose_alether == 0 and pack_used() < pack_cap } [Take Alether.] **Take Alether.** ->
    ~ b13_dose_alether = 4
    {""}**Took 4 doses of Alether (Backpack).**
    -> loop
+ { b13_dose_gallowbrush == 0 and pack_used() < pack_cap } [Take Gallowbrush.] **Take Gallowbrush.** ->
    ~ b13_dose_gallowbrush = 2
    {""}**Took 2 doses of Gallowbrush (Backpack).**
    -> loop
+ { b13_dose_sabito == 0 and pack_used() < pack_cap } [Take Sabito.] **Take Sabito.** ->
    ~ b13_dose_sabito = 2
    {""}**Took 2 doses of Sabito (Backpack).**
    -> loop
+ { b13_dose_laumwort == 0 and pack_used() < pack_cap } [Take Laumwort.] **Take Laumwort.** ->
    ~ b13_dose_laumwort = 3
    {""}**Took 3 doses of Laumwort (Backpack).**
    -> loop
+ { b13_dose_oede == 0 and pack_used() < pack_cap } [Take Oede.] **Take Oede.** ->
    ~ b13_dose_oede = 1
    {""}**Took 1 dose of Oede (Backpack).**
    -> loop
+ [Leave the potions.] **Leave the potions.** ->
    ->->

// ---------- WIZ: character creation (New 4-of-12 GM + GWM 2-of-10 + kit 5-of-9, Veteran steppers + carry-over) ----------
// Source numbers (frontmatter): New CS 25+RNT, END 30+RNT, Gold 20+RNT (RNT 0 counts 0);
// pick exactly 4 of 12 Grand Master Disciplines (rank Kai Grand Defender); Grand Weaponmastery
// picks exactly 2 mastered weapons of 10; kit exactly 5 of 9 + Map/Backpack free (Quiver 6 Arrows,
// 4 Meals, Rope, Laumspur 1 dose, Sword/Bow/Axe/Spear/Dagger; Weapons cap 2, Backpack cap 10).
// Veteran: CS/END carried (steppers bounded by New creation ranges 25-34/30-39, no source cap stated;
// B12 precedent, see decisions.log wiz-stepper-bounds); carried Gold 0-50 + pouch roll RNT+20 capped 50;
// fresh pick 4 GM + GWM 2 (all Kai/Magnakai retained); Weapons <=2 + Bow/Quiver6; 10 Special carry-overs
// (gamerulz list) Yes/No chain; Backpack Rope/Laumspur1/Baylon + Meals stepper (pack cap 10).
// Both paths: pack_cap=10 before any pack offer, retained populated, Deliverance/Kai-surge flags reset.
// B12 wizard clone-adapt: dispatcher choose_path, paged pickers (visible <=8), undo stacks, steppers.

VAR b13_undo1 = ()
VAR b13_undo2 = ()
VAR b13_undo3 = ()
VAR b13_undo4 = ()
VAR b13_gwm_undo1 = ()
VAR b13_gwm_undo2 = ()
VAR b13_pouch_rolled = 0 // WIZ: Veteran pouch RNT+20 roll-once flag (Back loops must not re-roll)

// WIZ: rank ladder by Grand Master count (levels list: Defender4 Guardian5 SunKnight6 SunLord7
// SunThane8 GrandThane9 GrandCrown10 SunPrince11 SupremeMaster12; creation starts at 4).
=== function b13_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b13_is_defender() ===
{ LIST_COUNT(grand_master) >= 4:
    ~ return 1
}
~ return 0

=== function b13_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

=== function b13_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

=== function b13_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

=== function b13_is_sun_thane() ===
{ LIST_COUNT(grand_master) >= 8:
    ~ return 1
}
~ return 0

=== function b13_is_grand_thane() ===
{ LIST_COUNT(grand_master) >= 9:
    ~ return 1
}
~ return 0

=== function b13_is_grand_crown() ===
{ LIST_COUNT(grand_master) >= 10:
    ~ return 1
}
~ return 0

=== function b13_is_sun_prince() ===
{ LIST_COUNT(grand_master) >= 11:
    ~ return 1
}
~ return 0

=== function b13_is_supreme_master() ===
{ LIST_COUNT(grand_master) >= 12:
    ~ return 1
}
~ return 0

// WIZ: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b13_reset_gear() ===
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b13_has_bow = 0
~ b13_arrows = 0
~ b13_has_quiver = 0
~ b13_has_cener_robe = 0
~ b13_has_cener_mask = 0
~ b13_has_worn_robe = 0
~ b13_has_worn_mask = 0
~ b13_lost_item = ""
~ b13_has_copper_key = 0
~ b13_has_mirror = 0
~ b13_has_jar_berries = 0
~ b13_has_tobacco = 0
~ b13_has_copper_bowl = 0
~ b13_has_gold_key = 0
~ b13_has_map_mogaruith = 0
~ b13_has_restrainer = 0
~ b13_has_silver_bow = 0
~ b13_has_jewelled_mace = 0
~ b13_has_vashna = 0
~ b13_has_silver_bracers = 0
~ b13_has_helshezag = 0
~ b13_has_kagonite = 0
~ b13_has_scabbard = 0
~ b13_has_baylon_fungi = 0
~ b13_cloud_immune = 0
~ b13_dose_alether = 0
~ b13_dose_gallowbrush = 0
~ b13_dose_sabito = 0
~ b13_dose_laumwort = 0
~ b13_dose_oede = 0
~ b13_alether_pending = 0
~ b13_alether_active = 0
~ b13_last_starve = 3
~ return 1

// WIZ: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b13_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b13_gwm = ()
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
~ b13_undo1 = ()
~ b13_undo2 = ()
~ b13_undo3 = ()
~ b13_undo4 = ()
~ b13_gwm_undo1 = ()
~ b13_gwm_undo2 = ()
~ b13_pouch_rolled = 0
~ b13_psi_immune = 0
~ b13_kai_immune = 0
~ b13_force_unarmed = 0
~ b13_unarmed_rounds = 0
~ b13_win_rounds = 0
~ b13_kai_surge = 0
~ b13_kai_bonus = 8
~ b13_deliverance_used = 0
~ b13_reset_gear()
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b13_gm_can_undo(page) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= 4:
    ~ return 0
}
~ return 1

=== b13_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b13_undo1 = d
}
{ n == 1:
    ~ b13_undo2 = d
}
{ n == 2:
    ~ b13_undo3 = d
}
{ n == 3:
    ~ b13_undo4 = d
}
~ grand_master += d
->->

=== b13_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 4:
    ~ grand_master -= b13_undo4
    ~ b13_undo4 = ()
}
{ n == 3:
    ~ grand_master -= b13_undo3
    ~ b13_undo3 = ()
}
{ n == 2:
    ~ grand_master -= b13_undo2
    ~ b13_undo2 = ()
}
{ n == 1:
    ~ grand_master -= b13_undo1
    ~ b13_undo1 = ()
}
->->

=== function b13_gwm_can_undo(page) ===
{ LIST_COUNT(b13_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b13_gwm) >= 2:
    ~ return 0
}
~ return 1

=== b13_gwm_learn(w) ===
~ temp n = LIST_COUNT(b13_gwm)
{ n == 0:
    ~ b13_gwm_undo1 = w
}
{ n == 1:
    ~ b13_gwm_undo2 = w
}
~ b13_gwm += w
->->

=== b13_gwm_undo ===
~ temp n = LIST_COUNT(b13_gwm)
{ n == 2:
    ~ b13_gwm -= b13_gwm_undo2
    ~ b13_gwm_undo2 = ()
}
{ n == 1:
    ~ b13_gwm -= b13_gwm_undo1
    ~ b13_gwm_undo1 = ()
}
->->

=== function b13_can_take_bow() ===
{ b13_bow_held() == 1:
    ~ return 0
}
{ b13_weapons_total() >= 2:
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

// Veteran: CS/END steppers (25-34/30-39) + carried Gold 0-50 + pouch RNT+20 (once, cap 50)
// + fresh 4 GM + GWM 2 + Weapons <=2 + Bow/Quiver6 + 10 Specials Yes/No + Rope/Laumspur/Baylon/Meals.
=== veteran_character ===
~ b13_wiz_reset()
~ veteran_mode = 1
~ lw_cs = 25
~ lw_end_max = 30
~ lw_end = 30
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (25-34).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 25:
        ~ lw_cs = 25
    }
    { lw_cs > 34:
        ~ lw_cs = 34
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 25:
        ~ lw_cs = 25
    }
    { lw_cs > 34:
        ~ lw_cs = 34
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 25:
        ~ lw_cs = 25
    }
    { lw_cs > 34:
        ~ lw_cs = 34
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 25:
        ~ lw_cs = 25
    }
    { lw_cs > 34:
        ~ lw_cs = 34
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (30-39).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 30:
        ~ lw_end_max = 30
    }
    { lw_end_max > 39:
        ~ lw_end_max = 39
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 30:
        ~ lw_end_max = 30
    }
    { lw_end_max > 39:
        ~ lw_end_max = 39
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 30:
        ~ lw_end_max = 30
    }
    { lw_end_max > 39:
        ~ lw_end_max = 39
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 30:
        ~ lw_end_max = 30
    }
    { lw_end_max > 39:
        ~ lw_end_max = 39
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
~ temp pouch_before13 = gold
{ b13_pouch_rolled == 0:
    ~ pouch = roll_rnt() + 20
    ~ add_gold(pouch)
    ~ b13_pouch_rolled = 1
    {""}**Pouch +{gold - pouch_before13} Gold Crowns. Gold {gold}/50.**
}
-> vet_disc
- (vet_disc)
{ LIST_COUNT(grand_master) >= 4:
    -> vet_disc_review
}
// WIZ: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b13_has_gm(GrandWeaponmastery) == 0:
    ~ b13_gwm = ()
    ~ b13_gwm_undo1 = ()
    ~ b13_gwm_undo2 = ()
}
{""}**Veteran: choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Defender.**
+ { page == 0 and not b13_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b13_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b13_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b13_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b13_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b13_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b13_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b13_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b13_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b13_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b13_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b13_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b13_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b13_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b13_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b13_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b13_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b13_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b13_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b13_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b13_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b13_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b13_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b13_learn_gm(KaiAlchemy) -> vet_disc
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
+ { b13_gm_can_undo(page) == 1 } [Undo last] **Undo last** -> b13_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b13_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b13_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b13_gwm = ()
    ~ b13_gwm_undo1 = ()
    ~ b13_gwm_undo2 = ()
    -> vet_weapons
}
- (vet_gwm_pick)
{ LIST_COUNT(b13_gwm) >= 2:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b13_gwm)} left.) Picked: {b13_gwm}.**
+ { wm_page == 0 and not (b13_gwm ? GWM_Axe) } [Axe] **Axe** -> b13_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_Sword) } [Sword] **Sword** -> b13_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b13_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b13_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_Mace) } [Mace] **Mace** -> b13_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b13_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Spear) } [Spear] **Spear** -> b13_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b13_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b13_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Bow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b13_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b13_gwm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b13_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 2: {b13_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b13_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow and Silver Bow count). ({weapons} Bow {b13_has_bow} Silver Bow {b13_has_silver_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b13_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b13_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b13_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b13_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b13_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b13_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b13_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b13_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b13_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
{""}**Veteran: carry Bow? (counts to 2 Weapon slots.)**
+ { b13_has_bow == 1 or b13_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b13_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b13_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b13_has_quiver = 1
    ~ b13_arrows = 6
    -> vet_sp_somm
+ [No Quiver] **No Quiver** ->
    ~ b13_has_quiver = 0
    ~ b13_arrows = 0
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
    ~ b13_has_vashna = 1
    -> vet_sp_bracers
+ [No Dagger of Vashna] **No Dagger of Vashna** ->
    ~ b13_has_vashna = 0
    -> vet_sp_bracers
+ [Back] **Back** -> vet_sp_crystal
- (vet_sp_bracers)
{""}**Veteran: carry Silver Bracers? (Special)**
+ [Yes Silver Bracers] **Yes Silver Bracers** ->
    ~ b13_has_silver_bracers = 1
    -> vet_sp_jewelmace
+ [No Silver Bracers] **No Silver Bracers** ->
    ~ b13_has_silver_bracers = 0
    -> vet_sp_jewelmace
+ [Back] **Back** -> vet_sp_vashna
- (vet_sp_jewelmace)
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Jewelled Mace] **Yes Jewelled Mace** ->
    ~ b13_has_jewelled_mace = 1
    -> vet_sp_silverbow
+ [No Jewelled Mace] **No Jewelled Mace** ->
    ~ b13_has_jewelled_mace = 0
    -> vet_sp_silverbow
+ [Back] **Back** -> vet_sp_bracers
- (vet_sp_silverbow)
{""}**Veteran: carry Silver Bow of Duadon? (counts to 2 Weapon slots)**
+ { b13_weapons_total() < 2 or b13_has_silver_bow == 1 } [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b13_has_silver_bow = 1
    -> vet_sp_helshezag
+ [No Silver Bow] **No Silver Bow** ->
    ~ b13_has_silver_bow = 0
    -> vet_sp_helshezag
+ [Back] **Back** -> vet_sp_jewelmace
- (vet_sp_helshezag)
{""}**Veteran: carry Helshezag? (Special)**
+ [Yes Helshezag] **Yes Helshezag** ->
    ~ b13_has_helshezag = 1
    -> vet_sp_kagonite
+ [No Helshezag] **No Helshezag** ->
    ~ b13_has_helshezag = 0
    -> vet_sp_kagonite
+ [Back] **Back** -> vet_sp_silverbow
- (vet_sp_kagonite)
{""}**Veteran: carry Kagonite Chainmail? (Special)**
+ [Yes Kagonite Chainmail] **Yes Kagonite Chainmail** ->
    ~ b13_has_kagonite = 1
    -> vet_sp_scabbard
+ [No Kagonite Chainmail] **No Kagonite Chainmail** ->
    ~ b13_has_kagonite = 0
    -> vet_sp_scabbard
+ [Back] **Back** -> vet_sp_helshezag
- (vet_sp_scabbard)
{""}**Veteran: carry Korlinium Scabbard? (Special)**
+ [Yes Korlinium Scabbard] **Yes Korlinium Scabbard** ->
    ~ b13_has_scabbard = 1
    -> vet_pack_rope
+ [No Korlinium Scabbard] **No Korlinium Scabbard** ->
    ~ b13_has_scabbard = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_kagonite
- (vet_pack_rope)
{""}**Veteran: carry Rope? (Backpack)**
+ { has_backpack == 1 and pack_used() + 1 <= pack_cap } [Yes Rope] **Yes Rope** ->
    ~ add_pack(Rope)
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    ~ pack -= Rope
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_sp_scabbard
- (vet_pack_laumspur)
{""}**Veteran: carry Laumspur Potion? (Backpack, 1 dose, +4 END after combat)**
+ { has_backpack == 1 and laumspur == 0 and pack_used() + 1 <= pack_cap } [Yes Laumspur] **Yes Laumspur** ->
    ~ add_laumspur(1)
    -> vet_pack_baylon
+ [No Laumspur] **No Laumspur** ->
    ~ laumspur = 0
    ~ pack -= Herbs
    -> vet_pack_baylon
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_baylon)
{""}**Veteran: carry Baylon Fungi? (Backpack)**
+ { has_backpack == 1 and b13_has_baylon_fungi == 0 and pack_used() + 1 <= pack_cap } [Yes Baylon Fungi] **Yes Baylon Fungi** ->
    ~ b13_has_baylon_fungi = 1
    -> vet_meals
+ [No Baylon Fungi] **No Baylon Fungi** ->
    ~ b13_has_baylon_fungi = 0
    -> vet_meals
+ [Back] **Back** -> vet_pack_laumspur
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
+ [Back] **Back** -> vet_pack_baylon
- (vet_review)
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b13_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Weapons {weapons}. Bow {b13_has_bow}. Silver Bow {b13_has_silver_bow}. Arrows {b13_arrows}. Meals {meals}/10, Pack {pack}, Special {special}. Rank Kai Grand Defender.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
{""}**Meals {meals}/10, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b13_has_bow}, Silver Bow {b13_has_silver_bow}, Arrows {b13_arrows}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

// New: RNT CS 25+/END 30+/Gold 20+ (reroll at stats) + pick 4 GM + GWM 2 + kit exactly 5-of-9 + Map.
=== new_character_new ===
~ b13_wiz_reset()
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
{ b13_has_gm(GrandWeaponmastery) == 0:
    ~ b13_gwm = ()
    ~ b13_gwm_undo1 = ()
    ~ b13_gwm_undo2 = ()
}
{""}**Choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
+ { page == 0 and not b13_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b13_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b13_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b13_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b13_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b13_learn_gm(Deliverance) -> pick
+ { page == 0 and not b13_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b13_learn_gm(Assimilance) -> pick
+ { page == 1 and not b13_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b13_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b13_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b13_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b13_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b13_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b13_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b13_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b13_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b13_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b13_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b13_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b13_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b13_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b13_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b13_learn_gm(KaiAlchemy) -> pick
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
+ { b13_gm_can_undo(page) == 1 } [Undo last] **Undo last** -> b13_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b13_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b13_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b13_gwm = ()
    ~ b13_gwm_undo1 = ()
    ~ b13_gwm_undo2 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b13_gwm) >= 2:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b13_gwm)} left.) Picked: {b13_gwm}.**
+ { wm_page == 0 and not (b13_gwm ? GWM_Axe) } [Axe] **Axe** -> b13_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_Sword) } [Sword] **Sword** -> b13_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b13_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b13_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b13_gwm ? GWM_Mace) } [Mace] **Mace** -> b13_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b13_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Spear) } [Spear] **Spear** -> b13_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b13_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b13_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b13_gwm ? GWM_Bow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b13_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b13_gwm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b13_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 2: {b13_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b13_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b13_reset_gear()
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
{""}**Outfitting: choose exactly 5 of 9 ({5 - kit_picks} left). Weapons {weapons}. Bow {b13_has_bow}. Arrows {b13_arrows}. Meals {meals}. Pack {pack}. Special {special}. Map and Backpack free.**
+ { kit_page == 0 and not (weapons ? Sword) and b13_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b13_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b13_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b13_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b13_has_quiver = 1
    ~ b13_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Axe) and b13_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and meals == 0 and pack_used() + 4 <= pack_cap } [4 Meals] **4 Meals** ->
    ~ add_meals(4)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and pack ? Rope == 0 and pack_used() + 1 <= pack_cap } [Rope] **Rope** ->
    ~ add_pack(Rope)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Spear) and b13_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Dagger) and b13_weapons_total() < 2 } [Dagger] **Dagger** ->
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
{ b13_bow_held() == 1 and b13_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Defender.**
{""}**Meals {meals}/10, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b13_has_bow}, Arrows {b13_arrows}.**
{""}**Grand Master: {grand_master}. GWM {b13_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
