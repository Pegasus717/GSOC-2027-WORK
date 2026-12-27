# open-policy-agent/java-opa-sdk

Organization: Open Policy Agent · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [open-policy-agent/java-opa-sdk](https://github.com/open-policy-agent/java-opa-sdk)

## [#387](https://github.com/open-policy-agent/java-opa-sdk/pull/387): fix(evaluator): reject to_number strings with an exponent OPA rejects

- **Status:** Waiting for review (opened 2026-12-24)
- **Problem:** `to_number` accepts exponents that OPA rejects
- **Change:** Too large exponents now give the same error as OPA.
- **Issue:** [open-policy-agent/java-opa-sdk#382](https://github.com/open-policy-agent/java-opa-sdk/issues/382)
- **Tests:** Expected values come from `opa eval`. JSON input is not covered.
- **Branch and size:** into `main`, +93 -1 lines
- **Code:** [pr-387.diff](pr-387.diff)
