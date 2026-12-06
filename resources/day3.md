# Day 3 Summary: Foggy Forest

Today's puzzle is **Foggy Forest**.

- Parts available: 2
- Part Two objective: count squares at any rotation, including rotated and grid-aligned squares.

Official puzzle page: <https://adventofcode.com/2026/day/3>

Local full-story snapshot (untracked): `../.private/day3.story.txt`

## Supplementary teaching: perpendicular edge vectors

For a rotated square, one corner is `A`, and one edge from that corner is represented by the vector `u = (dr, dc)`. The values mean:

- `dr`: movement between rows
- `dc`: movement between columns

A square also needs a second edge from `A` that is the same length and perpendicular to the first edge.

### Why `(-dc, dr)` is perpendicular

Given:

```python
u = (dr, dc)
v = (-dc, dr)
```

These vectors are perpendicular because their dot product is zero:

```text
dr * (-dc) + dc * dr
= -dr * dc + dc * dr
= 0
```

Swapping the components and reversing one sign rotates the vector 90 degrees. Both vectors have the same length:

```text
length(u) = sqrt(dr² + dc²)
length(v) = sqrt((-dc)² + dr²)
          = sqrt(dc² + dr²)
```

### Build the four corners

Starting with corner `A`, construct:

```python
b = add_vector(a, (dr, dc))
c = add_vector(a, (-dc, dr))
d = add_vector(b, (-dc, dr))
```

Equivalently, `d = add_vector(a, (dr - dc, dc + dr))`.

The square has this layout:

```text
C -------- D
|          |
|          |
A -------- B
```

In coordinates, it looks like:

```text
A
|\
| \
|  \
B---D
```

The second diagram is only a visual shorthand: the code representation does not depend on whether the square is drawn on axes or is tilted.

### Example

Suppose:

```python
a = (1, 1)
u = (2, 3)
v = (-3, 2)
```

Then:

- moving by `u` takes you from `A` to `B`
- moving by `v` takes you from `A` to `C`
- moving by `v` again from `B` takes you from `B` to `D`

```python
b = (1 + 2, 1 + 3)  # (3, 4)
c = (1 - 3, 1 + 2)  # (-2, 3)
d = (3 - 3, 4 + 2)  # (0, 6)
```

Notice that `d` is also `A + u + v`:

```python
d = (1 + 2 - 3, 1 + 3 + 2)  # (0, 6)
```

### Grid-aligned example

For an axis-aligned square, use:

```python
u = (3, 0)
v = (-0, 3) = (0, 3)
```

This is a 3-row edge followed by a 3-column edge:

```text
C -------- D
|          |
|          |
A -------- B
```

If `A = (0, 0)`, the corners are:

```text
C = (0, 3)  D = (3, 3)
A = (0, 0)  B = (3, 0)
```
