# 2d array of . and #
# how many squares can be made from #

with open("in_3.txt") as f:
    map = f.read().splitlines()
    height = len(map)
    width = len(map[0])
    assert len({len(row) for row in map}) == 1

# we can track a set
# each set is a tuple (x1, x2, y1, y2) perfectly defining a square
# or we can have (x1, y1, size) where x1 y1 are the top left corner always.
# so we check if each # can be a top left corner of the square, if so add it to the set

normal_squares = set()

for (y, row) in enumerate(map):
    for (x, char) in enumerate(row):
        if (char != "#"):
            continue
        i = 1
        while (x+i < width and y+i < height):
            if (map[y][x] == map[y+i][x] == map[y][x+i] == map[y+i][x+i]):
                normal_squares.add((x, y, i))
            i += 1

print("part 1: ", len(normal_squares))

# part 2
# now im starting to realize we only care about # cells
# the 2d ness of the array matters less

cells = {(x,y) for y,r in enumerate(map) for x,c in enumerate(r) if c == "#"}

rot_squares = set()

for (x1, y1) in cells:
    for (x2, y2) in cells:
        if (x1, y1) == (x2, y2):
            continue
        dx, dy = x2-x1, y2-y1
        c3, c4 = (x1-dy, y1+dx), (x2-dy, y2+dx)
        if c3 in cells and c4 in cells:
            rot_squares.add(tuple(sorted(((x1,y1),(x2,y2),c3,c4))))
            # is there any better syntax for this lol
            # got tripped up realizing have so many dups


print("part 2: ", len(rot_squares))

# this could be cool as a complex number solution
# suppose we have grid cell (x, y) where x is real and y is imaginary, x+iy
# multiplying imaginary numbers allows us to do rotation
# multiplying by i maps (x, y) to (-y, x)
# so here we can pick any two corners a and b
# if we subtract them then we get side vector a->b
# we can multiply it by i to rotate it lets call this new vector f
# adding vector f to a and b gives us the remaining 2 corners c, d of the square
# we can check if these exist
