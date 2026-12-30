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


if __name__ == "__main__":
    random.seed(42)
    population = make_population(700)
    mu = mean(population)

    sample_means = []
    for _ in range(1000):
        sample_means.append(mean(draw_sample(population, 47)))

    print(f"mu  = {mu:.2f}")
    print(f"min = {min(sample_means):.2f}")
    print(f"max = {max(sample_means):.2f}")
