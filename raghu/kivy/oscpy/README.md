# kivy/oscpy

Organization: Kivy · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [kivy/oscpy](https://github.com/kivy/oscpy)

## [#81](https://github.com/kivy/oscpy/pull/81): Fix sending of blobs

- **Status:** Waiting for review (opened 2026-12-29)
- **Problem:** Sending a blob fails with an error
- **Change:** The blob is written as its size and the padded data.
- **Issue:** [kivy/oscpy#68](https://github.com/kivy/oscpy/issues/68)
- **Tests:** New test fails without the change and passes with it.
- **Branch and size:** into `master`, +24 -10 lines
- **Code:** [pr-81.diff](pr-81.diff)
