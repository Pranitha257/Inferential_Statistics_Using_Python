# Inferential Statistics in Action
### Food Delivery Analytics Using Python

**Author:** Gouru Sai Pranitha
**Project type:** Data Analytics / Data Science learning project

## Overview

How can a food delivery team estimate average delivery time without analysing every order? This project demonstrates how probability distributions, sampling, the Central Limit Theorem (CLT), and estimation turn sample data into an estimate with quantified uncertainty.

The dataset is **synthetic**: 10,000 delivery durations generated from an exponential distribution (scale = 30 minutes, NumPy seed = 42). It is not a dataset from a real food delivery company.

## Objectives

- Understand discrete and continuous probability distributions through six model plots.
- Explain inferential statistics and common sampling techniques.
- Draw 100 independent random observations with replacement.
- Demonstrate the CLT with 1,000 repetitions at each of four sample sizes.
- Calculate a point estimate, standard error and approximate 95% confidence interval.
- Communicate findings in a reviewed Medium article and LinkedIn post.

## Workflow

```mermaid
flowchart TD
    A[Generate synthetic population] --> B[Explore probability distributions]
    B --> C[Draw random sample]
    C --> D[Simulate sampling distributions]
    D --> E[Estimate population mean and confidence interval]
    E --> F[Interpret and communicate results]
```

## Technology stack

Python · NumPy · Pandas · Matplotlib · SciPy · Jupyter / Google Colab

## Repository structure

```text
inferential-statistics-using-python/
├── README.md
├── Inferential_Statistics_Project.ipynb
├── analysis.py
├── requirements.txt
├── .gitignore
├── data/
│   ├── food_delivery_population.csv
│   └── random_sample.csv
├── images/
│   ├── population.png
│   ├── distributions.png
│   ├── sample.png
│   ├── clt.png
│   └── confidence_interval.png
├── results/
│   ├── clt_summary.csv
│   └── estimation_summary.json
└── docs/
    ├── Inferential_Statistics_Project.docx
    └── Medium_Article_Draft.md
```

## Dataset dictionary

| File | Field | Description |
|---|---|---|
| food_delivery_population.csv | delivery_id | Unique synthetic delivery ID (1–10,000) |
| food_delivery_population.csv | delivery_time_minutes | Simulated duration in minutes |
| random_sample.csv | draw_number | Draw sequence (1–100); not a delivery ID |
| random_sample.csv | delivery_time_minutes | Randomly drawn duration; repeat values are allowed |

## Run the project

### Option 1: Google Colab (beginner-friendly)

1. Visit [Google Colab](https://colab.research.google.com/) and upload `Inferential_Statistics_Project.ipynb`.
2. Select **Run all** from the Runtime menu. The notebook uses standard scientific Python packages; install them if missing.
3. Inspect the plots and printed results. The notebook also recreates the CSV, PNG and JSON outputs in its working directory.
4. To reproduce the exact reference environment, install the versions listed in `requirements.txt` before restarting the runtime and running all cells.

### Option 2: Run locally

Download or clone this repository, open a terminal in its root, and use Python 3.13 (reference run: Python 3.13.5). Then run:

```bash
python -m pip install -r requirements.txt
python analysis.py
```

Or launch Jupyter and open the notebook:

```bash
python -m pip install jupyter
jupyter notebook
```

Restart the notebook kernel and run all cells in order to reproduce the seeded results. Running random sampling cells out of order changes the RNG state.

## Results

| Metric | Reference run |
|---|---:|
| Population size | 10,000 |
| Sample size | 100 |
| Population mean | 29.66 min |
| Sample mean (point estimate) | 34.05 min |
| Sample standard deviation | 31.43 min |
| Estimated standard error | 3.14 min |
| Margin of error | 6.24 min |
| Approximate 95% confidence interval | 27.81–40.28 min |

The interval contains the simulated population mean. The method estimates the population mean, not individual delivery times. The t-based interval is approximate for skewed data.

### Probability distributions

![Six discrete and continuous probability models](images/distributions.png)

### Population and random sample

![Right-skewed synthetic delivery times](images/population.png)

![Random sample of 100 draws](images/sample.png)

### Central Limit Theorem

![Sampling distributions for n=1, 5, 30 and 100](images/clt.png)

| Sample size | Empirical standard error (min) | Theoretical standard error (min) |
|---:|---:|---:|
| 1 | 28.60 | 29.77 |
| 5 | 13.85 | 13.32 |
| 30 | 5.36 | 5.44 |
| 100 | 3.04 | 2.98 |

As sample size increases, the sampling distribution becomes more concentrated and approximately normal. The four plot panels have separate axis scales; use the table to compare spread.

### Estimation

![Sample mean, approximate confidence interval and population benchmark](images/confidence_interval.png)

## Limitations

- The exponential distribution is chosen for demonstration, not fitted to real delivery data.
- Independent draws with replacement are assumed; real orders may exhibit dependence and sampling bias.
- A single confidence interval containing the population mean does not establish the procedure's coverage.
- Hypothesis testing is explained conceptually; no hypothesis test is performed.
- No production dashboard, deployment, or real business outcomes are claimed.

## Documentation and publication

- [Project brief (Word)](docs/Inferential_Statistics_Project.docx)
- [Medium article draft](docs/Medium_Article_Draft.md)
- Medium article URL: pending publication.
- LinkedIn post URL: pending publication.

Review the article and verify the notebook results before publishing. The review deadline for the learning assignment is 4 December 2026. The Word project brief includes the Innomatics Research Labs logo from the team-provided reference; confirm permission before publicly distributing that branded document. The logo is not needed for the code or analysis to run.

## References

- [OpenStax: Introductory Statistics](https://openstax.org/details/books/introductory-statistics-2e)
- [NumPy random Generator documentation](https://numpy.org/doc/stable/reference/random/generator.html)
- [SciPy statistical functions](https://docs.scipy.org/doc/scipy/reference/stats.html)

