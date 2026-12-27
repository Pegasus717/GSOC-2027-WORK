# synfig/synfig

Organization: Synfig · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [synfig/synfig](https://github.com/synfig/synfig)

## [#3857](https://github.com/synfig/synfig/pull/3857): fix: skip row padding when importing BMP files

- **Status:** Waiting for review (opened 2026-12-26)
- **Problem:** BMP images are imported skewed
- **Change:** The padding at the end of each row is skipped.
- **Tests:** 14 generated images: 24-bit files with odd widths had about 80% wrong pixels, now none. All 16 unit tests pass. Images stored from top to bottom are not covered.
- **Branch and size:** into `master`, +5 -1 lines
- **Code:** [pr-3857.diff](pr-3857.diff)
