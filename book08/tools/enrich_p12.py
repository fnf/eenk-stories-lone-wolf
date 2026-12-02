#!/usr/bin/env python3
"""P12 review (Audit A/B/C fixes) for Book 8 (idempotent, stdlib only).

Source-proven, fuzz-safe via open fallbacks / 0-safe consumes / 0-divert
loud+notices. Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets + markers).

Mechanics (Audit A):
- H1 multi-consume 331/349/178 (+156 harden): temp used-guard single-potion
  + pack removal at 0 (LaumspurPotion/Herbs ghost fix M5).
- M2/M3 Bow wipe 87/269: SilverBow Special only, ordinary Bow kept.
- M4 269 Mace branch (Vet/242 carry Special).
- M6 258/187 loud Bow status (rules b8_remove_one_weapon now Bow-aware).
- L1 214 blunt Mace + edged Short Sword labels (gates deferred kept).
- L2 168 1-arrow top-up (5/6, 11/12; 2-per-1C cannot fit).
- L4 194 Torch label fix (Lantern/Firesphere only; Torch unobtainable).
Content (Audit B):
- M1 89/299 fallback rename (board-or-afford honesty).
- M6 143 noun-explicit Pass, L3 37 verb Ask-about-Tadia.
- M3 64/321 multi-Sack menu (Take-1 / Take-max / Leave).
- L1 306 Map Take/Leave + offer_meals (wish-wording).
- L2 312 Scroll Take/Leave (wish-wording).
Rules (separate): Tutelary unarmed_rounds leak, Bow-aware loss,
offer_bow SilverBow guard, reserved comments, P1 164/231 win comments.

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P12:` skip explicit ops.
Fails loudly (exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P12:"

PATCHES = {
    # H1+M5 331 single-potion guard + pack ghost fix
    331: [("str",
          "// P2: consume Rendalim/Oede (heal Paido; single 103)\n{ b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    **Used Rendalim's Elixir.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb.**\n}\n// P9: Laumspur fallback (317 gate Laumspur-inclusive; Rendalim>Oede kept)\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    **Used Laumspur (8-dose jar).**\n}",
          "// P12: single-potion guard (P9 double-consume fix; Rendalim>Oede>Laumspur kept) + pack ghost fix\n~ temp used331 = 0\n{ used331 == 0 and b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    ~ used331 = 1\n    **Used Rendalim's Elixir.**\n}\n{ used331 == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    ~ used331 = 1\n    **Used Oede herb.**\n}\n{ used331 == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    { laumspur_potion == 0:\n        ~ pack -= LaumspurPotion\n    }\n    ~ used331 = 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ used331 == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    { laumspur == 0:\n        ~ pack -= Herbs\n    }\n    ~ used331 = 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ used331 == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    ~ used331 = 1\n    **Used Laumspur (8-dose jar).**\n}")],
    # H1+M5 349 same
    349: [("str",
          "// P2: bottle+potion flavor, Paido saved (no txn; single 10)\n// P9: healing consume (sole 261 inbound; Rendalim>Oede>Laumspur)\n{ b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    **Used Rendalim's Elixir.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    **Used Laumspur (8-dose jar).**\n}",
          "// P2: bottle+potion flavor, Paido saved (no txn; single 10)\n// P12: single-potion guard (P9 double-consume fix; Rendalim>Oede>Laumspur kept) + pack ghost fix\n~ temp used349 = 0\n{ used349 == 0 and b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    ~ used349 = 1\n    **Used Rendalim's Elixir.**\n}\n{ used349 == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    ~ used349 = 1\n    **Used Oede herb.**\n}\n{ used349 == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    { laumspur_potion == 0:\n        ~ pack -= LaumspurPotion\n    }\n    ~ used349 = 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ used349 == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    { laumspur == 0:\n        ~ pack -= Herbs\n    }\n    ~ used349 = 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ used349 == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    ~ used349 = 1\n    **Used Laumspur (8-dose jar).**\n}")],
    # H1+M5 178 same
    178: [("str",
          "// P2: potion+heal flavor, Paido saved (no txn; single 285)\n// P9: healing consume (sole 268 inbound; Rendalim>Oede>Laumspur)\n{ b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    **Used Rendalim's Elixir.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    **Used Laumspur (8-dose jar).**\n}",
          "// P2: potion+heal flavor, Paido saved (no txn; single 285)\n// P12: single-potion guard (P9 double-consume fix; Rendalim>Oede>Laumspur kept) + pack ghost fix\n~ temp used178 = 0\n{ used178 == 0 and b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    ~ used178 = 1\n    **Used Rendalim's Elixir.**\n}\n{ used178 == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    ~ used178 = 1\n    **Used Oede herb.**\n}\n{ used178 == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    { laumspur_potion == 0:\n        ~ pack -= LaumspurPotion\n    }\n    ~ used178 = 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ used178 == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    { laumspur == 0:\n        ~ pack -= Herbs\n    }\n    ~ used178 = 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ used178 == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    ~ used178 = 1\n    **Used Laumspur (8-dose jar).**\n}")],
    # 156 harden (same shape, Oede unreachable but guard)
    156: [("str",
          "// P2: korovax cure if held (consume) + -6 (single 318; 2-day window abstracted)\n{ b8_has_tincture == 1:\n    ~ b8_has_tincture = 0\n    **Used Tincture of Oxydine (korovax cured).**\n}\n{ b8_has_tincture == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb (korovax cured).**\n}\n{ b8_has_tincture == 0 and b8_has_oede == 0:\n    **Wound infected (korovax; find cure soon).**\n}",
          "// P2: korovax cure if held (consume) + -6 (single 318; 2-day window abstracted)\n// P12: single-cure guard (331/349/178 parity; Oede unreachable B8 but hardened)\n~ temp used156 = 0\n{ used156 == 0 and b8_has_tincture == 1:\n    ~ b8_has_tincture = 0\n    ~ used156 = 1\n    **Used Tincture of Oxydine (korovax cured).**\n}\n{ used156 == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    ~ used156 = 1\n    **Used Oede herb (korovax cured).**\n}\n{ used156 == 0:\n    **Wound infected (korovax; find cure soon).**\n}")],
    # M2 87 SilverBow only
    87: [("str",
          "// P2: Silver Bow destroyed (delete Special; nav 273/124 kept)\n~ b8_has_silver_bow = 0\n~ b8_has_bow = 0\n**Silver Bow destroyed.**",
          "// P2: Silver Bow destroyed (delete Special; nav 273/124 kept)\n// P12: SilverBow Special only (ordinary Bow kept)\n~ b8_has_silver_bow = 0\n**Silver Bow destroyed.**")],
    # M3+M4 269 Bow fix + Mace branch (2 ops)
    269: [("str",
          "{ lost269 == 0 and b8_has_silver_bow == 1:\n    ~ b8_has_silver_bow = 0\n    ~ b8_has_bow = 0\n    ~ lost269 = 1\n    **Lost Silver Bow.**\n}",
          "// P12: SilverBow Special only (ordinary Bow kept)\n{ lost269 == 0 and b8_has_silver_bow == 1:\n    ~ b8_has_silver_bow = 0\n    ~ lost269 = 1\n    **Lost Silver Bow.**\n}"),
          ("str",
          "{ lost269 == 0 and b8_has_lodestone == 1:\n    ~ b8_has_lodestone = 0\n    ~ lost269 = 1\n    **Lost Lodestone.**\n}\n{ lost269 == 0 and special ? Crystal:",
          "{ lost269 == 0 and b8_has_lodestone == 1:\n    ~ b8_has_lodestone = 0\n    ~ lost269 = 1\n    **Lost Lodestone.**\n}\n// P12: Jewelled Mace Special (Vet/242 carry; B8 VAR order)\n{ lost269 == 0 and b8_has_jewelled_mace == 1:\n    ~ b8_has_jewelled_mace = 0\n    ~ lost269 = 1\n    **Lost Jewelled Mace.**\n}\n{ lost269 == 0 and special ? Crystal:")],
    # M6 258 loud Bow status
    258: [("str",
          "~ temp _w258 = b8_remove_one_weapon()\n{ _w258 == 1:\n    **Weapon disintegrated. Weapons: {weapons}.**\n}",
          "// P12: loud Bow status (rules Bow-aware loss)\n~ temp _w258 = b8_remove_one_weapon()\n{ _w258 == 1:\n    **Weapon disintegrated. Weapons: {weapons}. Bow: {b8_has_bow}.**\n}")],
    # M6 187 loud Bow status
    187: [("str",
          "~ temp _w187 = b8_remove_one_weapon()\n{ _w187 == 1:\n    **Weapon crushed. Weapons: {weapons}.**\n}",
          "// P12: loud Bow status (rules Bow-aware loss)\n~ temp _w187 = b8_remove_one_weapon()\n{ _w187 == 1:\n    **Weapon crushed. Weapons: {weapons}. Bow: {b8_has_bow}.**\n}")],
    # M1 89/299 fallback honesty
    89: [("str",
          "+ [Cannot afford the fare.] **Cannot afford the fare.** -> sect348",
          "// P12: board-or-afford honesty (source 2-way)\n+ [Cannot afford or do not wish to board.] **Cannot afford or do not wish to board.** -> sect348")],
    299: [("str",
          "+ [Cannot afford the fare.] **Cannot afford the fare.** -> sect348",
          "// P12: board-or-afford honesty (source 2-way)\n+ [Cannot afford or do not wish to board.] **Cannot afford or do not wish to board.** -> sect348")],
    # 214 full taxonomy (2 ops)
    214: [("str",
          "// P10: edged label fix (gates deferred, both open)\n+ [Use an edged weapon (Dagger, Axe, Spear, Sword, or Broadsword).] **Use an edged weapon (Dagger, Axe, Spear, Sword, or Broadsword).** -> sect235",
          "// P12: edged full list incl Short Sword (gates deferred kept)\n+ [Use an edged weapon (Sword, Dagger, Axe, Spear, Short Sword, or Broadsword).] **Use an edged weapon (Sword, Dagger, Axe, Spear, Short Sword, or Broadsword).** -> sect235"),
          ("str",
          "// P10: blunt label fix (gates deferred, both open)\n+ [Use a blunt weapon (Warhammer, Quarterstaff, or Bow).] **Use a blunt weapon (Warhammer, Quarterstaff, or Bow).** -> sect187",
          "// P12: blunt full list incl Mace (gates deferred kept)\n+ [Use a blunt weapon (Mace, Warhammer, Quarterstaff, or Bow).] **Use a blunt weapon (Mace, Warhammer, Quarterstaff, or Bow).** -> sect187")],
    # M6 143 noun-explicit
    143: [("str",
          "+ {b8_has_pass == 1} [Show it to the guard.] **Show it to the guard.** -> sect18",
          "// P12: noun-explicit Pass (135 parity)\n+ {b8_has_pass == 1} [Show your Pass to the guard.] **Show your Pass to the guard.** -> sect18")],
    # L3 37 verb
    37: [("str",
          "+ [Tadia the Prophetess.] **Tadia the Prophetess.** -> sect244",
          "// P12: verb+object (source ask-about)\n+ [Ask about Tadia the Prophetess.] **Ask about Tadia the Prophetess.** -> sect244")],
    # L4 194 Torch label fix
    194: [("str",
          "+ {b8_has_light() == 1} [Use a light (Torch, Lantern, or Firesphere).] **Use a light (Torch, Lantern, or Firesphere).** -> sect283",
          "// P12: Lantern/Firesphere only (Torch unobtainable B8)\n+ {b8_has_light() == 1} [Use a light (Lantern or Firesphere).] **Use a light (Lantern or Firesphere).** -> sect283")],
    # M3 64 multi-Sack menu
    64: [("str",
          "// P2: take 1 Silver Sack if room (nav 152/120 kept)\n{ has_backpack == 1 and pack_used() < 8:\n    ~ b8_silver_sacks = b8_silver_sacks + 1\n    **Took Sack of Silver (Backpack). Sacks: {b8_silver_sacks}.**\n}\n{ has_backpack == 0 or pack_used() >= 8:\n    **Left Silver (pack full).**\n}\n+ [Continue along the valley.] **Continue along the valley.** -> sect152\n+ [Investigate the mine.] **Investigate the mine.** -> sect120",
          "// P12: multi-Sack menu (Take-1 / Take-max / Leave; pack8-checked; P2 single superseded)\n+ {has_backpack == 1 and pack_used() < 8} [Take 1 Sack of Silver.] **Take 1 Sack of Silver.** -> take64a\n+ {has_backpack == 1 and pack_used() < 8} [Take as many Sacks as you can carry.] **Take as many Sacks as you can carry.** -> take64b\n+ [Leave the Silver.] **Leave the Silver.** -> nav64\n-- (take64a)\n~ b8_silver_sacks = b8_silver_sacks + 1\n**Took 1 Sack of Silver. Sacks: {b8_silver_sacks}.**\n-> nav64\n-- (take64b)\n~ temp space64 = 8 - pack_used()\n~ b8_silver_sacks = b8_silver_sacks + space64\n**Took {space64} Sacks of Silver. Sacks: {b8_silver_sacks}.**\n-> nav64\n-- (nav64)\n+ [Continue along the valley.] **Continue along the valley.** -> sect152\n+ [Investigate the mine.] **Investigate the mine.** -> sect120")],
    # M3 321 multi-Sack menu
    321: [("str",
          "// P2: take 1 Silver Sack if room (nav 152/120 kept)\n{ has_backpack == 1 and pack_used() < 8:\n    ~ b8_silver_sacks = b8_silver_sacks + 1\n    **Took Sack of Silver (Backpack). Sacks: {b8_silver_sacks}.**\n}\n{ has_backpack == 0 or pack_used() >= 8:\n    **Left Silver (pack full).**\n}\n+ [Leave the cabin and continue up the valley.] **Leave the cabin and continue up the valley.** -> sect152\n+ [Investigate the mine.] **Investigate the mine.** -> sect120",
          "// P12: multi-Sack menu (Take-1 / Take-max / Leave; pack8-checked; P2 single superseded)\n+ {has_backpack == 1 and pack_used() < 8} [Take 1 Sack of Silver.] **Take 1 Sack of Silver.** -> take321a\n+ {has_backpack == 1 and pack_used() < 8} [Take as many Sacks as you can carry.] **Take as many Sacks as you can carry.** -> take321b\n+ [Leave the Silver.] **Leave the Silver.** -> nav321\n-- (take321a)\n~ b8_silver_sacks = b8_silver_sacks + 1\n**Took 1 Sack of Silver. Sacks: {b8_silver_sacks}.**\n-> nav321\n-- (take321b)\n~ temp space321 = 8 - pack_used()\n~ b8_silver_sacks = b8_silver_sacks + space321\n**Took {space321} Sacks of Silver. Sacks: {b8_silver_sacks}.**\n-> nav321\n-- (nav321)\n+ [Leave the cabin and continue up the valley.] **Leave the cabin and continue up the valley.** -> sect152\n+ [Investigate the mine.] **Investigate the mine.** -> sect120")],
    # L1 306 Map Take/Leave + offer_meals
    306: [("str",
          "// P2: Tharro Map + 1 Meal + Axe takes (single 318)\n~ b8_has_tharro_map = 1\n**Took Map of Tharro (Special).**\n-> take_meals(1) ->\n-> b8_offer_weapon(Axe) ->",
          "// P12: Map Take/Leave + declinable Meal (wish-wording; P2 forced superseded)\n+ [Take the Map of Tharro.] **Take the Map of Tharro.** -> take306map\n+ [Leave the Map of Tharro.] **Leave the Map of Tharro.** -> skip306map\n-- (take306map)\n~ b8_has_tharro_map = 1\n**Took Map of Tharro (Special).**\n-> after306map\n-- (skip306map)\n**Left the Map of Tharro.**\n-> after306map\n-- (after306map)\n-> offer_meals(1) ->\n-> b8_offer_weapon(Axe) ->")],
    # L2 312 Scroll Take/Leave
    312: [("str",
          "// P2: Scroll take (Special pocket)\n~ b8_has_scroll = 1\n**Took Scroll (Special).**\n-> sect255",
          "// P12: Scroll Take/Leave (wish-wording; P2 forced superseded)\n+ [Take the Scroll.] **Take the Scroll.** -> take312\n+ [Leave the Scroll.] **Leave the Scroll.** -> skip312\n-- (take312)\n~ b8_has_scroll = 1\n**Took Scroll (Special).**\n-> sect255\n-- (skip312)\n**Left the Scroll.**\n-> sect255")],
    # L2 168 1-arrow top-up
    168: [("str",
          "// P10: arrows 2-per-1C + quiver + 6/quiver cap (P2 1C single superseded)\n+ {gold >= 1 and b8_has_quiver >= 1 and b8_arrows + 2 <= b8_has_quiver * 6} [Buy 2 Arrows (1C).] **Buy 2 Arrows (1C).** ->",
          "// P10: arrows 2-per-1C + quiver + 6/quiver cap (P2 1C single superseded)\n// P12: 1-arrow top-up for 5/6, 11/12 (2-per-1C cannot fit; 1C overpay, source 2L/arrow unrepresentable)\n+ {gold >= 1 and b8_has_quiver >= 1 and b8_arrows + 1 <= b8_has_quiver * 6 and b8_arrows + 2 > b8_has_quiver * 6} [Buy 1 Arrow (1C).] **Buy 1 Arrow (1C).** ->\n    ~ gold = gold - 1\n    ~ b8_arrows = b8_arrows + 1\n    **Bought 1 Arrow. Arrows: {b8_arrows}. Gold: {gold}.**\n    -> shop168\n+ {gold >= 1 and b8_has_quiver >= 1 and b8_arrows + 2 <= b8_has_quiver * 6} [Buy 2 Arrows (1C).] **Buy 2 Arrows (1C).** ->")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P12 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = {
        37: "Ask about Tadia",
        64: "take64b",
        87: "SilverBow Special only",
        89: "do not wish to board",
        143: "Show your Pass",
        156: "used156",
        168: "Buy 1 Arrow",
        178: "used178",
        187: "Bow: {b8_has_bow}",
        194: "Lantern or Firesphere",
        214: "Short Sword, or Broadsword",
        258: "Bow: {b8_has_bow}",
        269: "Jewelled Mace",
        299: "do not wish to board",
        306: "take306map",
        312: "take312",
        321: "take321b",
        331: "used331",
        349: "used349",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P12 verify missing '{frag}'")
    # Danger preserved (9 legs) + notices (211/258/283).
    for sid, tgt in ((31, 237), (132, 263), (142, 21), (211, 75), (216, 21), (258, 75), (283, 165), (337, 200), (344, 21)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P12 must preserve)")
    for sid, frag in ((211, "hand weapons cannot harm"), (283, "calling to the dwarf is fatal"), (258, "hand weapons cannot harm the Helghast")):
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} notice missing '{frag}'")
    # No-divert-change audit for touched sids (new stitches internal only).
    expect_divs = {37: [244, 299], 64: [152, 120], 87: [273, 124], 89: [266, 348],
                   143: [18, 286, 204], 156: [318], 168: [264, 304], 178: [285],
                   187: [177], 194: [283, 118, 152], 214: [235, 187], 258: [27, 75],
                   269: [135], 299: [266, 348], 306: [318], 312: [255],
                   321: [152, 120], 331: [103], 349: [10]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
    for sid in sorted(set(patched) | set(PATCHES)):
        txt = tables.get(sid, "")
        if not txt:
            continue
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                mm = re.search(r"\[([^\]]*)\]", s)
                if mm:
                    if mm.group(1) != "Continue.":
                        labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p12: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p12: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
