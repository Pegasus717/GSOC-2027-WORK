# GSoC 2027 work

Open-source contributions by Raghu ([Pegasus717](https://github.com/Pegasus717)) and Santosh ([wildwolf07](https://github.com/wildwolf07)) before Google Summer of Code 2027. Each person works on their own issues and PRs.

## Status

<!-- status start -->
Last checked: 2026-12-27

| Person | Merged | In discussion | Waiting for review | Total |
|---|---|---|---|---|
| Raghu | 6 | 2 | 5 | 13 |
| Santosh | 6 | 0 | 21 | 27 |
<!-- status end -->

- **Raghu:** [all PRs and organizations](raghu/README.md)
- **Santosh:** [all PRs and organizations](santosh/README.md)
- **Changes over time:** [HISTORY.md](HISTORY.md)

What the statuses mean:

| Status | Meaning |
|---|---|
| Waiting for review | No person from the project has answered yet |
| In discussion | Someone commented, without approving or asking for changes |
| Changes requested | A reviewer asked for changes |
| Approved | A reviewer approved it, not merged yet |
| Merged / Closed | Finished |

## Folders

```
raghu/ or santosh/
  README.md                  status of every PR, organizations, next steps
  <organization>/<repository>/
    README.md                problem, change, tests and status of each PR
    pr-<number>.diff         the code of the PR
data/prs.json                notes about each PR
scripts/update.py            reads the live status and rebuilds the pages
```

## Updating

1. For a new PR, add an entry to `data/prs.json`.
2. Run `python scripts/update.py`. It needs the [GitHub CLI](https://cli.github.com), signed in.
3. Commit and push.

The script writes the status tables, repository pages and diffs, so edit `data/prs.json` instead of those.

## GSoC 2027 dates

| Date | What happens |
|---|---|
| Jan 18 – Feb 2 | Organizations apply |
| After Feb 2 | Google publishes the accepted organizations |
| Mar 15 – Mar 30, 18:00 UTC | Contributors apply |

No organization is confirmed for GSoC 2027 yet. Source: [GSoC 2027 flyer](https://developers.google.com/open-source/gsoc/resources/downloads/GSoC2027Flyer.pdf).
