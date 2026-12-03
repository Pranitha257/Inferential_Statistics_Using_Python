"""Reproduce the food delivery inferential statistics project. Run from repository root."""
import matplotlib
matplotlib.use("Agg")

from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

for folder in ['data', 'images', 'results']:
    Path(folder).mkdir(exist_ok=True)

rng = np.random.default_rng(42)
population = rng.exponential(scale=30, size=10000)
df = pd.DataFrame({'delivery_id': np.arange(1, 10001),
                   'delivery_time_minutes': population})
assert len(df) == 10000 and df.delivery_id.is_unique
assert np.isfinite(population).all() and (population >= 0).all()
df.to_csv('data/food_delivery_population.csv', index=False)
print(df.head().to_string(index=False))
print('Population mean:', round(population.mean(), 2))
plt.figure(figsize=(8, 4.5))
plt.hist(population, bins=40, edgecolor='white')
plt.title('Simulated delivery times')
plt.xlabel('Delivery time (minutes)'); plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('images/population.png', dpi=200, bbox_inches='tight')
plt.show()

x = np.arange(0, 11); z = np.linspace(-4, 4, 200)
w = np.linspace(0, 10, 200)
fig, ax = plt.subplots(2, 3, figsize=(12, 7))
a = ax.ravel()
a[0].bar([0, 1], stats.bernoulli.pmf([0, 1], 0.8))
a[0].set_xticks([0, 1])
a[1].bar(x, stats.binom.pmf(x, 10, 0.5))
a[2].bar(x, stats.poisson.pmf(x, 4))
a[3].plot(z, stats.norm.pdf(z))
a[4].plot(z, stats.uniform.pdf(z, loc=-2, scale=4))
a[5].plot(w, stats.expon.pdf(w, scale=2))
for i, name in enumerate(['Bernoulli', 'Binomial', 'Poisson',
                          'Normal', 'Uniform', 'Exponential']):
    a[i].set_title(name)
    a[i].set_xlabel('x')
    a[i].set_ylabel('Probability' if i < 3 else 'Density')
fig.tight_layout()
fig.savefig('images/distributions.png', dpi=200)
plt.show()

sample = rng.choice(population, size=100, replace=True)
assert len(sample) == 100
pd.DataFrame({'draw_number': np.arange(1, 101),
              'delivery_time_minutes': sample}).to_csv(
                  'data/random_sample.csv', index=False)
print('Sample size:', len(sample))
print('Sample mean:', round(sample.mean(), 2))
print('Sample SD:', round(sample.std(ddof=1), 2))
plt.figure(figsize=(8, 4.5))
plt.hist(sample, bins=15, edgecolor='white')
plt.xlabel('Delivery time (minutes)'); plt.ylabel('Frequency')
plt.title('Random sample of 100 draws')
plt.tight_layout()
plt.savefig('images/sample.png', dpi=200, bbox_inches='tight')
plt.show()

fig, axes = plt.subplots(2, 2, figsize=(10, 6))
clt_rows = []
for n, ax in zip([1, 5, 30, 100], axes.ravel()):
    means = rng.choice(population, size=(1000, n),
                       replace=True).mean(axis=1)
    clt_rows.append({'sample_size': n, 'repetitions': len(means),
                     'mean_of_means': means.mean(),
                     'empirical_se': means.std(ddof=1),
                     'theoretical_se': population.std(ddof=0) / np.sqrt(n)})
    ax.hist(means, bins=30, edgecolor='white')
    ax.axvline(population.mean(), linestyle='--', color='black')
    ax.set_title(f'n = {n}; SD = {means.std(ddof=1):.2f}')
    ax.set_xlabel('Sample mean (minutes)')
    ax.set_ylabel('Frequency')
fig.tight_layout()
fig.savefig('images/clt.png', dpi=200)
plt.show()
clt_summary = pd.DataFrame(clt_rows)
clt_summary.to_csv('results/clt_summary.csv', index=False)
print(clt_summary.round(3).to_string(index=False))

sample_mean = sample.mean()
s = sample.std(ddof=1)
se = s / np.sqrt(len(sample))
lower, upper = stats.t.interval(0.95, df=len(sample)-1,
                               loc=sample_mean, scale=se)
margin = (upper - lower) / 2
contains = bool(lower <= population.mean() <= upper)
print(f'Point estimate: {sample_mean:.2f}')
print(f'Standard error: {se:.2f}')
print(f'Margin of error: {margin:.2f}')
print(f'95% CI: ({lower:.2f}, {upper:.2f})')
print('Contains population mean:', contains)
results = {'population_size': len(population), 'sample_size': len(sample),
           'population_mean': float(population.mean()),
           'sample_mean': float(sample_mean), 'sample_sd': float(s),
           'standard_error': float(se), 'margin_of_error': float(margin),
           'confidence_level': 0.95, 'ci_lower': float(lower),
           'ci_upper': float(upper), 'contains_population_mean': contains}
Path('results/estimation_summary.json').write_text(json.dumps(results, indent=2))
assert np.isclose(sample_mean, 34.04504569041906)
assert np.isclose(lower, 27.80895823953015)
assert np.isclose(upper, 40.28113314130797)
fig, ax = plt.subplots(figsize=(8, 2.8))
ax.errorbar(sample_mean, 0, xerr=margin, fmt='o', capsize=7,
            label='Sample mean and 95% CI')
ax.axvline(population.mean(), linestyle='--', color='black', label='Population mean')
ax.set_yticks([])
ax.set_xlabel('Delivery time (minutes)')
ax.set_title('Estimated population mean: 95% confidence interval')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.30), ncol=2)
fig.savefig('images/confidence_interval.png', dpi=200, bbox_inches='tight')
plt.show()
