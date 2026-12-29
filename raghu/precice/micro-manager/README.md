# precice/micro-manager

Organization: preCICE · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [precice/micro-manager](https://github.com/precice/micro-manager)

## [#331](https://github.com/precice/micro-manager/pull/331): Fix growth factor of non-uniform decomposition for the axes after a minimum size

- **Status:** Approved (opened 2026-12-29)
- **Problem:** A minimum size on one axis changes the grid of the next axes
- **Change:** The growth factor starts from 2 for each axis.
- **Tests:** New test fails without the change and passes with it.
- **Next step:** Approved. Raghu answers how the bug was found
- **Branch and size:** into `develop`, +25 -3 lines
- **Code:** [pr-331.diff](pr-331.diff)
