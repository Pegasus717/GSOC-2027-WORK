# kubescape/go-git-url

Organization: Kubescape · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [kubescape/go-git-url](https://github.com/kubescape/go-git-url)

## [#57](https://github.com/kubescape/go-git-url/pull/57): fix(github): escape the branch and path in API URLs

- **Status:** Merged (opened 2026-12-29, merged 2026-12-30)
- **Problem:** Branch and file names with special characters give wrong GitHub addresses
- **Change:** Names are escaped.
- **Tests:** See the PR.
- **Branch and size:** into `master`, +101 -3 lines
- **Code:** [pr-57.diff](pr-57.diff)
