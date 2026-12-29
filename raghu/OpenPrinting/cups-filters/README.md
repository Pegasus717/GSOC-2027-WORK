# OpenPrinting/cups-filters

Organization: OpenPrinting (Linux Foundation) · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [OpenPrinting/cups-filters](https://github.com/OpenPrinting/cups-filters)

## [#900](https://github.com/OpenPrinting/cups-filters/pull/900): rastertopclx: Accept 1-bit banded RGB again

- **Status:** Merged (opened 2026-12-28, merged 2026-12-28)
- **Problem:** RGB pages are rejected with the HP DesignJet PPDs
- **Change:** The row length and color order checks skip 1-bit banded RGB, which is sent as separate planes.
- **Tests:** New test fails without the fix. `make check`: 9 pass, 1 skipped. A color page came out right with the DesignJet 750c PPD, together with libcupsfilters#613.
- **Branch and size:** into `master`, +151 -25 lines
- **Code:** [pr-900.diff](pr-900.diff)

## [#901](https://github.com/OpenPrinting/cups-filters/pull/901): rastertopclx: Do not skip black rows in W and RGB

- **Status:** Approved (opened 2026-12-28)
- **Problem:** Fully black rows are not printed for 8-bit W and RGB data
- **Change:** 0xff is the blank value for W and RGB, because 0 is black there.
- **Tests:** New test fails without the fix. `make check`: 9 pass, 1 skipped.
- **Next step:** Add sRGB and AdobeRGB, and move the test into test-rastertopclx-dot-planes.c with an RGB case, as the review asks
- **Branch and size:** into `master`, +145 -0 lines
- **Code:** [pr-901.diff](pr-901.diff)
