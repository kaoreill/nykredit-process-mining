#!/usr/bin/env bash
# Reproduces every number and figure on the poster. Run from the repository root.
set -euo pipefail
export PYTHONHASHSEED=0   # alignments and playout break ties via hashing: fix it for reproducibility
mkdir -p outputs figures figures/supplementary
for f in data/loan_events.csv data/valuation_events.csv data/loan_cases.csv data/valuation_cases.csv data/properties.csv; do
  [ -f "$f" ] || { echo "Missing $f (see data/README.md)"; exit 1; }
done
python src/01_linking_checks.py      > outputs/01_linking_checks.txt
python src/02_discovery.py           > outputs/02_discovery.txt
python src/02b_noise_sweep.py        > outputs/02b_noise_sweep.txt
python src/03_verification.py        > outputs/03_verification.txt
python src/04_conformance.py         > outputs/04_conformance.txt      # alignments: a few minutes
python src/05_performance.py         > outputs/05_performance.txt
python src/06_waiting_decomposition.py > outputs/06_waiting_decomposition.txt
python src/07_root_cause.py          > outputs/07_root_cause.txt
python src/08_poster_charts.py
python src/09_supplementary_charts.py
python src/diagrams/object_model.py
python src/diagrams/process_map.py
python src/diagrams/petri_net.py
python src/diagrams/qr_code.py
python poster/build_poster.py
echo "Done. Open poster/poster.html in Chrome and print to PDF (page size is set to A1),"
echo "or: google-chrome --headless --no-pdf-header-footer --print-to-pdf=poster/poster.pdf poster/poster.html"
