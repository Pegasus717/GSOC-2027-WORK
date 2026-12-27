# GeomScale/Rvolesti

Organization: GeomScale · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [GeomScale/Rvolesti](https://github.com/GeomScale/Rvolesti)

## [#50](https://github.com/GeomScale/Rvolesti/pull/50): Reject negative n, walk_length and nburns

- **Status:** Waiting for review (opened 2026-12-27)
- **Problem:** Negative arguments make sampling and volume functions hang
- **Change:** The values are checked before they are stored as unsigned numbers.
- **Issue:** [GeomScale/Rvolesti#49](https://github.com/GeomScale/Rvolesti/issues/49)
- **Tests:** 6 bad inputs hung or ran out of memory before, all give a clear error now. All 8 test files pass.
- **Branch and size:** into `develop`, +35 -8 lines
- **Code:** [pr-50.diff](pr-50.diff)
