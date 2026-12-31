import random

import matplotlib.pyplot as plt

from simulate import (
    confidence_interval,
    draw_sample,
    draw_volunteers,
    make_population,
    mean,
)

random.seed(42)
population = make_population(700)

surveys = (
    (draw_sample, 47, 1, "47 random answers"),
    (draw_volunteers, 300, 21, "300 volunteers"),
)

for draw, size, start, label in surveys:
    positions = list(range(start, start + 20))
    means = []
    margins = []
    for _ in positions:
        sample = draw(population, size)
        low, high = confidence_interval(sample)
        means.append(mean(sample))
        margins.append((high - low) / 2)

    plt.errorbar(positions, means, yerr=margins, fmt="o", capsize=3, label=label)

plt.axhline(mean(population), linestyle="--", color="gray", label="True mean")
plt.title("Precise but wrong: 300 volunteers vs 47 random answers")
plt.xlabel("Survey number")
plt.ylabel("Average score (0 to 5)")
plt.legend()
plt.savefig("intervals.png", dpi=150)
