# kubescape/k8s-interface

Organization: Kubescape · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [kubescape/k8s-interface](https://github.com/kubescape/k8s-interface)

## [#203](https://github.com/kubescape/k8s-interface/pull/203): fix(names): don't panic on long image names in ImageInfoToSlug

- **Status:** Merged (opened 2026-12-23, merged 2026-12-23)
- **Problem:** `ImageInfoToSlug` panics on long image names
- **Change:** The length check now uses the cleaned name, which is the one that gets cut.
- **Tests:** New test for lengths around the limit. `go test ./...` passes.
- **Branch and size:** into `main`, +24 -1 lines
- **Code:** [pr-203.diff](pr-203.diff)

## [#206](https://github.com/kubescape/k8s-interface/pull/206): fix(workloadinterface): list Secrets and ConfigMaps of init containers and projected volumes

- **Status:** Changes requested (opened 2026-12-28)
- **Problem:** Secrets and ConfigMaps of init containers are not listed
- **Change:** Init containers are included.
- **Tests:** See the PR.
- **Next step:** Wait for a maintainer with access to the license check
- **Branch and size:** into `main`, +136 -8 lines
- **Code:** [pr-206.diff](pr-206.diff)
