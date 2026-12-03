# Inferential Statistics in Action: From Sample Data to Real-World Insights Using Python

*Understanding probability distributions, sampling techniques, the Central Limit Theorem and estimation through a simulated food delivery case study.*

**By Akhilesh | Draft for personal and team review**

## Introduction

How can a food delivery company estimate its average delivery time without reviewing every order? When collecting information from every member of a population is impractical, statistical inference helps us use a sample to estimate population characteristics and understand uncertainty.

In this project, I explore five fundamental statistical topics through a Python simulation of 10,000 food delivery durations. The dataset is synthetic, not actual company data. It is generated using an exponential model with scale 30 minutes and NumPy random seed 42 so that the reference results are reproducible.

## 1. Different probability distributions

A probability distribution describes the possible values of a random variable and their probabilities. Discrete distributions use probability mass functions for countable outcomes, while continuous distributions use probability densities, with probabilities calculated as areas under the curve.

| Distribution | Formula or parameters | Example |
|---|---|---|
| Bernoulli | P(X=x) = pˣ(1−p)^(1−x), x=0 or 1 | Whether an order is on time |
| Binomial | P(X=x) = C(n,x)pˣ(1−p)^(n−x) | Number of on-time orders in independent trials |
| Poisson | P(X=x) = exp(−λ)λˣ/x! | Order arrivals in an interval at a constant rate |
| Normal | Mean μ, variance σ²; Z = (X−μ)/σ | Approximate sampling distribution of means |
| Uniform | f(x)=1/(b−a), a≤x≤b | Random time within a fixed interval |
| Exponential | f(x)=λ exp(−λx), x≥0 | Waiting time between events in a Poisson process |

A Bernoulli variable is either 0 or 1. If the on-time probability is 0.8, the late probability is 0.2. For ten independent orders with this same probability, the binomial probability of exactly eight on-time deliveries is C(10,8) × 0.8⁸ × 0.2² ≈ 0.3020. A Poisson distribution models counts under assumptions of independent arrivals and a constant rate.

The normal distribution is symmetric and bell-shaped; approximately 68%, 95%, and 99.7% of observations fall within one, two and three standard deviations of its mean. Uniform densities are constant within their bounds. Exponential densities are right-skewed, with mean 1/λ. The exponential model is used here only to simulate right-skewed durations; actual delivery durations may follow a different distribution.

Student's t-distribution is useful for inference about means when the population standard deviation is unknown. Chi-square and F distributions are important in other statistical tests, including tests of independence and ANOVA respectively.

![Six illustrative probability distributions](../images/distributions.png)

## 2. Inferential statistics

Descriptive statistics summarise observed data. Inferential statistics uses samples to estimate unknown population parameters or evaluate hypotheses under appropriate assumptions.

Our population consists of 10,000 simulated deliveries. Its mean is a population parameter, while the mean of a sample of 100 draws is a statistic. In this educational experiment, we know the full population mean and can compare it with our estimate.

Two major branches of inference are estimation and hypothesis testing. For example, H₀: μ = 30 versus H₁: μ > 30 would test whether the average delivery duration exceeds 30 minutes. A p-value quantifies how extreme the observed result would be under the null model. It is not the probability that the null hypothesis is true. Hypothesis testing is explained here but is not performed in the notebook.

![Simulated population](../images/population.png)

## 3. Sampling techniques

Probability sampling uses random selection with known, non-zero selection probabilities. Simple random sampling chooses observations randomly; systematic sampling uses a random start and then every kth record (k=N/n when this is an integer); stratified sampling randomly selects within each group; cluster sampling randomly selects groups such as delivery zones before studying their members.

Non-probability sampling includes convenience sampling (accessible observations), purposive sampling (selected for a specific purpose), quota sampling (non-random recruitment to fill group targets), and snowball sampling (participant referrals). These methods can be useful but may limit generalisation. Larger samples do not automatically remove selection bias.

We use 100 independent random draws with replacement from our finite population. A delivery record can appear more than once. The core Python code is:

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(42)
population = rng.exponential(scale=30, size=10000)
sample = rng.choice(population, size=100, replace=True)
```

![Random sample](../images/sample.png)

## 4. Central Limit Theorem (CLT)

For independent, identically distributed observations with finite variance, the sampling distribution of the sample mean approaches a normal distribution as sample size increases, even if individual observations are not normally distributed.

The sampling distribution has mean μ and standard error σ/√n. A sample size of 30 is a common guideline, not a guarantee of normality; strongly skewed populations may need larger samples.

To demonstrate the theorem, I generate 1,000 sample means at each of four sample sizes:

```python
for n in [1, 5, 30, 100]:
    means = rng.choice(population, size=(1000, n),
                       replace=True).mean(axis=1)
    print(n, means.std(ddof=1))
```

| Sample size | Empirical standard error (minutes) |
|---:|---:|
| 1 | 28.60 |
| 5 | 13.85 |
| 30 | 5.36 |
| 100 | 3.04 |

![Central Limit Theorem simulation](../images/clt.png)

The plots show that sample means become more concentrated and more nearly bell-shaped as sample size increases. The original delivery times remain right-skewed. The panels have different horizontal axis scales; the numerical standard errors quantify the reduction in spread.

## 5. Point and interval estimation

Point estimation gives a single estimate of a population parameter. The sample mean is x̄ = Σxᵢ/n. Interval estimation quantifies uncertainty around that estimate.

When the population standard deviation is unknown, a two-sided t-based confidence interval for the mean is x̄ ± t* × s/√n, where s is the sample standard deviation, t* is the critical value for n−1 degrees of freedom, and s/√n is the estimated standard error. The interval is exact for independent normally distributed observations and approximate for this skewed population.

```python
sample_mean = sample.mean()
s = sample.std(ddof=1)
se = s / np.sqrt(len(sample))
lower, upper = stats.t.interval(0.95, df=len(sample)-1,
                               loc=sample_mean, scale=se)
```

| Metric | Result |
|---|---:|
| Simulated population mean | 29.66 minutes |
| Sample mean | 34.05 minutes |
| Sample standard deviation | 31.43 minutes |
| Estimated standard error | 3.14 minutes |
| Margin of error | 6.24 minutes |
| Approximate 95% confidence interval | 27.81–40.28 minutes |

![Confidence interval and population benchmark](../images/confidence_interval.png)

The reference interval contains the simulated population mean. A 95% confidence procedure would capture the true mean in approximately 95% of repeated samples under suitable assumptions. The interval does not describe the delivery time of an individual order, and observing one successful interval does not establish its coverage rate.

## Real-world applications and limitations

These methods are useful for estimating customer spending, manufacturing defect rates, service performance, and for evaluating marketing or healthcare interventions with suitable study designs. For food delivery, reliable estimates might support further investigation of service delays and staffing needs. Real decisions require representative data, appropriate methods and checks for sampling bias and dependence. This simulation makes no claims about an actual company.

## Conclusion

Probability distributions describe uncertainty; sampling determines what data we observe; the Central Limit Theorem explains the behaviour of sample means; and estimation quantifies uncertainty about a population parameter. Together they form a foundation for data analytics and data science.

This project helped me connect statistical theory to practical Python implementation. The reproducible notebook, dataset and graphs are available in the accompanying GitHub project.

---

**Before publishing:** personally review the text, code, figures and assumptions. Upload the PNG files from the repository's `images/` folder to Medium (relative image links are for GitHub). Add your actual GitHub repository link. Publish on Medium and share the published URL on LinkedIn by the assignment process. Do not leave the draft review note in the published article.
