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


def draw_volunteers(population: list[int], size: int) -> list[int]:
    """Employees decide to answer; unhappy ones answer twice as often."""
    volunteers = []
    for score in random.sample(population, k=len(population)):
        rand = random.random()
        probability = 0.8 if score <= 2 else 0.4

        if rand < probability:
            volunteers.append(score)
            if len(volunteers) == size:
                break

    return volunteers


def run_surveys(draw, population: list[int], size: int) -> tuple[float, float]:
    """Average of 1000 surveys, and their coverage."""
    mu = mean(population)
    hits = 0
    sample_means = []

    for _ in range(1000):
        sample = draw(population, size)
        sample_means.append(mean(sample))
        interval = confidence_interval(sample)

        if interval[0] < mu < interval[1]:
            hits += 1

    return mean(sample_means), hits / 1000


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
    print(f"mu = {mean(population):.2f}")

    for size in (47, 150, 300):
        for draw in (draw_sample, draw_volunteers):
            average, coverage = run_surveys(draw, population, size)
            print(
                f"{draw.__name__} {size}: mean = {average:.2f}, coverage = {coverage:.1%}"
            )
