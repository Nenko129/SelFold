# Final result index

Paths below are relative to the extracted workspace. Each directory is named for the architectural question it answers.

| Question / paper result | Numerical evidence |
|---|---|
| Single-context coverage, retained versus fresh selectors, same-table controls, trusted-memory frontier | `stable-values/results/*.jsonl`, `stable-values/summary.json` |
| Public calibration and selection under memory/network budgets | `ordered/results/public_calibration/`, `ordered/results/public_selection_holdout/` |
| Successful membership-change budget and shared extension capacity | `ordered/results/change_budget/` |
| Maximum-key navigation and routing precision | `reference-core/results/`, `routing/results/`, `routing/packed-results/` |
| Frozen partitions, shared slots and dynamic dictionary workloads | `frozen-directory/results/`, `frozen-directory/summary.json` |
| Remote depth and all-layer window costs | `results/remote-depth/summary.json`, `results/remote-depth/runs/` |
| Sustained histories, memory/window menu and boundary latency | `results/sustained-updates/summary.json`, `results/sustained-updates/runs/` |
| Controlled propagation delays | `results/network-rtt/summary.json`, `results/network-rtt/runs/` |
| Four-process node simulation with calibrated links | `results/network-nodes/summary.json`, `results/network-nodes/runs/` |
| External PRAC comparison under the paper's stated models | `results/external-baseline/analysis.json`, `results/external-analysis/` |
| Window/retention mechanisms, integer certificate and paper cost models | `results/mechanisms/`, `results/paper/` |

The stable-value study contains **572 completed sessions and 91,062 checked calls**. Its records include calibration, matched-table/kernel controls, fresh-selector controls, network and memory-frontier measurements. `summary.json` is recomputed from the complete numerical input, including slower observations.

The public selector has **144 public calibration sessions** and **66 held-out runs / 269,952 calls**. Per-run caller latencies, logical input/output hashes, four native process exits and memory peaks are retained. The per-condition paired comparisons retain the negative shared-asymmetric result.

The four-node study has **120 completed runs / 7,680 operations**. The controlled-RTT study has **288 runs / 55,296 operations**. Remote-depth and sustained-history summaries retain resource rejections alongside the completed runs; raw native metric files cover successful completions. These counts describe the evaluated workload sets, not independent randomized deployments.

The native files use their explicit metric names and units: caller arrays ending in `_ns` are nanoseconds; native counters ending in `_ticks` are divided by the corresponding recorded clock `frequency`; wire/scan counters are bytes; process peaks are bytes unless a summary explicitly converts to MiB. Stable-value summaries report milliseconds and paired percentage reductions. Boundary p99 refers to committing calls and is distinct from overall p99.

All numerical leaves were checked against the retained originals while preparing this snapshot. Only public path names and textual provenance labels were normalized. The checksums in `MANIFEST.json` refer to this public snapshot. No performance experiment was rerun to produce this release.
