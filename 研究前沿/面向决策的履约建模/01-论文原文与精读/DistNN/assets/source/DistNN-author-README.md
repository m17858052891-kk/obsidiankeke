# Distributional Matrix Completion via Nearest Neighbors in the Wasserstein Space

Authors: Jacob Feitelberg, Kyuseong Choi, Anish Agarwal, and Raaz Dwivedi

Distributional Nearest Neighbors is a framework for solving the distributional matrix completion problem. This is similar to scalar matrix completion, but each entry is a distribution of real numbers instead of a single scalar. We use the Wasserstein metric (in particular, the 2-Wasserstein metric) to determine how close distributions are to each other. We choose to use the Wasserstein metric because it retains geometric information when finding an average in the Wasserstein space. For instance, an average of multiple Gaussian distributions is again Gaussian.

## Installation

Install the package using pip:

```bash
pip install -e .
```

Or install in development mode with optional dependencies:

```bash
pip install -e ".[dev]"
```

This will install the `nn_dist_completion` package along with all required dependencies (numpy, scipy, matplotlib, seaborn, pandas, pyarrow, scikit-learn, hyperopt, tqdm).

For more detailed usage instructions, see the [package README](nn_dist_completion/README.md).

## Reproducing the figures in the paper

Both entry points render text with LaTeX, so a working `latex`/`dvipng`
installation is required.

**Simulations (Section 5 and Appendices G, H).** No external data needed:

```bash
python generate_notebook_plots.py --preset notebook --use-tex --output-dir figures
```

This produces `sim_all_metrics.pdf`, `error_rows.pdf`,
`error-samples-normal-N_2.pdf`, `error-samples_x_neighbors-normal-N_2.pdf`,
`barycenter-rate.pdf`, `estimator-comparison-regimes.pdf`, the two
`denoising-*-diff-var-cdf-more-random.pdf` panels, and the two
`*-confidence-region.pdf` panels.

**ICU application (Section 6 and Appendix I).** Requires the HiRID merged
stage, which is available from PhysioNet to credentialed users
(https://physionet.org/content/hirid/). Point `--data` at the directory holding
`merged_stage/parquet/part-*.parquet`:

```bash
python run_hirid_experiments.py --data /path/to/hirid_extracted --out figures
```

This builds the 2,000-patient distributional matrix for heart rate and mean
arterial pressure, runs the missingness sweep over all seven methods on shared
evaluation cells, writes `hirid-missingness.pdf`, `hirid-collapse-cdf.pdf`, and
`hirid-collapse-bars.pdf`, and prints the paired Dist-NN-versus-Gaussian-process
comparison reported in Appendix I. It takes several hours on one machine, and
caches the sweep to `--cache` so the figures can be redrawn without refitting.
