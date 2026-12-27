# AIDASoft/podio

Organization: CERN-HSF · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [AIDASoft/podio](https://github.com/AIDASoft/podio)

## [#1131](https://github.com/AIDASoft/podio/pull/1131): Look up upstream components and interfaces when generating datatypes

- **Status:** Waiting for review (opened 2026-12-27)
- **Problem:** The generator fails on components and interfaces from another data model
- **Change:** Definitions are also looked up in the upstream data model.
- **Tests:** Both cases fail before and work after. 59 Python tests pass. The full build and C++ tests were not run.
- **Branch and size:** into `master`, +42 -6 lines
- **Code:** [pr-1131.diff](pr-1131.diff)
