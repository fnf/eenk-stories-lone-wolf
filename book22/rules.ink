// === Book 22 rules.ink (P0-P6 + R1/R2/R3 reviews; see decisions.log) ===
// B22 mechanics re-derived per phase in the item/economy/wizard/combat
// sections below. B21-clone toggles with 0 B22 setters are inert parity
// (asserted in enrich_p3 PARITY_DEAD / enrich_p5-p6 censuses); their VAR
// comments were relabelled at R1 where they still claimed B21 sects.
// ===
// P2 (Dec 11): B22 mechanics re-derived in the item/economy sections
// below (new B22 toggles wired into pack_used/special_count/lose-one/
// reset + confiscation flags; see decisions.log p2-*). NOBLES RULING:
// single pouch -- Nobles are an alias for Gold Crowns 1:1 (one `gold`
// variable, cap 50; prints use the source currency word per sect).
// P3 (Dec 11): wizard re-derived below (new Senior + veteran Superior
// builders; see the P3 paragraph and decisions.log wiz-*). Combat-
// special sections remain the labelled clone until the P5 rewrite;
// B21-clone item toggles not listed in p2-takes stay inert at 0.
// rules.ink - Book 22 per-book extensions + character-creation wizard.
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P3 (Dec 11): wizard re-derived from B22 frontmatter XHTML gamerulz/
// discplnz/equipmnt/kainame/levels/imprvdsc (see decisions.log wiz-*):
// New Senior CS RNT+25 / END RNT+30 / Gold RNT+20 cap 50, 5-of-16 GM
// (12 prior pool + Astrology/Herbmastery/Elementalism/Bardsmanship),
// GWM 1 mastery, kit 5-of-10 max 2 Weapons, Kai Weapon 1-of-10-or-RNT
// (+5 when wielded). Veteran Superior (Book 21 completer, manual
// reconstruction -- no cross-book save import in this engine): CS
// 26-35 / END 32-41 steppers (B21 creation ranges folded with the
// Superior excess +1 CS / +2 END), carried Gold 0-50 + fresh pouch
// roll RNT+20 once cap 50, 6 GM disciplines (5 carried from Book 21 +
// 1 new Superior pick), GWM 2, carried Kai Weapon/Weapons/Bow/Quiver/
// Specials/Pack, NO kit repick; Superior improved disciplines are
// recorded as flags only (imprvdsc list; no B22 mechanical readers --
// the sect234 improved-Assimilance noise is prose reached via the
// sect24 rank gate only, see decisions wiz-improved). P3 enrich pass
// upgrades meal hunted prints, gates sects24/78, wires Curing tick.
// P5 (Dec 11): combat specials re-derived below (see decisions.log
// p5-*): psychic families (Tzoog Mindblast x5 / Nigumu-sa all-forms x2;
// Kholo psychic_double x2), named Kai Weapon triggers only, sect67
// oxygen mod, ignore-losses / unarmed / timed-survival (Sesketera)
// combat shapes, Alether pre-combat offer + Seota post-combat use,
// Talisman +2 CS. Full situational Kai Weapon table stays inert.
// P0: Grand Master disciplines (16 in B22; the grand_master LIST holds the
// discipline tokens, empty until the wizard picks 5). All Kai+Magnakai
// retained in the Retained list below, populated by default in wiz_reset;
// toolkit disciplines stays ().
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship // P3(B22): 16 GM disciplines (discplnz: 12 prior pool + Astrology/Herbmastery/Elementalism/Bardsmanship)
VAR grand_master = ()

=== function b22_has_gm(d) ===
~ return grand_master ? d

// Rank helpers: New Order ranks by GM count (levels.htm ladder: Senior
// = 5 disciplines, the starting rank; Superior = 6, the B22 veteran
// start). The Senior/Superior helpers below are LIVE at P3 (New picker
// caps at 5; Veteran picker quota is 6). The older clone tier helpers
// (Guardian and above) stay inert parity: their readers need setter
// flags with 0 B22 setters, and the Kai-ray reader needs count>=11
// (unreachable at B22 quotas 5/6).
=== function b22_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b22_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// Sun Knight helper (6+ GM disciplines; true for veterans at P3, but
// its sole reader also needs a setter flag with 0 B22 setters -- inert).
=== function b22_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Sun Lord rank helper (7+ GM disciplines; inert parity -- no tier gates
// coded at the P5 audit, no improved-tier attack hooks).
=== function b22_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

// Sun Thane rank helper (8+ GM disciplines); Senior picks exactly 5
// (never >=8); inert parity, no tier gates coded at P5.
=== function b22_is_sun_thane() ===
{ LIST_COUNT(grand_master) >= 8:
    ~ return 1
}
~ return 0

// Grand Thane rank helper (9+ GM disciplines); Senior picks exactly 5
// (never >=9); inert parity, no tier gates coded at P2/P5.
=== function b22_is_grand_thane() ===
{ LIST_COUNT(grand_master) >= 9:
    ~ return 1
}
~ return 0

// Grand Crown rank helper (10+ GM disciplines); Senior picks exactly 5
// (never >=10); inert parity, no tier gates coded at P5.
=== function b22_is_grand_crown() ===
{ LIST_COUNT(grand_master) >= 10:
    ~ return 1
}
~ return 0

// Sun Prince rank helper (11+ GM disciplines; inert parity -- B22 quotas
// are 5 (New) / 6 (Veteran), so the Kai-ray readers of this helper never
// fire; no tier mechanics coded).
=== function b22_is_sun_prince() ===
{ LIST_COUNT(grand_master) >= 11:
    ~ return 1
}
~ return 0


=== function b22_is_senior() ===
// Senior rank helper (exactly 5 GM disciplines; the New path quota).
{ LIST_COUNT(grand_master) == 5:
    ~ return 1
}
~ return 0

// Superior rank helper (6+ GM disciplines; veteran start in B22 -- the
// New picker caps at 5, so count>=6 is reachable only via the veteran
// 6-pick. The sect24 Assimilance leg reads this helper.)
=== function b22_is_superior() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0


// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b22_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each, Platinum Ingot 1 slot). Toolkit calls pack_used/add_pack;
// cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b22_has_rope + b22_has_sabito + b22_has_stone_bowl + b22_has_crystal_tiara + b22_has_coil_rope + b22_has_small_sack + b22_has_spyglass + b22_has_talisman_of_ishir + b22_has_matho_potion + b22_has_oede + b22_has_tinderbox + b22_has_blanket + b22_has_boar_whip + b22_has_hammer + b22_has_lantern + b22_has_mirror + b22_has_tobacco + b22_has_military_pass + b22_has_map_palmyrion + b22_has_flask_of_aquas + b22_has_naphtha_bomb + b22_has_platinum_ingot + b22_has_shamath_potion + b22_has_muntaag_honey + b22_has_hourglass + b22_has_scented_oil + b22_has_candles + b22_has_slippers + b22_has_copper_cup + b22_has_lyre + b22_has_chalk_ball + b22_has_flute + b22_has_mustow + b22_has_sebaris + b22_has_gallowbrush + b22_has_alether + b22_cowana + b22_has_steel_flask + b22_has_pewter_goblet + b22_has_quill_pen + b22_has_pot_of_ink + b22_has_whip + b22_has_nhang_doll + b22_has_scava + b22_liera // P2(B22): B22 Backpack toggles (sects57/104/156/271/21/99); R1: Iron Key removed (B22 Special record sect45, B21 pack-clone residue -- was phantom pack slot) + duplicate Platinum Ingot term dropped (inert)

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

LIST B22GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b22_gwm = ()


VAR b22_psi_immune = 0
VAR b22_kai_immune = 0
// P5(B22): families from B22 source wordings -- Mindblast-only vs Tzoog
// x5 (immune_mb=1 at call; Kai-surge/Psi-surge open) / immune-to-all-
// forms vs Nigumu-sa x2 (kai_immune=1 + immune_mb=1). No all-but-Kai-
// surge family exists in B22: the allbutkai reader below stays inert
// parity (0 B22 setters). B20 ray_only retained inert parity only
// (0 B22 setters; no Kai-ray in B22). Kholo susceptibility uses the
// separate psychic_double flag (sect-side set, cleared at exits).
VAR b22_ray_only = 0
VAR b22_allbutkai_immune = 0 // P5(B22): family-F2 setter sect-side, cleared at combat exits
VAR b22_alether_active = 0 // P5(B22): Alether +2 CS this combat (own VAR; toolkit alether_active is the B3 +4 form, never set in B22)
VAR b22_kai_named_delta = 0 // P5(B22): named Kai Weapon trigger extra over the +5 base (Valiance +3, Ulnarias +4, Spawnsmite +1), sect-side set, cleared at combat exits
VAR b22_combat_cs_mod = 0 // P5(B22): sect-side flat CS mod (sect67 oxygen -4 unless Grand Nexus), cleared at combat exits
VAR b22_survive_rounds = 0 // P5(B22): timed-survival rounds (Sesketera sects106/245 = 2), sect-side set, cleared at combat exits
// P5: Kai-ray once-per-combat latch (reset at every combat-clone entry)
VAR b22_kai_ray_used = 0
VAR b22_force_unarmed = 0
VAR b22_unarmed_rounds = 0
VAR b22_win_rounds = 0
VAR b22_kai_surge = 0
VAR b22_kai_bonus = 8
VAR b22_deliverance_used = 0
VAR b22_curing_used = 0 // P3(B22): Curing END restored this adventure (discplnz cap 10/adventure)
VAR b22_visited_bisutan = 0 // P3(B22): Book 21 Bisutan visit, set only by the veteran builder (sect78 gate)
VAR b22_imp_animal_mastery = 0 // P3(B22): Superior improved flag only (imprvdsc list; no B22 readers)
VAR b22_imp_assimilance = 0 // P3(B22): Superior improved flag only (imprvdsc list; sect234 prose via sect24 gate)
VAR b22_imp_astrology = 0 // P3(B22): Superior improved flag only (imprvdsc list; no B22 readers)
VAR b22_imp_herbmastery = 0 // P3(B22): Superior improved flag only (imprvdsc list; no B22 readers)
VAR b22_imp_elementalism = 0 // P3(B22): Superior improved flag only (imprvdsc list; no B22 readers)
VAR b22_imp_bardsmanship = 0 // P3(B22): Superior improved flag only (imprvdsc list; no B22 readers)
VAR b22_kai_weapon = "" // P3(B22): Kai Weapon name (equipmnt table, e.g. Spawnsmite); empty = none held
VAR b22_kai_weapon_type = "" // P3(B22): Kai Weapon type Axe/Sword/Broadsword (GWM-type stacking)
VAR b22_kai_name = "" // P3(B22): Kai name from kainame generate stage (flavour only, no sect reads it)
VAR b22_has_bow = 0
VAR b22_arrows = 0
VAR b22_psychic_double = 0
VAR b22_guardian_double = 0
VAR b22_kai_half = 0
VAR b22_flat_lloss = 0
VAR b22_somm_barred = 0
VAR b22_twohand_gate = 0
VAR b22_undead_double = 0
VAR b22_spike_dagger = 0
VAR b22_ignore_rounds = 0
VAR b22_kai_cost = 1
VAR b22_tagazin_margin = 0
VAR b22_capped_lw_loss = 0
VAR b22_capped_foe_loss = 0

=== function b22_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b22_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b22_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b22_kai_weapon != "":
    ~ return 1
}
~ return 0

=== function b22_gwm_has_melee() ===
{ weapons ? Axe and b22_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b22_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b22_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b22_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b22_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b22_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b22_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b22_spike_dagger == 1 and b22_gwm ? GWM_Dagger:
    ~ return 1
}
// P3(B22): Kai Weapon counts for GWM when its type is mastered (equipmnt:
// GWM bonus for the Kai Weapon type stacks with the Kai Weapon +5).
{ b22_kai_weapon_type == "Axe" and b22_gwm ? GWM_Axe:
    ~ return 1
}
{ b22_kai_weapon_type == "Sword" and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ b22_kai_weapon_type == "Sword" and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b22_kai_weapon_type == "Broadsword" and b22_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b22_somm_barred == 0 and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b22_somm_barred == 0 and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b22_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b22_has_1h() ===
// P0 clone: possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in B22 rules/toolkit; earlier-book proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed tokens (parity classification; 0 B22 setters, R1).
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (MagicSpear 0 grants in B22, parity term);
// Broadsword is a 2H token only in B22 (never a B22 kit pick); Quarterstaff
// is a B22 kit pick (equipmnt (Weapons)) but classified 2H here.
// R1 parity: Somm term barred-guarded + spike_dagger term (latent parity with
// b22_wm_has_melee/b22_gwm_has_melee; setter sets disjoint today).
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
{ b22_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b22_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b22_kai_weapon_type == "Axe":
    ~ return 1
}
{ b22_kai_weapon_type == "Sword":
    ~ return 1
}
~ return 0

=== function b22_gwm_has_1h() ===
// R1 parity: GWM mastered one-handed melee held (B17 two-handed-leg
// helper, 0 B22 setters): b22_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R1 parity: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b22_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b22_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b22_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b22_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b22_spike_dagger == 1 and b22_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b22_somm_barred == 0 and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b22_somm_barred == 0 and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b22_gwm ? GWM_Spear:
    ~ return 1
}
{ b22_kai_weapon_type == "Axe" and b22_gwm ? GWM_Axe:
    ~ return 1
}
{ b22_kai_weapon_type == "Sword" and b22_gwm ? GWM_Sword:
    ~ return 1
}
{ b22_kai_weapon_type == "Sword" and b22_gwm ? GWM_ShortSword:
    ~ return 1
}
~ return 0

=== function b22_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 parity (B17 two-handed fix; 0 B22 setters): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b22_has_1h). Possession proxy kept (no wielded state).
{ b22_force_unarmed == 1:
    ~ return 0
}
{ b22_twohand_gate == 1:
    { b22_has_gm(GrandWeaponmastery) == 1 and b22_is_sun_knight() == 1:
        { b22_gwm_has_melee() == 1:
            ~ return 5
        }
        { b22_has_retained(RetWeaponmastery) == 1 and b22_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b22_has_gm(GrandWeaponmastery) == 1 and b22_gwm_has_1h() == 1:
        ~ return 5
    }
    { b22_has_retained(RetWeaponmastery) == 1 and b22_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b22_has_gm(GrandWeaponmastery) == 1 and b22_gwm_has_melee() == 1:
    ~ return 5
}
{ b22_has_retained(RetWeaponmastery) == 1 and b22_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b22_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (bow-shot RNT mods land at P1/P4).
{ b22_has_gm(GrandWeaponmastery) == 1 and b22_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- psychic bonuses (Kai-surge / Psi-surge stack; Mindblast exclusive with Kai-surge) ----------

=== function b22_kai_active(immune_mb) ===
{ b22_kai_surge == 0:
    ~ return 0
}
{ b22_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b22_kai_immune == 1:
    ~ return 0
}
{ b22_psi_immune == 1:
    ~ return 0
}
{ b22_ray_only == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b22_psi_active(immune_mb) ===
// P3(B22): retained Psi-surge stacks with Kai-surge (P0 ruling; discplnz
// bars only Kai-surge+Mindblast simultaneously). When Kai-surge is active
// Psi-surge also applies (b22_bonus_psychic sums both; combat clones
// charge Kai-surge 1 END + Psi-surge 2 END per round). When Kai-surge is
// inactive the GM Mindblast fallback (+4 free) keeps precedence.
{ b22_psi_immune == 1:
    ~ return 0
}
{ b22_kai_immune == 1:
    ~ return 0
}
{ b22_ray_only == 1:
    ~ return 0
}
{ b22_allbutkai_immune == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b22_kai_active(immune_mb) == 1:
    ~ return 1
}
{ b22_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b22_bonus_psychic(immune_mb) ===
// P3(B22) priority: Kai-surge toggle +8 AND retained Psi-surge +4 stack
// (P0 ruling, see b22_psi_active); else GM Kai-surge Mindblast +4 free
// (lesser Kai-surge use, exclusive with Kai-surge per discplnz); else
// retained Psi-surge +4 (cost 2/round in combat fns); else retained
// Mindblast +2 free. Gates: surges need END>6; per-combat immunity flags;
// immune_mb arg blocks Mindblast only.
// P5(B22) immunity families (B22 source wordings): Mindblast-only vs
// Tzoog sects19/74/122/169/224 (immune_mb=1 blocks GM Mindblast +4 and
// retained Mindblast +2; Kai-surge +8 and Psi-surge open) / immune-to-
// all-forms vs Nigumu-sa sects67/166 (kai_immune=1 + immune_mb=1: every
// psychic form blocked; the allbutkai reader in this fn stays inert
// parity -- B22 has no all-but-Kai-surge family). Kholo sects86/269 set
// psychic_double sect-side (source: double Kai-surge/Mindblast bonuses,
// costs unchanged; R1: only the named-forms subtotal doubles -- a
// stacked Psi-surge +4 in the sum is NOT named at sects86/269 and stays).
~ temp base = 0
~ temp named_sub = 0
{ b22_kai_active(immune_mb) == 1:
    ~ base = base + b22_kai_bonus
    ~ named_sub = named_sub + b22_kai_bonus
    { b22_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b22_has_gm(KaiSurge) == 1 and immune_mb == 0 and b22_kai_immune == 0 and b22_ray_only == 0 and b22_allbutkai_immune == 0:
    ~ base = 4
    ~ named_sub = named_sub + 4
}
{ base == 0 and b22_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b22_kai_immune == 0 and b22_psi_immune == 0 and b22_ray_only == 0 and b22_allbutkai_immune == 0:
    ~ base = 2
    ~ named_sub = named_sub + 2
}
{ b22_kai_half == 1:
    ~ base = base / 2
}
{ b22_psychic_double == 1:
    ~ base = base + named_sub
}
{ b22_guardian_double == 1 and b22_is_guardian() == 1 and b22_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b22_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1 parity: forced-unarmed rounds (0 B22 setters): weapon bonuses off (Sommerswerd +8
// cancelled here; WM/GWM suppressed in b22_bonus_weaponmastery).
{ b22_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1 parity: Sommerswerd barred this combat (0 B22 setters --
// B20 bars the Sommerswerd nowhere; reader only): Sommerswerd +8
// suppressed (player fights with another weapon; no wielded-weapon state).
{ b22_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// R1: Sommerswerd +4 reader below is B21-clone INERT PARITY in B22
// (0 setters book-wide, asserted enrich_p5; B22 source/wizards never grant
// it). The clone comment here previously claimed a user ruling + stacking
// from B18/B19 -- not B22 behaviour; reader kept dead for clone parity.
{ has_sommerswerd() == 1 and b22_force_unarmed == 0 and b22_somm_barred == 0:
    ~ cs = cs + 4
}
// R1: Skarn-Ska +5 reader below is B21-clone INERT PARITY in B22
// (0 setters book-wide, asserted enrich_p5). The clone comment here
// previously cited a B20 sect50 record sentence -- no such record in B22.
{ b22_has_skarn_ska == 1 and b22_force_unarmed == 0:
    ~ cs = cs + 5
}
// P3(B22): Kai Weapon +5 CS base while wielded/possessed (equipmnt Kai
// Weapons table; possession proxy as Skarn/Somm+4, no wielded state).
// P5(B22): NAMED triggers only (user ruling) -- the extra over the +5
// base is sect-side b22_kai_named_delta (Valiance total +8 vs Tzoog/
// Zhürc sects; Ulnarias total +9 / Spawnsmite total +6 vs
// Nigumu-sa; equipmnt table). The full situational table (daylight/
// night/underground/winged/fire/rock/undead/reptilian generic) stays
// INERT. Weapon bonus: suppressed while forced unarmed.
{ b22_kai_weapon != "" and b22_force_unarmed == 0:
    ~ cs = cs + 5
}
{ b22_kai_named_delta != 0 and b22_force_unarmed == 0:
    ~ cs = cs + b22_kai_named_delta
}
// P5(B22): sect-side flat CS mod (sect67 oxygen -4 unless Grand Nexus;
// conditional setter sect-side, cleared at every combat exit).
{ b22_combat_cs_mod != 0:
    ~ cs = cs + b22_combat_cs_mod
}
// P5(B22): Talisman of Defiance +2 CS while possessed (sect167 sentence;
// a Special-Item bonus, not a weapon bonus -- applies even when forced
// unarmed, unlike the weapon bonuses above).
{ b22_has_talisman_defiance == 1:
    ~ cs = cs + 2
}
// R1: Kai Weapon held also cancels the toolkit -4 unarmed penalty
// (Kai Weapon is a wielded melee weapon carried as a Special Item, not
// in the weapons LIST, so unarmed_penalty() would otherwise net the
// +5 to +1 for Kai-only builds). Conditions mirror the penalty terms
// exactly; RetWeaponmastery holders take the undo below instead (one
// +4 cancel only, never both).
{ b22_kai_weapon != "" and b22_force_unarmed == 0 and b22_has_retained(RetWeaponmastery) == 0 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// P5(B22): Alether +2 CS this combat while drunk (shop sect61
// wording; own VAR b22_alether_active set by b22_offer_alether, cleared
// at every combat exit in b22_clear_combat_flags).
{ b22_alether_active == 1:
    ~ cs = cs + 2
}
// Retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B20, 0 grants), not already suppressed).
{ b22_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b22_bonus_weaponmastery()
~ cs = cs + b22_bonus_psychic(immune_mb)
~ return cs

// ---------- Bow / ammo helpers (takes wired at P2/P3; strict-fire gates/spends at P4) ----------

=== function b22_bow_held() ===
// Plain Bow or Vet Silver Bow of Duadon (bow_held sync at P3 wizard;
// strict firing gates/spends coded at P4).
{ b22_has_bow == 1:
    ~ return 1
}
{ b22_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b22_use_arrow() ===
{ b22_bow_held() == 0:
    ~ return 0
}
{ b22_arrows > 0:
    ~ b22_arrows = b22_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B22 census in decisions.log p2-items) ----------

// ---------- P0: item toggles (inert parity placeholders; re-derived at P2) ----------

VAR b22_has_rope = 0
VAR b22_has_sabito = 0
VAR b22_has_stone_bowl = 0
VAR b22_has_crystal_tiara = 0
VAR b22_has_coil_rope = 0
VAR b22_has_small_sack = 0
VAR b22_has_spyglass = 0
VAR b22_has_iron_key = 0 // P2(B22): Iron Key (Special record sect45, cap-discard exception -- excluded from special_count; R1: NOT a pack item, removed from pack_used/lose-pack pool)
VAR b22_has_talisman_of_ishir = 0
VAR b22_has_matho_potion = 0
VAR b22_has_oede = 0
VAR b22_has_tinderbox = 0
VAR b22_has_blanket = 0
VAR b22_has_boar_whip = 0
VAR b22_has_hammer = 0
VAR b22_has_lantern = 0
VAR b22_has_mirror = 0
VAR b22_has_tobacco = 0
VAR b22_has_military_pass = 0
VAR b22_has_map_palmyrion = 0
VAR b22_has_flask_of_aquas = 0
VAR b22_has_naphtha_bomb = 0
VAR b22_has_platinum_ingot = 0
VAR b22_has_quiver = 0
VAR b22_has_onyx_key = 0
VAR b22_has_green_gem = 0
VAR b22_has_platinum_amulet = 0
VAR b22_has_power_spike = 0
VAR b22_has_korlinium = 0
VAR b22_has_dessi = 0
VAR b22_undead_foe = 0
VAR b22_last_starve = 3
VAR b22_lost_item = ""
VAR b22_has_vashna = 0
VAR b22_has_helshezag = 0
VAR b22_has_silver_bow = 0
VAR b22_has_silver_bracers = 0
VAR b22_has_jewelled_mace = 0
VAR b22_has_kagonite = 0
VAR b22_has_sun_crystal = 0
VAR b22_has_silver_seal = 0
VAR b22_has_helmet = 0
VAR b22_has_breastplate = 0
VAR b22_has_iron_disc = 0
VAR b22_has_bronze_disc = 0
VAR b22_has_ruby_ring = 0
VAR b22_has_gold_cup = 0
VAR b22_has_black_clasp = 0
VAR b22_has_wolfs_bane_amulet = 0
VAR b22_has_skarn_ska = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_tome_of_darkness = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_kunae_ring = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_nzapok_amulet = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_scarab_wingless_dragon = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_blue_diamond = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_shamath_potion = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_muntaag_honey = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_moonstone = 0 // P2(B22): Moonstone (Special; forced record sect1, counts toward Special-12, NO cap exception; excluded from sect164 sale + sect223 loss pools per source; confiscated sect20, restored sect308; P3 carry-out EXCLUDED: delivered sect350, never wizard-granted, no B23 veteran step)
VAR b22_has_silver_clasp = 0 // P2(B22): Silver Clasp (Special pocket; forced record sect84)
VAR b22_has_leonghi_scroll = 0 // P2(B22): Leonghi's Scroll (Special pocket; forced record sect109; erased on delivery sect275)
VAR b22_has_emerald_medallion = 0 // P2(B22): Emerald Medallion (Special pocket; optional take sect141)
VAR b22_has_seota_dust = 0 // P2(B22): Pouch of Seota Dust (Special; forced record sect167; sellable sect156 @10N)
VAR b22_has_talisman_defiance = 0 // P2(B22): Talisman of Defiance (Special; forced record sect167; sellable sect156 @15N)
VAR b22_has_eye_lhaz = 0 // P2(B22): Eye of Lhaz (Special; forced record sect167; sellable sect156 @20N)
VAR b22_has_crystal_prism = 0 // P2(B22): Crystal Prism (Special; optional take sect308; sellable sect278 @8N)
VAR b22_has_steel_flask = 0 // P2(B22): Steel Flask (Backpack; shop sect57 @1N)
VAR b22_has_pewter_goblet = 0 // P2(B22): Pewter Goblet (Backpack; shop sect57 @1N)
VAR b22_has_quill_pen = 0 // P2(B22): Quill Pen (Backpack; shop sect156 @1N)
VAR b22_has_pot_of_ink = 0 // P2(B22): Pot of Ink (Backpack; shop sect156 @2N)
VAR b22_has_whip = 0 // P2(B22): Whip (Backpack toggle; shop sect156 @2N -- Armory has no Whip token)
VAR b22_has_nhang_doll = 0 // P2(B22): Nhang Doll (Backpack; bought sects21 @10GC / 99 @7GC; sellable sect278 @12N)
VAR b22_has_scava = 0 // P2(B22): Bottle of Scava (Backpack; optional take sect271; sellable sect278 as Scava Liqueur @4N)
VAR b22_liera = 0 // P2(B22): Potions of Liera dose count (Backpack, 1 slot EACH dose; takes sect104, max 2)
VAR b22_gear_confiscated = 0 // P2(B22): gaol-wagon asterisk-held flag (set sects52/148/210/228/345, cleared returns sects45/81/187/234/302; Special Items kept, pouch untouched)
VAR b22_all_confiscated = 0 // P2(B22): sect20 total-confiscation flag (incl. Moonstone/pouch; cleared sect308)
VAR b22_gold_confiscated = 0 // P2(B22): pouch snapshot taken at sect20, restored at sect308
VAR b22_weapons_confiscated = 0 // P2(B22): sect221 Weapons-seizure flag (cleared returns sects279/33)
VAR b22_has_temujun_ring = 0 // P2(B22): Temujun's Ring (Special pocket; veteran-carry only, no in-book B22 setter -- B21 take/gate sect claims in the old comment were clone residue). Sellable sect164 (R1 pool alignment).
VAR b22_has_iron_skull = 0 // P2(B22): Iron Skull (Special pocket; veteran-carry only, no in-book B22 setter -- old B21 take/gate/haggle claims were clone residue). Sellable sect164, losable sect223 (R1 pool alignment; source excl. only Moonstone).
VAR b22_has_siyen_crown = 0 // P2(B22): Siyen Crown (Special; veteran-carry only, no in-book B22 setter -- old B21 take/haggle claims were clone residue). Gate sect280->333, sellable sect164.
VAR b22_has_kutyan_emerald = 0 // P2(B22): Kutyan Emerald (Special pocket; veteran-carry only, no in-book B22 setter -- old B21 take/haggle claims were clone residue). Sellable sect164 (R1 pool alignment).
VAR b22_has_hourglass = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_scented_oil = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_candles = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_slippers = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_copper_cup = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_lyre = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_chalk_ball = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_flute = 0 // P2(B22): Flute musical instrument (Backpack; kit setter P3). B22 sect269 narrative is ungated (P2 FP ruling); old sect37 instrument-gate claim was B21 residue.
VAR b22_has_mustow = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_sebaris = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_gallowbrush = 0 // B21-clone inert parity (0 B22 setters; enrich_p3 PARITY_DEAD)
VAR b22_has_alether = 0 // P2(B22): Potion of Alether (Backpack; shop sect61 @3N; +2CS drink hook coded P5 (b22_offer_alether))
VAR b22_cowana = 0 // B21-clone inert parity (0 B22 setters/mentions in source; old sect317/80 claims were clone residue)
VAR b22_bow_confiscated = 0 // B21-clone inert parity (never set in B22; sect82/268 claims were clone residue)
VAR b22_haggle7 = 0 // B21-clone inert parity (never set in B22; sect79 haggle claim was clone residue)
VAR b22_has_astrology = 0 // P2(B22): Astrology gate toggle (wizard-synced; 0 Astrology legs in the gated census -- sync parity only)
VAR b22_has_herbmastery = 0 // P2(B22): Herbmastery gate toggle (wizard-synced; gates sects289/291)
VAR b22_has_elementalism = 0 // P2(B22): Elementalism gate toggle (wizard-synced; gates sects153/179/196/220/265/267/275)
VAR b22_has_bardsmanship = 0 // P2(B22): Bardsmanship gate toggle (wizard-synced; gates sects173/209)
// P3(B22) parity note: b22_has_platinum_amulet / b22_has_tome_of_darkness /
// b22_has_korlinium have 0 B22 sect setters (inert clone toggles; no B22
// cap-exception records) -- b22_special_count() is display-only
// (cap 12 unenforced, series precedent).

// ---------- P2: weapons total / offers (2-slot incl Bow; armoury sect260) ----------

=== function b22_weapons_total() ===
// P2: 2-weapon cap counts the Bow and the Silver Bow alongside LIST weapons
// (Silver Bow synced at P3 wizard; b22_has_silver_bow inert until then).
~ return LIST_COUNT(weapons) + b22_has_bow + b22_has_silver_bow

=== b22_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b22_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and b22_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b22_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b22_weapons_total() >= 2 and b22_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b22_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b22_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4); early-exit
// when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b22_bow_held() == 1:
    ->->
}
+ { b22_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b22_has_bow = 1
    {""}**Took Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ [Leave the Bow.] **Leave the Bow.** ->
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b22_has_bow = 1
    {""}**Swapped Sword for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b22_has_bow = 1
    {""}**Swapped Broadsword for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b22_has_bow = 1
    {""}**Swapped Axe for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b22_has_bow = 1
    {""}**Swapped Dagger for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b22_has_bow = 1
    {""}**Swapped Mace for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b22_has_bow = 1
    {""}**Swapped Quarterstaff for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b22_has_bow = 1
    {""}**Swapped Spear for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b22_has_bow = 1
    {""}**Swapped Warhammer for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->
+ { b22_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b22_has_bow = 1
    {""}**Swapped BoneSword for Bow. Weapons: {weapons} Bow {b22_has_bow}.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades prints) ----------

=== function b22_require_meal() ===
// P2: Grand Huntmastery hunt (return 2, no meal eaten) -> Meals (1) ->
// starve -3 END (0, actual delta in b22_last_starve). B22 census (p2-meals):
// exactly 8 forced sects (4/38/93/101/102/171/205/244), all eat-a-Meal-or-
// lose-3 unless Grand Huntmastery in source. P3 owns print/variant upgrades
// per B19 split (B19 P2 coded this basic shape, P3 upgraded prints).
{ b22_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b22_last_starve = 3
- else:
    ~ b22_last_starve = lw_end
}
~ lw_end = lw_end - b22_last_starve
~ check_death()
~ return 0

// ---------- P3: Curing tick, capped 10 END/adventure (B22 discplnz) ----------

=== function b22_curing_tick(fought) ===
// P3(B22): Curing restores 1 END for every numbered section passed through
// with no further combat, max 10 END restored per adventure in this way
// (discplnz Curing entry; P0 ruling supersedes the B20-clone uncapped tick).
// Dead/fought/full guards; b22_curing_used increments only on an actual
// restore (a full-END section does not consume the 10-cap). Wired by
// enrich_p3 generic pass on every end_section_healing(0) knot (x325).
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b22_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b22_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b22_curing_used = b22_curing_used + 1
~ return 1

// ---------- P2: LIVE Gold (toolkit add_gold caps 50 / floors 0; spend helper) ----------
// P2(B22): Nobles alias -- spends/gains in Nobles (sects57/61/66/71/83/
// 97/114/124/138/188/201/232/259/264/278/295/300) settle on this same
// pouch 1:1 (single-pouch ruling, decisions p2-gold); sect57 coded
// NORMAL despite its Gold-refusal sentence.
// B20 Gold is LIVE (supersedes B19 inert gold): gains via toolkit add_gold(n)
// (cap 50), spends via b22_pay_gold(n) below (returns actual paid), possession
// gates read `gold > 0` at the call sites. Census in decisions.log p2-gold.

=== function b22_pay_gold(n) ===
// P2: pay up to n Gold Crowns (add_gold clamps at 0); returns actual paid.
~ temp before = gold
~ temp neg = 0 - n
~ add_gold(neg)
~ return before - gold

=== function b22_lose_one_weapon() ===
// P2(B22): deterministic first-held normal Weapon by Armory precedence
// (own-choice barter inexpressible with LIST state); sets b22_lost_item.
// Kai Weapon is separate Special state and is never taken; Bow/Silver Bow
// are (Weapons) per equipmnt and are taken last (R3: sect54 loss + sect164
// sale include Bow-only holders).
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b22_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b22_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b22_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b22_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b22_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b22_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b22_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b22_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b22_lost_item = "Bone Sword"
    ~ return 1
}
{ b22_has_bow == 1:
    ~ b22_has_bow = 0
    ~ b22_lost_item = "Bow"
    ~ return 1
}
{ b22_has_silver_bow == 1:
    ~ b22_has_silver_bow = 0
    ~ b22_lost_item = "Silver Bow"
    ~ return 1
}
~ b22_lost_item = ""
~ return 0

=== function b22_has_offerable_special() ===
// P2(B22): offering-platform eligibility (sect251 Special leg -> sect103;
// Moonstone and Iron Skull explicitly excluded by sect103 source, so the
// deterministic offering pool is Siyen Crown / Kutyan Emerald / Temujun's
// Ring / Quiver in that order at the sect103 call site).
// P2(B22): in B22 this helper gates the sect164 generic Special sale
// (any Special excl. Moonstone @8N); pool order below is the
// deterministic first-held sale order shared with sect223's loss pool.
{ b22_has_silver_clasp == 1:
    ~ return 1
}
{ b22_has_leonghi_scroll == 1:
    ~ return 1
}
{ b22_has_emerald_medallion == 1:
    ~ return 1
}
{ b22_has_seota_dust == 1:
    ~ return 1
}
{ b22_has_talisman_defiance == 1:
    ~ return 1
}
{ b22_has_eye_lhaz == 1:
    ~ return 1
}
{ b22_has_crystal_prism == 1:
    ~ return 1
}
{ b22_has_iron_key == 1:
    ~ return 1
}
{ b22_has_siyen_crown == 1:
    ~ return 1
}
{ b22_has_kutyan_emerald == 1:
    ~ return 1
}
{ b22_has_temujun_ring == 1:
    ~ return 1
}
{ b22_has_iron_skull == 1:
    ~ return 1
}
{ b22_has_quiver == 1:
    ~ return 1
}
~ return 0

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b22_lose_one_pack_item() ===
// P2 deterministic order; sets b22_lost_item (caller prints it loud). Exact
// list-position / own-choice losses (sects129/151 choice, sect8 first-three,
// sect330 last-three) are inexpressible with unordered toggles: deterministic
// first-held ruling (B16/B19 P2 precedent). Meals are the last-resort pool.
{ b22_liera > 0:
    ~ b22_liera = b22_liera - 1
    ~ b22_lost_item = "Potion of Liera"
    ~ return 1
}
{ b22_has_nhang_doll == 1:
    ~ b22_has_nhang_doll = 0
    ~ b22_lost_item = "Nhang Doll"
    ~ return 1
}
{ b22_has_scava == 1:
    ~ b22_has_scava = 0
    ~ b22_lost_item = "Bottle of Scava"
    ~ return 1
}
{ b22_has_steel_flask == 1:
    ~ b22_has_steel_flask = 0
    ~ b22_lost_item = "Steel Flask"
    ~ return 1
}
{ b22_has_pewter_goblet == 1:
    ~ b22_has_pewter_goblet = 0
    ~ b22_lost_item = "Pewter Goblet"
    ~ return 1
}
{ b22_has_quill_pen == 1:
    ~ b22_has_quill_pen = 0
    ~ b22_lost_item = "Quill Pen"
    ~ return 1
}
{ b22_has_pot_of_ink == 1:
    ~ b22_has_pot_of_ink = 0
    ~ b22_lost_item = "Pot of Ink"
    ~ return 1
}
{ b22_has_whip == 1:
    ~ b22_has_whip = 0
    ~ b22_lost_item = "Whip"
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b22_lost_item = "Laumspur"
    ~ return 1
}
{ b22_has_rope == 1:
    ~ b22_has_rope = 0
    ~ b22_lost_item = "Rope"
    ~ return 1
}
{ b22_has_coil_rope == 1:
    ~ b22_has_coil_rope = 0
    ~ b22_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b22_has_stone_bowl == 1:
    ~ b22_has_stone_bowl = 0
    ~ b22_lost_item = "Stone Bowl"
    ~ return 1
}
{ b22_has_crystal_tiara == 1:
    ~ b22_has_crystal_tiara = 0
    ~ b22_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b22_has_small_sack == 1:
    ~ b22_has_small_sack = 0
    ~ b22_lost_item = "Small Sack"
    ~ return 1
}
{ b22_has_spyglass == 1:
    ~ b22_has_spyglass = 0
    ~ b22_lost_item = "Spyglass"
    ~ return 1
}
{ b22_has_sabito == 1:
    ~ b22_has_sabito = 0
    ~ b22_lost_item = "Sabito"
    ~ return 1
}
{ b22_has_talisman_of_ishir == 1:
    ~ b22_has_talisman_of_ishir = 0
    ~ b22_lost_item = "Talisman of Ishir"
    ~ return 1
}
{ b22_has_matho_potion == 1:
    ~ b22_has_matho_potion = 0
    ~ b22_lost_item = "Matho's Potion"
    ~ return 1
}
{ b22_has_oede == 1:
    ~ b22_has_oede = 0
    ~ b22_lost_item = "Oede herb"
    ~ return 1
}
{ b22_has_tinderbox == 1:
    ~ b22_has_tinderbox = 0
    ~ b22_lost_item = "Tinderbox"
    ~ return 1
}
{ b22_has_blanket == 1:
    ~ b22_has_blanket = 0
    ~ b22_lost_item = "Blanket"
    ~ return 1
}
{ b22_has_boar_whip == 1:
    ~ b22_has_boar_whip = 0
    ~ b22_lost_item = "Boar Whip"
    ~ return 1
}
{ b22_has_hammer == 1:
    ~ b22_has_hammer = 0
    ~ b22_lost_item = "Hammer"
    ~ return 1
}
{ b22_has_lantern == 1:
    ~ b22_has_lantern = 0
    ~ b22_lost_item = "Lantern"
    ~ return 1
}
{ b22_has_mirror == 1:
    ~ b22_has_mirror = 0
    ~ b22_lost_item = "Mirror"
    ~ return 1
}
{ b22_has_tobacco == 1:
    ~ b22_has_tobacco = 0
    ~ b22_lost_item = "Tobacco"
    ~ return 1
}
{ b22_has_military_pass == 1:
    ~ b22_has_military_pass = 0
    ~ b22_lost_item = "Military Pass"
    ~ return 1
}
{ b22_has_map_palmyrion == 1:
    ~ b22_has_map_palmyrion = 0
    ~ b22_lost_item = "Map of Palmyrion"
    ~ return 1
}
{ b22_has_flask_of_aquas == 1:
    ~ b22_has_flask_of_aquas = 0
    ~ b22_lost_item = "Flask of Aquas"
    ~ return 1
}
{ b22_has_naphtha_bomb == 1:
    ~ b22_has_naphtha_bomb = 0
    ~ b22_lost_item = "Naphtha Bomb"
    ~ return 1
}
{ b22_has_shamath_potion == 1:
    ~ b22_has_shamath_potion = 0
    ~ b22_lost_item = "Shamath's Potion"
    ~ return 1
}
{ b22_has_muntaag_honey == 1:
    ~ b22_has_muntaag_honey = 0
    ~ b22_lost_item = "Muntaag Honey"
    ~ return 1
}
{ b22_has_platinum_ingot == 1:
    ~ b22_has_platinum_ingot = 0
    ~ b22_lost_item = "Platinum Ingot"
    ~ return 1
}
{ b22_cowana > 0:
    ~ b22_cowana = b22_cowana - 1
    ~ b22_lost_item = "Cowana (1 dose)"
    ~ return 1
}
{ b22_has_hourglass == 1:
    ~ b22_has_hourglass = 0
    ~ b22_lost_item = "Hourglass"
    ~ return 1
}
{ b22_has_scented_oil == 1:
    ~ b22_has_scented_oil = 0
    ~ b22_lost_item = "Scented Oil"
    ~ return 1
}
{ b22_has_candles == 1:
    ~ b22_has_candles = 0
    ~ b22_lost_item = "3 Candles"
    ~ return 1
}
{ b22_has_slippers == 1:
    ~ b22_has_slippers = 0
    ~ b22_lost_item = "Slippers"
    ~ return 1
}
{ b22_has_copper_cup == 1:
    ~ b22_has_copper_cup = 0
    ~ b22_lost_item = "Copper Cup"
    ~ return 1
}
{ b22_has_lyre == 1:
    ~ b22_has_lyre = 0
    ~ b22_lost_item = "Lyre"
    ~ return 1
}
{ b22_has_chalk_ball == 1:
    ~ b22_has_chalk_ball = 0
    ~ b22_lost_item = "Ball of Chalk"
    ~ return 1
}
{ b22_has_flute == 1:
    ~ b22_has_flute = 0
    ~ b22_lost_item = "Flute"
    ~ return 1
}
{ b22_has_mustow == 1:
    ~ b22_has_mustow = 0
    ~ b22_lost_item = "Potion of Mustow"
    ~ return 1
}
{ b22_has_sebaris == 1:
    ~ b22_has_sebaris = 0
    ~ b22_lost_item = "Potion of Sebaris"
    ~ return 1
}
{ b22_has_gallowbrush == 1:
    ~ b22_has_gallowbrush = 0
    ~ b22_lost_item = "Potion of Gallowbrush"
    ~ return 1
}
{ b22_has_alether == 1:
    ~ b22_has_alether = 0
    ~ b22_lost_item = "Potion of Alether"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b22_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b22_lost_item = "Meal"
    ~ return 1
}
~ b22_lost_item = ""
~ return 0

=== b22_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b22_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b22_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b22_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

// ---------- P2: Special Items held count (display-only, cap 12 unenforced) ----------

=== function b22_special_count() ===
// P2: Special Items held count (toolkit special LIST + per-book Special toggles).
// The toolkit Map token is excluded (a Map is not a Special Item). Cap
// exceptions (Platinum Amulet / Tome / Korlinium forced records) set their
// toggles regardless of this count -- no discard-in-favour is modelled.
~ temp sc20 = LIST_COUNT(special)
{ special ? Map:
    ~ sc20 = sc20 - 1
}
{ b22_has_quiver == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_onyx_key == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_green_gem == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_platinum_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_power_spike == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_korlinium == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_vashna == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_helshezag == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_silver_bracers == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_jewelled_mace == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_kagonite == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_sun_crystal == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_silver_seal == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_helmet == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_breastplate == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_tome_of_darkness == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_kunae_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_nzapok_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_scarab_wingless_dragon == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_blue_diamond == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_skarn_ska == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_moonstone == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_temujun_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_iron_skull == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_siyen_crown == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_kutyan_emerald == 1:
    ~ sc20 = sc20 + 1
}
// P2(B22): B22 Specials (Iron Key deliberately NOT counted: sect45 source grants a cap-discard exception)
{ b22_has_silver_clasp == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_leonghi_scroll == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_emerald_medallion == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_seota_dust == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_talisman_defiance == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_eye_lhaz == 1:
    ~ sc20 = sc20 + 1
}
{ b22_has_crystal_prism == 1:
    ~ sc20 = sc20 + 1
}
{ b22_kai_weapon != "":
    ~ sc20 = sc20 + 1
}
~ return sc20

=== function b22_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b22_psi_immune = 0
~ b22_kai_immune = 0
~ b22_ray_only = 0
~ b22_allbutkai_immune = 0
~ b22_alether_active = 0 // P5(B22): Alether one-combat duration ends at combat exit
~ b22_kai_named_delta = 0 // P5(B22): named Kai trigger delta ends at combat exit
~ b22_combat_cs_mod = 0 // P5(B22): flat CS mod ends at combat exit
~ b22_survive_rounds = 0 // P5(B22): timed-survival ends at combat exit
~ b22_kai_ray_used = 0
~ b22_force_unarmed = 0
~ b22_unarmed_rounds = 0
~ b22_kai_surge = 0
~ b22_kai_bonus = 8
~ b22_psychic_double = 0
~ b22_guardian_double = 0
~ b22_kai_half = 0
~ b22_flat_lloss = 0
~ b22_ignore_rounds = 0
~ b22_somm_barred = 0
~ b22_twohand_gate = 0
~ b22_undead_double = 0
~ b22_spike_dagger = 0
~ b22_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b22_kai_cost = 1
~ return 1


// ---------- combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b22_win_rounds = 0
    ~ b22_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b22_win_rounds = 0
~ b22_kai_ray_used = 0
{ b22_has_gm(KaiSurge) == 1:
    ~ b22_kai_surge = 1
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
{ b22_unarmed_rounds > 0:
    { round <= b22_unarmed_rounds:
        ~ b22_force_unarmed = 1
    - else:
        ~ b22_force_unarmed = 0
    }
}
~ cs_now = b22_effective_cs(immune_mb)
~ ratio = b22_effective_cs(immune_mb) - ecs
~ kai_now = b22_kai_active(immune_mb)
~ psi_now = b22_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b22_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b22_flat_lloss
}
{ b22_ignore_rounds > 0 and round <= b22_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b22_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b22_has_dessi == 1 and b22_undead_foe == 1 and b22_undead_double == 0 and double_eloss == 0 and b22_force_unarmed == 0 and b22_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b22_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b22_has_gm(Deliverance) == 1 and b22_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b22_deliverance_used = 1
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
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "win"
    -> b22_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B22): timed survival (sect-side b22_survive_rounds > 0; Sesketera
// sects106/245: conduct 2 rounds only, then break away if still alive).
// Win/dead exits above take precedence in the same round; the caller
// sect routes survived + win alike to its continuation sect.
{ b22_survive_rounds > 0 and round >= b22_survive_rounds and lw_dead == 0:
    {""}**You break away after {round} rounds!**
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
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
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b22_is_sun_prince() == 1 and b22_has_gm(KaiSurge) == 1 and b22_kai_ray_used == 0 and lw_end > 10 and b22_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b22_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b22_win_rounds = round
        ~ b22_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b22_win_rounds = round
        ~ b22_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


=== function drink_b22_laumspur() ===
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

=== b22_offer_laumspur ===
// P3: post-combat offer (combat clones tunnel here on win, x2 calls: the
// plain + temp win exits only -- threshold/ray exits deliberately
// untunnelled; instant at 0 doses or full END; loops).
// P5(B22): Cowana swallow choice added (sect317 wording: restore 4 END
// when swallowed after combat; dose decrement, capped actual print).
// P5(B22) B22 delta: Cowana has 0 B22 mentions/setters (choice inert
// parity); the live B22 use here is Seota Dust (sect167: restores 10
// END, one use only -- erase on use, capped actual-delta print).
// R1: while gaol/total confiscation flags are set, Backpack consumables
// (Laumspur/Cowana doses) are held and cannot be drunk; Seota Dust is a
// kept Special Item and stays usable. Alether offer below likewise exits.
// R2: entry guard now mirrors loop-top (was unconditional gear exit, so
// the Seota exception was unreachable at sects207/222); under TOTAL
// confiscation (all flag, sect20 satchel incl. Specials) Seota is held too.
{ lw_dead == 1:
    ->->
}
{ b22_gear_confiscated == 1 and b22_has_seota_dust == 0:
    ->->
}
{ b22_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b22_cowana <= 0 and b22_has_seota_dust == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b22_gear_confiscated == 1 and b22_has_seota_dust == 0:
    ->->
}
{ b22_all_confiscated == 1:
    ->->
}
{ laumspur <= 0 and b22_cowana <= 0 and b22_has_seota_dust == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur} doses, Seota Dust {b22_has_seota_dust} pouch.**
+ { laumspur > 0 and b22_gear_confiscated == 0 and b22_all_confiscated == 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before18 = lw_end
    ~ drink_b22_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before18} END). (END: {lw_end})**
    -> loop
+ { b22_cowana > 0 and b22_gear_confiscated == 0 and b22_all_confiscated == 0 } [Swallow Cowana dose.] **Swallow Cowana dose.** ->
    ~ temp cb_before21 = lw_end
    ~ b22_cowana = b22_cowana - 1
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Swallowed Cowana (+{lw_end - cb_before21} END). (END: {lw_end})**
    -> loop
+ { b22_has_seota_dust == 1 and b22_all_confiscated == 0 } [Use Pouch of Seota Dust.] **Use Pouch of Seota Dust.** ->
    ~ temp sd_before22 = lw_end
    ~ b22_has_seota_dust = 0
    ~ lw_end = lw_end + 10
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Used Seota Dust (+{lw_end - sd_before22} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

=== b22_offer_alether ===
// P5(B22): pre-combat Alether drink offer (shop wording sect61: +2 CS
// when swallowed before combat, one use only); erased on drink; active
// cleared at every combat exit via b22_clear_combat_flags.
{ lw_dead == 1:
    ->->
}
{ b22_gear_confiscated == 1:
    ->->
}
{ b22_all_confiscated == 1:
    ->->
}
{ b22_has_alether == 0:
    ->->
}
{ b22_alether_active == 1:
    ->->
}
+ [Drink Alether.] **Drink Alether.** ->
    ~ b22_has_alether = 0
    ~ b22_alether_active = 1
    {""}**Drank Alether (+2 CS this combat).**
    ->->
+ [Keep Alether.] **Keep Alether.** ->
    ->->

// P1: combat_temp clone (B18/B19 form, copied from the plain combat()
// clone above with cs_delta/temp_rounds eff_delta arming). B22 has 0
// combat_temp callers at P5: B22 temp CS mods are conditional
// weapon/discipline setters via VARs in b22_effective_cs (named Kai
// Weapon triggers, sect67 oxygen mod). Skarn-Ska is inert parity in
// B22 (0 setters), so no possession-conditional deltas exist here.

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b22_win_rounds = 0
    ~ b22_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b22_win_rounds = 0
~ b22_kai_ray_used = 0
{ b22_has_gm(KaiSurge) == 1:
    ~ b22_kai_surge = 1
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
{ b22_unarmed_rounds > 0:
    { round <= b22_unarmed_rounds:
        ~ b22_force_unarmed = 1
    - else:
        ~ b22_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b22_effective_cs(immune_mb) + eff_delta
~ ratio = b22_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b22_kai_active(immune_mb)
~ psi_now = b22_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b22_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b22_flat_lloss
}
{ b22_ignore_rounds > 0 and round <= b22_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b22_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b22_has_dessi == 1 and b22_undead_foe == 1 and b22_undead_double == 0 and double_eloss == 0 and b22_force_unarmed == 0 and b22_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b22_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b22_has_gm(Deliverance) == 1 and b22_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b22_deliverance_used = 1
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
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "win"
    -> b22_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B22): timed survival (sect-side b22_survive_rounds > 0; Sesketera
// sects106/245: conduct 2 rounds only, then break away if still alive).
// Win/dead exits above take precedence in the same round; the caller
// sect routes survived + win alike to its continuation sect.
{ b22_survive_rounds > 0 and round >= b22_survive_rounds and lw_dead == 0:
    {""}**You break away after {round} rounds!**
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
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
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b22_is_sun_prince() == 1 and b22_has_gm(KaiSurge) == 1 and b22_kai_ray_used == 0 and lw_end > 10 and b22_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b22_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b22_win_rounds = round
        ~ b22_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b22_win_rounds = round
        ~ b22_clear_combat_flags()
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
// B22: 0 chunk callers (clone parity retained per the P5 rank audit,
// asserted in enrich_p5). Its win/threshold/ray exits are NOT tunnelled
// to the Laumspur/Cowana offer (tunnel census stays x2 at the plain+
// temp win exits per enrich_p3) -- do not wire this clone without a
// series ruling and a tunnel fix.
=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds, threshold) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b22_win_rounds = 0
    ~ b22_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b22_win_rounds = 0
~ b22_kai_ray_used = 0
{ b22_has_gm(KaiSurge) == 1:
    ~ b22_kai_surge = 1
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
{ b22_unarmed_rounds > 0:
    { round <= b22_unarmed_rounds:
        ~ b22_force_unarmed = 1
    - else:
        ~ b22_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b22_effective_cs(immune_mb) + eff_delta
~ ratio = b22_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b22_kai_active(immune_mb)
~ psi_now = b22_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b22_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b22_flat_lloss
}
{ b22_ignore_rounds > 0 and round <= b22_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b22_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b22_has_dessi == 1 and b22_undead_foe == 1 and b22_undead_double == 0 and double_eloss == 0 and b22_force_unarmed == 0 and b22_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b22_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b22_has_gm(Deliverance) == 1 and b22_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b22_deliverance_used = 1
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
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
// P5(B22): timed survival (sect-side b22_survive_rounds > 0; Sesketera
// sects106/245: conduct 2 rounds only, then break away if still alive).
// Win/dead exits above take precedence in the same round; the caller
// sect routes survived + win alike to its continuation sect.
{ b22_survive_rounds > 0 and round >= b22_survive_rounds and lw_dead == 0:
    {""}**You break away after {round} rounds!**
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "survived"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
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
    ~ b22_win_rounds = round
    ~ b22_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b22_is_sun_prince() == 1 and b22_has_gm(KaiSurge) == 1 and b22_kai_ray_used == 0 and lw_end > 10 and b22_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b22_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b22_win_rounds = round
        ~ b22_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b22_win_rounds = round
        ~ b22_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    { foe_end <= threshold and lw_dead == 0:
        {""}**{name} falters at {foe_end} END. You break off the fight.**
        ~ b22_win_rounds = round
        ~ b22_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P3: character creation (B22 Senior new + Superior veteran; source-derived) ----------
// Source (frontmatter XHTML Dec 10, numbers/names only): gamerulz.htm
// (COMBAT SKILL RNT+25, ENDURANCE RNT+30), kainame.htm (Kai name: create
// your own, or generate prefix Table A + suffix Table B via RNT x2),
// discplnz.htm (rank Kai Grand Master Senior = mastered five of the 16
// New Order GM Disciplines; Grand Weaponmastery Senior = skilled in ONE
// weapon, Bow RNT +5 when mastered; Curing +1/non-combat section capped
// 10/adventure), equipmnt.htm (Gold pouch RNT+20 cap 50; select FIVE kit
// items, only two may be Weapons, list in order Quarterstaff/Bow/Quiver/Flute/Dagger/
// Sword/2 Meals/Rope/Laumspur/Axe (Broadsword out, Flute in vs B20)
// Laumspur/Axe; Kai Weapon choose 1-of-10 or RNT-generate, +5 base,
// situational higher bonus INERT per P0, counts as Special in addition
// to 2 Weapons; caps Weapons 2/Pack 10/Special 12/Gold 50), levels.htm
// (levels.htm: Senior is the starting rank; Superior is the veteran
// rank at 6 disciplines -- derived by count in the rank helpers).
// Retained Kai+Magnakai x10 are all auto-proficient (wiz_reset repopulates
// the Retained list). Veteran Superior below carries over per gamerulz
// (NO Sommerswerd/Platinum steps -- the B21 series reset made neither
// attainable in Book 21; NO kit repick for veterans). Moonstone is NOT granted here
// (forced Special record at sect1, P2; counts toward Special-12).
// Pack cap: pack_cap=10 in new_character + b22_wiz_reset before any offer.

VAR b22_undo1 = ()
VAR b22_undo2 = ()
VAR b22_undo3 = ()
VAR b22_undo4 = ()
VAR b22_undo5 = ()
VAR b22_undo6 = ()
VAR b22_undo7 = ()
VAR b22_undo8 = () // P3(B22): GM undo stack slot 8 (inert parity; B22 quota is 5)
VAR b22_undo9 = () // P3(B22): GM undo stack slot 9 (inert parity; B22 quota is 5)
VAR b22_undo10 = () // P3(B22): GM undo stack slot 10 (inert parity; B22 quota is 5)
VAR b22_undo11 = () // P3(B22): GM undo stack slot 11 (inert parity; B22 quota is 5)
VAR b22_gwm_undo1 = ()
VAR b22_gwm_undo2 = ()
VAR b22_gwm_undo3 = ()
VAR b22_gwm_undo4 = ()
VAR b22_gwm_undo5 = ()
VAR b22_gwm_undo6 = () // P3(B22): GWM undo stack slot 6 (inert parity; B22 quota is 1)
VAR b22_gwm_undo7 = () // P3(B22): GWM undo stack slot 7 (inert parity; B22 quota is 1)
VAR b22_gwm_undo8 = () // P3(B22): GWM undo stack slot 8 (inert parity; B22 quota is 1)
VAR b22_gwm_undo9 = () // P3(B22): GWM undo stack slot 9 (inert parity; B22 quota is 1)
VAR b22_pouch_rolled = 0 // P3(B22): inert parity (B20 Veteran pouch flag; B22 pouch is the entry RNT+20 roll, no Back loop)

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b22_reset_gear() ===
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
~ b22_has_bow = 0
~ b22_arrows = 0
~ b22_kai_weapon = "" // P3(B22): gear reset (Kai Weapon picked after kit; Restart clears)
~ b22_kai_weapon_type = "" // P3(B22): gear reset (see above)
~ b22_has_quiver = 0
~ b22_has_onyx_key = 0
~ b22_has_green_gem = 0
~ b22_has_platinum_amulet = 0
~ b22_has_power_spike = 0
~ b22_has_korlinium = 0
~ b22_has_dessi = 0
~ b22_has_vashna = 0
~ b22_has_helshezag = 0
~ b22_has_silver_bow = 0
~ b22_has_silver_bracers = 0
~ b22_has_jewelled_mace = 0
~ b22_has_kagonite = 0
~ b22_has_rope = 0
~ b22_has_sabito = 0
~ b22_has_stone_bowl = 0
~ b22_has_crystal_tiara = 0
~ b22_has_coil_rope = 0
~ b22_has_small_sack = 0
~ b22_has_spyglass = 0
~ b22_has_iron_key = 0
~ b22_has_talisman_of_ishir = 0
~ b22_has_matho_potion = 0
~ b22_has_oede = 0
~ b22_has_tinderbox = 0
~ b22_has_blanket = 0
~ b22_has_boar_whip = 0
~ b22_has_hammer = 0
~ b22_has_lantern = 0
~ b22_has_mirror = 0
~ b22_has_tobacco = 0
~ b22_has_military_pass = 0
~ b22_has_map_palmyrion = 0
~ b22_has_flask_of_aquas = 0
~ b22_has_sun_crystal = 0
~ b22_has_silver_seal = 0
~ b22_has_helmet = 0
~ b22_has_breastplate = 0
~ b22_has_naphtha_bomb = 0
~ b22_has_platinum_ingot = 0
~ b22_has_iron_disc = 0
~ b22_has_bronze_disc = 0
~ b22_has_ruby_ring = 0
~ b22_has_gold_cup = 0
~ b22_has_black_clasp = 0
~ b22_has_wolfs_bane_amulet = 0
~ b22_has_tome_of_darkness = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_has_kunae_ring = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_has_nzapok_amulet = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_has_scarab_wingless_dragon = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_has_blue_diamond = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_has_shamath_potion = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_has_muntaag_honey = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_has_moonstone = 0 // P2(B22): reset (forced sect1)
~ b22_has_temujun_ring = 0 // P2(B22): reset (sect102)
~ b22_has_iron_skull = 0 // P2(B22): reset (sect108)
~ b22_has_siyen_crown = 0 // P2(B22): reset (sect117)
~ b22_has_kutyan_emerald = 0 // P2(B22): reset (sect215)
~ b22_has_hourglass = 0 // P2(B22): reset (shop sect62)
~ b22_has_scented_oil = 0 // P2(B22): reset (vendor sect142)
~ b22_has_candles = 0 // P2(B22): reset (vendor sect142)
~ b22_has_slippers = 0 // P2(B22): reset (vendor sect142)
~ b22_has_copper_cup = 0 // P2(B22): reset (vendor sect142)
~ b22_has_lyre = 0 // P2(B22): reset (vendor sect142)
~ b22_has_chalk_ball = 0 // P2(B22): reset (vendor sect142)
~ b22_has_flute = 0 // P2(B22): reset (kit setter P3)
~ b22_has_mustow = 0 // P2(B22): reset (shop sect7)
~ b22_has_sebaris = 0 // P2(B22): reset (shop sect7)
~ b22_has_gallowbrush = 0 // P2(B22): reset (shop sect324)
~ b22_has_alether = 0 // P2(B22): reset (shops sects7/324)
~ b22_alether_active = 0 // P5(B22): reset (Alether drink hook)
~ b22_kai_named_delta = 0 // P5(B22): reset
~ b22_combat_cs_mod = 0 // P5(B22): reset
~ b22_survive_rounds = 0 // P5(B22): reset
~ b22_cowana = 0 // P2(B22): reset (sect317)
~ b22_bow_confiscated = 0 // P2(B22): reset (sect82)
~ b22_haggle7 = 0 // P2(B22): reset (sect79)
~ b22_has_astrology = 0 // P2(B22): reset (wizard P3)
~ b22_has_herbmastery = 0 // P2(B22): reset (wizard P3)
~ b22_has_elementalism = 0 // P2(B22): reset (wizard P3)
~ b22_has_bardsmanship = 0 // P2(B22): reset (wizard P3)
~ b22_has_skarn_ska = 0 // P3(B22): clone-parity toggle reset (0 B22 sect setters; inert)
~ b22_undead_foe = 0
~ b22_lost_item = ""
~ b22_last_starve = 3
~ b22_has_silver_clasp = 0 // P2(B22): reset
~ b22_has_leonghi_scroll = 0 // P2(B22): reset
~ b22_has_emerald_medallion = 0 // P2(B22): reset
~ b22_has_seota_dust = 0 // P2(B22): reset
~ b22_has_talisman_defiance = 0 // P2(B22): reset
~ b22_has_eye_lhaz = 0 // P2(B22): reset
~ b22_has_crystal_prism = 0 // P2(B22): reset
~ b22_has_steel_flask = 0 // P2(B22): reset
~ b22_has_pewter_goblet = 0 // P2(B22): reset
~ b22_has_quill_pen = 0 // P2(B22): reset
~ b22_has_pot_of_ink = 0 // P2(B22): reset
~ b22_has_whip = 0 // P2(B22): reset
~ b22_has_nhang_doll = 0 // P2(B22): reset
~ b22_has_scava = 0 // P2(B22): reset
~ b22_liera = 0 // P2(B22): reset
~ b22_gear_confiscated = 0 // P2(B22): reset
~ b22_all_confiscated = 0 // P2(B22): reset
~ b22_gold_confiscated = 0 // P2(B22): reset
~ b22_weapons_confiscated = 0 // P2(B22): reset
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b22_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b22_gwm = ()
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
~ b22_undo1 = ()
~ b22_undo2 = ()
~ b22_undo3 = ()
~ b22_undo4 = ()
~ b22_undo5 = ()
~ b22_undo6 = ()
~ b22_undo7 = ()
~ b22_undo8 = ()
~ b22_undo9 = ()
~ b22_undo10 = ()
~ b22_undo11 = () // P3(B22): GM undo slot 11 (Veteran pick 11)
~ b22_gwm_undo1 = ()
~ b22_gwm_undo2 = ()
~ b22_gwm_undo3 = ()
~ b22_gwm_undo4 = ()
~ b22_gwm_undo5 = ()
~ b22_gwm_undo6 = ()
~ b22_gwm_undo7 = ()
~ b22_gwm_undo8 = ()
~ b22_gwm_undo9 = () // P3(B22): GWM undo slot 9 (Veteran pick 9)
~ b22_pouch_rolled = 0
~ b22_visited_bisutan = 0 // P3(B22): creation reset (veteran builder sets it)
~ b22_imp_animal_mastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b22_imp_assimilance = 0 // P3(B22): creation reset (sync sets flags-only)
~ b22_imp_astrology = 0 // P3(B22): creation reset (sync sets flags-only)
~ b22_imp_herbmastery = 0 // P3(B22): creation reset (sync sets flags-only)
~ b22_imp_elementalism = 0 // P3(B22): creation reset (sync sets flags-only)
~ b22_imp_bardsmanship = 0 // P3(B22): creation reset (sync sets flags-only)
~ b22_psi_immune = 0
~ b22_kai_immune = 0
~ b22_ray_only = 0
~ b22_allbutkai_immune = 0
~ b22_alether_active = 0 // P5(B22): Alether active reset
~ b22_kai_named_delta = 0 // P5(B22): creation reset
~ b22_combat_cs_mod = 0 // P5(B22): creation reset
~ b22_survive_rounds = 0 // P5(B22): creation reset
~ b22_kai_ray_used = 0
~ b22_force_unarmed = 0
~ b22_unarmed_rounds = 0
~ b22_win_rounds = 0
~ b22_kai_surge = 0
~ b22_kai_bonus = 8
~ b22_deliverance_used = 0
~ b22_curing_used = 0 // P3(B22): Curing cap accumulator (creation-only reset; capped tick fn)
~ b22_kai_name = "" // P3(B22): Kai name reset (creation-only; finish_kit gear reset keeps it)
~ b22_psychic_double = 0
~ b22_guardian_double = 0
~ b22_kai_half = 0
~ b22_flat_lloss = 0
~ b22_somm_barred = 0
~ b22_twohand_gate = 0
~ b22_undead_double = 0
~ b22_undead_foe = 0
~ b22_spike_dagger = 0
~ b22_ignore_rounds = 0
~ b22_kai_cost = 1
~ b22_tagazin_margin = 0 // P3: clone VAR reset (0 B22 setters; clone parity)
~ b22_capped_lw_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b22_capped_foe_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ v10_red = 0 // P3(B22): toolkit vestigial VAR reset (0 B22 setters)
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b22_reset_gear()
~ return 1

// P3(B22): sync P2 new-discipline gate toggles from grand_master (the P2
// sect gates read b22_has_astrology/herbmastery/elementalism/
// bardsmanship). Called on every pick-loop entry, at review, and in
// finish_kit (b22_reset_gear clears the toggles, disciplines survive).
=== function b22_sync_new_discs() ===
{ grand_master ? Astrology:
    ~ b22_has_astrology = 1
- else:
    ~ b22_has_astrology = 0
}
{ grand_master ? Herbmastery:
    ~ b22_has_herbmastery = 1
- else:
    ~ b22_has_herbmastery = 0
}
{ grand_master ? Elementalism:
    ~ b22_has_elementalism = 1
- else:
    ~ b22_has_elementalism = 0
}
{ grand_master ? Bardsmanship:
    ~ b22_has_bardsmanship = 1
- else:
    ~ b22_has_bardsmanship = 0
}
// P3(B22): Superior improved-discipline flags (imprvdsc.htm Superior
// list: Animal Mastery, Assimilance, Astrology, Herbmastery,
// Elementalism, Bardsmanship). Flag = veteran Superior rank held AND
// the base discipline picked. Flags only: no B22 sect or combat reader
// consumes them (sect234 improved-Assimilance prose is reached via the
// sect24 rank+base-discipline gate; see decisions wiz-improved).
{ veteran_mode == 1 and grand_master ? AnimalMastery:
    ~ b22_imp_animal_mastery = 1
- else:
    ~ b22_imp_animal_mastery = 0
}
{ veteran_mode == 1 and grand_master ? Assimilance:
    ~ b22_imp_assimilance = 1
- else:
    ~ b22_imp_assimilance = 0
}
{ veteran_mode == 1 and grand_master ? Astrology:
    ~ b22_imp_astrology = 1
- else:
    ~ b22_imp_astrology = 0
}
{ veteran_mode == 1 and grand_master ? Herbmastery:
    ~ b22_imp_herbmastery = 1
- else:
    ~ b22_imp_herbmastery = 0
}
{ veteran_mode == 1 and grand_master ? Elementalism:
    ~ b22_imp_elementalism = 1
- else:
    ~ b22_imp_elementalism = 0
}
{ veteran_mode == 1 and grand_master ? Bardsmanship:
    ~ b22_imp_bardsmanship = 1
- else:
    ~ b22_imp_bardsmanship = 0
}
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b22_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b22_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b22_undo1 = d
}
{ n == 1:
    ~ b22_undo2 = d
}
{ n == 2:
    ~ b22_undo3 = d
}
{ n == 3:
    ~ b22_undo4 = d
}
{ n == 4:
    ~ b22_undo5 = d
}
{ n == 5:
    ~ b22_undo6 = d
}
{ n == 6:
    ~ b22_undo7 = d
}
{ n == 7:
    ~ b22_undo8 = d
}
{ n == 8:
    ~ b22_undo9 = d
}
{ n == 9:
    ~ b22_undo10 = d
}
{ n == 10:
    ~ b22_undo11 = d
}
~ grand_master += d
->->

=== b22_undo_gm ===
// R1: lower branches also clear higher slots (GWM-undo parity; defensive).
~ temp n = LIST_COUNT(grand_master)
{ n == 11:
    ~ grand_master -= b22_undo11
    ~ b22_undo11 = ()
}
{ n == 10:
    ~ grand_master -= b22_undo10
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 9:
    ~ grand_master -= b22_undo9
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 8:
    ~ grand_master -= b22_undo8
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 7:
    ~ grand_master -= b22_undo7
    ~ b22_undo7 = ()
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 6:
    ~ grand_master -= b22_undo6
    ~ b22_undo6 = ()
    ~ b22_undo7 = ()
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 5:
    ~ grand_master -= b22_undo5
    ~ b22_undo5 = ()
    ~ b22_undo6 = ()
    ~ b22_undo7 = ()
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 4:
    ~ grand_master -= b22_undo4
    ~ b22_undo4 = ()
    ~ b22_undo5 = ()
    ~ b22_undo6 = ()
    ~ b22_undo7 = ()
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 3:
    ~ grand_master -= b22_undo3
    ~ b22_undo3 = ()
    ~ b22_undo4 = ()
    ~ b22_undo5 = ()
    ~ b22_undo6 = ()
    ~ b22_undo7 = ()
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 2:
    ~ grand_master -= b22_undo2
    ~ b22_undo2 = ()
    ~ b22_undo3 = ()
    ~ b22_undo4 = ()
    ~ b22_undo5 = ()
    ~ b22_undo6 = ()
    ~ b22_undo7 = ()
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
{ n == 1:
    ~ grand_master -= b22_undo1
    ~ b22_undo1 = ()
    ~ b22_undo2 = ()
    ~ b22_undo3 = ()
    ~ b22_undo4 = ()
    ~ b22_undo5 = ()
    ~ b22_undo6 = ()
    ~ b22_undo7 = ()
    ~ b22_undo8 = ()
    ~ b22_undo9 = ()
    ~ b22_undo10 = ()
    ~ b22_undo11 = ()
}
->->

=== function b22_gwm_can_undo(quota) ===
{ LIST_COUNT(b22_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b22_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b22_gwm_learn(w) ===
~ temp n = LIST_COUNT(b22_gwm)
{ n == 0:
    ~ b22_gwm_undo1 = w
}
{ n == 1:
    ~ b22_gwm_undo2 = w
}
{ n == 2:
    ~ b22_gwm_undo3 = w
}
{ n == 3:
    ~ b22_gwm_undo4 = w
}
{ n == 4:
    ~ b22_gwm_undo5 = w
}
{ n == 5:
    ~ b22_gwm_undo6 = w
}
{ n == 6:
    ~ b22_gwm_undo7 = w
}
{ n == 7:
    ~ b22_gwm_undo8 = w
}
{ n == 8:
    ~ b22_gwm_undo9 = w
}
~ b22_gwm += w
->->

=== b22_gwm_undo ===
~ temp n = LIST_COUNT(b22_gwm)
{ n == 9:
    ~ b22_gwm -= b22_gwm_undo9
    ~ b22_gwm_undo9 = ()
}
{ n == 8:
    ~ b22_gwm -= b22_gwm_undo8
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ n == 7:
    ~ b22_gwm -= b22_gwm_undo7
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ n == 6:
    ~ b22_gwm -= b22_gwm_undo6
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ n == 5:
    ~ b22_gwm -= b22_gwm_undo5
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ n == 4:
    ~ b22_gwm -= b22_gwm_undo4
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ n == 3:
    ~ b22_gwm -= b22_gwm_undo3
    ~ b22_gwm_undo3 = ()
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ n == 2:
    ~ b22_gwm -= b22_gwm_undo2
    ~ b22_gwm_undo2 = ()
    ~ b22_gwm_undo3 = ()
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ n == 1:
    ~ b22_gwm -= b22_gwm_undo1
    ~ b22_gwm_undo1 = ()
    ~ b22_gwm_undo2 = ()
    ~ b22_gwm_undo3 = ()
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
->->

=== function b22_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b22_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b22_has_bow + b22_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b22_can_take_bow() ===
{ b22_bow_held() == 1:
    ~ return 0
}
{ b22_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// P3(B22): Senior/Veteran dispatcher. Pack cap 10 is set here and again
// in b22_wiz_reset before any pack offer on either path.
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero or Veteran hero from Book 21?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->


// Veteran: manual reconstruction of a Book 21 completer (no cross-book
// save import exists in this engine -- each book is a standalone Ink
// compile, so the veteran records their Book 21 character here; B20
// veteran pattern scaled to the first Grand Master carry-over):
// CS stepper 26-35 / END stepper 32-41 (= Book 21 creation ranges folded
// with the advancement excess +1 CS / +2 END), carried Gold stepper
// 0-50 + fresh pouch roll once cap 50, disciplines quota 6 (the 5
// carried from Book 21 + 1 new pick), GWM quota 2 when the discipline
// is held (Senior 1 + 1 per completed adventure), carried Kai Weapon
// picker (already possessed -- picker only, no random generate),
// Weapons picker <=2 + Bow/Quiver, pocket Specials Yes/No, Pack
// Rope/Flute/Laumspur-1-dose/Meals stepper. NO kit repick. NO
// Sommerswerd/Platinum steps (the Book 21 reset made neither
// attainable in Book 21). Moonstone is NOT granted here (forced
// record at sect1 for both paths).
=== veteran_character ===
~ b22_wiz_reset()
~ veteran_mode = 1
~ b22_visited_bisutan = 1
~ lw_cs = 26
~ lw_end_max = 32
~ lw_end = 32
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
~ temp kai_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (26-35). Carried from Book 21, +1 folded in for the new rank.**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (32-41). Carried from Book 21, +2 folded in for the new rank.**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold {gold} (0-50). Fresh pouch roll on Keep.**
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
~ temp pouch_vet = 0
~ temp pouch_before_vet = gold
{ b22_pouch_rolled == 0:
    ~ pouch_vet = roll_rnt() + 20
    ~ add_gold(pouch_vet)
    ~ b22_pouch_rolled = 1
    { gold - pouch_before_vet > 0:
        {""}**Pouch +{gold - pouch_before_vet} Nobles. Gold {gold}/50.**
    }
    { gold - pouch_before_vet == 0:
        {""}**Pouch full. Gold {gold}/50.**
    }
}
-> vet_disc
- (vet_disc)
~ b22_sync_new_discs()
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern). R1: clear BEFORE the quota divert (was skipped at quota).
{ b22_has_gm(GrandWeaponmastery) == 0:
    ~ b22_gwm = ()
    ~ b22_gwm_undo1 = ()
    ~ b22_gwm_undo2 = ()
    ~ b22_gwm_undo3 = ()
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= 6:
    -> vet_disc_review
}
{""}**Veteran: choose 6 Grand Master Disciplines (5 carried from Book 21 + 1 new). ({6 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Superior.**
+ { page == 0 and not b22_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b22_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b22_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b22_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b22_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b22_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b22_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b22_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b22_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b22_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b22_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b22_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b22_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b22_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b22_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b22_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b22_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b22_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b22_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b22_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b22_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b22_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b22_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b22_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 3 and not b22_has_gm(Astrology) } [Astrology] **Astrology** -> b22_learn_gm(Astrology) -> vet_disc
+ { page == 3 and not b22_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b22_learn_gm(Herbmastery) -> vet_disc
+ { page == 3 and not b22_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b22_learn_gm(Elementalism) -> vet_disc
+ { page == 3 and not b22_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b22_learn_gm(Bardsmanship) -> vet_disc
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
+ { b22_gm_can_undo(6) == 1 } [Undo last] **Undo last** -> b22_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
~ b22_sync_new_discs()
{""}**Picked 6: {grand_master}. Rank Kai Grand Master Superior.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b22_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b22_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b22_gwm = ()
    ~ b22_gwm_undo1 = ()
    ~ b22_gwm_undo2 = ()
    ~ b22_gwm_undo3 = ()
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
    -> vet_kai_pick
}
- (vet_gwm_pick)
{ LIST_COUNT(b22_gwm) >= 2:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 2 weapons (1 carried Senior mastery + 1 for completing Book 21). ({2 - LIST_COUNT(b22_gwm)} left.) Picked: {b22_gwm}.**
+ { wm_page == 0 and not (b22_gwm ? GWM_Axe) } [Axe] **Axe** -> b22_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_Sword) } [Sword] **Sword** -> b22_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b22_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b22_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_Mace) } [Mace] **Mace** -> b22_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b22_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Spear) } [Spear] **Spear** -> b22_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b22_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b22_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b22_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b22_gwm_can_undo(2) == 1 } [Undo last] **Undo last** -> b22_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 2: {b22_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_kai_pick
+ [Undo last] **Undo last** -> b22_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_pick)
{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**
+ { kai_page == 0 } [Axe Spawnsmite] **Axe Spawnsmite** ->
    ~ b22_kai_weapon = "Spawnsmite"
    ~ b22_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b22_kai_weapon = "Alema"
    ~ b22_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b22_kai_weapon = "Magnara"
    ~ b22_kai_weapon_type = "Axe"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b22_kai_weapon = "Sunstrike"
    ~ b22_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b22_kai_weapon = "Kaistar"
    ~ b22_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b22_kai_weapon = "Valiance"
    ~ b22_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b22_kai_weapon = "Ulnarias"
    ~ b22_kai_weapon_type = "Sword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b22_kai_weapon = "Raumas"
    ~ b22_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b22_kai_weapon = "Illuminatus"
    ~ b22_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b22_kai_weapon = "Firefall"
    ~ b22_kai_weapon_type = "Broadsword"
    -> vet_kai_review
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> vet_kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> vet_kai_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_kai_review)
{""}**Carried Kai Weapon: {b22_kai_weapon_type} {b22_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b22_kai_weapon = ""
    ~ b22_kai_weapon_type = ""
    -> vet_kai_pick
+ [Restart Veteran] **Restart Veteran** -> veteran_character
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b22_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b22_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b22_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b22_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b22_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b22_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b22_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b22_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b22_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b22_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b22_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b22_has_bow == 1 or b22_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b22_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b22_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b22_has_quiver = 1
    ~ b22_arrows = 6
    -> vet_sp_temujun
+ [No Quiver] **No Quiver** ->
    ~ b22_has_quiver = 0
    ~ b22_arrows = 0
    -> vet_sp_temujun
+ [Back] **Back** -> vet_bow
- (vet_sp_temujun)
{""}**Veteran: carry Temujun's Ring? (Special Item)**
+ [Yes Temujun's Ring] **Yes Temujun's Ring** ->
    ~ b22_has_temujun_ring = 1
    -> vet_sp_ironskull
+ [No Temujun's Ring] **No Temujun's Ring** ->
    ~ b22_has_temujun_ring = 0
    -> vet_sp_ironskull
+ [Back] **Back** -> vet_quiver
- (vet_sp_ironskull)
{""}**Veteran: carry Iron Skull? (Special Item)**
+ [Yes Iron Skull] **Yes Iron Skull** ->
    ~ b22_has_iron_skull = 1
    -> vet_sp_siyen
+ [No Iron Skull] **No Iron Skull** ->
    ~ b22_has_iron_skull = 0
    -> vet_sp_siyen
+ [Back] **Back** -> vet_sp_temujun
- (vet_sp_siyen)
{""}**Veteran: carry Siyen Crown? (Special Item)**
+ [Yes Siyen Crown] **Yes Siyen Crown** ->
    ~ b22_has_siyen_crown = 1
    -> vet_sp_kutyan
+ [No Siyen Crown] **No Siyen Crown** ->
    ~ b22_has_siyen_crown = 0
    -> vet_sp_kutyan
+ [Back] **Back** -> vet_sp_ironskull
- (vet_sp_kutyan)
{""}**Veteran: carry Kutyan Emerald? (Special Item)**
+ [Yes Kutyan Emerald] **Yes Kutyan Emerald** ->
    ~ b22_has_kutyan_emerald = 1
    -> vet_pack_rope
+ [No Kutyan Emerald] **No Kutyan Emerald** ->
    ~ b22_has_kutyan_emerald = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_siyen
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b22_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b22_has_rope = 1
    -> vet_pack_flute
+ [No Rope] **No Rope** ->
    ~ b22_has_rope = 0
    -> vet_pack_flute
+ [Back] **Back** -> vet_sp_kutyan
- (vet_pack_flute)
~ temp pack_now_flute = pack_used()
{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**
+ { has_backpack == 1 and (b22_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->
    ~ b22_has_flute = 1
    -> vet_pack_laumspur
+ [No Flute] **No Flute** ->
    ~ b22_has_flute = 0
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
~ b22_sync_new_discs()
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b22_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b22_bow_held() == 1 and b22_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b22_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Weapons {weapons}. Bow {b22_has_bow}. Arrows {b22_arrows}. Kai Weapon {b22_kai_weapon_type} {b22_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b22_special_count()} incl. toggles). Flute {b22_has_flute}. Rank Kai Grand Master Superior.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ b22_sync_new_discs()
~ lw_end = lw_end_max
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b22_special_count()} incl. toggles), Weapons {weapons}, Bow {b22_has_bow}, Arrows {b22_arrows}. Laumspur doses {laumspur}. Flute {b22_has_flute}. Kai Weapon {b22_kai_weapon_type} {b22_kai_weapon}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Improved Superior disciplines recorded (flags only) - Animal Mastery {b22_imp_animal_mastery}, Assimilance {b22_imp_assimilance}, Astrology {b22_imp_astrology}, Herbmastery {b22_imp_herbmastery}, Elementalism {b22_imp_elementalism}, Bardsmanship {b22_imp_bardsmanship}. Rank Kai Grand Master Superior.**
->->

// P3(B22): Senior creation in print order (gamerulz stats -> kainame ->
// discplnz 5-of-16 -> GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo quota
// helpers are count-based (b22_gm_can_undo(quota)); slots above the New
// quotas (GM 5 / GWM 1) stay declared+reset and serve the Veteran
// quotas (GM 6 / GWM 2) on that path.
=== new_character_new ===
~ b22_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = roll_rnt() + 20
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
    ~ gold = roll_rnt() + 20
    -> stats_stage
- (name_stage)
{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**
+ [Generate a Kai name] **Generate a Kai name** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b22_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b22_kai_name = ""
{ kai_name_pre == 0:
    ~ b22_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b22_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b22_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b22_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b22_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b22_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b22_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b22_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b22_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b22_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b22_kai_name = b22_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b22_kai_name = b22_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b22_kai_name = b22_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b22_kai_name = b22_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b22_kai_name = b22_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b22_kai_name = b22_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b22_kai_name = b22_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b22_kai_name = b22_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b22_kai_name = b22_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b22_kai_name = b22_kai_name + "Shield"
}
{""}**Your Kai name is {b22_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b22_kai_name = "your own Kai name"
    -> pick
- (pick)
~ b22_sync_new_discs()
// P3(B22): clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern) + sync new-discipline gate toggles. R1: clear BEFORE the quota divert.
{ b22_has_gm(GrandWeaponmastery) == 0:
    ~ b22_gwm = ()
    ~ b22_gwm_undo1 = ()
    ~ b22_gwm_undo2 = ()
    ~ b22_gwm_undo3 = ()
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
}
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b22_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b22_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b22_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b22_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b22_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b22_learn_gm(Deliverance) -> pick
+ { page == 0 and not b22_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b22_learn_gm(Assimilance) -> pick
+ { page == 1 and not b22_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b22_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b22_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b22_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b22_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b22_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b22_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b22_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b22_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b22_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b22_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b22_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b22_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b22_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b22_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b22_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b22_has_gm(Astrology) } [Astrology] **Astrology** -> b22_learn_gm(Astrology) -> pick
+ { page == 3 and not b22_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b22_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b22_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b22_learn_gm(Elementalism) -> pick
+ { page == 3 and not b22_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b22_learn_gm(Bardsmanship) -> pick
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
+ { b22_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b22_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b22_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b22_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b22_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b22_gwm = ()
    ~ b22_gwm_undo1 = ()
    ~ b22_gwm_undo2 = ()
    ~ b22_gwm_undo3 = ()
    ~ b22_gwm_undo4 = ()
    ~ b22_gwm_undo5 = ()
    ~ b22_gwm_undo6 = ()
    ~ b22_gwm_undo7 = ()
    ~ b22_gwm_undo8 = ()
    ~ b22_gwm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b22_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b22_gwm)} left.) Picked: {b22_gwm}.**
+ { wm_page == 0 and not (b22_gwm ? GWM_Axe) } [Axe] **Axe** -> b22_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_Sword) } [Sword] **Sword** -> b22_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b22_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b22_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b22_gwm ? GWM_Mace) } [Mace] **Mace** -> b22_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b22_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Spear) } [Spear] **Spear** -> b22_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b22_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b22_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b22_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b22_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b22_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b22_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b22_reset_gear()
~ b22_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b22_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b22_has_bow}. Arrows {b22_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Quarterstaff) and b22_wiz_weapons_total() < 2 } [Quarterstaff (Weapons)] **Quarterstaff (Weapons)** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b22_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b22_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b22_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b22_has_quiver = 1
    ~ b22_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b22_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b22_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b22_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Sword) and b22_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b22_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b22_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b22_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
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
    ~ b22_kai_weapon = "Spawnsmite"
    ~ b22_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b22_kai_weapon = "Alema"
    ~ b22_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b22_kai_weapon = "Magnara"
    ~ b22_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b22_kai_weapon = "Sunstrike"
    ~ b22_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b22_kai_weapon = "Kaistar"
    ~ b22_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b22_kai_weapon = "Valiance"
    ~ b22_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b22_kai_weapon = "Ulnarias"
    ~ b22_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b22_kai_weapon = "Raumas"
    ~ b22_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b22_kai_weapon = "Illuminatus"
    ~ b22_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b22_kai_weapon = "Firefall"
    ~ b22_kai_weapon_type = "Broadsword"
    -> kai_review
+ [Generate at random] **Generate at random** -> kai_gen
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> kai_pick
- (kai_review)
{""}**Kai Weapon: {b22_kai_weapon_type} {b22_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b22_kai_weapon = ""
    ~ b22_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b22_kai_weapon = ""
~ b22_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b22_kai_weapon = "Spawnsmite"
    ~ b22_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b22_kai_weapon = "Alema"
    ~ b22_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b22_kai_weapon = "Magnara"
    ~ b22_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b22_kai_weapon = "Sunstrike"
    ~ b22_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b22_kai_weapon = "Kaistar"
    ~ b22_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b22_kai_weapon = "Valiance"
    ~ b22_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b22_kai_weapon = "Ulnarias"
    ~ b22_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b22_kai_weapon = "Raumas"
    ~ b22_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b22_kai_weapon = "Illuminatus"
    ~ b22_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b22_kai_weapon = "Firefall"
    ~ b22_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b22_kai_weapon_type} {b22_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b22_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b22_bow_held() == 1 and b22_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b22_special_count()} incl. toggles), Weapons {weapons}, Bow {b22_has_bow}, Silver Bow {b22_has_silver_bow}, Arrows {b22_arrows}, Kai Weapon {b22_kai_weapon_type} {b22_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b22_gwm}. Kai name {b22_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
