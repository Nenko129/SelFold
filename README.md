# SelFold

**Reusing Private Selections for Dynamic Ordered Dictionaries**

SelFold lets a trusted data owner reuse private selections while three servers maintain authenticated dictionary pages. The implementation supports ordered key–value pages with two-context coverage, on-demand routing precision and a shared extension pool, and stable value slots with compressed local key order and one-context access. Both layout families use the same selection-retention and windowed-commit interface.

This is the current submission artifact: source code, final numerical results, and reproducibility tools. The two archives form **one snapshot**; extract both into the same directory. The repository does not contain historical manuscript versions, intermediate executables or encrypted page-state dumps.

## Start here

1. Download this repository using **Code → Download ZIP**, or clone it.
2. Run `python -B verify_artifact.py --extract workspace` to verify and unpack the complete snapshot.
3. On Windows x64, install the Python dependencies with `python -m pip install -r workspace/ordered/requirements.txt`.
4. Run `python -B verify_results.py workspace` to check saved measurements and resource-model tests without rerunning performance experiments.

| File | Contents |
|---|---|
| [source.zip](source.zip) | Current implementation, matched controls, build scripts, workload generators, examples and numerical analyzers |
| [results.zip](results.zip) | Final measurements, per-call timings, counters, memory peaks, paired summaries and model inputs |
| [REPRODUCING.md](REPRODUCING.md) | Source map, build commands, checks and new-run instructions |
| [RESULTS.md](RESULTS.md) | Paper claim → result location, units and interpretation |
| [MANIFEST.json](MANIFEST.json) | SHA-256 and size of every distributed source/result file |
| [CITATION.cff](CITATION.cff) | Authors and citation metadata |

After extraction, `ordered/` is the integrated ordered-page implementation; `stable-values/` implements the one-context layout. `reference-core/`, `frozen-directory/` and `routing/` provide the shared core and the matched baseline dependencies. System measurements are organized by mechanism under `results/`.

## Main results represented here

- One context saves **36.51%** caller time with the same table and read kernel at immediate commit.
- Independently calibrated stable-value layouts save **64.33%** and **82.73%** caller time against the directory for timestamp and million-key inputs under a **4 MiB native-owner** budget.
- Coverage and window controls isolate selector, communication and commit costs; remote-tree, sustained-update and controlled-network results report throughput, memory and boundary latency.
- Public resource selection reduces paired median caller time by **55.11%–67.11%** in five held-out conditions. The shared asymmetric condition is **0.64% slower**; its measurements are included.

Measurements use the models and resource accounting described in the paper. In particular, network results distinguish controlled same-machine multi-process experiments from physical multi-host deployments. Setup, caller time, native request time, and boundary tails remain separate metrics.

## Authors and license

Siyuan Ma, Taoteng Liao, Mingqian Li, Shichen Li, Zitong Xu, and Yanlong Wen (corresponding author).

Original code is distributed under the [MIT License](LICENSE). See [THIRD_PARTY.md](THIRD_PARTY.md) for dependencies, external baselines and data attribution.
