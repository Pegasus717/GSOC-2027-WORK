# merledu/ai4org

Organization: MERL · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [merledu/ai4org](https://github.com/merledu/ai4org)

## [#51](https://github.com/merledu/ai4org/pull/51): fix(frontend): read admin PIN from ADMIN_PIN env variable

- **Status:** Waiting for review (opened 2026-12-18)
- **Problem:** The admin PIN is fixed in the code
- **Change:** It is read from the `ADMIN_PIN` environment variable.
- **Tests:** Unit tests added.
- **Branch and size:** into `main`, +102 -5 lines
- **Code:** [pr-51.diff](pr-51.diff)

## [#52](https://github.com/merledu/ai4org/pull/52): fix(frontend): remove duplicated code from chat.js

- **Status:** Waiting for review (opened 2026-12-19)
- **Problem:** `chat.js` contains an old copy of itself
- **Change:** The 452 duplicated lines are removed.
- **Tests:** Checked with `node --check`.
- **Branch and size:** into `main`, +1 -452 lines
- **Code:** [pr-52.diff](pr-52.diff)

## [#53](https://github.com/merledu/ai4org/pull/53): fix(evaluation): avoid ZeroDivisionError with empty qa_pairs

- **Status:** Waiting for review (opened 2026-12-19)
- **Problem:** The evaluation fails with an empty question list
- **Change:** It returns zero rates instead of dividing by zero.
- **Issue:** [merledu/ai4org#35](https://github.com/merledu/ai4org/issues/35)
- **Tests:** The new unit test fails before the fix.
- **Branch and size:** into `main`, +34 -10 lines
- **Code:** [pr-53.diff](pr-53.diff)

## [#54](https://github.com/merledu/ai4org/pull/54): fix: show a clear error when the corpus is missing or empty

- **Status:** Waiting for review (opened 2026-12-22)
- **Problem:** An empty corpus gives an unclear error
- **Change:** Training and inference stop right away and say what is missing.
- **Issue:** [merledu/ai4org#34](https://github.com/merledu/ai4org/issues/34)
- **Tests:** 260 tests pass.
- **Branch and size:** into `main`, +48 -10 lines
- **Code:** [pr-54.diff](pr-54.diff)
