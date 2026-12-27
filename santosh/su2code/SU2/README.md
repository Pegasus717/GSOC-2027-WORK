# su2code/SU2

Organization: SU2 · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [su2code/SU2](https://github.com/su2code/SU2)

## [#3157](https://github.com/su2code/SU2/pull/3157): Make Akima interpolation independent of data scale

- **Status:** Merged (opened 2026-12-25, merged 2026-12-25)
- **Problem:** Akima interpolation depends on the units of the data
- **Change:** The cutoff is now relative to the data, and very short data is handled safely.
- **Tests:** The new unit test fails before the fix. All 152 checks pass after it. The full regression cases were not run locally.
- **Branch and size:** into `develop`, +49 -3 lines
- **Code:** [pr-3157.diff](pr-3157.diff)
