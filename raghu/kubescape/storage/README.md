# kubescape/storage

Organization: Kubescape · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [kubescape/storage](https://github.com/kubescape/storage)

## [#606](https://github.com/kubescape/storage/pull/606): test(storage): check the JSON conversion of generated objects

- **Status:** Merged (opened 2026-12-24, merged 2026-12-26)
- **Problem:** A test searched source text instead of checking behaviour
- **Change:** Replaced with tests of the JSON conversion and its errors. Only tests change.
- **Tests:** Checked by adding a bug, which the new tests find.
- **Branch and size:** into `main`, +122 -9 lines
- **Code:** [pr-606.diff](pr-606.diff)
