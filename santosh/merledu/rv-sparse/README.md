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
