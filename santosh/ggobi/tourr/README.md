# ggobi/tourr

Organization: R Project · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [ggobi/tourr](https://github.com/ggobi/tourr)

## [#144](https://github.com/ggobi/tourr/pull/144): Fix the variance used in the second loess2d term

- **Status:** Waiting for review (opened 2026-12-27)
- **Problem:** The `loess2d` index divides by the wrong variance
- **Change:** The second fit now uses the variance of `x`.
- **Tests:** The new tests fail before the fix. All 4 test files pass after it.
- **Branch and size:** into `master`, +19 -1 lines
- **Code:** [pr-144.diff](pr-144.diff)
