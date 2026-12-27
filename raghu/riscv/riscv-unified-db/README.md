# riscv/riscv-unified-db

Organization: RISC-V · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [riscv/riscv-unified-db](https://github.com/riscv/riscv-unified-db)

## [#3028](https://github.com/riscv/riscv-unified-db/pull/3028): fix(csr): check mstateen0/hstateen0 SE0 and ENVCFG on CSR access

- **Status:** In discussion (opened 2026-12-18)
- **Problem:** Access checks for two `mstateen0`/`hstateen0` bits are missing
- **Change:** Two helpers check the bits when the affected registers are read or written.
- **Branch and size:** into `main`, +70 -0 lines
- **Code:** [pr-3028.diff](pr-3028.diff)
