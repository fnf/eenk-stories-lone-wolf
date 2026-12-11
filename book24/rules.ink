// P6 FINAL (Dec 11): pipeline complete P1-P6+QA-GATE (see decisions.log
// p6-*/qa-*). Phase banners below are historical stage notes
// superseded by the P2-P5 re-derivations recorded in decisions.log;
// the mechanics below are final B24.
// === Book 24 rules.ink - P2 mechanics (see decisions.log p2-*) ===
// B24 P2 re-derived from Rune War (24rw) source Dec 11 (levels/discplnz/
// equipmnt/gamerulz/imprvdsc + sect maintexts; B22 GC precedent, NOT the
// B23 clone pouch): single Belt Pouch in Gold Crowns cap 50 on the shared
// `gold` VAR (ruling B; helpers b24_gain_gold/b24_pay_gold clamp 0..50 and
// return the ACTUAL delta), rank contract b24_rank_level VAR (levels.htm
// order Senior5/Superior6/Sentinel7/Defender8/Guardian9/Sun Knight10/
// Sun Lord11/Sun Thane12/Grand Thane13/Grand Crown14/Sun Prince15;
// P3 wizard sets 5/6/7/8 per completions, P2 gates read the helpers only
// with >= semantics per ruling D), meal helpers (b24_require_meal
// GH-exempt x19 + b24_require_meal_forced no-exemption x4 sects13/63/
// 162/194), B24 item toggles wired into pack_used / special_count /
// lose pools / reset (lab potions sects128/274, Ghilev sect225, Phosphor
// Bomb sect186, Tekaro Chalice sects91/310, Mace+Shovel sects71/323,
// workshop tools sect79, Bowl/Mirror/Pitcher/Flute sect292, Kai Clothes
// 2-slot sects156/348, Dungeon Keys sects54/165, Red/Blue/Yellow vials
// sects256/349, Skull-Tor Wristband + Battle-map cap-excluded sect343).
// No confiscation asterisk exists in B24 (verified: 0 confiscation
// setters coded; clone confiscation flags below stay inert parity with
// 0 B24 setters), no second currency is coded (sects91/310 silver-coin
// flavour bags carry no amount; 10000-Gold-Crown bounties sects42/226/
// 267 are poster flavour, no txn).
// P3 (Dec 11): character-creation wizard re-derived below per ruling A
// (4-path variable veteran New Senior5 / 1-completion Superior6 /
// 2-completion Sentinel7 / 3-completion Defender8, GWM quota 1-4,
// GC cap-50 pouch per ruling B, B24 kit Axe/Broadsword/Lute;
// see decisions.log wiz-*/p3-*).
// Combat-special clone sections (immunity families, Karvas temps, named
// Kai triggers, offer knots) are likewise P5-owned placeholders: sect
// setters for B24 shapes are coded at P5; clone helpers with 0 B24 sect
// setters stay inert parity until then.
// rules.ink - Book 24 per-book extensions + character-creation wizard.
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0: Grand Master disciplines (16; the grand_master LIST holds the
// discipline tokens, empty until the wizard picks 5). All Kai+Magnakai
// retained in the Retained list below, populated by default in wiz_reset;
// toolkit disciplines stays ().
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship // P3(B23): 16 GM disciplines (discplnz: 12 prior pool + Astrology/Herbmastery/Elementalism/Bardsmanship)
VAR grand_master = ()

=== function b24_has_gm(d) ===
~ return grand_master ? d

// Rank helpers (B24 P2): rank is the b24_rank_level VAR (levels.htm
// order: Senior 5 discs / Superior 6 / Sentinel 7 / Defender 8 /
// Guardian 9 / Sun Knight 10 / Sun Lord 11 / Sun Thane 12 / Grand
// Thane 13 / Grand Crown 14 / Sun Prince 15). The P3 wizard sets the
// VAR per completion count (New Senior 5 / 1-completion Superior 6 /
// 2-completion Sentinel 7 / 3-completion Defender 8; ruling A) and
// wiz_reset clears it to 5 at creation entry. Rank is attainment: a
// forfeited discipline (sects61/289/334) does not lower it. P2 gates
// read these helpers with >= semantics (ruling D): Defender gates
// fire at Defender-or-higher, Superior gates at Superior-or-higher
// (sect70 print wording is exact-rank but its complement says
// yet-to-attain, so >= is the print-faithful reading).
=== function b24_rank() ===
~ return b24_rank_level

=== function b24_is_senior() ===
// Senior rank helper (rank level exactly 5; the New path).
{ b24_rank_level == 5:
    ~ return 1
}
~ return 0

=== function b24_is_superior() ===
// Superior-or-higher helper (rank level >= 6). Readers: sect70
// Animal Mastery gate, sect174 Assimilance gate (both print
// Superior wording; >= per ruling D audit in decisions p2-gates).
{ b24_rank_level >= 6:
    ~ return 1
}
~ return 0

=== function b24_is_sentinel() ===
// Sentinel-or-higher helper (rank level >= 7). Readers: the eight
// Grand Pathsmanship + Sentinel-or-higher sects ->51.
{ b24_rank_level >= 7:
    ~ return 1
}
~ return 0

=== function b24_is_defender() ===
// Defender-or-higher helper (rank level >= 8). Readers: sect5
// Deliverance, sects23/141 Bardsmanship, sect35 Elementalism,
// sect82 Elementalism (print wording exact Defender; >= per ruling D).
{ b24_rank_level >= 8:
    ~ return 1
}
~ return 0

=== function b24_is_guardian() ===
// Guardian-or-higher helper (rank level >= 9; inert at B24 start
// quotas 5-8, kept for ladder completeness / clone combat readers).
{ b24_rank_level >= 9:
    ~ return 1
}
~ return 0

=== function b24_is_sun_knight() ===
// Sun Knight helper (rank level >= 10; inert parity, no B24 readers
// beyond the clone two-handed gate which needs a 0-setter flag).
{ b24_rank_level >= 10:
    ~ return 1
}
~ return 0

=== function b24_is_sun_lord() ===
// Sun Lord rank helper (rank level >= 11; inert parity).
{ b24_rank_level >= 11:
    ~ return 1
}
~ return 0

=== function b24_is_sun_thane() ===
// Sun Thane rank helper (rank level >= 12; inert parity).
{ b24_rank_level >= 12:
    ~ return 1
}
~ return 0

=== function b24_is_grand_thane() ===
// Grand Thane rank helper (rank level >= 13; inert parity).
{ b24_rank_level >= 13:
    ~ return 1
}
~ return 0

=== function b24_is_grand_crown() ===
// Grand Crown rank helper (rank level >= 14; inert parity).
{ b24_rank_level >= 14:
    ~ return 1
}
~ return 0

// Sun Prince rank helper (rank level >= 15; inert parity -- B24 start
// quotas are 5/6/7/8 discs, so the clone Kai-ray readers of this
// helper never fire; no tier mechanics coded).
=== function b24_is_sun_prince() ===
{ b24_rank_level >= 15:
    ~ return 1
}
~ return 0

// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b24_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each, Platinum Ingot 1 slot). Toolkit calls pack_used/add_pack;
// cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b24_has_rope + b24_has_sabito + b24_has_stone_bowl + b24_has_crystal_tiara + b24_has_coil_rope + b24_has_small_sack + b24_has_spyglass + b24_has_talisman_of_ishir + b24_has_matho_potion + b24_has_oede + b24_has_tinderbox + b24_has_blanket + b24_has_boar_whip + b24_has_hammer + b24_has_lantern + b24_has_mirror + b24_has_tobacco + b24_has_military_pass + b24_has_map_palmyrion + b24_has_flask_of_aquas + b24_has_naphtha_bomb + b24_has_platinum_ingot + b24_has_shamath_potion + b24_has_muntaag_honey + b24_has_hourglass + b24_has_scented_oil + b24_has_candles + b24_has_slippers + b24_has_copper_cup + b24_has_lyre + b24_has_chalk_ball + b24_has_flute + b24_has_mustow + b24_has_sebaris + b24_has_gallowbrush + b24_has_alether + b24_cowana + b24_has_steel_flask + b24_has_pewter_goblet + b24_has_quill_pen + b24_has_pot_of_ink + b24_has_whip + b24_has_nhang_doll + b24_has_scava + b24_liera + b24_has_jewelled_knife + b24_has_silver_signet_ring + b24_has_rice_wine + b24_has_ivory_comb + b24_has_golden_horn + b24_has_jewelled_tankard + b24_has_seal + b24_has_graveweed + b24_has_mokradon + b24_has_volzoc + b24_has_ghilev + b24_has_phosphor_bomb + b24_has_tekaro_chalice + b24_has_shovel + b24_has_pliers + b24_has_pincers + b24_has_spike + b24_has_plane + b24_has_saw + b24_has_bowl + b24_has_pitcher + b24_has_kai_clothes + b24_has_kai_clothes + b24_has_lute // P2(B24): B24 Backpack toggles added (lab potions sects128/274 + Ghilev sect225 + Phosphor Bomb sect186 + Tekaro Chalice sects91/310 + Small Shovel sects71/323 + workshop tools sect79 + Bowl/Pitcher sect292; Kai Clothes counts 2 spaces sects156/348, term duplicated); B23/B22-clone toggles above remain inert parity (0 B24 setters except live-shared Hammer/Rope/Mirror/Flute)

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

// ---------- P0: combat state (inert parity defaults; sect setters are P1/P5) ----------

LIST B23GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b24_gwm = ()


VAR b24_psi_immune = 0
VAR b24_kai_immune = 0
// P5(B24): immunity families from B24 source wordings -- F1
// Mindblast-only x2 sects161/299 (immune_mb=1 at call; Kai-surge/
// Psi-surge open) / F2 all-but-Kai-surge x1 sect136 (Blue-Vial Zorkaan:
// normally immune, Kai-surge full effect if vial possessed;
// allbutkai_immune setter sect136) / F3 immune-to-all-psychic-forms
// x8 sects4/29/68/75/154/182/206/317 (kai_immune=1 + immune_mb=1).
// ray_only retained inert parity only (0 B24 setters; the Kai-ray
// Sun-Prince tier needs >=11 discs, unreachable at quotas 5/6/7/8).
// psychic_double/guardian_double readers likewise inert (0 B24 setters).
VAR b24_ray_only = 0
VAR b24_allbutkai_immune = 0 // P5(B24): family-F2 setter sect-side, cleared at combat exits (sect136 Blue-Vial Zorkaan caller only)
VAR b24_alether_active = 0 // P5(B23): Alether +2 CS this combat (own VAR; toolkit alether_active is the B3 +4 form, never set in B23)
VAR b24_kai_named_delta = 0 // P5(B24): named Kai Weapon trigger extra over the +5 base (Spawnsmite +1, Kaistar +2, Alema +2, Illuminatus +2), sect-side set, cleared at combat exits
VAR b24_combat_cs_mod = 0 // P5(B24): sect-side flat CS mod admitted per sect (Zorkaan variants/Kai-screen conditionals sects75/92/136/154/182/264/282; timed setter gate below stays inert parity with 0 B24 timed sects), cleared at combat exits
VAR b24_survive_rounds = 0 // P5(B24): stop-after-N-rounds shape (sect80 = 1 single-round loss-comparison; Zorkaan sects75/136/154/182 = 3 survive-3), sect-side set, cleared at combat exits
VAR b24_cs_mod_value = 0 // P5(B24): timed CS mod value (sect-side set; clone-loop gate writes b24_combat_cs_mod) -- inert parity, 0 B24 setters
VAR b24_cs_mod_from_round = 0 // P5(B24): first round the timed mod applies (0=inact; timed gate inert parity, 0 B24 sects)
VAR b24_cs_mod_to_round = 0 // P5(B24): last round the timed mod applies (0=unbounded; timed gate inert parity, 0 B24 sects)
VAR b24_last_lloss = 0 // P5(B24): last-round player CRT loss recorded by clones (sect80 comparison)
VAR b24_last_eloss = 0 // P5(B24): last-round enemy CRT loss recorded by clones (sect80 comparison)
// P5: Kai-ray once-per-combat latch (reset at every combat-clone entry)
VAR b24_kai_ray_used = 0
VAR b24_force_unarmed = 0
VAR b24_unarmed_rounds = 0
VAR b24_win_rounds = 0
VAR b24_kai_surge = 0
VAR b24_kai_bonus = 8
VAR b24_deliverance_used = 0
VAR b24_curing_used = 0 // P3(B22): Curing END restored this adventure (discplnz cap 10/adventure)
VAR b24_visited_bisutan = 0 // P3(B24): inert parity (0 B24 setters/readers; the cited earlier-book visited gate has no B24 analogue)
VAR b24_imp_animal_mastery = 0 // P3(B23): Superior improved flag only (imprvdsc Superior tier; flags only, no sect/combat readers)
VAR b24_imp_assimilance = 0 // P3(B23): Superior improved flag only (imprvdsc Superior tier; flags only, no sect/combat readers)
VAR b24_imp_astrology = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers list Astrology; flags only, no sect/combat readers)
VAR b24_imp_herbmastery = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers; flags only, no sect/combat readers)
VAR b24_imp_elementalism = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers; flags only, no sect/combat readers)
VAR b24_imp_bardsmanship = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers; flags only, no sect/combat readers)
VAR b24_imp_grand_weaponmastery = 0 // P3(B24): Sentinel-tier improved flag only (cumulative at Defender; imprvdsc Sentinel tier; flags only, no sect/combat readers)
VAR b24_imp_grand_pathsmanship = 0 // P3(B24): Sentinel-tier improved flag only (cumulative at Defender; imprvdsc Sentinel tier; flags only, no sect/combat readers)
VAR b24_imp_deliverance = 0 // P2(B24): Defender improved flag only (imprvdsc Defender tier; flags only per ruling D, wizard-synced at P3)
VAR b24_imp_telegnosis = 0 // P2(B24): Defender improved flag only (imprvdsc Defender tier; flags only per ruling D, wizard-synced at P3)
VAR b24_kai_weapon = "" // P3(B22): Kai Weapon name (equipmnt table, e.g. Spawnsmite); empty = none held
VAR b24_kai_weapon_type = "" // P3(B22): Kai Weapon type Axe/Sword/Broadsword (GWM-type stacking)
VAR b24_kai_name = "" // P3(B22): Kai name from kainame generate stage (flavour only, no sect reads it)
VAR b24_has_bow = 0
VAR b24_arrows = 0
VAR b24_arrows_saved = 0 // R2(B23): arrows snapshot at confiscation (asterisk-held; restored on return, cell loot additive)
VAR b24_psychic_double = 0
VAR b24_guardian_double = 0
VAR b24_kai_half = 0
VAR b24_flat_lloss = 0
VAR b24_somm_barred = 0
VAR b24_twohand_gate = 0
VAR b24_undead_double = 0
VAR b24_spike_dagger = 0
VAR b24_ignore_rounds = 0
VAR b24_eloss_half = 0 // P5(B24): halve enemy END losses this combat (sect53 Farmer's Son only), sect-side set, cleared at combat exits
VAR b24_ignore_eloss_rounds = 0 // P5(B24): enemy END losses ignored for the first N rounds (Guard Dogs sects101/265/312 = 2), sect-side set, cleared at combat exits
VAR b24_kai_cost = 1
VAR b24_tagazin_margin = 0
VAR b24_capped_lw_loss = 0
VAR b24_capped_foe_loss = 0

=== function b24_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b24_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b24_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b24_kai_weapon != "":
    ~ return 1
}
~ return 0

=== function b24_gwm_has_melee() ===
{ weapons ? Axe and b24_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b24_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b24_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b24_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b24_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b24_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b24_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b24_spike_dagger == 1 and b24_gwm ? GWM_Dagger:
    ~ return 1
}
// P3(B22): Kai Weapon counts for GWM when its type is mastered (equipmnt:
// GWM bonus for the Kai Weapon type stacks with the Kai Weapon +5).
{ b24_kai_weapon_type == "Axe" and b24_gwm ? GWM_Axe:
    ~ return 1
}
{ b24_kai_weapon_type == "Sword" and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ b24_kai_weapon_type == "Sword" and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b24_kai_weapon_type == "Broadsword" and b24_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b24_somm_barred == 0 and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b24_somm_barred == 0 and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b24_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b24_gwm_with_kai_type() ===
// P2(B24): Grand Weaponmastery held for the wielded Kai Weapon TYPE
// (sect178 RNT mod sentence). Mirrors the Kai Weapon terms of
// b24_gwm_has_melee (Short Sword mastery counts for a Sword-type Kai
// Weapon per the Sword-token precedent in gwm_has_melee).
{ b24_has_gm(GrandWeaponmastery) == 0:
    ~ return 0
}
{ b24_kai_weapon_type == "Axe" and b24_gwm ? GWM_Axe:
    ~ return 1
}
{ b24_kai_weapon_type == "Sword" and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ b24_kai_weapon_type == "Sword" and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b24_kai_weapon_type == "Broadsword" and b24_gwm ? GWM_Broadsword:
    ~ return 1
}
~ return 0

=== function b24_has_1h() ===
// Possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in B24 rules/toolkit; earlier-book proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed tokens (parity classification; inert terms 0 B24 setters, R1).
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (MagicSpear 0 grants in B24, parity term);
// Broadsword is a 2H token AND a B24 New-kit pick + sect237 armoury ware;
// Quarterstaff is a sect237 armoury ware only (not a B24 kit pick; kit =
// Axe/Broadsword/Lute per equipmnt) but classified 2H here.
// R1 parity: Somm term barred-guarded + spike_dagger term (latent parity with
// b24_wm_has_melee/b24_gwm_has_melee; setter sets disjoint today).
{ weapons ? Axe:
    ~ return 1
}
{ weapons ? Sword:
    ~ return 1
}
{ weapons ? Dagger:
    ~ return 1
}
{ weapons ? Mace:
    ~ return 1
}
{ weapons ? Warhammer:
    ~ return 1
}
{ weapons ? BoneSword:
    ~ return 1
}
{ b24_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b24_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b24_kai_weapon_type == "Axe":
    ~ return 1
}
{ b24_kai_weapon_type == "Sword":
    ~ return 1
}
~ return 0

=== function b24_gwm_has_1h() ===
// R1 parity: GWM mastered one-handed melee held (B17 two-handed-leg
// helper, 0 B24 setters): b24_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R1 parity: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b24_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b24_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b24_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b24_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b24_spike_dagger == 1 and b24_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b24_somm_barred == 0 and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b24_somm_barred == 0 and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b24_gwm ? GWM_Spear:
    ~ return 1
}
{ b24_kai_weapon_type == "Axe" and b24_gwm ? GWM_Axe:
    ~ return 1
}
{ b24_kai_weapon_type == "Sword" and b24_gwm ? GWM_Sword:
    ~ return 1
}
{ b24_kai_weapon_type == "Sword" and b24_gwm ? GWM_ShortSword:
    ~ return 1
}
~ return 0

=== function b24_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 parity (B17 two-handed fix; 0 B24 setters): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b24_has_1h). Possession proxy kept (no wielded state).
{ b24_force_unarmed == 1 or b24_gear_confiscated == 1: // R1(B24): confiscated gear = unarmed (flag inert parity 0 B24 setters; live setters sects101/312)
    ~ return 0
}
{ b24_twohand_gate == 1:
    { b24_has_gm(GrandWeaponmastery) == 1 and b24_is_sun_knight() == 1:
        { b24_gwm_has_melee() == 1:
            ~ return 5
        }
        { b24_has_retained(RetWeaponmastery) == 1 and b24_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b24_has_gm(GrandWeaponmastery) == 1 and b24_gwm_has_1h() == 1:
        ~ return 5
    }
    { b24_has_retained(RetWeaponmastery) == 1 and b24_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b24_has_gm(GrandWeaponmastery) == 1 and b24_gwm_has_melee() == 1:
    ~ return 5
}
{ b24_has_retained(RetWeaponmastery) == 1 and b24_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b24_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (bow-shot RNT mods land at P1/P4).
{ b24_has_gm(GrandWeaponmastery) == 1 and b24_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- psychic bonuses (Kai-surge / Psi-surge stack; Mindblast exclusive with Kai-surge) ----------

=== function b24_kai_active(immune_mb) ===
{ b24_kai_surge == 0:
    ~ return 0
}
{ b24_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b24_kai_immune == 1:
    ~ return 0
}
{ b24_psi_immune == 1:
    ~ return 0
}
{ b24_ray_only == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b24_psi_active(immune_mb) ===
// P3(B22): retained Psi-surge stacks with Kai-surge (P0 ruling; discplnz
// bars only Kai-surge+Mindblast simultaneously). When Kai-surge is active
// Psi-surge also applies (b24_bonus_psychic sums both; combat clones
// charge Kai-surge 1 END + Psi-surge 2 END per round). When Kai-surge is
// inactive the GM Mindblast fallback (+4 free) keeps precedence.
{ b24_psi_immune == 1:
    ~ return 0
}
{ b24_kai_immune == 1:
    ~ return 0
}
{ b24_ray_only == 1:
    ~ return 0
}
{ b24_allbutkai_immune == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b24_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b24_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b24_bonus_psychic(immune_mb) ===
// P3(B22) priority: Kai-surge toggle +8 AND retained Psi-surge +4 stack
// (P0 ruling, see b24_psi_active); else GM Kai-surge Mindblast +4 free
// (lesser Kai-surge use, exclusive with Kai-surge per discplnz); else
// retained Psi-surge +4 (cost 2/round in combat fns); else retained
// Mindblast +2 free. Gates: surges need END>6; per-combat immunity flags;
// immune_mb arg blocks Mindblast only.
// P5(B24) immunity families (B24 source wordings): F1 Mindblast-only
// sects161/299 (immune_mb=1 at call; Kai-surge +8 and Psi-surge open) /
// F3 immune-to-all-forms River Serpents sects4/29/68/206/317 (explicit
// all-forms wording) + Zorkaan sects75/154/182 (kai_immune=1 +
// immune_mb 0->1: every psychic form blocked) / F2 all-but-Kai-surge
// sect136 Blue-Vial Zorkaan only (allbutkai=1 + immune_mb 0->1:
// Kai-surge full effect, other forms blocked). Shadow Zorkaan sects
// 92/264/282 are temporarily vulnerable to all forms (no setter:
// immune_mb stays 0, all psychic forms open). psychic_double/
// guardian_double readers below are inert clone parity (0 B24
// setters, asserted enrich_p5).
~ temp base = 0
~ temp named_sub = 0
{ b24_kai_active(immune_mb) == 1:
    ~ base = base + b24_kai_bonus
    ~ named_sub = named_sub + b24_kai_bonus
    { b24_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b24_has_gm(KaiSurge) == 1 and immune_mb == 0 and b24_kai_immune == 0 and b24_psi_immune == 0 and b24_ray_only == 0 and b24_allbutkai_immune == 0:
    ~ base = 4
    ~ named_sub = named_sub + 4
}
{ base == 0 and b24_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b24_kai_immune == 0 and b24_psi_immune == 0 and b24_ray_only == 0 and b24_allbutkai_immune == 0:
    ~ base = 2
    ~ named_sub = named_sub + 2
}
{ b24_kai_half == 1:
    ~ base = base / 2
}
{ b24_psychic_double == 1:
    ~ base = base + named_sub
}
{ b24_guardian_double == 1 and b24_is_guardian() == 1 and b24_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b24_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P5(B24): forced-unarmed whole fight (sects101/312 setters): weapon
// bonuses off (Sommerswerd +8 cancelled here; WM/GWM suppressed in
// b24_bonus_weaponmastery).
{ b24_force_unarmed == 1 or b24_gear_confiscated == 1: // R1(B24): confiscated = unarmed (inert parity)
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// B24 inert parity: Sommerswerd barred this combat (0 B24 setters,
// asserted enrich_p5; reader only): Sommerswerd +8 suppressed (player
// fights with another weapon; no wielded-weapon state).
{ b24_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// B24 inert parity: Sommerswerd +4 reader below has 0 B24 setters/
// grants (asserted enrich_p5; B24 source sommerswerd census 0, series
// reset, wizards never grant it). Reader kept dead for clone parity.
{ has_sommerswerd() == 1 and b24_force_unarmed == 0 and b24_gear_confiscated == 0 and b24_somm_barred == 0:
    ~ cs = cs + 4
}
// B24 inert parity: Skarn-Ska +5 reader below has 0 B24 setters
// (asserted enrich_p5; no Skarn sentence in B24 source).
{ b24_has_skarn_ska == 1 and b24_force_unarmed == 0 and b24_gear_confiscated == 0:
    ~ cs = cs + 5
}
// Kai Weapon +5 CS base while wielded/possessed (equipmnt Kai Weapons
// table; possession proxy, no wielded state).
// P5(B24): NAMED triggers only (ruling C) -- the extra over the +5
// base is sect-side b24_kai_named_delta from equipmnt printed TOTALs:
// Spawnsmite total +6 (delta +1), Kaistar total +7 (delta +2), Alema
// total +7 (delta +2), Illuminatus total +7 (delta +2), each coded
// only at sects whose combat sentence names that weapon (see
// enrich_p5 census). The full situational table stays INERT (other
// six names 0 B24 sect hits, asserted). Weapon bonus: suppressed
// while forced unarmed.
{ b24_kai_weapon != "" and b24_force_unarmed == 0 and b24_gear_confiscated == 0:
    ~ cs = cs + 5
}
{ b24_kai_named_delta != 0 and b24_force_unarmed == 0 and b24_gear_confiscated == 0:
    ~ cs = cs + b24_kai_named_delta
}
// P5(B24): sect-side flat CS mod (B24 live sects75/92/136/154/182/
// 264/282 Zorkaan variants; timed gate below inert parity 0 B24 sects;
// cleared at every combat exit).
{ b24_combat_cs_mod != 0:
    ~ cs = cs + b24_combat_cs_mod
}
// B24 inert parity: Talisman of Defiance +2 CS reader (0 B24 source
// mentions, 0 chunk setters -- asserted enrich_p5; toggle settable only
// by the P3 veteran carryover builder, where declared it applies as in
// B22). Reader retained (a Special-Item bonus, not a weapon bonus).
// R2(B24) parity: seized under total confiscation in clone books, so
// no +2 while gear_confiscated (flag inert parity, 0 B24 setters).
{ b24_has_talisman_defiance == 1 and b24_gear_confiscated == 0:
    ~ cs = cs + 2
}
// R1: Kai Weapon held also cancels the toolkit -4 unarmed penalty
// (Kai Weapon is a wielded melee weapon carried as a Special Item, not
// in the weapons LIST, so unarmed_penalty() would otherwise net the
// +5 to +1 for Kai-only builds). Conditions mirror the penalty terms
// exactly; RetWeaponmastery holders take the undo below instead (one
// +4 cancel only, never both).
{ b24_kai_weapon != "" and b24_force_unarmed == 0 and b24_gear_confiscated == 0 and b24_has_retained(RetWeaponmastery) == 0 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// P5(B24): Alether +2 CS this combat while drunk (inert parity: 0 B24
// source mentions/setters; live B23 shop-sect166 form retained
// clone-only; own VAR b24_alether_active set by b24_offer_alether,
// cleared at every combat exit in b24_clear_combat_flags).
{ b24_alether_active == 1:
    ~ cs = cs + 2
}
// R2(B23): confiscated/forced-unarmed fighters are bare-handed in print
// even though the seized weapons LIST is retained (flag-only model), so
// apply the toolkit -4 here for LIST>0 (toolkit keys on LIST==0 only);
// Kai Weapon cancel above stays blocked while confiscated/forced (seized).
{ b24_force_unarmed == 1 or b24_gear_confiscated == 1:
    { suppress_unarmed == 0 and LIST_COUNT(weapons) > 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
        ~ cs = cs - 4
    }
}
// Retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B20, 0 grants), not already suppressed).
{ b24_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// R2(B23): RetWeaponmastery undo for the confiscated/forced LIST>0 case
// above (mutually exclusive with the LIST==0 undo: exactly one +4).
{ b24_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) > 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and (b24_force_unarmed == 1 or b24_gear_confiscated == 1):
    ~ cs = cs + 4
}
~ cs = cs + b24_bonus_weaponmastery()
~ cs = cs + b24_bonus_psychic(immune_mb)
~ return cs

// ---------- Bow / ammo helpers (takes wired at P2/P3; strict-fire gates/spends at P4) ----------

=== function b24_bow_held() ===
// Plain Bow or Vet Silver Bow of Duadon (bow_held sync at P3 wizard;
// strict firing gates/spends coded at P4).
{ b24_has_bow == 1:
    ~ return 1
}
{ b24_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b24_use_arrow() ===
{ b24_bow_held() == 0:
    ~ return 0
}
{ b24_arrows > 0:
    ~ b24_arrows = b24_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B24 census in decisions.log p2-takes) ----------

// ---------- P0: item toggles (inert parity placeholders; re-derived at P2) ----------

VAR b24_has_rope = 0
VAR b24_has_sabito = 0
VAR b24_has_stone_bowl = 0
VAR b24_has_crystal_tiara = 0
VAR b24_has_coil_rope = 0
VAR b24_has_small_sack = 0
VAR b24_has_spyglass = 0
VAR b24_has_iron_key = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_talisman_of_ishir = 0
VAR b24_has_matho_potion = 0
VAR b24_has_oede = 0
VAR b24_has_tinderbox = 0
VAR b24_has_blanket = 0
VAR b24_has_boar_whip = 0
VAR b24_has_hammer = 0
VAR b24_has_lantern = 0
VAR b24_has_mirror = 0
VAR b24_has_tobacco = 0
VAR b24_has_military_pass = 0
VAR b24_has_map_palmyrion = 0
VAR b24_has_flask_of_aquas = 0
VAR b24_has_naphtha_bomb = 0
VAR b24_has_platinum_ingot = 0
VAR b24_has_quiver = 0
VAR b24_has_onyx_key = 0
VAR b24_has_green_gem = 0
VAR b24_has_platinum_amulet = 0
VAR b24_has_power_spike = 0
VAR b24_has_korlinium = 0
VAR b24_has_dessi = 0
VAR b24_undead_foe = 0
VAR b24_last_starve = 3
VAR b24_lost_item = ""
VAR b24_has_vashna = 0
VAR b24_has_helshezag = 0
VAR b24_has_silver_bow = 0
VAR b24_has_silver_bracers = 0
VAR b24_has_jewelled_mace = 0
VAR b24_has_kagonite = 0
VAR b24_has_sun_crystal = 0
VAR b24_has_silver_seal = 0
VAR b24_has_helmet = 0
VAR b24_has_breastplate = 0
VAR b24_has_iron_disc = 0
VAR b24_has_bronze_disc = 0
VAR b24_has_ruby_ring = 0
VAR b24_has_gold_cup = 0
VAR b24_has_black_clasp = 0
VAR b24_has_wolfs_bane_amulet = 0
VAR b24_has_skarn_ska = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_tome_of_darkness = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_kunae_ring = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_nzapok_amulet = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_scarab_wingless_dragon = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_blue_diamond = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_shamath_potion = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_muntaag_honey = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_moonstone = 0 // P3(B24): Moonstone (Special; counted in b24_special_count but NEVER set in B24 -- no sect setter, no wizard setter; excluded per B22/B23 ruling, carry-in excluded)
VAR b24_has_silver_clasp = 0 // P3(B24): Silver Clasp (Special pocket; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_leonghi_scroll = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_emerald_medallion = 0 // P3(B24): Emerald Medallion (Special pocket; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_seota_dust = 0 // P3(B24): Pouch of Seota Dust (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_talisman_defiance = 0 // P3(B24): Talisman of Defiance (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_eye_lhaz = 0 // P3(B24): Eye of Lhaz (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_crystal_prism = 0 // P3(B24): Crystal Prism (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_steel_flask = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_pewter_goblet = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_quill_pen = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_pot_of_ink = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_whip = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_nhang_doll = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_has_scava = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_liera = 0 // B22-clone inert parity (0 B24 setters; B22 sect claims dropped at R1 doc sweep)
VAR b24_gear_confiscated = 0 // Clone inert parity (0 B24 setters: B24 has no confiscation asterisk -- the word appears only narratively sects23/127/229/296/335; flag + offer guards stay inert)
VAR b24_all_confiscated = 0 // B22-clone inert parity (0 B24 setters; B23 total confiscation uses b24_gear_confiscated, pouch kept)
VAR b24_gold_confiscated = 0 // B22-clone inert parity (0 B24 setters; no B23 pouch snapshot -- pouch is never confiscated)
VAR b24_weapons_confiscated = 0 // B22-clone inert parity (0 B24 setters)
VAR b24_rank_level = 5 // P2(B24): rank contract (levels.htm discs count: Senior5/Superior6/Sentinel7/Defender8/Guardian9+); P3 wizard sets 5/6/7/8 per completions, wiz_reset clears to 5; P2 gates read b24_rank_level helpers only (default 5 = Senior)
VAR b24_bribe_gc = 0 // Clone inert parity (0 B24 setters; B24 bribes are fixed 10-Gold-Crown gates sects65/159, no offer counter)
VAR b24_torqs = 0 // Clone inert parity (0 B24 setters/mentions)
VAR b24_has_temujun_ring = 0 // P3(B24): Temujun's Ring (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_iron_skull = 0 // P3(B24): Iron Skull (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_siyen_crown = 0 // P3(B24): Siyen Crown (Special; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_kutyan_emerald = 0 // P3(B24): Kutyan Emerald (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b24_special_count)
VAR b24_has_hourglass = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_scented_oil = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_candles = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_slippers = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_copper_cup = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_lyre = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_chalk_ball = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_flute = 0 // P3(B24): Flute (Backpack; veteran-pack declaration setter only, 0 B24 sect setters; not in B24 New kit).
VAR b24_has_lute = 0 // P3(B24): Lute musical instrument (Backpack; New kit setter per equipmnt kit list).
VAR b24_has_mustow = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_sebaris = 0 // B21-clone inert parity (0 B24 setters; enrich_p3 PARITY_DEAD)
VAR b24_has_gallowbrush = 0 // P2(B24): Potion of Gallowbrush (Backpack; lab takes sects128/274, tray use-consume sect87)
VAR b24_has_alether = 0 // Clone inert parity (0 B24 setters/mentions: Alether never appears in B24 source; drink hook stays inert)
VAR b24_cowana = 0 // B21-clone inert parity (0 B24 setters/mentions in source; old sect317/80 claims were clone residue)
VAR b24_bow_confiscated = 0 // Clone inert parity (0 B24 setters; earlier-book sect claims were clone residue)
VAR b24_haggle7 = 0 // Clone inert parity (0 B24 setters; earlier-book sect claims were clone residue)
VAR b24_has_astrology = 0 // P2(B24): Astrology gate toggle (wizard-synced P3; live gate sect308)
VAR b24_has_herbmastery = 0 // P2(B24): Herbmastery gate toggle (wizard-synced P3; live gate sect344 ->225, toggle-read per R2)
VAR b24_has_elementalism = 0 // P2(B24): Elementalism gate toggle (wizard-synced P3; live gates sect201 + Defender legs sects35/82; forfeit clears toggle)
VAR b24_has_bardsmanship = 0 // P2(B24): Bardsmanship gate toggle (wizard-synced P3; live gates Defender legs sects23/141 ->86)
VAR b24_has_jewelled_knife = 0 // Clone inert parity (0 B24 setters)
VAR b24_has_silver_signet_ring = 0 // Clone inert parity (0 B24 setters)
VAR b24_has_rice_wine = 0 // Clone inert parity (0 B24 setters)
VAR b24_has_ivory_comb = 0 // Clone inert parity (0 B24 setters)
VAR b24_has_tehda_key = 0 // Clone inert parity (0 B24 setters; B23 Tehda Key sect claims dropped)
VAR b24_has_ticket = 0 // Clone inert parity (0 B24 setters; B23 Riverboat Ticket claims dropped)
VAR b24_has_scroll = 0 // Clone inert parity (0 B24 setters; B23 Sadanzo Scroll claims dropped)
VAR b24_has_stone_dagger = 0 // Clone inert parity (0 B24 setters; B23 Stone Dagger claims dropped)
VAR b24_has_golden_horn = 0 // Clone inert parity (0 B24 setters; B23 treasure claims dropped)
VAR b24_has_jewelled_tankard = 0 // Clone inert parity (0 B24 setters; B23 treasure claims dropped)
VAR b24_has_seal = 0 // Clone inert parity (0 B24 setters; B23 treasure claims dropped)
VAR b24_took_ren4 = 0 // Clone inert parity (0 B24 setters; B23 Ren claims dropped -- B24 is GC-only)
VAR b24_took_ren132 = 0 // Clone inert parity (0 B24 setters; B23 Ren claims dropped)
VAR b24_took_ren246 = 0 // Clone inert parity (0 B24 setters; B23 Ren claims dropped)
VAR b24_took_ren325 = 0 // Clone inert parity (0 B24 setters; B23 Ren claims dropped)
VAR b24_took_meal132 = 0 // Clone inert parity (0 B24 setters; B23 loot claims dropped)
VAR b24_took_meal325 = 0 // Clone inert parity (0 B24 setters; B23 loot claims dropped)
VAR b24_took_laum246 = 0 // Clone inert parity (0 B24 setters; B23 loot claims dropped)
VAR b24_exch37_left = 0 // Clone inert parity (0 B24 setters; sect37 exchange was the clone book's, B24 has no exchange sect)

// P2(B24): live toggles (sect setters in enrich_p2; wired into
// pack_used / special_count / lose pools / reset below).
VAR b24_has_graveweed = 0 // P2(B24): Graveweed Concentrate (Backpack; lab takes sects128/274, tray use sect195)
VAR b24_has_mokradon = 0 // P2(B24): Potion of Mokradon (Backpack; lab takes sects128/274, tray use sect327)
VAR b24_has_volzoc = 0 // P2(B24): Potion of Volzoc (Backpack; lab takes sects128/274, tray use sect169)
VAR b24_has_ghilev = 0 // P2(B24): Ghilev mould, 1 dose (Backpack; take sect225, tray use sect271)
VAR b24_has_phosphor_bomb = 0 // P2(B24): Phosphor Bomb (Backpack; take sect186, gate sect340, hurl-consume sect163)
VAR b24_has_tekaro_chalice = 0 // P2(B24): Tekaro Chalice (Backpack; takes sects91/310, gates sects263/270, hand-over sects296/335)
VAR b24_has_shovel = 0 // P2(B24): Small Shovel (Backpack; takes sects71/323)
VAR b24_has_pliers = 0 // P2(B24): Pliers (Backpack tool; take sect79)
VAR b24_has_pincers = 0 // P2(B24): Pincers (Backpack tool; take sect79)
VAR b24_has_spike = 0 // P2(B24): Spike tool (Backpack; take sect79; sect320 RNT Dagger-or-Spike mod reads this toggle)
VAR b24_has_plane = 0 // P2(B24): Plane tool (Backpack; take sect79)
VAR b24_has_saw = 0 // P2(B24): Saw (Backpack tool; take sect79)
VAR b24_has_bowl = 0 // P2(B24): Bowl (Backpack; take sect292)
VAR b24_has_pitcher = 0 // P2(B24): Pitcher (Backpack; take sect292)
VAR b24_has_kai_clothes = 0 // P2(B24): stowed Kai Clothes (Backpack, 2 spaces; sects156/348; in generic lose pool; excluded only at sect67 caller-locally (R3, source parenthetical))
VAR b24_has_dungeon_keys = 0 // P2(B24): Dungeon Keys (Special pocket; takes sects54/165; counted in special_count)
VAR b24_has_red_vial = 0 // P2(B24): Red Vial (Special, tunic pocket; takes sects256/349; hub175 gate, effects P5)
VAR b24_has_blue_vial = 0 // P2(B24): Blue Vial (Special, tunic pocket; takes sects256/349; hub175 gate, effects P5)
VAR b24_has_yellow_vial = 0 // P2(B24): Yellow Vial (Special, tunic pocket; takes sects256/349; hub175 gate, effects P5)
VAR b24_has_wristband = 0 // P2(B24): Skull-Tor Wristband (Special, cap exception per source sect343 -- excluded from special_count; forced record sect343)
VAR b24_has_battlemap = 0 // P2(B24): Battle-map (Special, cap exception per source sect343 -- excluded from special_count; forced record sect343)
VAR b24_lodging_gc = 0 // P2(B24): sect328 lodging offer counter in Gold Crowns (player-decided amount; booked at dest sect234 snatches-coins sentence, cleared no-spend at fail dest sect32)
VAR b24_forfeited_disc = "" // P2(B24): discipline forfeited at sects61/289/334 (choice tunnel removes it from grand_master; restored only in a future adventure, no in-book restore)
// P3(B24) parity note: b24_has_platinum_amulet / b24_has_tome_of_darkness /
// b24_has_korlinium have 0 B24 sect setters (inert clone toggles; no B24
// cap-exception records) -- b24_special_count() is display-only
// (cap 12 unenforced, series precedent).

// ---------- P2: weapons total / offers (2-slot incl Bow; armoury sect237) ----------

=== function b24_weapons_total() ===
// P2: 2-weapon cap counts the Bow and the Silver Bow alongside LIST weapons
// (Silver Bow inert parity: 0 B24 setters anywhere -- B24 source has no
// Silver Bow; term kept for weapons_total clone parity).
~ return LIST_COUNT(weapons) + b24_has_bow + b24_has_silver_bow

=== b24_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b24_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and b24_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b24_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b24_weapons_total() >= 2 and b24_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b24_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b24_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4); early-exit
// when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b24_bow_held() == 1:
    ->->
}
+ { b24_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b24_has_bow = 1
    {""}**Took Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ [Leave the Bow.] **Leave the Bow.** ->
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b24_has_bow = 1
    {""}**Swapped Sword for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b24_has_bow = 1
    {""}**Swapped Broadsword for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b24_has_bow = 1
    {""}**Swapped Axe for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b24_has_bow = 1
    {""}**Swapped Dagger for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b24_has_bow = 1
    {""}**Swapped Mace for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b24_has_bow = 1
    {""}**Swapped Quarterstaff for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b24_has_bow = 1
    {""}**Swapped Spear for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b24_has_bow = 1
    {""}**Swapped Warhammer for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->
+ { b24_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b24_has_bow = 1
    {""}**Swapped BoneSword for Bow. Weapons: {weapons} Bow {b24_has_bow}.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades prints) ----------

=== function b24_require_meal() ===
// P2(B24): Grand Huntmastery hunt (return 2, no meal eaten) -> Meals (1) ->
// starve -3 END (0, actual delta in b24_last_starve). B24 census
// (p2-meals): 19 forced sects carry the unless-Grand-Huntmastery
// sentence (sects37/43/78/95/99/121/153/188/189/216/220/235/255/266/
// 275/302/306/324/333), so hunted/eaten/starved outcomes are per-sect
// identical. P3 (enrich_p3) upgrades the hunted print to loud END form
// (B22/B23 P3 pattern); eaten/starved prints are already loud at P2.
// Sects13/63/162/194 use b24_require_meal_forced (their sentences state
// the reader is unable to use Grand Huntmastery in this instance).
// R2: lw_dead guard mirrors b24_curing_tick/drink helpers (unreachable
// here -- meal sects entered alive -- uniformity only).
{ lw_dead == 1:
    ~ return 0
}
{ b24_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b24_last_starve = 3
- else:
    ~ b24_last_starve = lw_end
}
~ lw_end = lw_end - b24_last_starve
~ check_death()
~ return 0

=== function b24_require_meal_forced() ===
// P2(B24): no-exemption variant x4 (sects13/63/162/194 -- each source
// sentence states the reader is unable to use Grand Huntmastery to
// forage in this instance), so eat-1-Meal-or-starve-3 applies to GH
// holders too. Returns 1 (ate) / 0 (starved, actual delta in
// b24_last_starve).
// R2: lw_dead guard mirrors b24_require_meal (unreachable uniformity).
{ lw_dead == 1:
    ~ return 0
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b24_last_starve = 3
- else:
    ~ b24_last_starve = lw_end
}
~ lw_end = lw_end - b24_last_starve
~ check_death()
~ return 0

// ---------- P3: Curing tick, capped 10 END/adventure (B22 discplnz) ----------

=== function b24_curing_tick(fought) ===
// P3(B24): Curing restores 1 END for every numbered section passed through
// with no further combat, max 10 END restored per adventure in this way
// (discplnz Curing entry; B19-B22 ruled-keep generic mechanism).
// Dead/fought/full guards; b24_curing_used increments only on an actual
// restore (a full-END section does not consume the 10-cap). Wired by
// enrich_p3 generic pass on every end_section_healing(0) knot (B24
// census x314; healing(1) combat knots x36 are disjoint).
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b24_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b24_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b24_curing_used = b24_curing_used + 1
~ return 1

// ---------- P2(B24): LIVE Gold Crown pouch (ruling B) ----------
// Single pouch in GOLD CROWNS on the shared `gold` VAR (cap 50,
// equipmnt: Fifty is the maximum). Gains/spends clamp here and return
// the ACTUAL delta (cap/floor honest); possession gates read `gold`
// at the call sites. Creation pouch (RNT+20, plus carried sum for
// veterans capped 50) is P3 wizard scope via b24_gain_gold.

=== function b24_gain_gold(n) ===
// P2(B24): gain up to n Gold Crowns (cap 50); returns actual gained.
~ temp before = gold
~ gold = gold + n
{ gold > 50:
    ~ gold = 50
}
{ gold < 0:
    ~ gold = 0
}
~ return gold - before

=== function b24_pay_gold(n) ===
// P2(B24): pay up to n Gold Crowns (floor 0); returns actual paid.
~ temp before = gold
~ gold = gold - n
{ gold < 0:
    ~ gold = 0
}
{ gold > 50:
    ~ gold = 50
}
~ return before - gold

=== function b24_lose_one_weapon() ===
// P2(B24): deterministic first-held hand Weapon by Armory precedence
// (own-choice inexpressible with LIST state); sets b24_lost_item.
// Sole caller sect39 (hand-weapon erase: source "neither a Bow, nor
// your Kai Weapon" + footnote reader-discretion if no normal hand
// weapon carried): pool deliberately EXCLUDES Bow/Silver Bow (a
// Bow-only holder gets the loud no-weapon print, never Bow loss) and
// never takes the Kai Weapon (separate Special state). R2 review fix.
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b24_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b24_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b24_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b24_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b24_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b24_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b24_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b24_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b24_lost_item = "Bone Sword"
    ~ return 1
}
~ b24_lost_item = ""
~ return 0

=== function b24_has_offerable_special() ===
// P2(B24): Special pool eligibility (B23 five Stone Dagger / Tehda Key /
// Riverboat Ticket / Sadanzo Scroll / Quiver -- all 0 B24 setters, inert terms;
// then the ten veteran-declarable Specials with live wizard Yes-setters,
// B23 R3 pool-completeness pattern). No B24 sect caller (0 callers;
// retained inert for clone parity -- B24 has no deterministic
// Special-loss sect).
{ b24_has_stone_dagger == 1:
    ~ return 1
}
{ b24_has_tehda_key == 1:
    ~ return 1
}
{ b24_has_ticket == 1:
    ~ return 1
}
{ b24_has_scroll == 1:
    ~ return 1
}
{ b24_has_quiver == 1:
    ~ return 1
}
{ b24_has_temujun_ring == 1:
    ~ return 1
}
{ b24_has_iron_skull == 1:
    ~ return 1
}
{ b24_has_siyen_crown == 1:
    ~ return 1
}
{ b24_has_kutyan_emerald == 1:
    ~ return 1
}
{ b24_has_silver_clasp == 1:
    ~ return 1
}
{ b24_has_emerald_medallion == 1:
    ~ return 1
}
{ b24_has_seota_dust == 1:
    ~ return 1
}
{ b24_has_talisman_defiance == 1:
    ~ return 1
}
{ b24_has_eye_lhaz == 1:
    ~ return 1
}
{ b24_has_crystal_prism == 1:
    ~ return 1
}
{ b24_has_dungeon_keys == 1:
    ~ return 1
}
{ b24_has_red_vial == 1:
    ~ return 1
}
{ b24_has_blue_vial == 1:
    ~ return 1
}
{ b24_has_yellow_vial == 1:
    ~ return 1
}
~ return 0

=== function b24_lose_one_special() ===
// P2(B24): deterministic first-held Special (own-choice inexpressible;
// pool = 5 inert B23 terms (0 B24 setters) + ten wizard-declarable
// Specials, B23 R3 completeness pattern). Quiver loss strands its
// Arrows. No B24 caller (0 sect callers; inert clone parity). Sets
// b24_lost_item; returns 1/0.
{ b24_has_stone_dagger == 1:
    ~ b24_has_stone_dagger = 0
    ~ b24_lost_item = "Stone Dagger"
    ~ return 1
}
{ b24_has_tehda_key == 1:
    ~ b24_has_tehda_key = 0
    ~ b24_lost_item = "Tehda Key"
    ~ return 1
}
{ b24_has_ticket == 1:
    ~ b24_has_ticket = 0
    ~ b24_lost_item = "Riverboat Ticket"
    ~ return 1
}
{ b24_has_scroll == 1:
    ~ b24_has_scroll = 0
    ~ b24_lost_item = "Sadanzo Scroll"
    ~ return 1
}
{ b24_has_quiver == 1:
    ~ b24_has_quiver = 0
    ~ b24_arrows = 0
    ~ b24_lost_item = "Quiver"
    ~ return 1
}
{ b24_has_temujun_ring == 1:
    ~ b24_has_temujun_ring = 0
    ~ b24_lost_item = "Temujun's Ring"
    ~ return 1
}
{ b24_has_iron_skull == 1:
    ~ b24_has_iron_skull = 0
    ~ b24_lost_item = "Iron Skull"
    ~ return 1
}
{ b24_has_siyen_crown == 1:
    ~ b24_has_siyen_crown = 0
    ~ b24_lost_item = "Siyen Crown"
    ~ return 1
}
{ b24_has_kutyan_emerald == 1:
    ~ b24_has_kutyan_emerald = 0
    ~ b24_lost_item = "Kutyan Emerald"
    ~ return 1
}
{ b24_has_silver_clasp == 1:
    ~ b24_has_silver_clasp = 0
    ~ b24_lost_item = "Silver Clasp"
    ~ return 1
}
{ b24_has_emerald_medallion == 1:
    ~ b24_has_emerald_medallion = 0
    ~ b24_lost_item = "Emerald Medallion"
    ~ return 1
}
{ b24_has_seota_dust == 1:
    ~ b24_has_seota_dust = 0
    ~ b24_lost_item = "Pouch of Seota Dust"
    ~ return 1
}
{ b24_has_talisman_defiance == 1:
    ~ b24_has_talisman_defiance = 0
    ~ b24_lost_item = "Talisman of Defiance"
    ~ return 1
}
{ b24_has_eye_lhaz == 1:
    ~ b24_has_eye_lhaz = 0
    ~ b24_lost_item = "Eye of Lhaz"
    ~ return 1
}
{ b24_has_crystal_prism == 1:
    ~ b24_has_crystal_prism = 0
    ~ b24_lost_item = "Crystal Prism"
    ~ return 1
}
~ b24_lost_item = ""
{ b24_has_dungeon_keys == 1:
    ~ b24_has_dungeon_keys = 0
    ~ b24_lost_item = "Dungeon Keys"
    ~ return 1
}
{ b24_has_red_vial == 1:
    ~ b24_has_red_vial = 0
    ~ b24_lost_item = "Red Vial"
    ~ return 1
}
{ b24_has_blue_vial == 1:
    ~ b24_has_blue_vial = 0
    ~ b24_lost_item = "Blue Vial"
    ~ return 1
}
{ b24_has_yellow_vial == 1:
    ~ b24_has_yellow_vial = 0
    ~ b24_lost_item = "Yellow Vial"
    ~ return 1
}
~ return 0

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b24_lose_one_pack_item() ===
// P2 deterministic order; sets b24_lost_item (caller prints it loud). Exact
// list-position / own-choice losses (sects129/151 choice, sect8 first-three,
// sect330 last-three) are inexpressible with unordered toggles: deterministic
// first-held ruling (B16/B19 P2 precedent). Meals are the last-resort pool.
// R3(B24): Kai Clothes branch added -- the sect67 exclusion is caller-local
// (stash/restore in enrich_p2 _lose_two_pack); sects284/333 have no
// exclusion in source and must be able to lose the Clothes.
{ b24_has_tekaro_chalice == 1:
    ~ b24_has_tekaro_chalice = 0
    ~ b24_lost_item = "Tekaro Chalice"
    ~ return 1
}
{ b24_has_phosphor_bomb == 1:
    ~ b24_has_phosphor_bomb = 0
    ~ b24_lost_item = "Phosphor Bomb"
    ~ return 1
}
{ b24_has_graveweed == 1:
    ~ b24_has_graveweed = 0
    ~ b24_lost_item = "Graveweed Concentrate"
    ~ return 1
}
{ b24_has_mokradon == 1:
    ~ b24_has_mokradon = 0
    ~ b24_lost_item = "Potion of Mokradon"
    ~ return 1
}
{ b24_has_volzoc == 1:
    ~ b24_has_volzoc = 0
    ~ b24_lost_item = "Potion of Volzoc"
    ~ return 1
}
{ b24_has_ghilev == 1:
    ~ b24_has_ghilev = 0
    ~ b24_lost_item = "Ghilev"
    ~ return 1
}
{ b24_has_gallowbrush == 1:
    ~ b24_has_gallowbrush = 0
    ~ b24_lost_item = "Potion of Gallowbrush"
    ~ return 1
}
{ b24_has_shovel == 1:
    ~ b24_has_shovel = 0
    ~ b24_lost_item = "Small Shovel"
    ~ return 1
}
{ b24_has_pliers == 1:
    ~ b24_has_pliers = 0
    ~ b24_lost_item = "Pliers"
    ~ return 1
}
{ b24_has_pincers == 1:
    ~ b24_has_pincers = 0
    ~ b24_lost_item = "Pincers"
    ~ return 1
}
{ b24_has_spike == 1:
    ~ b24_has_spike = 0
    ~ b24_lost_item = "Spike"
    ~ return 1
}
{ b24_has_plane == 1:
    ~ b24_has_plane = 0
    ~ b24_lost_item = "Plane"
    ~ return 1
}
{ b24_has_saw == 1:
    ~ b24_has_saw = 0
    ~ b24_lost_item = "Saw"
    ~ return 1
}
{ b24_has_bowl == 1:
    ~ b24_has_bowl = 0
    ~ b24_lost_item = "Bowl"
    ~ return 1
}
{ b24_has_pitcher == 1:
    ~ b24_has_pitcher = 0
    ~ b24_lost_item = "Pitcher"
    ~ return 1
}
{ b24_has_jewelled_knife == 1:
    ~ b24_has_jewelled_knife = 0
    ~ b24_lost_item = "Jewelled Knife"
    ~ return 1
}
{ b24_has_silver_signet_ring == 1:
    ~ b24_has_silver_signet_ring = 0
    ~ b24_lost_item = "Silver Signet Ring"
    ~ return 1
}
{ b24_has_rice_wine == 1:
    ~ b24_has_rice_wine = 0
    ~ b24_lost_item = "Bottle of Rice Wine"
    ~ return 1
}
{ b24_has_ivory_comb == 1:
    ~ b24_has_ivory_comb = 0
    ~ b24_lost_item = "Ivory Comb"
    ~ return 1
}
{ b24_has_golden_horn == 1:
    ~ b24_has_golden_horn = 0
    ~ b24_lost_item = "Golden Hunting Horn"
    ~ return 1
}
{ b24_has_jewelled_tankard == 1:
    ~ b24_has_jewelled_tankard = 0
    ~ b24_lost_item = "Jewelled Tankard"
    ~ return 1
}
{ b24_has_seal == 1:
    ~ b24_has_seal = 0
    ~ b24_lost_item = "Sadanzo Seal"
    ~ return 1
}
{ b24_liera > 0:
    ~ b24_liera = b24_liera - 1
    ~ b24_lost_item = "Potion of Liera"
    ~ return 1
}
{ b24_has_nhang_doll == 1:
    ~ b24_has_nhang_doll = 0
    ~ b24_lost_item = "Nhang Doll"
    ~ return 1
}
{ b24_has_scava == 1:
    ~ b24_has_scava = 0
    ~ b24_lost_item = "Bottle of Scava"
    ~ return 1
}
{ b24_has_steel_flask == 1:
    ~ b24_has_steel_flask = 0
    ~ b24_lost_item = "Steel Flask"
    ~ return 1
}
{ b24_has_pewter_goblet == 1:
    ~ b24_has_pewter_goblet = 0
    ~ b24_lost_item = "Pewter Goblet"
    ~ return 1
}
{ b24_has_quill_pen == 1:
    ~ b24_has_quill_pen = 0
    ~ b24_lost_item = "Quill Pen"
    ~ return 1
}
{ b24_has_pot_of_ink == 1:
    ~ b24_has_pot_of_ink = 0
    ~ b24_lost_item = "Pot of Ink"
    ~ return 1
}
{ b24_has_whip == 1:
    ~ b24_has_whip = 0
    ~ b24_lost_item = "Whip"
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b24_lost_item = "Laumspur"
    ~ return 1
}
{ b24_has_rope == 1:
    ~ b24_has_rope = 0
    ~ b24_lost_item = "Rope"
    ~ return 1
}
{ b24_has_coil_rope == 1:
    ~ b24_has_coil_rope = 0
    ~ b24_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b24_has_stone_bowl == 1:
    ~ b24_has_stone_bowl = 0
    ~ b24_lost_item = "Stone Bowl"
    ~ return 1
}
{ b24_has_crystal_tiara == 1:
    ~ b24_has_crystal_tiara = 0
    ~ b24_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b24_has_small_sack == 1:
    ~ b24_has_small_sack = 0
    ~ b24_lost_item = "Small Sack"
    ~ return 1
}
{ b24_has_spyglass == 1:
    ~ b24_has_spyglass = 0
    ~ b24_lost_item = "Spyglass"
    ~ return 1
}
{ b24_has_sabito == 1:
    ~ b24_has_sabito = 0
    ~ b24_lost_item = "Sabito"
    ~ return 1
}
{ b24_has_talisman_of_ishir == 1:
    ~ b24_has_talisman_of_ishir = 0
    ~ b24_lost_item = "Talisman of Ishir"
    ~ return 1
}
{ b24_has_matho_potion == 1:
    ~ b24_has_matho_potion = 0
    ~ b24_lost_item = "Matho's Potion"
    ~ return 1
}
{ b24_has_oede == 1:
    ~ b24_has_oede = 0
    ~ b24_lost_item = "Oede herb"
    ~ return 1
}
{ b24_has_tinderbox == 1:
    ~ b24_has_tinderbox = 0
    ~ b24_lost_item = "Tinderbox"
    ~ return 1
}
{ b24_has_blanket == 1:
    ~ b24_has_blanket = 0
    ~ b24_lost_item = "Blanket"
    ~ return 1
}
{ b24_has_boar_whip == 1:
    ~ b24_has_boar_whip = 0
    ~ b24_lost_item = "Boar Whip"
    ~ return 1
}
{ b24_has_hammer == 1:
    ~ b24_has_hammer = 0
    ~ b24_lost_item = "Hammer"
    ~ return 1
}
{ b24_has_lantern == 1:
    ~ b24_has_lantern = 0
    ~ b24_lost_item = "Lantern"
    ~ return 1
}
{ b24_has_mirror == 1:
    ~ b24_has_mirror = 0
    ~ b24_lost_item = "Mirror"
    ~ return 1
}
{ b24_has_tobacco == 1:
    ~ b24_has_tobacco = 0
    ~ b24_lost_item = "Tobacco"
    ~ return 1
}
{ b24_has_military_pass == 1:
    ~ b24_has_military_pass = 0
    ~ b24_lost_item = "Military Pass"
    ~ return 1
}
{ b24_has_map_palmyrion == 1:
    ~ b24_has_map_palmyrion = 0
    ~ b24_lost_item = "Map of Palmyrion"
    ~ return 1
}
{ b24_has_flask_of_aquas == 1:
    ~ b24_has_flask_of_aquas = 0
    ~ b24_lost_item = "Flask of Aquas"
    ~ return 1
}
{ b24_has_naphtha_bomb == 1:
    ~ b24_has_naphtha_bomb = 0
    ~ b24_lost_item = "Naphtha Bomb"
    ~ return 1
}
{ b24_has_shamath_potion == 1:
    ~ b24_has_shamath_potion = 0
    ~ b24_lost_item = "Shamath's Potion"
    ~ return 1
}
{ b24_has_muntaag_honey == 1:
    ~ b24_has_muntaag_honey = 0
    ~ b24_lost_item = "Muntaag Honey"
    ~ return 1
}
{ b24_has_platinum_ingot == 1:
    ~ b24_has_platinum_ingot = 0
    ~ b24_lost_item = "Platinum Ingot"
    ~ return 1
}
{ b24_cowana > 0:
    ~ b24_cowana = b24_cowana - 1
    ~ b24_lost_item = "Cowana (1 dose)"
    ~ return 1
}
{ b24_has_hourglass == 1:
    ~ b24_has_hourglass = 0
    ~ b24_lost_item = "Hourglass"
    ~ return 1
}
{ b24_has_scented_oil == 1:
    ~ b24_has_scented_oil = 0
    ~ b24_lost_item = "Scented Oil"
    ~ return 1
}
{ b24_has_candles == 1:
    ~ b24_has_candles = 0
    ~ b24_lost_item = "3 Candles"
    ~ return 1
}
{ b24_has_slippers == 1:
    ~ b24_has_slippers = 0
    ~ b24_lost_item = "Slippers"
    ~ return 1
}
{ b24_has_copper_cup == 1:
    ~ b24_has_copper_cup = 0
    ~ b24_lost_item = "Copper Cup"
    ~ return 1
}
{ b24_has_lyre == 1:
    ~ b24_has_lyre = 0
    ~ b24_lost_item = "Lyre"
    ~ return 1
}
{ b24_has_chalk_ball == 1:
    ~ b24_has_chalk_ball = 0
    ~ b24_lost_item = "Ball of Chalk"
    ~ return 1
}
{ b24_has_flute == 1:
    ~ b24_has_flute = 0
    ~ b24_lost_item = "Flute"
    ~ return 1
}
{ b24_has_lute == 1:
    ~ b24_has_lute = 0
    ~ b24_lost_item = "Lute"
    ~ return 1
}
{ b24_has_mustow == 1:
    ~ b24_has_mustow = 0
    ~ b24_lost_item = "Potion of Mustow"
    ~ return 1
}
{ b24_has_sebaris == 1:
    ~ b24_has_sebaris = 0
    ~ b24_lost_item = "Potion of Sebaris"
    ~ return 1
}
{ b24_has_alether == 1:
    ~ b24_has_alether = 0
    ~ b24_lost_item = "Potion of Alether"
    ~ return 1
}
{ b24_has_kai_clothes == 1:
    ~ b24_has_kai_clothes = 0
    ~ b24_lost_item = "Kai Clothes"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b24_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b24_lost_item = "Meal"
    ~ return 1
}
~ b24_lost_item = ""
~ return 0

=== b24_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b24_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b24_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b24_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

// ---------- P2: Special Items held count (display-only, cap 12 unenforced) ----------

=== function b24_special_count() ===
// P2: Special Items held count (toolkit special LIST + per-book Special toggles).
// The toolkit Map token is excluded (a Map is not a Special Item). Cap
// exceptions (Platinum Amulet / Tome / Korlinium forced records) set their
// toggles regardless of this count -- no discard-in-favour is modelled.
~ temp sc20 = LIST_COUNT(special)
{ special ? Map:
    ~ sc20 = sc20 - 1
}
{ b24_has_quiver == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_onyx_key == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_green_gem == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_platinum_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_power_spike == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_korlinium == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_vashna == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_helshezag == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_silver_bracers == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_jewelled_mace == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_kagonite == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_sun_crystal == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_silver_seal == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_helmet == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_breastplate == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_tome_of_darkness == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_kunae_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_nzapok_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_scarab_wingless_dragon == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_blue_diamond == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_skarn_ska == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_moonstone == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_temujun_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_iron_skull == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_siyen_crown == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_kutyan_emerald == 1:
    ~ sc20 = sc20 + 1
}
// P2(B24): vintage declarable Specials (Iron Key deliberately NOT counted: cap-exception record in clone books; 0 B24 setters)
{ b24_has_silver_clasp == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_leonghi_scroll == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_emerald_medallion == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_seota_dust == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_talisman_defiance == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_eye_lhaz == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_crystal_prism == 1:
    ~ sc20 = sc20 + 1
}
// P2(B24): Stone Dagger term counts-if-held (0 B24 setters); Tehda Key /
// Ticket / Scroll terms inert parity (0 B24 setters, not counted here).
{ b24_has_stone_dagger == 1:
    ~ sc20 = sc20 + 1
}
{ b24_kai_weapon != "":
    ~ sc20 = sc20 + 1
}
{ b24_has_dungeon_keys == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_red_vial == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_blue_vial == 1:
    ~ sc20 = sc20 + 1
}
{ b24_has_yellow_vial == 1:
    ~ sc20 = sc20 + 1
}
// P2(B24): Wristband + Battle-map carry a source cap exception at
// sect343 (need not discard) and are deliberately NOT counted here.
~ return sc20

=== function b24_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b24_psi_immune = 0
~ b24_kai_immune = 0
~ b24_ray_only = 0
~ b24_allbutkai_immune = 0
~ b24_alether_active = 0 // P5(B23): Alether one-combat duration ends at combat exit
~ b24_kai_named_delta = 0 // P5(B23): named Kai trigger delta ends at combat exit
~ b24_combat_cs_mod = 0 // P5(B23): flat CS mod ends at combat exit
~ b24_survive_rounds = 0 // P5(B24): single-round stop ends at combat exit
~ b24_cs_mod_value = 0 // P5(B24): timed mod ends at combat exit (inert parity)
~ b24_cs_mod_from_round = 0 // P5(B24): timed mod ends at combat exit (inert parity)
~ b24_cs_mod_to_round = 0 // P5(B24): timed mod ends at combat exit (inert parity)
// R1(B24): last-loss record NOT cleared here -- the sect80 caller reads
// b24_last_lloss/b24_last_eloss after combat() returns (clearing here
// made both exits 0==0, tie-only). Reset at every clone entry instead
// (b24_win_rounds pattern).
~ b24_kai_ray_used = 0
~ b24_force_unarmed = 0
~ b24_unarmed_rounds = 0
~ b24_kai_surge = 0
~ b24_kai_bonus = 8
~ b24_psychic_double = 0
~ b24_guardian_double = 0
~ b24_kai_half = 0
~ b24_flat_lloss = 0
~ b24_ignore_rounds = 0
~ b24_eloss_half = 0
~ b24_ignore_eloss_rounds = 0
~ b24_somm_barred = 0
~ b24_twohand_gate = 0
~ b24_undead_double = 0
~ b24_spike_dagger = 0
~ b24_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b24_kai_cost = 1
~ return 1


// ---------- P5 combat (B24, re-derived; see decisions.log p5-*) ----------
// Combat clones below carry the B24 P5 specials: psychic immunity
// F1/F2/F3 (immune_mb arg / kai_immune+allbutkai setters), sect80
// single-round loss-comparison + Zorkaan survive-3 (survive_rounds
// setter + last-loss VARs), sect53 enemy-loss halving, Guard Dog
// enemy-loss-ignore rounds, surprise player-loss-ignore rounds,
// Guard Dog whole-fight unarmed, named Kai Weapon deltas (ruling C).
// Clone readers with 0 B24 setters stay labelled inert parity
// (Alether offer, Karvas timed cs_mod gate, psychic_double, Seota/
// Cowana use).
// ---------- combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b24_win_rounds = 0
    ~ b24_last_lloss = 0 // R1(B24): dead-entry reset (latent uniformity; sect80 dead-guard makes stale lasts unreadable, reset anyway)
    ~ b24_last_eloss = 0 // R1(B24): dead-entry reset
    ~ b24_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b24_win_rounds = 0
~ b24_kai_ray_used = 0
~ b24_last_lloss = 0 // R1(B24): reset at clone entry (sect80 reads after return)
~ b24_last_eloss = 0 // R1(B24): reset at clone entry
{ b24_has_gm(KaiSurge) == 1:
    ~ b24_kai_surge = 1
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
{ b24_unarmed_rounds > 0:
    { round <= b24_unarmed_rounds:
        ~ b24_force_unarmed = 1
    - else:
        ~ b24_force_unarmed = 0
    }
}
// P5(B24): timed sect-side CS mod gate retained inert parity (0 B24
// sect setters: no Karvas/timed mods in B24; whole-fight mods set
// b24_combat_cs_mod directly sect-side). Inactive unless from_round > 0.
{ b24_cs_mod_from_round > 0:
    ~ b24_combat_cs_mod = 0
    { round >= b24_cs_mod_from_round:
        { b24_cs_mod_to_round == 0:
            ~ b24_combat_cs_mod = b24_cs_mod_value
        }
        { b24_cs_mod_to_round > 0 and round <= b24_cs_mod_to_round:
            ~ b24_combat_cs_mod = b24_cs_mod_value
        }
    }
}
~ cs_now = b24_effective_cs(immune_mb)
~ ratio = b24_effective_cs(immune_mb) - ecs
~ kai_now = b24_kai_active(immune_mb)
~ psi_now = b24_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b24_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b24_flat_lloss
}
{ b24_ignore_rounds > 0 and round <= b24_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b24_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b24_has_dessi == 1 and b24_undead_foe == 1 and b24_undead_double == 0 and double_eloss == 0 and b24_force_unarmed == 0 and b24_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B24 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
    ~ eloss = eloss * 2
}
{ b24_eloss_half == 1 and eloss < 999 and eloss > 0: // P5(B24): sect53 Farmer's Son halved enemy losses
    ~ eloss = eloss / 2
}
{ b24_ignore_eloss_rounds > 0 and round <= b24_ignore_eloss_rounds: // P5(B24): Guard Dog suddenness, enemy losses ignored rounds 1-2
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
    ~ kai_loss = b24_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
// R2(B24): record round losses AFTER the surge deductions above --
// sect80 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b24_last_lloss = lloss + kai_loss + psi_loss
~ b24_last_eloss = eloss
{ b24_has_gm(Deliverance) == 1 and b24_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b24_deliverance_used = 1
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
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "win"
    -> b24_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B24): single-round stop (sect-side b24_survive_rounds = 1; sect80
// horse-charge: one round only, then the charge carries past; caller sect80
// gates its three legs on b24_last_lloss/b24_last_eloss). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b24_survive_rounds > 0 and round >= b24_survive_rounds and lw_dead == 0:
    { b24_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b24_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "survived"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b24_is_sun_prince() == 1 and b24_has_gm(KaiSurge) == 1 and b24_kai_ray_used == 0 and lw_end > 10 and b24_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b24_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b24_win_rounds = round
        ~ b24_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b24_win_rounds = round
        ~ b24_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


=== function drink_b24_laumspur() ===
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

=== b24_offer_laumspur ===
// P3: post-combat offer (combat clones tunnel here on win, x2 calls: the
// plain + temp win exits only -- threshold/ray exits deliberately
// untunnelled; instant at 0 doses or full END; loops).
// Clone parity: Cowana swallow choice (see census note below).
// P5(B24) census (asserted enrich_p5): Cowana has 0 B24 source
// mentions, 0 sect setters AND no wizard declaration -- its choice
// below is inert clone parity. Seota Dust has 0 B24 sect mentions/
// setters but IS veteran-declarable (wizard Yes-setter, B22/B23
// parity): its choice below is reachable via declaration only as a
// carried-item use (+10 END, one use; B22 sect167 record wording),
// NOT inert -- R2 comment-honesty fix, behaviour B22/B23-parity kept.
// The live generic post-combat use is Laumspur.
// P2(B24): confiscation flags are inert parity (0 B24 setters -- B24
// has no asterisk confiscation); while either flag were set, all gear
// incl. Special Items would be held. Every consumable offer
// (Laumspur/Cowana/Seota/Alether) is blocked at entry, loop-top AND
// choice (B22 R1/R2 lesson: guards mirror at all three levels).
{ lw_dead == 1:
    ->->
}
{ b24_gear_confiscated == 1:
    ->->
}
{ b24_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b24_cowana <= 0 and b24_has_seota_dust == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b24_gear_confiscated == 1:
    ->->
}
{ b24_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b24_cowana <= 0 and b24_has_seota_dust == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur} doses, Seota Dust {b24_has_seota_dust} pouch.**
+ { laumspur > 0 and b24_gear_confiscated == 0 and b24_all_confiscated == 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before18 = lw_end
    ~ drink_b24_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before18} END). (END: {lw_end})**
    -> loop
+ { b24_cowana > 0 and b24_gear_confiscated == 0 and b24_all_confiscated == 0 } [Swallow Cowana dose.] **Swallow Cowana dose.** ->
    ~ temp cb_before21 = lw_end
    ~ b24_cowana = b24_cowana - 1
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Swallowed Cowana (+{lw_end - cb_before21} END). (END: {lw_end})**
    -> loop
+ { b24_has_seota_dust == 1 and b24_gear_confiscated == 0 and b24_all_confiscated == 0 } [Use Pouch of Seota Dust.] **Use Pouch of Seota Dust.** ->
    ~ temp sd_before22 = lw_end
    ~ b24_has_seota_dust = 0
    ~ lw_end = lw_end + 10
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Used Seota Dust (+{lw_end - sd_before22} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

=== b24_offer_alether ===
// P5(B24): pre-combat Alether drink offer retained inert parity (0 B24
// source mentions/setters -- B24 has no Alether; the live B23 sect166-shop
// form is clone residue only, asserted enrich_p5); erased on drink if ever
// set; active cleared at every combat exit via b24_clear_combat_flags.
// Single-shot knot (no loop): the confiscation guard at entry (inert
// parity, 0 B24 setters) covers the whole offer.
{ lw_dead == 1:
    ->->
}
{ b24_gear_confiscated == 1:
    ->->
}
{ b24_all_confiscated == 1:
    ->->
}
{ b24_has_alether == 0:
    ->->
}
{ b24_alether_active == 1:
    ->->
}
+ [Drink Alether.] **Drink Alether.** ->
    ~ b24_has_alether = 0
    ~ b24_alether_active = 1
    {""}**Drank Alether (+2 CS this combat).**
    ->->
+ [Keep Alether.] **Keep Alether.** ->
    ->->

// P5(B24): combat_temp clone retained inert parity with 0 B24 callers
// (asserted enrich_p5): B24 temp/conditional mods are sect-side VAR setters
// (whole-combat via b24_combat_cs_mod, named Kai triggers via
// b24_kai_named_delta), so the first-N-rounds eff_delta form has no B24
// sect to serve.

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b24_win_rounds = 0
    ~ b24_last_lloss = 0 // R1(B24): dead-entry reset (latent uniformity; sect80 dead-guard makes stale lasts unreadable, reset anyway)
    ~ b24_last_eloss = 0 // R1(B24): dead-entry reset
    ~ b24_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b24_win_rounds = 0
~ b24_kai_ray_used = 0
~ b24_last_lloss = 0 // R1(B24): reset at clone entry (sect80 reads after return)
~ b24_last_eloss = 0 // R1(B24): reset at clone entry
{ b24_has_gm(KaiSurge) == 1:
    ~ b24_kai_surge = 1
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
{ b24_unarmed_rounds > 0:
    { round <= b24_unarmed_rounds:
        ~ b24_force_unarmed = 1
    - else:
        ~ b24_force_unarmed = 0
    }
}
// P5(B24): timed sect-side CS mod gate retained inert parity (0 B24
// sect setters: no Karvas/timed mods in B24; whole-fight mods set
// b24_combat_cs_mod directly sect-side). Inactive unless from_round > 0.
{ b24_cs_mod_from_round > 0:
    ~ b24_combat_cs_mod = 0
    { round >= b24_cs_mod_from_round:
        { b24_cs_mod_to_round == 0:
            ~ b24_combat_cs_mod = b24_cs_mod_value
        }
        { b24_cs_mod_to_round > 0 and round <= b24_cs_mod_to_round:
            ~ b24_combat_cs_mod = b24_cs_mod_value
        }
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b24_effective_cs(immune_mb) + eff_delta
~ ratio = b24_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b24_kai_active(immune_mb)
~ psi_now = b24_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b24_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b24_flat_lloss
}
{ b24_ignore_rounds > 0 and round <= b24_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b24_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b24_has_dessi == 1 and b24_undead_foe == 1 and b24_undead_double == 0 and double_eloss == 0 and b24_force_unarmed == 0 and b24_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B24 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
    ~ eloss = eloss * 2
}
{ b24_eloss_half == 1 and eloss < 999 and eloss > 0: // P5(B24): sect53 Farmer's Son halved enemy losses
    ~ eloss = eloss / 2
}
{ b24_ignore_eloss_rounds > 0 and round <= b24_ignore_eloss_rounds: // P5(B24): Guard Dog suddenness, enemy losses ignored rounds 1-2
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
    ~ kai_loss = b24_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
// R2(B24): record round losses AFTER the surge deductions above --
// sect80 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b24_last_lloss = lloss + kai_loss + psi_loss
~ b24_last_eloss = eloss
{ b24_has_gm(Deliverance) == 1 and b24_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b24_deliverance_used = 1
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
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "win"
    -> b24_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B24): single-round stop (sect-side b24_survive_rounds = 1; sect80
// horse-charge: one round only, then the charge carries past; caller sect80
// gates its three legs on b24_last_lloss/b24_last_eloss). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b24_survive_rounds > 0 and round >= b24_survive_rounds and lw_dead == 0:
    { b24_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b24_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "survived"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b24_is_sun_prince() == 1 and b24_has_gm(KaiSurge) == 1 and b24_kai_ray_used == 0 and lw_end > 10 and b24_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b24_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b24_win_rounds = round
        ~ b24_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b24_win_rounds = round
        ~ b24_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


// P5: combat_threshold clone (combat_temp copy + forced stop when foe
// END falls to threshold or below; B19 combat_threshold form). DEAD in
// B24: 0 chunk callers (clone parity retained per the P5 rank audit,
// asserted in enrich_p5). Its win/threshold/ray exits are NOT tunnelled
// to the Laumspur/Cowana offer (tunnel census stays x2 at the plain+
// temp win exits per enrich_p3) -- do not wire this clone without a
// series ruling and a tunnel fix.
=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds, threshold) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b24_win_rounds = 0
    ~ b24_last_lloss = 0 // R1(B24): dead-entry reset (latent uniformity; sect80 dead-guard makes stale lasts unreadable, reset anyway)
    ~ b24_last_eloss = 0 // R1(B24): dead-entry reset
    ~ b24_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b24_win_rounds = 0
~ b24_kai_ray_used = 0
~ b24_last_lloss = 0 // R1(B24): reset at clone entry (sect80 reads after return)
~ b24_last_eloss = 0 // R1(B24): reset at clone entry
{ b24_has_gm(KaiSurge) == 1:
    ~ b24_kai_surge = 1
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
{ b24_unarmed_rounds > 0:
    { round <= b24_unarmed_rounds:
        ~ b24_force_unarmed = 1
    - else:
        ~ b24_force_unarmed = 0
    }
}
// P5(B24): timed sect-side CS mod gate retained inert parity (0 B24
// sect setters: no Karvas/timed mods in B24; whole-fight mods set
// b24_combat_cs_mod directly sect-side). Inactive unless from_round > 0.
{ b24_cs_mod_from_round > 0:
    ~ b24_combat_cs_mod = 0
    { round >= b24_cs_mod_from_round:
        { b24_cs_mod_to_round == 0:
            ~ b24_combat_cs_mod = b24_cs_mod_value
        }
        { b24_cs_mod_to_round > 0 and round <= b24_cs_mod_to_round:
            ~ b24_combat_cs_mod = b24_cs_mod_value
        }
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b24_effective_cs(immune_mb) + eff_delta
~ ratio = b24_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b24_kai_active(immune_mb)
~ psi_now = b24_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b24_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b24_flat_lloss
}
{ b24_ignore_rounds > 0 and round <= b24_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b24_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b24_has_dessi == 1 and b24_undead_foe == 1 and b24_undead_double == 0 and double_eloss == 0 and b24_force_unarmed == 0 and b24_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B24 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
    ~ eloss = eloss * 2
}
{ b24_eloss_half == 1 and eloss < 999 and eloss > 0: // P5(B24): sect53 Farmer's Son halved enemy losses
    ~ eloss = eloss / 2
}
{ b24_ignore_eloss_rounds > 0 and round <= b24_ignore_eloss_rounds: // P5(B24): Guard Dog suddenness, enemy losses ignored rounds 1-2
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
    ~ kai_loss = b24_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
// R2(B24): record round losses AFTER the surge deductions above --
// sect80 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b24_last_lloss = lloss + kai_loss + psi_loss
~ b24_last_eloss = eloss
{ b24_has_gm(Deliverance) == 1 and b24_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b24_deliverance_used = 1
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
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B24): single-round stop (sect-side b24_survive_rounds = 1; sect80
// horse-charge: one round only, then the charge carries past; caller sect80
// gates its three legs on b24_last_lloss/b24_last_eloss). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b24_survive_rounds > 0 and round >= b24_survive_rounds and lw_dead == 0:
    { b24_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b24_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "survived"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b24_win_rounds = round
    ~ b24_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b24_is_sun_prince() == 1 and b24_has_gm(KaiSurge) == 1 and b24_kai_ray_used == 0 and lw_end > 10 and b24_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b24_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b24_win_rounds = round
        ~ b24_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b24_win_rounds = round
        ~ b24_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    { foe_end <= threshold and lw_dead == 0:
        {""}**{name} falters at {foe_end} END. You break off the fight.**
        ~ b24_win_rounds = round
        ~ b24_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P3: character creation (B24 4-path wizard; source-derived) ----------
// Source (frontmatter XHTML Dec 11, numbers/names only): gamerulz.htm
// (CS RNT+25, END RNT+30; completers of Books 21-23 carry current
// CS/END + Special Items/Kai Weapon/Weapons/Backpack Items, and per
// completed adventure +1 GM Discipline / +1 CS / +2 END per gamerulz
// footnote 1 -- so 3 completions = +3 disciplines / +3 CS / +6 END
// over the New base, folded into the steppers below; print caps the
// veteran count at 3 because only Books 21-23 precede Book 24),
// discplnz.htm (Senior = 5 disciplines; Grand Weaponmastery Senior =
// proficiency with ONE weapon plus one additional distinct weapon
// per completed adventure while held, Bow RNT +5 when mastered;
// Curing +1/non-combat section capped 10/adventure), equipmnt.htm
// (pouch RNT+20 Gold Crowns, veteran adds the sum capped 50; New kit
// select 5 of Axe/Sword/Quiver-6/Lute/Dagger/Bow/2 Meals/Rope/
// Laumspur-1/Broadsword, only two Weapons; Kai Weapon choose 1-of-10
// or RNT-generate, veterans already possess one), kainame.htm
// (Tables A/B generate-or-create), levels.htm (Senior5/Superior6/
// Sentinel7/Defender8/Guardian9/Sun Knight10/Sun Lord11/Sun Thane12/
// Grand Thane13/Grand Crown14/Sun Prince15), imprvdsc.htm (Superior
// tier AnimalMastery/Assimilance/Astrology/Herbmastery/
// Elementalism/Bardsmanship; Sentinel tier GrandWeaponmastery/
// GrandPathsmanship/Astrology/Herbmastery/Elementalism/
// Bardsmanship; Defender tier Deliverance/Telegnosis/Astrology/
// Herbmastery/Elementalism/Bardsmanship -- flags only per ruling D,
// cumulative by attainment in b24_sync_new_discs).
// Veteran paths are manual reconstruction (no cross-book save import
// in this engine): completions stage offers the completion COUNT
// (1/2/3; which prior books is immaterial -- B24 has no
// veteran-memory sect leg), and sets b24_wiz_completions = count,
// disc quota 5+completions, GWM distinct-weapon quota
// 1+completions, CS stepper bounds 25+c..34+c, END stepper bounds
// 30+2c..39+2c, b24_rank_level 5+completions (6 Superior /
// 7 Sentinel / 8 Defender). NO kit repick for veterans. Moonstone
// is NOT granted here (0 B24 sects; carry-in excluded per
// B22/B23 precedent).
// Pouch (ruling B): single Belt Pouch in GOLD CROWNS cap 50. New
// pouch = RNT+20 via b24_gain_gold. Veteran carried Gold stepped
// 0-50 plus one fresh RNT+20 roll, capped 50 with capped-actual
// print (fresh roll remembered across Back loops, never re-rolled).
// Pack cap: pack_cap=10 in new_character + b24_wiz_reset before any
// offer on either path.

VAR b24_undo1 = ()
VAR b24_undo2 = ()
VAR b24_undo3 = ()
VAR b24_undo4 = ()
VAR b24_undo5 = ()
VAR b24_undo6 = ()
VAR b24_undo7 = ()
VAR b24_undo8 = () // P3(B22): GM undo stack slot 8 (inert parity; B24 quotas are 5/6/7/8)
VAR b24_undo9 = () // P3(B22): GM undo stack slot 9 (inert parity; B24 quotas are 5/6/7/8)
VAR b24_undo10 = () // P3(B22): GM undo stack slot 10 (inert parity; B24 quotas are 5/6/7/8)
VAR b24_undo11 = () // P3(B22): GM undo stack slot 11 (inert parity; B24 quotas are 5/6/7/8)
VAR b24_gwm_undo1 = ()
VAR b24_gwm_undo2 = ()
VAR b24_gwm_undo3 = ()
VAR b24_gwm_undo4 = ()
VAR b24_gwm_undo5 = ()
VAR b24_gwm_undo6 = () // P3(B22): GWM undo stack slot 6 (inert parity; B24 GWM quotas are 1/2/3/4)
VAR b24_gwm_undo7 = () // P3(B22): GWM undo stack slot 7 (inert parity; B24 GWM quotas are 1/2/3/4)
VAR b24_gwm_undo8 = () // P3(B22): GWM undo stack slot 8 (inert parity; B24 GWM quotas are 1/2/3/4)
VAR b24_gwm_undo9 = () // P3(B22): GWM undo stack slot 9 (inert parity; B24 GWM quotas are 1/2/3/4)
VAR b24_pouch_rolled = 0 // P3(B24): veteran pouch credit already printed (fresh roll remembered in b24_fresh_gc across Back loops, never re-rolled)
VAR b24_vet_pouch_raw = -1 // R3(B23): raw carried+fresh GC sum at last pouch conversion print (-1 = none printed; vet_pouch reprint key)
VAR b24_wiz_completions = 0 // P3(B24): veteran completions chosen (0 New / 1-3 prior completions); drives quotas + stepper bounds
VAR b24_disc_quota = 5 // P3(B24): GM discipline quota = 5 + completions (New 5 / Vet-1 6 / Vet-2 7 / Vet-3 8)
VAR b24_gwm_quota = 1 // P3(B24): Grand Weaponmastery distinct-weapon quota = 1 + completions (New 1 / Vet-1 2 / Vet-2 3 / Vet-3 4)
VAR b24_cs_min = 25 // P3(B24): CS stepper lower bound (creation 25-34 folded with +1 per completion)
VAR b24_cs_max = 34 // P3(B24): CS stepper upper bound
VAR b24_end_min = 30 // P3(B24): END stepper lower bound (creation 30-39 folded with +2 per completion)
VAR b24_end_max = 39 // P3(B24): END stepper upper bound
VAR b24_carried_gc = 0 // P3(B24): veteran carried Gold Crowns stepper 0-50 (GC-denominated; credited direct at pouch stage)
VAR b24_fresh_gc = 0 // P3(B24): veteran fresh pouch roll in Gold Crowns (RNT+20), rolled once and remembered

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b24_reset_gear() ===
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
~ b24_has_bow = 0
~ b24_arrows = 0
~ b24_arrows_saved = 0 // R2(B23): confiscation snapshot reset
~ b24_kai_weapon = "" // P3(B22): gear reset (Kai Weapon picked after kit; Restart clears)
~ b24_kai_weapon_type = "" // P3(B22): gear reset (see above)
~ b24_has_quiver = 0
~ b24_has_onyx_key = 0
~ b24_has_green_gem = 0
~ b24_has_platinum_amulet = 0
~ b24_has_power_spike = 0
~ b24_has_korlinium = 0
~ b24_has_dessi = 0
~ b24_has_vashna = 0
~ b24_has_helshezag = 0
~ b24_has_silver_bow = 0
~ b24_has_silver_bracers = 0
~ b24_has_jewelled_mace = 0
~ b24_has_kagonite = 0
~ b24_has_rope = 0
~ b24_has_sabito = 0
~ b24_has_stone_bowl = 0
~ b24_has_crystal_tiara = 0
~ b24_has_coil_rope = 0
~ b24_has_small_sack = 0
~ b24_has_spyglass = 0
~ b24_has_iron_key = 0
~ b24_has_talisman_of_ishir = 0
~ b24_has_matho_potion = 0
~ b24_has_oede = 0
~ b24_has_tinderbox = 0
~ b24_has_blanket = 0
~ b24_has_boar_whip = 0
~ b24_has_hammer = 0
~ b24_has_lantern = 0
~ b24_has_mirror = 0
~ b24_has_tobacco = 0
~ b24_has_military_pass = 0
~ b24_has_map_palmyrion = 0
~ b24_has_flask_of_aquas = 0
~ b24_has_sun_crystal = 0
~ b24_has_silver_seal = 0
~ b24_has_helmet = 0
~ b24_has_breastplate = 0
~ b24_has_naphtha_bomb = 0
~ b24_has_platinum_ingot = 0
~ b24_has_iron_disc = 0
~ b24_has_bronze_disc = 0
~ b24_has_ruby_ring = 0
~ b24_has_gold_cup = 0
~ b24_has_black_clasp = 0
~ b24_has_wolfs_bane_amulet = 0
~ b24_has_tome_of_darkness = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_has_kunae_ring = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_has_nzapok_amulet = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_has_scarab_wingless_dragon = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_has_blue_diamond = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_has_shamath_potion = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_has_muntaag_honey = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_has_moonstone = 0 // P2(B23): reset (inert parity; 0 setters)
~ b24_has_temujun_ring = 0 // P3(B24): reset (veteran-carry setter)
~ b24_has_iron_skull = 0 // P3(B24): reset (veteran-carry setter)
~ b24_has_siyen_crown = 0 // P3(B24): reset (veteran-carry setter)
~ b24_has_kutyan_emerald = 0 // P3(B24): reset (veteran-carry setter)
~ b24_has_hourglass = 0 // P2(B23): reset (inert parity)
~ b24_has_scented_oil = 0 // P2(B23): reset (inert parity)
~ b24_has_candles = 0 // P2(B23): reset (inert parity)
~ b24_has_slippers = 0 // P2(B23): reset (inert parity)
~ b24_has_copper_cup = 0 // P2(B23): reset (inert parity)
~ b24_has_lyre = 0 // P2(B23): reset (inert parity)
~ b24_has_chalk_ball = 0 // P2(B23): reset (inert parity)
~ b24_has_flute = 0 // P2(B23): reset (vet-pack/vault setters)
~ b24_has_lute = 0 // P3(B24): reset (New kit setter)
~ b24_has_mustow = 0 // P2(B23): reset (inert parity)
~ b24_has_sebaris = 0 // P2(B23): reset (inert parity)
~ b24_has_gallowbrush = 0 // P2(B23): reset (inert parity)
~ b24_has_alether = 0 // P2(B23): reset (shop sect166)
~ b24_alether_active = 0 // P5(B23): reset (Alether drink hook)
~ b24_kai_named_delta = 0 // P5(B23): reset
~ b24_combat_cs_mod = 0 // P5(B23): reset
~ b24_survive_rounds = 0 // P5(B23): reset
~ b24_cs_mod_value = 0 // P5(B23): reset
~ b24_cs_mod_from_round = 0 // P5(B23): reset
~ b24_cs_mod_to_round = 0 // P5(B23): reset
~ b24_eloss_half = 0 // P5(B24): reset
~ b24_ignore_eloss_rounds = 0 // P5(B24): reset
~ b24_last_lloss = 0 // P5(B23): reset
~ b24_last_eloss = 0 // P5(B23): reset
~ b24_cowana = 0 // P2(B23): reset (inert parity)
~ b24_bow_confiscated = 0 // P2(B23): reset (inert parity)
~ b24_haggle7 = 0 // P2(B23): reset (inert parity)
~ b24_has_astrology = 0 // P2(B23): reset (wizard P3)
~ b24_has_herbmastery = 0 // P2(B23): reset (wizard P3)
~ b24_has_elementalism = 0 // P2(B23): reset (wizard P3)
~ b24_has_bardsmanship = 0 // P2(B23): reset (wizard P3)
~ b24_has_skarn_ska = 0 // P3(B24): clone-parity toggle reset (0 B23 sect setters; inert)
~ b24_undead_foe = 0
~ b24_lost_item = ""
~ b24_last_starve = 3
~ b24_has_silver_clasp = 0 // P2(B22): reset
~ b24_has_leonghi_scroll = 0 // P2(B22): reset
~ b24_has_emerald_medallion = 0 // P2(B22): reset
~ b24_has_seota_dust = 0 // P2(B22): reset
~ b24_has_talisman_defiance = 0 // P2(B22): reset
~ b24_has_eye_lhaz = 0 // P2(B22): reset
~ b24_has_crystal_prism = 0 // P2(B22): reset
~ b24_has_steel_flask = 0 // P2(B22): reset
~ b24_has_pewter_goblet = 0 // P2(B22): reset
~ b24_has_quill_pen = 0 // P2(B22): reset
~ b24_has_pot_of_ink = 0 // P2(B22): reset
~ b24_has_whip = 0 // P2(B22): reset
~ b24_has_nhang_doll = 0 // P2(B22): reset
~ b24_has_scava = 0 // P2(B22): reset
~ b24_liera = 0 // P2(B22): reset
~ b24_gear_confiscated = 0 // P2(B23): reset
~ b24_all_confiscated = 0 // B22-clone inert parity reset
~ b24_gold_confiscated = 0 // B22-clone inert parity reset
~ b24_weapons_confiscated = 0 // B22-clone inert parity reset
~ b24_bribe_gc = 0 // P2(B23): reset
~ b24_torqs = 0 // P2(B23): reset
~ b24_has_jewelled_knife = 0 // P2(B23): reset
~ b24_has_silver_signet_ring = 0 // P2(B23): reset
~ b24_has_rice_wine = 0 // P2(B23): reset
~ b24_has_ivory_comb = 0 // P2(B23): reset
~ b24_has_tehda_key = 0 // P2(B23): reset
~ b24_has_ticket = 0 // P2(B23): reset
~ b24_has_scroll = 0 // P2(B23): reset
~ b24_has_stone_dagger = 0 // P2(B23): reset
~ b24_has_golden_horn = 0 // P2(B23): reset (treasure sect288)
~ b24_has_jewelled_tankard = 0 // P2(B23): reset (treasure sect288)
~ b24_has_seal = 0 // P2(B23): reset (treasure sect288)
~ b24_took_ren4 = 0 // R1(B23): reset
~ b24_took_ren132 = 0 // R1(B23): reset
~ b24_took_ren246 = 0 // R1(B23): reset
~ b24_took_ren325 = 0 // R1(B23): reset
~ b24_took_meal132 = 0 // R1(B23): reset
~ b24_took_meal325 = 0 // R1(B23): reset
~ b24_took_laum246 = 0 // R1(B23): reset
~ b24_exch37_left = 0 // Clone inert parity reset
~ b24_has_graveweed = 0 // P2(B24): reset
~ b24_has_mokradon = 0 // P2(B24): reset
~ b24_has_volzoc = 0 // P2(B24): reset
~ b24_has_ghilev = 0 // P2(B24): reset
~ b24_has_phosphor_bomb = 0 // P2(B24): reset
~ b24_has_tekaro_chalice = 0 // P2(B24): reset
~ b24_has_shovel = 0 // P2(B24): reset
~ b24_has_pliers = 0 // P2(B24): reset
~ b24_has_pincers = 0 // P2(B24): reset
~ b24_has_spike = 0 // P2(B24): reset
~ b24_has_plane = 0 // P2(B24): reset
~ b24_has_saw = 0 // P2(B24): reset
~ b24_has_bowl = 0 // P2(B24): reset
~ b24_has_pitcher = 0 // P2(B24): reset
~ b24_has_kai_clothes = 0 // P2(B24): reset
~ b24_has_dungeon_keys = 0 // P2(B24): reset
~ b24_has_red_vial = 0 // P2(B24): reset
~ b24_has_blue_vial = 0 // P2(B24): reset
~ b24_has_yellow_vial = 0 // P2(B24): reset
~ b24_has_wristband = 0 // P2(B24): reset
~ b24_has_battlemap = 0 // P2(B24): reset
~ b24_lodging_gc = 0 // P2(B24): reset
~ b24_forfeited_disc = "" // P2(B24): reset
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b24_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b24_gwm = ()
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
~ b24_undo1 = ()
~ b24_undo2 = ()
~ b24_undo3 = ()
~ b24_undo4 = ()
~ b24_undo5 = ()
~ b24_undo6 = ()
~ b24_undo7 = ()
~ b24_undo8 = ()
~ b24_undo9 = ()
~ b24_undo10 = ()
~ b24_undo11 = () // P3(B22): GM undo slot 11 (Veteran pick 11)
~ b24_gwm_undo1 = ()
~ b24_gwm_undo2 = ()
~ b24_gwm_undo3 = ()
~ b24_gwm_undo4 = ()
~ b24_gwm_undo5 = ()
~ b24_gwm_undo6 = ()
~ b24_gwm_undo7 = ()
~ b24_gwm_undo8 = ()
~ b24_gwm_undo9 = () // P3(B22): GWM undo slot 9 (Veteran pick 9)
~ b24_pouch_rolled = 0
~ b24_vet_pouch_raw = -1
~ b24_visited_bisutan = 0 // P3(B24): creation reset (inert parity; veteran builder never sets it)
~ b24_wiz_completions = 0 // P3(B24): creation reset (New path; veteran completions stage overwrites before any quota divert)
~ b24_disc_quota = 5 // P3(B24): creation reset (quota = 5 + completions)
~ b24_gwm_quota = 1 // P3(B24): creation reset (quota = 1 + completions)
~ b24_cs_min = 25 // P3(B24): creation reset (New bounds; veteran stage folds per-completion excess)
~ b24_cs_max = 34
~ b24_end_min = 30
~ b24_end_max = 39
~ b24_carried_gc = 0 // P3(B24): creation reset (veteran carried-Gold stepper)
~ b24_fresh_gc = 0 // P3(B24): creation reset (fresh pouch roll not yet rolled)
~ gold = 0 // P3(B24): creation reset (stale-pouch clear; entry rolls/conversions credit from 0, assign-over)
~ b24_rank_level = 5 // P2(B24): creation reset (P3 veteran builder sets 6/7/8 per completions)
~ b24_imp_animal_mastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b24_imp_assimilance = 0 // P3(B22): creation reset (sync sets flags-only)
~ b24_imp_astrology = 0 // P3(B22): creation reset (sync sets flags-only)
~ b24_imp_herbmastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b24_imp_elementalism = 0 // P3(B22): creation reset (sync sets flags-only)
~ b24_imp_bardsmanship = 0 // P3(B24): creation reset (sync sets flags-only)
~ b24_imp_grand_weaponmastery = 0 // P3(B24): creation reset (sync sets flags-only)
~ b24_imp_grand_pathsmanship = 0 // P3(B24): creation reset (sync sets flags-only)
~ b24_imp_deliverance = 0 // P2(B24): creation reset (sync sets flags-only)
~ b24_imp_telegnosis = 0 // P2(B24): creation reset (sync sets flags-only)
~ b24_psi_immune = 0
~ b24_kai_immune = 0
~ b24_ray_only = 0
~ b24_allbutkai_immune = 0
~ b24_alether_active = 0 // P5(B23): Alether active reset
~ b24_kai_named_delta = 0 // P5(B23): creation reset
~ b24_combat_cs_mod = 0 // P5(B23): creation reset
~ b24_survive_rounds = 0 // P5(B23): creation reset
~ b24_cs_mod_value = 0 // P5(B23): creation reset
~ b24_cs_mod_from_round = 0 // P5(B23): creation reset
~ b24_cs_mod_to_round = 0 // P5(B23): creation reset
~ b24_last_lloss = 0 // P5(B23): creation reset
~ b24_last_eloss = 0 // P5(B23): creation reset
~ b24_kai_ray_used = 0
~ b24_force_unarmed = 0
~ b24_unarmed_rounds = 0
~ b24_win_rounds = 0
~ b24_kai_surge = 0
~ b24_kai_bonus = 8
~ b24_deliverance_used = 0
~ b24_curing_used = 0 // P3(B22): Curing cap accumulator (creation-only reset; capped tick fn)
~ b24_kai_name = "" // P3(B22): Kai name reset (creation-only; finish_kit gear reset keeps it)
~ b24_psychic_double = 0
~ b24_guardian_double = 0
~ b24_kai_half = 0
~ b24_flat_lloss = 0
~ b24_somm_barred = 0
~ b24_twohand_gate = 0
~ b24_undead_double = 0
~ b24_undead_foe = 0
~ b24_spike_dagger = 0
~ b24_ignore_rounds = 0
~ b24_eloss_half = 0
~ b24_ignore_eloss_rounds = 0
~ b24_kai_cost = 1
~ b24_tagazin_margin = 0 // P3: clone VAR reset (0 B24 setters; clone parity)
~ b24_capped_lw_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b24_capped_foe_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ v10_red = 0 // P3(B22): toolkit vestigial VAR reset (0 B24 setters)
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b24_reset_gear()
~ return 1

// P3(B22): sync P2 new-discipline gate toggles from grand_master (the P2
// sect gates read b24_has_astrology/herbmastery/elementalism/
// bardsmanship). Called on every pick-loop entry, at review, and in
// finish_kit (b24_reset_gear clears the toggles, disciplines survive).
=== function b24_sync_new_discs() ===
{ grand_master ? Astrology:
    ~ b24_has_astrology = 1
- else:
    ~ b24_has_astrology = 0
}
{ grand_master ? Herbmastery:
    ~ b24_has_herbmastery = 1
- else:
    ~ b24_has_herbmastery = 0
}
{ grand_master ? Elementalism:
    ~ b24_has_elementalism = 1
- else:
    ~ b24_has_elementalism = 0
}
{ grand_master ? Bardsmanship:
    ~ b24_has_bardsmanship = 1
- else:
    ~ b24_has_bardsmanship = 0
}
// P3(B24): improved-discipline flags only (ruling D; imprvdsc.htm).
// Superior tier (Animal Mastery, Assimilance, Astrology,
// Herbmastery, Elementalism, Bardsmanship): flag = any veteran path
// (1-completion veteran IS Superior; higher veterans attained
// Superior en route, cumulative) AND the base discipline picked.
// Sentinel tier adds Grand Weaponmastery/Grand Pathsmanship flags
// gated on rank >= 7; Defender tier adds Deliverance/Telegnosis
// flags gated on rank >= 8. Astrology/Herbmastery/Elementalism/
// Bardsmanship appear in all three tiers and share the veteran
// flags above. Flags only: no B24 sect or combat reader consumes
// any imp_* flag (asserted in enrich_p3).
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b24_imp_animal_mastery = 1
- else:
    ~ b24_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b24_imp_assimilance = 1
- else:
    ~ b24_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b24_imp_astrology = 1
- else:
    ~ b24_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b24_imp_herbmastery = 1
- else:
    ~ b24_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b24_imp_elementalism = 1
- else:
    ~ b24_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b24_imp_bardsmanship = 1
- else:
    ~ b24_imp_bardsmanship = 0
}
// P3(B24): Sentinel-tier improved flags (cumulative at Defender),
// then Defender-tier-only flags below.
{ b24_rank_level >= 7 and grand_master ? GrandWeaponmastery:
    ~ b24_imp_grand_weaponmastery = 1
- else:
    ~ b24_imp_grand_weaponmastery = 0
}
{ b24_rank_level >= 7 and grand_master ? GrandPathsmanship:
    ~ b24_imp_grand_pathsmanship = 1
- else:
    ~ b24_imp_grand_pathsmanship = 0
}
{ b24_rank_level >= 8 and grand_master ? Deliverance:
    ~ b24_imp_deliverance = 1
- else:
    ~ b24_imp_deliverance = 0
}
{ b24_rank_level >= 8 and grand_master ? Telegnosis:
    ~ b24_imp_telegnosis = 1
- else:
    ~ b24_imp_telegnosis = 0
}
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b24_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b24_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b24_undo1 = d
}
{ n == 1:
    ~ b24_undo2 = d
}
{ n == 2:
    ~ b24_undo3 = d
}
{ n == 3:
    ~ b24_undo4 = d
}
{ n == 4:
    ~ b24_undo5 = d
}
{ n == 5:
    ~ b24_undo6 = d
}
{ n == 6:
    ~ b24_undo7 = d
}
{ n == 7:
    ~ b24_undo8 = d
}
{ n == 8:
    ~ b24_undo9 = d
}
{ n == 9:
    ~ b24_undo10 = d
}
{ n == 10:
    ~ b24_undo11 = d
}
~ grand_master += d
->->

=== b24_undo_gm ===
// R1: lower branches also clear higher slots (GWM-undo parity; defensive).
~ temp n = LIST_COUNT(grand_master)
{ n == 11:
    ~ grand_master -= b24_undo11
    ~ b24_undo11 = ()
}
{ n == 10:
    ~ grand_master -= b24_undo10
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 9:
    ~ grand_master -= b24_undo9
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 8:
    ~ grand_master -= b24_undo8
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 7:
    ~ grand_master -= b24_undo7
    ~ b24_undo7 = ()
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 6:
    ~ grand_master -= b24_undo6
    ~ b24_undo6 = ()
    ~ b24_undo7 = ()
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 5:
    ~ grand_master -= b24_undo5
    ~ b24_undo5 = ()
    ~ b24_undo6 = ()
    ~ b24_undo7 = ()
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 4:
    ~ grand_master -= b24_undo4
    ~ b24_undo4 = ()
    ~ b24_undo5 = ()
    ~ b24_undo6 = ()
    ~ b24_undo7 = ()
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 3:
    ~ grand_master -= b24_undo3
    ~ b24_undo3 = ()
    ~ b24_undo4 = ()
    ~ b24_undo5 = ()
    ~ b24_undo6 = ()
    ~ b24_undo7 = ()
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 2:
    ~ grand_master -= b24_undo2
    ~ b24_undo2 = ()
    ~ b24_undo3 = ()
    ~ b24_undo4 = ()
    ~ b24_undo5 = ()
    ~ b24_undo6 = ()
    ~ b24_undo7 = ()
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
{ n == 1:
    ~ grand_master -= b24_undo1
    ~ b24_undo1 = ()
    ~ b24_undo2 = ()
    ~ b24_undo3 = ()
    ~ b24_undo4 = ()
    ~ b24_undo5 = ()
    ~ b24_undo6 = ()
    ~ b24_undo7 = ()
    ~ b24_undo8 = ()
    ~ b24_undo9 = ()
    ~ b24_undo10 = ()
    ~ b24_undo11 = ()
}
->->

=== function b24_gwm_can_undo(quota) ===
{ LIST_COUNT(b24_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b24_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b24_gwm_learn(w) ===
~ temp n = LIST_COUNT(b24_gwm)
{ n == 0:
    ~ b24_gwm_undo1 = w
}
{ n == 1:
    ~ b24_gwm_undo2 = w
}
{ n == 2:
    ~ b24_gwm_undo3 = w
}
{ n == 3:
    ~ b24_gwm_undo4 = w
}
{ n == 4:
    ~ b24_gwm_undo5 = w
}
{ n == 5:
    ~ b24_gwm_undo6 = w
}
{ n == 6:
    ~ b24_gwm_undo7 = w
}
{ n == 7:
    ~ b24_gwm_undo8 = w
}
{ n == 8:
    ~ b24_gwm_undo9 = w
}
~ b24_gwm += w
->->

=== b24_gwm_undo ===
~ temp n = LIST_COUNT(b24_gwm)
{ n == 9:
    ~ b24_gwm -= b24_gwm_undo9
    ~ b24_gwm_undo9 = ()
}
{ n == 8:
    ~ b24_gwm -= b24_gwm_undo8
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ n == 7:
    ~ b24_gwm -= b24_gwm_undo7
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ n == 6:
    ~ b24_gwm -= b24_gwm_undo6
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ n == 5:
    ~ b24_gwm -= b24_gwm_undo5
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ n == 4:
    ~ b24_gwm -= b24_gwm_undo4
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ n == 3:
    ~ b24_gwm -= b24_gwm_undo3
    ~ b24_gwm_undo3 = ()
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ n == 2:
    ~ b24_gwm -= b24_gwm_undo2
    ~ b24_gwm_undo2 = ()
    ~ b24_gwm_undo3 = ()
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ n == 1:
    ~ b24_gwm -= b24_gwm_undo1
    ~ b24_gwm_undo1 = ()
    ~ b24_gwm_undo2 = ()
    ~ b24_gwm_undo3 = ()
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
->->

=== function b24_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b24_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b24_has_bow + b24_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b24_can_take_bow() ===
{ b24_bow_held() == 1:
    ~ return 0
}
{ b24_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// P3(B22): Senior/Veteran dispatcher. Pack cap 10 is set here and again
// in b24_wiz_reset before any pack offer on either path.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero, or Veteran hero from completed Books 21-23?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->


// Veteran: manual reconstruction of a completer of Books 21-23
// (no cross-book save import exists in this engine -- each book is a
// standalone Ink compile, so the veteran records their completed
// character here; B22/B23 veteran pattern parameterized by
// completions per ruling A): completions stage first (count 1/2/3),
// CS stepper = creation 25-34 folded +1 per completion, END stepper
// = creation 30-39 folded +2 per completion, carried Gold Crowns
// stepper 0-50 plus one fresh pouch roll RNT+20 capped at 50 Gold
// Crowns, disciplines quota 5+completions (any-N manual
// reconstruction), GWM distinct-weapon quota 1+completions when
// held, carried Kai Weapon picker (already possessed -- picker
// only, no random generate), Weapons picker <=2 + Bow/Quiver,
// pocket Specials Yes/No (B21-vintage Temujun Ring/Iron Skull/Siyen
// Crown/Kutyan Emerald + B22-vintage Silver Clasp/Emerald Medallion/
// Seota Dust/Talisman of Defiance/Eye of Lhaz/Crystal Prism --
// builder-declared carry set retained from B23, counted in
// special_count; Moonstone excluded -- 0 B24 sects, never offered
// here), Pack Rope/Flute/Laumspur-1-dose/Meals stepper. NO kit
// repick. NO Sommerswerd/Platinum steps (series reset). Rank:
// 1 completion = Superior (6 discs, rank_level 6), 2 completions =
// Sentinel (7 discs, rank_level 7), 3 completions = Defender
// (8 discs, rank_level 8).
=== veteran_character ===
~ b24_wiz_reset()
~ veteran_mode = 1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_completions
- (vet_completions)
{""}**Veteran: how many previous New Order adventures (Books 21-23) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines).**
+ [Completed 1 previous adventure] **Completed 1 previous adventure** ->
    ~ b24_wiz_completions = 1
    ~ b24_disc_quota = 6
    ~ b24_gwm_quota = 2
    ~ b24_cs_min = 26
    ~ b24_cs_max = 35
    ~ b24_end_min = 32
    ~ b24_end_max = 41
    ~ b24_rank_level = 6
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    -> vet_cs
+ [Completed 2 previous adventures] **Completed 2 previous adventures** ->
    ~ b24_wiz_completions = 2
    ~ b24_disc_quota = 7
    ~ b24_gwm_quota = 3
    ~ b24_cs_min = 27
    ~ b24_cs_max = 36
    ~ b24_end_min = 34
    ~ b24_end_max = 43
    ~ b24_rank_level = 7
    ~ lw_cs = 27
    ~ lw_end_max = 34
    ~ lw_end = 34
    -> vet_cs
+ [Completed all 3 previous adventures] **Completed all 3 previous adventures** ->
    ~ b24_wiz_completions = 3
    ~ b24_disc_quota = 8
    ~ b24_gwm_quota = 4
    ~ b24_cs_min = 28
    ~ b24_cs_max = 37
    ~ b24_end_min = 36
    ~ b24_end_max = 45
    ~ b24_rank_level = 8
    ~ lw_cs = 28
    ~ lw_end_max = 36
    ~ lw_end = 36
    -> vet_cs
+ [Back to path] **Back to path** -> choose_path
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} ({b24_cs_min}-{b24_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < b24_cs_min:
        ~ lw_cs = b24_cs_min
    }
    { lw_cs > b24_cs_max:
        ~ lw_cs = b24_cs_max
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < b24_cs_min:
        ~ lw_cs = b24_cs_min
    }
    { lw_cs > b24_cs_max:
        ~ lw_cs = b24_cs_max
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < b24_cs_min:
        ~ lw_cs = b24_cs_min
    }
    { lw_cs > b24_cs_max:
        ~ lw_cs = b24_cs_max
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < b24_cs_min:
        ~ lw_cs = b24_cs_min
    }
    { lw_cs > b24_cs_max:
        ~ lw_cs = b24_cs_max
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} ({b24_end_min}-{b24_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < b24_end_min:
        ~ lw_end_max = b24_end_min
    }
    { lw_end_max > b24_end_max:
        ~ lw_end_max = b24_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < b24_end_min:
        ~ lw_end_max = b24_end_min
    }
    { lw_end_max > b24_end_max:
        ~ lw_end_max = b24_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < b24_end_min:
        ~ lw_end_max = b24_end_min
    }
    { lw_end_max > b24_end_max:
        ~ lw_end_max = b24_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < b24_end_min:
        ~ lw_end_max = b24_end_min
    }
    { lw_end_max > b24_end_max:
        ~ lw_end_max = b24_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold Crowns {b24_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**
+ [Gold -5] **Gold -5** ->
    ~ b24_carried_gc = b24_carried_gc - 5
    { b24_carried_gc < 0:
        ~ b24_carried_gc = 0
    }
    { b24_carried_gc > 50:
        ~ b24_carried_gc = 50
    }
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ b24_carried_gc = b24_carried_gc - 1
    { b24_carried_gc < 0:
        ~ b24_carried_gc = 0
    }
    { b24_carried_gc > 50:
        ~ b24_carried_gc = 50
    }
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ b24_carried_gc = b24_carried_gc + 1
    { b24_carried_gc < 0:
        ~ b24_carried_gc = 0
    }
    { b24_carried_gc > 50:
        ~ b24_carried_gc = 50
    }
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ b24_carried_gc = b24_carried_gc + 5
    { b24_carried_gc < 0:
        ~ b24_carried_gc = 0
    }
    { b24_carried_gc > 50:
        ~ b24_carried_gc = 50
    }
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
{ b24_fresh_gc == 0:
    ~ b24_fresh_gc = roll_rnt() + 20
}
~ gold = 0
~ temp total_gc_vet = b24_carried_gc + b24_fresh_gc
{ total_gc_vet > 50:
    ~ total_gc_vet = 50
}
~ temp gold_gain_vet = b24_gain_gold(total_gc_vet)
// P3(B24): reprint whenever the raw carried+fresh Gold Crowns differ
// from the last printed split (R2 keyed on the capped GC total, which
// misses carried changes above the 50-GC cap -- totals were always
// correct, only the printed breakdown could go stale; unchanged
// re-entries stay silent).
{ (b24_carried_gc + b24_fresh_gc) != b24_vet_pouch_raw:
    ~ b24_vet_pouch_raw = b24_carried_gc + b24_fresh_gc
    ~ b24_pouch_rolled = 1
    {""}**Pouch +{gold_gain_vet} Gold Crowns (carried {b24_carried_gc} Gold Crowns + fresh roll {b24_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**
}
-> vet_disc
- (vet_disc)
~ b24_sync_new_discs()
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern). R1: clear BEFORE the quota divert (was skipped at quota).
{ b24_has_gm(GrandWeaponmastery) == 0:
    ~ b24_gwm = ()
    ~ b24_gwm_undo1 = ()
    ~ b24_gwm_undo2 = ()
    ~ b24_gwm_undo3 = ()
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= b24_disc_quota:
    -> vet_disc_review
}
{""}**Veteran: choose {b24_disc_quota} Grand Master Disciplines (5 carried + {b24_wiz_completions} new, one per completed adventure). ({b24_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
{ b24_rank_level >= 8:
    {""}**Rank Kai Grand Master Defender.**
}
{ b24_rank_level == 7:
    {""}**Rank Kai Grand Master Sentinel.**
}
{ b24_rank_level <= 6:
    {""}**Rank Kai Grand Master Superior.**
}
+ { page == 0 and not b24_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b24_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b24_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b24_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b24_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b24_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b24_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b24_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b24_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b24_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b24_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b24_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b24_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b24_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b24_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b24_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b24_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b24_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b24_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b24_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b24_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b24_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b24_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b24_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b24_has_gm(Astrology) } [Astrology] **Astrology** -> b24_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b24_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b24_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b24_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b24_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b24_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b24_learn_gm(Bardsmanship) -> vet_disc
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
+ { b24_gm_can_undo(b24_disc_quota) == 1 } [Undo last] **Undo last** -> b24_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b24_sync_new_discs()
{ b24_rank_level >= 8:
    {""}**Picked {b24_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**
}
{ b24_rank_level == 7:
    {""}**Picked {b24_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**
}
{ b24_rank_level <= 6:
    {""}**Picked {b24_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**
}
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b24_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b24_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b24_gwm = ()
    ~ b24_gwm_undo1 = ()
    ~ b24_gwm_undo2 = ()
    ~ b24_gwm_undo3 = ()
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b24_gwm) >= b24_gwm_quota:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose {b24_gwm_quota} weapons (1 Senior mastery + {b24_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b24_gwm_quota - LIST_COUNT(b24_gwm)} left.) Picked: {b24_gwm}.**
+ { wm_page == 0 and not (b24_gwm ? GWM_Axe) } [Axe] **Axe** -> b24_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_Sword) } [Sword] **Sword** -> b24_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b24_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b24_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_Mace) } [Mace] **Mace** -> b24_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b24_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Spear) } [Spear] **Spear** -> b24_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b24_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b24_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b24_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b24_gwm_can_undo(b24_gwm_quota) == 1 } [Undo last] **Undo last** -> b24_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery {b24_gwm_quota}: {b24_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b24_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b24_kai_weapon = "Spawnsmite"
    ~ b24_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b24_kai_weapon = "Alema"
    ~ b24_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b24_kai_weapon = "Magnara"
    ~ b24_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b24_kai_weapon = "Sunstrike"
    ~ b24_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b24_kai_weapon = "Kaistar"
    ~ b24_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b24_kai_weapon = "Valiance"
    ~ b24_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b24_kai_weapon = "Ulnarias"
    ~ b24_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b24_kai_weapon = "Raumas"
    ~ b24_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b24_kai_weapon = "Illuminatus"
    ~ b24_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b24_kai_weapon = "Firefall"
    ~ b24_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b24_kai_weapon_type} {b24_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b24_kai_weapon = ""
    ~ b24_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b24_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b24_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b24_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b24_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b24_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b24_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b24_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b24_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b24_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b24_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b24_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b24_has_bow == 1 or b24_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b24_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b24_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b24_has_quiver = 1
    ~ b24_arrows = 6
    -> vet_sp_temujun
+ [No Quiver] **No Quiver** ->
    ~ b24_has_quiver = 0
    ~ b24_arrows = 0
    -> vet_sp_temujun
+ [Back] **Back** -> vet_bow
- (vet_sp_temujun)
{""}**Veteran: carry Temujun's Ring? (Special Item)**
+ [Yes Temujun's Ring] **Yes Temujun's Ring** ->
    ~ b24_has_temujun_ring = 1
    -> vet_sp_ironskull
+ [No Temujun's Ring] **No Temujun's Ring** ->
    ~ b24_has_temujun_ring = 0
    -> vet_sp_ironskull
+ [Back] **Back** -> vet_quiver
- (vet_sp_ironskull)
{""}**Veteran: carry Iron Skull? (Special Item)**
+ [Yes Iron Skull] **Yes Iron Skull** ->
    ~ b24_has_iron_skull = 1
    -> vet_sp_siyen
+ [No Iron Skull] **No Iron Skull** ->
    ~ b24_has_iron_skull = 0
    -> vet_sp_siyen
+ [Back] **Back** -> vet_sp_temujun
- (vet_sp_siyen)
{""}**Veteran: carry Siyen Crown? (Special Item)**
+ [Yes Siyen Crown] **Yes Siyen Crown** ->
    ~ b24_has_siyen_crown = 1
    -> vet_sp_kutyan
+ [No Siyen Crown] **No Siyen Crown** ->
    ~ b24_has_siyen_crown = 0
    -> vet_sp_kutyan
+ [Back] **Back** -> vet_sp_ironskull
- (vet_sp_kutyan)
{""}**Veteran: carry Kutyan Emerald? (Special Item)**
+ [Yes Kutyan Emerald] **Yes Kutyan Emerald** ->
    ~ b24_has_kutyan_emerald = 1
    -> vet_sp_silverclasp
+ [No Kutyan Emerald] **No Kutyan Emerald** ->
    ~ b24_has_kutyan_emerald = 0
    -> vet_sp_silverclasp
+ [Back] **Back** -> vet_sp_siyen
- (vet_sp_silverclasp)
{""}**Veteran: carry Silver Clasp? (Special Item)**
+ [Yes Silver Clasp] **Yes Silver Clasp** ->
    ~ b24_has_silver_clasp = 1
    -> vet_sp_emerald
+ [No Silver Clasp] **No Silver Clasp** ->
    ~ b24_has_silver_clasp = 0
    -> vet_sp_emerald
+ [Back] **Back** -> vet_sp_kutyan
- (vet_sp_emerald)
{""}**Veteran: carry Emerald Medallion? (Special Item)**
+ [Yes Emerald Medallion] **Yes Emerald Medallion** ->
    ~ b24_has_emerald_medallion = 1
    -> vet_sp_seota
+ [No Emerald Medallion] **No Emerald Medallion** ->
    ~ b24_has_emerald_medallion = 0
    -> vet_sp_seota
+ [Back] **Back** -> vet_sp_silverclasp
- (vet_sp_seota)
{""}**Veteran: carry Pouch of Seota Dust? (Special Item)**
+ [Yes Seota Dust] **Yes Seota Dust** ->
    ~ b24_has_seota_dust = 1
    -> vet_sp_talisman
+ [No Seota Dust] **No Seota Dust** ->
    ~ b24_has_seota_dust = 0
    -> vet_sp_talisman
+ [Back] **Back** -> vet_sp_emerald
- (vet_sp_talisman)
{""}**Veteran: carry Talisman of Defiance? (Special Item)**
+ [Yes Talisman of Defiance] **Yes Talisman of Defiance** ->
    ~ b24_has_talisman_defiance = 1
    -> vet_sp_eye
+ [No Talisman of Defiance] **No Talisman of Defiance** ->
    ~ b24_has_talisman_defiance = 0
    -> vet_sp_eye
+ [Back] **Back** -> vet_sp_seota
- (vet_sp_eye)
{""}**Veteran: carry Eye of Lhaz? (Special Item)**
+ [Yes Eye of Lhaz] **Yes Eye of Lhaz** ->
    ~ b24_has_eye_lhaz = 1
    -> vet_sp_crystal
+ [No Eye of Lhaz] **No Eye of Lhaz** ->
    ~ b24_has_eye_lhaz = 0
    -> vet_sp_crystal
+ [Back] **Back** -> vet_sp_talisman
- (vet_sp_crystal)
{""}**Veteran: carry Crystal Prism? (Special Item)**
+ [Yes Crystal Prism] **Yes Crystal Prism** ->
    ~ b24_has_crystal_prism = 1
    -> vet_pack_rope
+ [No Crystal Prism] **No Crystal Prism** ->
    ~ b24_has_crystal_prism = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_eye
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b24_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b24_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b24_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_sp_crystal
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b24_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b24_has_flute = 1
    -> vet_pack_laumspur
+ [No Flute] **No Flute** ->
    ~ b24_has_flute = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (laumspur > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    { laumspur == 0:
        ~ add_laumspur(1)
    }
    -> vet_meals
+ [No Laumspur] **No Laumspur** ->
    ~ laumspur = 0
    ~ pack -= Herbs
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
~ b24_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b24_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b24_bow_held() == 1 and b24_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b24_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b24_has_bow}. Arrows {b24_arrows}. Kai Weapon {b24_kai_weapon_type} {b24_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b24_special_count()} incl. toggles). Flute {b24_has_flute}.**
{ b24_rank_level >= 8:
    {""}**Rank Kai Grand Master Defender.**
}
{ b24_rank_level == 7:
    {""}**Rank Kai Grand Master Sentinel.**
}
{ b24_rank_level <= 6:
    {""}**Rank Kai Grand Master Superior.**
}
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b24_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b24_special_count()} incl. toggles), Weapons {weapons}, Bow {b24_has_bow}, Arrows {b24_arrows}. Laumspur doses {laumspur}. Flute {b24_has_flute}. Kai Weapon {b24_kai_weapon_type} {b24_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**
{""}**Improved disciplines recorded (flags only, no mechanical effects): Superior tier Animal Mastery {b24_imp_animal_mastery}, Assimilance {b24_imp_assimilance}; Astrology {b24_imp_astrology}, Herbmastery {b24_imp_herbmastery}, Elementalism {b24_imp_elementalism}, Bardsmanship {b24_imp_bardsmanship} (all tiers); Sentinel tier Grand Weaponmastery {b24_imp_grand_weaponmastery}, Grand Pathsmanship {b24_imp_grand_pathsmanship}; Defender tier Deliverance {b24_imp_deliverance}, Telegnosis {b24_imp_telegnosis}.**
{ b24_rank_level >= 8:
    {""}**Rank Kai Grand Master Defender.**
}
{ b24_rank_level == 7:
    {""}**Rank Kai Grand Master Sentinel.**
}
{ b24_rank_level <= 6:
    {""}**Rank Kai Grand Master Superior.**
}
->->

// P3(B24): Senior creation in print order (gamerulz stats ->
// discplnz 5-of-16 -> GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo quota
// helpers are count-based (b24_gm_can_undo(quota)); slots above the New
// quotas (GM 5 / GWM 1) stay declared+reset and serve the Veteran
// quotas (GM 5+completions / GWM 1+completions) on that path. Pouch:
// (roll_rnt() + 20) Gold Crowns credited via b24_gain_gold from
// gold = 0 (entry + reroll assign-over).
=== new_character_new ===
~ b24_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = 0
~ b24_gain_gold(roll_rnt() + 20)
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
    ~ b24_gain_gold(roll_rnt() + 20)
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b24_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b24_kai_name = ""
{ kai_name_pre == 0:
    ~ b24_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b24_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b24_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b24_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b24_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b24_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b24_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b24_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b24_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b24_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b24_kai_name = b24_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b24_kai_name = b24_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b24_kai_name = b24_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b24_kai_name = b24_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b24_kai_name = b24_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b24_kai_name = b24_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b24_kai_name = b24_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b24_kai_name = b24_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b24_kai_name = b24_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b24_kai_name = b24_kai_name + "Shield"
}
{""}**Your Kai name is {b24_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b24_kai_name = "your own Kai name"
    -> pick
- (pick)
~ b24_sync_new_discs()
// P3(B22): clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern) + sync new-discipline gate toggles. R1: clear BEFORE the quota divert.
{ b24_has_gm(GrandWeaponmastery) == 0:
    ~ b24_gwm = ()
    ~ b24_gwm_undo1 = ()
    ~ b24_gwm_undo2 = ()
    ~ b24_gwm_undo3 = ()
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b24_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b24_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b24_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b24_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b24_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b24_learn_gm(Deliverance) -> pick
+ { page == 0 and not b24_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b24_learn_gm(Assimilance) -> pick
+ { page == 1 and not b24_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b24_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b24_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b24_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b24_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b24_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b24_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b24_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b24_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b24_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b24_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b24_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b24_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b24_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b24_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b24_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b24_has_gm(Astrology) } [Astrology] **Astrology** -> b24_learn_gm(Astrology) -> pick
+ { page == 3 and not b24_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b24_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b24_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b24_learn_gm(Elementalism) -> pick
+ { page == 3 and not b24_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b24_learn_gm(Bardsmanship) -> pick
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
+ { b24_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b24_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b24_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b24_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b24_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b24_gwm = ()
    ~ b24_gwm_undo1 = ()
    ~ b24_gwm_undo2 = ()
    ~ b24_gwm_undo3 = ()
    ~ b24_gwm_undo4 = ()
    ~ b24_gwm_undo5 = ()
    ~ b24_gwm_undo6 = ()
    ~ b24_gwm_undo7 = ()
    ~ b24_gwm_undo8 = ()
    ~ b24_gwm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b24_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b24_gwm)} left.) Picked: {b24_gwm}.**
+ { wm_page == 0 and not (b24_gwm ? GWM_Axe) } [Axe] **Axe** -> b24_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_Sword) } [Sword] **Sword** -> b24_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b24_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b24_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b24_gwm ? GWM_Mace) } [Mace] **Mace** -> b24_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b24_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Spear) } [Spear] **Spear** -> b24_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b24_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b24_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b24_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b24_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b24_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b24_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b24_reset_gear()
~ b24_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b24_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b24_has_bow}. Arrows {b24_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Axe) and b24_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b24_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b24_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b24_has_quiver = 1
    ~ b24_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b24_has_lute == 0 and pack_used() + 1 <= pack_cap } [Lute (Backpack)] **Lute (Backpack)** ->
    ~ b24_has_lute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b24_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b24_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b24_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b24_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b24_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Broadsword) and b24_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->
    ~ add_weapon(Broadsword)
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
    ~ b24_kai_weapon = "Spawnsmite"
    ~ b24_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b24_kai_weapon = "Alema"
    ~ b24_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b24_kai_weapon = "Magnara"
    ~ b24_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b24_kai_weapon = "Sunstrike"
    ~ b24_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b24_kai_weapon = "Kaistar"
    ~ b24_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b24_kai_weapon = "Valiance"
    ~ b24_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b24_kai_weapon = "Ulnarias"
    ~ b24_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b24_kai_weapon = "Raumas"
    ~ b24_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b24_kai_weapon = "Illuminatus"
    ~ b24_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b24_kai_weapon = "Firefall"
    ~ b24_kai_weapon_type = "Broadsword"
    -> kai_review
+ [Generate at random] **Generate at random** -> kai_gen
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> kai_pick
- (kai_review)
{""}**Kai Weapon: {b24_kai_weapon_type} {b24_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b24_kai_weapon = ""
    ~ b24_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b24_kai_weapon = ""
~ b24_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b24_kai_weapon = "Spawnsmite"
    ~ b24_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b24_kai_weapon = "Alema"
    ~ b24_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b24_kai_weapon = "Magnara"
    ~ b24_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b24_kai_weapon = "Sunstrike"
    ~ b24_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b24_kai_weapon = "Kaistar"
    ~ b24_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b24_kai_weapon = "Valiance"
    ~ b24_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b24_kai_weapon = "Ulnarias"
    ~ b24_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b24_kai_weapon = "Raumas"
    ~ b24_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b24_kai_weapon = "Illuminatus"
    ~ b24_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b24_kai_weapon = "Firefall"
    ~ b24_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b24_kai_weapon_type} {b24_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b24_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b24_bow_held() == 1 and b24_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b24_special_count()} incl. toggles), Weapons {weapons}, Bow {b24_has_bow}, Silver Bow {b24_has_silver_bow}, Arrows {b24_arrows}, Lute {b24_has_lute}, Kai Weapon {b24_kai_weapon_type} {b24_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b24_gwm}. Kai name {b24_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
