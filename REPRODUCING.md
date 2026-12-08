# Reproducing SelFold

## Environment

The measured native implementation uses Windows x64, an AVX2-capable CPU, MSVC 14.41, Windows SDK and Python 3.13. The reference host is an Intel Core i7-12700. Install Visual Studio C++ x64 tools for compilation; install `ordered/requirements.txt` for the Python drivers. The default native-process budgets are 4 MiB for the owner and 128 MiB per server. Python orchestration, initial-data generation and link emulation are outside those native-process caps.

The saved-data checker requires no executable build. `verify_artifact.py` uses only the Python standard library. `verify_results.py` also imports the Windows study drivers and their declared Python dependencies.

## Source map

| Directory | Mechanism |
|---|---|
| `ordered/native/` | Maximum-key tree, Frozen partitions, exact directories, shared extension slots, selectors, authentication and commit core |
| `ordered/selfold/` | Six-operation API, public resource bounds and configuration, local/remote sessions and network shaping |
| `ordered/tests/` | Independent resource and semantic checks |
| `ordered/tools/` | Public calibration, held-out selection and membership-budget studies |
| `stable-values/` | Compressed exact key order, sparse changes, stable lanes, one-context operations, fresh-selector and matched-table controls |
| `reference-core/` | Shared native server/core and tree reference used by the stable-value controls |
| `frozen-directory/` | Frozen/precise-directory control, transport and dynamic workload oracle |
| `routing/` | Routing compiler, exact sampled order and frozen USGS timestamp input |

## Build and check the ordered-page layout

Run from the extracted `ordered` directory:

```powershell
python -m pip install -r requirements.txt
python -B build.py --out build_reproduction
python -B -m unittest tests.test_resources
python -B tests/validate_integration.py results/reproduce_integration --build build_reproduction
python -B tests/validate_resources.py results/reproduce_resources --build build_reproduction
python -B tests/validate_emulation.py results/reproduce_network --build build_reproduction
```

To run public calibration and application holdout:

```powershell
python -B tools/calibrate_resources.py results/reproduce_calibration --build build_reproduction
python -B tools/study_public_selection.py results/reproduce_holdout --profile results/reproduce_calibration/service_profile.json --build build_reproduction
```

## Build and check the stable-value layout

Keep all extracted directories side by side. From `reference-core`, run `python -B build.py`; from `frozen-directory`, run `python -B compile_final.py`. Then, from `stable-values`:

```powershell
python -B build_one.py
python -B build_classes.py
python -B build_matched.py
python -B smoke.py
Get-Content example.jsonl | python -B session.py
```

For the saved-data audit, `python -B analyze.py` checks the complete 572-session numerical summary. This public entry verifies the numerical records without requiring archived EXE hashes; `verify_artifact.py` separately verifies the distributed source/data snapshot.

For new measurements, use a fresh output directory:

```powershell
python -B study_one.py results_reproduction
python -B validate.py results_reproduction
python -B study_classes.py results_reproduction/classes.jsonl
python -B followup.py results_reproduction
python -B frontier.py results_reproduction
python -B analyze.py --results results_reproduction --out results_reproduction/summary.json --save
```

The study scripts construct their public workload designs and record all completed calls. Calibration chooses page widths using separate public training inputs. Timing varies with the host; compare complete paired histories and recorded resource accounting. Do not run competing performance sessions concurrently. After a completed run has terminated and its numerical output has been checked, remove its temporary executables, object files and page-state dumps. Keep source code and numeric results.

## Result conventions

Native work and timings are retained at their measured granularity. The saved-data verifier recomputes the stable-value summary and the public-selection caller-time comparisons; it checks the system-record inventories and the resource model. It does not launch a new timing study or reinterpret emulated links as physical hosts. The system-wide summary tables and completed raw metric records remain available under `results/`.
