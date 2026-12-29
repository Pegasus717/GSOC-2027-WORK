# OpenPrinting/cups-browsed

Organization: OpenPrinting (Linux Foundation) · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [OpenPrinting/cups-browsed](https://github.com/OpenPrinting/cups-browsed)

## [#139](https://github.com/OpenPrinting/cups-browsed/pull/139): Only add the job presets of the cluster's own printers

- **Status:** Merged (opened 2026-12-29, merged 2026-12-29)
- **Problem:** Clusters get the job presets of other printers
- **Change:** Only available printers of the cluster are used, and presets are stored without gaps.
- **Tests:** The function was run on its own with made up printers. No real printers.
- **Branch and size:** into `master`, +7 -1 lines
- **Code:** [pr-139.diff](pr-139.diff)
