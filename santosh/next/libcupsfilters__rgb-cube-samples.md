# rgb: Use all samples of RGB profiles with any cube size

`cfRGBNew()` rounds down when it computes the position of a sample in the color cube. The samples are 8-bit values, so if 255 cannot be divided evenly by the cube size minus 1, many of them end up one position too low. They overwrite other samples and leave entries of the cube empty.

This affects the cube sizes 5, 8, 9, 10, 12, 13, 14 and 15. With an 8x8x8 profile, 504 of the 512 entries are wrong. 2, 3, 4, 6, 7, 11 and 16 were fine.

The position is now rounded to the nearest one. `test-rgb-separation` checks all sizes from 2 to 16, which are the ones `ppdRGBLoad()` accepts. It fails for the 8 sizes above without the change.

Assisted-by: Claude Opus 5.6
