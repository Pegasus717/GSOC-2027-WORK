# knative/func

Organization: Knative · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [knative/func](https://github.com/knative/func)

## [#4350](https://github.com/knative/func/pull/4350): fix: keep builderImages from leaking between templates

- **Status:** Merged (opened 2026-12-23, merged 2026-12-25)
- **Problem:** `builderImages` of one template changes other templates
- **Change:** The map is copied before a manifest is decoded into it.
- **Issue:** [knative/func#4341](https://github.com/knative/func/issues/4341)
- **Tests:** The new test fails before the fix. Unit tests pass. Integration tests were not run.
- **Branch and size:** into `main`, +59 -0 lines
- **Code:** [pr-4350.diff](pr-4350.diff)

## [#4355](https://github.com/knative/func/pull/4355): fix: keep the builder image configured for another builder

- **Status:** Merged (opened 2026-12-24, merged 2026-12-25)
- **Problem:** Building with another builder overwrites the configured image
- **Change:** The default image is only saved when the user sets it.
- **Issue:** [knative/func#4340](https://github.com/knative/func/issues/4340)
- **Tests:** The new test fails before the fix for `build` and `deploy`. Integration tests were not run.
- **Branch and size:** into `main`, +72 -3 lines
- **Code:** [pr-4355.diff](pr-4355.diff)
