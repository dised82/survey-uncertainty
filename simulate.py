import math
import random

SCORES = list(range(6))
WEIGHTS = [0.02, 0.06, 0.13, 0.28, 0.32, 0.19]


def make_population(size: int) -> list[int]:
    """create the notes of all the employees"""

    return random.choices(SCORES, WEIGHTS, k=size)


def draw_sample(population: list[int], size: int) -> list[int]:
    """randomly pick employees without picking one twice"""

    return random.sample(population, k=size)


def mean(values: list[int]) -> float:

    return sum(values) / len(values)


def std(values: list[int]) -> float:
    """Sample standard deviation (divides by n - 1)."""
    vmean = mean(values)
    core = sum((i - vmean) ** 2 for i in values) / (len(values) - 1)

    return math.sqrt(core)


def confidence_interval(values: list[int]) -> tuple[float, float]:
    """95% confidence interval for the mean."""
    x = mean(values)
    s = std(values)
    n = len(values)
    val = 1.96 * s / math.sqrt(n)
    return (x - val, x + val)


if __name__ == "__main__":
    random.seed(42)
    population = make_population(700)
    mu = mean(population)
    hits = 0
    sample_means = []
    interval = (0, 0)

    for _ in range(1000):
        sample = draw_sample(population, 47)
        sample_means.append(mean(sample))
        interval = confidence_interval(sample)

        if interval[0] < mu < interval[1]:
            hits += 1

    print(f"mu  = {mu:.2f}")
    print(f"min = {min(sample_means):.2f}")
    print(f"max = {max(sample_means):.2f}")
    print(f"coverage = {hits / 1000:.1%}")
    print(f"example interval = [{interval[0]:.2f}, {interval[1]:.2f}]")
