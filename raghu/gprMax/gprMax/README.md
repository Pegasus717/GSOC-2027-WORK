# gprMax/gprMax

Organization: gprMax · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [gprMax/gprMax](https://github.com/gprMax/gprMax)

## [#1185](https://github.com/gprMax/gprMax/pull/1185): Convert .STL files when STLtoVoxel is given a folder

- **Status:** Waiting for review (opened 2026-12-25)
- **Problem:** The STL converter skips `.STL` files in a folder
- **Change:** The file extension is matched in upper and lower case.
- **Tests:** 3 new tests fail before the fix. After it, all 36 STL tests and 214 neighbouring tests pass. Solver tests were not run.
- **Next step:** Add the "Readiness for review" checklist to the description. Open no other gprMax PR until this one is closed (project rule)
- **Branch and size:** into `master`, +35 -1 lines
- **Code:** [pr-1185.diff](pr-1185.diff)
