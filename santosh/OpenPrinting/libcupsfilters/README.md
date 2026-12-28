# OpenPrinting/libcupsfilters

Organization: OpenPrinting (Linux Foundation) · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [OpenPrinting/libcupsfilters](https://github.com/OpenPrinting/libcupsfilters)

## [#592](https://github.com/OpenPrinting/libcupsfilters/pull/592): texttotext: Do not lose text after unprintable characters

- **Status:** Merged (opened 2026-12-26, merged 2026-12-26)
- **Problem:** Text printing loses everything after unprintable characters
- **Change:** The end of the input is now tracked with its own flag.
- **Tests:** 300 random texts: 136 wrong before, 0 after.
- **Branch and size:** into `master`, +99 -10 lines
- **Code:** [pr-592.diff](pr-592.diff)

## [#608](https://github.com/OpenPrinting/libcupsfilters/pull/608): bitmap: Print full color at every position when dithering to 1 bit

- **Status:** Merged (opened 2026-12-28, merged 2026-12-28)
- **Problem:** Black dots on white areas in 1-bit color output
- **Change:** A full color value is now printed at every position of the dither matrix.
- **Tests:** A blank page had 20 black dots before, 0 after. The new test fails before the fix.
- **Branch and size:** into `master`, +101 -2 lines
- **Code:** [pr-608.diff](pr-608.diff)
