# Additional reproduction entry points

Run commands from `code/` after installing `requirements.txt`. The source additions are derived from the final global-prefix experiment scripts and the analysis/diagnostic sources. Packaging adaptations are: relative imports/manifest paths, NumPy 1.26-compatible trapezoidal integration, final 100-seed sine defaults, explicit rolling FixBN, and optional probability export. These adaptations do not constitute a rerun of the paper experiments.

## Calibration estimators (Table 9)

The required input is aggregate predictive probabilities and aligned integer test labels, not metric-only JSONL. The three runners below now accept `--prediction-export-dir`; omitting it preserves existing execution. Files are compressed NumPy arrays with `probs [N,C]`, `targets [N]`, and a CSV manifest. Relative paths are resolved against the manifest directory. Use one sequential writer per directory and separate directories for other datasets, architectures or protocols. Repeating a method/seed replaces that record.

```bash
mkdir -p results
for s in 0 1 2; do
  python scripts/cifar100_all_methods_iclr.py \
    --seed "$s" --methods map deepens \
    --ckpt-dir "checkpoints_c100_seed${s}" \
    --trl-fixbn-mode rolling --swag-fixbn-mode rolling \
    --results "results/calibration_core_${s}.jsonl" \
    --prediction-export-dir results/calibration_probabilities
  python scripts/cifar100_temperature_scaling_iclr.py \
    --seed "$s" --ckpt-dir "checkpoints_c100_seed${s}" \
    --results "results/calibration_ts_${s}.jsonl" \
    --prediction-export-dir results/calibration_probabilities
  python ablation_scripts/trl_refresh_single_ablation_cifar100.py \
    --seed "$s" --ckpt-dir "checkpoints_c100_seed${s}" \
    --modes fresh --fixbn-mode rolling \
    --results "results/calibration_fresh_${s}.jsonl" \
    --prediction-export-dir results/calibration_probabilities
done
python scripts/analyze_calibration_selective.py \
  --manifest results/calibration_probabilities/manifest.csv \
  --out-dir results/calibration_estimators
```

The fresh-refresh TRL runner requires the stored canonical spine as described in README section 13; run the main TRL reproduction first if it is absent. Table 9's TRL is this fresh-refresh diagnostic, not a substitution for the main transported-TRL benchmark. Preserve the exported method labels. The analyzer produces per-seed and aggregate metrics, reliability bins and risk/coverage CSV files, including equal-width/equal-mass ECE (10,15,20,30,50 bins), classwise ECE and KS error. Aggregate CSV `sd` is sample standard deviation across seeds. Optional posterior-sample tensors enable mutual-information/functional-variance scores, but the new exporters save only the aggregate probabilities required for Table 9; they do not recover those optional tensors. Trained checkpoints and stored probability tensors are not embedded in this archive.

## Exact-GGN diagnostic (Appendix C.2)

```bash
python diagnostics/trl_ggn_ab.py --arch resnet18 --seed 0 \
  --ckpt-dir checkpoints_c100_seed0 --fixbn-mode rolling \
  --experiments base sel_ggn --results results/ggn_selector_seed0.jsonl
```

This diagnostic uses the canonical ResNet-18 runner through a package-relative import. Only ResNet-18 is supported here. `base` is the Hessian/Hessian control; `sel_ggn` changes the support selector, while `var_ggn` and `full_ggn` are additional diagnostic arms. It is not the primary Fisher-style covariance implementation or a claim that GGN and the parameter Hessian are identical. The operator check compares GGN-vector products to an explicit softmax Hessian for a linear classifier. That check does not establish exact numerical replay of the reported CIFAR diagnostic. Keep `rolling` for the reported protocol; `reset` is an explicitly different diagnostic setting.

## Environment and release boundary

`laplace-torch==0.2.2.2` requires the older `curvlinops._base` API; `curvlinops-for-pytorch==2.0.1` is now pinned to prevent importing incompatible 3.x. The experiment environment pins remain in `requirements.txt`. Local validation is a CPU smoke/regression check, not a new GPU benchmark or a re-estimation of reported means.

Reported CIFAR TRL/SWAG tables use rolling FixBN. New runs default to independent reset/cumulative BN. The controlled seed-0 audit and the reported numbers remain documented in the manuscript and provenance files.

CIFAR-10H metric recomputation is now self-contained via the included frozen predictions and human probabilities: see `scripts/cifar10h/README.md`. Regenerating new predictions from training still requires external datasets/checkpoints/spines. Two displayed Table 16 standard deviations use verified four-decimal rounding; underlying results are unchanged.
