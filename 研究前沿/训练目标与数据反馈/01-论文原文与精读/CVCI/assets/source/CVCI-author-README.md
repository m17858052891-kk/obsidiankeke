# Cross-Validated Causal Inference (CVCI)
## Paper
[ArXiv link](http://arxiv.org/abs/2511.00727)

[Project website](https://sites.google.com/berkeley.edu/cross-validated-causal/)
##  Example use
Install missing packages if needed. The python packages used are listed in ``requirements.txt`` and can be installed with
```
pip install -r requirements.txt
```
In the terminal, run 
```
python example_use.py
```
Results will be printed to the terminal. Two figures of the cross-validation objective (no-covariate and linear settings) are saved as PDF files in a folder named by the date.

The experiments below are grouped into folders: ``comparison``, ``no_covariate``, ``linear`` and ``lalonde``. Run every command from the repository root, in the form ``python -m folder.script`` (without ``.py``), as shown in each section.

## Comparison with existing methods

Compare our method with existing ways of combining experimental and observational data: experimental data only, observational data only, pre-test, soft threshold, adaptive soft threshold (Armstrong, Kline and Sun), error-prone estimator (Yang and Ding), precision weighting, and pooled OLS. The designs include synthetic data with different sources of observational bias, and semi-synthetic data based on the IHDP and STAR datasets.

### Data Preparation
Only needed for the semi-synthetic designs. With R installed, run
```
Rscript comparison/prepare_data.R
```
This saves the following two files in the ``comparison/data`` folder (the R packages are installed first if they are missing):

- IHDP: ``ihdp_bartcs.csv``, the dataset ``ihdp`` of the R package ``bartcs`` (the data of Hill (2011), with a simulated outcome).

- STAR: ``star_aer.csv``, the dataset ``STAR`` of the R package ``AER``.

For users who are not familiar with R, one can run 
```
python -m comparison.prepare_data
```
instead to generate the two data files. It needs the python package ``pyreadr`` (listed in ``requirements.txt``) and downloads the source files of the two R packages from CRAN, so R is not needed.

### Code

``comparison/comparison_estimators.py``: Our method and the baselines, implemented in NumPy.

``comparison/comparison_designs.py``: Synthetic designs with different sources of observational bias.

``comparison/comparison_synthetic.py``: Experiments on the synthetic designs (no-covariate and linear settings).

``comparison/comparison_real_data.py``: Experiments on semi-synthetic data based on the IHDP and STAR datasets.

``comparison/prepare_data.R``: Script to prepare the IHDP and STAR data files.

``comparison/prepare_data.py``: Python alternative of ``prepare_data.R`` to prepare the data files.

``comparison/comparison_figures.py``: Figures from the saved results: run-by-run comparison with the experimental-only estimate, and MSE and bias ratios of our method to the baselines.

### Usage

Run 
```
python -m comparison.comparison_synthetic
```
and 
```
python -m comparison.comparison_real_data
```
then 
```
python -m comparison.comparison_figures
```
Results are saved as NPZ files (for data) and PDF files (for figures) in the ``comparison_results`` folder. Detailed usage see python scripts. The current scripts use 100 repetitions per setting (5000 in the paper) and may take about 10 minutes in total. Use ``--n_sims`` to change the number of repetitions and ``--workers`` for parallel computing. With 5000 repetitions, the scripts may take about 8 hours in total with 4 workers.

## No-covariate setting

### Code 

``no_covariate/mean_eps.py``: Experiments varying bias.

``no_covariate/mean_n_obs.py``: Experiments varying the number of observational data.

``no_covariate/mean_n_exp.py``: Experiments varying the number of experimental data.

### Usage

Run 
```
python -m no_covariate.mean_eps
```
or 
```
python -m no_covariate.mean_n_obs
```
or 
```
python -m no_covariate.mean_n_exp
```
Results are saved as JSON files (for data) and PDF files (for figures). Detailed usage see python scripts. The current scripts may take a few minutes each. 

## Linear setting

### Code 

``linear/linear_eps.py``: Experiments varying bias.

``linear/linear_n_obs.py``: Experiments varying the number of observational data.

### Usage
Choice 1: Directly run 
```
python -m linear.linear_eps
``` 
or 
```
python -m linear.linear_n_obs
``` 

Choice 2: Use a bash script and specify ``--cpus-per-task`` for parallel computing.

Results are saved as JSON files (for data) and PDF files (for figures). Detailed usage see python scripts.


## Experiments on the LaLonde dataset
### Data Preparation
**Step 1.** Download the ``.txt`` files of **NSW Data Files (Dehejia-Wahba Sample)** and **PSID and CPS Data Files** from [this link](http://users.nber.org/~rdehejia/nswdata2.html) and put them into the ``lalonde/data`` folder. 

To check, these would include 8 ``.txt`` files: 

- NSW controls (260 observations): ``nswre74_control.txt`` 

- NSW treated (185 observations): ``nswre74_treated.txt`` 

- PSID controls (2490 observations): ``psid_controls.txt``

- PSID-2 controls (253 observations): ``psid2_controls.txt`` 

- PSID-3 controls (128 observations): ``psid3_controls.txt``

- CPS controls (15,992 observations): ``cps_controls.txt`` 

- CPS-2 controls (2,369 observations): ``cps2_controls.txt``

- CPS-3 controls (429 observations): ``cps3_controls.txt``

**Step 2.** We use a data file ``lalonde.csv``, which is generated by the first code block of ``lalonde_baseline.Rmd`` from the downloaded ``.txt`` files. For users who are not familiar with R, one can go to the ``lalonde`` folder and run ``python read_lalonde_data.py`` to generate the data file instead. Then move ``lalonde.csv`` to the repository root, where the python scripts below read it. 


### Code and Usage

**Linear model baselines (excluding our method):**

``lalonde/lalonde_baseline.Rmd``: Estimation and bootstrap for linear model baselines. Full configurations. 

``lalonde/read_lalonde_data.R``: Script to read data, sourced in ``lalonde_baseline.Rmd``.

The R Markdown (Rmd) script can be run in [RStudio](https://rmarkdown.rstudio.com/lesson-2.html). It uses the R packages ``ggplot2``, ``corrplot`` and ``xtable``, which can be installed with ``install.packages(c("ggplot2", "corrplot", "xtable"))``. The full script (5000 bootstrap samples) may take about 80 minutes.

**Our method:**

``lalonde/lalonde_cv.py``: Run our method on the LaLonde dataset (linear setting). Full configurations.

``lalonde/lalonde_cv_bootstrap.py``: Bootstrap our method on the LaLonde dataset (linear setting). Full configurations.

``lalonde/lalonde_synthetic_linear.py``: Experiments on synthetic data based on LaLonde dataset (linear setting). Single configuration.

``lalonde/read_lalonde_data.py``: Python alternative of ``read_lalonde_data.R`` to generate ``lalonde.csv``. 

**For the intro figures:**

``lalonde/lalonde_intro_mean.py``: For the intro figure, run our method on the LaLonde dataset (no-covariate setting). Single configuration. 

``lalonde/lalonde_intro_linear.py``: For the intro figure, run our method on the LaLonde dataset (linear setting). Single configuration. 

To run the python scripts,

Choice 1: Directly run 
```
python -m lalonde.lalonde_cv
``` 
or 
```
python -m lalonde.lalonde_cv_bootstrap
```
or 
```
python -m lalonde.lalonde_synthetic_linear
``` 
or 
```
python -m lalonde.lalonde_intro_mean
```
or 
```
python -m lalonde.lalonde_intro_linear
```

Results are saved as JSON files (for data) and TXT files (for tables or texts).

Choice 2: For scripts with full configurations, use a bash script and specify ``--cpus-per-task`` for parallel computing. For single configuration, use arguments specified in the script.
