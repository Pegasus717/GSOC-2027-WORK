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

## [#613](https://github.com/OpenPrinting/libcupsfilters/pull/613): pdftoraster: Write all bands of a line at once in banded output

- **Status:** Merged (opened 2026-12-28, merged 2026-12-28)
- **Problem:** Banded raster output from `pdftoraster` is corrupt
- **Change:** All bands of a line are collected and written as one line.
- **Tests:** New banded RGB and CMYK cases fail without the fix. `make check`: 80 pass, 2 skipped, 6 fail with and without the change on the local machine.
- **Branch and size:** into `master`, +36 -16 lines
- **Code:** [pr-613.diff](pr-613.diff)

## [#614](https://github.com/OpenPrinting/libcupsfilters/pull/614): image-colorspace: Fix density in cfImageCMYKToWhite()

- **Status:** Merged (opened 2026-12-28, merged 2026-12-29)
- **Problem:** CMYK images get a gray background when a density below 1.0 is set
- **Change:** The density is applied to the ink instead of the luminance.
- **Tests:** New test fails without the fix. `make check`: 81 pass, 2 skipped, 6 fail with and without the change on the local machine.
- **Branch and size:** into `master`, +86 -4 lines
- **Code:** [pr-614.diff](pr-614.diff)

## [#621](https://github.com/OpenPrinting/libcupsfilters/pull/621): rgb: Use all samples of RGB profiles with any cube size

- **Status:** Merged (opened 2026-12-29, merged 2026-12-29)
- **Problem:** RGB profiles lose most of their samples with 8 of 15 cube sizes
- **Change:** The position of a sample in the cube is rounded to the nearest one.
- **Tests:** New test fails without the change and passes with it.
- **Branch and size:** into `master`, +79 -4 lines
- **Code:** [pr-621.diff](pr-621.diff)

## [#622](https://github.com/OpenPrinting/libcupsfilters/pull/622): raster: honor the printer’s IPP quality default when selecting color depth

- **Status:** Merged (opened 2026-12-29, merged 2026-12-29)
- **Problem:** The default print quality of the printer is ignored for the color depth
- **Change:** The quality default is also read as an enum.
- **Tests:** See the PR.
- **Branch and size:** into `master`, +59 -0 lines
- **Code:** [pr-622.diff](pr-622.diff)

## [#628](https://github.com/OpenPrinting/libcupsfilters/pull/628): raster: preserve grayscale when a PWG printer also supports 1-bit output

- **Status:** In discussion (opened 2026-12-29)
- **Problem:** PWG printers can lose grayscale output
- **Change:** Grayscale is kept when the printer supports it.
- **Tests:** See the PR.
- **Next step:** Fix the CodeQL finding, as the maintainer asked
- **Branch and size:** into `master`, +49 -28 lines
- **Code:** [pr-628.diff](pr-628.diff)
