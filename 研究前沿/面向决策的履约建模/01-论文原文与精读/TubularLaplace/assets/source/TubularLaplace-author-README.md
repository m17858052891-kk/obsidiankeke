# TRL supplementary material

This archive accompanies the arXiv preprint.

Contents:

- `artifacts/cifar10h/`: anonymous frozen predictions, human probability array with third-party license, and reference metrics for Table 16.
- `code/`: anonymized experiment, ablation, diagnostic, fine-tuning, toy, aggregation, and selected test code. **Start with `code/README.md`**, which maps manuscript tables to scripts and provides environment, data requirements, complete example commands, and a file-by-file executable index.
- `provenance/`: compact anonymous provenance summaries supporting selected reported results.
- `SHA256SUMS_SUPPLEMENTARY`: checksum manifest for the archive contents.

The package intentionally excludes version-control history, commit metadata, development patches/changelogs, trained checkpoints, large raw result directories (except the compact CIFAR-10H evaluation artifacts), personal paths, repository-user identifiers, and platform metadata. The executable sources were exported from the submission-time code snapshot and repackaged without Git history.

The code tree includes canonical experiment scripts and the final sine, calibration-analysis and GGN diagnostic entry points. See `code/REPRODUCTION_ADDITIONS.md` for the reproduction paths and validation limits. A duplicate-code snapshot and a repository-layout release checker are intentionally excluded because they are not experiment entry points and are not needed to reproduce manuscript results. The detailed scope and the few external-artifact requirements are documented in `code/README.md`.

The preprint LaTeX sources and figures are distributed in the arXiv source package.

## Compact provenance closure

The `provenance/` directory includes the frozen 3-clean/285-corruption MAP+TS result file used by Tables 10--11, exact compact seed-0 FixBN and reconstruction/replay rows, and `CHECKPOINT_SHA256SUMS` for the five checkpoint-matched CIFAR-100 MAP models. Large checkpoints and datasets remain external and are not redistributed.

## Revised predictive and geometric diagnostics

This revision updates sine Tables 4 and 6 to direct finite-mixture NLL, Gaussian-mixture CRPS and quantile coverage; Table 5 and the classification block of Table 6 use the new 100-seed extension with development-only scale selection. Tables 35–39 and Appendix P give scale, full projected precision, rotation, auxiliary centering and tangent diagnostics. Original benchmark results outside Tables 4–6 are unchanged. Start with `code/additional_diagnostics/README.md`; compact numeric records are in `provenance/additional_diagnostics/`. Original illustrations are retained and explicitly labeled as original untuned/moment-based displays.

Additional sine single-center controls extend Table 35 and Appendix D.4/P.1. Their executed code is in `code/additional_diagnostics/sine_anchor_controls/`; compact frozen results are in the corresponding provenance directory. The extension selects each control’s global index and own beta using development seeds only and remains post hoc.

Additional sine linearization controls freeze the fitted prior and tune only covariance tempering. Sources and raw predictive variance arrays are provided under the sine_linearization code/provenance directories; Appendix P.5 and Tables 40--41 report the controls.

## Per-checkpoint orientation transparency and released-state audit

Appendix P.6 and Table 42 add exact K/RB NLL, ECE15, validation-selected scales and paired differences for all five checkpoints. Compact records are in `provenance/subspace_orientation/` at the package root. `provenance/released_state_audit/` supports the corrected sine loss/length scope and fine-tuning counterexample. Prior numerical table bodies are preserved.
