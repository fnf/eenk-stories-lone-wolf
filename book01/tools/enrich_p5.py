#!/usr/bin/env python3
"""P5 polish enrichment for Book 1 draft (idempotent, stdlib only).

Clears remaining 18 TODOs (1-link 11 + trailing 3 + evade-deferred 4),
wires Potion/Laumspur offers, converts auto-take to take/leave + swap
UI, adds potion reset to strips. No book sentences embedded. Match
patterns avoid prose (TODO markers + Ink code context + regex).

Workflow:
    python tools/draft_book01.py
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    python tools/enrich_p5.py
    <inklecate> build/full/book01_full.ink

Idempotent: knots already containing `// P5:` skip explicit ops;
generic potion pass skips knots containing `-> offer_potion ->`.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import STYLE_SHORT, explicit_split_pass, report_missing, sweep_offer_before_combat, todo_counts

HERE = Path(__file__).resolve().parent
BOOK01 = HERE.parent
FULL = BOOK01 / "build" / "full"


MARKER = "// P5:"

# Explicit per-section ops. Each op: ("str", old, new) exact-once.
PATCHES = {
    # --- P5a TODO clears: 1-link dual (trailing+1-link) ---
    8: [("str",
         "// TODO(trailing)\n// TODO(1-link-other)",
         "// P5: 1-link 8->70 linear + trailing surfaced")],
    214: [("str",
         "// TODO(trailing)\n// TODO(1-link-other)",
         "// P5: 1-link 214->125 linear + trailing surfaced")],
    # --- P5a 1-link singles ---
    16: [("str", "// TODO(1-link-other)",
          "// P5: 1-link 16->192 linear silent-divert verified")],
    48: [("str", "// TODO(1-link-other)",
          "// P5: 1-link 48->243 linear silent-divert verified")],
    69: [("str", "// TODO(1-link-other)",
          "// P5: 1-link 69->272 linear silent-divert verified")],
    150: [("str", "// TODO(1-link-other)",
           "// P5: 1-link 150->83 linear silent-divert verified")],
    301: [("str", "// TODO(1-link-other)",
           "// P5: 1-link 301->27 linear silent-divert verified")],
    346: [("str", "// TODO(1-link-other)",
           "// P5: 1-link 346->14 linear silent-divert verified")],
    # --- P5a trailing single ---
    43: [("str", "// TODO(trailing)",
          "// P5: trailing dropped-by-design combat+evade verified")],
    # --- P5a evade-deferred ---
    85: [("str", "// TODO(evade-deferred)",
          "// P5: evade-deferred plain 2-choice verified")],
    144: [("str", "// TODO(evade-deferred)",
           "// P5: evade-deferred plain 2-choice verified")],
    262: [("str", "// TODO(evade-deferred)",
           "// P5: evade-deferred plain 2-choice verified")],
    322: [("str", "// TODO(evade-deferred)",
           "// P5: evade-deferred plain 2-choice verified")],
    # --- Meal offer_laumspur (after require_meal block) ---
    37: [("str",
          "~ require_meal(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "~ require_meal(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
          "// P5: offer laumspur after meal\n-> offer_laumspur ->")],
    130: [("str",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
          "// P5: offer laumspur after meal\n-> offer_laumspur ->")],
    147: [("str",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
          "// P5: offer laumspur after meal\n-> offer_laumspur ->")],
    235: [("str",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
          "// P5: offer laumspur after meal\n-> offer_laumspur ->")],
    # --- Offer conversions: weapons ---
    15: [("str",
          "// P4: auto Sword\n~ add_weapon(Sword)",
          "// P4: auto Sword\n// P5: offer weapon UI\n-> offer_weapon(Sword) ->")],
    148: [("str",
          "// P4: auto Warhammer\n~ add_weapon(Warhammer)",
          "// P4: auto Warhammer\n// P5: offer weapon UI\n-> offer_weapon(Warhammer) ->")],
    255: [("str",
          "// P4: auto Sword Prince Sword\n~ add_weapon(Sword)",
          "// P4: auto Sword Prince Sword\n// P5: offer weapon pre-combat\n-> offer_weapon(Sword) ->")],
    290: [("str",
          "// P4: auto Quarterstaff\n~ add_weapon(Quarterstaff)",
          "// P4: auto Quarterstaff\n// P5: offer weapon UI\n-> offer_weapon(Quarterstaff) ->")],
    305: [("str",
          "// P4: auto Spear\n~ add_weapon(Spear)",
          "// P4: auto Spear\n// P5: offer weapon UI\n-> offer_weapon(Spear) ->")],
    # --- Offer conversions: pack singles ---
    124: [("str",
          "// P4: auto SilverKey\n~ add_pack(SilverKey)",
          "// P4: auto SilverKey\n// P5: offer pack UI\n-> offer_pack(SilverKey) ->")],
    137: [("str",
          "// P4: auto Gem 20-in-1 single slot\n~ add_pack(Gem)",
          "// P4: auto Gem 20-in-1 single slot\n// P5: offer pack UI\n-> offer_pack(Gem) ->")],
    161: [("str",
          "// P4: auto GoldenKey\n~ add_pack(GoldenKey)",
          "// P4: auto GoldenKey\n// P5: offer pack UI\n-> offer_pack(GoldenKey) ->")],
    193: [("str",
          "// P4: auto Scroll\n~ add_pack(Scroll)",
          "// P4: auto Scroll\n// P5: offer pack UI\n-> offer_pack(Scroll) ->")],
    199: [("str",
          "// P4: auto +1 meal partial\n~ add_meals_partial(1)",
          "// P4: auto +1 meal partial\n// P5: offer meals UI\n-> offer_meals(1) ->")],
    # --- Offer conversions: vordak (auto-take, router 123/328 already chose) ---
    # Normal: auto add + Took print, no second Take/Leave. Fallback to offer_vordak
    # only on has_backpack==1 failure (full -> Swap/Leave; offer silent on both-held).
    # No-backpack / both-held print Missed/Already-held, no extra choice.
    76: [("str",
          "// P4: auto Vordak after wound\n~ add_vordak_gem()",
          "// P4: auto Vordak after wound\n"
          "// P5: auto-take (router already chose) + full-pack fallback\n"
          "~ temp _p5vg = add_vordak_gem()\n"
          "{ _p5vg == 1:\n"
          "    **Took Vordak Gem. Pack: {pack}.**\n"
          "}\n"
          "{ _p5vg == 0 and has_backpack == 0:\n"
          "    **Missed Vordak Gem (no Backpack). Pack: {pack}.**\n"
          "}\n"
          "{ _p5vg == 0 and pack ? VordakGem and pack ? VordakGem2:\n"
          "    **Already hold Vordak Gems. Pack: {pack}.**\n"
          "}\n"
          "{ _p5vg == 0 and has_backpack == 1:\n"
          "    -> offer_vordak ->\n"
          "}")],
    304: [("str",
          "// P4: auto Vordak after wound\n~ add_vordak_gem()",
          "// P4: auto Vordak after wound\n"
          "// P5: auto-take (router already chose) + full-pack fallback\n"
          "~ temp _p5vg = add_vordak_gem()\n"
          "{ _p5vg == 1:\n"
          "    **Took Vordak Gem. Pack: {pack}.**\n"
          "}\n"
          "{ _p5vg == 0 and has_backpack == 0:\n"
          "    **Missed Vordak Gem (no Backpack). Pack: {pack}.**\n"
          "}\n"
          "{ _p5vg == 0 and pack ? VordakGem and pack ? VordakGem2:\n"
          "    **Already hold Vordak Gems. Pack: {pack}.**\n"
          "}\n"
          "{ _p5vg == 0 and has_backpack == 1:\n"
          "    -> offer_vordak ->\n"
          "}")],
    # --- Offer conversions: laumspur pickup ---
    113: [("str",
          "// P4: laumspur 2 doses 1-slot\n~ temp _p4h = add_pack(Herbs)\n{ _p4h == 1:\n    ~ laumspur = 2\n}",
          "// P4: laumspur 2 doses 1-slot\n// P5: offer laumspur pickup UI\n-> offer_laumspur_pickup(2) ->")],
    # --- Combined: backpack+meals+weapon ---
    20: [("str",
          "// P4: auto Backpack+2 meals+Dagger\n~ has_backpack = 1\n~ add_meals_partial(2)\n~ add_weapon(Dagger)",
          "// P4: auto Backpack+2 meals+Dagger\n~ has_backpack = 1\n"
          "// P5: offer meals+weapon UI\n-> offer_meals(2) ->\n-> offer_weapon(Dagger) ->")],
    62: [("str",
          "// P4: auto Backpack+3 meals+Sword\n~ has_backpack = 1\n~ add_meals_partial(3)\n~ add_weapon(Sword)",
          "// P4: auto Backpack+3 meals+Sword\n~ has_backpack = 1\n"
          "// P5: offer meals+weapon UI\n-> offer_meals(3) ->\n-> offer_weapon(Sword) ->")],
    # --- Combined: Potion + 1-link ---
    164: [("str",
          "// P4: auto Potion Alether use deferred P5\n~ add_pack(Potion)",
          "// P4: auto Potion Alether\n// P5: offer pack UI, drink via offer_potion pre-combat\n-> offer_pack(Potion) ->"),
         ("str",
          "// TODO(1-link-other)",
          "// P5: 1-link 164->308 linear silent-divert verified")],
    # --- Combined: Mace + 1-link ---
    243: [("str",
          "// P4: auto Mace\n~ add_weapon(Mace)",
          "// P4: auto Mace\n// P5: offer weapon UI\n-> offer_weapon(Mace) ->"),
         ("str",
          "// TODO(1-link-other)",
          "// P5: 1-link 243->97 linear silent-divert verified")],
    # --- Combined: meal + 1-link ---
    300: [("str",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
          "// P5: offer laumspur after meal\n-> offer_laumspur ->"),
         ("str",
          "// TODO(1-link-other)",
          "// P5: 1-link 300->13 linear silent-divert verified")],
    # --- Combined: meals+require+gold+sword (184) ---
    184: [("str",
          "// P4: +4 partial then must-eat w1\n~ add_meals_partial(4)\n~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "// P4: +4 partial then must-eat w1\n"
          "// P5: offer meals before eat + laumspur after\n"
          "-> offer_meals(4) ->\n~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
          "-> offer_laumspur ->"),
         ("str",
          "// P4: auto Sword\n~ add_weapon(Sword)",
          "// P4: auto Sword\n// P5: offer weapon UI\n-> offer_weapon(Sword) ->")],
    # --- Combined: exclusive choice (291) ---
    291: [("str",
          "// P4: Dagger-or-Spear exclusive\n{ has_disc(Weaponskill) and ws_weapon == Spear:\n    ~ add_weapon(Spear)\n- else:\n    ~ add_weapon(Dagger)\n}",
          "// P4: Dagger-or-Spear exclusive\n// P5: offer smart-chosen weapon\n"
          "{ has_disc(Weaponskill) and ws_weapon == Spear:\n"
          "    -> offer_weapon(Spear) ->\n"
          "- else:\n"
          "    -> offer_weapon(Dagger) ->\n}")],
    # --- Combined: meals + exchange (307, explicit exchange UI) ---
    307: [("str",
          "// P4: +1 meal + exchange-only Warhammer\n"
          "~ add_meals_partial(1)\n"
          "{ LIST_COUNT(weapons) >= 1 and not (weapons ? Warhammer):\n"
          "    ~ remove_one_weapon()\n"
          "    ~ add_weapon(Warhammer)\n"
          "}",
          "// P4: +1 meal + exchange-only Warhammer\n"
          "// P5: offer meals + exchange UI\n"
          "-> offer_meals(1) ->\n"
          "-> offer_weapon_exchange(Warhammer) ->")],
    # --- Combined: triple pickup (347) ---
    347: [("str",
          "// P4: auto Sword+Tinderbox+Torch\n~ add_weapon(Sword)\n~ add_pack(Tinderbox)\n~ add_pack(Torch)",
          "// P4: auto Sword+Tinderbox+Torch\n"
          "// P5: offer weapon+pack UI\n"
          "-> offer_weapon(Sword) ->\n-> offer_pack(Tinderbox) ->\n-> offer_pack(Torch) ->")],
    # --- Strips: add potion reset ---
    162: [("str",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
          "// P5: potion+healing verified (P8 P4)\n"
          "// P5: + potion reset\n"
          "~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0")],
    174: [("str",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
          "// P5: potion+healing verified (P8 P4)\n"
          "// P5: + potion reset\n"
          "~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0")],
    205: [("str",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
          "// P5: potion+healing verified (P8 P4)\n"
          "// P5: + potion reset\n"
          "~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0")],
    258: [("str",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
          "// P5: potion+healing verified (P8 P4)\n"
          "// P5: + potion reset\n"
          "~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0")],
    294: [("str",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0",
          "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
          "// P5: potion+healing verified (P8 P4)\n"
          "// P5: + potion reset\n"
          "~ pack = ()\n~ meals = 0\n~ weapons = ()\n~ has_backpack = 0\n~ laumspur = 0\n~ healing_potion = 0\n~ potion_active = 0")],
    188: [("str",
          "    ~ pack = ()\n    ~ meals = 0\n    ~ has_backpack = 0\n    ~ laumspur = 0\n    ~ healing_potion = 0\n    ~ potion_active = 0\n    // P4: pack-loss + no-backpack (P8 +healing/potion)",
          "    ~ pack = ()\n    ~ meals = 0\n    ~ has_backpack = 0\n    ~ laumspur = 0\n    ~ healing_potion = 0\n    ~ potion_active = 0\n"
          "    // P4: pack-loss + no-backpack (P8 +healing/potion)\n    // P5: verified (P8 P4)")],
    # --- Special 170: potion before temp mod ---
    170: [("str",
          "// P2: CS -3 whole-fight if no Torch; immune_mb=1 verified\n{ not (pack ? Torch and pack ? Tinderbox):",
          "// P5: offer potion before temp mod\n-> offer_potion ->\n"
          "// P2: CS -3 whole-fight if no Torch; immune_mb=1 verified\n{ not (pack ? Torch and pack ? Tinderbox):")],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              style=STYLE_SHORT, no_marker_msg="sect{sid}: patched but no P5 marker",
                              draft_hint="run draft first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: 283 R1 special (regex to avoid prose)
    # Insert offer_potion before R1 calc + clear on R1-win.
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        if "foe_end_283" not in text:
            continue
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        if 283 not in knots:
            continue
        knot = knots[283]
        if "-> offer_potion ->" not in knot:
            old = "~ temp foe_end_283 = 25\n~ temp r1_cs = effective_cs(0) + 2"
            if knot.count(old) != 1:
                errors.append("sect283 R1 offer insert pattern not found")
            else:
                knot = knot.replace(
                    old,
                    "// P5: offer potion before R1\n-> offer_potion ->\n"
                    "~ temp r1_cs = effective_cs(0) + 2",
                    1)
                # Keep foe_end line: re-add (replace removed it? no, we kept prefix? fix)
                # Actually old includes foe_end line; new must include it.
                # Patch above dropped foe_end; restore.
                knot = knot.replace(
                    "// P5: offer potion before R1\n-> offer_potion ->\n~ temp r1_cs",
                    "~ temp foe_end_283 = 25\n// P5: offer potion before R1\n-> offer_potion ->\n~ temp r1_cs",
                    1)
                knots[283] = knot
                if 283 not in patched and 283 not in skipped:
                    patched.append(283)
                # write back
                out = [head]
                for sid, s, e in spans:
                    out.append(knots[sid])
                write_text(p, "".join(out))
                text = read_text(p)
                head, spans = split_knots(text)
                knots = {sid: text[s:e] for sid, s, e in spans}
                knot = knots[283]
        # R1-win clear (regex, prose-agnostic)
        if "~ clear_potion()" not in knot or knot.count("~ clear_potion()") < 1:
            # Match R1-win block: { foe_end_283 <= 0 ... ~ combat_result = "win"
            pat = re.compile(
                r"(\{ foe_end_283 <= 0 and lw_dead == 0:\n(?:[^\n]*\n)*?\s*~ combat_result = \"win\")",
            )
            m = pat.search(knot)
            if not m:
                errors.append("sect283 R1-win clear pattern not found")
            else:
                # Insert clear before combat_result line, preserving prose line(s)
                block = m.group(1)
                lines = block.splitlines(keepends=True)
                # Find combat_result line idx
                for i, ln in enumerate(lines):
                    if '~ combat_result = "win"' in ln:
                        indent = ln[:len(ln) - len(ln.lstrip())]
                        lines.insert(i, f"{indent}~ clear_potion()\n")
                        break
                newblock = "".join(lines)
                knot = knot.replace(block, newblock, 1)
                # Ensure P5 marker present (offer line has it)
                if MARKER not in knot:
                    knot = knot.replace(
                        "-> offer_potion ->",
                        "// P5: R1-win clear\n-> offer_potion ->", 1)
                knots[283] = knot
                out = [head]
                for sid, s, e in spans:
                    out.append(knots[sid])
                write_text(p, "".join(out))
        else:
            if 283 not in patched and 283 not in skipped:
                skipped.append(283)
    # Phase C: generic potion before every combat call (shared sweep).
    gen_patched = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        did = sweep_offer_before_combat(
            knots, spans, "-> offer_potion ->",
            "// P5: offer potion pre-combat",
            ("combat_capped(", "combat("))
        gen_patched.extend(did)
        if did:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    # Phase D: RNT loud strip/pack-loss feedback (Issue #3 follow-up, presentation-only).
    # Draft+P4 leave 188 pack-loss and 205/294 pre-RNT strips silent; insert generic
    # bold after state changes. Idempotent: skip if loud line present (bare/guarded).
    # Bare ** intentional; fix_bold_cond guards before compile. No book text.
    loud_done = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        # 188 pack-loss branch (indented 4 spaces inside roll conditional).
        if 188 in knots:
            knot = knots[188]
            if "Backpack lost. Pack:" not in knot:
                anchor = "    // P5: verified (P8 P4)\n"
                if knot.count(anchor) != 1:
                    errors.append("sect188 loud pack-loss anchor found Nx (want 1x)")
                else:
                    loud = anchor + "    // P5: loud pack-loss feedback\n    **Backpack lost. Pack: {pack}, Meals: {meals}.**\n"
                    knots[188] = knot.replace(anchor, loud, 1)
                    loud_done.append(188)
                    dirty = True
        # 20/62 backpack grant feedback (r12 deferred, B02 sect31 pattern):
        # creation already sets has_backpack=1, so guard on the 0->1
        # transition only -- already-packed path stays silent (correct,
        # an unconditional Took would lie). Bare ** intentional (fix_bold).
        for _sid, _cmt in ((20, "// P4: auto Backpack+2 meals+Dagger\n"),
                           (62, "// P4: auto Backpack+3 meals+Sword\n")):
            if _sid not in knots:
                continue
            knot = knots[_sid]
            if "Took Backpack" in knot:
                continue
            anchor3 = _cmt + "~ has_backpack = 1\n"
            if knot.count(anchor3) != 1:
                errors.append(f"sect{_sid} backpack-feedback anchor found Nx (want 1x)")
                continue
            loud3 = (_cmt + "{ has_backpack == 0:\n"
                     "    ~ has_backpack = 1\n"
                     "    **Took Backpack.**\n"
                     "}\n")
            knots[_sid] = knot.replace(anchor3, loud3, 1)
            loud_done.append(_sid)
            dirty = True
        # 205/294 full strips before RNT roll (column 0).
        for _sid in (205, 294):
            if _sid not in knots:
                continue
            knot = knots[_sid]
            if "Gear lost. Pack:" in knot:
                continue
            anchor2 = "~ potion_active = 0\n"
            if knot.count(anchor2) != 1:
                errors.append(f"sect{_sid} loud strip anchor found Nx (want 1x)")
                continue
            loud2 = anchor2 + "// P5: loud strip feedback\n**Gear lost. Pack: {pack}, Weapons: {weapons}, Meals: {meals}.**\n"
            knots[_sid] = knot.replace(anchor2, loud2, 1)
            loud_done.append(_sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    # 283 handled in Phase B, not in PATCHES keys
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: generic potion knots={sorted(gen_patched)}")
    print(f"p5: loud RNT strips={sorted(loud_done)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
