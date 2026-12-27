# chaos-mesh/chaos-mesh

Organization: Chaos Mesh · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [chaos-mesh/chaos-mesh](https://github.com/chaos-mesh/chaos-mesh)

## [#5363](https://github.com/chaos-mesh/chaos-mesh/pull/5363): fix(gcpchaos): restore each disk with its own settings after disk-loss

- **Status:** In discussion (opened 2026-12-22)
- **Problem:** Disks can be restored with the settings of another disk
- **Change:** Each disk is decoded into its own variable and saved only once.
- **Tests:** New tests are part of the PR.
- **Branch and size:** into `master`, +175 -10 lines
- **Code:** [pr-5363.diff](pr-5363.diff)
