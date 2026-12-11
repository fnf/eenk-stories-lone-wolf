#!/bin/bash
# Book 25 one-command build (P0 scaffold only -- P1-P6 re-derivation pending, see README.md/decisions.log) (thin wrapper; see ../tools/build.py).
# Usage: ./build.sh [--skip-qa] [--skip-compile] [--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media] [--with-eenk] (single-book wrapper; do not pass --all)
# Pipeline (book.json): gen_crt->ingest->draft->enrich_p1->enrich_p2->enrich_p3->enrich_p4->enrich_p5->enrich_p6->fix_bold_cond->compile->qa (build.py reads book.json).
# Env: PYTHON, LONEWOLF_MATERIALS, INKLECATE, INKCPP_CL. See ../TOOLCHAIN.md.
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python}"
exec "$PY" "$SCRIPT_DIR/../tools/build.py" --book 25 "$@"
