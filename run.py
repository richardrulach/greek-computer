def rotate(cog):
    """Return a new cog with every ring rotated one step (last item moved to the front)."""
    return [[ring[-1]] + list(ring[:-1]) if ring else [] for ring in cog]


cogs = [
    # cog 0
    [
        [0,0,0, 0,0,0, 0,0,0, 0,0,0],
        [0,0,0, 0,0,0, 0,0,0, 0,0,0],
        [0,0,0, 0,0,0, 0,0,0, 0,0,0],
        [3,0,6, 0,10,0, 7,0,15, 0,8,0]
    ],
    # cog 1
    [
        [0,0,0, 0,0,0, 0,0,0, 0,0,0],
        [0,0,0, 0,0,0, 0,0,0, 0,0,0],
        [12,0,4, 0,7,15, 0,0,14, 0,9,0],
        [6,17,7, 3,0,6 , 0,11,11, 6,11,0]
    ],
    # cog 2
    [
        [0,0,0,    0,0,0,  0,0,0, 0,0,0], 
        [22,0,16,  0,9,0,  5,0,10, 0,8,0],
        [11,26,14, 1,12,0, 21,6,15, 4,9,18],
        [17,4,5,   0,7,8,  9,13,9, 7,13,21]
    ],
    # cog 3
    [
        [12,0,6, 0,10,0,  10,0,1,  0, 9,0],
        [2,13,9, 0,17,19, 3,12,3, 26, 6,0],
        [6,0,14, 12,3,8,  9,0,9,  20,12,3],
        [7,14,11, 0,8,0, 16,2,7,   0,9,0]
    ],
    # cog 4
    [
        [10,7,16, 8,7,8, 8,3,4, 12,2,5],
        [14,14,21, 21,9,9, 4,4,6, 6,3,3],
        [10,11,12, 13,14,15, 4,5,6, 7,8,9],
        [14,14,11, 14,11,14, 11,11,14, 11,14,11]
    ],
]



POSITIONS = 12


def all_combinations(cogs):
    """Yield (rotations, cogs) for every combination of cog rotations.

    rotations[i] is how many steps cog i has been rotated. Each cog is rotated
    once per iteration of its loop; after POSITIONS rotations it is back at its
    starting orientation, so the outer loops always see it reset.
    """
    cogs = [list(cog) for cog in cogs]
    for r0 in range(POSITIONS):
        for r1 in range(POSITIONS):
            for r2 in range(POSITIONS):
                for r3 in range(POSITIONS):
                    for r4 in range(POSITIONS):
                        yield (r0, r1, r2, r3, r4), cogs
                        cogs[4] = rotate(cogs[4])
                    cogs[3] = rotate(cogs[3])
                cogs[2] = rotate(cogs[2])
            cogs[1] = rotate(cogs[1])
        cogs[0] = rotate(cogs[0])


TARGET = 42


def visible_value(cogs, ring, column):
    """Return the number showing at (ring, column): the first non-zero value
    found going down through the cogs from cog 0."""
    for cog in cogs:
        value = cog[ring][column]
        if value != 0:
            return value
    return 0


def column_totals(cogs):
    """Return a list of the 12 column totals for the current cog state."""
    rings = len(cogs[0])
    return [
        sum(visible_value(cogs, ring, column) for ring in range(rings))
        for column in range(POSITIONS)
    ]


def format_ring(ring):
    """Format a ring as fixed-width numbers so columns line up across rings and cogs."""
    return " ".join(f"{value:2d}" for value in ring)


def print_solution(rotations, state, totals):
    print(f"solution found with rotations {rotations}:")
    for i, cog in enumerate(state):
        print(f"  cog {i}:")
        for ring in cog:
            print(f"    {format_ring(ring)}")
    print(f"  column totals:")
    print(f"    {format_ring(totals)}")
    print()


if __name__ == "__main__":
    count = 0
    for rotations, state in all_combinations(cogs):
        count += 1
        totals = column_totals(state)
        if all(total == TARGET for total in totals):
            print_solution(rotations, state, totals)
    print(f"visited {count} combinations")
