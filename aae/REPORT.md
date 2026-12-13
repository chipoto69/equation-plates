# Agentic Algorithm Engineering session

Target: `render.py`, Clifford and de Jong iteration. Correctness requires exact float64 arrays for all six specified cases and byte-identical Clifford PNG. Benchmark: sequential runs, five repetitions per case; case median, geometric mean across cases. No PDF was built because LaTeX is unavailable. The original source is preserved in `original.py`.

The `python` command was absent on the initial PATH and system `python3` lacked matplotlib; measurements used an existing numpy/matplotlib venv on the Stargazer box (Python 3.13). No packages were installed. Git metadata is read-only in this environment, so experiment diffs are preserved as patch files rather than commits.

Baseline: 0.343322 s geometric mean (case medians: 0.3396, 0.3689, 0.3713, 0.3315, 0.3263, 0.3255 s; Clifford then de Jong, seed order as requested).

## Hypothesis 1: local trigonometric bindings

Prediction: binding `np.sin` and `np.cos` once per function avoids repeated attribute lookups and reduces elapsed time by about 5–10%, without changing arithmetic. Correctness passed, including the PNG. The geometric mean was 0.308090 s (case medians 0.3141, 0.3351, 0.3297, 0.2902, 0.2917, 0.2910 s): 10.3% lower than baseline. **Keep.** Patch: `patches/0001-local-trig.patch`.

## Hypothesis 2: collect output in lists

Prediction: appending to Python lists and converting once to arrays would reduce indexed NumPy assignment overhead by about 5%. Correctness passed, but the geometric mean was 0.318492 s (0.3167, 0.3549, 0.3475, 0.2959, 0.2999, 0.3011 s), 3.4% slower than the current best. **Discard.** List allocation and conversion outweighed any assignment savings.

## Hypothesis 3: scalar math functions

Prediction: `math.sin` and `math.cos` eliminate scalar NumPy ufunc and NumPy scalar arithmetic overhead, reducing time by at least 40%; their different implementations could change rounding and fail the hard gate. All six full-size arrays and the rendered PNG passed exactly on the benchmark environment. Geometric mean: 0.088237 s (0.0804, 0.0970, 0.0945, 0.0800, 0.0900, 0.0889 s), 71.4% below the preceding best. **Keep.** Patch: `patches/0002-scalar-math.patch`. Exact agreement is verified for the requested cases on this environment; different math libraries or inputs are not covered by that evidence.

## Hypothesis 4: list collection with scalar math

Prediction: now that loop values are Python floats, list appends plus conversion may outperform repeated NumPy writes by about 5%. Correctness passed; geometric mean was 0.098270 s (0.0959, 0.1086, 0.1051, 0.0878, 0.0963, 0.0973 s), 11.4% slower than the current best. **Discard.** Conversion and memory allocation remain more costly.

## Hypothesis 5: write through memoryviews

Prediction: writable float64 memoryviews avoid NumPy scalar assignment dispatch and reduce elapsed time by about 5–15%, while retaining the same arrays. Correctness passed; geometric mean was 0.075163 s (0.0698, 0.0804, 0.0816, 0.0678, 0.0760, 0.0763 s), 14.8% below the preceding best. **Keep.** Patch: `patches/0003-memoryview-output.patch`.

## Hypothesis 6: unroll the output loop by two

Prediction: reducing loop iterations by half would save 3–8% despite additional indexing and code duplication. Correctness passed; geometric mean was 0.076941 s (0.0709, 0.0848, 0.0847, 0.0696, 0.0768, 0.0763 s), 2.4% slower than the current best. **Discard.** The extra index work and duplicated code did not repay the loop overhead saved.

## Final result

The accepted result is 0.075163 s versus 0.343322 s baseline, a **4.57× speedup** (78.1% lower elapsed time) using the geometric mean of the six case medians. These are single-session measurements and may vary with machine load. Each accepted change passed `np.array_equal` on float64 arrays for all six requested cases and a byte-for-byte rendered PNG comparison. Experiments ran sequentially to avoid resource contention; individual samples are retained in the logs. The six-hypothesis limit ended the session.

## Stargazer independent check (2026-12-13)

Re-run outside the agent session in a clean venv (numpy + matplotlib, `env -i`, no keys) against `origin/main:render.py`: 12/12 cases bit-identical (`np.array_equal`, float64) — the 6 benchmark cases plus held-out seeds 20261028, vellum-01, x for both families — and byte-identical PNGs for clifford and dejong seed 20261004. Median 0.335 s → 0.073 s per attractor (4.57×).

**Before merging:** run `python aae/bench.py --check` on the M4 Max. `math.sin/cos` (platform libm) vs `np.sin/cos` scalar loops are bit-identical on this Linux x86-64 box, but Apple arm64 libm may round differently, and the plates are seed-deterministic works. If the check fails on the Mac, keep only patch 0001 + 0003 (local binding + memoryview, no math swap).
