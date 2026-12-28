# sciops-org/makim

Organization: Open Science Labs · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [sciops-org/makim](https://github.com/sciops-org/makim)

## [#250](https://github.com/sciops-org/makim/pull/250): fix: allow variables in the arguments of a hook

- **Status:** Waiting for review (opened 2026-12-28)
- **Problem:** Variables in the arguments of a hook are not filled in
- **Change:** Variables are allowed in the arguments of a hook.
- **Tests:** Tests from the PR fail without the change and pass with it.
- **Branch and size:** into `main`, +40 -1 lines
- **Code:** [pr-250.diff](pr-250.diff)

## [#251](https://github.com/sciops-org/makim/pull/251): fix: use the exit code for the result of remote tasks

- **Status:** Waiting for review (opened 2026-12-28)
- **Problem:** Failed remote tasks can be reported as successful
- **Change:** The exit code decides the result of remote tasks.
- **Tests:** Tests from the PR fail without the change and pass with it.
- **Branch and size:** into `main`, +66 -2 lines
- **Code:** [pr-251.diff](pr-251.diff)
