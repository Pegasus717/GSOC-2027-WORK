# SpikeInterface/spikeinterface

Organization: SpikeInterface · Contributor: Raghu ([Pegasus717](https://github.com/Pegasus717)) · Repository: [SpikeInterface/spikeinterface](https://github.com/SpikeInterface/spikeinterface)

## [#5114](https://github.com/SpikeInterface/spikeinterface/pull/5114): Fix LFP power spectrum in the IBL export mixing separate chunks

- **Status:** Waiting for review (opened 2026-12-30)
- **Problem:** The LFP power spectrum in the IBL export mixes separate chunks
- **Change:** The spectrum is computed per chunk and averaged.
- **Issue:** [SpikeInterface/spikeinterface#4891](https://github.com/SpikeInterface/spikeinterface/issues/4891)
- **Tests:** New test fails before and passes after; 5 of 5 pass in the file.
- **Next step:** Wait for review
- **Branch and size:** into `main`, +49 -8 lines
- **Code:** [pr-5114.diff](pr-5114.diff)
