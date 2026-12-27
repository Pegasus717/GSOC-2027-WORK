# open-telemetry/opentelemetry-kotlin

Organization: OpenTelemetry · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [open-telemetry/opentelemetry-kotlin](https://github.com/open-telemetry/opentelemetry-kotlin)

## [#2057](https://github.com/open-telemetry/opentelemetry-kotlin/pull/2057): fix(exporters-core): report telemetry lost by the batch processor

- **Status:** Waiting for review (opened 2026-12-21)
- **Problem:** Telemetry lost by the batch processor is not reported
- **Change:** Dropped items and failed exports are reported to the error handler.
- **Issue:** [open-telemetry/opentelemetry-kotlin#1966](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1966)
- **Tests:** New tests are part of the PR.
- **Branch and size:** into `main`, +263 -14 lines
- **Code:** [pr-2057.diff](pr-2057.diff)
