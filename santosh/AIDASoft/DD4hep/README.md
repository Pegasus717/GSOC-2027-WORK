# AIDASoft/DD4hep

Organization: CERN-HSF · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [AIDASoft/DD4hep](https://github.com/AIDASoft/DD4hep)

## [#1776](https://github.com/AIDASoft/DD4hep/pull/1776): DDSim: fix printStartTracking and replace_gRandom

- **Status:** Waiting for review (opened 2026-12-29)
- **Problem:** `printStartTracking` changes the wrong option in DDSim
- **Change:** The setter changes its own value, and `replace_gRandom` also reaches the main random generator.
- **Tests:** Python side only, with a small script. No full DD4hep build.
- **Branch and size:** into `master`, +2 -1 lines
- **Code:** [pr-1776.diff](pr-1776.diff)
