# OSGeo/shapelib

Organization: OSGeo · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [OSGeo/shapelib](https://github.com/OSGeo/shapelib)

## [#204](https://github.com/OSGeo/shapelib/pull/204): DBFOpen: use the LDID if the .cpg file is empty

- **Status:** Closed (opened 2026-12-28, closed 2026-12-28)
- **Problem:** An empty .cpg file hides the code page from the DBF header
- **Change:** `DBFOpen` uses the LDID if the .cpg file is empty.
- **Tests:** ctest: 10 of 10 pass.
- **Branch and size:** into `master`, +23 -1 lines
- **Code:** [pr-204.diff](pr-204.diff)

## [#205](https://github.com/OSGeo/shapelib/pull/205): DBFCloneEmpty: open the clone with the hooks of the source

- **Status:** Merged (opened 2026-12-28, merged 2026-12-28)
- **Problem:** `DBFCloneEmpty` ignores the I/O hooks of the source
- **Change:** The clone is opened with the hooks of the source.
- **Tests:** ctest: 10 of 10 pass.
- **Branch and size:** into `master`, +1 -1 lines
- **Code:** [pr-205.diff](pr-205.diff)
