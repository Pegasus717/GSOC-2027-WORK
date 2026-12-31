# apache/arrow

Organization: Apache Arrow · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [apache/arrow](https://github.com/apache/arrow)

## [#56480](https://github.com/apache/arrow/pull/56480): GH-56479: [C++][Python] Fix crash when converting a list view column without chunks to pandas

- **Status:** Closed (opened 2026-12-30, closed 2026-12-30)
- **Problem:** Converting a list view column without chunks to pandas aborts Python
- **Change:** The type is passed on instead of being read from the first chunk.
- **Issue:** [apache/arrow#56479](https://github.com/apache/arrow/issues/56479)
- **Tests:** The new test aborts before the fix. After it, `test_pandas.py` has 387 passed and 16 skipped, built without Parquet.
- **Branch and size:** into `main`, +20 -1 lines
- **Code:** [pr-56480.diff](pr-56480.diff)
