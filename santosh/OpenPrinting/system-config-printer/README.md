# OpenPrinting/system-config-printer

Organization: OpenPrinting (Linux Foundation) · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [OpenPrinting/system-config-printer](https://github.com/OpenPrinting/system-config-printer)

## [#529](https://github.com/OpenPrinting/system-config-printer/pull/529): udev: Keep the SYSTEMD_WANTS of other rules

- **Status:** Waiting for review (opened 2026-12-26)
- **Problem:** The udev rule drops services requested by other rules
- **Change:** `SYSTEMD_WANTS` is extended with `+=` instead of replaced.
- **Issue:** [OpenPrinting/system-config-printer#528](https://github.com/OpenPrinting/system-config-printer/issues/528)
- **Tests:** Shown with `udevadm test`. Not tested with a real USB printer.
- **Branch and size:** into `master`, +1 -1 lines
- **Code:** [pr-529.diff](pr-529.diff)
