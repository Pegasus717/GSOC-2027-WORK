# fortran-lang/fpm

Organization: Fortran-lang · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [fortran-lang/fpm](https://github.com/fortran-lang/fpm)

## [#1481](https://github.com/fortran-lang/fpm/pull/1481): fix: evaluate && and || in #if conditions during dependency scanning

- **Status:** Waiting for review (opened 2026-12-26)
- **Problem:** `#if` conditions with `&&` and `||` pick the wrong branch
- **Change:** Conditions are split on `||`, `&&` and `!`, and parentheses are followed.
- **Tests:** All four fpm test suites pass. 400 random conditions compared with gfortran: 158 wrong before, 0 after.
- **Branch and size:** into `main`, +165 -52 lines
- **Code:** [pr-1481.diff](pr-1481.diff)
