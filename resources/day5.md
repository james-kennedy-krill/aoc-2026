# Day 5 Summary: Rhythmic Factory

Today's puzzle is **Rhythmic Factory**.

- Parts available when fetched: 2

Official puzzle page: <https://adventofcode.com/2026/day/5>

Local full-story snapshot (untracked): `../.private/day5.story.txt`

## Supplementary teaching: Step 7, exploring all reachable values

Step 7 searches for the **closure** of all values reachable from the microwave's starting value, `0`. A fixed press count is not enough for Part Two because a value may become reachable after more than three presses.

The search uses two collections:

```python
seen = {0}
frontier = [0]
```

- `seen` contains every value found so far.
- `frontier` contains values that were found but have not yet been expanded by trying every button.
- The initial state is `0`, so both collections begin with that value.

Think of `frontier` as a to-do list and `seen` as the list of completed or discovered states.

### Processing one state

Take one screen value from `frontier`, then try every button instruction:

```python
while frontier:
    value = frontier.pop()

    for instruction in button_instructions:
        new_value = apply_four_digit_button(value, instruction)

        if new_value is None:
            continue

        new_value = int(new_value)

        if new_value not in seen:
            seen.add(new_value)
            frontier.append(new_value)
```

The loop means:

1. Remove a value from `frontier`.
2. Try every button at that value.
3. Let `apply_four_digit_button` reject invalid or over-limit results.
4. Convert each valid result to an integer.
5. If the result is new, add it to `seen` and `frontier`.
6. Stop when `frontier` is empty.

An empty frontier means every reachable value has been discovered and every discovered value has been expanded.

### Small example

Suppose an imaginary microwave has only two buttons:

```python
[+1]
[*2]
```

For this example, assume those operations stay below the screen limit.

Start:

```text
seen = {0}
frontier = [0]
```

Process `0`:

```text
0 -> 1
0 -> 0
```

The value `1` is new, so it is queued:

```text
seen = {0, 1}
frontier = [1]
```

Process `1`:

```text
1 -> 2
1 -> 2
```

The value `2` is new:

```text
seen = {0, 1, 2}
frontier = [2]
```

Continue until no new values remain.

### Why `seen` prevents infinite loops

Without `seen`, values could be revisited forever:

```text
0 -> 1 -> 2 -> 1 -> 2 -> 1 -> ...
```

`seen` prevents an already-discovered value from being queued repeatedly:

```python
if new_value not in seen:
    seen.add(new_value)
    frontier.append(new_value)
```

This guarantees that each value is processed once, while still allowing it to be reached through many sequences of button presses.

### Complete function structure

```python
def all_reachable_values(button_instructions):
    seen = {0}
    frontier = [0]

    while frontier:
        value = frontier.pop()

        for instruction in button_instructions:
            new_value = apply_four_digit_button(value, instruction)

            if new_value is None:
                continue

            new_value = int(new_value)

            if new_value not in seen:
                seen.add(new_value)
                frontier.append(new_value)

    return seen
```

### The role of `apply_four_digit_button`

`apply_four_digit_button` handles only one button press:

```python
new_value = apply_four_digit_button(value, instruction)
```

- `None` means the press is invalid or exceeds 9999.
- An integer or integer-like string means the press produced a valid screen value.

Step 7 repeatedly invokes that one-press function until every valid reachable state has been discovered.

Finally, calculate the Part Two total by summing the set:

```python
part_two_total = sum(all_values)
print(part_two_total)
