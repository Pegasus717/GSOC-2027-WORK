# kubescape/operator

Organization: Kubescape · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [kubescape/operator](https://github.com/kubescape/operator)

## [#706](https://github.com/kubescape/operator/pull/706): test(mainhandler): find indirect copies of the CronJob setup

- **Status:** Merged (opened 2026-12-24, merged 2026-12-26)
- **Problem:** A test misses indirect copies of the CronJob setup
- **Change:** The test now finds all three forms of a copy. Only tests change.
- **Issue:** [kubescape/operator#704](https://github.com/kubescape/operator/issues/704)
- **Tests:** A second new test adds a copy and checks that it is found.
- **Branch and size:** into `main`, +114 -13 lines
- **Code:** [pr-706.diff](pr-706.diff)
