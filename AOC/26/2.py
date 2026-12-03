from collections import Counter

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# 
with open("in_2.txt") as f:
    program = f.readline().strip()

mappings = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

current = 0 # red
distance = 0

for (index, instruction) in enumerate(program):
    val = mappings[instruction]
    if(val > current):
        distance += val - current
    else: # val = current or less than it, so we would have an underflow
        distance += 6 + val - current 
    current = val
print("part 1: ", distance)

# simple greedy, collect all options into counter and pick which would maximize distance
ops_count = Counter(program)

# just check which colors are present in our program sequence (excluding r);
present = [mappings[color] for color in ops_count if color != 'r']

# close bounded approach
if present:
    # = 6*N - 6*k + (6*(k-1) + pk) = 6*N - 6 + pk
    distance = 6 * len(program) - 6 + min(present) # pk
else:
    # only red btw 
    distance = 6 * len(program)

print("part 2: ", distance)
