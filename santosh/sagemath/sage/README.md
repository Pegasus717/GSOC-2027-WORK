# sagemath/sage

Organization: SageMath · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [sagemath/sage](https://github.com/sagemath/sage)

## [#43451](https://github.com/sagemath/sage/pull/43451): Fix original_encode in PuncturedCode.encode

- **Status:** Waiting for review (opened 2026-12-27)
- **Problem:** `original_encode` of punctured codes always fails
- **Change:** The punctured positions are passed correctly.
- **Tests:** 2 doctests fail before the fix. All 114 in the file pass after it.
- **Branch and size:** into `develop`, +11 -1 lines
- **Code:** [pr-43451.diff](pr-43451.diff)
