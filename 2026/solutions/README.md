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

**Approach:** count how often each ID appears with a `Counter`, then keep the three most frequent in a min-heap of `(frequency, id)`. Whenever the heap is full, `heappushpop` drops the least frequent entry, so the heap always holds the current top three. This takes O(n + u log k) time for n IDs, u unique IDs and k = 3, and O(u) space.

Solution: [`day_1_part_1.py`](day_1_part_1.py)
