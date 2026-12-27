# openkruise/kruise

Organization: OpenKruise · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [openkruise/kruise](https://github.com/openkruise/kruise)

## [#2744](https://github.com/openkruise/kruise/pull/2744): fix(statefulset): reject volume expansion when the storage class does not set it

- **Status:** Waiting for review (opened 2026-12-22)
- **Problem:** Volume expansion is accepted when the storage class does not allow it
- **Change:** The webhook now uses the same check as the controller.
- **Tests:** New tests are part of the PR.
- **Branch and size:** into `master`, +44 -1 lines
- **Code:** [pr-2744.diff](pr-2744.diff)
