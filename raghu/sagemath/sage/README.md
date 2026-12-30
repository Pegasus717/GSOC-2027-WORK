# sagemath/sage

Organization: SageMath · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [sagemath/sage](https://github.com/sagemath/sage)

## [#43452](https://github.com/sagemath/sage/pull/43452): Make from_labelled_dyck_word accept the output of to_labelled_dyck_word

- **Status:** Merged (opened 2026-12-27, merged 2026-12-29)
- **Problem:** A labelled Dyck word cannot be turned back into a parking function
- **Change:** `from_labelled_dyck_word` now also accepts Python ints.
- **Tests:** The new doctest fails before the fix. All doctests in the file pass after it.
- **Branch and size:** into `develop`, +10 -1 lines
- **Code:** [pr-43452.diff](pr-43452.diff)
