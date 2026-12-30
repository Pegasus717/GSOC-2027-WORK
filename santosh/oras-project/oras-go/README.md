# oras-project/oras-go

Organization: ORAS · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [oras-project/oras-go](https://github.com/oras-project/oras-go)

## [#1951](https://github.com/oras-project/oras-go/pull/1951): fix(file): detect replaced files in Fetch

- **Status:** Merged (opened 2026-12-22, merged 2026-12-22)
- **Problem:** `Fetch` returns wrong content when a file was replaced
- **Change:** The file size is compared with the descriptor.
- **Issue:** [oras-project/oras-go#1941](https://github.com/oras-project/oras-go/issues/1941)
- **Tests:** The new test fails before the fix. A replacement of the same size is not detected.
- **Branch and size:** into `main`, +82 -0 lines
- **Code:** [pr-1951.diff](pr-1951.diff)

## [#1952](https://github.com/oras-project/oras-go/pull/1952): fix(file): detect replaced files in Fetch

- **Status:** Merged (opened 2026-12-22, merged 2026-12-22)
- **Problem:** Backport of the `Fetch` fix to `v2`
- **Change:** Same change as the PR for `main`.
- **Issue:** [oras-project/oras-go#1943](https://github.com/oras-project/oras-go/issues/1943)
- **Tests:** The new test fails before the fix.
- **Branch and size:** into `v2`, +82 -0 lines
- **Code:** [pr-1952.diff](pr-1952.diff)

## [#1961](https://github.com/oras-project/oras-go/pull/1961): fix(file): re-check symlinks of earlier layers after unpacking

- **Status:** Merged (opened 2026-12-23, merged 2026-12-24)
- **Problem:** A later layer can make an earlier symlink point outside its directory
- **Change:** Symlinks of earlier layers are checked again after each layer.
- **Issue:** [oras-project/oras-go#1960](https://github.com/oras-project/oras-go/issues/1960)
- **Tests:** The new test fails before the fix. All `content/file` tests pass on Linux.
- **Branch and size:** into `main`, +295 -14 lines
- **Code:** [pr-1961.diff](pr-1961.diff)

## [#1962](https://github.com/oras-project/oras-go/pull/1962): fix(file): re-check symlinks of earlier layers after unpacking

- **Status:** Merged (opened 2026-12-23, merged 2026-12-24)
- **Problem:** Backport of the symlink check to `v2`
- **Change:** Same change as the PR for `main`.
- **Issue:** [oras-project/oras-go#1960](https://github.com/oras-project/oras-go/issues/1960)
- **Branch and size:** into `v2`, +295 -14 lines
- **Code:** [pr-1962.diff](pr-1962.diff)

## [#2048](https://github.com/oras-project/oras-go/pull/2048): fix(httputil): require Content-Range after a seek

- **Status:** Merged (opened 2026-12-30, merged 2026-12-30)
- **Problem:** A range response without Content-Range is accepted after a seek
- **Change:** The header is now required, as in `FetchAt`.
- **Issue:** [oras-project/oras-go#2045](https://github.com/oras-project/oras-go/issues/2045)
- **Tests:** The new cases fail before the fix. All packages pass after it.
- **Branch and size:** into `main`, +16 -12 lines
- **Code:** [pr-2048.diff](pr-2048.diff)
