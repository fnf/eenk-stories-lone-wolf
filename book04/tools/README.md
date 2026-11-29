# book04/tools — enrich passes (P0: empty)

Add `enrich_pN.py` passes only when draft output needs them; wire each into
`../book.json` `pipeline` in order (CONTRIBUTING runbook).

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).
