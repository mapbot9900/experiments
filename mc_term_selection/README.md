# Monte Carlo – Probability of 7/7 Correct

This experiment answers a concrete study-planning question:

> There are 50 possible terms that could appear on a test. On the test,
> 15 distinct terms are shown, and you must choose 7 of those to answer.
> If you want a high probability that all 7 answers are correct, how many
> of the 50 terms do you need to reliably know?

## Model

- Total possible terms: **50**.
- Each test shows **15** distinct random terms.
- You answer **7** of the shown terms.
- You "know" **K** of the 50 terms a priori (uniformly random subset).
- For each test:
  - If at least 7 of the 15 shown terms are in your known set, you answer
    those 7 and get **7/7 correct**.
  - If fewer than 7 known terms appear, you're forced to answer some
    unknown terms; those are treated as wrong, so you do **not** get 7/7.

We sweep K from 1 to 50 and estimate the probability of getting 7/7 correct
via Monte Carlo.

## Running the simulation

From the repo root on the Pi:

```bash
cd ~/code/experiments/mc_term_selection
../.venv/bin/python sim_term_selection.py
```

This will:

- Print the minimum K needed for each reliability threshold:
  - 90%, 95%, 99%.
- Regenerate `term_selection_probabilities.png`.

## Results (with 20,000 trials per K)

- **90%** probability of 7/7 correct → **K = 29** terms known.
- **95%** probability of 7/7 correct → **K = 31** terms known.
- **99%** probability of 7/7 correct → **K = 34** terms known.

So if you want to be roughly:

- 90% confident: aim to know ~29 of the 50.
- 95% confident: aim to know ~31.
- 99% confident: aim to know ~34.

## Visualization

`term_selection_probabilities.png` plots:

- X-axis: number of terms known (**K**).
- Y-axis: estimated probability that all 7 answers are correct.
- Blue curve: P(7/7) as a function of K.
- Horizontal lines at 90%, 95%, and 99%, with legend entries
  `90% (K=29)`, `95% (K=31)`, `99% (K=34)`.

This gives you an immediate visual sense of how much coverage you need for the
probability of a perfect 7/7 to climb into the range you care about.
