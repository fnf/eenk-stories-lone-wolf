// P6 FINAL (Dec 11): pipeline complete P1-P6+QA-GATE (see decisions.log
// p6-*/qa-*). Phase banners below claiming placeholder/clone status
// (P2/P3-stage notes, incl. the retained clone-body header) are
// historical stage notes superseded by the P2-P5 re-derivations
// recorded in decisions.log; the mechanics below are final B23.
// === Book 23 rules.ink - P2 mechanics (see decisions.log p2-*) ===
// B23 P2 re-derived below: Lune-unit pouch (ruling B: shared `gold` VAR
// holds LUNE units, cap 200; helpers b23_gain_lune/b23_pay_lune -- the
// toolkit add_gold() cap-50 must NOT be used for B23 gains), confiscation
// asterisk flag (sects130/247 set, recoveries sects39/131/150/211/324
// clear; Belt Pouch kept), meal helpers (b23_require_meal GH-exempt x24
// + b23_require_meal_forced no-exemption sect245), Sentinel rank contract
// (b23_rank_sentinel VAR + b23_is_sentinel(); the P3 wizard sets the VAR
// for Sentinel-path veterans, P2 gates read the helper only), new-disc
// toggles (b23_has_astrology/herbmastery/elementalism/bardsmanship,
// wizard-synced at P3), B23 item toggles wired into pack_used /
// special_count / lose pools / reset.
// P3 (Dec 11): character-creation wizard re-derived below (variable
// veteran per ruling A + Gold-Crown->Lune pouch conversion; see
// decisions.log wiz-*).
// P5 (Dec 11): combat specials re-derived below (see decisions.log
// p5-*): Karvas whole/timed +5 temps, psychic immunity F1 (Mindblast-
// only x4) / F3 (all-forms x2), cannot-evade x3 (allow_evade=0),
// sect60 single-round loss comparison, sect216 unarmed, Kai Weapon
// named triggers only (ruling C), Alether pre-combat offer sect166.
// B22-only clone shapes with 0 B23 setters stay labelled inert parity.

// === Book 23 rules.ink (P0-P6 + R1 review; see decisions.log) ===
// B23 mechanics re-derived per phase in the item/economy/wizard/combat
// sections below (Lune pouch cap200, variable veteran wizard, F1/F3
// immunity, Karvas/named Kai triggers). B21/B22-clone toggles with
// 0 B23 setters are inert parity (asserted in enrich_p3/p5/p6 censuses);
// their VAR comments label them inert where B22 sects were claimed.
// P2 (Dec 11): B23 mechanics are the B23-paragraph sections below
// (see decisions.log p2-*). CURRENCY RULING: single pouch -- internal
// `gold` holds LUNE units, cap 200 (1 Gold Crown = 4 Lune = 10 Ren;
// prints use the source currency word per sect; the sect37 exchange
// is bounded by the Gold Crowns held at entry, R1).
// P3 (Dec 11): wizard re-derived below (variable veteran: New Senior
// 5 discs / 1-completion Superior 6 / 2-completion Sentinel 7, GWM
// quota 1/2/3; Gold-Crown pouch converted to Lune; see decisions wiz-*).
// rules.ink - Book 23 per-book extensions + character-creation wizard.
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P5 (Dec 11): combat specials re-derived below (see decisions.log
// p5-*): psychic families F1 Mindblast-only x4 (sects10/83/103/301) /
// F3 all-forms x2 (sects217/244), named Kai Weapon triggers only,
// cannot-evade x3, sect60 single-round loss comparison, sect216 +
// gaolers sects203/275 forced-unarmed shapes, Karvas +5 whole/timed,
// Alether pre-combat offer x17. Full situational Kai Weapon table
// stays inert. R1 (Dec 11): sect60 last-loss routing fix (not cleared
// at combat exit), gaolers player-unarmed, confiscation arrows seized,
// one-shot loot flags, sect37 exchange budget, sect32 complement gate.
// P0: Grand Master disciplines (16; the grand_master LIST holds the
// discipline tokens, empty until the wizard picks 5). All Kai+Magnakai
// retained in the Retained list below, populated by default in wiz_reset;
// toolkit disciplines stays ().
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship // P3(B23): 16 GM disciplines (discplnz: 12 prior pool + Astrology/Herbmastery/Elementalism/Bardsmanship)
VAR grand_master = ()

=== function b23_has_gm(d) ===
~ return grand_master ? d

// Rank helpers: New Order ranks by GM count (levels.htm ladder:
// Senior = 5, Superior = 6, Sentinel = 7). The Senior/Superior
// helpers below are LIVE at P3 (New picker caps at 5; Veteran picker
// quota is 5 + completions = 6/7). Sentinel reads the
// b23_rank_sentinel VAR contract (below), set only on the
// 2-completion veteran path. The older clone tier helpers (Guardian
// and above) stay inert parity: their readers need setter flags with
// 0 B23 setters, and the Kai-ray reader needs count>=11
// (unreachable at B23 quotas 5/6/7).
=== function b23_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b23_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// Sun Knight helper (6+ GM disciplines; true for veterans at P3, but
// its sole reader also needs a setter flag with 0 B23 setters -- inert).
=== function b23_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Sun Lord rank helper (7+ GM disciplines; inert parity -- no tier gates
// coded at the P5 audit, no improved-tier attack hooks).
=== function b23_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

// Sun Thane rank helper (8+ GM disciplines); Senior picks exactly 5
// (never >=8); inert parity, no tier gates coded at P5.
=== function b23_is_sun_thane() ===
{ LIST_COUNT(grand_master) >= 8:
    ~ return 1
}
~ return 0

// Grand Thane rank helper (9+ GM disciplines); Senior picks exactly 5
// (never >=9); inert parity, no tier gates coded at P2/P5.
=== function b23_is_grand_thane() ===
{ LIST_COUNT(grand_master) >= 9:
    ~ return 1
}
~ return 0

// Grand Crown rank helper (10+ GM disciplines); Senior picks exactly 5
// (never >=10); inert parity, no tier gates coded at P5.
=== function b23_is_grand_crown() ===
{ LIST_COUNT(grand_master) >= 10:
    ~ return 1
}
~ return 0

// Sun Prince rank helper (11+ GM disciplines; inert parity -- B23 quotas
// are 5 (New) / 6 (1-completion) / 7 (2-completion Sentinel), so the Kai-ray readers of this helper never
// fire; no tier mechanics coded).
=== function b23_is_sun_prince() ===
{ LIST_COUNT(grand_master) >= 11:
    ~ return 1
}
~ return 0


=== function b23_is_senior() ===
// Senior rank helper (exactly 5 GM disciplines; the New path quota).
{ LIST_COUNT(grand_master) == 5:
    ~ return 1
}
~ return 0

// Superior rank helper (6+ GM disciplines; the 1-completion veteran
// start in B23 -- the New picker caps at 5, so count>=6 is reachable
// only via a veteran picker (quota 6 or 7). No B23 sect reader at P3;
// count-derived (no Superior VAR is used in B23).)
=== function b23_is_superior() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0


=== function b23_is_sentinel() ===
// P2(B23): Sentinel rank helper -- reads the b23_rank_sentinel contract
// VAR only. P3 wizard sets the VAR = 1 ONLY on the 2-completion
// veteran path (both Books 21+22 completed; ruling A) and 0 on the
// New and 1-completion paths (wiz_reset clears it at builder entry,
// before any quota divert). Superior rank (6 discs) deliberately has
// NO VAR: it is count-derived via b23_is_superior() above, and the
// word Superior in B23 sect text is only the sect306 puzzle clue.
~ return b23_rank_sentinel

// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b23_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each, Platinum Ingot 1 slot). Toolkit calls pack_used/add_pack;
// cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b23_has_rope + b23_has_sabito + b23_has_stone_bowl + b23_has_crystal_tiara + b23_has_coil_rope + b23_has_small_sack + b23_has_spyglass + b23_has_talisman_of_ishir + b23_has_matho_potion + b23_has_oede + b23_has_tinderbox + b23_has_blanket + b23_has_boar_whip + b23_has_hammer + b23_has_lantern + b23_has_mirror + b23_has_tobacco + b23_has_military_pass + b23_has_map_palmyrion + b23_has_flask_of_aquas + b23_has_naphtha_bomb + b23_has_platinum_ingot + b23_has_shamath_potion + b23_has_muntaag_honey + b23_has_hourglass + b23_has_scented_oil + b23_has_candles + b23_has_slippers + b23_has_copper_cup + b23_has_lyre + b23_has_chalk_ball + b23_has_flute + b23_has_mustow + b23_has_sebaris + b23_has_gallowbrush + b23_has_alether + b23_cowana + b23_has_steel_flask + b23_has_pewter_goblet + b23_has_quill_pen + b23_has_pot_of_ink + b23_has_whip + b23_has_nhang_doll + b23_has_scava + b23_liera + b23_has_jewelled_knife + b23_has_silver_signet_ring + b23_has_rice_wine + b23_has_ivory_comb + b23_has_golden_horn + b23_has_jewelled_tankard + b23_has_seal // P2(B23): B23 Backpack toggles added (Jewelled Knife/Silver Signet Ring sect4 cache, Rice Wine + Ivory Comb sect325 loot; sellable sect120); B22-clone toggles above remain inert parity (0 B23 setters)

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
VAR b23_gwm = ()


VAR b23_psi_immune = 0
VAR b23_kai_immune = 0
// P5(B23): families from B23 source wordings -- Mindblast-only x4
// sects10/83/103/301 (immune_mb=1 at call; Kai-surge/Psi-surge open) /
// immune-to-all-forms x2 sects217/244 (kai_immune=1 + immune_mb=1).
// No all-but-Kai-surge family exists in B23: the allbutkai reader
// below stays inert parity (0 B23 setters, asserted enrich_p5).
// ray_only retained inert parity only (0 B23 setters; the Kai-ray
// Sun-Prince tier needs >=11 discs, unreachable at quotas 5/6/7).
// psychic_double/guardian_double readers likewise inert (0 B23 setters).
VAR b23_ray_only = 0
VAR b23_allbutkai_immune = 0 // P5(B23): family-F2 setter sect-side, cleared at combat exits (0 B23 callers)
VAR b23_alether_active = 0 // P5(B23): Alether +2 CS this combat (own VAR; toolkit alether_active is the B3 +4 form, never set in B23)
VAR b23_kai_named_delta = 0 // P5(B23): named Kai Weapon trigger extra over the +5 base (Raumas +1, Kaistar +2, Valiance +3), sect-side set, cleared at combat exits
VAR b23_combat_cs_mod = 0 // P5(B23): sect-side flat CS mod (Karvas whole-combat +5; timed sects drive it via the clone-loop gate below), cleared at combat exits
VAR b23_survive_rounds = 0 // P5(B23): single-round stop (sect60 = 1 only), sect-side set, cleared at combat exits
VAR b23_cs_mod_value = 0 // P5(B23): timed CS mod value (sect-side set; clone-loop gate writes b23_combat_cs_mod)
VAR b23_cs_mod_from_round = 0 // P5(B23): first round the timed mod applies (0=inact; sect25 Karvas from round 4)
VAR b23_cs_mod_to_round = 0 // P5(B23): last round the timed mod applies (0=unbounded; sect107 from=to=1)
VAR b23_last_lloss = 0 // P5(B23): last-round player CRT loss recorded by clones (sect60 comparison)
VAR b23_last_eloss = 0 // P5(B23): last-round enemy CRT loss recorded by clones (sect60 comparison)
// P5: Kai-ray once-per-combat latch (reset at every combat-clone entry)
VAR b23_kai_ray_used = 0
VAR b23_force_unarmed = 0
VAR b23_unarmed_rounds = 0
VAR b23_win_rounds = 0
VAR b23_kai_surge = 0
VAR b23_kai_bonus = 8
VAR b23_deliverance_used = 0
VAR b23_curing_used = 0 // P3(B22): Curing END restored this adventure (discplnz cap 10/adventure)
VAR b23_visited_bisutan = 0 // P3(B23): inert parity (0 B23 setters/readers; the B22 sect78 Bisutan gate has no B23 analogue -- Caeno sect1 is the B23 veteran-memory leg, next line)
VAR b23_visited_caeno = 0 // P3(B23): Book 22 Caeno visit, set only by the veteran builder when Book 22 is completed (sect1 leg ->165; cleared in wiz_reset)
VAR b23_imp_animal_mastery = 0 // P3(B23): Superior improved flag only (imprvdsc Superior tier; flags only, no sect/combat readers)
VAR b23_imp_assimilance = 0 // P3(B23): Superior improved flag only (imprvdsc Superior tier; flags only, no sect/combat readers)
VAR b23_imp_astrology = 0 // P3(B23): Superior+Sentinel improved flag only (imprvdsc both tiers list Astrology; flags only, no sect/combat readers)
VAR b23_imp_herbmastery = 0 // P3(B23): Superior+Sentinel improved flag only (imprvdsc both tiers; flags only, no sect/combat readers)
VAR b23_imp_elementalism = 0 // P3(B23): Superior+Sentinel improved flag only (imprvdsc both tiers; flags only, no sect/combat readers)
VAR b23_imp_bardsmanship = 0 // P3(B23): Superior+Sentinel improved flag only (imprvdsc both tiers; flags only, no sect/combat readers)
VAR b23_imp_grand_weaponmastery = 0 // P3(B23): Sentinel improved flag only (imprvdsc Sentinel tier; flags only, no sect/combat readers)
VAR b23_imp_grand_pathsmanship = 0 // P3(B23): Sentinel improved flag only (imprvdsc Sentinel tier; flags only, no sect/combat readers)
VAR b23_kai_weapon = "" // P3(B22): Kai Weapon name (equipmnt table, e.g. Spawnsmite); empty = none held
VAR b23_kai_weapon_type = "" // P3(B22): Kai Weapon type Axe/Sword/Broadsword (GWM-type stacking)
VAR b23_kai_name = "" // P3(B22): Kai name from kainame generate stage (flavour only, no sect reads it)
VAR b23_has_bow = 0
VAR b23_arrows = 0
VAR b23_arrows_saved = 0 // R2(B23): arrows snapshot at confiscation (asterisk-held; restored on return, cell loot additive)
VAR b23_psychic_double = 0
VAR b23_guardian_double = 0
VAR b23_kai_half = 0
VAR b23_flat_lloss = 0
VAR b23_somm_barred = 0
VAR b23_twohand_gate = 0
VAR b23_undead_double = 0
VAR b23_spike_dagger = 0
VAR b23_ignore_rounds = 0
VAR b23_kai_cost = 1
VAR b23_tagazin_margin = 0
VAR b23_capped_lw_loss = 0
VAR b23_capped_foe_loss = 0

=== function b23_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b23_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b23_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b23_kai_weapon != "":
    ~ return 1
}
~ return 0

=== function b23_gwm_has_melee() ===
{ weapons ? Axe and b23_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b23_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b23_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b23_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b23_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b23_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b23_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b23_spike_dagger == 1 and b23_gwm ? GWM_Dagger:
    ~ return 1
}
// P3(B22): Kai Weapon counts for GWM when its type is mastered (equipmnt:
// GWM bonus for the Kai Weapon type stacks with the Kai Weapon +5).
{ b23_kai_weapon_type == "Axe" and b23_gwm ? GWM_Axe:
    ~ return 1
}
{ b23_kai_weapon_type == "Sword" and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ b23_kai_weapon_type == "Sword" and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b23_kai_weapon_type == "Broadsword" and b23_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b23_somm_barred == 0 and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b23_somm_barred == 0 and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b23_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b23_has_1h() ===
// Possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in B23 rules/toolkit; earlier-book proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed tokens (parity classification; 0 B23 setters, R1).
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (MagicSpear 0 grants in B23, parity term);
// Broadsword is a 2H token (never a B23 kit pick or sect grant); Quarterstaff
// is a B23 kit pick and shop166 weapon (equipmnt (Weapons)) but classified 2H here.
// R1 parity: Somm term barred-guarded + spike_dagger term (latent parity with
// b23_wm_has_melee/b23_gwm_has_melee; setter sets disjoint today).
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
{ b23_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b23_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b23_kai_weapon_type == "Axe":
    ~ return 1
}
{ b23_kai_weapon_type == "Sword":
    ~ return 1
}
~ return 0

=== function b23_gwm_has_1h() ===
// R1 parity: GWM mastered one-handed melee held (B17 two-handed-leg
// helper, 0 B23 setters): b23_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R1 parity: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b23_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b23_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b23_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b23_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b23_spike_dagger == 1 and b23_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b23_somm_barred == 0 and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b23_somm_barred == 0 and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b23_gwm ? GWM_Spear:
    ~ return 1
}
{ b23_kai_weapon_type == "Axe" and b23_gwm ? GWM_Axe:
    ~ return 1
}
{ b23_kai_weapon_type == "Sword" and b23_gwm ? GWM_Sword:
    ~ return 1
}
{ b23_kai_weapon_type == "Sword" and b23_gwm ? GWM_ShortSword:
    ~ return 1
}
~ return 0

=== function b23_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 parity (B17 two-handed fix; 0 B23 setters): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b23_has_1h). Possession proxy kept (no wielded state).
{ b23_force_unarmed == 1 or b23_gear_confiscated == 1: // R1(B23): confiscated gear = unarmed (gaolers sects203/275; sect-side force_unarmed setters also coded)
    ~ return 0
}
{ b23_twohand_gate == 1:
    { b23_has_gm(GrandWeaponmastery) == 1 and b23_is_sun_knight() == 1:
        { b23_gwm_has_melee() == 1:
            ~ return 5
        }
        { b23_has_retained(RetWeaponmastery) == 1 and b23_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b23_has_gm(GrandWeaponmastery) == 1 and b23_gwm_has_1h() == 1:
        ~ return 5
    }
    { b23_has_retained(RetWeaponmastery) == 1 and b23_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b23_has_gm(GrandWeaponmastery) == 1 and b23_gwm_has_melee() == 1:
    ~ return 5
}
{ b23_has_retained(RetWeaponmastery) == 1 and b23_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b23_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (bow-shot RNT mods land at P1/P4).
{ b23_has_gm(GrandWeaponmastery) == 1 and b23_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- psychic bonuses (Kai-surge / Psi-surge stack; Mindblast exclusive with Kai-surge) ----------

=== function b23_kai_active(immune_mb) ===
{ b23_kai_surge == 0:
    ~ return 0
}
{ b23_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b23_kai_immune == 1:
    ~ return 0
}
{ b23_psi_immune == 1:
    ~ return 0
}
{ b23_ray_only == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b23_psi_active(immune_mb) ===
// P3(B22): retained Psi-surge stacks with Kai-surge (P0 ruling; discplnz
// bars only Kai-surge+Mindblast simultaneously). When Kai-surge is active
// Psi-surge also applies (b23_bonus_psychic sums both; combat clones
// charge Kai-surge 1 END + Psi-surge 2 END per round). When Kai-surge is
// inactive the GM Mindblast fallback (+4 free) keeps precedence.
{ b23_psi_immune == 1:
    ~ return 0
}
{ b23_kai_immune == 1:
    ~ return 0
}
{ b23_ray_only == 1:
    ~ return 0
}
{ b23_allbutkai_immune == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b23_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b23_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b23_bonus_psychic(immune_mb) ===
// P3(B22) priority: Kai-surge toggle +8 AND retained Psi-surge +4 stack
// (P0 ruling, see b23_psi_active); else GM Kai-surge Mindblast +4 free
// (lesser Kai-surge use, exclusive with Kai-surge per discplnz); else
// retained Psi-surge +4 (cost 2/round in combat fns); else retained
// Mindblast +2 free. Gates: surges need END>6; per-combat immunity flags;
// immune_mb arg blocks Mindblast only.
// P5(B23) immunity families (B23 source wordings): Mindblast-only
// sects10/83/103/301 (immune_mb=1 blocks GM Mindblast +4 and retained
// Mindblast +2; Kai-surge +8 and Psi-surge open) / immune-to-all-forms
// sects217/244 (kai_immune=1 + immune_mb=1: every psychic form
// blocked; the allbutkai reader in this fn stays inert parity -- B23
// has no all-but-Kai-surge family). psychic_double/guardian_double
// readers below are inert clone parity (0 B23 setters, asserted).
~ temp base = 0
~ temp named_sub = 0
{ b23_kai_active(immune_mb) == 1:
    ~ base = base + b23_kai_bonus
    ~ named_sub = named_sub + b23_kai_bonus
    { b23_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b23_has_gm(KaiSurge) == 1 and immune_mb == 0 and b23_kai_immune == 0 and b23_psi_immune == 0 and b23_ray_only == 0 and b23_allbutkai_immune == 0:
    ~ base = 4
    ~ named_sub = named_sub + 4
}
{ base == 0 and b23_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b23_kai_immune == 0 and b23_psi_immune == 0 and b23_ray_only == 0 and b23_allbutkai_immune == 0:
    ~ base = 2
    ~ named_sub = named_sub + 2
}
{ b23_kai_half == 1:
    ~ base = base / 2
}
{ b23_psychic_double == 1:
    ~ base = base + named_sub
}
{ b23_guardian_double == 1 and b23_is_guardian() == 1 and b23_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b23_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P5(B23): forced-unarmed whole fight (sect216 setter): weapon
// bonuses off (Sommerswerd +8 cancelled here; WM/GWM suppressed in
// b23_bonus_weaponmastery).
{ b23_force_unarmed == 1 or b23_gear_confiscated == 1: // R1(B23): confiscated = unarmed
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// B23 inert parity: Sommerswerd barred this combat (0 B23 setters,
// asserted enrich_p5; reader only): Sommerswerd +8 suppressed (player
// fights with another weapon; no wielded-weapon state).
{ b23_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// B23 inert parity: Sommerswerd +4 reader below has 0 B23 setters/
// grants (asserted enrich_p5; B23 source sommerswerd census 0, series
// reset, wizards never grant it). Reader kept dead for clone parity.
{ has_sommerswerd() == 1 and b23_force_unarmed == 0 and b23_gear_confiscated == 0 and b23_somm_barred == 0:
    ~ cs = cs + 4
}
// B23 inert parity: Skarn-Ska +5 reader below has 0 B23 setters
// (asserted enrich_p5; no Skarn sentence in B23 source).
{ b23_has_skarn_ska == 1 and b23_force_unarmed == 0 and b23_gear_confiscated == 0:
    ~ cs = cs + 5
}
// Kai Weapon +5 CS base while wielded/possessed (equipmnt Kai Weapons
// table; possession proxy, no wielded state).
// P5(B23): NAMED triggers only (ruling C) -- the extra over the +5
// base is sect-side b23_kai_named_delta from equipmnt printed TOTALs:
// Raumas total +6 (delta +1, sects10/301 winged foe), Kaistar total +7
// (delta +2, sect159 night + sect103 either-weapon sentence), Valiance
// total +8 (delta +3, sects60/103/217/244 vs magicians). The full
// situational table stays INERT (other six names 0 B23 triggers;
// Alema sect178 is a puzzle clue only, 0 coded). Weapon bonus:
// suppressed while forced unarmed.
{ b23_kai_weapon != "" and b23_force_unarmed == 0 and b23_gear_confiscated == 0:
    ~ cs = cs + 5
}
{ b23_kai_named_delta != 0 and b23_force_unarmed == 0 and b23_gear_confiscated == 0:
    ~ cs = cs + b23_kai_named_delta
}
// P5(B23): sect-side flat CS mod (Karvas whole-combat +5 sects
// 10/34/103/128/159/254/284/301; timed sects25/107 drive this VAR
// from the clone-loop gate below, cleared at every combat exit).
{ b23_combat_cs_mod != 0:
    ~ cs = cs + b23_combat_cs_mod
}
// B23 clone parity: Talisman of Defiance +2 CS reader (0 B23 source
// mentions, 0 chunk setters -- asserted enrich_p5; toggle settable only
// by the P3 veteran carryover builder). No B23 sect effect coded at
// P5; reader retained (a Special-Item bonus, not a weapon bonus).
// R2(B23): seized with the other Special Items under total confiscation,
// so no +2 while gear_confiscated (sect216 force-unarmed keeps possession).
{ b23_has_talisman_defiance == 1 and b23_gear_confiscated == 0:
    ~ cs = cs + 2
}
// R1: Kai Weapon held also cancels the toolkit -4 unarmed penalty
// (Kai Weapon is a wielded melee weapon carried as a Special Item, not
// in the weapons LIST, so unarmed_penalty() would otherwise net the
// +5 to +1 for Kai-only builds). Conditions mirror the penalty terms
// exactly; RetWeaponmastery holders take the undo below instead (one
// +4 cancel only, never both).
{ b23_kai_weapon != "" and b23_force_unarmed == 0 and b23_gear_confiscated == 0 and b23_has_retained(RetWeaponmastery) == 0 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// P5(B23): Alether +2 CS this combat while drunk (shop sect166
// wording: increases CS by 2 for one combat only; own VAR
// b23_alether_active set by b23_offer_alether, cleared at every
// combat exit in b23_clear_combat_flags).
{ b23_alether_active == 1:
    ~ cs = cs + 2
}
// R2(B23): confiscated/forced-unarmed fighters are bare-handed in print
// even though the seized weapons LIST is retained (flag-only model), so
// apply the toolkit -4 here for LIST>0 (toolkit keys on LIST==0 only);
// Kai Weapon cancel above stays blocked while confiscated/forced (seized).
{ b23_force_unarmed == 1 or b23_gear_confiscated == 1:
    { suppress_unarmed == 0 and LIST_COUNT(weapons) > 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
        ~ cs = cs - 4
    }
}
// Retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B20, 0 grants), not already suppressed).
{ b23_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// R2(B23): RetWeaponmastery undo for the confiscated/forced LIST>0 case
// above (mutually exclusive with the LIST==0 undo: exactly one +4).
{ b23_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) > 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and (b23_force_unarmed == 1 or b23_gear_confiscated == 1):
    ~ cs = cs + 4
}
~ cs = cs + b23_bonus_weaponmastery()
~ cs = cs + b23_bonus_psychic(immune_mb)
~ return cs

// ---------- Bow / ammo helpers (takes wired at P2/P3; strict-fire gates/spends at P4) ----------

=== function b23_bow_held() ===
// Plain Bow or Vet Silver Bow of Duadon (bow_held sync at P3 wizard;
// strict firing gates/spends coded at P4).
{ b23_has_bow == 1:
    ~ return 1
}
{ b23_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b23_use_arrow() ===
{ b23_bow_held() == 0:
    ~ return 0
}
{ b23_arrows > 0:
    ~ b23_arrows = b23_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B23 census in decisions.log p2-items) ----------

// ---------- P0: item toggles (inert parity placeholders; re-derived at P2) ----------

VAR b23_has_rope = 0
VAR b23_has_sabito = 0
VAR b23_has_stone_bowl = 0
VAR b23_has_crystal_tiara = 0
VAR b23_has_coil_rope = 0
VAR b23_has_small_sack = 0
VAR b23_has_spyglass = 0
VAR b23_has_iron_key = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_talisman_of_ishir = 0
VAR b23_has_matho_potion = 0
VAR b23_has_oede = 0
VAR b23_has_tinderbox = 0
VAR b23_has_blanket = 0
VAR b23_has_boar_whip = 0
VAR b23_has_hammer = 0
VAR b23_has_lantern = 0
VAR b23_has_mirror = 0
VAR b23_has_tobacco = 0
VAR b23_has_military_pass = 0
VAR b23_has_map_palmyrion = 0
VAR b23_has_flask_of_aquas = 0
VAR b23_has_naphtha_bomb = 0
VAR b23_has_platinum_ingot = 0
VAR b23_has_quiver = 0
VAR b23_has_onyx_key = 0
VAR b23_has_green_gem = 0
VAR b23_has_platinum_amulet = 0
VAR b23_has_power_spike = 0
VAR b23_has_korlinium = 0
VAR b23_has_dessi = 0
VAR b23_undead_foe = 0
VAR b23_last_starve = 3
VAR b23_lost_item = ""
VAR b23_has_vashna = 0
VAR b23_has_helshezag = 0
VAR b23_has_silver_bow = 0
VAR b23_has_silver_bracers = 0
VAR b23_has_jewelled_mace = 0
VAR b23_has_kagonite = 0
VAR b23_has_sun_crystal = 0
VAR b23_has_silver_seal = 0
VAR b23_has_helmet = 0
VAR b23_has_breastplate = 0
VAR b23_has_iron_disc = 0
VAR b23_has_bronze_disc = 0
VAR b23_has_ruby_ring = 0
VAR b23_has_gold_cup = 0
VAR b23_has_black_clasp = 0
VAR b23_has_wolfs_bane_amulet = 0
VAR b23_has_skarn_ska = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_tome_of_darkness = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_kunae_ring = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_nzapok_amulet = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_scarab_wingless_dragon = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_blue_diamond = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_shamath_potion = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_muntaag_honey = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_moonstone = 0 // P3(B23): Moonstone (Special; counted in b23_special_count but NEVER set in B23 -- no B23 sect setter, no wizard setter: B22 sect1 forced record was delivered at B22 sect350, so carry-out/carry-in to B23 is excluded by ruling)
VAR b23_has_silver_clasp = 0 // P3(B23): Silver Clasp (Special pocket; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_leonghi_scroll = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_emerald_medallion = 0 // P3(B23): Emerald Medallion (Special pocket; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_seota_dust = 0 // P3(B23): Pouch of Seota Dust (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_talisman_defiance = 0 // P3(B23): Talisman of Defiance (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_eye_lhaz = 0 // P3(B23): Eye of Lhaz (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_crystal_prism = 0 // P3(B23): Crystal Prism (Special; veteran-carry declaration setter only (B22-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_steel_flask = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_pewter_goblet = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_quill_pen = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_pot_of_ink = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_whip = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_nhang_doll = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_has_scava = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_liera = 0 // B22-clone inert parity (0 B23 setters; B22 sect claims dropped at R1 doc sweep)
VAR b23_gear_confiscated = 0 // P2(B23): asterisk-held flag (set sects130/247 total incl. Special Items + terminal sects36/162; cleared recoveries sects39/131/150/211/324; Belt Pouch KEPT untouched; items stay recorded, flag is the possession record)
VAR b23_all_confiscated = 0 // B22-clone inert parity (0 B23 setters; B23 total confiscation uses b23_gear_confiscated, pouch kept)
VAR b23_gold_confiscated = 0 // B22-clone inert parity (0 B23 setters; no B23 pouch snapshot -- pouch is never confiscated)
VAR b23_weapons_confiscated = 0 // B22-clone inert parity (0 B23 setters)
VAR b23_rank_sentinel = 0 // P2(B23): Sentinel rank contract -- P3 wizard sets 1 iff veteran Sentinel path (2 completions); P2 Sentinel gates read b23_is_sentinel() only (default 0 = not Sentinel)
VAR b23_bribe_gc = 0 // P2(B23): bribe-game offer counter in Gold Crowns (sects112/209 tunnels set 2 + extras; booked at dests sects26/347/141)
VAR b23_torqs = 0 // P2(B23): Sheasu Torqs exchanged at sect74 (flavour count only; no Torq spend exists in B23)
VAR b23_has_temujun_ring = 0 // P3(B23): Temujun's Ring (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_iron_skull = 0 // P3(B23): Iron Skull (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_siyen_crown = 0 // P3(B23): Siyen Crown (Special; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_kutyan_emerald = 0 // P3(B23): Kutyan Emerald (Special pocket; veteran-carry declaration setter only (B21-vintage), 0 B23 sect setters; counted in b23_special_count)
VAR b23_has_hourglass = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_scented_oil = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_candles = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_slippers = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_copper_cup = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_lyre = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_chalk_ball = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_flute = 0 // P2(B23): Flute musical instrument (Backpack; kit setter P3; gate sect335 Sentinel+Flute leg).
VAR b23_has_mustow = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_sebaris = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_gallowbrush = 0 // B21-clone inert parity (0 B23 setters; enrich_p3 PARITY_DEAD)
VAR b23_has_alether = 0 // P2(B23): Potion of Alether (Backpack; shop sect166 @12 Lune; +2 CS drink hook coded P5 (b23_offer_alether))
VAR b23_cowana = 0 // B21-clone inert parity (0 B23 setters/mentions in source; old sect317/80 claims were clone residue)
VAR b23_bow_confiscated = 0 // Clone inert parity (0 B23 setters; earlier-book sect claims were clone residue)
VAR b23_haggle7 = 0 // Clone inert parity (0 B23 setters; earlier-book sect claims were clone residue)
VAR b23_has_astrology = 0 // P2(B22): Astrology gate toggle (wizard-synced; 0 Astrology legs in the gated census -- sync parity only)
VAR b23_has_herbmastery = 0 // P2(B23): Herbmastery gate toggle (wizard-synced P3; gate sect200 Sentinel leg)
VAR b23_has_elementalism = 0 // P2(B23): Elementalism gate toggle (wizard-synced P3; gates sects88/94/101/151/198/311 + RNT mods sects51/119)
VAR b23_has_bardsmanship = 0 // P2(B23): Bardsmanship gate toggle (wizard-synced P3; gates sects73/335 Sentinel legs)
VAR b23_has_jewelled_knife = 0 // P2(B23): Jewelled Knife (Backpack; cache sect4 take; sellable sect120 @20 Lune)
VAR b23_has_silver_signet_ring = 0 // P2(B23): Silver Signet Ring (Backpack; cache sect4 take; sellable sect120 @24 Lune)
VAR b23_has_rice_wine = 0 // P2(B23): Bottle of Rice Wine (Backpack; loot sect325 take; sellable sect120 @8 Lune)
VAR b23_has_ivory_comb = 0 // P2(B23): Ivory Comb (Backpack; loot sect325 take; sellable sect120 @10 Lune)
VAR b23_has_tehda_key = 0 // P2(B23): Tehda Key (Special, cap-discard exception per source -- excluded from special_count; takes sects132/145)
VAR b23_has_ticket = 0 // P2(B23): Riverboat Ticket (Special, cap exception; forced records sects65/181/309/320; gate sect46->153)
VAR b23_has_scroll = 0 // P2(B23): Sadanzo Scroll (Special, cap exception; forced record sect75; gates sects118->83/250->61/293->126)
VAR b23_has_stone_dagger = 0 // P2(B23): Stone Dagger (Special, counts toward Special cap; take sect185; gate sect55->36)
VAR b23_has_golden_horn = 0 // P2(B23): Golden Hunting Horn (Backpack treasure; take sect288; used narratively sect164)
VAR b23_has_jewelled_tankard = 0 // P2(B23): Jewelled Tankard (Backpack treasure; take sect288)
VAR b23_has_seal = 0 // P2(B23): Sadanzo Seal (Backpack treasure; take sect288; shown narratively sects252/264)
VAR b23_took_ren4 = 0 // R1(B23): one-shot flag, 100 Ren in sect4 cache (was repeatable to pouch cap)
VAR b23_took_ren132 = 0 // R1(B23): one-shot flag, 30 Ren in sect132 loot
VAR b23_took_ren246 = 0 // R1(B23): one-shot flag, 20 Ren in sect246 pockets
VAR b23_took_ren325 = 0 // R1(B23): one-shot flag, 30 Ren in sect325 loot
VAR b23_took_meal132 = 0 // R1(B23): one-shot flag, 1 Meal in sect132 loot
VAR b23_took_meal325 = 0 // R1(B23): one-shot flag, 1 Meal in sect325 loot
VAR b23_took_laum246 = 0 // R1(B23): one-shot flag, 1 Laumspur dose in sect246 pockets (was infinitely repeatable)
VAR b23_exch37_left = 0 // R1(B23): sect37 exchange budget = floor(entry gold/4) Gold-Crown equivalents at tunnel entry, decremented per exchange (bounds the +1 Lune/cycle mint in the single Lune pouch)
// P3(B23) parity note: b23_has_platinum_amulet / b23_has_tome_of_darkness /
// b23_has_korlinium have 0 B23 sect setters (inert clone toggles; no B23
// cap-exception records) -- b23_special_count() is display-only
// (cap 12 unenforced, series precedent).

// ---------- P2: weapons total / offers (2-slot incl Bow; armoury sect260) ----------

=== function b23_weapons_total() ===
// P2: 2-weapon cap counts the Bow and the Silver Bow alongside LIST weapons
// (Silver Bow synced at P3 wizard; b23_has_silver_bow inert until then).
~ return LIST_COUNT(weapons) + b23_has_bow + b23_has_silver_bow

=== b23_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b23_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and b23_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b23_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b23_weapons_total() >= 2 and b23_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b23_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b23_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4); early-exit
// when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b23_bow_held() == 1:
    ->->
}
+ { b23_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b23_has_bow = 1
    {""}**Took Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ [Leave the Bow.] **Leave the Bow.** ->
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b23_has_bow = 1
    {""}**Swapped Sword for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b23_has_bow = 1
    {""}**Swapped Broadsword for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b23_has_bow = 1
    {""}**Swapped Axe for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b23_has_bow = 1
    {""}**Swapped Dagger for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b23_has_bow = 1
    {""}**Swapped Mace for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b23_has_bow = 1
    {""}**Swapped Quarterstaff for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b23_has_bow = 1
    {""}**Swapped Spear for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b23_has_bow = 1
    {""}**Swapped Warhammer for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->
+ { b23_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b23_has_bow = 1
    {""}**Swapped BoneSword for Bow. Weapons: {weapons} Bow {b23_has_bow}.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades prints) ----------

=== function b23_require_meal() ===
// P2: Grand Huntmastery hunt (return 2, no meal eaten) -> Meals (1) ->
// starve -3 END (0, actual delta in b23_last_starve). B23 census
// (p2-meals, re-verified at P3): exactly 24 forced sects (32/33/35/45/
// 67/82/115/121/129/132/160/172/174/176/193/215/220/221/248/255/295/
// 304/325/329), all eat-a-Meal-or-lose-3 unless Grand Huntmastery in
// source, so hunted/eaten/starved outcomes are per-sect identical.
// P3 (enrich_p3) upgrades the hunted print to loud END form (B22 P3
// pattern); eaten/starved prints were already loud at P2. Sect245
// uses b23_require_meal_forced (no exemption, kept at P3).
{ b23_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b23_last_starve = 3
- else:
    ~ b23_last_starve = lw_end
}
~ lw_end = lw_end - b23_last_starve
~ check_death()
~ return 0

=== function b23_require_meal_forced() ===
// P2(B23): sect245 variant -- source states no Grand Huntmastery
// exemption at this sect (per-sect census verified), so eat-1-Meal-or-
// starve-3 applies to GH holders too. Returns 1 (ate) / 0 (starved,
// actual delta in b23_last_starve).
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b23_last_starve = 3
- else:
    ~ b23_last_starve = lw_end
}
~ lw_end = lw_end - b23_last_starve
~ check_death()
~ return 0

// ---------- P3: Curing tick, capped 10 END/adventure (B22 discplnz) ----------

=== function b23_curing_tick(fought) ===
// P3(B23): Curing restores 1 END for every numbered section passed through
// with no further combat, max 10 END restored per adventure in this way
// (discplnz Curing entry; B19-B22 ruled-keep generic mechanism).
// Dead/fought/full guards; b23_curing_used increments only on an actual
// restore (a full-END section does not consume the 10-cap). Wired by
// enrich_p3 generic pass on every end_section_healing(0) knot (B23
// census x333; healing(1) combat knots x17 are disjoint).
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b23_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b23_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b23_curing_used = b23_curing_used + 1
~ return 1

// ---------- P2(B23): LIVE Lune pouch (ruling B; toolkit add_gold caps 50 -- do NOT use) ----------
// Single internal pouch in LUNE units on the shared `gold` VAR (cap 200):
// 1 Gold Crown = 4 Lune, 10 Ren = 4 Lune (sect266 rate sentence). Prints
// use each section's own currency word; amounts in helpers are Lune units.
// Gains/spends clamp here and return the ACTUAL delta (cap/floor honest).
// Creation-pouch conversion (RNT+20 Gold Crowns at character creation)
// is P3 wizard scope: the P3 builder must credit (roll+20)*4 Lune via
// b23_gain_lune (see decisions p2-gold/p2-deferred).

=== function b23_gain_lune(n) ===
// P2(B23): gain up to n Lune (cap 200); returns actual gained.
~ temp before = gold
~ gold = gold + n
{ gold > 200:
    ~ gold = 200
}
{ gold < 0:
    ~ gold = 0
}
~ return gold - before

=== function b23_pay_lune(n) ===
// P2(B23): pay up to n Lune (floor 0); returns actual paid.
~ temp before = gold
~ gold = gold - n
{ gold < 0:
    ~ gold = 0
}
{ gold > 200:
    ~ gold = 200
}
~ return before - gold

=== function b23_lose_one_weapon() ===
// P2(B23): deterministic first-held normal Weapon by Armory precedence
// (own-choice barter inexpressible with LIST state); sets b23_lost_item.
// Kai Weapon is separate Special state and is never taken; Bow/Silver Bow
// are (Weapons) per equipmnt and are taken last (loss/sale pools include
// Bow-only holders).
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b23_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b23_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b23_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b23_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b23_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b23_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b23_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b23_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b23_lost_item = "Bone Sword"
    ~ return 1
}
{ b23_has_bow == 1:
    ~ b23_has_bow = 0
    ~ b23_lost_item = "Bow"
    ~ return 1
}
{ b23_has_silver_bow == 1:
    ~ b23_has_silver_bow = 0
    ~ b23_lost_item = "Silver Bow"
    ~ return 1
}
~ b23_lost_item = ""
~ return 0

=== function b23_has_offerable_special() ===
// P2(B23)+R3: Special pool eligibility (B23 five Stone Dagger / Tehda Key /
// Riverboat Ticket / Sadanzo Scroll / Quiver, then the ten veteran-
// declarable Specials with live wizard Yes-setters; R3 pool-completeness
// fix -- the ten were counted by b23_special_count but unlosable at sect212,
// letting declared-Special-only veterans evade the loss entirely).
{ b23_has_stone_dagger == 1:
    ~ return 1
}
{ b23_has_tehda_key == 1:
    ~ return 1
}
{ b23_has_ticket == 1:
    ~ return 1
}
{ b23_has_scroll == 1:
    ~ return 1
}
{ b23_has_quiver == 1:
    ~ return 1
}
{ b23_has_temujun_ring == 1:
    ~ return 1
}
{ b23_has_iron_skull == 1:
    ~ return 1
}
{ b23_has_siyen_crown == 1:
    ~ return 1
}
{ b23_has_kutyan_emerald == 1:
    ~ return 1
}
{ b23_has_silver_clasp == 1:
    ~ return 1
}
{ b23_has_emerald_medallion == 1:
    ~ return 1
}
{ b23_has_seota_dust == 1:
    ~ return 1
}
{ b23_has_talisman_defiance == 1:
    ~ return 1
}
{ b23_has_eye_lhaz == 1:
    ~ return 1
}
{ b23_has_crystal_prism == 1:
    ~ return 1
}
~ return 0

=== function b23_lose_one_special() ===
// P2(B23)+R3: deterministic first-held Special (sect212 river loss;
// own-choice inexpressible; pool = B23 five + ten wizard-declarable
// Specials, R3 completeness). Quiver loss strands its Arrows. Sets
// b23_lost_item; returns 1/0.
{ b23_has_stone_dagger == 1:
    ~ b23_has_stone_dagger = 0
    ~ b23_lost_item = "Stone Dagger"
    ~ return 1
}
{ b23_has_tehda_key == 1:
    ~ b23_has_tehda_key = 0
    ~ b23_lost_item = "Tehda Key"
    ~ return 1
}
{ b23_has_ticket == 1:
    ~ b23_has_ticket = 0
    ~ b23_lost_item = "Riverboat Ticket"
    ~ return 1
}
{ b23_has_scroll == 1:
    ~ b23_has_scroll = 0
    ~ b23_lost_item = "Sadanzo Scroll"
    ~ return 1
}
{ b23_has_quiver == 1:
    ~ b23_has_quiver = 0
    ~ b23_arrows = 0
    ~ b23_lost_item = "Quiver"
    ~ return 1
}
{ b23_has_temujun_ring == 1:
    ~ b23_has_temujun_ring = 0
    ~ b23_lost_item = "Temujun's Ring"
    ~ return 1
}
{ b23_has_iron_skull == 1:
    ~ b23_has_iron_skull = 0
    ~ b23_lost_item = "Iron Skull"
    ~ return 1
}
{ b23_has_siyen_crown == 1:
    ~ b23_has_siyen_crown = 0
    ~ b23_lost_item = "Siyen Crown"
    ~ return 1
}
{ b23_has_kutyan_emerald == 1:
    ~ b23_has_kutyan_emerald = 0
    ~ b23_lost_item = "Kutyan Emerald"
    ~ return 1
}
{ b23_has_silver_clasp == 1:
    ~ b23_has_silver_clasp = 0
    ~ b23_lost_item = "Silver Clasp"
    ~ return 1
}
{ b23_has_emerald_medallion == 1:
    ~ b23_has_emerald_medallion = 0
    ~ b23_lost_item = "Emerald Medallion"
    ~ return 1
}
{ b23_has_seota_dust == 1:
    ~ b23_has_seota_dust = 0
    ~ b23_lost_item = "Pouch of Seota Dust"
    ~ return 1
}
{ b23_has_talisman_defiance == 1:
    ~ b23_has_talisman_defiance = 0
    ~ b23_lost_item = "Talisman of Defiance"
    ~ return 1
}
{ b23_has_eye_lhaz == 1:
    ~ b23_has_eye_lhaz = 0
    ~ b23_lost_item = "Eye of Lhaz"
    ~ return 1
}
{ b23_has_crystal_prism == 1:
    ~ b23_has_crystal_prism = 0
    ~ b23_lost_item = "Crystal Prism"
    ~ return 1
}
~ b23_lost_item = ""
~ return 0

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b23_lose_one_pack_item() ===
// P2 deterministic order; sets b23_lost_item (caller prints it loud). Exact
// list-position / own-choice losses (sects129/151 choice, sect8 first-three,
// sect330 last-three) are inexpressible with unordered toggles: deterministic
// first-held ruling (B16/B19 P2 precedent). Meals are the last-resort pool.
{ b23_has_jewelled_knife == 1:
    ~ b23_has_jewelled_knife = 0
    ~ b23_lost_item = "Jewelled Knife"
    ~ return 1
}
{ b23_has_silver_signet_ring == 1:
    ~ b23_has_silver_signet_ring = 0
    ~ b23_lost_item = "Silver Signet Ring"
    ~ return 1
}
{ b23_has_rice_wine == 1:
    ~ b23_has_rice_wine = 0
    ~ b23_lost_item = "Bottle of Rice Wine"
    ~ return 1
}
{ b23_has_ivory_comb == 1:
    ~ b23_has_ivory_comb = 0
    ~ b23_lost_item = "Ivory Comb"
    ~ return 1
}
{ b23_has_golden_horn == 1:
    ~ b23_has_golden_horn = 0
    ~ b23_lost_item = "Golden Hunting Horn"
    ~ return 1
}
{ b23_has_jewelled_tankard == 1:
    ~ b23_has_jewelled_tankard = 0
    ~ b23_lost_item = "Jewelled Tankard"
    ~ return 1
}
{ b23_has_seal == 1:
    ~ b23_has_seal = 0
    ~ b23_lost_item = "Sadanzo Seal"
    ~ return 1
}
{ b23_liera > 0:
    ~ b23_liera = b23_liera - 1
    ~ b23_lost_item = "Potion of Liera"
    ~ return 1
}
{ b23_has_nhang_doll == 1:
    ~ b23_has_nhang_doll = 0
    ~ b23_lost_item = "Nhang Doll"
    ~ return 1
}
{ b23_has_scava == 1:
    ~ b23_has_scava = 0
    ~ b23_lost_item = "Bottle of Scava"
    ~ return 1
}
{ b23_has_steel_flask == 1:
    ~ b23_has_steel_flask = 0
    ~ b23_lost_item = "Steel Flask"
    ~ return 1
}
{ b23_has_pewter_goblet == 1:
    ~ b23_has_pewter_goblet = 0
    ~ b23_lost_item = "Pewter Goblet"
    ~ return 1
}
{ b23_has_quill_pen == 1:
    ~ b23_has_quill_pen = 0
    ~ b23_lost_item = "Quill Pen"
    ~ return 1
}
{ b23_has_pot_of_ink == 1:
    ~ b23_has_pot_of_ink = 0
    ~ b23_lost_item = "Pot of Ink"
    ~ return 1
}
{ b23_has_whip == 1:
    ~ b23_has_whip = 0
    ~ b23_lost_item = "Whip"
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b23_lost_item = "Laumspur"
    ~ return 1
}
{ b23_has_rope == 1:
    ~ b23_has_rope = 0
    ~ b23_lost_item = "Rope"
    ~ return 1
}
{ b23_has_coil_rope == 1:
    ~ b23_has_coil_rope = 0
    ~ b23_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b23_has_stone_bowl == 1:
    ~ b23_has_stone_bowl = 0
    ~ b23_lost_item = "Stone Bowl"
    ~ return 1
}
{ b23_has_crystal_tiara == 1:
    ~ b23_has_crystal_tiara = 0
    ~ b23_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b23_has_small_sack == 1:
    ~ b23_has_small_sack = 0
    ~ b23_lost_item = "Small Sack"
    ~ return 1
}
{ b23_has_spyglass == 1:
    ~ b23_has_spyglass = 0
    ~ b23_lost_item = "Spyglass"
    ~ return 1
}
{ b23_has_sabito == 1:
    ~ b23_has_sabito = 0
    ~ b23_lost_item = "Sabito"
    ~ return 1
}
{ b23_has_talisman_of_ishir == 1:
    ~ b23_has_talisman_of_ishir = 0
    ~ b23_lost_item = "Talisman of Ishir"
    ~ return 1
}
{ b23_has_matho_potion == 1:
    ~ b23_has_matho_potion = 0
    ~ b23_lost_item = "Matho's Potion"
    ~ return 1
}
{ b23_has_oede == 1:
    ~ b23_has_oede = 0
    ~ b23_lost_item = "Oede herb"
    ~ return 1
}
{ b23_has_tinderbox == 1:
    ~ b23_has_tinderbox = 0
    ~ b23_lost_item = "Tinderbox"
    ~ return 1
}
{ b23_has_blanket == 1:
    ~ b23_has_blanket = 0
    ~ b23_lost_item = "Blanket"
    ~ return 1
}
{ b23_has_boar_whip == 1:
    ~ b23_has_boar_whip = 0
    ~ b23_lost_item = "Boar Whip"
    ~ return 1
}
{ b23_has_hammer == 1:
    ~ b23_has_hammer = 0
    ~ b23_lost_item = "Hammer"
    ~ return 1
}
{ b23_has_lantern == 1:
    ~ b23_has_lantern = 0
    ~ b23_lost_item = "Lantern"
    ~ return 1
}
{ b23_has_mirror == 1:
    ~ b23_has_mirror = 0
    ~ b23_lost_item = "Mirror"
    ~ return 1
}
{ b23_has_tobacco == 1:
    ~ b23_has_tobacco = 0
    ~ b23_lost_item = "Tobacco"
    ~ return 1
}
{ b23_has_military_pass == 1:
    ~ b23_has_military_pass = 0
    ~ b23_lost_item = "Military Pass"
    ~ return 1
}
{ b23_has_map_palmyrion == 1:
    ~ b23_has_map_palmyrion = 0
    ~ b23_lost_item = "Map of Palmyrion"
    ~ return 1
}
{ b23_has_flask_of_aquas == 1:
    ~ b23_has_flask_of_aquas = 0
    ~ b23_lost_item = "Flask of Aquas"
    ~ return 1
}
{ b23_has_naphtha_bomb == 1:
    ~ b23_has_naphtha_bomb = 0
    ~ b23_lost_item = "Naphtha Bomb"
    ~ return 1
}
{ b23_has_shamath_potion == 1:
    ~ b23_has_shamath_potion = 0
    ~ b23_lost_item = "Shamath's Potion"
    ~ return 1
}
{ b23_has_muntaag_honey == 1:
    ~ b23_has_muntaag_honey = 0
    ~ b23_lost_item = "Muntaag Honey"
    ~ return 1
}
{ b23_has_platinum_ingot == 1:
    ~ b23_has_platinum_ingot = 0
    ~ b23_lost_item = "Platinum Ingot"
    ~ return 1
}
{ b23_cowana > 0:
    ~ b23_cowana = b23_cowana - 1
    ~ b23_lost_item = "Cowana (1 dose)"
    ~ return 1
}
{ b23_has_hourglass == 1:
    ~ b23_has_hourglass = 0
    ~ b23_lost_item = "Hourglass"
    ~ return 1
}
{ b23_has_scented_oil == 1:
    ~ b23_has_scented_oil = 0
    ~ b23_lost_item = "Scented Oil"
    ~ return 1
}
{ b23_has_candles == 1:
    ~ b23_has_candles = 0
    ~ b23_lost_item = "3 Candles"
    ~ return 1
}
{ b23_has_slippers == 1:
    ~ b23_has_slippers = 0
    ~ b23_lost_item = "Slippers"
    ~ return 1
}
{ b23_has_copper_cup == 1:
    ~ b23_has_copper_cup = 0
    ~ b23_lost_item = "Copper Cup"
    ~ return 1
}
{ b23_has_lyre == 1:
    ~ b23_has_lyre = 0
    ~ b23_lost_item = "Lyre"
    ~ return 1
}
{ b23_has_chalk_ball == 1:
    ~ b23_has_chalk_ball = 0
    ~ b23_lost_item = "Ball of Chalk"
    ~ return 1
}
{ b23_has_flute == 1:
    ~ b23_has_flute = 0
    ~ b23_lost_item = "Flute"
    ~ return 1
}
{ b23_has_mustow == 1:
    ~ b23_has_mustow = 0
    ~ b23_lost_item = "Potion of Mustow"
    ~ return 1
}
{ b23_has_sebaris == 1:
    ~ b23_has_sebaris = 0
    ~ b23_lost_item = "Potion of Sebaris"
    ~ return 1
}
{ b23_has_gallowbrush == 1:
    ~ b23_has_gallowbrush = 0
    ~ b23_lost_item = "Potion of Gallowbrush"
    ~ return 1
}
{ b23_has_alether == 1:
    ~ b23_has_alether = 0
    ~ b23_lost_item = "Potion of Alether"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b23_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b23_lost_item = "Meal"
    ~ return 1
}
~ b23_lost_item = ""
~ return 0

=== b23_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b23_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b23_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b23_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

// ---------- P2: Special Items held count (display-only, cap 12 unenforced) ----------

=== function b23_special_count() ===
// P2: Special Items held count (toolkit special LIST + per-book Special toggles).
// The toolkit Map token is excluded (a Map is not a Special Item). Cap
// exceptions (Platinum Amulet / Tome / Korlinium forced records) set their
// toggles regardless of this count -- no discard-in-favour is modelled.
~ temp sc20 = LIST_COUNT(special)
{ special ? Map:
    ~ sc20 = sc20 - 1
}
{ b23_has_quiver == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_onyx_key == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_green_gem == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_platinum_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_power_spike == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_korlinium == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_vashna == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_helshezag == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_silver_bracers == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_jewelled_mace == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_kagonite == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_sun_crystal == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_silver_seal == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_helmet == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_breastplate == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_tome_of_darkness == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_kunae_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_nzapok_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_scarab_wingless_dragon == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_blue_diamond == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_skarn_ska == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_moonstone == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_temujun_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_iron_skull == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_siyen_crown == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_kutyan_emerald == 1:
    ~ sc20 = sc20 + 1
}
// P2(B23): vintage declarable Specials (Iron Key deliberately NOT counted: sect45 source grants a cap-discard exception)
{ b23_has_silver_clasp == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_leonghi_scroll == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_emerald_medallion == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_seota_dust == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_talisman_defiance == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_eye_lhaz == 1:
    ~ sc20 = sc20 + 1
}
{ b23_has_crystal_prism == 1:
    ~ sc20 = sc20 + 1
}
// P2(B23): Stone Dagger counts; Tehda Key / Ticket / Scroll carry source
// cap-discard exceptions and are deliberately NOT counted here.
{ b23_has_stone_dagger == 1:
    ~ sc20 = sc20 + 1
}
{ b23_kai_weapon != "":
    ~ sc20 = sc20 + 1
}
~ return sc20

=== function b23_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b23_psi_immune = 0
~ b23_kai_immune = 0
~ b23_ray_only = 0
~ b23_allbutkai_immune = 0
~ b23_alether_active = 0 // P5(B23): Alether one-combat duration ends at combat exit
~ b23_kai_named_delta = 0 // P5(B23): named Kai trigger delta ends at combat exit
~ b23_combat_cs_mod = 0 // P5(B23): flat CS mod ends at combat exit
~ b23_survive_rounds = 0 // P5(B23): single-round stop ends at combat exit
~ b23_cs_mod_value = 0 // P5(B23): timed mod ends at combat exit
~ b23_cs_mod_from_round = 0 // P5(B23): timed mod ends at combat exit
~ b23_cs_mod_to_round = 0 // P5(B23): timed mod ends at combat exit
// R1(B23): last-loss record NOT cleared here -- the sect60 caller reads
// b23_last_lloss/b23_last_eloss after combat() returns (clearing here
// made both exits 0==0, tie-only). Reset at every clone entry instead
// (b23_win_rounds pattern).
~ b23_kai_ray_used = 0
~ b23_force_unarmed = 0
~ b23_unarmed_rounds = 0
~ b23_kai_surge = 0
~ b23_kai_bonus = 8
~ b23_psychic_double = 0
~ b23_guardian_double = 0
~ b23_kai_half = 0
~ b23_flat_lloss = 0
~ b23_ignore_rounds = 0
~ b23_somm_barred = 0
~ b23_twohand_gate = 0
~ b23_undead_double = 0
~ b23_spike_dagger = 0
~ b23_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b23_kai_cost = 1
~ return 1


// ---------- P5 combat (B23, re-derived; see decisions.log p5-*) ----------
// Combat clones below carry the B23 P5 specials: Karvas whole/timed +5
// (sect-side VAR setters; timed gate in every clone loop), psychic
// immunity F1/F3 (immune_mb arg / kai_immune setter), sect60
// single-round stop + last-loss VARs, sect216 whole-fight unarmed,
// named Kai Weapon deltas (ruling C), Alether pre-combat offer.
// B22-only shapes with 0 B23 setters (psychic_double, Sesketera
// survival, Seota/Cowana use) stay labelled inert clone parity.
// ---------- combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b23_win_rounds = 0
    ~ b23_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b23_win_rounds = 0
~ b23_kai_ray_used = 0
~ b23_last_lloss = 0 // R1(B23): reset at clone entry (sect60 reads after return)
~ b23_last_eloss = 0 // R1(B23): reset at clone entry
{ b23_has_gm(KaiSurge) == 1:
    ~ b23_kai_surge = 1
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
{ b23_unarmed_rounds > 0:
    { round <= b23_unarmed_rounds:
        ~ b23_force_unarmed = 1
    - else:
        ~ b23_force_unarmed = 0
    }
}
// P5(B23): timed sect-side CS mod gate (sect25 Karvas from round 4;
// sect107 guard -5 rounds 1 only). Inactive unless from_round > 0
// (whole-fight mods set b23_combat_cs_mod directly sect-side).
{ b23_cs_mod_from_round > 0:
    ~ b23_combat_cs_mod = 0
    { round >= b23_cs_mod_from_round:
        { b23_cs_mod_to_round == 0:
            ~ b23_combat_cs_mod = b23_cs_mod_value
        }
        { b23_cs_mod_to_round > 0 and round <= b23_cs_mod_to_round:
            ~ b23_combat_cs_mod = b23_cs_mod_value
        }
    }
}
~ cs_now = b23_effective_cs(immune_mb)
~ ratio = b23_effective_cs(immune_mb) - ecs
~ kai_now = b23_kai_active(immune_mb)
~ psi_now = b23_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b23_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b23_flat_lloss
}
{ b23_ignore_rounds > 0 and round <= b23_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b23_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b23_has_dessi == 1 and b23_undead_foe == 1 and b23_undead_double == 0 and double_eloss == 0 and b23_force_unarmed == 0 and b23_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B23 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b23_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
// R2(B23): record round losses AFTER the surge deductions above --
// sect60 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b23_last_lloss = lloss + kai_loss + psi_loss
~ b23_last_eloss = eloss
{ b23_has_gm(Deliverance) == 1 and b23_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b23_deliverance_used = 1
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
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "win"
    -> b23_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B23): single-round stop (sect-side b23_survive_rounds = 1; sect60
// Zhakka: one round only, then the charge carries past; caller sect60
// gates its three legs on b23_last_lloss/b23_last_eloss). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b23_survive_rounds > 0 and round >= b23_survive_rounds and lw_dead == 0:
    { b23_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b23_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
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
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b23_is_sun_prince() == 1 and b23_has_gm(KaiSurge) == 1 and b23_kai_ray_used == 0 and lw_end > 10 and b23_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b23_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b23_win_rounds = round
        ~ b23_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b23_win_rounds = round
        ~ b23_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


=== function drink_b23_laumspur() ===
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

=== b23_offer_laumspur ===
// P3: post-combat offer (combat clones tunnel here on win, x2 calls: the
// plain + temp win exits only -- threshold/ray exits deliberately
// untunnelled; instant at 0 doses or full END; loops).
// Clone parity: Cowana swallow choice (see P5(B23) census note below).
// P5(B23): Cowana and Seota Dust both have 0 B23 source mentions/
// setters (census asserted enrich_p5) -- both tunnel choices below
// stay inert clone parity; the live B23 post-combat use is Laumspur.
// P2(B23): while the asterisk flag is set, ALL gear is held incl.
// Special Items (sects130/247 source lists); the Belt Pouch is the only
// kept possession. Every consumable offer (Laumspur/Cowana/Seota/
// Alether) is blocked at entry, loop-top AND choice (B22 R1/R2 lesson
// applied from the start: guards mirror at all three levels).
{ lw_dead == 1:
    ->->
}
{ b23_gear_confiscated == 1:
    ->->
}
{ b23_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b23_cowana <= 0 and b23_has_seota_dust == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b23_gear_confiscated == 1:
    ->->
}
{ b23_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b23_cowana <= 0 and b23_has_seota_dust == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur} doses, Seota Dust {b23_has_seota_dust} pouch.**
+ { laumspur > 0 and b23_gear_confiscated == 0 and b23_all_confiscated == 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before18 = lw_end
    ~ drink_b23_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before18} END). (END: {lw_end})**
    -> loop
+ { b23_cowana > 0 and b23_gear_confiscated == 0 and b23_all_confiscated == 0 } [Swallow Cowana dose.] **Swallow Cowana dose.** ->
    ~ temp cb_before21 = lw_end
    ~ b23_cowana = b23_cowana - 1
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Swallowed Cowana (+{lw_end - cb_before21} END). (END: {lw_end})**
    -> loop
+ { b23_has_seota_dust == 1 and b23_gear_confiscated == 0 and b23_all_confiscated == 0 } [Use Pouch of Seota Dust.] **Use Pouch of Seota Dust.** ->
    ~ temp sd_before22 = lw_end
    ~ b23_has_seota_dust = 0
    ~ lw_end = lw_end + 10
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Used Seota Dust (+{lw_end - sd_before22} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

=== b23_offer_alether ===
// P5(B23): pre-combat Alether drink offer (shop sect166 wording: +2 CS
// for one combat only, 12 Lune); erased on drink; active cleared at
// every combat exit via b23_clear_combat_flags. Single-shot knot (no
// loop): the confiscation guard at entry covers the whole offer.
{ lw_dead == 1:
    ->->
}
{ b23_gear_confiscated == 1:
    ->->
}
{ b23_all_confiscated == 1:
    ->->
}
{ b23_has_alether == 0:
    ->->
}
{ b23_alether_active == 1:
    ->->
}
+ [Drink Alether.] **Drink Alether.** ->
    ~ b23_has_alether = 0
    ~ b23_alether_active = 1
    {""}**Drank Alether (+2 CS this combat).**
    ->->
+ [Keep Alether.] **Keep Alether.** ->
    ->->

// P5(B23): combat_temp clone retained for parity with 0 B23 callers
// (asserted enrich_p5): B23 temp CS mods are sect-side VAR setters
// (whole-combat Karvas via b23_combat_cs_mod, timed via the clone-loop
// cs_mod gate, named Kai triggers via b23_kai_named_delta), so the
// first-N-rounds eff_delta form has no B23 sect to serve.

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b23_win_rounds = 0
    ~ b23_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b23_win_rounds = 0
~ b23_kai_ray_used = 0
~ b23_last_lloss = 0 // R1(B23): reset at clone entry (sect60 reads after return)
~ b23_last_eloss = 0 // R1(B23): reset at clone entry
{ b23_has_gm(KaiSurge) == 1:
    ~ b23_kai_surge = 1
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
{ b23_unarmed_rounds > 0:
    { round <= b23_unarmed_rounds:
        ~ b23_force_unarmed = 1
    - else:
        ~ b23_force_unarmed = 0
    }
}
// P5(B23): timed sect-side CS mod gate (sect25 Karvas from round 4;
// sect107 guard -5 rounds 1 only). Inactive unless from_round > 0
// (whole-fight mods set b23_combat_cs_mod directly sect-side).
{ b23_cs_mod_from_round > 0:
    ~ b23_combat_cs_mod = 0
    { round >= b23_cs_mod_from_round:
        { b23_cs_mod_to_round == 0:
            ~ b23_combat_cs_mod = b23_cs_mod_value
        }
        { b23_cs_mod_to_round > 0 and round <= b23_cs_mod_to_round:
            ~ b23_combat_cs_mod = b23_cs_mod_value
        }
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b23_effective_cs(immune_mb) + eff_delta
~ ratio = b23_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b23_kai_active(immune_mb)
~ psi_now = b23_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b23_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b23_flat_lloss
}
{ b23_ignore_rounds > 0 and round <= b23_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b23_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b23_has_dessi == 1 and b23_undead_foe == 1 and b23_undead_double == 0 and double_eloss == 0 and b23_force_unarmed == 0 and b23_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B23 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b23_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
// R2(B23): record round losses AFTER the surge deductions above --
// sect60 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b23_last_lloss = lloss + kai_loss + psi_loss
~ b23_last_eloss = eloss
{ b23_has_gm(Deliverance) == 1 and b23_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b23_deliverance_used = 1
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
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "win"
    -> b23_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B23): single-round stop (sect-side b23_survive_rounds = 1; sect60
// Zhakka: one round only, then the charge carries past; caller sect60
// gates its three legs on b23_last_lloss/b23_last_eloss). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b23_survive_rounds > 0 and round >= b23_survive_rounds and lw_dead == 0:
    { b23_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b23_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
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
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b23_is_sun_prince() == 1 and b23_has_gm(KaiSurge) == 1 and b23_kai_ray_used == 0 and lw_end > 10 and b23_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b23_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b23_win_rounds = round
        ~ b23_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b23_win_rounds = round
        ~ b23_clear_combat_flags()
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
// B23: 0 chunk callers (clone parity retained per the P5 rank audit,
// asserted in enrich_p5). Its win/threshold/ray exits are NOT tunnelled
// to the Laumspur/Cowana offer (tunnel census stays x2 at the plain+
// temp win exits per enrich_p3) -- do not wire this clone without a
// series ruling and a tunnel fix.
=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds, threshold) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b23_win_rounds = 0
    ~ b23_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b23_win_rounds = 0
~ b23_kai_ray_used = 0
~ b23_last_lloss = 0 // R1(B23): reset at clone entry (sect60 reads after return)
~ b23_last_eloss = 0 // R1(B23): reset at clone entry
{ b23_has_gm(KaiSurge) == 1:
    ~ b23_kai_surge = 1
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
{ b23_unarmed_rounds > 0:
    { round <= b23_unarmed_rounds:
        ~ b23_force_unarmed = 1
    - else:
        ~ b23_force_unarmed = 0
    }
}
// P5(B23): timed sect-side CS mod gate (sect25 Karvas from round 4;
// sect107 guard -5 rounds 1 only). Inactive unless from_round > 0
// (whole-fight mods set b23_combat_cs_mod directly sect-side).
{ b23_cs_mod_from_round > 0:
    ~ b23_combat_cs_mod = 0
    { round >= b23_cs_mod_from_round:
        { b23_cs_mod_to_round == 0:
            ~ b23_combat_cs_mod = b23_cs_mod_value
        }
        { b23_cs_mod_to_round > 0 and round <= b23_cs_mod_to_round:
            ~ b23_combat_cs_mod = b23_cs_mod_value
        }
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b23_effective_cs(immune_mb) + eff_delta
~ ratio = b23_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b23_kai_active(immune_mb)
~ psi_now = b23_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b23_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b23_flat_lloss
}
{ b23_ignore_rounds > 0 and round <= b23_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b23_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b23_has_dessi == 1 and b23_undead_foe == 1 and b23_undead_double == 0 and double_eloss == 0 and b23_force_unarmed == 0 and b23_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B23 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b23_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
// R2(B23): record round losses AFTER the surge deductions above --
// sect60 compares ENDURANCE loss sustained this round (source), which
// includes Kai-surge/Psi-surge costs; the Deliverance restoration below
// is a gain, not a negative loss, so it is excluded. Sentinel 999 kept.
~ b23_last_lloss = lloss + kai_loss + psi_loss
~ b23_last_eloss = eloss
{ b23_has_gm(Deliverance) == 1 and b23_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b23_deliverance_used = 1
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
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B23): single-round stop (sect-side b23_survive_rounds = 1; sect60
// Zhakka: one round only, then the charge carries past; caller sect60
// gates its three legs on b23_last_lloss/b23_last_eloss). Win/dead
// exits above take precedence in the same round (losses recorded
// before the exits).
{ b23_survive_rounds > 0 and round >= b23_survive_rounds and lw_dead == 0:
    { b23_survive_rounds == 1:
        {""}**The charge carries you past your foe!**
    }
    { b23_survive_rounds > 1:
        {""}**You break away after {round} rounds!**
    }
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "survived"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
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
    ~ b23_win_rounds = round
    ~ b23_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b23_is_sun_prince() == 1 and b23_has_gm(KaiSurge) == 1 and b23_kai_ray_used == 0 and lw_end > 10 and b23_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b23_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b23_win_rounds = round
        ~ b23_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b23_win_rounds = round
        ~ b23_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    { foe_end <= threshold and lw_dead == 0:
        {""}**{name} falters at {foe_end} END. You break off the fight.**
        ~ b23_win_rounds = round
        ~ b23_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P3: character creation (B23 variable veteran; source-derived) ----------
// Source (frontmatter XHTML Dec 11, numbers/names only): gamerulz.htm
// (COMBAT SKILL RNT+25, ENDURANCE RNT+30; a completer of either or both
// previous adventures (Books 21-22) carries current scores + Special
// Items/Kai Weapon/Weapons/Backpack Items, and per completed adventure
// chooses +1 additional Grand Master Discipline and adds +1 CS /
// +2 END), discplnz.htm (rank by discipline count per levels order:
// Senior 5 / Superior 6 / Sentinel 7; Grand Weaponmastery Senior =
// proficiency with ONE weapon plus one additional distinct weapon per
// completed adventure while held, Bow RNT +5 when mastered; Curing
// +1/non-combat section capped 10/adventure), equipmnt.htm (Gold
// pouch RNT+20 cap 50 Gold Crowns = 200 Lune; select FIVE kit items,
// only two may be Weapons, in list order Quarterstaff/Bow/Quiver/
// Flute/Dagger/Sword/2 Meals/Rope/Laumspur/Axe; Kai Weapon choose
// 1-of-10 or RNT-generate, +5 base, situational higher bonus is the
// P5 named-triggers scope; caps Weapons 2/Pack 10/Special 12/
// Quiver 6), kainame.htm (create own name or Tables A/B generate),
// levels.htm (Senior/Superior/Sentinel order), imprvdsc.htm
// (Superior tier: Animal Mastery/Assimilance/Astrology/Herbmastery/
// Elementalism/Bardsmanship; Sentinel tier: Grand Weaponmastery/
// Grand Pathsmanship/Astrology/Herbmastery/Elementalism/
// Bardsmanship -- flags only per ruling D).
// Retained Kai+Magnakai x10 are all auto-proficient (wiz_reset
// repopulates the Retained list). Veteran paths are manual
// reconstruction (no cross-book save import in this engine):
// completions stage sets b23_wiz_completions (1 = one completed book
// (21 or 22), 2 = both), disc quota 5+completions, GWM distinct-
// weapon quota 1+completions, CS/END stepper bounds = creation
// ranges folded with +1/+2 per completion, b23_rank_sentinel = 1
// only at 2 completions, b23_visited_caeno = 1 iff Book 22 completed
// (sect1 veteran-memory leg). NO kit repick for veterans. Moonstone
// is NOT granted here and has no B23 setter (forced record at B22
// sect1, delivered at B22 sect350; carry-in excluded).
// Pouch conversion (ruling B): the internal pouch holds Lune units
// cap 200. New pouch = (RNT+20 Gold Crowns) x4 Lune via
// b23_gain_lune. Veteran carried Gold is stepped in Gold Crowns
// 0-50 (the denomination a B21/B22 completer knows from their own
// Action Chart), plus one fresh RNT+20 roll, capped at 50 Gold
// Crowns = 200 Lune and credited x4 with a capped-actual print.
// Pack cap: pack_cap=10 in new_character + b23_wiz_reset before any
// offer on either path.

VAR b23_undo1 = ()
VAR b23_undo2 = ()
VAR b23_undo3 = ()
VAR b23_undo4 = ()
VAR b23_undo5 = ()
VAR b23_undo6 = ()
VAR b23_undo7 = ()
VAR b23_undo8 = () // P3(B22): GM undo stack slot 8 (inert parity; B23 quotas are 5/6/7)
VAR b23_undo9 = () // P3(B22): GM undo stack slot 9 (inert parity; B23 quotas are 5/6/7)
VAR b23_undo10 = () // P3(B22): GM undo stack slot 10 (inert parity; B23 quotas are 5/6/7)
VAR b23_undo11 = () // P3(B22): GM undo stack slot 11 (inert parity; B23 quotas are 5/6/7)
VAR b23_gwm_undo1 = ()
VAR b23_gwm_undo2 = ()
VAR b23_gwm_undo3 = ()
VAR b23_gwm_undo4 = ()
VAR b23_gwm_undo5 = ()
VAR b23_gwm_undo6 = () // P3(B22): GWM undo stack slot 6 (inert parity; B23 GWM quotas are 1/2/3)
VAR b23_gwm_undo7 = () // P3(B22): GWM undo stack slot 7 (inert parity; B23 GWM quotas are 1/2/3)
VAR b23_gwm_undo8 = () // P3(B22): GWM undo stack slot 8 (inert parity; B23 GWM quotas are 1/2/3)
VAR b23_gwm_undo9 = () // P3(B22): GWM undo stack slot 9 (inert parity; B23 GWM quotas are 1/2/3)
VAR b23_pouch_rolled = 0 // P3(B23): veteran pouch conversion already printed (fresh roll remembered in b23_fresh_gc across Back loops, never re-rolled)
VAR b23_vet_pouch_raw = -1 // R3(B23): raw carried+fresh GC sum at last pouch conversion print (-1 = none printed; vet_pouch reprint key)
VAR b23_wiz_completions = 0 // P3(B23): veteran completions chosen (0 New / 1 one completed book / 2 both books); drives quotas + stepper bounds
VAR b23_disc_quota = 5 // P3(B23): GM discipline quota = 5 + completions (New 5 / Vet-1 6 / Vet-2 7)
VAR b23_gwm_quota = 1 // P3(B23): Grand Weaponmastery distinct-weapon quota = 1 + completions (New 1 / Vet-1 2 / Vet-2 3)
VAR b23_cs_min = 25 // P3(B23): CS stepper lower bound (creation 25-34 folded with +1 per completion)
VAR b23_cs_max = 34 // P3(B23): CS stepper upper bound
VAR b23_end_min = 30 // P3(B23): END stepper lower bound (creation 30-39 folded with +2 per completion)
VAR b23_end_max = 39 // P3(B23): END stepper upper bound
VAR b23_carried_gc = 0 // P3(B23): veteran carried Gold Crowns stepper 0-50 (GC-denominated; converted x4 Lune at pouch stage)
VAR b23_fresh_gc = 0 // P3(B23): veteran fresh pouch roll in Gold Crowns (RNT+20), rolled once and remembered

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b23_reset_gear() ===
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
~ b23_has_bow = 0
~ b23_arrows = 0
~ b23_arrows_saved = 0 // R2(B23): confiscation snapshot reset
~ b23_kai_weapon = "" // P3(B22): gear reset (Kai Weapon picked after kit; Restart clears)
~ b23_kai_weapon_type = "" // P3(B22): gear reset (see above)
~ b23_has_quiver = 0
~ b23_has_onyx_key = 0
~ b23_has_green_gem = 0
~ b23_has_platinum_amulet = 0
~ b23_has_power_spike = 0
~ b23_has_korlinium = 0
~ b23_has_dessi = 0
~ b23_has_vashna = 0
~ b23_has_helshezag = 0
~ b23_has_silver_bow = 0
~ b23_has_silver_bracers = 0
~ b23_has_jewelled_mace = 0
~ b23_has_kagonite = 0
~ b23_has_rope = 0
~ b23_has_sabito = 0
~ b23_has_stone_bowl = 0
~ b23_has_crystal_tiara = 0
~ b23_has_coil_rope = 0
~ b23_has_small_sack = 0
~ b23_has_spyglass = 0
~ b23_has_iron_key = 0
~ b23_has_talisman_of_ishir = 0
~ b23_has_matho_potion = 0
~ b23_has_oede = 0
~ b23_has_tinderbox = 0
~ b23_has_blanket = 0
~ b23_has_boar_whip = 0
~ b23_has_hammer = 0
~ b23_has_lantern = 0
~ b23_has_mirror = 0
~ b23_has_tobacco = 0
~ b23_has_military_pass = 0
~ b23_has_map_palmyrion = 0
~ b23_has_flask_of_aquas = 0
~ b23_has_sun_crystal = 0
~ b23_has_silver_seal = 0
~ b23_has_helmet = 0
~ b23_has_breastplate = 0
~ b23_has_naphtha_bomb = 0
~ b23_has_platinum_ingot = 0
~ b23_has_iron_disc = 0
~ b23_has_bronze_disc = 0
~ b23_has_ruby_ring = 0
~ b23_has_gold_cup = 0
~ b23_has_black_clasp = 0
~ b23_has_wolfs_bane_amulet = 0
~ b23_has_tome_of_darkness = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_has_kunae_ring = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_has_nzapok_amulet = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_has_scarab_wingless_dragon = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_has_blue_diamond = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_has_shamath_potion = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_has_muntaag_honey = 0 // P3(B22): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_has_moonstone = 0 // P2(B23): reset (inert parity; 0 setters)
~ b23_has_temujun_ring = 0 // P3(B23): reset (veteran-carry setter)
~ b23_has_iron_skull = 0 // P3(B23): reset (veteran-carry setter)
~ b23_has_siyen_crown = 0 // P3(B23): reset (veteran-carry setter)
~ b23_has_kutyan_emerald = 0 // P3(B23): reset (veteran-carry setter)
~ b23_has_hourglass = 0 // P2(B23): reset (inert parity)
~ b23_has_scented_oil = 0 // P2(B23): reset (inert parity)
~ b23_has_candles = 0 // P2(B23): reset (inert parity)
~ b23_has_slippers = 0 // P2(B23): reset (inert parity)
~ b23_has_copper_cup = 0 // P2(B23): reset (inert parity)
~ b23_has_lyre = 0 // P2(B23): reset (inert parity)
~ b23_has_chalk_ball = 0 // P2(B23): reset (inert parity)
~ b23_has_flute = 0 // P2(B23): reset (kit setter P3)
~ b23_has_mustow = 0 // P2(B23): reset (inert parity)
~ b23_has_sebaris = 0 // P2(B23): reset (inert parity)
~ b23_has_gallowbrush = 0 // P2(B23): reset (inert parity)
~ b23_has_alether = 0 // P2(B23): reset (shop sect166)
~ b23_alether_active = 0 // P5(B23): reset (Alether drink hook)
~ b23_kai_named_delta = 0 // P5(B23): reset
~ b23_combat_cs_mod = 0 // P5(B23): reset
~ b23_survive_rounds = 0 // P5(B23): reset
~ b23_cs_mod_value = 0 // P5(B23): reset
~ b23_cs_mod_from_round = 0 // P5(B23): reset
~ b23_cs_mod_to_round = 0 // P5(B23): reset
~ b23_last_lloss = 0 // P5(B23): reset
~ b23_last_eloss = 0 // P5(B23): reset
~ b23_cowana = 0 // P2(B23): reset (inert parity)
~ b23_bow_confiscated = 0 // P2(B23): reset (inert parity)
~ b23_haggle7 = 0 // P2(B23): reset (inert parity)
~ b23_has_astrology = 0 // P2(B23): reset (wizard P3)
~ b23_has_herbmastery = 0 // P2(B23): reset (wizard P3)
~ b23_has_elementalism = 0 // P2(B23): reset (wizard P3)
~ b23_has_bardsmanship = 0 // P2(B23): reset (wizard P3)
~ b23_has_skarn_ska = 0 // P3(B23): clone-parity toggle reset (0 B23 sect setters; inert)
~ b23_undead_foe = 0
~ b23_lost_item = ""
~ b23_last_starve = 3
~ b23_has_silver_clasp = 0 // P2(B22): reset
~ b23_has_leonghi_scroll = 0 // P2(B22): reset
~ b23_has_emerald_medallion = 0 // P2(B22): reset
~ b23_has_seota_dust = 0 // P2(B22): reset
~ b23_has_talisman_defiance = 0 // P2(B22): reset
~ b23_has_eye_lhaz = 0 // P2(B22): reset
~ b23_has_crystal_prism = 0 // P2(B22): reset
~ b23_has_steel_flask = 0 // P2(B22): reset
~ b23_has_pewter_goblet = 0 // P2(B22): reset
~ b23_has_quill_pen = 0 // P2(B22): reset
~ b23_has_pot_of_ink = 0 // P2(B22): reset
~ b23_has_whip = 0 // P2(B22): reset
~ b23_has_nhang_doll = 0 // P2(B22): reset
~ b23_has_scava = 0 // P2(B22): reset
~ b23_liera = 0 // P2(B22): reset
~ b23_gear_confiscated = 0 // P2(B23): reset
~ b23_all_confiscated = 0 // B22-clone inert parity reset
~ b23_gold_confiscated = 0 // B22-clone inert parity reset
~ b23_weapons_confiscated = 0 // B22-clone inert parity reset
~ b23_bribe_gc = 0 // P2(B23): reset
~ b23_torqs = 0 // P2(B23): reset
~ b23_has_jewelled_knife = 0 // P2(B23): reset
~ b23_has_silver_signet_ring = 0 // P2(B23): reset
~ b23_has_rice_wine = 0 // P2(B23): reset
~ b23_has_ivory_comb = 0 // P2(B23): reset
~ b23_has_tehda_key = 0 // P2(B23): reset
~ b23_has_ticket = 0 // P2(B23): reset
~ b23_has_scroll = 0 // P2(B23): reset
~ b23_has_stone_dagger = 0 // P2(B23): reset
~ b23_has_golden_horn = 0 // P2(B23): reset (treasure sect288)
~ b23_has_jewelled_tankard = 0 // P2(B23): reset (treasure sect288)
~ b23_has_seal = 0 // P2(B23): reset (treasure sect288)
~ b23_took_ren4 = 0 // R1(B23): reset
~ b23_took_ren132 = 0 // R1(B23): reset
~ b23_took_ren246 = 0 // R1(B23): reset
~ b23_took_ren325 = 0 // R1(B23): reset
~ b23_took_meal132 = 0 // R1(B23): reset
~ b23_took_meal325 = 0 // R1(B23): reset
~ b23_took_laum246 = 0 // R1(B23): reset
~ b23_exch37_left = 0 // R1(B23): reset
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b23_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b23_gwm = ()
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
~ b23_undo1 = ()
~ b23_undo2 = ()
~ b23_undo3 = ()
~ b23_undo4 = ()
~ b23_undo5 = ()
~ b23_undo6 = ()
~ b23_undo7 = ()
~ b23_undo8 = ()
~ b23_undo9 = ()
~ b23_undo10 = ()
~ b23_undo11 = () // P3(B22): GM undo slot 11 (Veteran pick 11)
~ b23_gwm_undo1 = ()
~ b23_gwm_undo2 = ()
~ b23_gwm_undo3 = ()
~ b23_gwm_undo4 = ()
~ b23_gwm_undo5 = ()
~ b23_gwm_undo6 = ()
~ b23_gwm_undo7 = ()
~ b23_gwm_undo8 = ()
~ b23_gwm_undo9 = () // P3(B22): GWM undo slot 9 (Veteran pick 9)
~ b23_pouch_rolled = 0
~ b23_vet_pouch_raw = -1
~ b23_visited_bisutan = 0 // P3(B23): creation reset (inert parity; veteran builder never sets it)
~ b23_visited_caeno = 0 // P3(B23): creation reset (veteran builder sets iff Book 22 completed)
~ b23_wiz_completions = 0 // P3(B23): creation reset (New path; veteran completions stage overwrites before any quota divert)
~ b23_disc_quota = 5 // P3(B23): creation reset (quota = 5 + completions)
~ b23_gwm_quota = 1 // P3(B23): creation reset (quota = 1 + completions)
~ b23_cs_min = 25 // P3(B23): creation reset (New bounds; veteran stage folds per-completion excess)
~ b23_cs_max = 34
~ b23_end_min = 30
~ b23_end_max = 39
~ b23_carried_gc = 0 // P3(B23): creation reset (veteran carried-Gold stepper)
~ b23_fresh_gc = 0 // P3(B23): creation reset (fresh pouch roll not yet rolled)
~ gold = 0 // P3(B23): creation reset (stale-pouch clear; entry rolls/conversions credit from 0, assign-over)
~ b23_rank_sentinel = 0 // P2(B23): creation reset (P3 veteran builder sets 1 for Sentinel path)
~ b23_imp_animal_mastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b23_imp_assimilance = 0 // P3(B22): creation reset (sync sets flags-only)
~ b23_imp_astrology = 0 // P3(B22): creation reset (sync sets flags-only)
~ b23_imp_herbmastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b23_imp_elementalism = 0 // P3(B22): creation reset (sync sets flags-only)
~ b23_imp_bardsmanship = 0 // P3(B23): creation reset (sync sets flags-only)
~ b23_imp_grand_weaponmastery = 0 // P3(B23): creation reset (sync sets flags-only)
~ b23_imp_grand_pathsmanship = 0 // P3(B23): creation reset (sync sets flags-only)
~ b23_psi_immune = 0
~ b23_kai_immune = 0
~ b23_ray_only = 0
~ b23_allbutkai_immune = 0
~ b23_alether_active = 0 // P5(B23): Alether active reset
~ b23_kai_named_delta = 0 // P5(B23): creation reset
~ b23_combat_cs_mod = 0 // P5(B23): creation reset
~ b23_survive_rounds = 0 // P5(B23): creation reset
~ b23_cs_mod_value = 0 // P5(B23): creation reset
~ b23_cs_mod_from_round = 0 // P5(B23): creation reset
~ b23_cs_mod_to_round = 0 // P5(B23): creation reset
~ b23_last_lloss = 0 // P5(B23): creation reset
~ b23_last_eloss = 0 // P5(B23): creation reset
~ b23_kai_ray_used = 0
~ b23_force_unarmed = 0
~ b23_unarmed_rounds = 0
~ b23_win_rounds = 0
~ b23_kai_surge = 0
~ b23_kai_bonus = 8
~ b23_deliverance_used = 0
~ b23_curing_used = 0 // P3(B22): Curing cap accumulator (creation-only reset; capped tick fn)
~ b23_kai_name = "" // P3(B22): Kai name reset (creation-only; finish_kit gear reset keeps it)
~ b23_psychic_double = 0
~ b23_guardian_double = 0
~ b23_kai_half = 0
~ b23_flat_lloss = 0
~ b23_somm_barred = 0
~ b23_twohand_gate = 0
~ b23_undead_double = 0
~ b23_undead_foe = 0
~ b23_spike_dagger = 0
~ b23_ignore_rounds = 0
~ b23_kai_cost = 1
~ b23_tagazin_margin = 0 // P3: clone VAR reset (0 B23 setters; clone parity)
~ b23_capped_lw_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b23_capped_foe_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ v10_red = 0 // P3(B22): toolkit vestigial VAR reset (0 B23 setters)
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b23_reset_gear()
~ return 1

// P3(B22): sync P2 new-discipline gate toggles from grand_master (the P2
// sect gates read b23_has_astrology/herbmastery/elementalism/
// bardsmanship). Called on every pick-loop entry, at review, and in
// finish_kit (b23_reset_gear clears the toggles, disciplines survive).
=== function b23_sync_new_discs() ===
{ grand_master ? Astrology:
    ~ b23_has_astrology = 1
- else:
    ~ b23_has_astrology = 0
}
{ grand_master ? Herbmastery:
    ~ b23_has_herbmastery = 1
- else:
    ~ b23_has_herbmastery = 0
}
{ grand_master ? Elementalism:
    ~ b23_has_elementalism = 1
- else:
    ~ b23_has_elementalism = 0
}
{ grand_master ? Bardsmanship:
    ~ b23_has_bardsmanship = 1
- else:
    ~ b23_has_bardsmanship = 0
}
// P3(B23): improved-discipline flags only (ruling D; imprvdsc.htm).
// Superior tier (Animal Mastery, Assimilance, Astrology,
// Herbmastery, Elementalism, Bardsmanship): flag = any veteran path
// (1-completion veteran IS Superior; 2-completion veteran attained
// Superior en route to Sentinel, cumulative) AND the base discipline
// picked. Sentinel tier (Grand Weaponmastery, Grand Pathsmanship,
// Astrology, Herbmastery, Elementalism, Bardsmanship): the four
// both-tier disciplines are already flagged above, so only the two
// Sentinel-only flags below are added, gated on
// b23_rank_sentinel == 1. Flags only: no B23 sect or combat reader
// consumes any imp_* flag (asserted in enrich_p3).
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b23_imp_animal_mastery = 1
- else:
    ~ b23_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b23_imp_assimilance = 1
- else:
    ~ b23_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b23_imp_astrology = 1
- else:
    ~ b23_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b23_imp_herbmastery = 1
- else:
    ~ b23_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b23_imp_elementalism = 1
- else:
    ~ b23_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b23_imp_bardsmanship = 1
- else:
    ~ b23_imp_bardsmanship = 0
}
// P3(B23): Sentinel-tier-only improved flags (imprvdsc.htm Sentinel
// list minus the four both-tier disciplines flagged above).
{ b23_rank_sentinel == 1 and grand_master ? GrandWeaponmastery:
    ~ b23_imp_grand_weaponmastery = 1
- else:
    ~ b23_imp_grand_weaponmastery = 0
}
{ b23_rank_sentinel == 1 and grand_master ? GrandPathsmanship:
    ~ b23_imp_grand_pathsmanship = 1
- else:
    ~ b23_imp_grand_pathsmanship = 0
}
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b23_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b23_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b23_undo1 = d
}
{ n == 1:
    ~ b23_undo2 = d
}
{ n == 2:
    ~ b23_undo3 = d
}
{ n == 3:
    ~ b23_undo4 = d
}
{ n == 4:
    ~ b23_undo5 = d
}
{ n == 5:
    ~ b23_undo6 = d
}
{ n == 6:
    ~ b23_undo7 = d
}
{ n == 7:
    ~ b23_undo8 = d
}
{ n == 8:
    ~ b23_undo9 = d
}
{ n == 9:
    ~ b23_undo10 = d
}
{ n == 10:
    ~ b23_undo11 = d
}
~ grand_master += d
->->

=== b23_undo_gm ===
// R1: lower branches also clear higher slots (GWM-undo parity; defensive).
~ temp n = LIST_COUNT(grand_master)
{ n == 11:
    ~ grand_master -= b23_undo11
    ~ b23_undo11 = ()
}
{ n == 10:
    ~ grand_master -= b23_undo10
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 9:
    ~ grand_master -= b23_undo9
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 8:
    ~ grand_master -= b23_undo8
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 7:
    ~ grand_master -= b23_undo7
    ~ b23_undo7 = ()
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 6:
    ~ grand_master -= b23_undo6
    ~ b23_undo6 = ()
    ~ b23_undo7 = ()
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 5:
    ~ grand_master -= b23_undo5
    ~ b23_undo5 = ()
    ~ b23_undo6 = ()
    ~ b23_undo7 = ()
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 4:
    ~ grand_master -= b23_undo4
    ~ b23_undo4 = ()
    ~ b23_undo5 = ()
    ~ b23_undo6 = ()
    ~ b23_undo7 = ()
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 3:
    ~ grand_master -= b23_undo3
    ~ b23_undo3 = ()
    ~ b23_undo4 = ()
    ~ b23_undo5 = ()
    ~ b23_undo6 = ()
    ~ b23_undo7 = ()
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 2:
    ~ grand_master -= b23_undo2
    ~ b23_undo2 = ()
    ~ b23_undo3 = ()
    ~ b23_undo4 = ()
    ~ b23_undo5 = ()
    ~ b23_undo6 = ()
    ~ b23_undo7 = ()
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
{ n == 1:
    ~ grand_master -= b23_undo1
    ~ b23_undo1 = ()
    ~ b23_undo2 = ()
    ~ b23_undo3 = ()
    ~ b23_undo4 = ()
    ~ b23_undo5 = ()
    ~ b23_undo6 = ()
    ~ b23_undo7 = ()
    ~ b23_undo8 = ()
    ~ b23_undo9 = ()
    ~ b23_undo10 = ()
    ~ b23_undo11 = ()
}
->->

=== function b23_gwm_can_undo(quota) ===
{ LIST_COUNT(b23_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b23_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b23_gwm_learn(w) ===
~ temp n = LIST_COUNT(b23_gwm)
{ n == 0:
    ~ b23_gwm_undo1 = w
}
{ n == 1:
    ~ b23_gwm_undo2 = w
}
{ n == 2:
    ~ b23_gwm_undo3 = w
}
{ n == 3:
    ~ b23_gwm_undo4 = w
}
{ n == 4:
    ~ b23_gwm_undo5 = w
}
{ n == 5:
    ~ b23_gwm_undo6 = w
}
{ n == 6:
    ~ b23_gwm_undo7 = w
}
{ n == 7:
    ~ b23_gwm_undo8 = w
}
{ n == 8:
    ~ b23_gwm_undo9 = w
}
~ b23_gwm += w
->->

=== b23_gwm_undo ===
~ temp n = LIST_COUNT(b23_gwm)
{ n == 9:
    ~ b23_gwm -= b23_gwm_undo9
    ~ b23_gwm_undo9 = ()
}
{ n == 8:
    ~ b23_gwm -= b23_gwm_undo8
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ n == 7:
    ~ b23_gwm -= b23_gwm_undo7
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ n == 6:
    ~ b23_gwm -= b23_gwm_undo6
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ n == 5:
    ~ b23_gwm -= b23_gwm_undo5
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ n == 4:
    ~ b23_gwm -= b23_gwm_undo4
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ n == 3:
    ~ b23_gwm -= b23_gwm_undo3
    ~ b23_gwm_undo3 = ()
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ n == 2:
    ~ b23_gwm -= b23_gwm_undo2
    ~ b23_gwm_undo2 = ()
    ~ b23_gwm_undo3 = ()
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ n == 1:
    ~ b23_gwm -= b23_gwm_undo1
    ~ b23_gwm_undo1 = ()
    ~ b23_gwm_undo2 = ()
    ~ b23_gwm_undo3 = ()
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
->->

=== function b23_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b23_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b23_has_bow + b23_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b23_can_take_bow() ===
{ b23_bow_held() == 1:
    ~ return 0
}
{ b23_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// P3(B22): Senior/Veteran dispatcher. Pack cap 10 is set here and again
// in b23_wiz_reset before any pack offer on either path.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero, or Veteran hero from a completed Book 21 and/or Book 22?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->


// Veteran: manual reconstruction of a completer of Book 21 and/or
// Book 22 (no cross-book save import exists in this engine -- each
// book is a standalone Ink compile, so the veteran records their
// completed character here; B22 veteran pattern parameterized by
// completions per ruling A): completions stage first (Book 21 only /
// Book 22 only = 1 completion, both = 2), CS stepper = creation
// 25-34 folded with +1 per completion, END stepper = creation
// 30-39 folded with +2 per completion, carried Gold Crowns stepper
// 0-50 plus one fresh pouch roll RNT+20 capped at 50 Gold Crowns =
// 200 Lune (x4 conversion), disciplines quota 5+completions (any-N
// manual reconstruction), GWM distinct-weapon quota 1+completions
// when held, carried Kai Weapon picker (already possessed -- picker
// only, no random generate), Weapons picker <=2 + Bow/Quiver,
// pocket Specials Yes/No (B21-vintage Temujun Ring/Iron Skull/Siyen
// Crown/Kutyan Emerald + B22-vintage Silver Clasp/Emerald Medallion/
// Seota Dust/Talisman of Defiance/Eye of Lhaz/Crystal Prism;
// Moonstone excluded -- delivered at B22 sect350, never offered
// here), Pack Rope/Flute/Laumspur-1-dose/Meals stepper. NO kit
// repick. NO Sommerswerd/Platinum steps (series reset). Rank:
// 1 completion = Superior (6 discs), 2 completions = Sentinel
// (7 discs, b23_rank_sentinel = 1 set only there); Caeno flag set
// iff Book 22 completed (sect1 veteran-memory leg).
=== veteran_character ===
~ b23_wiz_reset()
~ veteran_mode = 1
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_completions
- (vet_completions)
{""}**Veteran: which previous New Order adventure(s) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Both completions: Sentinel rank (7 Disciplines).**
+ [Completed Book 21 only] **Completed Book 21 only** ->
    ~ b23_wiz_completions = 1
    ~ b23_disc_quota = 6
    ~ b23_gwm_quota = 2
    ~ b23_cs_min = 26
    ~ b23_cs_max = 35
    ~ b23_end_min = 32
    ~ b23_end_max = 41
    ~ b23_rank_sentinel = 0
    ~ b23_visited_caeno = 0
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    -> vet_cs
+ [Completed Book 22 only] **Completed Book 22 only** ->
    ~ b23_wiz_completions = 1
    ~ b23_disc_quota = 6
    ~ b23_gwm_quota = 2
    ~ b23_cs_min = 26
    ~ b23_cs_max = 35
    ~ b23_end_min = 32
    ~ b23_end_max = 41
    ~ b23_rank_sentinel = 0
    ~ b23_visited_caeno = 1
    ~ lw_cs = 26
    ~ lw_end_max = 32
    ~ lw_end = 32
    -> vet_cs
+ [Completed both Books 21 and 22] **Completed both Books 21 and 22** ->
    ~ b23_wiz_completions = 2
    ~ b23_disc_quota = 7
    ~ b23_gwm_quota = 3
    ~ b23_cs_min = 27
    ~ b23_cs_max = 36
    ~ b23_end_min = 34
    ~ b23_end_max = 43
    ~ b23_rank_sentinel = 1
    ~ b23_visited_caeno = 1
    ~ lw_cs = 27
    ~ lw_end_max = 34
    ~ lw_end = 34
    -> vet_cs
+ [Back to path] **Back to path** -> choose_path
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} ({b23_cs_min}-{b23_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < b23_cs_min:
        ~ lw_cs = b23_cs_min
    }
    { lw_cs > b23_cs_max:
        ~ lw_cs = b23_cs_max
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < b23_cs_min:
        ~ lw_cs = b23_cs_min
    }
    { lw_cs > b23_cs_max:
        ~ lw_cs = b23_cs_max
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < b23_cs_min:
        ~ lw_cs = b23_cs_min
    }
    { lw_cs > b23_cs_max:
        ~ lw_cs = b23_cs_max
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < b23_cs_min:
        ~ lw_cs = b23_cs_min
    }
    { lw_cs > b23_cs_max:
        ~ lw_cs = b23_cs_max
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} ({b23_end_min}-{b23_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < b23_end_min:
        ~ lw_end_max = b23_end_min
    }
    { lw_end_max > b23_end_max:
        ~ lw_end_max = b23_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < b23_end_min:
        ~ lw_end_max = b23_end_min
    }
    { lw_end_max > b23_end_max:
        ~ lw_end_max = b23_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < b23_end_min:
        ~ lw_end_max = b23_end_min
    }
    { lw_end_max > b23_end_max:
        ~ lw_end_max = b23_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < b23_end_min:
        ~ lw_end_max = b23_end_min
    }
    { lw_end_max > b23_end_max:
        ~ lw_end_max = b23_end_max
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold Crowns {b23_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at 50 Gold Crowns and converted at 1 Gold Crown = 4 Lune into the 200-Lune pouch.)**
+ [Gold -5] **Gold -5** ->
    ~ b23_carried_gc = b23_carried_gc - 5
    { b23_carried_gc < 0:
        ~ b23_carried_gc = 0
    }
    { b23_carried_gc > 50:
        ~ b23_carried_gc = 50
    }
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ b23_carried_gc = b23_carried_gc - 1
    { b23_carried_gc < 0:
        ~ b23_carried_gc = 0
    }
    { b23_carried_gc > 50:
        ~ b23_carried_gc = 50
    }
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ b23_carried_gc = b23_carried_gc + 1
    { b23_carried_gc < 0:
        ~ b23_carried_gc = 0
    }
    { b23_carried_gc > 50:
        ~ b23_carried_gc = 50
    }
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ b23_carried_gc = b23_carried_gc + 5
    { b23_carried_gc < 0:
        ~ b23_carried_gc = 0
    }
    { b23_carried_gc > 50:
        ~ b23_carried_gc = 50
    }
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
{ b23_fresh_gc == 0:
    ~ b23_fresh_gc = roll_rnt() + 20
}
~ gold = 0
~ temp total_gc_vet = b23_carried_gc + b23_fresh_gc
{ total_gc_vet > 50:
    ~ total_gc_vet = 50
}
~ temp lune_gain_vet = b23_gain_lune(total_gc_vet * 4)
// R2(B23)+R3: reprint whenever the raw carried+fresh Gold Crowns differ
// from the last printed split (R2 keyed on the capped Lune total, which
// misses carried changes above the 50-GC cap -- totals were always
// correct, only the printed breakdown could go stale; unchanged
// re-entries stay silent).
{ (b23_carried_gc + b23_fresh_gc) != b23_vet_pouch_raw:
    ~ b23_vet_pouch_raw = b23_carried_gc + b23_fresh_gc
    ~ b23_pouch_rolled = 1
    {""}**Pouch +{lune_gain_vet} Lune (carried {b23_carried_gc} Gold Crowns + fresh roll {b23_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns, converted at 1 Gold Crown = 4 Lune; Belt Pouch {gold}/200 Lune).**
}
-> vet_disc
- (vet_disc)
~ b23_sync_new_discs()
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern). R1: clear BEFORE the quota divert (was skipped at quota).
{ b23_has_gm(GrandWeaponmastery) == 0:
    ~ b23_gwm = ()
    ~ b23_gwm_undo1 = ()
    ~ b23_gwm_undo2 = ()
    ~ b23_gwm_undo3 = ()
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= b23_disc_quota:
    -> vet_disc_review
}
{""}**Veteran: choose {b23_disc_quota} Grand Master Disciplines (5 carried + {b23_wiz_completions} new, one per completed adventure). ({b23_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
{ b23_rank_sentinel == 1:
    {""}**Rank Kai Grand Master Sentinel.**
- else:
    {""}**Rank Kai Grand Master Superior.**
}
+ { page == 0 and not b23_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b23_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b23_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b23_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b23_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b23_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b23_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b23_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b23_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b23_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b23_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b23_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b23_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b23_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b23_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b23_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b23_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b23_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b23_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b23_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b23_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b23_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b23_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b23_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b23_has_gm(Astrology) } [Astrology] **Astrology** -> b23_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b23_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b23_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b23_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b23_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b23_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b23_learn_gm(Bardsmanship) -> vet_disc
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
+ { b23_gm_can_undo(b23_disc_quota) == 1 } [Undo last] **Undo last** -> b23_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b23_sync_new_discs()
{ b23_rank_sentinel == 1:
    {""}**Picked {b23_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**
- else:
    {""}**Picked {b23_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**
}
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b23_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b23_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b23_gwm = ()
    ~ b23_gwm_undo1 = ()
    ~ b23_gwm_undo2 = ()
    ~ b23_gwm_undo3 = ()
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b23_gwm) >= b23_gwm_quota:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose {b23_gwm_quota} weapons (1 Senior mastery + {b23_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b23_gwm_quota - LIST_COUNT(b23_gwm)} left.) Picked: {b23_gwm}.**
+ { wm_page == 0 and not (b23_gwm ? GWM_Axe) } [Axe] **Axe** -> b23_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_Sword) } [Sword] **Sword** -> b23_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b23_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b23_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_Mace) } [Mace] **Mace** -> b23_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b23_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Spear) } [Spear] **Spear** -> b23_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b23_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b23_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b23_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b23_gwm_can_undo(b23_gwm_quota) == 1 } [Undo last] **Undo last** -> b23_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery {b23_gwm_quota}: {b23_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b23_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b23_kai_weapon = "Spawnsmite"
    ~ b23_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b23_kai_weapon = "Alema"
    ~ b23_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b23_kai_weapon = "Magnara"
    ~ b23_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b23_kai_weapon = "Sunstrike"
    ~ b23_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b23_kai_weapon = "Kaistar"
    ~ b23_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b23_kai_weapon = "Valiance"
    ~ b23_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b23_kai_weapon = "Ulnarias"
    ~ b23_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b23_kai_weapon = "Raumas"
    ~ b23_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b23_kai_weapon = "Illuminatus"
    ~ b23_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b23_kai_weapon = "Firefall"
    ~ b23_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b23_kai_weapon_type} {b23_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b23_kai_weapon = ""
    ~ b23_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b23_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b23_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b23_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b23_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b23_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b23_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b23_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b23_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b23_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b23_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b23_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b23_has_bow == 1 or b23_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b23_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b23_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b23_has_quiver = 1
    ~ b23_arrows = 6
    -> vet_sp_temujun
+ [No Quiver] **No Quiver** ->
    ~ b23_has_quiver = 0
    ~ b23_arrows = 0
    -> vet_sp_temujun
+ [Back] **Back** -> vet_bow
- (vet_sp_temujun)
{""}**Veteran: carry Temujun's Ring? (Special Item)**
+ [Yes Temujun's Ring] **Yes Temujun's Ring** ->
    ~ b23_has_temujun_ring = 1
    -> vet_sp_ironskull
+ [No Temujun's Ring] **No Temujun's Ring** ->
    ~ b23_has_temujun_ring = 0
    -> vet_sp_ironskull
+ [Back] **Back** -> vet_quiver
- (vet_sp_ironskull)
{""}**Veteran: carry Iron Skull? (Special Item)**
+ [Yes Iron Skull] **Yes Iron Skull** ->
    ~ b23_has_iron_skull = 1
    -> vet_sp_siyen
+ [No Iron Skull] **No Iron Skull** ->
    ~ b23_has_iron_skull = 0
    -> vet_sp_siyen
+ [Back] **Back** -> vet_sp_temujun
- (vet_sp_siyen)
{""}**Veteran: carry Siyen Crown? (Special Item)**
+ [Yes Siyen Crown] **Yes Siyen Crown** ->
    ~ b23_has_siyen_crown = 1
    -> vet_sp_kutyan
+ [No Siyen Crown] **No Siyen Crown** ->
    ~ b23_has_siyen_crown = 0
    -> vet_sp_kutyan
+ [Back] **Back** -> vet_sp_ironskull
- (vet_sp_kutyan)
{""}**Veteran: carry Kutyan Emerald? (Special Item)**
+ [Yes Kutyan Emerald] **Yes Kutyan Emerald** ->
    ~ b23_has_kutyan_emerald = 1
    -> vet_sp_silverclasp
+ [No Kutyan Emerald] **No Kutyan Emerald** ->
    ~ b23_has_kutyan_emerald = 0
    -> vet_sp_silverclasp
+ [Back] **Back** -> vet_sp_siyen
- (vet_sp_silverclasp)
{""}**Veteran: carry Silver Clasp? (Special Item)**
+ [Yes Silver Clasp] **Yes Silver Clasp** ->
    ~ b23_has_silver_clasp = 1
    -> vet_sp_emerald
+ [No Silver Clasp] **No Silver Clasp** ->
    ~ b23_has_silver_clasp = 0
    -> vet_sp_emerald
+ [Back] **Back** -> vet_sp_kutyan
- (vet_sp_emerald)
{""}**Veteran: carry Emerald Medallion? (Special Item)**
+ [Yes Emerald Medallion] **Yes Emerald Medallion** ->
    ~ b23_has_emerald_medallion = 1
    -> vet_sp_seota
+ [No Emerald Medallion] **No Emerald Medallion** ->
    ~ b23_has_emerald_medallion = 0
    -> vet_sp_seota
+ [Back] **Back** -> vet_sp_silverclasp
- (vet_sp_seota)
{""}**Veteran: carry Pouch of Seota Dust? (Special Item)**
+ [Yes Seota Dust] **Yes Seota Dust** ->
    ~ b23_has_seota_dust = 1
    -> vet_sp_talisman
+ [No Seota Dust] **No Seota Dust** ->
    ~ b23_has_seota_dust = 0
    -> vet_sp_talisman
+ [Back] **Back** -> vet_sp_emerald
- (vet_sp_talisman)
{""}**Veteran: carry Talisman of Defiance? (Special Item)**
+ [Yes Talisman of Defiance] **Yes Talisman of Defiance** ->
    ~ b23_has_talisman_defiance = 1
    -> vet_sp_eye
+ [No Talisman of Defiance] **No Talisman of Defiance** ->
    ~ b23_has_talisman_defiance = 0
    -> vet_sp_eye
+ [Back] **Back** -> vet_sp_seota
- (vet_sp_eye)
{""}**Veteran: carry Eye of Lhaz? (Special Item)**
+ [Yes Eye of Lhaz] **Yes Eye of Lhaz** ->
    ~ b23_has_eye_lhaz = 1
    -> vet_sp_crystal
+ [No Eye of Lhaz] **No Eye of Lhaz** ->
    ~ b23_has_eye_lhaz = 0
    -> vet_sp_crystal
+ [Back] **Back** -> vet_sp_talisman
- (vet_sp_crystal)
{""}**Veteran: carry Crystal Prism? (Special Item)**
+ [Yes Crystal Prism] **Yes Crystal Prism** ->
    ~ b23_has_crystal_prism = 1
    -> vet_pack_rope
+ [No Crystal Prism] **No Crystal Prism** ->
    ~ b23_has_crystal_prism = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_eye
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b23_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b23_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b23_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_sp_crystal
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b23_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b23_has_flute = 1
    -> vet_pack_laumspur
+ [No Flute] **No Flute** ->
    ~ b23_has_flute = 0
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
~ b23_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b23_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b23_bow_held() == 1 and b23_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b23_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} Lune, Weapons {weapons}. Bow {b23_has_bow}. Arrows {b23_arrows}. Kai Weapon {b23_kai_weapon_type} {b23_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b23_special_count()} incl. toggles). Flute {b23_has_flute}.**
{ b23_rank_sentinel == 1:
    {""}**Rank Kai Grand Master Sentinel.**
- else:
    {""}**Rank Kai Grand Master Superior.**
}
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b23_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b23_special_count()} incl. toggles), Weapons {weapons}, Bow {b23_has_bow}, Arrows {b23_arrows}. Laumspur doses {laumspur}. Flute {b23_has_flute}. Kai Weapon {b23_kai_weapon_type} {b23_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} Lune.**
{""}**Improved disciplines recorded (flags only, no mechanical effects): Superior tier Animal Mastery {b23_imp_animal_mastery}, Assimilance {b23_imp_assimilance}; Astrology {b23_imp_astrology}, Herbmastery {b23_imp_herbmastery}, Elementalism {b23_imp_elementalism}, Bardsmanship {b23_imp_bardsmanship} (both tiers); Sentinel tier Grand Weaponmastery {b23_imp_grand_weaponmastery}, Grand Pathsmanship {b23_imp_grand_pathsmanship}.**
{ b23_rank_sentinel == 1:
    {""}**Rank Kai Grand Master Sentinel.**
- else:
    {""}**Rank Kai Grand Master Superior.**
}
->->

// P3(B23): Senior creation in print order (gamerulz stats ->
// discplnz 5-of-16 -> GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo quota
// helpers are count-based (b23_gm_can_undo(quota)); slots above the New
// quotas (GM 5 / GWM 1) stay declared+reset and serve the Veteran
// quotas (GM 5+completions / GWM 1+completions) on that path. Pouch:
// (roll_rnt() + 20) Gold Crowns converted x4 to Lune via
// b23_gain_lune from gold = 0 (entry + reroll assign-over).
=== new_character_new ===
~ b23_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = 0
~ b23_gain_lune((roll_rnt() + 20) * 4)
~ temp page = 0
~ temp wm_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
~ temp kai_page = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Lune (your rolled Gold Crowns converted at 1 Gold Crown = 4 Lune; maximum 200 Lune). Rank Kai Grand Master Senior.**
+ [Back to path] **Back to path** -> choose_path
+ [Keep stats] **Keep stats** -> name_stage
+ [Reroll stats] **Reroll stats** ->
    ~ lw_cs = roll_rnt() + 25
    ~ lw_end_max = roll_rnt() + 30
    ~ lw_end = lw_end_max
    ~ gold = 0
    ~ b23_gain_lune((roll_rnt() + 20) * 4)
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b23_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b23_kai_name = ""
{ kai_name_pre == 0:
    ~ b23_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b23_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b23_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b23_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b23_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b23_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b23_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b23_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b23_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b23_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b23_kai_name = b23_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b23_kai_name = b23_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b23_kai_name = b23_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b23_kai_name = b23_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b23_kai_name = b23_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b23_kai_name = b23_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b23_kai_name = b23_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b23_kai_name = b23_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b23_kai_name = b23_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b23_kai_name = b23_kai_name + "Shield"
}
{""}**Your Kai name is {b23_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b23_kai_name = "your own Kai name"
    -> pick
- (pick)
~ b23_sync_new_discs()
// P3(B22): clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern) + sync new-discipline gate toggles. R1: clear BEFORE the quota divert.
{ b23_has_gm(GrandWeaponmastery) == 0:
    ~ b23_gwm = ()
    ~ b23_gwm_undo1 = ()
    ~ b23_gwm_undo2 = ()
    ~ b23_gwm_undo3 = ()
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b23_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b23_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b23_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b23_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b23_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b23_learn_gm(Deliverance) -> pick
+ { page == 0 and not b23_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b23_learn_gm(Assimilance) -> pick
+ { page == 1 and not b23_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b23_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b23_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b23_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b23_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b23_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b23_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b23_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b23_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b23_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b23_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b23_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b23_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b23_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b23_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b23_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b23_has_gm(Astrology) } [Astrology] **Astrology** -> b23_learn_gm(Astrology) -> pick
+ { page == 3 and not b23_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b23_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b23_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b23_learn_gm(Elementalism) -> pick
+ { page == 3 and not b23_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b23_learn_gm(Bardsmanship) -> pick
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
+ { b23_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b23_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b23_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b23_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b23_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b23_gwm = ()
    ~ b23_gwm_undo1 = ()
    ~ b23_gwm_undo2 = ()
    ~ b23_gwm_undo3 = ()
    ~ b23_gwm_undo4 = ()
    ~ b23_gwm_undo5 = ()
    ~ b23_gwm_undo6 = ()
    ~ b23_gwm_undo7 = ()
    ~ b23_gwm_undo8 = ()
    ~ b23_gwm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b23_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b23_gwm)} left.) Picked: {b23_gwm}.**
+ { wm_page == 0 and not (b23_gwm ? GWM_Axe) } [Axe] **Axe** -> b23_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_Sword) } [Sword] **Sword** -> b23_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b23_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b23_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b23_gwm ? GWM_Mace) } [Mace] **Mace** -> b23_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b23_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Spear) } [Spear] **Spear** -> b23_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b23_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b23_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b23_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b23_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b23_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b23_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b23_reset_gear()
~ b23_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b23_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b23_has_bow}. Arrows {b23_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Quarterstaff) and b23_wiz_weapons_total() < 2 } [Quarterstaff (Weapons)] **Quarterstaff (Weapons)** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b23_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b23_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b23_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b23_has_quiver = 1
    ~ b23_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b23_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b23_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b23_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Sword) and b23_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b23_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b23_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b23_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ add_weapon(Axe)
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
- (kai_pick)
{""}**Kai Weapon: choose your own Kai Weapon, or generate one at random (pick from the Random Number Table). Each Kai Weapon adds +5 to your COMBAT SKILL when wielded and counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b23_kai_weapon = "Spawnsmite"
    ~ b23_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b23_kai_weapon = "Alema"
    ~ b23_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b23_kai_weapon = "Magnara"
    ~ b23_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b23_kai_weapon = "Sunstrike"
    ~ b23_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b23_kai_weapon = "Kaistar"
    ~ b23_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b23_kai_weapon = "Valiance"
    ~ b23_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b23_kai_weapon = "Ulnarias"
    ~ b23_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b23_kai_weapon = "Raumas"
    ~ b23_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b23_kai_weapon = "Illuminatus"
    ~ b23_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b23_kai_weapon = "Firefall"
    ~ b23_kai_weapon_type = "Broadsword"
    -> kai_review
+ [Generate at random] **Generate at random** -> kai_gen
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> kai_pick
- (kai_review)
{""}**Kai Weapon: {b23_kai_weapon_type} {b23_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b23_kai_weapon = ""
    ~ b23_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b23_kai_weapon = ""
~ b23_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b23_kai_weapon = "Spawnsmite"
    ~ b23_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b23_kai_weapon = "Alema"
    ~ b23_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b23_kai_weapon = "Magnara"
    ~ b23_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b23_kai_weapon = "Sunstrike"
    ~ b23_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b23_kai_weapon = "Kaistar"
    ~ b23_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b23_kai_weapon = "Valiance"
    ~ b23_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b23_kai_weapon = "Ulnarias"
    ~ b23_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b23_kai_weapon = "Raumas"
    ~ b23_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b23_kai_weapon = "Illuminatus"
    ~ b23_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b23_kai_weapon = "Firefall"
    ~ b23_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b23_kai_weapon_type} {b23_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b23_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b23_bow_held() == 1 and b23_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b23_special_count()} incl. toggles), Weapons {weapons}, Bow {b23_has_bow}, Silver Bow {b23_has_silver_bow}, Arrows {b23_arrows}, Kai Weapon {b23_kai_weapon_type} {b23_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b23_gwm}. Kai name {b23_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} Lune, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
