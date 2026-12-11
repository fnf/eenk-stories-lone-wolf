// === Book 25 rules.ink - P2 mechanics (see decisions.log p2-*) ===
// B25 P2 re-derived from Trail of the Wolf (25totw) source Dec 11 (levels/
// discplnz/imprvdsc/equipmnt/gamerulz + sect maintexts): rank contract
// b25_rank_level (Senior5/Superior6/Sentinel7/Defender8/Guardian9; P3 wizard
// sets 5-9 per Books21-24 completions, wiz_reset clears to 5; P2 gates read
// the helpers only, >= semantics per ruling D), Grand Master discipline
// toggles b25_has_astrology/herbmastery/elementalism/bardsmanship (P3
// wizard-synced; all other GM gates read b25_has_gm directly), improved-
// discipline flags-only per ruling D (Superior/Sentinel/Defender tiers +
// Guardian-tier imp_grand_huntmastery/kai_surge/kai_screen/magi_magic; P3
// sync writes, no sect/combat readers at P2), single Gold-Crown pouch cap
// 50 on the shared `gold` VAR (ruling B: NO shops anywhere; helpers
// b25_gain_gold/b25_pay_gold clamp 0..50 and return ACTUAL deltas), meal
// helpers b25_require_meal (Grand Huntmastery-exempt sects83/95/154/240) +
// b25_require_meal_forced (no-exemption sects129/251/340) with Gnallia
// meals (b25_gnallia_meals) eaten first at +2 END each, B25 item toggles
// wired into pack_used / special_count / lose pools / reset (Iron/Copper
// Keys, Kraan Pipe, Dargorse Buds, jar dose counters Obhanthor/Venell/
// Satchwort/Tortwich at 1 slot per jar, Potion of Finglas, Black Amulet +
// Wolf Brooch Specials, Platinum Amulet cap-exempt Special), Kai Weapon
// asterisk flag b25_kai_weapon_asterisk (sect49 sets, sects341/294/132/229
// clear, sect153 gates) and b25_visited_duadon (previous-adventure Duadon
// gate sects49/67/132/294/325; P3 wizard sets for Book-24 completers).
// Forfeit-a-discipline tunnels (sects185/296) remove from grand_master and
// clear the 4 toggles; rank level is attainment and is unchanged.
// Kai-surge/Kai-screen at P2 are Grand Master possession reads only
// (b25_has_gm); surge/screen combat basics below stay P5 placeholders.
// P3 (Dec 11): character-creation wizard re-derived below per ruling A
// (5-path variable veteran New Senior5 / 1-completion Superior6 /
// 2-completion Sentinel7 / 3-completion Defender8 / 4-completion
// Guardian9, GWM quota 1-5, GC cap-50 pouch per ruling B, B25 kit
// Axe/Broadsword/Flute; see decisions.log wiz-*/p3-*).
// PLACEHOLDER PARITY (documented inert): the combat clones (P5-owned)
// below are still scaffold clones retained ONLY so their interfaces
// compile until P5 re-derivation; clone sect content in those blocks
// is NOT Book 25 behaviour. Bow helpers below are LIVE (P4-verified:
// b25_bow_held/b25_use_arrow strict gates + entry erases coded in
// enrich_p4; helper bodies unchanged at P4). Clone item toggles with
// 0 B25 setters likewise stay as documented inert parity (0 setters).
// rules.ink - Book 25 per-book extensions + character-creation wizard.
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship // P3(B23): 16 GM disciplines (discplnz: 12 prior pool + Astrology/Herbmastery/Elementalism/Bardsmanship)
VAR grand_master = ()

=== function b25_has_gm(d) ===
~ return grand_master ? d

// Rank helpers (B25 P2): rank is the b25_rank_level VAR (levels.htm
// order: Senior 5 discs / Superior 6 / Sentinel 7 / Defender 8 /
// Guardian 9 / Sun Knight 10 / Sun Lord 11 / Sun Thane 12 / Grand
// Thane 13 / Grand Crown 14 / Sun Prince 15; no numerals are printed
// in B25 Rules - 5-9 inferred from 5 picks + 1 per completion). The
// P3 wizard sets the VAR per Books21-24 completions (New Senior 5 /
// 1 Superior 6 / 2 Sentinel 7 / 3 Defender 8 / 4 Guardian 9; ruling
// A) and wiz_reset clears it to 5 at creation entry. Rank is
// attainment: a forfeited discipline (sects185/296) does not lower
// it. P2 gates read these helpers with >= semantics (ruling D):
// sects20/91/238 print "or higher" explicitly; sects87/223/304/139
// print attained-rank wording (139's fallback names only the missing
// discipline) - attained Superior/Guardian means that rank or above,
// and Guardian 9 is the maximum reachable at B25 start anyway.
=== function b25_rank() ===
~ return b25_rank_level

=== function b25_is_senior() ===
// Senior rank helper (rank level exactly 5; the New path).
// (0 callers in B25; interface parity, asserted enrich_p3.)
{ b25_rank_level == 5:
    ~ return 1
}
~ return 0

=== function b25_is_superior() ===
// Superior-or-higher helper (rank level >= 6). Readers: sect91
// Animal Mastery gate, sect139 Bardsmanship gate, sect47 RNT mod
// (+1 per rank level above Superior).
{ b25_rank_level >= 6:
    ~ return 1
}
~ return 0

=== function b25_is_sentinel() ===
// Sentinel-or-higher helper (rank level >= 7). Readers: sect238
// Grand Weaponmastery gate, sect318 RNT mod (+1 per rank level
// above Sentinel).
{ b25_rank_level >= 7:
    ~ return 1
}
~ return 0

=== function b25_is_defender() ===
// Defender-or-higher helper (rank level >= 8). Readers: sect20
// Elementalism leg (prints Kai Grand Defender or higher).
{ b25_rank_level >= 8:
    ~ return 1
}
~ return 0

=== function b25_is_guardian() ===
// Guardian-or-higher helper (rank level >= 9; LIVE at B25: sect87
// Grand Huntmastery leg, sect223 Assimilance + Kai-surge legs,
// sect304 Elementalism leg. Reachable only at 4 completions).
{ b25_rank_level >= 9:
    ~ return 1
}
~ return 0

=== function b25_is_sun_knight() ===
// Sun Knight helper (rank level >= 10; inert parity, no B24 readers
// beyond the clone two-handed gate which needs a 0-setter flag).
{ b25_rank_level >= 10:
    ~ return 1
}
~ return 0

=== function b25_is_sun_lord() ===
// Sun Lord rank helper (rank level >= 11; inert parity).
{ b25_rank_level >= 11:
    ~ return 1
}
~ return 0

=== function b25_is_sun_thane() ===
// Sun Thane rank helper (rank level >= 12; inert parity).
{ b25_rank_level >= 12:
    ~ return 1
}
~ return 0

=== function b25_is_grand_thane() ===
// Grand Thane rank helper (rank level >= 13; inert parity).
{ b25_rank_level >= 13:
    ~ return 1
}
~ return 0

=== function b25_is_grand_crown() ===
// Grand Crown rank helper (rank level >= 14; inert parity).
{ b25_rank_level >= 14:
    ~ return 1
}
~ return 0

// Sun Prince rank helper (rank level >= 15; inert parity -- B25 start
// quotas are 5-9 discs, so the clone Kai-ray readers of this helper
// never fire; no tier mechanics coded).
=== function b25_is_sun_prince() ===
{ b25_rank_level >= 15:
    ~ return 1
}
~ return 0

// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b25_has_retained(d) ===
~ return retained ? d

// P2(B25): jar substances occupy 1 Backpack slot each while any dose
// remains (equipmnt footnotes; a jar holds 2 doses in 1 slot).
=== function b25_jar_slots() ===
~ temp js25 = 0
{ b25_obhanthor_doses > 0:
    ~ js25 = js25 + 1
}
{ b25_venell_doses > 0:
    ~ js25 = js25 + 1
}
{ b25_satchwort_doses > 0:
    ~ js25 = js25 + 1
}
{ b25_tortwich_doses > 0:
    ~ js25 = js25 + 1
}
~ return js25

// P2: multi-slot count (pack LIST + meals + Gnallia meals + jar slots +
// P2 Backpack VAR toggles below, 1 slot each). Toolkit calls
// pack_used/add_pack; cap via pack_cap (=10).
=== function pack_used() ===
// R1(B25): duplicate kai_clothes term dropped (toggle never settable in B25; B24 2-slot duplication does not apply). Tail terms (R2(B25)): Iron/Copper Keys, Kraan Pipe, Dargorse Buds, Finglas, Gnallia meals, jar slots -- comment must never sit mid-expression (Ink // truncates the line).
~ return LIST_COUNT(pack) + meals + b25_has_rope + b25_has_sabito + b25_has_stone_bowl + b25_has_crystal_tiara + b25_has_coil_rope + b25_has_small_sack + b25_has_spyglass + b25_has_talisman_of_ishir + b25_has_matho_potion + b25_has_oede + b25_has_tinderbox + b25_has_blanket + b25_has_boar_whip + b25_has_hammer + b25_has_lantern + b25_has_mirror + b25_has_tobacco + b25_has_military_pass + b25_has_map_palmyrion + b25_has_flask_of_aquas + b25_has_naphtha_bomb + b25_has_platinum_ingot + b25_has_shamath_potion + b25_has_muntaag_honey + b25_has_hourglass + b25_has_scented_oil + b25_has_candles + b25_has_slippers + b25_has_copper_cup + b25_has_lyre + b25_has_chalk_ball + b25_has_flute + b25_has_mustow + b25_has_sebaris + b25_has_gallowbrush + b25_has_alether + b25_cowana + b25_has_steel_flask + b25_has_pewter_goblet + b25_has_quill_pen + b25_has_pot_of_ink + b25_has_whip + b25_has_nhang_doll + b25_has_scava + b25_liera + b25_has_jewelled_knife + b25_has_silver_signet_ring + b25_has_rice_wine + b25_has_ivory_comb + b25_has_golden_horn + b25_has_jewelled_tankard + b25_has_seal + b25_has_graveweed + b25_has_mokradon + b25_has_volzoc + b25_has_ghilev + b25_has_phosphor_bomb + b25_has_tekaro_chalice + b25_has_shovel + b25_has_pliers + b25_has_pincers + b25_has_spike + b25_has_plane + b25_has_saw + b25_has_bowl + b25_has_pitcher + b25_has_kai_clothes + b25_has_lute + b25_has_iron_key + b25_has_copper_key + b25_has_kraan_pipe + b25_has_dargorse_buds + b25_has_finglas_potion + b25_gnallia_meals + b25_jar_slots()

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
VAR b25_gwm = ()


VAR b25_psi_immune = 0
VAR b25_kai_immune = 0
// P5(B25): immunity families from B25 source wordings -- F1
// Mindblast-only x1 sect84 Urgaroh ("immune to Mindblast (but not
// Kai-surge)": immune_mb=1 at call, Kai-surge/Psi-surge open) / F3
// immune-to-all-psychic-forms x5 sects140/172/187/222 Xaol Zombies
// ("immune to psychic attack") + sect183 Skeleton Guards ("immune
// to all psychic attacks") (kai_immune=1 + immune_mb=1). No B25
// all-but-Kai-surge sentence exists: allbutkai_immune stays inert
// parity (0 B25 setters, asserted enrich_p5).
// ray_only retained inert parity only (0 B25 setters; the Kai-ray
// Sun-Prince tier needs >=11 discs, unreachable at quotas 5/6/7/8).
// psychic_double/guardian_double readers likewise inert (0 B25 setters).
VAR b25_ray_only = 0
VAR b25_allbutkai_immune = 0 // P5(B25): family-F2 setter sect-side, cleared at combat exits (0 B25 setters -- no all-but-Kai-surge sentence in B25 source; inert parity)
VAR b25_alether_active = 0 // P5(B25): Alether +2 CS this combat (own VAR; toolkit alether_active is the B3 +4 form, never set in B25 -- 0 B25 setters, inert parity)
VAR b25_kai_named_delta = 0 // P5(B25): named Kai Weapon trigger extra over the +5 base (Raumas +1, Kaistar +2, Spawnsmite +1, Alema +2, Valiance +3, Firefall +3; equipmnt totals +6/+7/+6/+7/+8/+8), sect-side set, cleared at combat exits
VAR b25_combat_cs_mod = 0 // P5(B25): sect-side flat CS mod admitted per sect (Kai-screen-absent -3 conditionals sects140/172/187/222 + blindness -15 sect312; timed setter gate below stays inert parity with 0 B25 timed sects), cleared at combat exits
VAR b25_survive_rounds = 0 // P5(B25): stop-after-N-rounds shape (Xaol Zombie clones sects140/172/187/222 = 3 survive-3 "three rounds only"), sect-side set, cleared at combat exits
VAR b25_cs_mod_value = 0 // P5(B24): timed CS mod value (sect-side set; clone-loop gate writes b25_combat_cs_mod) -- inert parity, 0 B25 setters
VAR b25_cs_mod_from_round = 0 // P5(B25): first round the timed mod applies (0=inact; timed gate inert parity, 0 B25 sects)
VAR b25_cs_mod_to_round = 0 // P5(B25): last round the timed mod applies (0=unbounded; timed gate inert parity, 0 B25 sects)
VAR b25_last_lloss = 0 // P5(B24): last-round player CRT loss recorded by clones (sect80 comparison form; B25 records only, 0 readers)
VAR b25_last_eloss = 0 // P5(B24): last-round enemy CRT loss recorded by clones (sect80 comparison form; B25 records only, 0 readers)
// P5: Kai-ray once-per-combat latch (reset at every combat-clone entry)
VAR b25_kai_ray_used = 0
VAR b25_force_unarmed = 0
VAR b25_unarmed_rounds = 0
VAR b25_win_rounds = 0
VAR b25_kai_surge = 0
VAR b25_kai_bonus = 8
VAR b25_deliverance_used = 0
VAR b25_curing_used = 0 // P3(B22): Curing END restored this adventure (discplnz cap 10/adventure)
VAR b25_visited_bisutan = 0 // Clone inert parity (0 B25 setters/readers; superseded at P2 by b25_visited_duadon below).
VAR b25_imp_animal_mastery = 0 // P3(B23): Superior improved flag only (imprvdsc Superior tier; flags only, no sect/combat readers)
VAR b25_imp_assimilance = 0 // P3(B25): Superior+Guardian improved flag only (imprvdsc Superior and Guardian tiers; flags only, no sect/combat readers)
VAR b25_imp_astrology = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers list Astrology; flags only, no sect/combat readers)
VAR b25_imp_herbmastery = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers; flags only, no sect/combat readers)
VAR b25_imp_elementalism = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers; flags only, no sect/combat readers)
VAR b25_imp_bardsmanship = 0 // P3(B24): Superior+Sentinel+Defender improved flag only (imprvdsc all three tiers; flags only, no sect/combat readers)
VAR b25_imp_grand_weaponmastery = 0 // P3(B24): Sentinel-tier improved flag only (cumulative at Defender/Guardian; imprvdsc Sentinel tier; flags only, no sect/combat readers)
VAR b25_imp_grand_pathsmanship = 0 // P3(B24): Sentinel-tier improved flag only (cumulative at Defender/Guardian; imprvdsc Sentinel tier; flags only, no sect/combat readers)
VAR b25_imp_deliverance = 0 // P2(B24): Defender improved flag only (imprvdsc Defender tier; flags only per ruling D, wizard-synced at P3)
VAR b25_imp_telegnosis = 0 // P2(B25): Defender improved flag only (imprvdsc Defender tier; flags only per ruling D, wizard-synced at P3)
VAR b25_imp_grand_huntmastery = 0 // P2(B25): Guardian-tier improved flag only (imprvdsc Guardian tier; flags only per ruling D, P3 sync writes at rank>=9)
VAR b25_imp_kai_surge = 0 // P2(B25): Guardian-tier improved flag only (imprvdsc Guardian tier; flags only per ruling D, P3 sync writes at rank>=9)
VAR b25_imp_kai_screen = 0 // P2(B25): Guardian-tier improved flag only (imprvdsc Guardian tier; flags only per ruling D, P3 sync writes at rank>=9)
VAR b25_imp_magi_magic = 0 // P2(B25): Guardian-tier improved flag only (imprvdsc Guardian tier; flags only per ruling D, P3 sync writes at rank>=9)
VAR b25_kai_weapon = "" // P3(B22): Kai Weapon name (equipmnt table, e.g. Spawnsmite); empty = none held
VAR b25_kai_weapon_type = "" // P3(B22): Kai Weapon type Axe/Sword/Broadsword (GWM-type stacking)
VAR b25_kai_name = "" // P3(B22): Kai name from kainame generate stage (flavour only, no sect reads it)
VAR b25_has_bow = 0
VAR b25_arrows = 0
VAR b25_arrows_saved = 0 // R2(B23): arrows snapshot at confiscation (asterisk-held; restored on return, cell loot additive)
VAR b25_psychic_double = 0
VAR b25_guardian_double = 0
VAR b25_kai_half = 0
VAR b25_flat_lloss = 0
VAR b25_somm_barred = 0
VAR b25_twohand_gate = 0
VAR b25_undead_double = 0
VAR b25_spike_dagger = 0
VAR b25_ignore_rounds = 0
VAR b25_eloss_half = 0 // P5(B25): halve enemy END losses this combat (0 B25 setters -- no B25 halving sentence; inert clone parity), sect-side set, cleared at combat exits
VAR b25_ignore_eloss_rounds = 0 // P5(B25): enemy END losses ignored for the first N rounds (sect265 Skryza = 1), sect-side set, cleared at combat exits
VAR b25_lloss_reduce = 0 // P5(B25): Platinum Amulet TOTAL-damage shield pool (sects140/172/187/222 setter 5 conditional on b25_has_platinum_amulet; readers absorb min(round loss, pool) and decrement the pool, so total reduction per combat is 5 -- R1(B25) ruling on source "reduce the total damage inflicted upon you by 5"; was per-round flat), sect-side set, cleared at combat exits
VAR b25_lloss_double_rounds = 0 // P5(B25): player losses doubled for the first N rounds (sect265 = 1), sect-side set, cleared at combat exits
VAR b25_kai_cost = 1
VAR b25_tagazin_margin = 0
VAR b25_capped_lw_loss = 0
VAR b25_capped_foe_loss = 0

=== function b25_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b25_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b25_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b25_kai_weapon != "" and b25_kai_weapon_asterisk == 0: // R1(B25): asterisked (lost) Kai Weapon grants no WM term
    ~ return 1
}
~ return 0

=== function b25_gwm_has_melee() ===
{ weapons ? Axe and b25_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b25_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b25_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b25_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b25_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b25_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b25_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b25_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b25_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b25_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b25_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b25_spike_dagger == 1 and b25_gwm ? GWM_Dagger:
    ~ return 1
}
// P3(B22): Kai Weapon counts for GWM when its type is mastered (equipmnt:
// GWM bonus for the Kai Weapon type stacks with the Kai Weapon +5).
{ b25_kai_weapon_type == "Axe" and b25_gwm ? GWM_Axe and b25_kai_weapon_asterisk == 0: // R1(B25): lost Kai Weapon grants no GWM term
    ~ return 1
}
{ b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_Sword and b25_kai_weapon_asterisk == 0: // R1(B25): lost Kai Weapon grants no GWM term
    ~ return 1
}
{ b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_ShortSword and b25_kai_weapon_asterisk == 0: // R1(B25): lost Kai Weapon grants no GWM term
    ~ return 1
}
{ b25_kai_weapon_type == "Broadsword" and b25_gwm ? GWM_Broadsword and b25_kai_weapon_asterisk == 0: // R1(B25): lost Kai Weapon grants no GWM term
    ~ return 1
}
{ has_sommerswerd() == 1 and b25_somm_barred == 0 and b25_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b25_somm_barred == 0 and b25_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b25_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b25_gwm_with_kai_type() ===
// P2(B25): Grand Weaponmastery held for the wielded Kai Weapon TYPE
// (sect346 RNT mod sentence). Mirrors the Kai Weapon terms of
// b25_gwm_has_melee (Short Sword mastery counts for a Sword-type Kai
// Weapon per the Sword-token precedent in gwm_has_melee). R1(B25):
// asterisked (lost) Kai Weapon returns 0 at the guard above.
{ b25_has_gm(GrandWeaponmastery) == 0:
    ~ return 0
}
{ b25_kai_weapon_asterisk == 1: // R1(B25): lost Kai Weapon grants no GWM-with-Kai-type term
    ~ return 0
}
{ b25_kai_weapon_type == "Axe" and b25_gwm ? GWM_Axe:
    ~ return 1
}
{ b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_Sword:
    ~ return 1
}
{ b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b25_kai_weapon_type == "Broadsword" and b25_gwm ? GWM_Broadsword:
    ~ return 1
}
~ return 0

=== function b25_has_1h() ===
// Possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in B24 rules/toolkit; earlier-book proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed tokens (parity classification; inert terms 0 B25 setters, R1).
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (MagicSpear 0 grants in B24, parity term);
// Broadsword is a 2H token AND a B25 New-kit pick (equipmnt kit list);
// Quarterstaff is not a B25 kit pick (kit = Axe/Sword/Quiver/Flute/
// Dagger/Bow/2 Meals/Rope/Laumspur/Broadsword) but classified 2H here.
// R1 parity: Somm term barred-guarded + spike_dagger term (latent parity with
// b25_wm_has_melee/b25_gwm_has_melee; setter sets disjoint today).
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
{ b25_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b25_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b25_kai_weapon_type == "Axe" and b25_kai_weapon_asterisk == 0: // R1(B25): lost Kai Weapon is not held
    ~ return 1
}
{ b25_kai_weapon_type == "Sword" and b25_kai_weapon_asterisk == 0:
    ~ return 1
}
~ return 0

=== function b25_gwm_has_1h() ===
// R1 parity: GWM mastered one-handed melee held (B17 two-handed-leg
// helper, 0 B25 setters): b25_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R1 parity: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b25_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b25_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b25_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b25_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b25_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b25_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b25_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b25_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b25_spike_dagger == 1 and b25_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b25_somm_barred == 0 and b25_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b25_somm_barred == 0 and b25_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b25_gwm ? GWM_Spear:
    ~ return 1
}
{ b25_kai_weapon_type == "Axe" and b25_gwm ? GWM_Axe and b25_kai_weapon_asterisk == 0: // R1(B25): lost Kai Weapon grants no GWM term
    ~ return 1
}
{ b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_Sword and b25_kai_weapon_asterisk == 0:
    ~ return 1
}
{ b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_ShortSword and b25_kai_weapon_asterisk == 0:
    ~ return 1
}
~ return 0

=== function b25_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 parity (B17 two-handed fix; 0 B25 setters): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b25_has_1h). Possession proxy kept (no wielded state).
{ b25_force_unarmed == 1 or b25_gear_confiscated == 1: // R1(B24): confiscated gear = unarmed (flag inert parity 0 B25 setters; force_unarmed likewise 0 B25 setters at P5)
    ~ return 0
}
{ b25_twohand_gate == 1:
    { b25_has_gm(GrandWeaponmastery) == 1 and b25_is_sun_knight() == 1:
        { b25_gwm_has_melee() == 1:
            ~ return 5
        }
        { b25_has_retained(RetWeaponmastery) == 1 and b25_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b25_has_gm(GrandWeaponmastery) == 1 and b25_gwm_has_1h() == 1:
        ~ return 5
    }
    { b25_has_retained(RetWeaponmastery) == 1 and b25_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b25_has_gm(GrandWeaponmastery) == 1 and b25_gwm_has_melee() == 1:
    ~ return 5
}
{ b25_has_retained(RetWeaponmastery) == 1 and b25_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b25_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (bow-shot RNT mods land at P1/P4).
{ b25_has_gm(GrandWeaponmastery) == 1 and b25_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- psychic bonuses (Kai-surge / Psi-surge stack; Mindblast exclusive with Kai-surge) ----------

=== function b25_kai_active(immune_mb) ===
{ b25_kai_surge == 0:
    ~ return 0
}
{ b25_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b25_kai_immune == 1:
    ~ return 0
}
{ b25_psi_immune == 1:
    ~ return 0
}
{ b25_ray_only == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b25_psi_active(immune_mb) ===
// P3(B22): retained Psi-surge stacks with Kai-surge (P0 ruling; discplnz
// bars only Kai-surge+Mindblast simultaneously). When Kai-surge is active
// Psi-surge also applies (b25_bonus_psychic sums both; combat clones
// charge Kai-surge 1 END + Psi-surge 2 END per round). When Kai-surge is
// inactive the GM Mindblast fallback (+4 free) keeps precedence.
{ b25_psi_immune == 1:
    ~ return 0
}
{ b25_kai_immune == 1:
    ~ return 0
}
{ b25_ray_only == 1:
    ~ return 0
}
{ b25_allbutkai_immune == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b25_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b25_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b25_bonus_psychic(immune_mb) ===
// P3(B22) priority: Kai-surge toggle +8 AND retained Psi-surge +4 stack
// (P0 ruling, see b25_psi_active); else GM Kai-surge Mindblast +4 free
// (lesser Kai-surge use, exclusive with Kai-surge per discplnz); else
// retained Psi-surge +4 (cost 2/round in combat fns); else retained
// Mindblast +2 free. Gates: surges need END>6; per-combat immunity flags;
// immune_mb arg blocks Mindblast only.
// P5(B25) immunity families (B25 source wordings): F1 Mindblast-only
// sect84 Urgaroh (immune_mb=1 at call; Kai-surge +8 and Psi-surge open) /
// F3 immune-to-all-forms Xaol Zombies sects140/172/187/222 ("immune to
// psychic attack") + Skeleton Guards sect183 ("immune to all psychic
// attacks") (kai_immune=1 + immune_mb 0->1: every psychic form
// blocked). No B25 all-but-Kai-surge (F2) sentence: allbutkai reader
// inert (0 setters). psychic_double/guardian_double readers below are
// inert clone parity (0 B25 setters, asserted enrich_p5). Kai-surge/
// Mindblast basics per discplnz.htm (+8 cost 1, END>6; Mindblast +4
// free exclusive) -- clone toggle form held from B22-B24.
~ temp base = 0
~ temp named_sub = 0
{ b25_kai_active(immune_mb) == 1:
    ~ base = base + b25_kai_bonus
    ~ named_sub = named_sub + b25_kai_bonus
    { b25_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b25_has_gm(KaiSurge) == 1 and immune_mb == 0 and b25_kai_immune == 0 and b25_psi_immune == 0 and b25_ray_only == 0 and b25_allbutkai_immune == 0:
    ~ base = 4
    ~ named_sub = named_sub + 4
}
{ base == 0 and b25_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b25_kai_immune == 0 and b25_psi_immune == 0 and b25_ray_only == 0 and b25_allbutkai_immune == 0:
    ~ base = 2
    ~ named_sub = named_sub + 2
}
{ b25_kai_half == 1:
    ~ base = base / 2
}
{ b25_psychic_double == 1:
    ~ base = base + named_sub
}
{ b25_guardian_double == 1 and b25_is_guardian() == 1 and b25_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b25_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P5(B25): forced-unarmed whole fight (0 B25 setters -- no B25 unarmed combat sentence; inert clone parity): weapon
// bonuses off (Sommerswerd +8 cancelled here; WM/GWM suppressed in
// b25_bonus_weaponmastery).
{ b25_force_unarmed == 1 or b25_gear_confiscated == 1: // R1(B24): confiscated = unarmed (inert parity)
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// B24 inert parity: Sommerswerd barred this combat (0 B25 setters,
// asserted enrich_p5; reader only): Sommerswerd +8 suppressed (player
// fights with another weapon; no wielded-weapon state).
{ b25_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// B24 inert parity: Sommerswerd +4 reader below has 0 B25 setters/
// grants (asserted enrich_p5; B24 source sommerswerd census 0, series
// reset, wizards never grant it). Reader kept dead for clone parity.
{ has_sommerswerd() == 1 and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_somm_barred == 0:
    ~ cs = cs + 4
}
// B25 inert parity: Skarn-Ska +5 reader below has 0 B25 setters
// (asserted enrich_p5; no Skarn sentence in B25 source).
{ b25_has_skarn_ska == 1 and b25_force_unarmed == 0 and b25_gear_confiscated == 0:
    ~ cs = cs + 5
}
// Kai Weapon +5 CS base while wielded/possessed (equipmnt Kai Weapons
// table; possession proxy, no wielded state).
// P5(B25): NAMED triggers only (ruling C) -- the extra over the +5
// base is sect-side b25_kai_named_delta from equipmnt printed TOTALs:
// Raumas total +6 vs winged (delta +1), Kaistar total +7 at night
// (delta +2), Spawnsmite total +6 vs reptilian (delta +1), Alema
// total +7 vs undead (delta +2), Valiance total +8 vs magicians/
// magic-born (delta +3), Firefall total +8 vs fire-emitting (delta
// +3), each coded only at sects whose combat sentence names that
// weapon (see enrich_p5 census). The full situational table stays
// INERT (Magnara/Sunstrike/Ulnarias/Illuminatus 0 B25 sect hits,
// asserted). Weapon bonus: suppressed while forced unarmed.
// P5(B25) asterisk: b25_kai_weapon_asterisk==1 means the Kai Weapon
// is lost/not in possession (sect49 print; cleared sects132/229/
// 294/341), so every Kai Weapon possession bonus below is gated off
// while asterisked -- the source "if you possess" sentences cannot
// fire for a lost weapon. No other asterisk combat term is printed.
{ b25_kai_weapon != "" and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_kai_weapon_asterisk == 0: // P5(B25): asterisk-gated
    ~ cs = cs + 5
}
{ b25_kai_named_delta != 0 and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_kai_weapon_asterisk == 0: // P5(B25): asterisk-gated
    ~ cs = cs + b25_kai_named_delta
}
// P5(B25): sect-side flat CS mod (B25 live Kai-screen-absent -3
// sects140/172/187/222 + blindness -15 sect312; timed gate below inert
// parity 0 B25 sects; cleared at every combat exit).
{ b25_combat_cs_mod != 0:
    ~ cs = cs + b25_combat_cs_mod
}
// B25 inert parity: Talisman of Defiance +2 CS reader (0 B25 source
// mentions, 0 sect setters -- asserted enrich_p5; toggle settable only
// by the P3 veteran carryover builder, where declared it applies as in
// B22). Reader retained (a Special-Item bonus, not a weapon bonus).
// R2(B24) parity: seized under total confiscation in clone books, so
// no +2 while gear_confiscated (flag inert parity, 0 B25 setters).
{ b25_has_talisman_defiance == 1 and b25_gear_confiscated == 0:
    ~ cs = cs + 2
}
// R1: Kai Weapon held also cancels the toolkit -4 unarmed penalty
// (Kai Weapon is a wielded melee weapon carried as a Special Item, not
// in the weapons LIST, so unarmed_penalty() would otherwise net the
// +5 to +1 for Kai-only builds). Conditions mirror the penalty terms
// exactly; RetWeaponmastery holders take the undo below instead (one
// +4 cancel only, never both).
{ b25_kai_weapon != "" and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_kai_weapon_asterisk == 0 and b25_has_retained(RetWeaponmastery) == 0 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0: // P5(B25): asterisked (lost) Kai Weapon cancels nothing
    ~ cs = cs + 4
}
// P5(B25): Alether +2 CS this combat while drunk (inert parity: 0 B25
// source mentions/setters; live B23 shop-sect166 form retained
// clone-only; own VAR b25_alether_active set by b25_offer_alether,
// cleared at every combat exit in b25_clear_combat_flags).
{ b25_alether_active == 1:
    ~ cs = cs + 2
}
// R2(B23): confiscated/forced-unarmed fighters are bare-handed in print
// even though the seized weapons LIST is retained (flag-only model), so
// apply the toolkit -4 here for LIST>0 (toolkit keys on LIST==0 only);
// Kai Weapon cancel above stays blocked while confiscated/forced (seized).
{ b25_force_unarmed == 1 or b25_gear_confiscated == 1:
    { suppress_unarmed == 0 and LIST_COUNT(weapons) > 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
        ~ cs = cs - 4
    }
}
// Retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B20, 0 grants), not already suppressed).
{ b25_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// R2(B23): RetWeaponmastery undo for the confiscated/forced LIST>0 case
// above (mutually exclusive with the LIST==0 undo: exactly one +4).
{ b25_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) > 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and (b25_force_unarmed == 1 or b25_gear_confiscated == 1):
    ~ cs = cs + 4
}
~ cs = cs + b25_bonus_weaponmastery()
~ cs = cs + b25_bonus_psychic(immune_mb)
~ return cs

// ---------- Bow / ammo helpers (takes wired at P2/P3; strict-fire gates/spends at P4) ----------

=== function b25_bow_held() ===
// Plain Bow (Silver Bow term inert parity: 0 B25 setters anywhere,
// incl. the P3 wizard; strict firing gates/spends coded at P4).
{ b25_has_bow == 1:
    ~ return 1
}
{ b25_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b25_use_arrow() ===
{ b25_bow_held() == 0:
    ~ return 0
}
{ b25_arrows > 0:
    ~ b25_arrows = b25_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B25 census in decisions.log p2-items) ----------

// ---------- P0: item toggles (inert parity placeholders; re-derived at P2) ----------

VAR b25_has_rope = 0 // P2(B25): Rope (Backpack; loot take sect109; gates sects29/159 ->133; RNT +1 mods sects144/329)
VAR b25_has_sabito = 0
VAR b25_has_stone_bowl = 0
VAR b25_has_crystal_tiara = 0
VAR b25_has_coil_rope = 0
VAR b25_has_small_sack = 0
VAR b25_has_spyglass = 0
VAR b25_has_iron_key = 0 // P2(B25): Iron Key (Backpack; takes sects14/101/330; gates sects55 ->273 (shank snaps, erased at sect273), 162 ->85, 305 ->93; retained at sects85/93 per source silence)
VAR b25_has_talisman_of_ishir = 0
VAR b25_has_matho_potion = 0
VAR b25_has_oede = 0
VAR b25_has_tinderbox = 0 // P2(B25): Tinderbox (Backpack; loot take sect109; no B25 gate reader)
VAR b25_has_blanket = 0
VAR b25_has_boar_whip = 0
VAR b25_has_hammer = 0
VAR b25_has_lantern = 0
VAR b25_has_mirror = 0
VAR b25_has_tobacco = 0
VAR b25_has_military_pass = 0
VAR b25_has_map_palmyrion = 0
VAR b25_has_flask_of_aquas = 0
VAR b25_has_naphtha_bomb = 0
VAR b25_has_platinum_ingot = 0
VAR b25_has_quiver = 0
VAR b25_has_onyx_key = 0
VAR b25_has_green_gem = 0
VAR b25_has_platinum_amulet = 0 // P2(B25): Platinum Amulet (Special, worn; forced record sect1, cap-exempt per source parenthetical -- excluded from special_count; combat effect P5)
VAR b25_has_power_spike = 0
VAR b25_has_korlinium = 0
VAR b25_has_dessi = 0
VAR b25_undead_foe = 0
VAR b25_last_starve = 3
VAR b25_lost_item = ""
VAR b25_has_vashna = 0
VAR b25_has_helshezag = 0
VAR b25_has_silver_bow = 0
VAR b25_has_silver_bracers = 0
VAR b25_has_jewelled_mace = 0
VAR b25_has_kagonite = 0
VAR b25_has_sun_crystal = 0
VAR b25_has_silver_seal = 0
VAR b25_has_helmet = 0
VAR b25_has_breastplate = 0
VAR b25_has_iron_disc = 0
VAR b25_has_bronze_disc = 0
VAR b25_has_ruby_ring = 0
VAR b25_has_gold_cup = 0
VAR b25_has_black_clasp = 0
VAR b25_has_wolfs_bane_amulet = 0
VAR b25_has_skarn_ska = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_tome_of_darkness = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_kunae_ring = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_nzapok_amulet = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_scarab_wingless_dragon = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_blue_diamond = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_shamath_potion = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_muntaag_honey = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_moonstone = 0 // P3(B25): Moonstone (Special; counted in b25_special_count but NEVER set in B25 -- no sect setter, no wizard setter; excluded per B22/B23 ruling, carry-in excluded)
VAR b25_has_silver_clasp = 0 // P3(B25): Silver Clasp (Special pocket; veteran-carry declaration setter only (B22-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_leonghi_scroll = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_has_emerald_medallion = 0 // P3(B25): Emerald Medallion (Special pocket; veteran-carry declaration setter only (B22-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_seota_dust = 0 // P3(B25): Pouch of Seota Dust (Special; veteran-carry declaration setter only (B22-vintage), 0 B25 sect setters; counted in b25_special_count; usable in offer tunnel (R1(B25) comment honesty, B24 R2 pattern))
VAR b25_has_talisman_defiance = 0 // P3(B25): Talisman of Defiance (Special; veteran-carry declaration setter only (B22-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_eye_lhaz = 0 // P3(B25): Eye of Lhaz (Special; veteran-carry declaration setter only (B22-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_crystal_prism = 0 // P3(B25): Crystal Prism (Special; veteran-carry declaration setter only (B22-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_steel_flask = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_has_pewter_goblet = 0 // P2(B25): Pewter Goblet (Backpack; loot take sect333; no B25 gate reader)
VAR b25_has_quill_pen = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_has_pot_of_ink = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_has_whip = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_has_nhang_doll = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_has_scava = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_liera = 0 // B22-clone inert parity (0 B25 setters; B22 sect claims dropped at R1 doc sweep)
VAR b25_gear_confiscated = 0 // Clone inert parity (0 B25 setters: B25 has no confiscation asterisk; flag + offer guards stay inert)
VAR b25_all_confiscated = 0 // B22-clone inert parity (0 B25 setters; B23 total confiscation uses b25_gear_confiscated, pouch kept)
VAR b25_gold_confiscated = 0 // B22-clone inert parity (0 B25 setters; no B23 pouch snapshot -- pouch is never confiscated)
VAR b25_weapons_confiscated = 0 // B22-clone inert parity (0 B25 setters)
VAR b25_rank_level = 5 // P2(B25): rank contract (levels.htm discs count: Senior5/Superior6/Sentinel7/Defender8/Guardian9); P3 wizard sets 5/6/7/8/9 per Books21-24 completions, wiz_reset clears to 5; P2 gates read b25_rank_level helpers only (default 5 = Senior)
VAR b25_bribe_gc = 0 // Clone inert parity (0 B25 setters/mentions; B25 gold-gated legs = 0, no offer counter)
VAR b25_torqs = 0 // Clone inert parity (0 B25 setters/mentions)
VAR b25_has_temujun_ring = 0 // P3(B25): Temujun's Ring (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_iron_skull = 0 // P3(B25): Iron Skull (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_siyen_crown = 0 // P3(B25): Siyen Crown (Special; veteran-carry declaration setter only (B21-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_kutyan_emerald = 0 // P3(B25): Kutyan Emerald (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B25 sect setters; counted in b25_special_count)
VAR b25_has_hourglass = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_scented_oil = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_candles = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_slippers = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_copper_cup = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_lyre = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_chalk_ball = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_flute = 0 // P3(B25): Flute (Backpack; New kit setter per equipmnt + veteran-pack declaration setter; 0 B25 sect setters).
VAR b25_has_lute = 0 // P3(B25): Lute musical instrument (Backpack; inert parity, 0 B25 setters: B25 kit swaps in Flute, Lute out).
VAR b25_has_mustow = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_sebaris = 0 // B21-clone inert parity (0 B25 setters; enrich_p3 PARITY_DEAD)
VAR b25_has_gallowbrush = 0 // Clone inert parity (0 B25 setters/mentions; B24 lab/tray claims dropped)
VAR b25_has_alether = 0 // Clone inert parity (0 B25 setters/mentions: Alether never appears in B25 source; drink hook stays inert)
VAR b25_cowana = 0 // B21-clone inert parity (0 B25 setters/mentions in source; old sect317/80 claims were clone residue)
VAR b25_bow_confiscated = 0 // Clone inert parity (0 B25 setters; earlier-book sect claims were clone residue)
VAR b25_haggle7 = 0 // Clone inert parity (0 B25 setters; earlier-book sect claims were clone residue)
VAR b25_has_astrology = 0 // P2(B25): Astrology gate toggle (wizard-synced P3; 0 B25 sect readers -- Astrology is never mentioned in B25 maintext; forfeit clears toggle)
VAR b25_has_herbmastery = 0 // P2(B25): Herbmastery gate toggle (wizard-synced P3; live gates sects81 ->202, 177 ->234, 262 ->163; forfeit clears toggle)
VAR b25_has_elementalism = 0 // P2(B25): Elementalism gate toggle (wizard-synced P3; live gates sects45/135 ->331, 150 ->210, 188 ->47, 20 ->326 (Defender+), 304 ->170 (Guardian+); forfeit clears toggle)
VAR b25_has_bardsmanship = 0 // P2(B25): Bardsmanship gate toggle (wizard-synced P3; live gates sect9 ->246, 139 ->259 (Superior+); forfeit clears toggle)
VAR b25_has_jewelled_knife = 0 // Clone inert parity (0 B25 setters)
VAR b25_has_silver_signet_ring = 0 // Clone inert parity (0 B25 setters)
VAR b25_has_rice_wine = 0 // Clone inert parity (0 B25 setters)
VAR b25_has_ivory_comb = 0 // Clone inert parity (0 B25 setters)
VAR b25_has_tehda_key = 0 // Clone inert parity (0 B25 setters; B23 Tehda Key sect claims dropped)
VAR b25_has_ticket = 0 // Clone inert parity (0 B25 setters; B23 Riverboat Ticket claims dropped)
VAR b25_has_scroll = 0 // Clone inert parity (0 B25 setters; B23 Sadanzo Scroll claims dropped)
VAR b25_has_stone_dagger = 0 // Clone inert parity (0 B25 setters; B23 Stone Dagger claims dropped)
VAR b25_has_golden_horn = 0 // Clone inert parity (0 B25 setters; B23 treasure claims dropped)
VAR b25_has_jewelled_tankard = 0 // Clone inert parity (0 B25 setters; B23 treasure claims dropped)
VAR b25_has_seal = 0 // Clone inert parity (0 B25 setters; B23 treasure claims dropped)
VAR b25_took_ren4 = 0 // Clone inert parity (0 B25 setters; B23 Ren claims dropped -- B24 is GC-only)
VAR b25_took_ren132 = 0 // Clone inert parity (0 B25 setters; B23 Ren claims dropped)
VAR b25_took_ren246 = 0 // Clone inert parity (0 B25 setters; B23 Ren claims dropped)
VAR b25_took_ren325 = 0 // Clone inert parity (0 B25 setters; B23 Ren claims dropped)
VAR b25_took_meal132 = 0 // Clone inert parity (0 B25 setters; B23 loot claims dropped)
VAR b25_took_meal325 = 0 // Clone inert parity (0 B25 setters; B23 loot claims dropped)
VAR b25_took_laum246 = 0 // Clone inert parity (0 B25 setters; B23 loot claims dropped)
VAR b25_exch37_left = 0 // Clone inert parity (0 B25 setters; sect37 exchange was the clone book's; B25 sect37 is a wall-fall/Kai-alchemy leg, no exchange)

// Clone inert-parity toggles (0 B25 setters; retained for the P3/P5
// placeholder interfaces below; sect setters would be enrich_p2).
VAR b25_has_graveweed = 0 // Clone inert parity (0 B25 setters; B24 lab-potion claims dropped).
VAR b25_has_mokradon = 0 // Clone inert parity (0 B25 setters; B24 lab-potion claims dropped).
VAR b25_has_volzoc = 0 // Clone inert parity (0 B25 setters; B24 lab-potion claims dropped).
VAR b25_has_ghilev = 0 // Clone inert parity (0 B25 setters; B24 Ghilev claims dropped).
VAR b25_has_phosphor_bomb = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_tekaro_chalice = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_shovel = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_pliers = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_pincers = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_spike = 0 // P2(B25): Spike (Backpack tool; 0 B25 sect setters -- no B25 take; RNT Spike-or-Dagger +1 mods sects57/108 read this toggle; veteran declaration page vet_pack_spike added R1(B25) (gamerulz carry-over of Backpack Items from Books 21-24, Spike taken e.g. B24 sect79), in lose pools
VAR b25_has_plane = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_saw = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_bowl = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_pitcher = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_kai_clothes = 0 // Clone inert parity (0 B25 setters; B24 2-slot claims dropped).
VAR b25_has_dungeon_keys = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_red_vial = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_blue_vial = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_yellow_vial = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_wristband = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_has_battlemap = 0 // Clone inert parity (0 B25 setters; B24 claims dropped).
VAR b25_lodging_gc = 0 // Clone inert parity (0 B25 setters/readers; B24 sect328 lodging tunnel does not exist in B25 -- no shops/spends per ruling B).
VAR b25_forfeited_disc = "" // P2(B25): discipline forfeited at sects185/296 (choice tunnel removes it from grand_master; restored only in a future adventure, no in-book restore)
// P2(B25): LIVE Book 25 state (sect setters in enrich_p2; wired into
// pack_used / special_count / lose pools / reset below).
VAR b25_kai_weapon_asterisk = 0 // P2(B25): Kai Weapon asterisk flag (1 = Kai Weapon lost: sect49 sets on failing to find it; sects341/294/132/229 clear on recovery; sect153 reads it as the possession gate ->225/341; wizard creation is never asterisked)
VAR b25_visited_duadon = 0 // P2(B25): visited Duadon in a previous New Order adventure (Book 24); P3 wizard veteran path sets 1 for Book-24 completers; readers sects49/67/132/294/325 gate ->255 (Not ->136 kept open)
VAR b25_has_copper_key = 0 // P2(B25): Copper Key (Backpack; takes sects302/109; gates sects55 ->176, 125 ->338; pocketed/retained after use per sect176)
VAR b25_has_kraan_pipe = 0 // P2(B25): Kraan Pipe (Backpack; take sect246 via Bardsmanship leg sect9; gate sect345 ->139; discarded sect213)
VAR b25_has_dargorse_buds = 0 // P2(B25): Dargorse Buds, 1 dose (Backpack; take sect202; gate sect200 ->230; tipped out sects141/292)
VAR b25_has_black_amulet = 0 // P2(B25): Black Amulet (Special, tunic pocket; takes sects109/122; gate sect243 ->156; consumed sects40 (explosion) / 212+289 (hurled))
VAR b25_has_wolf_brooch = 0 // P2(B25): Wolf Brooch (Special; forced record sect60; no mechanical reader in B25 source)
VAR b25_has_finglas_potion = 0 // P2(B25): Potion of Finglas, 1 dose (Backpack; take sect209; swallow restores 7 END via b25_drink_finglas)
VAR b25_gnallia_meals = 0 // P2(B25): Gnallia meals held in the Meals section (take sect12, max 5 slots in pack_used); eaten before carried Meals by b25_require_meal/_forced at +2 END each
VAR b25_obhanthor_doses = 0 // P2(B25): Obhanthor jar doses (1 slot while >0; take sects79/163 +2; dose restores 5 END with a Meal via b25_use_obhanthor)
VAR b25_venell_doses = 0 // P2(B25): Venell vial doses (1 slot while >0; take sect234 +2; dose restores 5 END with a Meal via b25_use_venell)
VAR b25_satchwort_doses = 0 // P2(B25): Satchwort jar doses (1 slot while >0; take sect163 +2; dose restores 3 END after combat via b25_use_satchwort)
VAR b25_tortwich_doses = 0 // P2(B25): Tortwich vial doses (1 slot while >0; takes sects130/234 +2; dose restores 3 END after combat via b25_use_tortwich)
VAR b25_took101_arrows = 0 // P2(B25): loot one-shot flags (sects101/330 watchtower loot, sect109, sect333; gain choices in enrich_p2 loot tunnels fire once each)
VAR b25_took101_meals = 0 // P2(B25): loot one-shot flag sect101 Meals gain
VAR b25_took101_gc = 0 // P2(B25): loot one-shot flag sect101 Gold Crowns gain
VAR b25_took330_arrows = 0 // P2(B25): loot one-shot flag sect330 Arrows gain
VAR b25_took330_meals = 0 // P2(B25): loot one-shot flag sect330 Meals gain
VAR b25_took330_gc = 0 // P2(B25): loot one-shot flag sect330 Gold Crowns gain
VAR b25_took109_arrows = 0 // P2(B25): loot one-shot flag sect109 Arrows gain
VAR b25_took333_arrows = 0 // P2(B25): loot one-shot flag sect333 Arrows gain
VAR b25_took333_meals = 0 // P2(B25): loot one-shot flag sect333 Meals gain
VAR b25_took53_decanter = 0 // P2(B25): Laumspur decanter one-shot flag sect53 (tunnel choice fires once)
VAR b25_took116_decanter = 0 // P2(B25): Laumspur decanter one-shot flag sect116
// P3(B25) parity note: b25_has_tome_of_darkness / b25_has_korlinium have
// 0 B25 sect setters (inert clone toggles) -- b25_special_count() is
// display-only (cap 12 unenforced, series precedent). Platinum Amulet
// (sect1 forced record, cap-exempt) is live in B25 (R1(B25) sweep).

// ---------- P2: weapons total / offers (2-slot incl Bow; no armoury/shop in B25 -- R1(B25) sweep; offer helpers below 0 callers, inert parity) ----------

=== function b25_weapons_total() ===
// P2: 2-weapon cap counts the Bow and the Silver Bow alongside LIST weapons
// (Silver Bow inert parity: 0 B25 setters anywhere -- B25 source has no
// Silver Bow; term kept for weapons_total clone parity).
~ return LIST_COUNT(weapons) + b25_has_bow + b25_has_silver_bow

=== b25_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b25_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and b25_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b25_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b25_weapons_total() >= 2 and b25_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b25_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b25_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4); early-exit
// when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b25_bow_held() == 1:
    ->->
}
+ { b25_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b25_has_bow = 1
    {""}**Took Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ [Leave the Bow.] **Leave the Bow.** ->
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b25_has_bow = 1
    {""}**Swapped Sword for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b25_has_bow = 1
    {""}**Swapped Broadsword for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b25_has_bow = 1
    {""}**Swapped Axe for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b25_has_bow = 1
    {""}**Swapped Dagger for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b25_has_bow = 1
    {""}**Swapped Mace for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b25_has_bow = 1
    {""}**Swapped Quarterstaff for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b25_has_bow = 1
    {""}**Swapped Spear for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b25_has_bow = 1
    {""}**Swapped Warhammer for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->
+ { b25_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b25_has_bow = 1
    {""}**Swapped BoneSword for Bow. Weapons: {weapons} Bow {b25_has_bow}.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades prints) ----------

=== function b25_require_meal() ===
// P2(B25): Grand Huntmastery hunt (return 2, no meal eaten) ->
// Gnallia meal (+2 END, return 1) -> carried Meal (1) -> starve -3
// END (0, actual delta in b25_last_starve). B25 census (p2-meals):
// 4 forced sects carry the unless-Grand-Huntmastery sentence
// (sects83/95/154/240), so hunted/eaten/starved outcomes are
// per-sect identical. Sects129/251/340 use b25_require_meal_forced
// (their sentences state the reader is unable to use Grand
// Huntmastery in this instance).
// R2: lw_dead guard mirrors b25_curing_tick/drink helpers (unreachable
// here -- meal sects entered alive -- uniformity only).
{ lw_dead == 1:
    ~ return 0
}
{ b25_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ b25_gnallia_meals > 0:
    ~ b25_gnallia_meals = b25_gnallia_meals - 1
    ~ temp gn25 = lw_end + 2
    { gn25 > lw_end_max:
        ~ gn25 = lw_end_max
    }
    ~ lw_end = gn25
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b25_last_starve = 3
- else:
    ~ b25_last_starve = lw_end
}
~ lw_end = lw_end - b25_last_starve
~ check_death()
~ return 0

=== function b25_require_meal_forced() ===
// P2(B25): no-exemption variant x3 (sects129/251/340 -- each source
// sentence states the reader is unable to use Grand Huntmastery to
// forage in this instance), so eat-1-Meal-or-starve-3 applies to GH
// holders too. Gnallia meals are still eaten first (+2 END each).
// Returns 1 (ate) / 0 (starved, actual delta in b25_last_starve).
// R2: lw_dead guard mirrors b25_require_meal (unreachable uniformity).
{ lw_dead == 1:
    ~ return 0
}
{ b25_gnallia_meals > 0:
    ~ b25_gnallia_meals = b25_gnallia_meals - 1
    ~ temp gn25f = lw_end + 2
    { gn25f > lw_end_max:
        ~ gn25f = lw_end_max
    }
    ~ lw_end = gn25f
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b25_last_starve = 3
- else:
    ~ b25_last_starve = lw_end
}
~ lw_end = lw_end - b25_last_starve
~ check_death()
~ return 0

// ---------- P2(B25): jar / Finglas dose helpers (use-anytime; P5 offer interface) ----------

=== function b25_drink_finglas() ===
// P2(B25): swallow the Potion of Finglas (sect209): restore 7 END
// capped; returns actual healed (0 if none held/dead).
{ lw_dead == 1:
    ~ return 0
}
{ b25_has_finglas_potion == 0:
    ~ return 0
}
~ b25_has_finglas_potion = 0
~ temp fg25 = lw_end
~ lw_end = lw_end + 7
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return lw_end - fg25

=== function b25_use_obhanthor() ===
// P2(B25): eat 1 Obhanthor dose WITH a Meal (fn9: possess a Meal OR one
// obtainable by Grand Huntmastery -- R1(B25) GH arm coded): doses-1,
// meals-1 only when a carried Meal is eaten, restore 5 END capped;
// returns actual healed (0 if unavailable).
{ lw_dead == 1:
    ~ return 0
}
{ b25_obhanthor_doses <= 0:
    ~ return 0
}
{ meals <= 0 and b25_has_gm(GrandHuntmastery) == 0: // R1(B25): GH-obtained Meal arm (fn9)
    ~ return 0
}
~ b25_obhanthor_doses = b25_obhanthor_doses - 1
{ meals > 0:
    ~ meals = meals - 1
}
~ temp ob25 = lw_end
~ lw_end = lw_end + 5
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return lw_end - ob25

=== function b25_use_venell() ===
// P2(B25): eat 1 Venell dose WITH a Meal (fn14: possess a Meal OR one
// obtainable by Grand Huntmastery -- R1(B25) GH arm coded): doses-1,
// meals-1 only when a carried Meal is eaten, restore 5 END capped;
// returns actual healed (0 if unavailable).
{ lw_dead == 1:
    ~ return 0
}
{ b25_venell_doses <= 0:
    ~ return 0
}
{ meals <= 0 and b25_has_gm(GrandHuntmastery) == 0: // R1(B25): GH-obtained Meal arm (fn14)
    ~ return 0
}
~ b25_venell_doses = b25_venell_doses - 1
{ meals > 0:
    ~ meals = meals - 1
}
~ temp vn25 = lw_end
~ lw_end = lw_end + 5
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return lw_end - vn25

=== function b25_use_satchwort() ===
// P2(B25): consume 1 Satchwort dose after combat wounds: doses-1,
// restore 3 END capped; returns actual healed (0 if unavailable).
{ lw_dead == 1:
    ~ return 0
}
{ b25_satchwort_doses <= 0:
    ~ return 0
}
~ b25_satchwort_doses = b25_satchwort_doses - 1
~ temp sw25 = lw_end
~ lw_end = lw_end + 3
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return lw_end - sw25

=== function b25_use_tortwich() ===
// P2(B25): consume 1 Tortwich dose after combat wounds: doses-1,
// restore 3 END capped; returns actual healed (0 if unavailable).
{ lw_dead == 1:
    ~ return 0
}
{ b25_tortwich_doses <= 0:
    ~ return 0
}
~ b25_tortwich_doses = b25_tortwich_doses - 1
~ temp tw25 = lw_end
~ lw_end = lw_end + 3
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return lw_end - tw25

// ---------- P3: Curing tick, capped 10 END/adventure (B22 discplnz) ----------

=== function b25_curing_tick(fought) ===
// P3(B25): Curing restores 1 END for every numbered section passed through
// with no further combat, max 10 END restored per adventure in this way
// (discplnz Curing entry; B19-B22 ruled-keep generic mechanism).
// Dead/fought/full guards; b25_curing_used increments only on an actual
// restore (a full-END section does not consume the 10-cap). Wired by
// enrich_p3 generic pass on every end_section_healing(0) knot (B25
// census x311; healing(1) combat knots x39 are disjoint).
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b25_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b25_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b25_curing_used = b25_curing_used + 1
~ return 1

// ---------- P2(B25): LIVE Gold Crown pouch (ruling B; no shops in B25) ----------
// Single pouch in GOLD CROWNS on the shared `gold` VAR (cap 50,
// equipmnt: Fifty is the maximum). B25 source has NO shops at all:
// the only pouch transactions are the +2 Gold Crown loot picks at
// sects101/330 (sect-coded at P2). Gains/spends clamp here and
// return the ACTUAL delta (cap/floor honest). Creation pouch
// (RNT+20, plus carried sum for veterans capped 50) is P3 wizard
// scope via b25_gain_gold.

=== function b25_gain_gold(n) ===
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

=== function b25_pay_gold(n) ===
// P2(B24): pay up to n Gold Crowns (floor 0); returns actual paid.
// (0 callers in B25: no shops/prices; interface parity, asserted enrich_p3.)
~ temp before = gold
~ gold = gold - n
{ gold < 0:
    ~ gold = 0
}
{ gold > 50:
    ~ gold = 50
}
~ return before - gold

=== function b25_lose_one_weapon() ===
// P2(B25): deterministic first-held hand Weapon by Armory precedence
// (own-choice inexpressible with LIST state); sets b25_lost_item.
// 0 callers in B25 (R1(B25) sweep; B24 sole-caller sect39 claim was
// clone residue): pool deliberately EXCLUDES Bow/Silver Bow and never
// takes the Kai Weapon (separate Special state).
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b25_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b25_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b25_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b25_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b25_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b25_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b25_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b25_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b25_lost_item = "Bone Sword"
    ~ return 1
}
~ b25_lost_item = ""
~ return 0

=== function b25_has_offerable_special() ===
// P2(B25): Special pool eligibility (B23 five Stone Dagger / Tehda Key /
// Riverboat Ticket / Sadanzo Scroll / Quiver -- all 0 B25 setters, inert terms;
// then the ten veteran-declarable Specials with live wizard Yes-setters,
// B23 R3 pool-completeness pattern; R1(B25): + Black Amulet / Wolf Brooch
// sect-taken Specials). No B25 sect caller (0 callers; retained inert for
// clone parity -- B25 has no deterministic Special-loss sect). Kai Weapon
// is counted in b25_special_count but never in these pools (the sect49
// asterisk lifecycle owns it; B24 pool parity).
{ b25_has_stone_dagger == 1:
    ~ return 1
}
{ b25_has_tehda_key == 1:
    ~ return 1
}
{ b25_has_ticket == 1:
    ~ return 1
}
{ b25_has_scroll == 1:
    ~ return 1
}
{ b25_has_quiver == 1:
    ~ return 1
}
{ b25_has_temujun_ring == 1:
    ~ return 1
}
{ b25_has_iron_skull == 1:
    ~ return 1
}
{ b25_has_siyen_crown == 1:
    ~ return 1
}
{ b25_has_kutyan_emerald == 1:
    ~ return 1
}
{ b25_has_silver_clasp == 1:
    ~ return 1
}
{ b25_has_emerald_medallion == 1:
    ~ return 1
}
{ b25_has_seota_dust == 1:
    ~ return 1
}
{ b25_has_talisman_defiance == 1:
    ~ return 1
}
{ b25_has_eye_lhaz == 1:
    ~ return 1
}
{ b25_has_crystal_prism == 1:
    ~ return 1
}
{ b25_has_black_amulet == 1: // R1(B25): pool completion (sect-taken Specials sects109/122)
    ~ return 1
}
{ b25_has_wolf_brooch == 1: // R1(B25): pool completion (forced Special sect60)
    ~ return 1
}
{ b25_has_dungeon_keys == 1:
    ~ return 1
}
{ b25_has_red_vial == 1:
    ~ return 1
}
{ b25_has_blue_vial == 1:
    ~ return 1
}
{ b25_has_yellow_vial == 1:
    ~ return 1
}
~ return 0

=== function b25_lose_one_special() ===
// P2(B25): deterministic first-held Special (own-choice inexpressible;
// B25 live terms first (Black Amulet, Wolf Brooch; Platinum Amulet is
// worn and never in the pool), then clone terms. Sets b25_lost_item;
// returns 1/0. No B25 sect caller at P2 (pool completeness). Kai Weapon
// excluded (asterisk lifecycle owns it; B24 pool parity).
{ b25_has_black_amulet == 1:
    ~ b25_has_black_amulet = 0
    ~ b25_lost_item = "Black Amulet"
    ~ return 1
}
{ b25_has_wolf_brooch == 1:
    ~ b25_has_wolf_brooch = 0
    ~ b25_lost_item = "Wolf Brooch"
    ~ return 1
}
{ b25_has_stone_dagger == 1:
    ~ b25_has_stone_dagger = 0
    ~ b25_lost_item = "Stone Dagger"
    ~ return 1
}
{ b25_has_tehda_key == 1:
    ~ b25_has_tehda_key = 0
    ~ b25_lost_item = "Tehda Key"
    ~ return 1
}
{ b25_has_ticket == 1:
    ~ b25_has_ticket = 0
    ~ b25_lost_item = "Riverboat Ticket"
    ~ return 1
}
{ b25_has_scroll == 1:
    ~ b25_has_scroll = 0
    ~ b25_lost_item = "Sadanzo Scroll"
    ~ return 1
}
{ b25_has_quiver == 1:
    ~ b25_has_quiver = 0
    ~ b25_arrows = 0
    ~ b25_lost_item = "Quiver"
    ~ return 1
}
{ b25_has_temujun_ring == 1:
    ~ b25_has_temujun_ring = 0
    ~ b25_lost_item = "Temujun's Ring"
    ~ return 1
}
{ b25_has_iron_skull == 1:
    ~ b25_has_iron_skull = 0
    ~ b25_lost_item = "Iron Skull"
    ~ return 1
}
{ b25_has_siyen_crown == 1:
    ~ b25_has_siyen_crown = 0
    ~ b25_lost_item = "Siyen Crown"
    ~ return 1
}
{ b25_has_kutyan_emerald == 1:
    ~ b25_has_kutyan_emerald = 0
    ~ b25_lost_item = "Kutyan Emerald"
    ~ return 1
}
{ b25_has_silver_clasp == 1:
    ~ b25_has_silver_clasp = 0
    ~ b25_lost_item = "Silver Clasp"
    ~ return 1
}
{ b25_has_emerald_medallion == 1:
    ~ b25_has_emerald_medallion = 0
    ~ b25_lost_item = "Emerald Medallion"
    ~ return 1
}
{ b25_has_seota_dust == 1:
    ~ b25_has_seota_dust = 0
    ~ b25_lost_item = "Pouch of Seota Dust"
    ~ return 1
}
{ b25_has_talisman_defiance == 1:
    ~ b25_has_talisman_defiance = 0
    ~ b25_lost_item = "Talisman of Defiance"
    ~ return 1
}
{ b25_has_eye_lhaz == 1:
    ~ b25_has_eye_lhaz = 0
    ~ b25_lost_item = "Eye of Lhaz"
    ~ return 1
}
{ b25_has_crystal_prism == 1:
    ~ b25_has_crystal_prism = 0
    ~ b25_lost_item = "Crystal Prism"
    ~ return 1
}
~ b25_lost_item = ""
{ b25_has_dungeon_keys == 1:
    ~ b25_has_dungeon_keys = 0
    ~ b25_lost_item = "Dungeon Keys"
    ~ return 1
}
{ b25_has_red_vial == 1:
    ~ b25_has_red_vial = 0
    ~ b25_lost_item = "Red Vial"
    ~ return 1
}
{ b25_has_blue_vial == 1:
    ~ b25_has_blue_vial = 0
    ~ b25_lost_item = "Blue Vial"
    ~ return 1
}
{ b25_has_yellow_vial == 1:
    ~ b25_has_yellow_vial = 0
    ~ b25_lost_item = "Yellow Vial"
    ~ return 1
}
~ return 0

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b25_lose_one_pack_item() ===
// P2(B25) deterministic order; sets b25_lost_item (caller prints it
// loud). B25 live items first (Iron/Copper Keys, Kraan Pipe, Dargorse
// Buds, Finglas, jars (whole jar lost), Gnallia is Meals-section and
// NOT in this pool), then clone terms, generic pack LIST, then Meals
// last-resort. Exact chart-position losses (sect103 first+last,
// sects141/292 2nd+3rd slots) are approximated from this deterministic
// order (hybrid toggle pack records no chart order; B16/B19 ruling).
{ b25_has_iron_key == 1:
    ~ b25_has_iron_key = 0
    ~ b25_lost_item = "Iron Key"
    ~ return 1
}
{ b25_has_copper_key == 1:
    ~ b25_has_copper_key = 0
    ~ b25_lost_item = "Copper Key"
    ~ return 1
}
{ b25_has_kraan_pipe == 1:
    ~ b25_has_kraan_pipe = 0
    ~ b25_lost_item = "Kraan Pipe"
    ~ return 1
}
{ b25_has_dargorse_buds == 1:
    ~ b25_has_dargorse_buds = 0
    ~ b25_lost_item = "Dargorse Buds"
    ~ return 1
}
{ b25_has_finglas_potion == 1:
    ~ b25_has_finglas_potion = 0
    ~ b25_lost_item = "Potion of Finglas"
    ~ return 1
}
{ b25_obhanthor_doses > 0:
    ~ b25_obhanthor_doses = 0
    ~ b25_lost_item = "Jar of Obhanthor"
    ~ return 1
}
{ b25_venell_doses > 0:
    ~ b25_venell_doses = 0
    ~ b25_lost_item = "Vial of Venell"
    ~ return 1
}
{ b25_satchwort_doses > 0:
    ~ b25_satchwort_doses = 0
    ~ b25_lost_item = "Jar of Satchwort"
    ~ return 1
}
{ b25_tortwich_doses > 0:
    ~ b25_tortwich_doses = 0
    ~ b25_lost_item = "Vial of Tortwich"
    ~ return 1
}
{ b25_has_tekaro_chalice == 1:
    ~ b25_has_tekaro_chalice = 0
    ~ b25_lost_item = "Tekaro Chalice"
    ~ return 1
}
{ b25_has_phosphor_bomb == 1:
    ~ b25_has_phosphor_bomb = 0
    ~ b25_lost_item = "Phosphor Bomb"
    ~ return 1
}
{ b25_has_graveweed == 1:
    ~ b25_has_graveweed = 0
    ~ b25_lost_item = "Graveweed Concentrate"
    ~ return 1
}
{ b25_has_mokradon == 1:
    ~ b25_has_mokradon = 0
    ~ b25_lost_item = "Potion of Mokradon"
    ~ return 1
}
{ b25_has_volzoc == 1:
    ~ b25_has_volzoc = 0
    ~ b25_lost_item = "Potion of Volzoc"
    ~ return 1
}
{ b25_has_ghilev == 1:
    ~ b25_has_ghilev = 0
    ~ b25_lost_item = "Ghilev"
    ~ return 1
}
{ b25_has_gallowbrush == 1:
    ~ b25_has_gallowbrush = 0
    ~ b25_lost_item = "Potion of Gallowbrush"
    ~ return 1
}
{ b25_has_shovel == 1:
    ~ b25_has_shovel = 0
    ~ b25_lost_item = "Small Shovel"
    ~ return 1
}
{ b25_has_pliers == 1:
    ~ b25_has_pliers = 0
    ~ b25_lost_item = "Pliers"
    ~ return 1
}
{ b25_has_pincers == 1:
    ~ b25_has_pincers = 0
    ~ b25_lost_item = "Pincers"
    ~ return 1
}
{ b25_has_spike == 1:
    ~ b25_has_spike = 0
    ~ b25_lost_item = "Spike"
    ~ return 1
}
{ b25_has_plane == 1:
    ~ b25_has_plane = 0
    ~ b25_lost_item = "Plane"
    ~ return 1
}
{ b25_has_saw == 1:
    ~ b25_has_saw = 0
    ~ b25_lost_item = "Saw"
    ~ return 1
}
{ b25_has_bowl == 1:
    ~ b25_has_bowl = 0
    ~ b25_lost_item = "Bowl"
    ~ return 1
}
{ b25_has_pitcher == 1:
    ~ b25_has_pitcher = 0
    ~ b25_lost_item = "Pitcher"
    ~ return 1
}
{ b25_has_jewelled_knife == 1:
    ~ b25_has_jewelled_knife = 0
    ~ b25_lost_item = "Jewelled Knife"
    ~ return 1
}
{ b25_has_silver_signet_ring == 1:
    ~ b25_has_silver_signet_ring = 0
    ~ b25_lost_item = "Silver Signet Ring"
    ~ return 1
}
{ b25_has_rice_wine == 1:
    ~ b25_has_rice_wine = 0
    ~ b25_lost_item = "Bottle of Rice Wine"
    ~ return 1
}
{ b25_has_ivory_comb == 1:
    ~ b25_has_ivory_comb = 0
    ~ b25_lost_item = "Ivory Comb"
    ~ return 1
}
{ b25_has_golden_horn == 1:
    ~ b25_has_golden_horn = 0
    ~ b25_lost_item = "Golden Hunting Horn"
    ~ return 1
}
{ b25_has_jewelled_tankard == 1:
    ~ b25_has_jewelled_tankard = 0
    ~ b25_lost_item = "Jewelled Tankard"
    ~ return 1
}
{ b25_has_seal == 1:
    ~ b25_has_seal = 0
    ~ b25_lost_item = "Sadanzo Seal"
    ~ return 1
}
{ b25_liera > 0:
    ~ b25_liera = b25_liera - 1
    ~ b25_lost_item = "Potion of Liera"
    ~ return 1
}
{ b25_has_nhang_doll == 1:
    ~ b25_has_nhang_doll = 0
    ~ b25_lost_item = "Nhang Doll"
    ~ return 1
}
{ b25_has_scava == 1:
    ~ b25_has_scava = 0
    ~ b25_lost_item = "Bottle of Scava"
    ~ return 1
}
{ b25_has_steel_flask == 1:
    ~ b25_has_steel_flask = 0
    ~ b25_lost_item = "Steel Flask"
    ~ return 1
}
{ b25_has_pewter_goblet == 1:
    ~ b25_has_pewter_goblet = 0
    ~ b25_lost_item = "Pewter Goblet"
    ~ return 1
}
{ b25_has_quill_pen == 1:
    ~ b25_has_quill_pen = 0
    ~ b25_lost_item = "Quill Pen"
    ~ return 1
}
{ b25_has_pot_of_ink == 1:
    ~ b25_has_pot_of_ink = 0
    ~ b25_lost_item = "Pot of Ink"
    ~ return 1
}
{ b25_has_whip == 1:
    ~ b25_has_whip = 0
    ~ b25_lost_item = "Whip"
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b25_lost_item = "Laumspur"
    ~ return 1
}
{ b25_has_rope == 1:
    ~ b25_has_rope = 0
    ~ b25_lost_item = "Rope"
    ~ return 1
}
{ b25_has_coil_rope == 1:
    ~ b25_has_coil_rope = 0
    ~ b25_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b25_has_stone_bowl == 1:
    ~ b25_has_stone_bowl = 0
    ~ b25_lost_item = "Stone Bowl"
    ~ return 1
}
{ b25_has_crystal_tiara == 1:
    ~ b25_has_crystal_tiara = 0
    ~ b25_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b25_has_small_sack == 1:
    ~ b25_has_small_sack = 0
    ~ b25_lost_item = "Small Sack"
    ~ return 1
}
{ b25_has_spyglass == 1:
    ~ b25_has_spyglass = 0
    ~ b25_lost_item = "Spyglass"
    ~ return 1
}
{ b25_has_sabito == 1:
    ~ b25_has_sabito = 0
    ~ b25_lost_item = "Sabito"
    ~ return 1
}
{ b25_has_talisman_of_ishir == 1:
    ~ b25_has_talisman_of_ishir = 0
    ~ b25_lost_item = "Talisman of Ishir"
    ~ return 1
}
{ b25_has_matho_potion == 1:
    ~ b25_has_matho_potion = 0
    ~ b25_lost_item = "Matho's Potion"
    ~ return 1
}
{ b25_has_oede == 1:
    ~ b25_has_oede = 0
    ~ b25_lost_item = "Oede herb"
    ~ return 1
}
{ b25_has_tinderbox == 1:
    ~ b25_has_tinderbox = 0
    ~ b25_lost_item = "Tinderbox"
    ~ return 1
}
{ b25_has_blanket == 1:
    ~ b25_has_blanket = 0
    ~ b25_lost_item = "Blanket"
    ~ return 1
}
{ b25_has_boar_whip == 1:
    ~ b25_has_boar_whip = 0
    ~ b25_lost_item = "Boar Whip"
    ~ return 1
}
{ b25_has_hammer == 1:
    ~ b25_has_hammer = 0
    ~ b25_lost_item = "Hammer"
    ~ return 1
}
{ b25_has_lantern == 1:
    ~ b25_has_lantern = 0
    ~ b25_lost_item = "Lantern"
    ~ return 1
}
{ b25_has_mirror == 1:
    ~ b25_has_mirror = 0
    ~ b25_lost_item = "Mirror"
    ~ return 1
}
{ b25_has_tobacco == 1:
    ~ b25_has_tobacco = 0
    ~ b25_lost_item = "Tobacco"
    ~ return 1
}
{ b25_has_military_pass == 1:
    ~ b25_has_military_pass = 0
    ~ b25_lost_item = "Military Pass"
    ~ return 1
}
{ b25_has_map_palmyrion == 1:
    ~ b25_has_map_palmyrion = 0
    ~ b25_lost_item = "Map of Palmyrion"
    ~ return 1
}
{ b25_has_flask_of_aquas == 1:
    ~ b25_has_flask_of_aquas = 0
    ~ b25_lost_item = "Flask of Aquas"
    ~ return 1
}
{ b25_has_naphtha_bomb == 1:
    ~ b25_has_naphtha_bomb = 0
    ~ b25_lost_item = "Naphtha Bomb"
    ~ return 1
}
{ b25_has_shamath_potion == 1:
    ~ b25_has_shamath_potion = 0
    ~ b25_lost_item = "Shamath's Potion"
    ~ return 1
}
{ b25_has_muntaag_honey == 1:
    ~ b25_has_muntaag_honey = 0
    ~ b25_lost_item = "Muntaag Honey"
    ~ return 1
}
{ b25_has_platinum_ingot == 1:
    ~ b25_has_platinum_ingot = 0
    ~ b25_lost_item = "Platinum Ingot"
    ~ return 1
}
{ b25_cowana > 0:
    ~ b25_cowana = b25_cowana - 1
    ~ b25_lost_item = "Cowana (1 dose)"
    ~ return 1
}
{ b25_has_hourglass == 1:
    ~ b25_has_hourglass = 0
    ~ b25_lost_item = "Hourglass"
    ~ return 1
}
{ b25_has_scented_oil == 1:
    ~ b25_has_scented_oil = 0
    ~ b25_lost_item = "Scented Oil"
    ~ return 1
}
{ b25_has_candles == 1:
    ~ b25_has_candles = 0
    ~ b25_lost_item = "3 Candles"
    ~ return 1
}
{ b25_has_slippers == 1:
    ~ b25_has_slippers = 0
    ~ b25_lost_item = "Slippers"
    ~ return 1
}
{ b25_has_copper_cup == 1:
    ~ b25_has_copper_cup = 0
    ~ b25_lost_item = "Copper Cup"
    ~ return 1
}
{ b25_has_lyre == 1:
    ~ b25_has_lyre = 0
    ~ b25_lost_item = "Lyre"
    ~ return 1
}
{ b25_has_chalk_ball == 1:
    ~ b25_has_chalk_ball = 0
    ~ b25_lost_item = "Ball of Chalk"
    ~ return 1
}
{ b25_has_flute == 1:
    ~ b25_has_flute = 0
    ~ b25_lost_item = "Flute"
    ~ return 1
}
{ b25_has_lute == 1:
    ~ b25_has_lute = 0
    ~ b25_lost_item = "Lute"
    ~ return 1
}
{ b25_has_mustow == 1:
    ~ b25_has_mustow = 0
    ~ b25_lost_item = "Potion of Mustow"
    ~ return 1
}
{ b25_has_sebaris == 1:
    ~ b25_has_sebaris = 0
    ~ b25_lost_item = "Potion of Sebaris"
    ~ return 1
}
{ b25_has_alether == 1:
    ~ b25_has_alether = 0
    ~ b25_lost_item = "Potion of Alether"
    ~ return 1
}
{ b25_has_kai_clothes == 1:
    ~ b25_has_kai_clothes = 0
    ~ b25_lost_item = "Kai Clothes"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b25_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b25_lost_item = "Meal"
    ~ return 1
}
~ b25_lost_item = ""
~ return 0

=== function b25_lose_last_pack_item() ===
// P2(B25): deterministic last-held Backpack item (reverse of the
// b25_lose_one_pack_item B25-live order, then generic pack LIST, then
// Meals). Reader: sect103 (erase first and last Backpack items).
// Sets b25_lost_item; returns 1/0.
{ b25_tortwich_doses > 0:
    ~ b25_tortwich_doses = 0
    ~ b25_lost_item = "Vial of Tortwich"
    ~ return 1
}
{ b25_satchwort_doses > 0:
    ~ b25_satchwort_doses = 0
    ~ b25_lost_item = "Jar of Satchwort"
    ~ return 1
}
{ b25_venell_doses > 0:
    ~ b25_venell_doses = 0
    ~ b25_lost_item = "Vial of Venell"
    ~ return 1
}
{ b25_obhanthor_doses > 0:
    ~ b25_obhanthor_doses = 0
    ~ b25_lost_item = "Jar of Obhanthor"
    ~ return 1
}
{ b25_has_finglas_potion == 1:
    ~ b25_has_finglas_potion = 0
    ~ b25_lost_item = "Potion of Finglas"
    ~ return 1
}
{ b25_has_dargorse_buds == 1:
    ~ b25_has_dargorse_buds = 0
    ~ b25_lost_item = "Dargorse Buds"
    ~ return 1
}
{ b25_has_kraan_pipe == 1:
    ~ b25_has_kraan_pipe = 0
    ~ b25_lost_item = "Kraan Pipe"
    ~ return 1
}
{ b25_has_copper_key == 1:
    ~ b25_has_copper_key = 0
    ~ b25_lost_item = "Copper Key"
    ~ return 1
}
{ b25_has_iron_key == 1:
    ~ b25_has_iron_key = 0
    ~ b25_lost_item = "Iron Key"
    ~ return 1
}
{ b25_has_spike == 1: // R1(B25): pool completion (live toggles incl veteran-declared Spike)
    ~ b25_has_spike = 0
    ~ b25_lost_item = "Spike"
    ~ return 1
}
{ b25_has_pewter_goblet == 1:
    ~ b25_has_pewter_goblet = 0
    ~ b25_lost_item = "Pewter Goblet"
    ~ return 1
}
{ b25_has_tinderbox == 1:
    ~ b25_has_tinderbox = 0
    ~ b25_lost_item = "Tinderbox"
    ~ return 1
}
{ b25_has_flute == 1:
    ~ b25_has_flute = 0
    ~ b25_lost_item = "Flute"
    ~ return 1
}
{ b25_has_rope == 1:
    ~ b25_has_rope = 0
    ~ b25_lost_item = "Rope"
    ~ return 1
}
{ laumspur > 0: // R2(B25): explicit branch before generic remove (toolkit Herbs take prints the named Laumspur loss, state unchanged)
    ~ laumspur = 0
    { pack ? Herbs:
        ~ pack -= Herbs
    }
    ~ b25_lost_item = "Laumspur"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b25_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b25_lost_item = "Meal"
    ~ return 1
}
~ b25_lost_item = ""
~ return 0

=== b25_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b25_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b25_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b25_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

// ---------- P2: Special Items held count (display-only, cap 12 unenforced) ----------

=== function b25_special_count() ===
// P2(B25): Special Items held count (toolkit special LIST + per-book
// Special toggles). The toolkit Map token is excluded (a Map is not a
// Special Item). Cap exception: Platinum Amulet (sect1) sets its toggle
// regardless of this count and is excluded above.
~ temp sc20 = LIST_COUNT(special)
{ special ? Map:
    ~ sc20 = sc20 - 1
}
{ b25_has_quiver == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_onyx_key == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_green_gem == 1:
    ~ sc20 = sc20 + 1
}
// P2(B25): Platinum Amulet is cap-exempt (sect1 parenthetical: no
// discard-in-favour at maximum) -- deliberately NOT counted here.
{ b25_has_black_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_wolf_brooch == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_power_spike == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_korlinium == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_vashna == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_helshezag == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_silver_bracers == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_jewelled_mace == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_kagonite == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_sun_crystal == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_silver_seal == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_helmet == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_breastplate == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_tome_of_darkness == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_kunae_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_nzapok_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_scarab_wingless_dragon == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_blue_diamond == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_skarn_ska == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_moonstone == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_temujun_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_iron_skull == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_siyen_crown == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_kutyan_emerald == 1:
    ~ sc20 = sc20 + 1
}
// P2(B24): vintage declarable Specials (Iron Key deliberately NOT counted: cap-exception record in clone books; 0 B25 setters)
{ b25_has_silver_clasp == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_leonghi_scroll == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_emerald_medallion == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_seota_dust == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_talisman_defiance == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_eye_lhaz == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_crystal_prism == 1:
    ~ sc20 = sc20 + 1
}
// P2(B24): Stone Dagger term counts-if-held (0 B25 setters); Tehda Key /
// Ticket / Scroll terms inert parity (0 B25 setters, not counted here).
{ b25_has_stone_dagger == 1:
    ~ sc20 = sc20 + 1
}
{ b25_kai_weapon != "":
    ~ sc20 = sc20 + 1
}
{ b25_has_dungeon_keys == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_red_vial == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_blue_vial == 1:
    ~ sc20 = sc20 + 1
}
{ b25_has_yellow_vial == 1:
    ~ sc20 = sc20 + 1
}
// Clone inert-parity terms (0 B25 setters; Wristband/Battle-map flags
// are deliberately NOT counted here).
~ return sc20

=== function b25_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b25_psi_immune = 0
~ b25_kai_immune = 0
~ b25_ray_only = 0
~ b25_allbutkai_immune = 0
~ b25_alether_active = 0 // P5(B23): Alether one-combat duration ends at combat exit
~ b25_kai_named_delta = 0 // P5(B23): named Kai trigger delta ends at combat exit
~ b25_combat_cs_mod = 0 // P5(B23): flat CS mod ends at combat exit
~ b25_survive_rounds = 0 // P5(B24): single-round stop ends at combat exit
~ b25_cs_mod_value = 0 // P5(B24): timed mod ends at combat exit (inert parity)
~ b25_cs_mod_from_round = 0 // P5(B24): timed mod ends at combat exit (inert parity)
~ b25_cs_mod_to_round = 0 // P5(B24): timed mod ends at combat exit (inert parity)
// R1(B24): last-loss record NOT cleared here -- the B24 sect80 caller reads
// b25_last_lloss/b25_last_eloss after combat() returns (clearing here
// made both exits 0==0, tie-only; B25 keeps the record inert, no reader).
// Reset at every clone entry instead
// (b25_win_rounds pattern).
~ b25_kai_ray_used = 0
~ b25_force_unarmed = 0
~ b25_unarmed_rounds = 0
~ b25_kai_surge = 0
~ b25_kai_bonus = 8
~ b25_psychic_double = 0
~ b25_guardian_double = 0
~ b25_kai_half = 0
~ b25_flat_lloss = 0
~ b25_ignore_rounds = 0
~ b25_eloss_half = 0
~ b25_ignore_eloss_rounds = 0
~ b25_lloss_reduce = 0 // P5(B25): combat-exit/creation reset
~ b25_lloss_double_rounds = 0 // P5(B25): combat-exit/creation reset
~ b25_somm_barred = 0
~ b25_twohand_gate = 0
~ b25_undead_double = 0
~ b25_spike_dagger = 0
~ b25_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b25_kai_cost = 1
~ return 1


// ---------- P5 combat (B25, re-derived; see decisions.log p5-*) ----------
// Combat clones below carry the B25 P5 specials: psychic immunity
// F1 sect84 + F3 sects140/172/183/187/222 (immune_mb arg / kai_immune
// setters; F2 inert, 0 sects), zombie survive-3 + Platinum flat -5
// (survive_rounds + lloss_reduce setters), sect265 R1 enemy-ignore +
// own-loss double (ignore_eloss_rounds + lloss_double_rounds
// setters), sect312 blindness -15 + zombie Kai-screen-absent -3
// (combat_cs_mod setters), evade-after-N x7 (call args), sect237
// win-rounds routing (b25_win_rounds), named Kai Weapon deltas
// (ruling C, asterisk-gated). Clone readers with 0 B25 setters stay
// labelled inert parity (Alether offer, timed cs_mod gate,
// psychic_double, eloss_half, player-ignore, force_unarmed, Seota/
// Cowana use, last-loss records with 0 B25 readers).
// ---------- combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b25_win_rounds = 0
    ~ b25_last_lloss = 0 // R1(B24): dead-entry reset (latent uniformity; sect80 dead-guard makes stale lasts unreadable, reset anyway)
    ~ b25_last_eloss = 0 // R1(B24): dead-entry reset
    ~ b25_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b25_win_rounds = 0
~ b25_kai_ray_used = 0
~ b25_last_lloss = 0 // R2(B25): reset at clone entry (record-only in B25; B24 sect80 reader dropped)
~ b25_last_eloss = 0 // R1(B24): reset at clone entry
{ b25_has_gm(KaiSurge) == 1:
    ~ b25_kai_surge = 1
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
{ b25_unarmed_rounds > 0:
    { round <= b25_unarmed_rounds:
        ~ b25_force_unarmed = 1
    - else:
        ~ b25_force_unarmed = 0
    }
}
// P5(B24): timed sect-side CS mod gate retained inert parity (0 B24/B25
// sect setters: no Karvas/timed mods in either; whole-fight mods set
// b25_combat_cs_mod directly sect-side). Inactive unless from_round > 0.
{ b25_cs_mod_from_round > 0:
    ~ b25_combat_cs_mod = 0
    { round >= b25_cs_mod_from_round:
        { b25_cs_mod_to_round == 0:
            ~ b25_combat_cs_mod = b25_cs_mod_value
        }
        { b25_cs_mod_to_round > 0 and round <= b25_cs_mod_to_round:
            ~ b25_combat_cs_mod = b25_cs_mod_value
        }
    }
}
~ cs_now = b25_effective_cs(immune_mb)
~ ratio = b25_effective_cs(immune_mb) - ecs
~ kai_now = b25_kai_active(immune_mb)
~ psi_now = b25_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b25_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b25_flat_lloss
}
{ b25_lloss_reduce > 0 and lloss < 999 and lloss > 0: // R1(B25): Platinum Amulet total-damage shield pool (zombie sects; pool decremented by amount absorbed)
    { lloss > b25_lloss_reduce:
        ~ lloss = lloss - b25_lloss_reduce
        ~ b25_lloss_reduce = 0
    - else:
        ~ b25_lloss_reduce = b25_lloss_reduce - lloss
        ~ lloss = 0
    }
}
{ b25_ignore_rounds > 0 and round <= b25_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b25_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b25_has_dessi == 1 and b25_undead_foe == 1 and b25_undead_double == 0 and double_eloss == 0 and b25_force_unarmed == 0 and b25_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B24 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
    ~ eloss = eloss * 2
}
{ b25_eloss_half == 1 and eloss < 999 and eloss > 0: // P5(B24): sect53 Farmer's Son halved enemy losses (B25: 0 setters, inert parity)
    ~ eloss = eloss / 2
}
{ b25_ignore_eloss_rounds > 0 and round <= b25_ignore_eloss_rounds: // P5(B24): Guard Dog suddenness, enemy losses ignored rounds 1-2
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
    ~ kai_loss = b25_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b25_lloss_double_rounds > 0 and round <= b25_lloss_double_rounds and lloss < 999 and lw_dead == 0: // R2(B25): sect265 literal -- double ANY END lost in round 1 (CRT loss + Kai/Psi surge costs, per the round-loss record semantics below; extra copy deducted post-surge, vars doubled so the record matches)
    ~ lw_end = lw_end - lloss - kai_loss - psi_loss
    ~ lloss = lloss * 2
    ~ kai_loss = kai_loss * 2
    ~ psi_loss = psi_loss * 2
    ~ check_death()
}
// R2(B24): record round losses AFTER the surge deductions above --
// sect80 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b25_last_lloss = lloss + kai_loss + psi_loss
~ b25_last_eloss = eloss
{ b25_has_gm(Deliverance) == 1 and b25_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b25_deliverance_used = 1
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
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "win"
    -> b25_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B24): single-round stop (sect-side b25_survive_rounds = 1; sect80
// horse-charge form, 0 B25 sects; B25 live form is survive_rounds = 3
// zombie clones below/above). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b25_survive_rounds > 0 and round >= b25_survive_rounds and lw_dead == 0:
    { b25_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b25_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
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
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b25_is_sun_prince() == 1 and b25_has_gm(KaiSurge) == 1 and b25_kai_ray_used == 0 and lw_end > 10 and b25_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b25_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b25_win_rounds = round
        ~ b25_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b25_win_rounds = round
        ~ b25_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


=== function drink_b25_laumspur() ===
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

=== b25_offer_laumspur ===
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
// P5(B25) census (asserted enrich_p5): Cowana 0 B25 mentions/setters
// (inert parity kept) and Seota Dust wizard-declaration only (kept).
// B25 jar/Finglas choices below are LIVE via the P2 helpers: source
// item sentences place their use post-combat or at any time (sects79/
// 130/163/234 item texts + footnotes fn9/fn11/fn12/fn14; Finglas
// sect209 "when swallowed... restore 7"), and the B21 Cowana / B22
// Seota tunnel precedent surfaces such after-combat heals here.
// Obhanthor/Venell choices additionally require a carried Meal (the
// printed with-a-Meal condition, helper-enforced).
// P2(B24): confiscation flags are inert parity (0 B25 setters -- B24
// has no asterisk confiscation); while either flag were set, all gear
// incl. Special Items would be held. Every consumable offer
// (Laumspur/Cowana/Seota/Alether) is blocked at entry, loop-top AND
// choice (B22 R1/R2 lesson: guards mirror at all three levels).
{ lw_dead == 1:
    ->->
}
{ b25_gear_confiscated == 1:
    ->->
}
{ b25_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b25_cowana <= 0 and b25_has_seota_dust == 0 and b25_obhanthor_doses <= 0 and b25_venell_doses <= 0 and b25_satchwort_doses <= 0 and b25_tortwich_doses <= 0 and b25_has_finglas_potion == 0: // P5(B25): jar/Finglas doses also keep the tunnel live
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b25_gear_confiscated == 1:
    ->->
}
{ b25_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b25_cowana <= 0 and b25_has_seota_dust == 0 and b25_obhanthor_doses <= 0 and b25_venell_doses <= 0 and b25_satchwort_doses <= 0 and b25_tortwich_doses <= 0 and b25_has_finglas_potion == 0: // P5(B25): jar/Finglas doses also keep the tunnel live
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur} doses, Seota Dust {b25_has_seota_dust} pouch, Obhanthor {b25_obhanthor_doses}, Venell {b25_venell_doses}, Satchwort {b25_satchwort_doses}, Tortwich {b25_tortwich_doses}, Finglas {b25_has_finglas_potion}.**
+ { laumspur > 0 and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before18 = lw_end
    ~ drink_b25_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before18} END). (END: {lw_end})**
    -> loop
+ { b25_cowana > 0 and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Swallow Cowana dose.] **Swallow Cowana dose.** ->
    ~ temp cb_before21 = lw_end
    ~ b25_cowana = b25_cowana - 1
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Swallowed Cowana (+{lw_end - cb_before21} END). (END: {lw_end})**
    -> loop
+ { b25_has_seota_dust == 1 and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Use Pouch of Seota Dust.] **Use Pouch of Seota Dust.** ->
    ~ temp sd_before22 = lw_end
    ~ b25_has_seota_dust = 0
    ~ lw_end = lw_end + 10
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Used Seota Dust (+{lw_end - sd_before22} END). (END: {lw_end})**
    -> loop
+ { b25_has_finglas_potion == 1 and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Swallow the Potion of Finglas.] **Swallow the Potion of Finglas.** ->
    ~ temp fg_before25 = lw_end
    ~ b25_drink_finglas()
    {""}**Swallowed Finglas (+{lw_end - fg_before25} END). (END: {lw_end})**
    -> loop
+ { b25_obhanthor_doses > 0 and (meals > 0 or b25_has_gm(GrandHuntmastery) == 1) and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Eat a dose of Obhanthor with a Meal.] **Eat a dose of Obhanthor with a Meal.** -> // R1(B25): GH-obtained Meal arm (fn9)
    ~ temp ob_before25 = lw_end
    ~ b25_use_obhanthor()
    {""}**Ate Obhanthor with a Meal (+{lw_end - ob_before25} END). (END: {lw_end})**
    -> loop
+ { b25_venell_doses > 0 and (meals > 0 or b25_has_gm(GrandHuntmastery) == 1) and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Swallow a dose of Venell with a Meal.] **Swallow a dose of Venell with a Meal.** -> // R1(B25): GH-obtained Meal arm (fn14)
    ~ temp vn_before25 = lw_end
    ~ b25_use_venell()
    {""}**Swallowed Venell with a Meal (+{lw_end - vn_before25} END). (END: {lw_end})**
    -> loop
+ { b25_satchwort_doses > 0 and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Consume a dose of Satchwort.] **Consume a dose of Satchwort.** ->
    ~ temp sw_before25 = lw_end
    ~ b25_use_satchwort()
    {""}**Consumed Satchwort (+{lw_end - sw_before25} END). (END: {lw_end})**
    -> loop
+ { b25_tortwich_doses > 0 and b25_gear_confiscated == 0 and b25_all_confiscated == 0 } [Consume a dose of Tortwich.] **Consume a dose of Tortwich.** ->
    ~ temp tw_before25 = lw_end
    ~ b25_use_tortwich()
    {""}**Consumed Tortwich (+{lw_end - tw_before25} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

=== b25_offer_alether ===
// P5(B24): pre-combat Alether drink offer retained inert parity (0 B24
// source mentions/setters -- B25 has no Alether either (0 B25 mentions/
// setters); the live B23 sect166-shop
// form is clone residue only, asserted enrich_p5); erased on drink if ever
// set; active cleared at every combat exit via b25_clear_combat_flags.
// Single-shot knot (no loop): the confiscation guard at entry (inert
// parity, 0 B25 setters) covers the whole offer.
{ lw_dead == 1:
    ->->
}
{ b25_gear_confiscated == 1:
    ->->
}
{ b25_all_confiscated == 1:
    ->->
}
{ b25_has_alether == 0:
    ->->
}
{ b25_alether_active == 1:
    ->->
}
+ [Drink Alether.] **Drink Alether.** ->
    ~ b25_has_alether = 0
    ~ b25_alether_active = 1
    {""}**Drank Alether (+2 CS this combat).**
    ->->
+ [Keep Alether.] **Keep Alether.** ->
    ->->

// P5(B24): combat_temp clone retained inert parity with 0 B24/B25 callers
// (asserted enrich_p5): temp/conditional mods are sect-side VAR setters
// (whole-combat via b25_combat_cs_mod, named Kai triggers via
// b25_kai_named_delta), so the first-N-rounds eff_delta form has no B24/B25
// sect to serve.

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b25_win_rounds = 0
    ~ b25_last_lloss = 0 // R1(B24): dead-entry reset (latent uniformity; sect80 dead-guard makes stale lasts unreadable, reset anyway)
    ~ b25_last_eloss = 0 // R1(B24): dead-entry reset
    ~ b25_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b25_win_rounds = 0
~ b25_kai_ray_used = 0
~ b25_last_lloss = 0 // R2(B25): reset at clone entry (record-only in B25; B24 sect80 reader dropped)
~ b25_last_eloss = 0 // R1(B24): reset at clone entry
{ b25_has_gm(KaiSurge) == 1:
    ~ b25_kai_surge = 1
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
{ b25_unarmed_rounds > 0:
    { round <= b25_unarmed_rounds:
        ~ b25_force_unarmed = 1
    - else:
        ~ b25_force_unarmed = 0
    }
}
// P5(B24): timed sect-side CS mod gate retained inert parity (0 B24
// sect setters: no Karvas/timed mods in B24; whole-fight mods set
// b25_combat_cs_mod directly sect-side). Inactive unless from_round > 0.
{ b25_cs_mod_from_round > 0:
    ~ b25_combat_cs_mod = 0
    { round >= b25_cs_mod_from_round:
        { b25_cs_mod_to_round == 0:
            ~ b25_combat_cs_mod = b25_cs_mod_value
        }
        { b25_cs_mod_to_round > 0 and round <= b25_cs_mod_to_round:
            ~ b25_combat_cs_mod = b25_cs_mod_value
        }
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b25_effective_cs(immune_mb) + eff_delta
~ ratio = b25_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b25_kai_active(immune_mb)
~ psi_now = b25_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b25_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b25_flat_lloss
}
{ b25_lloss_reduce > 0 and lloss < 999 and lloss > 0: // R1(B25): Platinum Amulet total-damage shield pool (zombie sects; pool decremented by amount absorbed)
    { lloss > b25_lloss_reduce:
        ~ lloss = lloss - b25_lloss_reduce
        ~ b25_lloss_reduce = 0
    - else:
        ~ b25_lloss_reduce = b25_lloss_reduce - lloss
        ~ lloss = 0
    }
}
{ b25_ignore_rounds > 0 and round <= b25_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b25_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b25_has_dessi == 1 and b25_undead_foe == 1 and b25_undead_double == 0 and double_eloss == 0 and b25_force_unarmed == 0 and b25_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B24 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
    ~ eloss = eloss * 2
}
{ b25_eloss_half == 1 and eloss < 999 and eloss > 0: // P5(B24): sect53 Farmer's Son halved enemy losses (B25: 0 setters, inert parity)
    ~ eloss = eloss / 2
}
{ b25_ignore_eloss_rounds > 0 and round <= b25_ignore_eloss_rounds: // P5(B24): Guard Dog suddenness, enemy losses ignored rounds 1-2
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
    ~ kai_loss = b25_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b25_lloss_double_rounds > 0 and round <= b25_lloss_double_rounds and lloss < 999 and lw_dead == 0: // R2(B25): sect265 literal -- double ANY END lost in round 1 (CRT loss + Kai/Psi surge costs, per the round-loss record semantics below; extra copy deducted post-surge, vars doubled so the record matches)
    ~ lw_end = lw_end - lloss - kai_loss - psi_loss
    ~ lloss = lloss * 2
    ~ kai_loss = kai_loss * 2
    ~ psi_loss = psi_loss * 2
    ~ check_death()
}
// R2(B24): record round losses AFTER the surge deductions above --
// sect80 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b25_last_lloss = lloss + kai_loss + psi_loss
~ b25_last_eloss = eloss
{ b25_has_gm(Deliverance) == 1 and b25_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b25_deliverance_used = 1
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
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "win"
    -> b25_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B24): single-round stop (sect-side b25_survive_rounds = 1; sect80
// horse-charge form, 0 B25 sects; B25 live form is survive_rounds = 3
// zombie clones below/above). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b25_survive_rounds > 0 and round >= b25_survive_rounds and lw_dead == 0:
    { b25_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b25_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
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
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b25_is_sun_prince() == 1 and b25_has_gm(KaiSurge) == 1 and b25_kai_ray_used == 0 and lw_end > 10 and b25_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b25_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b25_win_rounds = round
        ~ b25_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b25_win_rounds = round
        ~ b25_clear_combat_flags()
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
    ~ b25_win_rounds = 0
    ~ b25_last_lloss = 0 // R1(B24): dead-entry reset (latent uniformity; sect80 dead-guard makes stale lasts unreadable, reset anyway)
    ~ b25_last_eloss = 0 // R1(B24): dead-entry reset
    ~ b25_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b25_win_rounds = 0
~ b25_kai_ray_used = 0
~ b25_last_lloss = 0 // R2(B25): reset at clone entry (record-only in B25; B24 sect80 reader dropped)
~ b25_last_eloss = 0 // R1(B24): reset at clone entry
{ b25_has_gm(KaiSurge) == 1:
    ~ b25_kai_surge = 1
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
{ b25_unarmed_rounds > 0:
    { round <= b25_unarmed_rounds:
        ~ b25_force_unarmed = 1
    - else:
        ~ b25_force_unarmed = 0
    }
}
// P5(B24): timed sect-side CS mod gate retained inert parity (0 B24
// sect setters: no Karvas/timed mods in B24; whole-fight mods set
// b25_combat_cs_mod directly sect-side). Inactive unless from_round > 0.
{ b25_cs_mod_from_round > 0:
    ~ b25_combat_cs_mod = 0
    { round >= b25_cs_mod_from_round:
        { b25_cs_mod_to_round == 0:
            ~ b25_combat_cs_mod = b25_cs_mod_value
        }
        { b25_cs_mod_to_round > 0 and round <= b25_cs_mod_to_round:
            ~ b25_combat_cs_mod = b25_cs_mod_value
        }
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b25_effective_cs(immune_mb) + eff_delta
~ ratio = b25_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b25_kai_active(immune_mb)
~ psi_now = b25_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b25_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b25_flat_lloss
}
{ b25_lloss_reduce > 0 and lloss < 999 and lloss > 0: // R1(B25): Platinum Amulet total-damage shield pool (zombie sects; pool decremented by amount absorbed)
    { lloss > b25_lloss_reduce:
        ~ lloss = lloss - b25_lloss_reduce
        ~ b25_lloss_reduce = 0
    - else:
        ~ b25_lloss_reduce = b25_lloss_reduce - lloss
        ~ lloss = 0
    }
}
{ b25_ignore_rounds > 0 and round <= b25_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b25_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b25_has_dessi == 1 and b25_undead_foe == 1 and b25_undead_double == 0 and double_eloss == 0 and b25_force_unarmed == 0 and b25_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B24 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
    ~ eloss = eloss * 2
}
{ b25_eloss_half == 1 and eloss < 999 and eloss > 0: // P5(B24): sect53 Farmer's Son halved enemy losses (B25: 0 setters, inert parity)
    ~ eloss = eloss / 2
}
{ b25_ignore_eloss_rounds > 0 and round <= b25_ignore_eloss_rounds: // P5(B24): Guard Dog suddenness, enemy losses ignored rounds 1-2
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
    ~ kai_loss = b25_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b25_lloss_double_rounds > 0 and round <= b25_lloss_double_rounds and lloss < 999 and lw_dead == 0: // R2(B25): sect265 literal -- double ANY END lost in round 1 (CRT loss + Kai/Psi surge costs, per the round-loss record semantics below; extra copy deducted post-surge, vars doubled so the record matches)
    ~ lw_end = lw_end - lloss - kai_loss - psi_loss
    ~ lloss = lloss * 2
    ~ kai_loss = kai_loss * 2
    ~ psi_loss = psi_loss * 2
    ~ check_death()
}
// R2(B24): record round losses AFTER the surge deductions above --
// sect80 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b25_last_lloss = lloss + kai_loss + psi_loss
~ b25_last_eloss = eloss
{ b25_has_gm(Deliverance) == 1 and b25_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b25_deliverance_used = 1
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
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B24): single-round stop (sect-side b25_survive_rounds = 1; sect80
// horse-charge form, 0 B25 sects; B25 live form is survive_rounds = 3
// zombie clones below/above). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b25_survive_rounds > 0 and round >= b25_survive_rounds and lw_dead == 0:
    { b25_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b25_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "survived"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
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
    ~ b25_win_rounds = round
    ~ b25_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b25_is_sun_prince() == 1 and b25_has_gm(KaiSurge) == 1 and b25_kai_ray_used == 0 and lw_end > 10 and b25_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b25_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b25_win_rounds = round
        ~ b25_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b25_win_rounds = round
        ~ b25_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    { foe_end <= threshold and lw_dead == 0:
        {""}**{name} falters at {foe_end} END. You break off the fight.**
        ~ b25_win_rounds = round
        ~ b25_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P3: character creation (B25 5-path wizard; source-derived) ----------
// Source (frontmatter XHTML Dec 11, numbers/names only): gamerulz.htm
// (CS RNT+25, END RNT+30; completers of Books 21-24 carry current
// CS/END + Special Items/Kai Weapon/Weapons/Backpack Items, and per
// completed adventure +1 GM Discipline / +1 CS / +2 END per gamerulz
// footnote 1 -- so 4 completions = +4 disciplines / +4 CS / +8 END
// over the New base, folded into the steppers below; print caps the
// veteran count at 4 because only Books 21-24 precede Book 25),
// discplnz.htm (Senior = 5 disciplines; Grand Weaponmastery Senior =
// proficiency with ONE weapon plus one additional distinct weapon
// per completed adventure while held, Bow RNT +5 when mastered;
// Curing +1/non-combat section capped 10/adventure), equipmnt.htm
// (pouch RNT+20 Gold Crowns, veteran adds the sum capped 50; New kit
// select 5 of Axe/Sword/Quiver-6/Flute/Dagger/Bow/2 Meals/Rope/
// Laumspur-1/Broadsword, only two Weapons; Kai Weapon choose 1-of-10
// or RNT-generate, veterans already possess one), kainame.htm
// (Tables A/B generate-or-create), levels.htm (Senior5/Superior6/
// Sentinel7/Defender8/Guardian9/Sun Knight10/Sun Lord11/Sun Thane12/
// Grand Thane13/Grand Crown14/Sun Prince15), imprvdsc.htm (Superior
// tier AnimalMastery/Assimilance/Astrology/Herbmastery/
// Elementalism/Bardsmanship; Sentinel tier GrandWeaponmastery/
// GrandPathsmanship/Astrology/Herbmastery/Elementalism/
// Bardsmanship; Defender tier Deliverance/Telegnosis/Astrology/
// Herbmastery/Elementalism/Bardsmanship; Guardian tier Assimilance/
// Herbmastery/Elementalism/GrandHuntmastery/KaiSurge/KaiScreen/
// MagiMagic -- flags only per ruling D, cumulative by attainment in
// b25_sync_new_discs).
// Veteran paths are manual reconstruction (no cross-book save import
// in this engine): completions stage offers the completion COUNT
// (1/2/3/4 sequential Books 21-24, so only the 4-completion path
// completed Book 24 and sets b25_visited_duadon = 1 for the sects
// 49/67/132/294/325 Duadon gates; 1-3 completions set it 0), and sets
// b25_wiz_completions = count, disc quota 5+completions, GWM
// distinct-weapon quota 1+completions, CS stepper bounds
// 25+c..34+c, END stepper bounds 30+2c..39+2c, b25_rank_level
// 5+completions (6 Superior / 7 Sentinel / 8 Defender / 9 Guardian).
// NO kit repick for veterans. Moonstone is NOT granted here (0 B25
// sects; carry-in excluded per B22/B23 precedent).
// Pouch (ruling B): single Belt Pouch in GOLD CROWNS cap 50. New
// pouch = RNT+20 via b25_gain_gold. Veteran carried Gold stepped
// 0-50 plus one fresh RNT+20 roll, capped 50 with capped-actual
// print (fresh roll remembered across Back loops, never re-rolled).
// Pack cap: pack_cap=10 in new_character + b25_wiz_reset before any
// offer on either path.

VAR b25_undo1 = ()
VAR b25_undo2 = ()
VAR b25_undo3 = ()
VAR b25_undo4 = ()
VAR b25_undo5 = ()
VAR b25_undo6 = ()
VAR b25_undo7 = ()
VAR b25_undo8 = () // P3(B25): GM undo stack slot 8 (live at Defender quota 8)
VAR b25_undo9 = () // P3(B25): GM undo stack slot 9 (live at Guardian quota 9)
VAR b25_undo10 = () // P3(B22): GM undo stack slot 10 (inert parity above B25 quotas 5-9)
VAR b25_undo11 = () // P3(B22): GM undo stack slot 11 (inert parity above B25 quotas 5-9)
VAR b25_gwm_undo1 = ()
VAR b25_gwm_undo2 = ()
VAR b25_gwm_undo3 = ()
VAR b25_gwm_undo4 = ()
VAR b25_gwm_undo5 = () // P3(B25): GWM undo stack slot 5 (live at Guardian quota 5)
VAR b25_gwm_undo6 = () // P3(B22): GWM undo stack slot 6 (inert parity above B25 GWM quotas 1-5)
VAR b25_gwm_undo7 = () // P3(B22): GWM undo stack slot 7 (inert parity above B25 GWM quotas 1-5)
VAR b25_gwm_undo8 = () // P3(B22): GWM undo stack slot 8 (inert parity above B25 GWM quotas 1-5)
VAR b25_gwm_undo9 = () // P3(B22): GWM undo stack slot 9 (inert parity above B25 GWM quotas 1-5)
VAR b25_pouch_rolled = 0 // P3(B25): veteran pouch credit already printed (fresh roll remembered in b25_fresh_gc across Back loops, never re-rolled)
VAR b25_vet_pouch_raw = -1 // R3(B23): raw carried+fresh GC sum at last pouch conversion print (-1 = none printed; vet_pouch reprint key)
VAR b25_wiz_completions = 0 // P3(B25): veteran completions chosen (0 New / 1-4 prior completions Books 21-24); drives quotas + stepper bounds
VAR b25_disc_quota = 5 // P3(B25): GM discipline quota = 5 + completions (New 5 / Vet-1 6 / Vet-2 7 / Vet-3 8 / Vet-4 9)
VAR b25_gwm_quota = 1 // P3(B25): Grand Weaponmastery distinct-weapon quota = 1 + completions (New 1 / Vet-1 2 / Vet-2 3 / Vet-3 4 / Vet-4 5)
VAR b25_cs_min = 25 // P3(B25): CS stepper lower bound (creation 25-34 folded with +1 per completion)
VAR b25_cs_max = 34 // P3(B25): CS stepper upper bound
VAR b25_end_min = 30 // P3(B25): END stepper lower bound (creation 30-39 folded with +2 per completion)
VAR b25_end_max = 39 // P3(B25): END stepper upper bound
VAR b25_carried_gc = 0 // P3(B25): veteran carried Gold Crowns stepper 0-50 (GC-denominated; credited direct at pouch stage)
VAR b25_fresh_gc = 0 // P3(B25): veteran fresh pouch roll in Gold Crowns (RNT+20), rolled once and remembered

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b25_reset_gear() ===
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
~ b25_has_bow = 0
~ b25_arrows = 0
~ b25_arrows_saved = 0 // R2(B23): confiscation snapshot reset
~ b25_kai_weapon = "" // P3(B22): gear reset (Kai Weapon picked after kit; Restart clears)
~ b25_kai_weapon_type = "" // P3(B22): gear reset (see above)
~ b25_has_quiver = 0
~ b25_has_onyx_key = 0
~ b25_has_green_gem = 0
~ b25_has_platinum_amulet = 0
~ b25_has_power_spike = 0
~ b25_has_korlinium = 0
~ b25_has_dessi = 0
~ b25_has_vashna = 0
~ b25_has_helshezag = 0
~ b25_has_silver_bow = 0
~ b25_has_silver_bracers = 0
~ b25_has_jewelled_mace = 0
~ b25_has_kagonite = 0
~ b25_has_rope = 0
~ b25_has_sabito = 0
~ b25_has_stone_bowl = 0
~ b25_has_crystal_tiara = 0
~ b25_has_coil_rope = 0
~ b25_has_small_sack = 0
~ b25_has_spyglass = 0
~ b25_has_iron_key = 0
~ b25_has_talisman_of_ishir = 0
~ b25_has_matho_potion = 0
~ b25_has_oede = 0
~ b25_has_tinderbox = 0
~ b25_has_blanket = 0
~ b25_has_boar_whip = 0
~ b25_has_hammer = 0
~ b25_has_lantern = 0
~ b25_has_mirror = 0
~ b25_has_tobacco = 0
~ b25_has_military_pass = 0
~ b25_has_map_palmyrion = 0
~ b25_has_flask_of_aquas = 0
~ b25_has_sun_crystal = 0
~ b25_has_silver_seal = 0
~ b25_has_helmet = 0
~ b25_has_breastplate = 0
~ b25_has_naphtha_bomb = 0
~ b25_has_platinum_ingot = 0
~ b25_has_iron_disc = 0
~ b25_has_bronze_disc = 0
~ b25_has_ruby_ring = 0
~ b25_has_gold_cup = 0
~ b25_has_black_clasp = 0
~ b25_has_wolfs_bane_amulet = 0
~ b25_has_tome_of_darkness = 0 // P3(B22): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_has_kunae_ring = 0 // P3(B22): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_has_nzapok_amulet = 0 // P3(B22): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_has_scarab_wingless_dragon = 0 // P3(B22): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_has_blue_diamond = 0 // P3(B22): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_has_shamath_potion = 0 // P3(B22): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_has_muntaag_honey = 0 // P3(B22): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_has_moonstone = 0 // P2(B23): reset (inert parity; 0 setters)
~ b25_has_temujun_ring = 0 // P3(B25): reset (veteran-carry setter)
~ b25_has_iron_skull = 0 // P3(B25): reset (veteran-carry setter)
~ b25_has_siyen_crown = 0 // P3(B25): reset (veteran-carry setter)
~ b25_has_kutyan_emerald = 0 // P3(B25): reset (veteran-carry setter)
~ b25_has_hourglass = 0 // P2(B23): reset (inert parity)
~ b25_has_scented_oil = 0 // P2(B23): reset (inert parity)
~ b25_has_candles = 0 // P2(B23): reset (inert parity)
~ b25_has_slippers = 0 // P2(B23): reset (inert parity)
~ b25_has_copper_cup = 0 // P2(B23): reset (inert parity)
~ b25_has_lyre = 0 // P2(B23): reset (inert parity)
~ b25_has_chalk_ball = 0 // P2(B23): reset (inert parity)
~ b25_has_flute = 0 // P3(B25): reset (New kit + vet-pack setters)
~ b25_has_lute = 0 // P3(B25): reset (inert parity; 0 setters, Flute replaces Lute in B25 kit)
~ b25_has_mustow = 0 // P2(B23): reset (inert parity)
~ b25_has_sebaris = 0 // P2(B23): reset (inert parity)
~ b25_has_gallowbrush = 0 // P2(B23): reset (inert parity)
~ b25_has_alether = 0 // P2(B23): reset (inert parity; B25 has no shops)
~ b25_alether_active = 0 // P5(B23): reset (Alether drink hook)
~ b25_kai_named_delta = 0 // P5(B23): reset
~ b25_combat_cs_mod = 0 // P5(B23): reset
~ b25_survive_rounds = 0 // P5(B23): reset
~ b25_cs_mod_value = 0 // P5(B23): reset
~ b25_cs_mod_from_round = 0 // P5(B23): reset
~ b25_cs_mod_to_round = 0 // P5(B23): reset
~ b25_eloss_half = 0 // P5(B24): reset
~ b25_ignore_eloss_rounds = 0 // P5(B24): reset
~ b25_lloss_reduce = 0 // P5(B25): reset
~ b25_lloss_double_rounds = 0 // P5(B25): reset
~ b25_last_lloss = 0 // P5(B23): reset
~ b25_last_eloss = 0 // P5(B23): reset
~ b25_cowana = 0 // P2(B23): reset (inert parity)
~ b25_bow_confiscated = 0 // P2(B23): reset (inert parity)
~ b25_haggle7 = 0 // P2(B23): reset (inert parity)
~ b25_has_astrology = 0 // P2(B23): reset (wizard P3)
~ b25_has_herbmastery = 0 // P2(B23): reset (wizard P3)
~ b25_has_elementalism = 0 // P2(B23): reset (wizard P3)
~ b25_has_bardsmanship = 0 // P2(B23): reset (wizard P3)
~ b25_has_skarn_ska = 0 // P3(B25): clone-parity toggle reset (0 B25 sect setters; inert)
~ b25_undead_foe = 0
~ b25_lost_item = ""
~ b25_last_starve = 3
~ b25_has_silver_clasp = 0 // P2(B22): reset
~ b25_has_leonghi_scroll = 0 // P2(B22): reset
~ b25_has_emerald_medallion = 0 // P2(B22): reset
~ b25_has_seota_dust = 0 // P2(B22): reset
~ b25_has_talisman_defiance = 0 // P2(B22): reset
~ b25_has_eye_lhaz = 0 // P2(B22): reset
~ b25_has_crystal_prism = 0 // P2(B22): reset
~ b25_has_steel_flask = 0 // P2(B22): reset
~ b25_has_pewter_goblet = 0 // P2(B22): reset
~ b25_has_quill_pen = 0 // P2(B22): reset
~ b25_has_pot_of_ink = 0 // P2(B22): reset
~ b25_has_whip = 0 // P2(B22): reset
~ b25_has_nhang_doll = 0 // P2(B22): reset
~ b25_has_scava = 0 // P2(B22): reset
~ b25_liera = 0 // P2(B22): reset
~ b25_gear_confiscated = 0 // P2(B23): reset
~ b25_all_confiscated = 0 // B22-clone inert parity reset
~ b25_gold_confiscated = 0 // B22-clone inert parity reset
~ b25_weapons_confiscated = 0 // B22-clone inert parity reset
~ b25_bribe_gc = 0 // P2(B23): reset
~ b25_torqs = 0 // P2(B23): reset
~ b25_has_jewelled_knife = 0 // P2(B23): reset
~ b25_has_silver_signet_ring = 0 // P2(B23): reset
~ b25_has_rice_wine = 0 // P2(B23): reset
~ b25_has_ivory_comb = 0 // P2(B23): reset
~ b25_has_tehda_key = 0 // P2(B23): reset
~ b25_has_ticket = 0 // P2(B23): reset
~ b25_has_scroll = 0 // P2(B23): reset
~ b25_has_stone_dagger = 0 // P2(B23): reset
~ b25_has_golden_horn = 0 // P2(B23): reset
~ b25_has_jewelled_tankard = 0 // P2(B23): reset
~ b25_has_seal = 0 // P2(B23): reset
~ b25_took_ren4 = 0 // R1(B23): reset
~ b25_took_ren132 = 0 // R1(B23): reset
~ b25_took_ren246 = 0 // R1(B23): reset
~ b25_took_ren325 = 0 // R1(B23): reset
~ b25_took_meal132 = 0 // R1(B23): reset
~ b25_took_meal325 = 0 // R1(B23): reset
~ b25_took_laum246 = 0 // R1(B23): reset
~ b25_exch37_left = 0 // Clone inert parity reset
~ b25_has_graveweed = 0 // P2(B25): reset
~ b25_has_mokradon = 0 // P2(B25): reset
~ b25_has_volzoc = 0 // P2(B25): reset
~ b25_has_ghilev = 0 // P2(B25): reset
~ b25_has_phosphor_bomb = 0 // P2(B25): reset
~ b25_has_tekaro_chalice = 0 // P2(B25): reset
~ b25_has_shovel = 0 // P2(B25): reset
~ b25_has_pliers = 0 // P2(B25): reset
~ b25_has_pincers = 0 // P2(B25): reset
~ b25_has_spike = 0 // P2(B25): reset
~ b25_has_plane = 0 // P2(B25): reset
~ b25_has_saw = 0 // P2(B25): reset
~ b25_has_bowl = 0 // P2(B25): reset
~ b25_has_pitcher = 0 // P2(B25): reset
~ b25_has_kai_clothes = 0 // P2(B25): reset
~ b25_has_dungeon_keys = 0 // P2(B25): reset
~ b25_has_red_vial = 0 // P2(B25): reset
~ b25_has_blue_vial = 0 // P2(B25): reset
~ b25_has_yellow_vial = 0 // P2(B25): reset
~ b25_has_wristband = 0 // P2(B25): reset
~ b25_has_battlemap = 0 // P2(B25): reset
~ b25_lodging_gc = 0 // P2(B25): reset
~ b25_forfeited_disc = "" // P2(B25): reset
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b25_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b25_gwm = ()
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
~ b25_undo1 = ()
~ b25_undo2 = ()
~ b25_undo3 = ()
~ b25_undo4 = ()
~ b25_undo5 = ()
~ b25_undo6 = ()
~ b25_undo7 = ()
~ b25_undo8 = ()
~ b25_undo9 = ()
~ b25_undo10 = ()
~ b25_undo11 = () // P3(B22): GM undo slot 11 (Veteran pick 11)
~ b25_gwm_undo1 = ()
~ b25_gwm_undo2 = ()
~ b25_gwm_undo3 = ()
~ b25_gwm_undo4 = ()
~ b25_gwm_undo5 = ()
~ b25_gwm_undo6 = ()
~ b25_gwm_undo7 = ()
~ b25_gwm_undo8 = ()
~ b25_gwm_undo9 = () // P3(B22): GWM undo slot 9 (Veteran pick 9)
~ b25_pouch_rolled = 0
~ b25_vet_pouch_raw = -1
~ b25_visited_bisutan = 0 // P3(B25): creation reset (inert parity; veteran builder never sets it)
~ b25_wiz_completions = 0 // P3(B25): creation reset (New path; veteran completions stage overwrites before any quota divert)
~ b25_disc_quota = 5 // P3(B25): creation reset (quota = 5 + completions)
~ b25_gwm_quota = 1 // P3(B25): creation reset (quota = 1 + completions)
~ b25_cs_min = 25 // P3(B25): creation reset (New bounds; veteran stage folds per-completion excess)
~ b25_cs_max = 34
~ b25_end_min = 30
~ b25_end_max = 39
~ b25_carried_gc = 0 // P3(B25): creation reset (veteran carried-Gold stepper)
~ b25_fresh_gc = 0 // P3(B25): creation reset (fresh pouch roll not yet rolled)
~ gold = 0 // P3(B25): creation reset (stale-pouch clear; entry rolls/conversions credit from 0, assign-over)
~ b25_rank_level = 5 // P2(B25): creation reset (P3 veteran builder sets 6/7/8/9 per completions)
~ b25_imp_animal_mastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b25_imp_assimilance = 0 // P3(B22): creation reset (sync sets flags-only)
~ b25_imp_astrology = 0 // P3(B22): creation reset (sync sets flags-only)
~ b25_imp_herbmastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b25_imp_elementalism = 0 // P3(B22): creation reset (sync sets flags-only)
~ b25_imp_bardsmanship = 0 // P3(B25): creation reset (sync sets flags-only)
~ b25_imp_grand_weaponmastery = 0 // P3(B25): creation reset (sync sets flags-only)
~ b25_imp_grand_pathsmanship = 0 // P3(B25): creation reset (sync sets flags-only)
~ b25_imp_deliverance = 0 // P2(B25): creation reset (sync sets flags-only)
~ b25_imp_telegnosis = 0 // P2(B25): creation reset (sync sets flags-only)
~ b25_imp_grand_huntmastery = 0 // P2(B25): creation reset (sync sets flags-only)
~ b25_imp_kai_surge = 0 // P2(B25): creation reset (sync sets flags-only)
~ b25_imp_kai_screen = 0 // P2(B25): creation reset (sync sets flags-only)
~ b25_imp_magi_magic = 0 // P2(B25): creation reset (sync sets flags-only)
~ b25_kai_weapon_asterisk = 0 // P2(B25): creation reset (wizard Kai Weapon is possessed)
~ b25_visited_duadon = 0 // P2(B25): creation reset (veteran builder sets for Book-24 completers)
~ b25_has_copper_key = 0 // P2(B25): creation reset
~ b25_has_kraan_pipe = 0 // P2(B25): creation reset
~ b25_has_dargorse_buds = 0 // P2(B25): creation reset
~ b25_has_black_amulet = 0 // P2(B25): creation reset
~ b25_has_wolf_brooch = 0 // P2(B25): creation reset
~ b25_has_finglas_potion = 0 // P2(B25): creation reset
~ b25_gnallia_meals = 0 // P2(B25): creation reset
~ b25_obhanthor_doses = 0 // P2(B25): creation reset
~ b25_venell_doses = 0 // P2(B25): creation reset
~ b25_satchwort_doses = 0 // P2(B25): creation reset
~ b25_tortwich_doses = 0 // P2(B25): creation reset
~ b25_took101_arrows = 0 // P2(B25): creation reset
~ b25_took101_meals = 0 // P2(B25): creation reset
~ b25_took101_gc = 0 // P2(B25): creation reset
~ b25_took330_arrows = 0 // P2(B25): creation reset
~ b25_took330_meals = 0 // P2(B25): creation reset
~ b25_took330_gc = 0 // P2(B25): creation reset
~ b25_took109_arrows = 0 // P2(B25): creation reset
~ b25_took333_arrows = 0 // P2(B25): creation reset
~ b25_took333_meals = 0 // P2(B25): creation reset
~ b25_took53_decanter = 0 // P2(B25): creation reset
~ b25_took116_decanter = 0 // P2(B25): creation reset
~ b25_psi_immune = 0
~ b25_kai_immune = 0
~ b25_ray_only = 0
~ b25_allbutkai_immune = 0
~ b25_alether_active = 0 // P5(B23): Alether active reset
~ b25_kai_named_delta = 0 // P5(B23): creation reset
~ b25_combat_cs_mod = 0 // P5(B23): creation reset
~ b25_survive_rounds = 0 // P5(B23): creation reset
~ b25_cs_mod_value = 0 // P5(B23): creation reset
~ b25_cs_mod_from_round = 0 // P5(B23): creation reset
~ b25_cs_mod_to_round = 0 // P5(B23): creation reset
~ b25_last_lloss = 0 // P5(B23): creation reset
~ b25_last_eloss = 0 // P5(B23): creation reset
~ b25_kai_ray_used = 0
~ b25_force_unarmed = 0
~ b25_unarmed_rounds = 0
~ b25_win_rounds = 0
~ b25_kai_surge = 0
~ b25_kai_bonus = 8
~ b25_deliverance_used = 0
~ b25_curing_used = 0 // P3(B22): Curing cap accumulator (creation-only reset; capped tick fn)
~ b25_kai_name = "" // P3(B22): Kai name reset (creation-only; finish_kit gear reset keeps it)
~ b25_psychic_double = 0
~ b25_guardian_double = 0
~ b25_kai_half = 0
~ b25_flat_lloss = 0
~ b25_somm_barred = 0
~ b25_twohand_gate = 0
~ b25_undead_double = 0
~ b25_undead_foe = 0
~ b25_spike_dagger = 0
~ b25_ignore_rounds = 0
~ b25_eloss_half = 0
~ b25_ignore_eloss_rounds = 0
~ b25_lloss_reduce = 0 // P5(B25): combat-exit/creation reset
~ b25_lloss_double_rounds = 0 // P5(B25): combat-exit/creation reset
~ b25_kai_cost = 1
~ b25_tagazin_margin = 0 // P3: clone VAR reset (0 B25 setters; clone parity)
~ b25_capped_lw_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b25_capped_foe_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ v10_red = 0 // P3(B22): toolkit vestigial VAR reset (0 B25 setters)
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b25_reset_gear()
~ return 1

// P3(B22): sync P2 new-discipline gate toggles from grand_master (the P2
// sect gates read b25_has_astrology/herbmastery/elementalism/
// bardsmanship). Called on every pick-loop entry, at review, and in
// finish_kit (b25_reset_gear clears the toggles, disciplines survive).
=== function b25_sync_new_discs() ===
{ grand_master ? Astrology:
    ~ b25_has_astrology = 1
- else:
    ~ b25_has_astrology = 0
}
{ grand_master ? Herbmastery:
    ~ b25_has_herbmastery = 1
- else:
    ~ b25_has_herbmastery = 0
}
{ grand_master ? Elementalism:
    ~ b25_has_elementalism = 1
- else:
    ~ b25_has_elementalism = 0
}
{ grand_master ? Bardsmanship:
    ~ b25_has_bardsmanship = 1
- else:
    ~ b25_has_bardsmanship = 0
}
// P3(B25): improved-discipline flags only (ruling D; imprvdsc.htm).
// Superior tier (Animal Mastery, Assimilance, Astrology,
// Herbmastery, Elementalism, Bardsmanship): flag = any veteran path
// (1-completion veteran IS Superior; higher veterans attained
// Superior en route, cumulative) AND the base discipline picked.
// Sentinel tier adds Grand Weaponmastery/Grand Pathsmanship flags
// gated on rank >= 7; Defender tier adds Deliverance/Telegnosis
// flags gated on rank >= 8; Guardian tier adds Grand Huntmastery/
// Kai-surge/Kai-screen/Magi-magic flags gated on rank >= 9 (its
// Assimilance/Herbmastery/Elementalism entries share the veteran
// flags above). Astrology/Herbmastery/Elementalism/Bardsmanship
// appear in the Superior/Sentinel/Defender tiers and share the
// veteran flags above. Flags only: no B25 sect or combat reader
// consumes any imp_* flag (asserted in enrich_p3).
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b25_imp_animal_mastery = 1
- else:
    ~ b25_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b25_imp_assimilance = 1
- else:
    ~ b25_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b25_imp_astrology = 1
- else:
    ~ b25_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b25_imp_herbmastery = 1
- else:
    ~ b25_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b25_imp_elementalism = 1
- else:
    ~ b25_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b25_imp_bardsmanship = 1
- else:
    ~ b25_imp_bardsmanship = 0
}
// P3(B25): Sentinel-tier improved flags (cumulative at Defender/Guardian),
// then Defender-tier-only flags below.
{ b25_rank_level >= 7 and grand_master ? GrandWeaponmastery:
    ~ b25_imp_grand_weaponmastery = 1
- else:
    ~ b25_imp_grand_weaponmastery = 0
}
{ b25_rank_level >= 7 and grand_master ? GrandPathsmanship:
    ~ b25_imp_grand_pathsmanship = 1
- else:
    ~ b25_imp_grand_pathsmanship = 0
}
{ b25_rank_level >= 8 and grand_master ? Deliverance:
    ~ b25_imp_deliverance = 1
- else:
    ~ b25_imp_deliverance = 0
}
{ b25_rank_level >= 8 and grand_master ? Telegnosis:
    ~ b25_imp_telegnosis = 1
- else:
    ~ b25_imp_telegnosis = 0
}
// P3(B25): Guardian-tier improved flags (rank >= 9 only; flags only).
{ b25_rank_level >= 9 and grand_master ? GrandHuntmastery:
    ~ b25_imp_grand_huntmastery = 1
- else:
    ~ b25_imp_grand_huntmastery = 0
}
{ b25_rank_level >= 9 and grand_master ? KaiSurge:
    ~ b25_imp_kai_surge = 1
- else:
    ~ b25_imp_kai_surge = 0
}
{ b25_rank_level >= 9 and grand_master ? KaiScreen:
    ~ b25_imp_kai_screen = 1
- else:
    ~ b25_imp_kai_screen = 0
}
{ b25_rank_level >= 9 and grand_master ? MagiMagic:
    ~ b25_imp_magi_magic = 1
- else:
    ~ b25_imp_magi_magic = 0
}
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b25_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b25_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b25_undo1 = d
}
{ n == 1:
    ~ b25_undo2 = d
}
{ n == 2:
    ~ b25_undo3 = d
}
{ n == 3:
    ~ b25_undo4 = d
}
{ n == 4:
    ~ b25_undo5 = d
}
{ n == 5:
    ~ b25_undo6 = d
}
{ n == 6:
    ~ b25_undo7 = d
}
{ n == 7:
    ~ b25_undo8 = d
}
{ n == 8:
    ~ b25_undo9 = d
}
{ n == 9:
    ~ b25_undo10 = d
}
{ n == 10:
    ~ b25_undo11 = d
}
~ grand_master += d
->->

=== b25_undo_gm ===
// R1: lower branches also clear higher slots (GWM-undo parity; defensive).
~ temp n = LIST_COUNT(grand_master)
{ n == 11:
    ~ grand_master -= b25_undo11
    ~ b25_undo11 = ()
}
{ n == 10:
    ~ grand_master -= b25_undo10
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 9:
    ~ grand_master -= b25_undo9
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 8:
    ~ grand_master -= b25_undo8
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 7:
    ~ grand_master -= b25_undo7
    ~ b25_undo7 = ()
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 6:
    ~ grand_master -= b25_undo6
    ~ b25_undo6 = ()
    ~ b25_undo7 = ()
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 5:
    ~ grand_master -= b25_undo5
    ~ b25_undo5 = ()
    ~ b25_undo6 = ()
    ~ b25_undo7 = ()
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 4:
    ~ grand_master -= b25_undo4
    ~ b25_undo4 = ()
    ~ b25_undo5 = ()
    ~ b25_undo6 = ()
    ~ b25_undo7 = ()
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 3:
    ~ grand_master -= b25_undo3
    ~ b25_undo3 = ()
    ~ b25_undo4 = ()
    ~ b25_undo5 = ()
    ~ b25_undo6 = ()
    ~ b25_undo7 = ()
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 2:
    ~ grand_master -= b25_undo2
    ~ b25_undo2 = ()
    ~ b25_undo3 = ()
    ~ b25_undo4 = ()
    ~ b25_undo5 = ()
    ~ b25_undo6 = ()
    ~ b25_undo7 = ()
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
{ n == 1:
    ~ grand_master -= b25_undo1
    ~ b25_undo1 = ()
    ~ b25_undo2 = ()
    ~ b25_undo3 = ()
    ~ b25_undo4 = ()
    ~ b25_undo5 = ()
    ~ b25_undo6 = ()
    ~ b25_undo7 = ()
    ~ b25_undo8 = ()
    ~ b25_undo9 = ()
    ~ b25_undo10 = ()
    ~ b25_undo11 = ()
}
->->

=== function b25_gwm_can_undo(quota) ===
{ LIST_COUNT(b25_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b25_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b25_gwm_learn(w) ===
~ temp n = LIST_COUNT(b25_gwm)
{ n == 0:
    ~ b25_gwm_undo1 = w
}
{ n == 1:
    ~ b25_gwm_undo2 = w
}
{ n == 2:
    ~ b25_gwm_undo3 = w
}
{ n == 3:
    ~ b25_gwm_undo4 = w
}
{ n == 4:
    ~ b25_gwm_undo5 = w
}
{ n == 5:
    ~ b25_gwm_undo6 = w
}
{ n == 6:
    ~ b25_gwm_undo7 = w
}
{ n == 7:
    ~ b25_gwm_undo8 = w
}
{ n == 8:
    ~ b25_gwm_undo9 = w
}
~ b25_gwm += w
->->

=== b25_gwm_undo ===
~ temp n = LIST_COUNT(b25_gwm)
{ n == 9:
    ~ b25_gwm -= b25_gwm_undo9
    ~ b25_gwm_undo9 = ()
}
{ n == 8:
    ~ b25_gwm -= b25_gwm_undo8
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ n == 7:
    ~ b25_gwm -= b25_gwm_undo7
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ n == 6:
    ~ b25_gwm -= b25_gwm_undo6
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ n == 5:
    ~ b25_gwm -= b25_gwm_undo5
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ n == 4:
    ~ b25_gwm -= b25_gwm_undo4
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ n == 3:
    ~ b25_gwm -= b25_gwm_undo3
    ~ b25_gwm_undo3 = ()
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ n == 2:
    ~ b25_gwm -= b25_gwm_undo2
    ~ b25_gwm_undo2 = ()
    ~ b25_gwm_undo3 = ()
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ n == 1:
    ~ b25_gwm -= b25_gwm_undo1
    ~ b25_gwm_undo1 = ()
    ~ b25_gwm_undo2 = ()
    ~ b25_gwm_undo3 = ()
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
->->

=== function b25_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b25_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b25_has_bow + b25_has_silver_bow

// Callers: b25_can_take_bow, veteran weapons/bow pages, New kit picks
// (Silver Bow always 0; bow_held/weapons_total count it adventure-side).
=== function b25_can_take_bow() ===
{ b25_bow_held() == 1:
    ~ return 0
}
{ b25_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// P3(B22): Senior/Veteran dispatcher. Pack cap 10 is set here and again
// in b25_wiz_reset before any pack offer on either path.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero, or Veteran hero from completed Books 21-24?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->


// Veteran: manual reconstruction of a completer of Books 21-24
// (no cross-book save import exists in this engine -- each book is a
// standalone Ink compile, so the veteran records their completed
// character here; B22/B23 veteran pattern parameterized by
// completions per ruling A): completions stage first (count 1/2/3/4
// sequential Books 21-24; only the 4-completion path completed
// Book 24, so only it sets b25_visited_duadon = 1 -- 1-3 completions
// set it 0), CS stepper = creation 25-34 folded +1 per completion,
// END stepper = creation 30-39 folded +2 per completion, carried
// Gold Crowns stepper 0-50 plus one fresh pouch roll RNT+20 capped
// at 50 Gold Crowns, disciplines quota 5+completions (any-N manual
// reconstruction), GWM distinct-weapon quota 1+completions when
// held, carried Kai Weapon picker (already possessed -- picker
// only, no random generate), Weapons picker <=2 + Bow/Quiver,
// pocket Specials Yes/No (B21-vintage Temujun Ring/Iron Skull/Siyen
// Crown/Kutyan Emerald + B22-vintage Silver Clasp/Emerald Medallion/
// Seota Dust/Talisman of Defiance/Eye of Lhaz/Crystal Prism --
// builder-declared carry set retained from B23, counted in
// special_count; Moonstone excluded -- 0 B25 sects, never offered
// here), Pack Rope/Flute/Laumspur-1-dose/Meals stepper. NO kit
// repick. NO Sommerswerd/Platinum steps (series reset). Rank:
// 1 completion = Superior (6 discs, rank_level 6), 2 completions =
// Sentinel (7 discs, rank_level 7), 3 completions = Defender
// (8 discs, rank_level 8), 4 completions = Guardian (9 discs,
// rank_level 9).
=== veteran_character ===
~ b25_wiz_reset()
~ veteran_mode = 1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_completions
- (vet_completions)
{""}**Veteran: how many previous New Order adventures (Books 21-24) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines).**
+ [Completed 1 previous adventure] **Completed 1 previous adventure** ->
    ~ b25_wiz_completions = 1
    ~ b25_disc_quota = 6
    ~ b25_gwm_quota = 2
    ~ b25_cs_min = 26
    ~ b25_cs_max = 35
    ~ b25_end_min = 32
    ~ b25_end_max = 41
    ~ b25_rank_level = 6
    ~ b25_visited_duadon = 0
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    -> vet_cs
+ [Completed 2 previous adventures] **Completed 2 previous adventures** ->
    ~ b25_wiz_completions = 2
    ~ b25_disc_quota = 7
    ~ b25_gwm_quota = 3
    ~ b25_cs_min = 27
    ~ b25_cs_max = 36
    ~ b25_end_min = 34
    ~ b25_end_max = 43
    ~ b25_rank_level = 7
    ~ b25_visited_duadon = 0
    ~ lw_cs = 27
    ~ lw_end_max = 34
    ~ lw_end = 34
    -> vet_cs
+ [Completed 3 previous adventures] **Completed 3 previous adventures** ->
    ~ b25_wiz_completions = 3
    ~ b25_disc_quota = 8
    ~ b25_gwm_quota = 4
    ~ b25_cs_min = 28
    ~ b25_cs_max = 37
    ~ b25_end_min = 36
    ~ b25_end_max = 45
    ~ b25_rank_level = 8
    ~ b25_visited_duadon = 0
    ~ lw_cs = 28
    ~ lw_end_max = 36
    ~ lw_end = 36
    -> vet_cs
+ [Completed all 4 previous adventures] **Completed all 4 previous adventures** ->
    ~ b25_wiz_completions = 4
    ~ b25_disc_quota = 9
    ~ b25_gwm_quota = 5
    ~ b25_cs_min = 29
    ~ b25_cs_max = 38
    ~ b25_end_min = 38
    ~ b25_end_max = 47
    ~ b25_rank_level = 9
    ~ b25_visited_duadon = 1
    ~ lw_cs = 29
    ~ lw_end_max = 38
    ~ lw_end = 38
    -> vet_cs
+ [Back to path] **Back to path** -> choose_path
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} ({b25_cs_min}-{b25_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < b25_cs_min:
        ~ lw_cs = b25_cs_min
    }
    { lw_cs > b25_cs_max:
        ~ lw_cs = b25_cs_max
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < b25_cs_min:
        ~ lw_cs = b25_cs_min
    }
    { lw_cs > b25_cs_max:
        ~ lw_cs = b25_cs_max
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < b25_cs_min:
        ~ lw_cs = b25_cs_min
    }
    { lw_cs > b25_cs_max:
        ~ lw_cs = b25_cs_max
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < b25_cs_min:
        ~ lw_cs = b25_cs_min
    }
    { lw_cs > b25_cs_max:
        ~ lw_cs = b25_cs_max
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} ({b25_end_min}-{b25_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < b25_end_min:
        ~ lw_end_max = b25_end_min
    }
    { lw_end_max > b25_end_max:
        ~ lw_end_max = b25_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < b25_end_min:
        ~ lw_end_max = b25_end_min
    }
    { lw_end_max > b25_end_max:
        ~ lw_end_max = b25_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < b25_end_min:
        ~ lw_end_max = b25_end_min
    }
    { lw_end_max > b25_end_max:
        ~ lw_end_max = b25_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < b25_end_min:
        ~ lw_end_max = b25_end_min
    }
    { lw_end_max > b25_end_max:
        ~ lw_end_max = b25_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold Crowns {b25_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**
+ [Gold -5] **Gold -5** ->
    ~ b25_carried_gc = b25_carried_gc - 5
    { b25_carried_gc < 0:
        ~ b25_carried_gc = 0
    }
    { b25_carried_gc > 50:
        ~ b25_carried_gc = 50
    }
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ b25_carried_gc = b25_carried_gc - 1
    { b25_carried_gc < 0:
        ~ b25_carried_gc = 0
    }
    { b25_carried_gc > 50:
        ~ b25_carried_gc = 50
    }
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ b25_carried_gc = b25_carried_gc + 1
    { b25_carried_gc < 0:
        ~ b25_carried_gc = 0
    }
    { b25_carried_gc > 50:
        ~ b25_carried_gc = 50
    }
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ b25_carried_gc = b25_carried_gc + 5
    { b25_carried_gc < 0:
        ~ b25_carried_gc = 0
    }
    { b25_carried_gc > 50:
        ~ b25_carried_gc = 50
    }
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
{ b25_fresh_gc == 0:
    ~ b25_fresh_gc = roll_rnt() + 20
}
~ gold = 0
~ temp total_gc_vet = b25_carried_gc + b25_fresh_gc
{ total_gc_vet > 50:
    ~ total_gc_vet = 50
}
~ temp gold_gain_vet = b25_gain_gold(total_gc_vet)
// P3(B25): reprint whenever the raw carried+fresh Gold Crowns differ
// from the last printed split (R2 keyed on the capped GC total, which
// misses carried changes above the 50-GC cap -- totals were always
// correct, only the printed breakdown could go stale; unchanged
// re-entries stay silent).
{ (b25_carried_gc + b25_fresh_gc) != b25_vet_pouch_raw:
    ~ b25_vet_pouch_raw = b25_carried_gc + b25_fresh_gc
    ~ b25_pouch_rolled = 1
    {""}**Pouch +{gold_gain_vet} Gold Crowns (carried {b25_carried_gc} Gold Crowns + fresh roll {b25_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**
}
-> vet_disc
- (vet_disc)
~ b25_sync_new_discs()
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern). R1: clear BEFORE the quota divert (was skipped at quota).
{ b25_has_gm(GrandWeaponmastery) == 0:
    ~ b25_gwm = ()
    ~ b25_gwm_undo1 = ()
    ~ b25_gwm_undo2 = ()
    ~ b25_gwm_undo3 = ()
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= b25_disc_quota:
    -> vet_disc_review
}
{""}**Veteran: choose {b25_disc_quota} Grand Master Disciplines (5 carried + {b25_wiz_completions} new, one per completed adventure). ({b25_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
{ b25_rank_level >= 9:
    {""}**Rank Kai Grand Master Guardian.**
}
{ b25_rank_level == 8:
    {""}**Rank Kai Grand Master Defender.**
}
{ b25_rank_level == 7:
    {""}**Rank Kai Grand Master Sentinel.**
}
{ b25_rank_level <= 6:
    {""}**Rank Kai Grand Master Superior.**
}
+ { page == 0 and not b25_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b25_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b25_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b25_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b25_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b25_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b25_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b25_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b25_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b25_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b25_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b25_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b25_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b25_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b25_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b25_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b25_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b25_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b25_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b25_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b25_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b25_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b25_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b25_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b25_has_gm(Astrology) } [Astrology] **Astrology** -> b25_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b25_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b25_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b25_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b25_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b25_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b25_learn_gm(Bardsmanship) -> vet_disc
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
+ { b25_gm_can_undo(b25_disc_quota) == 1 } [Undo last] **Undo last** -> b25_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b25_sync_new_discs()
{ b25_rank_level >= 9:
    {""}**Picked {b25_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**
}
{ b25_rank_level == 8:
    {""}**Picked {b25_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**
}
{ b25_rank_level == 7:
    {""}**Picked {b25_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**
}
{ b25_rank_level <= 6:
    {""}**Picked {b25_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**
}
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b25_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b25_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b25_gwm = ()
    ~ b25_gwm_undo1 = ()
    ~ b25_gwm_undo2 = ()
    ~ b25_gwm_undo3 = ()
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b25_gwm) >= b25_gwm_quota:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose {b25_gwm_quota} weapons (1 Senior mastery + {b25_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b25_gwm_quota - LIST_COUNT(b25_gwm)} left.) Picked: {b25_gwm}.**
+ { wm_page == 0 and not (b25_gwm ? GWM_Axe) } [Axe] **Axe** -> b25_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_Sword) } [Sword] **Sword** -> b25_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b25_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b25_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_Mace) } [Mace] **Mace** -> b25_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b25_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Spear) } [Spear] **Spear** -> b25_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b25_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b25_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b25_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b25_gwm_can_undo(b25_gwm_quota) == 1 } [Undo last] **Undo last** -> b25_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery {b25_gwm_quota}: {b25_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b25_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b25_kai_weapon = "Spawnsmite"
    ~ b25_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b25_kai_weapon = "Alema"
    ~ b25_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b25_kai_weapon = "Magnara"
    ~ b25_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b25_kai_weapon = "Sunstrike"
    ~ b25_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b25_kai_weapon = "Kaistar"
    ~ b25_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b25_kai_weapon = "Valiance"
    ~ b25_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b25_kai_weapon = "Ulnarias"
    ~ b25_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b25_kai_weapon = "Raumas"
    ~ b25_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b25_kai_weapon = "Illuminatus"
    ~ b25_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b25_kai_weapon = "Firefall"
    ~ b25_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b25_kai_weapon_type} {b25_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b25_kai_weapon = ""
    ~ b25_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b25_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b25_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b25_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b25_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b25_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b25_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b25_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b25_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b25_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b25_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b25_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b25_has_bow == 1 or b25_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b25_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b25_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b25_has_quiver = 1
    ~ b25_arrows = 6
    -> vet_sp_temujun
+ [No Quiver] **No Quiver** ->
    ~ b25_has_quiver = 0
    ~ b25_arrows = 0
    -> vet_sp_temujun
+ [Back] **Back** -> vet_bow
- (vet_sp_temujun)
{""}**Veteran: carry Temujun's Ring? (Special Item)**
+ [Yes Temujun's Ring] **Yes Temujun's Ring** ->
    ~ b25_has_temujun_ring = 1
    -> vet_sp_ironskull
+ [No Temujun's Ring] **No Temujun's Ring** ->
    ~ b25_has_temujun_ring = 0
    -> vet_sp_ironskull
+ [Back] **Back** -> vet_quiver
- (vet_sp_ironskull)
{""}**Veteran: carry Iron Skull? (Special Item)**
+ [Yes Iron Skull] **Yes Iron Skull** ->
    ~ b25_has_iron_skull = 1
    -> vet_sp_siyen
+ [No Iron Skull] **No Iron Skull** ->
    ~ b25_has_iron_skull = 0
    -> vet_sp_siyen
+ [Back] **Back** -> vet_sp_temujun
- (vet_sp_siyen)
{""}**Veteran: carry Siyen Crown? (Special Item)**
+ [Yes Siyen Crown] **Yes Siyen Crown** ->
    ~ b25_has_siyen_crown = 1
    -> vet_sp_kutyan
+ [No Siyen Crown] **No Siyen Crown** ->
    ~ b25_has_siyen_crown = 0
    -> vet_sp_kutyan
+ [Back] **Back** -> vet_sp_ironskull
- (vet_sp_kutyan)
{""}**Veteran: carry Kutyan Emerald? (Special Item)**
+ [Yes Kutyan Emerald] **Yes Kutyan Emerald** ->
    ~ b25_has_kutyan_emerald = 1
    -> vet_sp_silverclasp
+ [No Kutyan Emerald] **No Kutyan Emerald** ->
    ~ b25_has_kutyan_emerald = 0
    -> vet_sp_silverclasp
+ [Back] **Back** -> vet_sp_siyen
- (vet_sp_silverclasp)
{""}**Veteran: carry Silver Clasp? (Special Item)**
+ [Yes Silver Clasp] **Yes Silver Clasp** ->
    ~ b25_has_silver_clasp = 1
    -> vet_sp_emerald
+ [No Silver Clasp] **No Silver Clasp** ->
    ~ b25_has_silver_clasp = 0
    -> vet_sp_emerald
+ [Back] **Back** -> vet_sp_kutyan
- (vet_sp_emerald)
{""}**Veteran: carry Emerald Medallion? (Special Item)**
+ [Yes Emerald Medallion] **Yes Emerald Medallion** ->
    ~ b25_has_emerald_medallion = 1
    -> vet_sp_seota
+ [No Emerald Medallion] **No Emerald Medallion** ->
    ~ b25_has_emerald_medallion = 0
    -> vet_sp_seota
+ [Back] **Back** -> vet_sp_silverclasp
- (vet_sp_seota)
{""}**Veteran: carry Pouch of Seota Dust? (Special Item)**
+ [Yes Seota Dust] **Yes Seota Dust** ->
    ~ b25_has_seota_dust = 1
    -> vet_sp_talisman
+ [No Seota Dust] **No Seota Dust** ->
    ~ b25_has_seota_dust = 0
    -> vet_sp_talisman
+ [Back] **Back** -> vet_sp_emerald
- (vet_sp_talisman)
{""}**Veteran: carry Talisman of Defiance? (Special Item)**
+ [Yes Talisman of Defiance] **Yes Talisman of Defiance** ->
    ~ b25_has_talisman_defiance = 1
    -> vet_sp_eye
+ [No Talisman of Defiance] **No Talisman of Defiance** ->
    ~ b25_has_talisman_defiance = 0
    -> vet_sp_eye
+ [Back] **Back** -> vet_sp_seota
- (vet_sp_eye)
{""}**Veteran: carry Eye of Lhaz? (Special Item)**
+ [Yes Eye of Lhaz] **Yes Eye of Lhaz** ->
    ~ b25_has_eye_lhaz = 1
    -> vet_sp_crystal
+ [No Eye of Lhaz] **No Eye of Lhaz** ->
    ~ b25_has_eye_lhaz = 0
    -> vet_sp_crystal
+ [Back] **Back** -> vet_sp_talisman
- (vet_sp_crystal)
{""}**Veteran: carry Crystal Prism? (Special Item)**
+ [Yes Crystal Prism] **Yes Crystal Prism** ->
    ~ b25_has_crystal_prism = 1
    -> vet_pack_rope
+ [No Crystal Prism] **No Crystal Prism** ->
    ~ b25_has_crystal_prism = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_eye
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b25_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b25_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b25_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_sp_crystal
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b25_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b25_has_flute = 1
    -> vet_pack_spike
+ [No Flute] **No Flute** ->
    ~ b25_has_flute = 0
    -> vet_pack_spike
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_spike) // R1(B25): Spike declaration page (veteran carry-over; sects57/108 RNT mod)
~ temp pack_now_spike = pack_used()
{""}**Veteran: carry Spike? (Backpack Item, Pack {pack_now_spike}/10)** // R1(B25)
+ { has_backpack == 1 and (b25_has_spike == 1 or pack_used() + 1 <= pack_cap) } [Yes Spike] **Yes Spike** ->
    ~ b25_has_spike = 1
    -> vet_pack_laumspur
+ [No Spike] **No Spike** ->
    ~ b25_has_spike = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack_flute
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
+ [Back] **Back** -> vet_pack_spike // R1(B25): laumspur Back chain via Spike page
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
~ b25_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b25_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b25_bow_held() == 1 and b25_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b25_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b25_has_bow}. Arrows {b25_arrows}. Kai Weapon {b25_kai_weapon_type} {b25_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b25_special_count()} incl. toggles). Flute {b25_has_flute}.**
{ b25_rank_level >= 9:
    {""}**Rank Kai Grand Master Guardian.**
}
{ b25_rank_level == 8:
    {""}**Rank Kai Grand Master Defender.**
}
{ b25_rank_level == 7:
    {""}**Rank Kai Grand Master Sentinel.**
}
{ b25_rank_level <= 6:
    {""}**Rank Kai Grand Master Superior.**
}
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b25_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b25_special_count()} incl. toggles), Weapons {weapons}, Bow {b25_has_bow}, Arrows {b25_arrows}. Laumspur doses {laumspur}. Flute {b25_has_flute}. Kai Weapon {b25_kai_weapon_type} {b25_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**
{""}**Improved disciplines recorded (flags only, no mechanical effects): Superior tier Animal Mastery {b25_imp_animal_mastery}, Assimilance {b25_imp_assimilance}; Astrology {b25_imp_astrology}, Herbmastery {b25_imp_herbmastery}, Elementalism {b25_imp_elementalism}, Bardsmanship {b25_imp_bardsmanship} (all tiers); Sentinel tier Grand Weaponmastery {b25_imp_grand_weaponmastery}, Grand Pathsmanship {b25_imp_grand_pathsmanship}; Defender tier Deliverance {b25_imp_deliverance}, Telegnosis {b25_imp_telegnosis}; Guardian tier Grand Huntmastery {b25_imp_grand_huntmastery}, Kai-surge {b25_imp_kai_surge}, Kai-screen {b25_imp_kai_screen}, Magi-magic {b25_imp_magi_magic} (Assimilance/Herbmastery/Elementalism Guardian-tier flags above).**
{ b25_rank_level >= 9:
    {""}**Rank Kai Grand Master Guardian.**
}
{ b25_rank_level == 8:
    {""}**Rank Kai Grand Master Defender.**
}
{ b25_rank_level == 7:
    {""}**Rank Kai Grand Master Sentinel.**
}
{ b25_rank_level <= 6:
    {""}**Rank Kai Grand Master Superior.**
}
->->

// P3(B25): Senior creation in print order (gamerulz stats ->
// discplnz 5-of-16 -> GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo quota
// helpers are count-based (b25_gm_can_undo(quota)); slots above the New
// quotas (GM 5 / GWM 1) stay declared+reset and serve the Veteran
// quotas (GM 5+completions / GWM 1+completions) on that path. Pouch:
// (roll_rnt() + 20) Gold Crowns credited via b25_gain_gold from
// gold = 0 (entry + reroll assign-over).
=== new_character_new ===
~ b25_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = 0
~ b25_gain_gold(roll_rnt() + 20)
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
    ~ b25_gain_gold(roll_rnt() + 20)
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b25_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b25_kai_name = ""
{ kai_name_pre == 0:
    ~ b25_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b25_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b25_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b25_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b25_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b25_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b25_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b25_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b25_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b25_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b25_kai_name = b25_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b25_kai_name = b25_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b25_kai_name = b25_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b25_kai_name = b25_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b25_kai_name = b25_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b25_kai_name = b25_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b25_kai_name = b25_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b25_kai_name = b25_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b25_kai_name = b25_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b25_kai_name = b25_kai_name + "Shield"
}
{""}**Your Kai name is {b25_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b25_kai_name = "your own Kai name"
    -> pick
- (pick)
~ b25_sync_new_discs()
// P3(B22): clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern) + sync new-discipline gate toggles. R1: clear BEFORE the quota divert.
{ b25_has_gm(GrandWeaponmastery) == 0:
    ~ b25_gwm = ()
    ~ b25_gwm_undo1 = ()
    ~ b25_gwm_undo2 = ()
    ~ b25_gwm_undo3 = ()
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b25_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b25_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b25_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b25_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b25_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b25_learn_gm(Deliverance) -> pick
+ { page == 0 and not b25_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b25_learn_gm(Assimilance) -> pick
+ { page == 1 and not b25_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b25_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b25_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b25_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b25_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b25_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b25_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b25_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b25_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b25_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b25_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b25_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b25_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b25_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b25_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b25_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b25_has_gm(Astrology) } [Astrology] **Astrology** -> b25_learn_gm(Astrology) -> pick
+ { page == 3 and not b25_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b25_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b25_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b25_learn_gm(Elementalism) -> pick
+ { page == 3 and not b25_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b25_learn_gm(Bardsmanship) -> pick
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
+ { b25_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b25_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b25_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b25_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b25_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b25_gwm = ()
    ~ b25_gwm_undo1 = ()
    ~ b25_gwm_undo2 = ()
    ~ b25_gwm_undo3 = ()
    ~ b25_gwm_undo4 = ()
    ~ b25_gwm_undo5 = ()
    ~ b25_gwm_undo6 = ()
    ~ b25_gwm_undo7 = ()
    ~ b25_gwm_undo8 = ()
    ~ b25_gwm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b25_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b25_gwm)} left.) Picked: {b25_gwm}.**
+ { wm_page == 0 and not (b25_gwm ? GWM_Axe) } [Axe] **Axe** -> b25_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_Sword) } [Sword] **Sword** -> b25_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b25_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b25_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b25_gwm ? GWM_Mace) } [Mace] **Mace** -> b25_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b25_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Spear) } [Spear] **Spear** -> b25_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b25_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b25_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b25_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b25_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b25_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b25_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b25_reset_gear()
~ b25_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b25_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b25_has_bow}. Arrows {b25_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Axe) and b25_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b25_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b25_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b25_has_quiver = 1
    ~ b25_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b25_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b25_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b25_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b25_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b25_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b25_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b25_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Broadsword) and b25_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->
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
    ~ b25_kai_weapon = "Spawnsmite"
    ~ b25_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b25_kai_weapon = "Alema"
    ~ b25_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b25_kai_weapon = "Magnara"
    ~ b25_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b25_kai_weapon = "Sunstrike"
    ~ b25_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b25_kai_weapon = "Kaistar"
    ~ b25_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b25_kai_weapon = "Valiance"
    ~ b25_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b25_kai_weapon = "Ulnarias"
    ~ b25_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b25_kai_weapon = "Raumas"
    ~ b25_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b25_kai_weapon = "Illuminatus"
    ~ b25_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b25_kai_weapon = "Firefall"
    ~ b25_kai_weapon_type = "Broadsword"
    -> kai_review
+ [Generate at random] **Generate at random** -> kai_gen
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> kai_pick
- (kai_review)
{""}**Kai Weapon: {b25_kai_weapon_type} {b25_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b25_kai_weapon = ""
    ~ b25_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b25_kai_weapon = ""
~ b25_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b25_kai_weapon = "Spawnsmite"
    ~ b25_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b25_kai_weapon = "Alema"
    ~ b25_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b25_kai_weapon = "Magnara"
    ~ b25_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b25_kai_weapon = "Sunstrike"
    ~ b25_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b25_kai_weapon = "Kaistar"
    ~ b25_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b25_kai_weapon = "Valiance"
    ~ b25_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b25_kai_weapon = "Ulnarias"
    ~ b25_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b25_kai_weapon = "Raumas"
    ~ b25_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b25_kai_weapon = "Illuminatus"
    ~ b25_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b25_kai_weapon = "Firefall"
    ~ b25_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b25_kai_weapon_type} {b25_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b25_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b25_bow_held() == 1 and b25_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b25_special_count()} incl. toggles), Weapons {weapons}, Bow {b25_has_bow}, Silver Bow {b25_has_silver_bow}, Arrows {b25_arrows}, Flute {b25_has_flute}, Kai Weapon {b25_kai_weapon_type} {b25_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b25_gwm}. Kai name {b25_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
