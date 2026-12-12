# Contributing to Lone Wolf on eenk

## AI-assisted codebase (disclosure)

This port is **AI-assisted, human-verified**. Drafts (`tools/draft.py`
output), enrich passes (`bookNN/tools/enrich_p*.py`), and much of the
tooling were generated with AI help. That is normal here — contributors
are welcome to work the same way.

What keeps quality up is not how the code was written but the **QA gates**:
every book must pass its `book.json` QA list (`qa_full`, `qa_fuzz`, plus
`qa_p8` for Book 1 / `qa_montecarlo` for Books 2-29) run as
`python tools/qa/qa_<name>.py --book NN`. A change that fails QA does not
ship, whoever (or whatever) wrote it. Expect review to focus on gate
results, `decisions.log` entries, and the standards below.

## Repo map (read before touching anything)

- `engine/crt.ink`, `engine/toolkit.ink` — shared Ink engine. Change only
  for mechanics ALL books need; verify against every book's QA.
- `bookNN/book.json` — build config (pipeline order, INCLUDEs, signals).
  `tools/build.py` runs exactly these steps; it also owns the supported
  book list (`BOOKS`).
- `bookNN/rules.ink` — per-book mechanics + creation wizard(s). This is
  where Book N's special rules go, never in `engine/`.
- `bookNN/tools/enrich_p*.py` — per-book op lists, by design. Each pass
  owns fixed section ranges/topics; see the book README + `decisions.log`.
- `bookNN/qa_config.py` — per-book QA data (expected combat/RNT lists,
  ALLOW lists, fuzz parameters).
- `tools/{gen_crt,ingest,draft,fix_bold_cond,prune_checkpoints,lw_common,lw_ops}.py`
  + `tools/qa/` — shared pipeline. Fix bugs here once, not per book.
- Never commit: book text, EPUB/PDF/XHTML raws, `book*/build/`,
  `book*/ingest_output/`, `book*/book??.ink` prose drafts, `.bin`/`.eenk`.

## How to add Book N (runbook, Book 4 example)

Do NOT copy `book03/` as a template (old forks are retired). Create the
minimum config and grow the enrich chain pass by pass:

1. `book04/book.json` — copy the schema from `book03/book.json`: set
   `id`/`code`/`number`/`title`/`materials_dir`/`source_subdir`/`cover_*`,
   keep `includes` as `engine/crt.ink` + `engine/toolkit.ink` + `rules.ink`,
   keep `section_count`/`chunks`, start `pipeline` as
   `["gen_crt","ingest","draft","compile","qa"]` + `qa: ["qa_full","qa_fuzz"]`,
   add signals as triage reveals them.
2. `book04/rules.ink` — header-only stub first (creation-wizard TODO +
   a trivial compile-safe stub). Real mechanics arrive with ports.
3. `book04/qa_config.py` — minimal: `p8_enabled False`, montecarlo
   disabled, empty expected lists marked TODO, fill from real outputs.
4. `book04/tools/` — start empty (README stub ok). Add `enrich_pN.py`
   passes only when draft output needs them; wire each into
   `book.json` `pipeline` in order.
5. `book04/decisions.log` + `book04/README.md` + `book04/build.sh`
   (thin wrapper: `exec "$PY" "$SCRIPT_DIR/../tools/build.py" --book 04 "$@"`).
6. Register the book: add `"NN"` (`"04"`, `"05"`, `"06"`, `"07"`, `"08"`, `"09"`, `"10"`, `"11"`, …, `"26"`, `"27"`, `"28"`, `"29"`) to `BOOKS` in 7 files (`tools/build.py` + `tools/draft.py` + `tools/gen_crt.py` + `tools/ingest.py` + `tools/package_media.py` + `tools/qa/_common.py` + `tools/fix_bold_cond.py`) (until
   then `build.py --book NN` exits 1 with `ERROR: unknown --book 'NN'` — that is
   the intended guard, proven Nov 27: no silent build of a half-made book).
7. Runbook per pass: `gen_crt` → `ingest` → `draft --force` → write one
   enrich pass → re-run → `qa_full`/`qa_fuzz` → fix → repeat. Re-running
   `draft` wipes enrich output: always re-run the full chain after.
8. Finish: real `rules.ink` mechanics, full enrich chain, `qa_config.py`
   expects = observed-good values, full QA green, illustrations per
   `TOOLCHAIN.md`.

When does `engine/` change vs `rules.ink`? `engine/` only when a mechanic
applies to ALL books (new core pattern, inklecate workaround, FW change);
re-run every book's QA after. Anything Book-N-specific — items, fights,
section logic, wizards — goes in `bookNN/rules.ink` + `bookNN/tools/`.

## Code standards

- Stdlib-only Python (only exception: optional `Pillow` for cover-fit and media packing).
- No book prose anywhere in scripts, configs, logs, or docs. Tests and QA
  print section numbers/counts/regexes, never sentences.
- Enrich scripts are idempotent (markers, safe re-run) and carry no prose.
- Shared `tools/` scripts take `--book NN` (or `--all`); `tools/qa/` scripts take `--book`/`--book-dir` only (no `--all`);
  per-book `bookNN/tools/enrich_p*.py` are argless by design (they resolve
  their book dir from `__file__`); never hardcode book paths that
  `book.json` already provides.
- QA must pass: `python tools/build.py --book NN` green, including the
  book's full `book.json` `qa` list. No `ALLOW` growth without a
  `decisions.log` entry explaining the false positive.
- Sections `md5` discipline during refactors: structural moves must keep
  per-section output hashes stable unless the change is the point
  (then say so in the commit + `decisions.log`; manual discipline, no tool enforces).

## PR checklist

- [ ] No prose-bearing files staged (`git status`: no `book*/build/`,
      `book*/ingest_output/`, `book*/book??.ink`, raws, `.bin`/`.eenk`).
- [ ] `git diff --check` clean; changed-book README links resolve.
- [ ] Full build green for every touched book (`--book NN`, QA included).
- [ ] `decisions.log` updated for every judgement call (section + topic,
      no prose quotes).
- [ ] No new per-book forks of shared logic (engine stays shared;
      enrich op lists stay per-book by design).

## License

Scripts/tooling/docs: MIT (see `LICENSE`). Lone Wolf book text,
illustrations, raws, and any compiled story containing them stay under
Project Aon License 2019-12-02 (personal use only, no redistribution).
Download raws yourself via `download_books.sh`; keep conversions local.
