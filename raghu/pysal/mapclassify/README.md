# pysal/mapclassify

Organization: NumFOCUS (PySAL) · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [pysal/mapclassify](https://github.com/pysal/mapclassify)

## [#340](https://github.com/pysal/mapclassify/pull/340): Set k to the number of classes in PrettyBreaks

- **Status:** In discussion (opened 2026-12-27)
- **Problem:** `PrettyBreaks` leaves a class out of its fit scores
- **Change:** `k` is now set to the real number of classes.
- **Tests:** The new test fails before the fix. All 64 tests in the two main test files pass after it.
- **Next step:** Answer the maintainer's question about how this was found
- **Branch and size:** into `main`, +11 -0 lines
- **Code:** [pr-340.diff](pr-340.diff)
