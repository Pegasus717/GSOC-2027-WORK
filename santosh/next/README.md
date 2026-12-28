# Santosh – next issues in OpenPrinting, SU2 and RV-Sparse

Checked 2026-12-29. "Free" means: no assignee, no comment claiming it and no open or closed PR found for it on that day. Check again right before opening a PR.

## Ready, tested, not opened

| Order | Repo | Problem | Files | When to open |
|---|---|---|---|---|
| 1 | OpenPrinting/libcupsfilters | RGB profiles lose most of their samples with 8 of the 15 allowed cube sizes | [text](libcupsfilters__rgb-cube-samples.md), [patch](libcupsfilters__rgb-cube-samples.patch) | After #613 or #614 is reviewed (two are open now) |
| 2 | su2code/SU2 | Van der Waals gas gives the wrong density at high pressure | [text](SU2__van-der-waals-pt.md), [patch](SU2__van-der-waals-pt.patch) | After #3180 is merged or closed |
| 3 | su2code/SU2 | 2D interface interpolation is mirrored past the end of a line | [text](SU2__isoparametric-line.md), [patch](SU2__isoparametric-line.patch) | After number 2 |

SU2 closes a second open PR from the same person automatically. All three were found by reading the code, nobody has reported them.

### Test results

- **All three:** the new tests fail on the current code and pass with the fix.
- **libcupsfilters, `make check`:** 52 pass, 30 skipped, 6 fail. The same 6 fail without the fix. Three stop at missing linker flags and one at missing Ghostscript files on this computer. I did not find the cause of the other two (`test-ghostscript-adobe-reader-ps`, `test-filter-close-fds`). The skipped tests need tools that are not installed here.
- **Van der Waals gas:** 900000 random states, 28.9 % with a wrong pressure before and none after.
- **SU2, full serial build with both fixes:** 148 of 160 unit tests pass when run one by one. The same 12 fail without the fixes: 9 mesh tests crash and 3 table or neural network tests stop. I did not look into the causes.
- **SU2 cases:** `edge_VW` and `single_stage_NN` give identical output files before and after. `single_stage_NN` does not reach the changed weights, so only the unit test covers that fix.
- **Not run:** MPI and automatic differentiation builds, and the rest of the SU2 regression cases.

## Ask first, then work on it

| Repo | Topic | Why ask first |
|---|---|---|
| merledu/rv-sparse | **Study: when does sparse multiplication beat dense?** Measure conversion cost, density, structure and repeated use, with a script anyone can run again. | Best fit for the LFX project, and no issue or PR covers it. The project wants an issue before anything larger than a bug fix. Real RISC-V hardware or an agreed simulator is needed for useful numbers. |
| merledu/rv-sparse | [#65](https://github.com/merledu/rv-sparse/issues/65): FP64 and INT8 drop zeros that FP32 keeps | Free, but the reporter may want to fix it, and the maintainers must choose which behavior is right. |
| su2code/SU2 | [#3166](https://github.com/su2code/SU2/issues/3166): `MARKER_SHROUD` is ignored with `RIGID_MOTION` | Free. A clear error message is a small change. Making the option work needs a wall velocity separate from the grid velocity, so ask which one they want. |
| OpenPrinting/cups-local | [#11](https://github.com/OpenPrinting/cups-local/issues/11): generic drivers are rejected | Free, but one day old. The reporter already found the cause and may send the fix. |
| OpenPrinting/libcupsfilters | `cfCMYKSetLtDk()` throws away the gamma or curve that was set before for the same ink | Seen in the code only. It copies the old table and never uses it. A fix changes the colors of existing drivers. |

## Not free or not worth it

- **SU2 #3165** (interface mapping is not renewed): draft PR [#3052](https://github.com/su2code/SU2/pull/3052) already contains the same fix.
- **SU2** #3175, #3096, #3094, #3054, #3007, #3006, #2416, #2313, #3076 and #2166: a PR or a person is already on each.
- **OpenPrinting** libcupsfilters #550 and #88, cups-filters #583: someone is working on them or has asked to.
- **rv-sparse** `.mtx` loader, fingerprint, matrix generator, output aliasing, Makefile, bitmap and reordering: covered by the 17 open PRs. Nothing has been merged there since August, so more small PRs will not help.
- **p4c**: [#6290](https://github.com/p4lang/p4c/pull/6290) by someone else covers the prepared fix. Do not submit it.
- **libppd RGB profile fix**: already open as [#179](https://github.com/OpenPrinting/libppd/pull/179). The prepared patch was removed.
- Two suspected dithering bugs in libcupsfilters: one has no effect in practice, the other needs a PPD with unusual values.

## Before opening

- Read the patch and be able to explain it.
- The texts say that AI was used. SU2 requires this, and in OpenPrinting it is common.
- Rebase and run the tests again if the project has moved.
