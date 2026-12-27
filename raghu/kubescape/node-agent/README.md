# kubescape/node-agent

Organization: Kubescape · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [kubescape/node-agent](https://github.com/kubescape/node-agent)

## [#1398](https://github.com/kubescape/node-agent/pull/1398): fix(config): use POST when the HTTP exporter method is empty

- **Status:** Merged (opened 2026-12-24, merged 2026-12-26)
- **Problem:** An empty HTTP exporter method sends GET instead of POST
- **Change:** `LoadConfig` sets an empty method to POST.
- **Tests:** New tests fail before the fix and pass after it.
- **Branch and size:** into `main`, +57 -0 lines
- **Code:** [pr-1398.diff](pr-1398.diff)
