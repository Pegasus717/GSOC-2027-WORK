# cvxpy/cvxpy

Organization: NumFOCUS (CVXPY) · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [cvxpy/cvxpy](https://github.com/cvxpy/cvxpy)

## [#3849](https://github.com/cvxpy/cvxpy/pull/3849): Fix tv of row and column matrices

- **Status:** Approved (opened 2026-12-27)
- **Problem:** Total variation of a row or column matrix is always 0
- **Change:** Rows and columns now give the same value as a vector, matrices of different shapes raise an error, and the gradient is right for complex values.
- **Tests:** The new tests fail before the fix. The tests for atoms, complex numbers, gradients and examples pass after it. Benchmarks were not run.
- **Next step:** Wait for a CVXPY maintainer. The approval is from a reviewer outside the project team
- **Branch and size:** into `master`, +81 -6 lines
- **Code:** [pr-3849.diff](pr-3849.diff)
