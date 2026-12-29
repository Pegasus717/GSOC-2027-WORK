# su2code/SU2

Organization: SU2 · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [su2code/SU2](https://github.com/su2code/SU2)

## [#3157](https://github.com/su2code/SU2/pull/3157): Make Akima interpolation independent of data scale

- **Status:** Merged (opened 2026-12-25, merged 2026-12-25)
- **Problem:** Akima interpolation depends on the units of the data
- **Change:** The cutoff is now relative to the data, and very short data is handled safely.
- **Tests:** The new unit test fails before the fix. All 152 checks pass after it. The full regression cases were not run locally.
- **Branch and size:** into `develop`, +49 -3 lines
- **Code:** [pr-3157.diff](pr-3157.diff)

## [#3180](https://github.com/su2code/SU2/pull/3180): Fix NaN in two-knot cubic splines with first-derivative boundaries

- **Status:** Merged (opened 2026-12-28, merged 2026-12-29)
- **Problem:** Splines with two points give NaN if a slope is set at the end
- **Change:** The width at each end is computed from its two points.
- **Tests:** The interpolation unit tests pass. The full solver tests were not run.
- **Branch and size:** into `develop`, +20 -6 lines
- **Code:** [pr-3180.diff](pr-3180.diff)

## [#3188](https://github.com/su2code/SU2/pull/3188): Fix the state from pressure and temperature of the van der Waals gas

- **Status:** Waiting for review (opened 2026-12-29)
- **Problem:** Van der Waals gas gives the wrong density at high pressure
- **Change:** All physical roots are accepted and the iteration restarts if it fails.
- **Tests:** New tests fail without the change and pass with it. No MPI or automatic differentiation build.
- **Next step:** SU2 allows one open PR per person, so the last prepared fix waits for this one.
- **Branch and size:** into `develop`, +60 -12 lines
- **Code:** [pr-3188.diff](pr-3188.diff)
