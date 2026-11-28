# Two queues, not the valuation, decide Time-to-Yes

Code for our 02269 Process Mining (DTU) poster on the Nykredit property-valuation case:
object-centric process mining of 202,833 events (12,367 loans, 15,078 valuations,
Jan 2024 – Apr 2025) with pm4py, cross-checked in Celonis.

**Authors:** Kate O'Reilly, Birgir Snær Ingason, Lukas Alexander Hjortenfeldt, Nuzhat Zahan, Marc Estañol Altadill

## Main findings

| | |
|---|---|
| Loans meeting Nykredit's 25-day Time-to-Yes target | 6% (median 41.8 d) |
| Waiting time in two queues (wait to recalculate + result handover) | 61% (35% + 26%) |
| Loans that recalculate ("the loop") | 7,219 (58%) |
| Loans fitting the documented to-be Petri net / the "calculate once" net | 57.5% / 10.1% |
| On target if both queues are capped at 2 days (what-if, upper bound) | 79% |

## Run it

```bash
pip install -r requirements.txt
# put the five case CSVs in data/ (see data/README.md; not included in this repo)
./run_all.sh
google-chrome --headless --no-pdf-header-footer --print-to-pdf=poster/poster.pdf poster/poster.html
```

The full pipeline takes about a minute. Intermediate results (JSON, pickles, PNML models,
console logs) go to `outputs/`, charts and diagrams to `figures/`.

## What is on the poster and what is only here

The poster shows the main evidence (process map, waiting split, Petri net, conformance,
discovery benchmark, processor funnel plot, verification). The full 15-place Petri net, its
reachability graph, alignment deviation counts and the detailed processor statistics
(overdispersion test, ICC, bias-corrected Cramér's V) are in `outputs/`; extra charts are in
`figures/supplementary/`.

## Pipeline

| Script | What it does | Used on poster |
|---|---|---|
| `src/01_linking_checks.py` | Joins orders ↔ valuations on (property, timestamp), checks it is 1:1, links results to loans, counts never-received valuations, re-order timing, weekend events | method |
| `src/02_discovery.py` | Builds the to-be workflow net; benchmarks Alpha, Heuristics, IM, IMf (fitness, precision, soundness) | method, model |
| `src/02b_noise_sweep.py` | IM noise-threshold sweep used to choose 0.2 | method |
| `src/03_verification.py` | Reachability graph, safeness, deadlocks, Woflan soundness, token-game playout | model |
| `src/04_conformance.py` | Alignments and token replay against the documented to-be and the "calculate once" model | conformance |
| `src/05_performance.py` | Time-to-Yes, loop flag, handover lag, weekday batching, attribute tests, what-if | KPIs, charts, what-if |
| `src/06_waiting_decomposition.py` | Exact partition of each loan's timeline into waiting categories | waiting split |
| `src/07_root_cause.py` | Funnel limits, overdispersion, bias-corrected Cramér's V, random-intercept logit (ICC), LR test | limitations line |
| `src/08_poster_charts.py` | Charts on the poster (SVG), including the noise sweep and processor funnel plot | all |
| `src/09_supplementary_charts.py` | Supporting charts not on the poster (dotted chart, earlier chart versions) | repo only |
| `src/diagrams/*.py` | Hand-placed SVGs: process map, Petri net, object model; QR code to this repo | |
| `poster/build_poster.py` | Assembles the A1 poster as HTML (prints to one A1 page) | |

## Definitions

- **Time-to-Yes**: calendar days from *Financing Request Received* to *Loan Recommendation Completed*, per loan.
- **Loop**: a loan runs *Prepare Initial Financing Calculation* more than once (7,219 loans; 6,876 go directly
  *Update loan → Prepare calculation*, 343 via *Update customer*).
- **Result handover**: *Submit Valuation Result* (valuation object) → *Receive Valuation Result* (loan object).
- **Re-order**: a second or later valuation order on the same loan. All 3,004 re-orders re-value the same property.
- **What-if**: each loan's handover and/or recalculation wait capped at 2 days, everything else unchanged.
  No capacity limits, so the result is an upper bound.

## Notes on reproducibility

- `run_all.sh` fixes `PYTHONHASHSEED`. Most numbers are then identical between runs.
- Optimal alignments are not unique, and pm4py's tie-breaking varies between runs. Per-activity deviation
  counts for *Order valuation* can therefore shift by a few loans (2,626–2,635); fitness and fitting shares do not.
  The poster reports re-orders from the data (2,626 loans with at least two orders).
- The token-game playout is random; the number of distinct traces (4) is what matters.
- The poster's prose numbers are written into `poster/build_poster.py` by hand from the files in `outputs/`.
- Fonts: Space Grotesk and JetBrains Mono (SIL Open Font License, see `poster/fonts/`); body text uses Inter,
  which must be installed locally.

## Tools

pm4py 2.7.23 (open source) for all analysis in this repository; Celonis (OCPM, Process Adherence Manager)
was used separately to cross-check counts and conformance (57% vs 57.5%).
