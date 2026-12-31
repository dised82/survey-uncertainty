import random

import matplotlib.pyplot as plt

from simulate import draw_sample, draw_volunteers, make_population, run_surveys

SIZES = [47, 100, 150, 200, 250, 300]

random.seed(42)
population = make_population(700)

for draw, label in ((draw_sample, "Random sample"), (draw_volunteers, "Volunteers")):
    coverages = []
    for size in SIZES:
        average, coverage = run_surveys(draw, population, size)
        coverages.append(coverage * 100)
    plt.plot(SIZES, coverages, marker="o", label=label)

plt.axhline(95, linestyle="--", color="gray", label="Target: 95%")
plt.ylim(0, 105)
plt.title("More volunteers do not fix a biased survey")
plt.xlabel("Number of answers")
plt.ylabel("Surveys whose interval contains the true mean (%)")
plt.legend(loc="center right")
plt.savefig("coverage.png", dpi=150)
