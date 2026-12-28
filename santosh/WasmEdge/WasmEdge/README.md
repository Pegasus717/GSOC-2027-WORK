# WasmEdge/WasmEdge

Organization: WasmEdge · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [WasmEdge/WasmEdge](https://github.com/WasmEdge/WasmEdge)

## [#5907](https://github.com/WasmEdge/WasmEdge/pull/5907): fix(driver): initialize WASI before instantiation

- **Status:** Merged (opened 2026-12-27, merged 2026-12-28)
- **Problem:** WASI is not ready when the start section of a module runs
- **Change:** WASI is set up before the module is instantiated.
- **Issue:** [WasmEdge/WasmEdge#5898](https://github.com/WasmEdge/WasmEdge/issues/5898)
- **Tests:** New checks for the command and reactor modes in `DriverToolTest.Run`.
- **Branch and size:** into `master`, +120 -29 lines
- **Code:** [pr-5907.diff](pr-5907.diff)
