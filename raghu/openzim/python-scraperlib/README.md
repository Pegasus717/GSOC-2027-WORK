# openzim/python-scraperlib

Organization: Kiwix / openZIM · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [openzim/python-scraperlib](https://github.com/openzim/python-scraperlib)

## [#459](https://github.com/openzim/python-scraperlib/pull/459): Find title and language in HTML files that are not UTF-8

- **Status:** Waiting for review (opened 2026-12-25)
- **Problem:** Title and language are not found in HTML files that are not UTF-8
- **Change:** When UTF-8 decoding fails, the raw bytes go to BeautifulSoup, which detects the encoding.
- **Tests:** 4 new cases fail before the fix. After it, 1,239 tests pass and 35 are skipped. The download, image and video tests were not run.
- **Branch and size:** into `main`, +61 -6 lines
- **Code:** [pr-459.diff](pr-459.diff)
