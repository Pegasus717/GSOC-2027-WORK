# pysal/momepy

Organization: NumFOCUS (PySAL) · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [pysal/momepy](https://github.com/pysal/momepy)

## [#787](https://github.com/pysal/momepy/pull/787): BUG: ignore self-weights and isolates in mean_interbuilding_distance

- **Status:** Closed (opened 2026-12-28, closed 2026-12-28)
- **Problem:** `mean_interbuilding_distance` is wrong with self-weights or isolates
- **Change:** A building is counted once in its neighborhood, and its distance to itself is left out.
- **Tests:** Matches a plain loop over the building pairs. The full test suite passes.
- **Branch and size:** into `main`, +35 -3 lines
- **Code:** [pr-787.diff](pr-787.diff)
