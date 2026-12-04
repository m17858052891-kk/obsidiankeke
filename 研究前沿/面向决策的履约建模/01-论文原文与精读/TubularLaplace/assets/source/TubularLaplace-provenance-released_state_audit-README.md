# Read-only audit of released states and existing fine-tuning results

The sine CSVs audit the published 15-anchor prefixes in the same 100 reporting states used for the released predictive comparisons. MSE is recomputed on their original training data. This is not a new stable-corrector experiment. The stored paths do not satisfy a verified near-MAP loss guarantee; the reported finite-mixture predictive scores remain unchanged. Nominal predictor extent differs from realized path length.

The fine-tuning CSV contains paired differences from the final ten-seed records. It supports the bounded diversity/calibration interpretation and corrects the previously misidentified NLL/Brier counterexample from seed 6 to seed 0. It does not establish a material score gain over the endpoint-centered Gaussian. Runtime timers have differing scopes, so no new end-to-end cost ranking is inferred.
