"""Monte Carlo simulation for term-selection study prep.

Problem setup:
- Total possible terms: N_TOTAL = 50
- On the test you see N_SHOWN = 15 distinct random terms.
- You must answer N_ANSWER = 7 of those 15.
- You "know" K of the 50 terms a priori (chosen uniformly at random).

Behavior model:
- For a given test, you answer as many known terms as possible, up to N_ANSWER.
- If fewer than N_ANSWER known terms are shown, the remaining answers are guesses
  on unknown terms and will be wrong.
- You only get full credit in a trial if all N_ANSWER answers are from known
  terms (i.e., at least N_ANSWER know terms appear among the 15 shown).

We estimate, for each K, the probability that you get all 7 answers correct.
We then find the minimum K such that this probability >= target thresholds
(90%, 95%, 99%).
"""

import random
from dataclasses import dataclass
from typing import Dict, List

import matplotlib.pyplot as plt


N_TOTAL = 50
N_SHOWN = 15
N_ANSWER = 7


@dataclass
class SimulationResult:
    k_values: List[int]
    probs_all_correct: List[float]
    thresholds: Dict[float, int]


def run_trial(k: int) -> bool:
    """Run a single trial for a given K.

    Returns True if all N_ANSWER answers are correct.
    """

    # Choose which terms are known (K of 50)
    known_terms = set(random.sample(range(N_TOTAL), k))

    # Terms shown on the test
    shown_terms = random.sample(range(N_TOTAL), N_SHOWN)

    # Count how many of the shown terms are known
    n_known_shown = sum(1 for t in shown_terms if t in known_terms)

    # If at least N_ANSWER known terms appear, you can answer all 7 correctly.
    # Otherwise you are forced to guess on some unknowns and will miss.
    return n_known_shown >= N_ANSWER


def run_simulation(
    k_min: int = 1,
    k_max: int = N_TOTAL,
    trials_per_k: int = 20000,
    thresholds=(0.9, 0.95, 0.99),
) -> SimulationResult:
    k_values: List[int] = []
    probs: List[float] = []

    # Map threshold -> first K where probability >= threshold
    threshold_hits: Dict[float, int] = {thr: None for thr in thresholds}

    for k in range(k_min, k_max + 1):
        successes = 0
        for _ in range(trials_per_k):
            if run_trial(k):
                successes += 1
        p = successes / trials_per_k
        k_values.append(k)
        probs.append(p)

        for thr in thresholds:
            if threshold_hits[thr] is None and p >= thr:
                threshold_hits[thr] = k

    return SimulationResult(k_values, probs, threshold_hits)


def plot_results(result: SimulationResult, out_path: str) -> None:
    plt.figure(figsize=(8, 5))
    plt.plot(result.k_values, result.probs_all_correct, label="P(all 7 correct)")

    # Add horizontal threshold lines with K values encoded directly in the legend
    thr_labels = []
    for thr in (0.9, 0.95, 0.99):
        k_hit = result.thresholds.get(thr)
        if k_hit is not None:
            label = f"{int(thr*100)}% (K={k_hit})"
        else:
            label = f"{int(thr*100)}%"
        thr_labels.append((thr, label))

    colors = {0.9: "orange", 0.95: "green", 0.99: "red"}
    for thr, label in thr_labels:
        plt.axhline(thr, color=colors[thr], linestyle="--", label=label)

    plt.xlabel("Number of terms known (K)")
    plt.ylabel("Probability all 7 answers are correct")
    plt.title("Monte Carlo:\nProbability of 7/7 Correct")
    plt.ylim(0, 1.02)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def main() -> None:
    result = run_simulation(k_min=1, k_max=N_TOTAL, trials_per_k=20000)

    # Print threshold results
    print("Threshold K values (min K to hit threshold):")
    for thr in sorted(result.thresholds):
        print(f"  {thr*100:.0f}% => K = {result.thresholds[thr]}")

    plot_results(result, "term_selection_probabilities.png")
    print("Wrote plot to term_selection_probabilities.png")


if __name__ == "__main__":
    main()
