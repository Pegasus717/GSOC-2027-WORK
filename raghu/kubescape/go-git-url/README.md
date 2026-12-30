# kubescape/go-git-url

Organization: Kubescape · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [kubescape/go-git-url](https://github.com/kubescape/go-git-url)

## [#57](https://github.com/kubescape/go-git-url/pull/57): fix(github): escape the branch and path in API URLs

- **Status:** Changes requested (opened 2026-12-29)
- **Problem:** Branch and file names with special characters give wrong GitHub addresses
- **Change:** Names are escaped.
- **Tests:** See the PR.
- **Next step:** Keep already escaped input working, as the review asks
- **Branch and size:** into `master`, +101 -3 lines
- **Code:** [pr-57.diff](pr-57.diff)
