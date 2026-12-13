// === FINAL STATUS (Book 21, P6+QA-GATE complete; R1 review Dec 10; R2 review: ->-> tunnel-return crash fix sects30/132/142/155/184/242/249/317 + label/audit hardening) ===
// B21 is a series reset (decisions.log p0-reset): NEW-ONLY Senior Kai Grand
// Master wizard (pick 5 of 16 GM disciplines, GWM mastery 1, kit pick 5
// max 2 Weapons with Flute in / Broadsword out, Kai Weapon +5 base with
// situational bonuses INERT, Kai-name generate stage). NO Veteran path, NO
// carry-over, NO Sommerswerd/Platinum wizard grants (clone toggles/helpers
// stay inert parity only; the wizard never sets Sommerswerd). Curing tick
// is WIRED capped at 10 END/adventure (discplnz Curing entry; b21_curing_used
// accumulator, wired by enrich_p3 generic pass x327 healing(0) knots).
// Psi-surge stacks with Kai-surge (P0 ruling; only Kai-surge/Mindblast are
// mutually exclusive per discplnz). Combat immunity/temp/evade-rounds were
// coded at P5 and bow firing gates/spends at P4 (TODO 0 at P6).
// ===
// rules.ink - Book 21 per-book extensions + character-creation wizard.
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P3 (Dec 10): wizard re-derived from B21 frontmatter XHTML gamerulz/
// discplnz/equipmnt/kainame/levels (see decisions.log p3-*/wiz-*): CS
// RNT+25 / END RNT+30 / Gold RNT+20 cap 50, 5-of-16 GM (12 prior pool +
// Astrology/Herbmastery/Elementalism/Bardsmanship), GWM 1 mastery, kit
// 5-of-10 max 2 Weapons, Kai Weapon 1-of-10-or-RNT (+5 when wielded).
// Rank is static Kai Grand Master Senior (levels.htm lists Senior as the
// New Order starting rank; no derived tier counts in B21). P2 mechanics
// (gates/takes/gold/meals basic/drains/FP/shops) are in enrich_p2; P3
// enrich pass upgrades meal hunted prints + codes the 15 deferred RNT
// sects + wires the capped Curing tick. See decisions.log p3-*.
// P0: Grand Master disciplines (16 in B21; the grand_master LIST holds the
// discipline tokens, empty until the wizard picks 5). All Kai+Magnakai
// retained in the Retained list below, populated by default in wiz_reset;
// toolkit disciplines stays ().
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship // P3(B21): 16 GM disciplines (discplnz: 12 prior pool + Astrology/Herbmastery/Elementalism/Bardsmanship)
VAR grand_master = ()

=== function b21_has_gm(d) ===
~ return grand_master ? d

// Rank helpers (B20-clone parity, INERT in B21): B21 rank is static Kai
// Grand Master Senior (levels.htm starting rank, 5 disciplines picked in
// the wizard; B21 print gives no in-book count-derived tiers). These
// count-threshold helpers are retained only so clone readers stay inert
// at count 5 (Kai-ray >=11 and Sun Knight >=6 never fire; guardian_double/
// twohand_gate have 0 B21 setters). R2 note: b21_is_guardian itself returns
// 1 at the Senior quota (>=5) -- it stays inert only because its sole reader
// is gated on the 0-setter guardian_double VAR. P5 verdict: INERT at the Senior
// 5-of-16 quota (asserted in enrich_p5); no B21 tier gates are coded.
=== function b21_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b21_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// Sun Knight rank helper (6+ GM disciplines; inert parity -- no tier
// gates coded at the P5 audit, unreachable at Senior 5-of-16).
=== function b21_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Sun Lord rank helper (7+ GM disciplines; inert parity -- no tier gates
// coded at the P5 audit, no improved-tier attack hooks).
=== function b21_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

// Sun Thane rank helper (8+ GM disciplines); Senior picks exactly 5
// (never >=8); inert parity, no tier gates coded at P5.
=== function b21_is_sun_thane() ===
{ LIST_COUNT(grand_master) >= 8:
    ~ return 1
}
~ return 0

// Grand Thane rank helper (9+ GM disciplines); Senior picks exactly 5
// (never >=9); inert parity, no tier gates coded at P2/P5.
=== function b21_is_grand_thane() ===
{ LIST_COUNT(grand_master) >= 9:
    ~ return 1
}
~ return 0

// Grand Crown rank helper (10+ GM disciplines); Senior picks exactly 5
// (never >=10); inert parity, no tier gates coded at P5.
=== function b21_is_grand_crown() ===
{ LIST_COUNT(grand_master) >= 10:
    ~ return 1
}
~ return 0

// Sun Prince rank helper (11+ GM disciplines; inert parity -- B21 has no
// Veteran path and Senior picks 5, so the Kai-ray readers of this helper
// never fire; the P5 audit coded no tier mechanics.)
=== function b21_is_sun_prince() ===
{ LIST_COUNT(grand_master) >= 11:
    ~ return 1
}
~ return 0


// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b21_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each, Platinum Ingot 2 slots). Toolkit calls pack_used/add_pack;
// cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b21_has_rope + b21_has_sabito + b21_has_stone_bowl + b21_has_crystal_tiara + b21_has_coil_rope + b21_has_small_sack + b21_has_spyglass + b21_has_iron_key + b21_has_talisman_of_ishir + b21_has_matho_potion + b21_has_oede + b21_has_tinderbox + b21_has_blanket + b21_has_boar_whip + b21_has_hammer + b21_has_lantern + b21_has_mirror + b21_has_tobacco + b21_has_military_pass + b21_has_map_palmyrion + b21_has_flask_of_aquas + b21_has_naphtha_bomb + b21_has_platinum_ingot + b21_has_platinum_ingot + b21_has_shamath_potion + b21_has_muntaag_honey + b21_has_hourglass + b21_has_scented_oil + b21_has_candles + b21_has_slippers + b21_has_copper_cup + b21_has_lyre + b21_has_chalk_ball + b21_has_flute + b21_has_mustow + b21_has_sebaris + b21_has_gallowbrush + b21_has_alether + b21_cowana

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

LIST B20GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b21_gwm = ()


VAR b21_psi_immune = 0
VAR b21_kai_immune = 0
// P5(B21): families from source wordings -- F1 Mindblast-only (immune_mb
// arg=1 at call; Kai-surge/Psi-surge open) / F2 all-psychic-except-Kai-surge
// (this flag + immune_mb=1: Psi-surge/Mindblast blocked, Kai-surge open) /
// F3 immune-to-all (kai_immune=1 + immune_mb=1). B20 ray_only retained
// inert parity only (0 B21 setters; no Kai-ray in B21 Senior wizard).
VAR b21_ray_only = 0
VAR b21_allbutkai_immune = 0 // P5(B21): family-F2 setter sect-side, cleared at combat exits
VAR b21_alether_active = 0 // P5(B21): Alether +2 CS this combat (own VAR; toolkit alether_active is the B3 +4 form, never set in B21)
// P5: Kai-ray once-per-combat latch (reset at every combat-clone entry)
VAR b21_kai_ray_used = 0
VAR b21_force_unarmed = 0
VAR b21_unarmed_rounds = 0
VAR b21_win_rounds = 0
VAR b21_kai_surge = 0
VAR b21_kai_bonus = 8
VAR b21_deliverance_used = 0
VAR b21_curing_used = 0 // P3(B21): Curing END restored this adventure (discplnz cap 10/adventure)
VAR b21_kai_weapon = "" // P3(B21): Kai Weapon name (equipmnt table, e.g. Spawnsmite); empty = none held
VAR b21_kai_weapon_type = "" // P3(B21): Kai Weapon type Axe/Sword/Broadsword (GWM-type stacking)
VAR b21_kai_name = "" // P3(B21): Kai name from kainame generate stage (flavour only, no sect reads it)
VAR b21_has_bow = 0
VAR b21_arrows = 0
VAR b21_psychic_double = 0
VAR b21_guardian_double = 0
VAR b21_kai_half = 0
VAR b21_flat_lloss = 0
VAR b21_somm_barred = 0
VAR b21_twohand_gate = 0
VAR b21_undead_double = 0
VAR b21_spike_dagger = 0
VAR b21_ignore_rounds = 0
VAR b21_kai_cost = 1
VAR b21_tagazin_margin = 0
VAR b21_capped_lw_loss = 0
VAR b21_capped_foe_loss = 0

=== function b21_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b21_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b21_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b21_kai_weapon != "":
    ~ return 1
}
~ return 0

=== function b21_gwm_has_melee() ===
{ weapons ? Axe and b21_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b21_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b21_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b21_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b21_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b21_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b21_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b21_spike_dagger == 1 and b21_gwm ? GWM_Dagger:
    ~ return 1
}
// P3(B21): Kai Weapon counts for GWM when its type is mastered (equipmnt:
// GWM bonus for the Kai Weapon type stacks with the Kai Weapon +5).
{ b21_kai_weapon_type == "Axe" and b21_gwm ? GWM_Axe:
    ~ return 1
}
{ b21_kai_weapon_type == "Sword" and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ b21_kai_weapon_type == "Sword" and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
{ b21_kai_weapon_type == "Broadsword" and b21_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b21_somm_barred == 0 and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b21_somm_barred == 0 and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b21_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b21_has_1h() ===
// P0 clone: possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in rules/toolkit; earlier-book proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed tokens (parity classification; 0 B20 setters, R1).
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (0 grants in B21, parity terms);
// Broadsword is a B21 shop weapon (sect151 buy), never a B21 kit pick;
// Quarterstaff is a B21 kit pick and a 2H-classified token here.
// R1 parity: Somm term barred-guarded + spike_dagger term (latent parity with
// b21_wm_has_melee/b21_gwm_has_melee; setter sets disjoint today).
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
{ b21_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b21_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ b21_kai_weapon_type == "Axe":
    ~ return 1
}
{ b21_kai_weapon_type == "Sword":
    ~ return 1
}
~ return 0

=== function b21_gwm_has_1h() ===
// R1 parity: GWM mastered one-handed melee held (B17 two-handed-leg
// helper, 0 B20 setters): b21_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R1 parity: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b21_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b21_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b21_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b21_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b21_spike_dagger == 1 and b21_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b21_somm_barred == 0 and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b21_somm_barred == 0 and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b21_gwm ? GWM_Spear:
    ~ return 1
}
{ b21_kai_weapon_type == "Axe" and b21_gwm ? GWM_Axe:
    ~ return 1
}
{ b21_kai_weapon_type == "Sword" and b21_gwm ? GWM_Sword:
    ~ return 1
}
{ b21_kai_weapon_type == "Sword" and b21_gwm ? GWM_ShortSword:
    ~ return 1
}
~ return 0

=== function b21_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 parity (B17 two-handed fix; 0 B20 setters): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b21_has_1h). Possession proxy kept (no wielded state).
{ b21_force_unarmed == 1:
    ~ return 0
}
{ b21_twohand_gate == 1:
    { b21_has_gm(GrandWeaponmastery) == 1 and b21_is_sun_knight() == 1:
        { b21_gwm_has_melee() == 1:
            ~ return 5
        }
        { b21_has_retained(RetWeaponmastery) == 1 and b21_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b21_has_gm(GrandWeaponmastery) == 1 and b21_gwm_has_1h() == 1:
        ~ return 5
    }
    { b21_has_retained(RetWeaponmastery) == 1 and b21_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b21_has_gm(GrandWeaponmastery) == 1 and b21_gwm_has_melee() == 1:
    ~ return 5
}
{ b21_has_retained(RetWeaponmastery) == 1 and b21_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b21_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (bow-shot RNT mods land at P1/P4).
{ b21_has_gm(GrandWeaponmastery) == 1 and b21_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- psychic bonuses (Kai-surge / Psi-surge stack; Mindblast exclusive with Kai-surge) ----------

=== function b21_kai_active(immune_mb) ===
{ b21_kai_surge == 0:
    ~ return 0
}
{ b21_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b21_kai_immune == 1:
    ~ return 0
}
{ b21_psi_immune == 1:
    ~ return 0
}
{ b21_ray_only == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b21_psi_active(immune_mb) ===
// P3(B21): retained Psi-surge stacks with Kai-surge (P0 ruling; discplnz
// bars only Kai-surge+Mindblast simultaneously). When Kai-surge is active
// Psi-surge also applies (b21_bonus_psychic sums both; combat clones
// charge Kai-surge 1 END + Psi-surge 2 END per round). When Kai-surge is
// inactive the GM Mindblast fallback (+4 free) keeps precedence.
{ b21_psi_immune == 1:
    ~ return 0
}
{ b21_kai_immune == 1:
    ~ return 0
}
{ b21_ray_only == 1:
    ~ return 0
}
{ b21_allbutkai_immune == 1:
    ~ return 0
}
{ lw_end <= 6:
    ~ return 0
}
{ b21_kai_active(immune_mb) == 1:
    ~ return 1
}
// R2: defensive parity -- unreachable in combat clones (clone entry sets
// b21_kai_surge, so b21_kai_active above fires first when KaiSurge held);
// Kai-surge/Mindblast precedence is enforced by b21_bonus_psychic ordering.
{ b21_has_gm(KaiSurge) == 1 and immune_mb == 0:
    ~ return 0
}
~ return 1

=== function b21_bonus_psychic(immune_mb) ===
// P3(B21) priority: Kai-surge toggle +8 AND retained Psi-surge +4 stack
// (P0 ruling, see b21_psi_active); else GM Kai-surge Mindblast +4 free
// (lesser Kai-surge use, exclusive with Kai-surge per discplnz); else
// retained Psi-surge +4 (cost 2/round in combat fns); else retained
// Mindblast +2 free. Gates: surges need END>6; per-combat immunity flags;
// immune_mb arg blocks Mindblast only.
// P5(B21) immunity families (source wordings, sects43/50/60/94/120/162/
// 204/210/248/266/279/300/303): F1 immune-to-Mindblast (immune_mb=1 blocks
// GM Mindblast +4 and retained Mindblast +2; Kai-surge +8 and Psi-surge
// open) / F2 immune-to-all-psychic-except-Kai-surge (allbutkai flag +
// immune_mb=1: Psi-surge/Mindblast blocked, Kai-surge +8 open, no stack) /
// F3 immune-to-all (kai_immune=1 + immune_mb=1: every form blocked).
~ temp base = 0
{ b21_kai_active(immune_mb) == 1:
    ~ base = base + b21_kai_bonus
    { b21_psi_active(immune_mb) == 1:
        ~ base = base + 4
    }
}
{ base == 0 and b21_has_gm(KaiSurge) == 1 and immune_mb == 0 and b21_kai_immune == 0 and b21_ray_only == 0 and b21_allbutkai_immune == 0:
    ~ base = 4
}
{ base == 0 and b21_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ base == 0 and immune_mb == 0 and b21_kai_immune == 0 and b21_psi_immune == 0 and b21_ray_only == 0 and b21_allbutkai_immune == 0:
    ~ base = 2
}
{ b21_kai_half == 1:
    ~ base = base / 2
}
{ b21_psychic_double == 1:
    ~ base = base * 2
}
{ b21_guardian_double == 1 and b21_is_guardian() == 1 and b21_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b21_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1 parity: forced-unarmed rounds (0 B20 setters): weapon bonuses off (Sommerswerd +8
// cancelled here; WM/GWM suppressed in b21_bonus_weaponmastery).
{ b21_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1 parity: Sommerswerd barred this combat (0 B20 setters --
// B20 bars the Sommerswerd nowhere; reader only): Sommerswerd +8
// suppressed (player fights with another weapon; no wielded-weapon state).
{ b21_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1 (user-locked ruling, decisions.log p1-somm): Sommerswerd +4 CS in ALL
// combats while wielded, stacking the toolkit +8 (source gamerulz fn3 /
// sect90 fn8 wording "in addition to all other combat bonuses for this
// Special Item"; B18 sects98/344 + B19 P5 Somm+4 precedent is stacking).
// Parent ruling extends the B19 footnote-only (Plane of Darkness) scope to
// every combat; suppressed under the same force-unarmed/barred guards that
// cancel the toolkit +8 above. B21: 0 grants anywhere (parity term only;
// audited P5, re-verified R2).
{ has_sommerswerd() == 1 and b21_force_unarmed == 0 and b21_somm_barred == 0:
    ~ cs = cs + 4
}
// R2: inert parity in B21 (0 grants; no Skarn-Ska record sentence exists
// in B21 source -- was mis-cited here as sect50; B21 sect50 is the F3
// kai-immune combat): Skarn-Ska +5 CS in all combats
// while possessed/wielded (stacks with any sect temp mods, whose
// texts read "in addition to all other combat bonuses for this Special
// Item"); suppressed while forced unarmed (possession proxy, no
// wielded-weapon state -- as for the Sommerswerd +4 above).
{ b21_has_skarn_ska == 1 and b21_force_unarmed == 0:
    ~ cs = cs + 5
}
// P3(B21): Kai Weapon +5 CS base while wielded/possessed (equipmnt Kai
// Weapons table; possession proxy as Skarn/Somm+4, no wielded state).
// Situational higher bonuses (+6..+9 vs matching foe/place/time) stay
// INERT per P0 ruling (no per-sect conditions coded) -- P5 may census.
{ b21_kai_weapon != "" and b21_force_unarmed == 0:
    ~ cs = cs + 5
}
// R1: Kai Weapon held also cancels the toolkit -4 unarmed penalty
// (Kai Weapon is a wielded melee weapon carried as a Special Item, not
// in the weapons LIST, so unarmed_penalty() would otherwise net the
// +5 to +1 for Kai-only builds). Conditions mirror the penalty terms
// exactly; RetWeaponmastery holders take the undo below instead (one
// +4 cancel only, never both). R2 note: this block requires
// RetWeaponmastery ABSENT, but b21_wiz_reset always populates retained
// incl. RetWeaponmastery, so in B21 builds it never fires -- the live
// cancel is the RetWM undo below (exactly one +4 either way). Block
// kept as non-RetWM parity; p3/p6 locks assert fragment presence.
{ b21_kai_weapon != "" and b21_force_unarmed == 0 and b21_has_retained(RetWeaponmastery) == 0 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
// P5(B21): Alether +2 CS this combat while drunk (shops sects7/324
// wording; own VAR b21_alether_active set by b21_offer_alether, cleared
// at every combat exit in b21_clear_combat_flags).
{ b21_alether_active == 1:
    ~ cs = cs + 2
}
// Retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B20, 0 grants), not already suppressed).
{ b21_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b21_bonus_weaponmastery()
~ cs = cs + b21_bonus_psychic(immune_mb)
~ return cs

// ---------- Bow / ammo helpers (takes wired at P2/P3; strict-fire gates/spends at P4) ----------

=== function b21_bow_held() ===
// Plain Bow or Vet Silver Bow of Duadon (bow_held sync at P3 wizard;
// strict firing gates/spends coded at P4).
{ b21_has_bow == 1:
    ~ return 1
}
{ b21_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b21_use_arrow() ===
{ b21_bow_held() == 0:
    ~ return 0
}
{ b21_arrows > 0:
    ~ b21_arrows = b21_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B20 census in decisions.log p2-items) ----------

// ---------- P0: item toggles (inert parity placeholders; re-derived at P2) ----------

VAR b21_has_rope = 0
VAR b21_has_sabito = 0
VAR b21_has_stone_bowl = 0
VAR b21_has_crystal_tiara = 0
VAR b21_has_coil_rope = 0
VAR b21_has_small_sack = 0
VAR b21_has_spyglass = 0
VAR b21_has_iron_key = 0
VAR b21_has_talisman_of_ishir = 0
VAR b21_has_matho_potion = 0
VAR b21_has_oede = 0
VAR b21_has_tinderbox = 0
VAR b21_has_blanket = 0
VAR b21_has_boar_whip = 0
VAR b21_has_hammer = 0
VAR b21_has_lantern = 0
VAR b21_has_mirror = 0
VAR b21_has_tobacco = 0
VAR b21_has_military_pass = 0
VAR b21_has_map_palmyrion = 0
VAR b21_has_flask_of_aquas = 0
VAR b21_has_naphtha_bomb = 0
VAR b21_has_platinum_ingot = 0
VAR b21_has_quiver = 0
VAR b21_has_onyx_key = 0
VAR b21_has_green_gem = 0
VAR b21_has_platinum_amulet = 0
VAR b21_has_power_spike = 0
VAR b21_has_korlinium = 0
VAR b21_has_dessi = 0
VAR b21_undead_foe = 0
VAR b21_last_starve = 3
VAR b21_lost_item = ""
VAR b21_has_vashna = 0
VAR b21_has_helshezag = 0
VAR b21_has_silver_bow = 0
VAR b21_has_silver_bracers = 0
VAR b21_has_jewelled_mace = 0
VAR b21_has_kagonite = 0
VAR b21_has_sun_crystal = 0
VAR b21_has_silver_seal = 0
VAR b21_has_helmet = 0
VAR b21_has_breastplate = 0
VAR b21_has_iron_disc = 0
VAR b21_has_bronze_disc = 0
VAR b21_has_ruby_ring = 0
VAR b21_has_gold_cup = 0
VAR b21_has_black_clasp = 0
VAR b21_has_wolfs_bane_amulet = 0
VAR b21_has_skarn_ska = 0 // R2: inert B21 parity (0 setters/grants; P5 audit)
VAR b21_has_tome_of_darkness = 0 // R2: inert B21 parity (B20 clone VAR; 0 setters in B21)
VAR b21_has_kunae_ring = 0 // R2: inert B21 parity (B20 clone VAR; 0 setters in B21)
VAR b21_has_nzapok_amulet = 0 // R2: inert B21 parity (B20 clone VAR; 0 setters in B21)
VAR b21_has_scarab_wingless_dragon = 0 // R2: inert B21 parity (B20 clone VAR; 0 setters in B21)
VAR b21_has_blue_diamond = 0 // R2: inert B21 parity (B20 clone VAR; 0 setters in B21)
VAR b21_has_shamath_potion = 0 // R2: inert B21 parity (B20 clone VAR; 0 setters in B21)
VAR b21_has_muntaag_honey = 0 // R2: inert B21 parity (B20 clone VAR; 0 setters in B21)
VAR b21_has_moonstone = 0 // P2(B21): Moonstone (Special; forced record sect1, counts toward Special-12, NO cap exception; excluded offering sect103 + sale sect155)
VAR b21_has_temujun_ring = 0 // P2(B21): Temujun's Ring (Special pocket; forced record sect102; gate sect302->118)
VAR b21_has_iron_skull = 0 // P2(B21): Iron Skull (Special pocket; optional take sect108; gate sect89->237; handed over sect264; haggle sect201)
VAR b21_has_siyen_crown = 0 // P2(B21): Siyen Crown (Special; optional take sect117; haggle sect134)
VAR b21_has_kutyan_emerald = 0 // P2(B21): Kutyan Emerald (Special pocket; optional take sect215; haggle sect298)
VAR b21_has_hourglass = 0 // P2(B21): Hourglass (Backpack; shop sect62 @2GC)
VAR b21_has_scented_oil = 0 // P2(B21): Scented Oil (Backpack; vendor sect142 @1GC)
VAR b21_has_candles = 0 // P2(B21): 3 Candles as 1 Backpack item (vendor sect142 @1GC)
VAR b21_has_slippers = 0 // P2(B21): Slippers (Backpack; vendor sect142 @1GC)
VAR b21_has_copper_cup = 0 // P2(B21): Copper Cup (Backpack; vendor sect142 @1GC)
VAR b21_has_lyre = 0 // P2(B21): Lyre musical instrument (Backpack; vendor sect142 @1GC; instrument gate sect37)
VAR b21_has_chalk_ball = 0 // P2(B21): Ball of Chalk (Backpack; vendor sect142 @1GC)
VAR b21_has_flute = 0 // P2(B21): Flute musical instrument (Backpack; kit setter P3, 0 setters at P2; instrument gate sect37)
VAR b21_has_mustow = 0 // P2(B21): Potion of Mustow (Backpack; shop sect7 @3GC-haggle2; inert take, no use sects censused)
VAR b21_has_sebaris = 0 // P2(B21): Potion of Sebaris (Backpack; shop sect7 @3GC-haggle2; inert take, no use sects censused)
VAR b21_has_gallowbrush = 0 // P2(B21): Potion of Gallowbrush (Backpack; shop sect324 @3GC; inert take, no use sects censused)
VAR b21_has_alether = 0 // P2(B21): Potion of Alether (Backpack; shops sects7/324 @3GC; +2CS drink hook coded P5 (b21_offer_alether))
VAR b21_cowana = 0 // P2(B21): Cowana doses held (0-3; Backpack, 1 space EACH dose, counted in pack_used; take sect317, gate sect80->243, erased sect243)
VAR b21_bow_confiscated = 0 // P2(B21): Bow confiscated sect82 flag (set when Bow deleted; returned sect268)
VAR b21_haggle7 = 0 // P2(B21): sect79 haggle flag (potion stall sect7 price 3->2GC)
VAR b21_bought7 = 0 // R3(B21): sect7 visit purchase marker (set by any sect7 buy; reset at sect7 entry + gear reset; gates the decline-to-79 haggle leg)
VAR b21_has_astrology = 0 // P2(B21): Astrology gate toggle (sect150->133 deferred P5; wizard selection P3 sets it)
VAR b21_has_herbmastery = 0 // P2(B21): Herbmastery gate toggle (sects65/224->317 coded P2; wizard selection P3 sets it)
VAR b21_has_elementalism = 0 // P2(B21): Elementalism gate toggle (TODO sects13/97/121/129/269/299 coded P2; wizard selection P3 sets it)
VAR b21_has_bardsmanship = 0 // P2(B21): Bardsmanship gate toggle (sect83->286 coded P2, sect37 header-coded P2; wizard selection P3 sets it)
// P2(B20) cap-exception note: b21_has_platinum_amulet / b21_has_tome_of_darkness /
// b21_has_korlinium are recorded even at the Special maximum (source: need not
// discard another Special Item in its favour) -- forced records set the toggle
// unconditionally, gates read the toggle, and b21_special_count() is display-only
// (cap 12 unenforced, series precedent).

// ---------- P2: weapons total / offers (2-slot incl Bow; armoury sect260) ----------

=== function b21_weapons_total() ===
// P2: 2-weapon cap counts the Bow and the Silver Bow alongside LIST weapons
// (Silver Bow synced at P3 wizard; b21_has_silver_bow inert until then).
~ return LIST_COUNT(weapons) + b21_has_bow + b21_has_silver_bow

=== b21_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b21_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and b21_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b21_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b21_weapons_total() >= 2 and b21_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b21_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b21_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4); early-exit
// when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b21_bow_held() == 1:
    ->->
}
+ { b21_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b21_has_bow = 1
    {""}**Took Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ [Leave the Bow.] **Leave the Bow.** ->
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b21_has_bow = 1
    {""}**Swapped Sword for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b21_has_bow = 1
    {""}**Swapped Broadsword for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b21_has_bow = 1
    {""}**Swapped Axe for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b21_has_bow = 1
    {""}**Swapped Dagger for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b21_has_bow = 1
    {""}**Swapped Mace for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b21_has_bow = 1
    {""}**Swapped Quarterstaff for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b21_has_bow = 1
    {""}**Swapped Spear for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b21_has_bow = 1
    {""}**Swapped Warhammer for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->
+ { b21_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b21_has_bow = 1
    {""}**Swapped BoneSword for Bow. Weapons: {weapons} Bow {b21_has_bow}.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades prints) ----------

=== function b21_require_meal() ===
// P2: Grand Huntmastery hunt (return 2, no meal eaten) -> Meals (1) ->
// starve -3 END (0, actual delta in b21_last_starve). B20 census (p2-meals):
// exactly 5 forced GH-exempt sects (88/95/158/196/204), all eat-a-Meal-or-
// lose-3 unless Grand Huntmastery in source. P3 owns print/variant upgrades
// per B19 split (B19 P2 coded this basic shape, P3 upgraded prints).
{ b21_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b21_last_starve = 3
- else:
    ~ b21_last_starve = lw_end
}
~ lw_end = lw_end - b21_last_starve
~ check_death()
~ return 0

// ---------- P3: Curing tick, capped 10 END/adventure (B21 discplnz) ----------

=== function b21_curing_tick(fought) ===
// P3(B21): Curing restores 1 END for every numbered section passed through
// with no further combat, max 10 END restored per adventure in this way
// (discplnz Curing entry; P0 ruling supersedes the B20-clone uncapped tick).
// Dead/fought/full guards; b21_curing_used increments only on an actual
// restore (a full-END section does not consume the 10-cap). Wired by
// enrich_p3 generic pass on every end_section_healing(0) knot (x327).
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b21_has_retained(RetCuring) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ b21_curing_used >= 10:
    ~ return 0
}
~ lw_end = lw_end + 1
~ b21_curing_used = b21_curing_used + 1
~ return 1

// ---------- P2: LIVE Gold (toolkit add_gold caps 50 / floors 0; spend helper) ----------
// B20 Gold is LIVE (supersedes B19 inert gold): gains via toolkit add_gold(n)
// (cap 50), spends via b21_pay_gold(n) below (returns actual paid), possession
// gates read gold-possession at the call sites. Census in decisions.log p2-gold.

=== function b21_pay_gold(n) ===
// P2: pay up to n Gold Crowns (add_gold clamps at 0); returns actual paid.
~ temp before = gold
~ temp neg = 0 - n
~ add_gold(neg)
~ return before - gold

=== function b21_lose_one_pack_no_meal() ===
// P2(B21): like b21_lose_one_pack_item but Meals are excluded (source sect58
// explicit '(excluding Meals)'); a Meal taken by the pool fallback is put
// back and reported as no-loss.
~ temp meals_b21nm = meals
~ temp got_b21nm = b21_lose_one_pack_item()
{ got_b21nm == 1 and b21_lost_item == "Meal":
    ~ meals = meals_b21nm
    ~ b21_lost_item = ""
    ~ return 0
}
~ return got_b21nm

=== function b21_lose_one_weapon() ===
// P2(B21): deterministic first-held normal Weapon by Armory precedence
// (own-choice barter inexpressible with LIST state); sets b21_lost_item.
// Kai Weapon / Bow are separate state and are never taken by this helper.
{ weapons ? Axe:
    ~ drop_weapon(Axe)
    ~ b21_lost_item = "Axe"
    ~ return 1
}
{ weapons ? Sword:
    ~ drop_weapon(Sword)
    ~ b21_lost_item = "Sword"
    ~ return 1
}
{ weapons ? Broadsword:
    ~ drop_weapon(Broadsword)
    ~ b21_lost_item = "Broadsword"
    ~ return 1
}
{ weapons ? Dagger:
    ~ drop_weapon(Dagger)
    ~ b21_lost_item = "Dagger"
    ~ return 1
}
{ weapons ? Spear:
    ~ drop_weapon(Spear)
    ~ b21_lost_item = "Spear"
    ~ return 1
}
{ weapons ? Warhammer:
    ~ drop_weapon(Warhammer)
    ~ b21_lost_item = "Warhammer"
    ~ return 1
}
{ weapons ? Mace:
    ~ drop_weapon(Mace)
    ~ b21_lost_item = "Mace"
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ drop_weapon(Quarterstaff)
    ~ b21_lost_item = "Quarterstaff"
    ~ return 1
}
{ weapons ? BoneSword:
    ~ drop_weapon(BoneSword)
    ~ b21_lost_item = "BoneSword"
    ~ return 1
}
~ b21_lost_item = ""
~ return 0

=== function b21_has_offerable_special() ===
// P2(B21): offering-platform eligibility (sect251 Special leg -> sect103;
// Moonstone and Iron Skull explicitly excluded by sect103 source, so the
// deterministic offering pool is Siyen Crown / Kutyan Emerald / Temujun's
// Ring / Quiver in that order at the sect103 call site).
{ b21_has_siyen_crown == 1:
    ~ return 1
}
{ b21_has_kutyan_emerald == 1:
    ~ return 1
}
{ b21_has_temujun_ring == 1:
    ~ return 1
}
{ b21_has_quiver == 1:
    ~ return 1
}
~ return 0

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b21_lose_one_pack_item() ===
// P2 deterministic order; sets b21_lost_item (caller prints it loud). Exact
// list-position / own-choice losses (sects129/151 choice, sect8 first-three,
// sect330 last-three) are inexpressible with unordered toggles: deterministic
// first-held ruling (B16/B19 P2 precedent). Meals are the last-resort pool.
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b21_lost_item = "Laumspur"
    ~ return 1
}
{ b21_has_rope == 1:
    ~ b21_has_rope = 0
    ~ b21_lost_item = "Rope"
    ~ return 1
}
{ b21_has_coil_rope == 1:
    ~ b21_has_coil_rope = 0
    ~ b21_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b21_has_stone_bowl == 1:
    ~ b21_has_stone_bowl = 0
    ~ b21_lost_item = "Stone Bowl"
    ~ return 1
}
{ b21_has_crystal_tiara == 1:
    ~ b21_has_crystal_tiara = 0
    ~ b21_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b21_has_small_sack == 1:
    ~ b21_has_small_sack = 0
    ~ b21_lost_item = "Small Sack"
    ~ return 1
}
{ b21_has_spyglass == 1:
    ~ b21_has_spyglass = 0
    ~ b21_lost_item = "Spyglass"
    ~ return 1
}
{ b21_has_iron_key == 1:
    ~ b21_has_iron_key = 0
    ~ b21_lost_item = "Iron Key"
    ~ return 1
}
{ b21_has_sabito == 1:
    ~ b21_has_sabito = 0
    ~ b21_lost_item = "Sabito"
    ~ return 1
}
{ b21_has_talisman_of_ishir == 1:
    ~ b21_has_talisman_of_ishir = 0
    ~ b21_lost_item = "Talisman of Ishir"
    ~ return 1
}
{ b21_has_matho_potion == 1:
    ~ b21_has_matho_potion = 0
    ~ b21_lost_item = "Matho's Potion"
    ~ return 1
}
{ b21_has_oede == 1:
    ~ b21_has_oede = 0
    ~ b21_lost_item = "Oede herb"
    ~ return 1
}
{ b21_has_tinderbox == 1:
    ~ b21_has_tinderbox = 0
    ~ b21_lost_item = "Tinderbox"
    ~ return 1
}
{ b21_has_blanket == 1:
    ~ b21_has_blanket = 0
    ~ b21_lost_item = "Blanket"
    ~ return 1
}
{ b21_has_boar_whip == 1:
    ~ b21_has_boar_whip = 0
    ~ b21_lost_item = "Boar Whip"
    ~ return 1
}
{ b21_has_hammer == 1:
    ~ b21_has_hammer = 0
    ~ b21_lost_item = "Hammer"
    ~ return 1
}
{ b21_has_lantern == 1:
    ~ b21_has_lantern = 0
    ~ b21_lost_item = "Lantern"
    ~ return 1
}
{ b21_has_mirror == 1:
    ~ b21_has_mirror = 0
    ~ b21_lost_item = "Mirror"
    ~ return 1
}
{ b21_has_tobacco == 1:
    ~ b21_has_tobacco = 0
    ~ b21_lost_item = "Tobacco"
    ~ return 1
}
{ b21_has_military_pass == 1:
    ~ b21_has_military_pass = 0
    ~ b21_lost_item = "Military Pass"
    ~ return 1
}
{ b21_has_map_palmyrion == 1:
    ~ b21_has_map_palmyrion = 0
    ~ b21_lost_item = "Map of Palmyrion"
    ~ return 1
}
{ b21_has_flask_of_aquas == 1:
    ~ b21_has_flask_of_aquas = 0
    ~ b21_lost_item = "Flask of Aquas"
    ~ return 1
}
{ b21_has_naphtha_bomb == 1:
    ~ b21_has_naphtha_bomb = 0
    ~ b21_lost_item = "Naphtha Bomb"
    ~ return 1
}
{ b21_has_shamath_potion == 1:
    ~ b21_has_shamath_potion = 0
    ~ b21_lost_item = "Shamath's Potion"
    ~ return 1
}
{ b21_has_muntaag_honey == 1:
    ~ b21_has_muntaag_honey = 0
    ~ b21_lost_item = "Muntaag Honey"
    ~ return 1
}
{ b21_has_platinum_ingot == 1:
    ~ b21_has_platinum_ingot = 0
    ~ b21_lost_item = "Platinum Ingot"
    ~ return 1
}
{ b21_cowana > 0:
    ~ b21_cowana = b21_cowana - 1
    ~ b21_lost_item = "Cowana (1 dose)"
    ~ return 1
}
{ b21_has_hourglass == 1:
    ~ b21_has_hourglass = 0
    ~ b21_lost_item = "Hourglass"
    ~ return 1
}
{ b21_has_scented_oil == 1:
    ~ b21_has_scented_oil = 0
    ~ b21_lost_item = "Scented Oil"
    ~ return 1
}
{ b21_has_candles == 1:
    ~ b21_has_candles = 0
    ~ b21_lost_item = "3 Candles"
    ~ return 1
}
{ b21_has_slippers == 1:
    ~ b21_has_slippers = 0
    ~ b21_lost_item = "Slippers"
    ~ return 1
}
{ b21_has_copper_cup == 1:
    ~ b21_has_copper_cup = 0
    ~ b21_lost_item = "Copper Cup"
    ~ return 1
}
{ b21_has_lyre == 1:
    ~ b21_has_lyre = 0
    ~ b21_lost_item = "Lyre"
    ~ return 1
}
{ b21_has_chalk_ball == 1:
    ~ b21_has_chalk_ball = 0
    ~ b21_lost_item = "Ball of Chalk"
    ~ return 1
}
{ b21_has_flute == 1:
    ~ b21_has_flute = 0
    ~ b21_lost_item = "Flute"
    ~ return 1
}
{ b21_has_mustow == 1:
    ~ b21_has_mustow = 0
    ~ b21_lost_item = "Potion of Mustow"
    ~ return 1
}
{ b21_has_sebaris == 1:
    ~ b21_has_sebaris = 0
    ~ b21_lost_item = "Potion of Sebaris"
    ~ return 1
}
{ b21_has_gallowbrush == 1:
    ~ b21_has_gallowbrush = 0
    ~ b21_lost_item = "Potion of Gallowbrush"
    ~ return 1
}
{ b21_has_alether == 1:
    ~ b21_has_alether = 0
    ~ b21_lost_item = "Potion of Alether"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b21_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b21_lost_item = "Meal"
    ~ return 1
}
~ b21_lost_item = ""
~ return 0

=== b21_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b21_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b21_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b21_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

// ---------- P2: Special Items held count (display-only, cap 12 unenforced) ----------

=== function b21_special_count() ===
// P2: Special Items held count (toolkit special LIST + per-book Special toggles).
// The toolkit Map token is excluded (a Map is not a Special Item). Cap
// exceptions (Platinum Amulet / Tome / Korlinium forced records) set their
// toggles regardless of this count -- no discard-in-favour is modelled.
~ temp sc20 = LIST_COUNT(special)
{ special ? Map:
    ~ sc20 = sc20 - 1
}
{ b21_has_quiver == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_onyx_key == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_green_gem == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_platinum_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_power_spike == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_korlinium == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_vashna == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_helshezag == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_silver_bracers == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_jewelled_mace == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_kagonite == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_sun_crystal == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_silver_seal == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_helmet == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_breastplate == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_tome_of_darkness == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_kunae_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_nzapok_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_scarab_wingless_dragon == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_blue_diamond == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_skarn_ska == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_moonstone == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_temujun_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_iron_skull == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_siyen_crown == 1:
    ~ sc20 = sc20 + 1
}
{ b21_has_kutyan_emerald == 1:
    ~ sc20 = sc20 + 1
}
{ b21_kai_weapon != "":
    ~ sc20 = sc20 + 1
}
~ return sc20

=== function b21_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b21_psi_immune = 0
~ b21_kai_immune = 0
~ b21_ray_only = 0
~ b21_allbutkai_immune = 0
~ b21_alether_active = 0 // P5(B21): Alether one-combat duration ends at combat exit
~ b21_kai_ray_used = 0
~ b21_force_unarmed = 0
~ b21_unarmed_rounds = 0
~ b21_kai_surge = 0
~ b21_kai_bonus = 8
~ b21_psychic_double = 0
~ b21_guardian_double = 0
~ b21_kai_half = 0
~ b21_flat_lloss = 0
~ b21_ignore_rounds = 0
~ b21_somm_barred = 0
~ b21_twohand_gate = 0
~ b21_undead_double = 0
~ b21_spike_dagger = 0
~ b21_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b21_kai_cost = 1
~ return 1


// ---------- combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b21_win_rounds = 0
    ~ b21_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b21_win_rounds = 0
~ b21_kai_ray_used = 0
{ b21_has_gm(KaiSurge) == 1:
    ~ b21_kai_surge = 1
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
{ b21_unarmed_rounds > 0:
    { round <= b21_unarmed_rounds:
        ~ b21_force_unarmed = 1
    - else:
        ~ b21_force_unarmed = 0
    }
}
~ cs_now = b21_effective_cs(immune_mb)
~ ratio = b21_effective_cs(immune_mb) - ecs
~ kai_now = b21_kai_active(immune_mb)
~ psi_now = b21_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b21_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b21_flat_lloss
}
{ b21_ignore_rounds > 0 and round <= b21_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b21_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b21_has_dessi == 1 and b21_undead_foe == 1 and b21_undead_double == 0 and double_eloss == 0 and b21_force_unarmed == 0 and b21_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b21_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b21_has_gm(Deliverance) == 1 and b21_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b21_deliverance_used = 1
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
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
    ~ combat_result = "win"
    -> b21_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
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
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b21_is_sun_prince() == 1 and b21_has_gm(KaiSurge) == 1 and b21_kai_ray_used == 0 and lw_end > 10 and b21_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b21_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b21_win_rounds = round
        ~ b21_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b21_win_rounds = round
        ~ b21_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


=== function drink_b21_laumspur() ===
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

=== b21_offer_laumspur ===
// P3: post-combat offer (combat clones tunnel here on win, x2 calls: the
// plain + temp win exits only -- threshold/ray exits deliberately
// untunnelled; instant at 0 doses or full END; loops).
// P5(B21): Cowana swallow choice added (sect317 wording: restore 4 END
// when swallowed after combat; dose decrement, capped actual print).
{ lw_dead == 1:
    ->->
}
{ laumspur <= 0 and b21_cowana <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ laumspur <= 0 and b21_cowana <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur} doses, Cowana {b21_cowana} doses.**
+ { laumspur > 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before18 = lw_end
    ~ drink_b21_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before18} END). (END: {lw_end})**
    -> loop
+ { b21_cowana > 0 } [Swallow Cowana dose.] **Swallow Cowana dose.** ->
    ~ temp cb_before21 = lw_end
    ~ b21_cowana = b21_cowana - 1
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Swallowed Cowana (+{lw_end - cb_before21} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

=== b21_offer_alether ===
// P5(B21): pre-combat Alether drink offer (shop wording sects7/324: +2 CS
// when swallowed before combat, one use only); erased on drink; active
// cleared at every combat exit via b21_clear_combat_flags.
{ lw_dead == 1:
    ->->
}
{ b21_has_alether == 0:
    ->->
}
{ b21_alether_active == 1:
    ->->
}
+ [Drink Alether.] **Drink Alether.** ->
    ~ b21_has_alether = 0
    ~ b21_alether_active = 1
    {""}**Drank Alether (+2 CS this combat).**
    ->->
+ [Keep Alether.] **Keep Alether.** ->
    ->->

// P1: combat_temp clone (B18/B19 form, copied from the plain combat()
// clone above with cs_delta/temp_rounds eff_delta arming; B21 callers
// are the five P5-coded temp-mod sects44/162/192/257/261 -- Skarn-Ska
// is inert parity in B21 (0 setters), so no possession-conditional
// deltas exist here.

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b21_win_rounds = 0
    ~ b21_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b21_win_rounds = 0
~ b21_kai_ray_used = 0
{ b21_has_gm(KaiSurge) == 1:
    ~ b21_kai_surge = 1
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
{ b21_unarmed_rounds > 0:
    { round <= b21_unarmed_rounds:
        ~ b21_force_unarmed = 1
    - else:
        ~ b21_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b21_effective_cs(immune_mb) + eff_delta
~ ratio = b21_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b21_kai_active(immune_mb)
~ psi_now = b21_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b21_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b21_flat_lloss
}
{ b21_ignore_rounds > 0 and round <= b21_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b21_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b21_has_dessi == 1 and b21_undead_foe == 1 and b21_undead_double == 0 and double_eloss == 0 and b21_force_unarmed == 0 and b21_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b21_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b21_has_gm(Deliverance) == 1 and b21_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b21_deliverance_used = 1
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
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
    ~ combat_result = "win"
    -> b21_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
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
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b21_is_sun_prince() == 1 and b21_has_gm(KaiSurge) == 1 and b21_kai_ray_used == 0 and lw_end > 10 and b21_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b21_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b21_win_rounds = round
        ~ b21_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b21_win_rounds = round
        ~ b21_clear_combat_flags()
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
// B21: 0 chunk callers (clone parity retained per the P5 rank audit,
// asserted in enrich_p5). Its win/threshold/ray exits are NOT tunnelled
// to the Laumspur/Cowana offer (tunnel census stays x2 at the plain+
// temp win exits per enrich_p3) -- do not wire this clone without a
// series ruling and a tunnel fix.
=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds, threshold) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b21_win_rounds = 0
    ~ b21_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b21_win_rounds = 0
~ b21_kai_ray_used = 0
{ b21_has_gm(KaiSurge) == 1:
    ~ b21_kai_surge = 1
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
{ b21_unarmed_rounds > 0:
    { round <= b21_unarmed_rounds:
        ~ b21_force_unarmed = 1
    - else:
        ~ b21_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b21_effective_cs(immune_mb) + eff_delta
~ ratio = b21_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b21_kai_active(immune_mb)
~ psi_now = b21_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b21_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b21_flat_lloss
}
{ b21_ignore_rounds > 0 and round <= b21_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b21_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b21_has_dessi == 1 and b21_undead_foe == 1 and b21_undead_double == 0 and double_eloss == 0 and b21_force_unarmed == 0 and b21_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b21_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b21_has_gm(Deliverance) == 1 and b21_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b21_deliverance_used = 1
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
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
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
    ~ b21_win_rounds = round
    ~ b21_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b21_is_sun_prince() == 1 and b21_has_gm(KaiSurge) == 1 and b21_kai_ray_used == 0 and lw_end > 10 and b21_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b21_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b21_win_rounds = round
        ~ b21_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b21_win_rounds = round
        ~ b21_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    { foe_end <= threshold and lw_dead == 0:
        {""}**{name} falters at {foe_end} END. You break off the fight.**
        ~ b21_win_rounds = round
        ~ b21_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P3: character creation (B21 Senior, new-only; source-derived) ----------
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
// (Senior is the starting rank -- static rank print, no derived tiers).
// Retained Kai+Magnakai x10 are all auto-proficient (wiz_reset repopulates
// the Retained list). NO Veteran/carry-over/Sommerswerd/Platinum steps
// (series reset, decisions p0-reset). Moonstone is NOT granted here
// (forced Special record at sect1, P2; counts toward Special-12).
// Pack cap: pack_cap=10 in new_character + b21_wiz_reset before any offer.

VAR b21_undo1 = ()
VAR b21_undo2 = ()
VAR b21_undo3 = ()
VAR b21_undo4 = ()
VAR b21_undo5 = ()
VAR b21_undo6 = ()
VAR b21_undo7 = ()
VAR b21_undo8 = () // P3(B21): GM undo stack slot 8 (inert parity; B21 quota is 5)
VAR b21_undo9 = () // P3(B21): GM undo stack slot 9 (inert parity; B21 quota is 5)
VAR b21_undo10 = () // P3(B21): GM undo stack slot 10 (inert parity; B21 quota is 5)
VAR b21_undo11 = () // P3(B21): GM undo stack slot 11 (inert parity; B21 quota is 5)
VAR b21_gwm_undo1 = ()
VAR b21_gwm_undo2 = ()
VAR b21_gwm_undo3 = ()
VAR b21_gwm_undo4 = ()
VAR b21_gwm_undo5 = ()
VAR b21_gwm_undo6 = () // P3(B21): GWM undo stack slot 6 (inert parity; B21 quota is 1)
VAR b21_gwm_undo7 = () // P3(B21): GWM undo stack slot 7 (inert parity; B21 quota is 1)
VAR b21_gwm_undo8 = () // P3(B21): GWM undo stack slot 8 (inert parity; B21 quota is 1)
VAR b21_gwm_undo9 = () // P3(B21): GWM undo stack slot 9 (inert parity; B21 quota is 1)
VAR b21_pouch_rolled = 0 // P3(B21): inert parity (B20 Veteran pouch flag; B21 pouch is the entry RNT+20 roll, no Back loop)

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b21_reset_gear() ===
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
~ b21_has_bow = 0
~ b21_arrows = 0
~ b21_kai_weapon = "" // P3(B21): gear reset (Kai Weapon picked after kit; Restart clears)
~ b21_kai_weapon_type = "" // P3(B21): gear reset (see above)
~ b21_has_quiver = 0
~ b21_has_onyx_key = 0
~ b21_has_green_gem = 0
~ b21_has_platinum_amulet = 0
~ b21_has_power_spike = 0
~ b21_has_korlinium = 0
~ b21_has_dessi = 0
~ b21_has_vashna = 0
~ b21_has_helshezag = 0
~ b21_has_silver_bow = 0
~ b21_has_silver_bracers = 0
~ b21_has_jewelled_mace = 0
~ b21_has_kagonite = 0
~ b21_has_rope = 0
~ b21_has_sabito = 0
~ b21_has_stone_bowl = 0
~ b21_has_crystal_tiara = 0
~ b21_has_coil_rope = 0
~ b21_has_small_sack = 0
~ b21_has_spyglass = 0
~ b21_has_iron_key = 0
~ b21_has_talisman_of_ishir = 0
~ b21_has_matho_potion = 0
~ b21_has_oede = 0
~ b21_has_tinderbox = 0
~ b21_has_blanket = 0
~ b21_has_boar_whip = 0
~ b21_has_hammer = 0
~ b21_has_lantern = 0
~ b21_has_mirror = 0
~ b21_has_tobacco = 0
~ b21_has_military_pass = 0
~ b21_has_map_palmyrion = 0
~ b21_has_flask_of_aquas = 0
~ b21_has_sun_crystal = 0
~ b21_has_silver_seal = 0
~ b21_has_helmet = 0
~ b21_has_breastplate = 0
~ b21_has_naphtha_bomb = 0
~ b21_has_platinum_ingot = 0
~ b21_has_iron_disc = 0
~ b21_has_bronze_disc = 0
~ b21_has_ruby_ring = 0
~ b21_has_gold_cup = 0
~ b21_has_black_clasp = 0
~ b21_has_wolfs_bane_amulet = 0
~ b21_has_tome_of_darkness = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_has_kunae_ring = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_has_nzapok_amulet = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_has_scarab_wingless_dragon = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_has_blue_diamond = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_has_shamath_potion = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_has_muntaag_honey = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_has_moonstone = 0 // P2(B21): reset (forced sect1)
~ b21_has_temujun_ring = 0 // P2(B21): reset (sect102)
~ b21_has_iron_skull = 0 // P2(B21): reset (sect108)
~ b21_has_siyen_crown = 0 // P2(B21): reset (sect117)
~ b21_has_kutyan_emerald = 0 // P2(B21): reset (sect215)
~ b21_has_hourglass = 0 // P2(B21): reset (shop sect62)
~ b21_has_scented_oil = 0 // P2(B21): reset (vendor sect142)
~ b21_has_candles = 0 // P2(B21): reset (vendor sect142)
~ b21_has_slippers = 0 // P2(B21): reset (vendor sect142)
~ b21_has_copper_cup = 0 // P2(B21): reset (vendor sect142)
~ b21_has_lyre = 0 // P2(B21): reset (vendor sect142)
~ b21_has_chalk_ball = 0 // P2(B21): reset (vendor sect142)
~ b21_has_flute = 0 // P2(B21): reset (kit setter P3)
~ b21_has_mustow = 0 // P2(B21): reset (shop sect7)
~ b21_has_sebaris = 0 // P2(B21): reset (shop sect7)
~ b21_has_gallowbrush = 0 // P2(B21): reset (shop sect324)
~ b21_has_alether = 0 // P2(B21): reset (shops sects7/324)
~ b21_alether_active = 0 // P5(B21): reset (Alether drink hook)
~ b21_cowana = 0 // P2(B21): reset (sect317)
~ b21_bow_confiscated = 0 // P2(B21): reset (sect82)
~ b21_haggle7 = 0 // P2(B21): reset (sect79)
~ b21_bought7 = 0 // R3(B21): reset (sect7 visit marker)
~ b21_has_astrology = 0 // P2(B21): reset (wizard P3)
~ b21_has_herbmastery = 0 // P2(B21): reset (wizard P3)
~ b21_has_elementalism = 0 // P2(B21): reset (wizard P3)
~ b21_has_bardsmanship = 0 // P2(B21): reset (wizard P3)
~ b21_has_skarn_ska = 0 // R2: inert-parity reset (0 setters in B21)
~ b21_undead_foe = 0
~ b21_lost_item = ""
~ b21_last_starve = 3
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b21_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b21_gwm = ()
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
~ b21_undo1 = ()
~ b21_undo2 = ()
~ b21_undo3 = ()
~ b21_undo4 = ()
~ b21_undo5 = ()
~ b21_undo6 = ()
~ b21_undo7 = ()
~ b21_undo8 = ()
~ b21_undo9 = ()
~ b21_undo10 = ()
~ b21_undo11 = () // P3(B20): GM undo slot 11 (Veteran pick 11)
~ b21_gwm_undo1 = ()
~ b21_gwm_undo2 = ()
~ b21_gwm_undo3 = ()
~ b21_gwm_undo4 = ()
~ b21_gwm_undo5 = ()
~ b21_gwm_undo6 = ()
~ b21_gwm_undo7 = ()
~ b21_gwm_undo8 = ()
~ b21_gwm_undo9 = () // P3(B20): GWM undo slot 9 (Veteran pick 9)
~ b21_pouch_rolled = 0
~ b21_psi_immune = 0
~ b21_kai_immune = 0
~ b21_ray_only = 0
~ b21_allbutkai_immune = 0
~ b21_alether_active = 0 // P5(B21): Alether active reset
~ b21_kai_ray_used = 0
~ b21_force_unarmed = 0
~ b21_unarmed_rounds = 0
~ b21_win_rounds = 0
~ b21_kai_surge = 0
~ b21_kai_bonus = 8
~ b21_deliverance_used = 0
~ b21_curing_used = 0 // P3(B21): Curing cap accumulator (creation-only reset; capped tick fn)
~ b21_kai_name = "" // P3(B21): Kai name reset (creation-only; finish_kit gear reset keeps it)
~ b21_psychic_double = 0
~ b21_guardian_double = 0
~ b21_kai_half = 0
~ b21_flat_lloss = 0
~ b21_somm_barred = 0
~ b21_twohand_gate = 0
~ b21_undead_double = 0
~ b21_undead_foe = 0
~ b21_spike_dagger = 0
~ b21_ignore_rounds = 0
~ b21_kai_cost = 1
~ b21_tagazin_margin = 0 // P3: clone VAR reset (0 B20 setters; clone parity)
~ b21_capped_lw_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b21_capped_foe_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ v10_red = 0 // P3(B20): toolkit vestigial VAR reset (0 B20 setters)
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b21_reset_gear()
~ return 1

// P3(B21): sync P2 new-discipline gate toggles from grand_master (the P2
// sect gates read b21_has_astrology/herbmastery/elementalism/
// bardsmanship). Called on every pick-loop entry, at review, and in
// finish_kit (b21_reset_gear clears the toggles, disciplines survive).
=== function b21_sync_new_discs() ===
{ grand_master ? Astrology:
    ~ b21_has_astrology = 1
- else:
    ~ b21_has_astrology = 0
}
{ grand_master ? Herbmastery:
    ~ b21_has_herbmastery = 1
- else:
    ~ b21_has_herbmastery = 0
}
{ grand_master ? Elementalism:
    ~ b21_has_elementalism = 1
- else:
    ~ b21_has_elementalism = 0
}
{ grand_master ? Bardsmanship:
    ~ b21_has_bardsmanship = 1
- else:
    ~ b21_has_bardsmanship = 0
}
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b21_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b21_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b21_undo1 = d
}
{ n == 1:
    ~ b21_undo2 = d
}
{ n == 2:
    ~ b21_undo3 = d
}
{ n == 3:
    ~ b21_undo4 = d
}
{ n == 4:
    ~ b21_undo5 = d
}
{ n == 5:
    ~ b21_undo6 = d
}
{ n == 6:
    ~ b21_undo7 = d
}
{ n == 7:
    ~ b21_undo8 = d
}
{ n == 8:
    ~ b21_undo9 = d
}
{ n == 9:
    ~ b21_undo10 = d
}
{ n == 10:
    ~ b21_undo11 = d
}
~ grand_master += d
->->

=== b21_undo_gm ===
// R1: lower branches also clear higher slots (GWM-undo parity; defensive).
~ temp n = LIST_COUNT(grand_master)
{ n == 11:
    ~ grand_master -= b21_undo11
    ~ b21_undo11 = ()
}
{ n == 10:
    ~ grand_master -= b21_undo10
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 9:
    ~ grand_master -= b21_undo9
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 8:
    ~ grand_master -= b21_undo8
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 7:
    ~ grand_master -= b21_undo7
    ~ b21_undo7 = ()
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 6:
    ~ grand_master -= b21_undo6
    ~ b21_undo6 = ()
    ~ b21_undo7 = ()
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 5:
    ~ grand_master -= b21_undo5
    ~ b21_undo5 = ()
    ~ b21_undo6 = ()
    ~ b21_undo7 = ()
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 4:
    ~ grand_master -= b21_undo4
    ~ b21_undo4 = ()
    ~ b21_undo5 = ()
    ~ b21_undo6 = ()
    ~ b21_undo7 = ()
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 3:
    ~ grand_master -= b21_undo3
    ~ b21_undo3 = ()
    ~ b21_undo4 = ()
    ~ b21_undo5 = ()
    ~ b21_undo6 = ()
    ~ b21_undo7 = ()
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 2:
    ~ grand_master -= b21_undo2
    ~ b21_undo2 = ()
    ~ b21_undo3 = ()
    ~ b21_undo4 = ()
    ~ b21_undo5 = ()
    ~ b21_undo6 = ()
    ~ b21_undo7 = ()
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
{ n == 1:
    ~ grand_master -= b21_undo1
    ~ b21_undo1 = ()
    ~ b21_undo2 = ()
    ~ b21_undo3 = ()
    ~ b21_undo4 = ()
    ~ b21_undo5 = ()
    ~ b21_undo6 = ()
    ~ b21_undo7 = ()
    ~ b21_undo8 = ()
    ~ b21_undo9 = ()
    ~ b21_undo10 = ()
    ~ b21_undo11 = ()
}
->->

=== b21_gwm_learn(w) ===
~ temp n = LIST_COUNT(b21_gwm)
{ n == 0:
    ~ b21_gwm_undo1 = w
}
{ n == 1:
    ~ b21_gwm_undo2 = w
}
{ n == 2:
    ~ b21_gwm_undo3 = w
}
{ n == 3:
    ~ b21_gwm_undo4 = w
}
{ n == 4:
    ~ b21_gwm_undo5 = w
}
{ n == 5:
    ~ b21_gwm_undo6 = w
}
{ n == 6:
    ~ b21_gwm_undo7 = w
}
{ n == 7:
    ~ b21_gwm_undo8 = w
}
{ n == 8:
    ~ b21_gwm_undo9 = w
}
~ b21_gwm += w
->->

=== b21_gwm_undo ===
~ temp n = LIST_COUNT(b21_gwm)
{ n == 9:
    ~ b21_gwm -= b21_gwm_undo9
    ~ b21_gwm_undo9 = ()
}
{ n == 8:
    ~ b21_gwm -= b21_gwm_undo8
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{ n == 7:
    ~ b21_gwm -= b21_gwm_undo7
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{ n == 6:
    ~ b21_gwm -= b21_gwm_undo6
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{ n == 5:
    ~ b21_gwm -= b21_gwm_undo5
    ~ b21_gwm_undo5 = ()
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{ n == 4:
    ~ b21_gwm -= b21_gwm_undo4
    ~ b21_gwm_undo4 = ()
    ~ b21_gwm_undo5 = ()
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{ n == 3:
    ~ b21_gwm -= b21_gwm_undo3
    ~ b21_gwm_undo3 = ()
    ~ b21_gwm_undo4 = ()
    ~ b21_gwm_undo5 = ()
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{ n == 2:
    ~ b21_gwm -= b21_gwm_undo2
    ~ b21_gwm_undo2 = ()
    ~ b21_gwm_undo3 = ()
    ~ b21_gwm_undo4 = ()
    ~ b21_gwm_undo5 = ()
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{ n == 1:
    ~ b21_gwm -= b21_gwm_undo1
    ~ b21_gwm_undo1 = ()
    ~ b21_gwm_undo2 = ()
    ~ b21_gwm_undo3 = ()
    ~ b21_gwm_undo4 = ()
    ~ b21_gwm_undo5 = ()
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
->->

=== function b21_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b21_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b21_has_bow + b21_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b21_can_take_bow() ===
{ b21_bow_held() == 1:
    ~ return 0
}
{ b21_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== new_character ===
// P3(B21): series reset -- no Veteran path, no path choice. Pack cap 10 is
// set here and again in b21_wiz_reset before any pack offer.
~ pack_cap = 10
~ veteran_mode = 0
-> new_character_new ->
->->

// P3(B21): Senior creation in print order (gamerulz stats -> kainame ->
// discplnz 5-of-16 -> GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo quota
// helpers are count-based (b21_gm_can_undo(quota)); slots above the B21
// quotas (GM 5 / GWM 1) stay declared+reset as inert clone parity.
// R3(B21) mixed-entry note: this knot's only tunnel-return (Keep hero at
// armoury_done) is safe because the knot is entered solely by tunnel call
// from new_character (live frame) or by the Restart New self-divert inside
// that same activation; no normal-divert entry exists (census-locked in
// enrich_p3). Do not add another entry point without re-auditing returns.
=== new_character_new ===
~ b21_wiz_reset()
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
    ~ b21_kai_name = "your own Kai name"
    -> pick
- (name_gen)
~ temp kai_name_pre = roll_rnt()
~ temp kai_name_suf = roll_rnt()
~ b21_kai_name = ""
{ kai_name_pre == 0:
    ~ b21_kai_name = "Swift"
}
{ kai_name_pre == 1:
    ~ b21_kai_name = "Sun"
}
{ kai_name_pre == 2:
    ~ b21_kai_name = "True"
}
{ kai_name_pre == 3:
    ~ b21_kai_name = "Bold"
}
{ kai_name_pre == 4:
    ~ b21_kai_name = "Moon"
}
{ kai_name_pre == 5:
    ~ b21_kai_name = "Sword"
}
{ kai_name_pre == 6:
    ~ b21_kai_name = "Wise"
}
{ kai_name_pre == 7:
    ~ b21_kai_name = "Storm"
}
{ kai_name_pre == 8:
    ~ b21_kai_name = "Rune"
}
{ kai_name_pre == 9:
    ~ b21_kai_name = "Brave"
}
{ kai_name_suf == 0:
    ~ b21_kai_name = b21_kai_name + "Blade"
}
{ kai_name_suf == 1:
    ~ b21_kai_name = b21_kai_name + "Fire"
}
{ kai_name_suf == 2:
    ~ b21_kai_name = b21_kai_name + "Hawk"
}
{ kai_name_suf == 3:
    ~ b21_kai_name = b21_kai_name + "Heart"
}
{ kai_name_suf == 4:
    ~ b21_kai_name = b21_kai_name + "Friend"
}
{ kai_name_suf == 5:
    ~ b21_kai_name = b21_kai_name + "Star"
}
{ kai_name_suf == 6:
    ~ b21_kai_name = b21_kai_name + "Dancer"
}
{ kai_name_suf == 7:
    ~ b21_kai_name = b21_kai_name + "Helm"
}
{ kai_name_suf == 8:
    ~ b21_kai_name = b21_kai_name + "Strider"
}
{ kai_name_suf == 9:
    ~ b21_kai_name = b21_kai_name + "Shield"
}
{""}**Your Kai name is {b21_kai_name}.**
+ [Keep this name] **Keep this name** -> pick
+ [Generate again] **Generate again** -> name_gen
+ [Create my own Kai name] **Create my own Kai name** ->
    ~ b21_kai_name = "your own Kai name"
    -> pick
- (pick)
~ b21_sync_new_discs()
{ LIST_COUNT(grand_master) >= 5:
    -> review
}
// P3(B21): clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern) + sync new-discipline gate toggles.
{ b21_has_gm(GrandWeaponmastery) == 0:
    ~ b21_gwm = ()
    ~ b21_gwm_undo1 = ()
    ~ b21_gwm_undo2 = ()
    ~ b21_gwm_undo3 = ()
    ~ b21_gwm_undo4 = ()
    ~ b21_gwm_undo5 = ()
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
}
{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**
+ { page == 0 and not b21_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b21_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b21_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b21_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b21_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b21_learn_gm(Deliverance) -> pick
+ { page == 0 and not b21_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b21_learn_gm(Assimilance) -> pick
+ { page == 1 and not b21_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b21_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b21_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b21_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b21_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b21_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b21_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b21_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b21_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b21_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b21_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b21_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b21_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b21_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b21_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b21_learn_gm(KaiAlchemy) -> pick
+ { page == 3 and not b21_has_gm(Astrology) } [Astrology] **Astrology** -> b21_learn_gm(Astrology) -> pick
+ { page == 3 and not b21_has_gm(Herbmastery) } [Herbmastery] **Herbmastery** -> b21_learn_gm(Herbmastery) -> pick
+ { page == 3 and not b21_has_gm(Elementalism) } [Elementalism] **Elementalism** -> b21_learn_gm(Elementalism) -> pick
+ { page == 3 and not b21_has_gm(Bardsmanship) } [Bardsmanship] **Bardsmanship** -> b21_learn_gm(Bardsmanship) -> pick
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
+ { b21_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b21_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
~ b21_sync_new_discs()
{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b21_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b21_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b21_gwm = ()
    ~ b21_gwm_undo1 = ()
    ~ b21_gwm_undo2 = ()
    ~ b21_gwm_undo3 = ()
    ~ b21_gwm_undo4 = ()
    ~ b21_gwm_undo5 = ()
    ~ b21_gwm_undo6 = ()
    ~ b21_gwm_undo7 = ()
    ~ b21_gwm_undo8 = ()
    ~ b21_gwm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b21_gwm) >= 1:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b21_gwm)} left.) Picked: {b21_gwm}.**
+ { wm_page == 0 and not (b21_gwm ? GWM_Axe) } [Axe] **Axe** -> b21_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b21_gwm ? GWM_Sword) } [Sword] **Sword** -> b21_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b21_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b21_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b21_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b21_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b21_gwm ? GWM_Mace) } [Mace] **Mace** -> b21_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b21_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b21_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b21_gwm ? GWM_Spear) } [Spear] **Spear** -> b21_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b21_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b21_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b21_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b21_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b21_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b21_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 1: {b21_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b21_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b21_reset_gear()
~ b21_sync_new_discs()
~ kit_picks = 0
~ kit_page = 0
~ kai_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> kai_pick
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b21_special_count()
{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b21_has_bow}. Arrows {b21_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**
+ { kit_page == 0 and not (weapons ? Quarterstaff) and b21_wiz_weapons_total() < 2 } [Quarterstaff (Weapons)] **Quarterstaff (Weapons)** ->
    ~ temp kit_ok_qs = add_weapon(Quarterstaff)
    { kit_ok_qs == 1:
        ~ kit_picks = kit_picks + 1
    }
    { kit_ok_qs != 1:
        {""}**Could not take the Quarterstaff.**
    }
    -> armoury_pick
+ { kit_page == 0 and b21_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->
    ~ b21_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b21_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->
    ~ b21_has_quiver = 1
    ~ b21_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b21_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->
    ~ b21_has_flute = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b21_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->
    ~ temp kit_ok_dg = add_weapon(Dagger)
    { kit_ok_dg == 1:
        ~ kit_picks = kit_picks + 1
    }
    { kit_ok_dg != 1:
        {""}**Could not take the Dagger.**
    }
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Sword) and b21_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->
    ~ temp kit_ok_sw = add_weapon(Sword)
    { kit_ok_sw == 1:
        ~ kit_picks = kit_picks + 1
    }
    { kit_ok_sw != 1:
        {""}**Could not take the Sword.**
    }
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ temp kit_ok_ml = add_meals(2)
    { kit_ok_ml == 1:
        ~ kit_picks = kit_picks + 1
    }
    { kit_ok_ml != 1:
        {""}**Could not take 2 Meals.**
    }
    -> armoury_pick
+ { kit_page == 1 and b21_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->
    ~ b21_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ temp kit_ok_lm = add_laumspur(1)
    { kit_ok_lm == 1:
        ~ kit_picks = kit_picks + 1
    }
    { kit_ok_lm != 1:
        {""}**Could not take the Laumspur Potion.**
    }
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b21_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->
    ~ temp kit_ok_ax = add_weapon(Axe)
    { kit_ok_ax == 1:
        ~ kit_picks = kit_picks + 1
    }
    { kit_ok_ax != 1:
        {""}**Could not take the Axe.**
    }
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
    ~ b21_kai_weapon = "Spawnsmite"
    ~ b21_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Alema] **Axe Alema** ->
    ~ b21_kai_weapon = "Alema"
    ~ b21_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Axe Magnara] **Axe Magnara** ->
    ~ b21_kai_weapon = "Magnara"
    ~ b21_kai_weapon_type = "Axe"
    -> kai_review
+ { kai_page == 0 } [Sword Sunstrike] **Sword Sunstrike** ->
    ~ b21_kai_weapon = "Sunstrike"
    ~ b21_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 0 } [Sword Kaistar] **Sword Kaistar** ->
    ~ b21_kai_weapon = "Kaistar"
    ~ b21_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Valiance] **Sword Valiance** ->
    ~ b21_kai_weapon = "Valiance"
    ~ b21_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Sword Ulnarias] **Sword Ulnarias** ->
    ~ b21_kai_weapon = "Ulnarias"
    ~ b21_kai_weapon_type = "Sword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Raumas] **Broadsword Raumas** ->
    ~ b21_kai_weapon = "Raumas"
    ~ b21_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Illuminatus] **Broadsword Illuminatus** ->
    ~ b21_kai_weapon = "Illuminatus"
    ~ b21_kai_weapon_type = "Broadsword"
    -> kai_review
+ { kai_page == 1 } [Broadsword Firefall] **Broadsword Firefall** ->
    ~ b21_kai_weapon = "Firefall"
    ~ b21_kai_weapon_type = "Broadsword"
    -> kai_review
+ [Generate at random] **Generate at random** -> kai_gen
+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->
    ~ kai_page = 1
    -> kai_pick
+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->
    ~ kai_page = 0
    -> kai_pick
- (kai_review)
{""}**Kai Weapon: {b21_kai_weapon_type} {b21_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->
    ~ b21_kai_weapon = ""
    ~ b21_kai_weapon_type = ""
    -> kai_pick
+ [Restart outfitting] **Restart outfitting** -> finish_kit
- (kai_gen)
~ temp kai_rnt = roll_rnt()
~ b21_kai_weapon = ""
~ b21_kai_weapon_type = ""
{ kai_rnt == 0:
    ~ b21_kai_weapon = "Spawnsmite"
    ~ b21_kai_weapon_type = "Axe"
}
{ kai_rnt == 1:
    ~ b21_kai_weapon = "Alema"
    ~ b21_kai_weapon_type = "Axe"
}
{ kai_rnt == 2:
    ~ b21_kai_weapon = "Magnara"
    ~ b21_kai_weapon_type = "Axe"
}
{ kai_rnt == 3:
    ~ b21_kai_weapon = "Sunstrike"
    ~ b21_kai_weapon_type = "Sword"
}
{ kai_rnt == 4:
    ~ b21_kai_weapon = "Kaistar"
    ~ b21_kai_weapon_type = "Sword"
}
{ kai_rnt == 5:
    ~ b21_kai_weapon = "Valiance"
    ~ b21_kai_weapon_type = "Sword"
}
{ kai_rnt == 6:
    ~ b21_kai_weapon = "Ulnarias"
    ~ b21_kai_weapon_type = "Sword"
}
{ kai_rnt == 7:
    ~ b21_kai_weapon = "Raumas"
    ~ b21_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 8:
    ~ b21_kai_weapon = "Illuminatus"
    ~ b21_kai_weapon_type = "Broadsword"
}
{ kai_rnt == 9:
    ~ b21_kai_weapon = "Firefall"
    ~ b21_kai_weapon_type = "Broadsword"
}
{""}**Random Kai Weapon {kai_rnt}: {b21_kai_weapon_type} {b21_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**
+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done
+ [Generate again] **Generate again** -> kai_gen
+ [Choose instead] **Choose instead** -> kai_pick
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and b21_kai_weapon == "":
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b21_bow_held() == 1 and b21_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b21_special_count()} incl. toggles), Weapons {weapons}, Bow {b21_has_bow}, Silver Bow {b21_has_silver_bow}, Arrows {b21_arrows}, Kai Weapon {b21_kai_weapon_type} {b21_kai_weapon}.**
{""}**Grand Master: {grand_master}. GWM {b21_gwm}. Kai name {b21_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Rank Kai Grand Master Senior.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
