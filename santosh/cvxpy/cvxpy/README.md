# cvxpy/cvxpy

Organization: NumFOCUS (CVXPY) · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [cvxpy/cvxpy](https://github.com/cvxpy/cvxpy)

## [#3849](https://github.com/cvxpy/cvxpy/pull/3849): Fix tv of row and column matrices

- **Status:** Waiting for review (opened 2026-12-27)
- **Problem:** Total variation of a row or column matrix is always 0
- **Change:** Rows and columns now give the same value as a vector.
- **Tests:** The new test fails before the fix. `test_atoms.py` and `test_examples.py` pass. Benchmarks were not run.
- **Next step:** Sign the contributor licence agreement (link in the PR)
- **Branch and size:** into `master`, +27 -5 lines
- **Code:** [pr-3849.diff](pr-3849.diff)
