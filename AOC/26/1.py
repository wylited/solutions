from collections import Counter
from math import prod

with open("in_1.txt") as f:
    s = [int(line) for line in f]

ranked = Counter(s).most_common()

print("part 1: ", ranked[0][0] * ranked[1][0] * ranked[2][0])
print("part 2: ", ranked[-3][0] * ranked[-2][0] * ranked[-1][0])
