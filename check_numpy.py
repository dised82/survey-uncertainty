import numpy as np

from simulate import std

sample = [2, 3, 3, 4, 5]

print(std(sample))
print(np.std(sample, ddof=1))
