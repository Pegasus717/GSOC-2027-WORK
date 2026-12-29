# OpenPrinting/libppd

Organization: OpenPrinting (Linux Foundation) · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [OpenPrinting/libppd](https://github.com/OpenPrinting/libppd)

## [#175](https://github.com/OpenPrinting/libppd/pull/175): rastertops: Do not invert W and CMY pages

- **Status:** Merged (opened 2026-12-28, merged 2026-12-28)
- **Problem:** `rastertops` prints W pages as negatives and CMY in wrong colors
- **Change:** W is no longer inverted, CMY now is, and 1-bit CMY data is converted.
- **Tests:** Output rendered with Ghostscript before and after. `make check`: 17 of 17 pass.
- **Branch and size:** into `master`, +50 -10 lines
- **Code:** [pr-175.diff](pr-175.diff)

## [#179](https://github.com/OpenPrinting/libppd/pull/179): Fix ppdRGBLoad when the selected profile is followed by other headers

- **Status:** Merged (opened 2026-12-28, merged 2026-12-28)
- **Problem:** RGB profiles are not found if other profiles follow in the PPD
- **Change:** The first sample is looked up from the start of the PPD.
- **Tests:** See the PR.
- **Branch and size:** into `master`, +11 -18 lines
- **Code:** [pr-179.diff](pr-179.diff)
