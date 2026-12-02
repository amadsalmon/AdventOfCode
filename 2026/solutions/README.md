# Advent of Code 2026

See [the official page](https://adventofcode.com/2026).

---

## Day 1: Dusty Shed 🚂

See [full puzzle](https://adventofcode.com/2026/day/1).

The Elves are preparing a giant Christmas train and have a list of container ID numbers. Nobody remembers what each ID means, but the most common IDs are the ones for the items they need.

**Example input:**

```
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
```

### Part 1

Find the three most common IDs and multiply them together. In the example they are 76, 57 and 43, which gives 186276.

### Part 2

The same problem, but for the least common IDs instead of the most common ones.

### Approach

Both parts share one solution. Count how often each ID appears with a `Counter`, then keep the top k in a heap of `(frequency, id)` of size k. A min-heap on `frequency` keeps the most frequent IDs (part 1). Pushing `-frequency` instead flips the order, so the same heap keeps the least frequent IDs (part 2). This takes O(n + u log k) time for n IDs, u unique IDs and k = 3, and O(u) space.

Solution: [`day_1.py`](day_1.py)

---

## Day 2: Fulminating Farmland 🌱

See [full puzzle](https://adventofcode.com/2026/day/2).

A robot follows a long series of colored waypoints that repeat in a fixed pattern of six colors: red, orange, yellow, green, blue and violet. It starts at a red waypoint, and its program tells it which color to go to next. It always goes to the very next waypoint of that color, so asking for the color it is already on means a full trip of 6.

**Example input:**

```
obbvb
```

### Part 1

Add up the distance the robot travels for the whole program. The example above gives 16. The programs `roygbv`, `vbgyor` and `vvvvvv` give 11, 30 and 35.

**Approach:** the colors form a cycle of length 6, so the distance between any two colors is fixed. The solution keeps a lookup table of the distance from each color to every other color, then walks through the program, adding up the distance from the current color to the next one. This takes O(n) time for a program of n instructions.

Solution: [`day_2.py`](day_2.py). It reads the program from an `input.txt` file in the working directory, which is git-ignored.
