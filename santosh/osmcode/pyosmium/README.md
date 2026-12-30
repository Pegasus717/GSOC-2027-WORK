# osmcode/pyosmium

Organization: OpenStreetMap · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [osmcode/pyosmium](https://github.com/osmcode/pyosmium)

## [#337](https://github.com/osmcode/pyosmium/pull/337): replication: treat all 4xx responses as permanent errors

- **Status:** Merged (opened 2026-12-28, merged 2026-12-30)
- **Problem:** Replication retries on permanent client errors
- **Change:** All 4xx responses are treated as permanent errors.
- **Tests:** 442 tests pass.
- **Branch and size:** into `master`, +5 -4 lines
- **Code:** [pr-337.diff](pr-337.diff)

## [#338](https://github.com/osmcode/pyosmium/pull/338): tools: report errors from finding the start point

- **Status:** Closed (opened 2026-12-28, closed 2026-12-30)
- **Problem:** Tools hide errors from finding the start point
- **Change:** The error is reported.
- **Tests:** 442 tests pass.
- **Branch and size:** into `master`, +46 -4 lines
- **Code:** [pr-338.diff](pr-338.diff)
