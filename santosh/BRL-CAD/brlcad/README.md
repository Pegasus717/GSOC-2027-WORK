# BRL-CAD/brlcad

Organization: BRL-CAD · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [BRL-CAD/brlcad](https://github.com/BRL-CAD/brlcad)

## [#300](https://github.com/BRL-CAD/brlcad/pull/300): off-g: reject out-of-range vertex indices

- **Status:** Merged (opened 2026-12-26, merged 2027-01-02)
- **Problem:** `off-g` reads and writes outside an array on bad vertex numbers
- **Change:** It stops with an error that names the face and the number.
- **Tests:** The new regression test fails before the fix and passes after it. A full BRL-CAD build was not run.
- **Branch and size:** into `main`, +68 -0 lines
- **Code:** [pr-300.diff](pr-300.diff)
