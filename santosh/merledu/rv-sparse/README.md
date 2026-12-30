# merledu/rv-sparse

Organization: MERL · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [merledu/rv-sparse](https://github.com/merledu/rv-sparse)

## [#47](https://github.com/merledu/rv-sparse/pull/47): tools: handle skew-symmetric Matrix Market files

- **Status:** Waiting for review (opened 2026-12-18)
- **Problem:** Skew-symmetric Matrix Market files are loaded wrong
- **Change:** Mirrored entries now get the opposite sign.
- **Issue:** [merledu/rv-sparse#46](https://github.com/merledu/rv-sparse/issues/46)
- **Tests:** The new test fails before the fix. `make test` passes.
- **Branch and size:** into `main`, +154 -5 lines
- **Code:** [pr-47.diff](pr-47.diff)

## [#76](https://github.com/merledu/rv-sparse/pull/76): bench: keep --baseline scalar_f32 from selecting autovec

- **Status:** Waiting for review (opened 2026-12-28)
- **Problem:** The benchmark report compares against the wrong baseline
- **Change:** The baseline build is preferred when two builds share a kernel.
- **Tests:** See the PR.
- **Branch and size:** into `main`, +63 -9 lines
- **Code:** [pr-76.diff](pr-76.diff)

## [#81](https://github.com/merledu/rv-sparse/pull/81): bench: include the baseline when running --kernels autovec

- **Status:** Waiting for review (opened 2026-12-29)
- **Problem:** Filtered benchmark runs have no baseline
- **Change:** The baseline is included with `--kernels`.
- **Tests:** See the PR.
- **Branch and size:** into `main`, +20 -13 lines
- **Code:** [pr-81.diff](pr-81.diff)

## [#82](https://github.com/merledu/rv-sparse/pull/82): bench: handle filtered sweeps in the speedup plots

- **Status:** Waiting for review (opened 2026-12-29)
- **Problem:** Plots crash on filtered benchmark results
- **Change:** Missing kernels are handled.
- **Tests:** See the PR.
- **Branch and size:** into `main`, +84 -28 lines
- **Code:** [pr-82.diff](pr-82.diff)

## [#83](https://github.com/merledu/rv-sparse/pull/83): bench: validate and run the matrix requested by ONLY_MTX

- **Status:** Waiting for review (opened 2026-12-29)
- **Problem:** `ONLY_MTX` checks a different matrix
- **Change:** The requested matrix is checked and used.
- **Tests:** See the PR.
- **Branch and size:** into `main`, +22 -13 lines
- **Code:** [pr-83.diff](pr-83.diff)

## [#86](https://github.com/merledu/rv-sparse/pull/86): bench: retain previous measurements when a rerun fails

- **Status:** Waiting for review (opened 2026-12-29)
- **Problem:** A repeated benchmark run loses earlier measurements
- **Change:** Earlier measurements are kept.
- **Tests:** See the PR.
- **Branch and size:** into `main`, +36 -45 lines
- **Code:** [pr-86.diff](pr-86.diff)
