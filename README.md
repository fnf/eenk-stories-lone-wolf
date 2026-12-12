# Lone Wolf on eenk (Xteink X4)

Playable Lone Wolf gamebook ports for the eenk firmware on Xteink X4 readers, built on the Ink scripting system.

Books 1-29 are done and playable, with illustrations (20+ interior images + smalls + cover per book; Book 29 source has 0 interior figures, cover only; per-book READMEs authoritative). Gameplay is full-auto: combat, inventory, and choice filtering are handled for you.

This repo contains only the porting pipeline and game engine. Book text and images are not included — the build downloads them locally from Project Aon and converts them on your machine.

## Build

Run in Git Bash on Windows, or any POSIX shell, from the repo root.

Prerequisites:

- Python 3.10+ (tested 3.13)
- `pip install -r requirements.txt` (`Pillow` is optional, used to fit the cover to 480x800 and to pack `.media`)
- `inklecate` v1.1.1 — https://github.com/inkle/ink/releases/tag/v1.1.1
- `inkcpp_cl` — bundled with eenky (`resources/ink/win/inkcpp_cl.exe`), or built from https://github.com/fnf/inkcpp.git (`eenk-patches` branch)
- `eenky` IDE — https://github.com/t0mg/eenky/releases (for the simulator; the `.eenk` package can also be built headless, see below)

1. Download the book raws (gitignored, stays on your machine):

```bash
./download_books.sh 1 29
```

2. Point the build at the compilers (or put them on `PATH`):

```bash
export INKLECATE=/path/to/inklecate
export INKCPP_CL=/path/to/inkcpp_cl
```

3. Build a book:

```bash
python tools/build.py --book 01
python tools/build.py --book 05
python tools/build.py --all
```

Output lands in `bookNN/build/full/` (e.g. `book01/`, `book05/`): `bookNN_full.ink`, `.json`, `.bin`, plus PNGs.
Add `--with-media` to also build the `.media` sidecar (cover + illustrations,
dithered for e-ink); add `--with-eenk` for the installable `.eenk` ZIP as well. Use
`--cover PATH` to build with a custom cover image instead of the default one:

```bash
python tools/build.py --book 01 --with-media --with-eenk
python tools/build.py --book 01 --cover my-cover.jpg --with-eenk
```

4. Alternative packaging in eenky: open `bookNN/build/full/bookNN_full.ink` in eenky. One click produces `.eenk` (= `.bin` + `.media` + fonts). This does the same media packing via the GUI.

## Converter manifest (`eenk-converter.json`)

Each item's `lastUpdateTime` is the committer time (UTC) of the last commit
that changed that book's output-determining files (`bookNN/rules.ink`,
`bookNN/tools/`, `bookNN/book.json`) — never a shared/cloned timestamp.
Only change a book's `lastUpdateTime` when that book itself changed;
doc-only edits and edits to the manifest itself do not count. After
committing a book change, run `python tools/update_last_update_times.py`
(needs a full-history clone), commit the converter-only follow-up, and
`--check` will list any stale entries.

## Install

Requires eenk firmware with `Undo last choice` (universal pre-choice snapshot).

- Recommended: eenky Device Manager over USB. It handles `.eenk` directly.
- Manual SD: unzip the `.eenk` (rename to `.zip` first), then copy `*.bin` + same-basename `*.media` to `/stories/lonewolfNN/` (e.g. `lonewolf01/`/`lonewolf05/`) on the SD card. Do not copy the `.eenk` file itself to SD — the firmware cannot read it.
