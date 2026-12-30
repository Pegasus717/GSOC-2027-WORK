# kokkos/kokkos-kernels

Organization: Kokkos · Contributor: Santosh ([wildwolf07](https://github.com/wildwolf07)) · Repository: [kokkos/kokkos-kernels](https://github.com/kokkos/kokkos-kernels)

## [#3480](https://github.com/kokkos/kokkos-kernels/pull/3480): Batched SVD: fix hang when singular values are close

- **Status:** Merged (opened 2026-12-27, merged 2026-12-29)
- **Problem:** `SerialSVD` hangs when singular values are very close
- **Change:** The gap between the eigenvalues is computed in a more exact way.
- **Issue:** [kokkos/kokkos-kernels#2650](https://github.com/kokkos/kokkos-kernels/issues/2650)
- **Tests:** SVD unit tests pass on Serial and CUDA. 48,000 small matrices: 9,767 did not converge before, all do now.
- **Branch and size:** into `develop`, +37 -21 lines
- **Code:** [pr-3480.diff](pr-3480.diff)
