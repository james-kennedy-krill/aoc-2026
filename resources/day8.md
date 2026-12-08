# Day 8 Summary: Word Pass

Today's puzzle is **Word Pass**.

- Parts available when fetched: 2

Official puzzle page: <https://adventofcode.com/2026/day/8>

Local full-story snapshot (untracked): `../.private/day8.story.txt`

## Part 2 teaching notes (large index strategy)

Your instinct about finding a cycle is a good thought, but this puzzle is usually easier with **index backtracking** rather than pattern repetition.

### Why brute force breaks

Part 2 adds `100000000000000` to the password start, so building the whole extended string would be too large in memory and time.

### Key idea: track positions, not the whole string

At step `n`:

- previous length is `L_prev`
- appended block is the reverse of `text[n-1 : n-1+n]`
- new length is `L_prev + n` (for this day’s inputs, that full `n`-character copy always happens)

If you want character at position `p` (0-based) in the final huge string:

1. Find the first step `n` where that position appears:
   - `L_{n-1} <= p < L_n`
2. Then `p` is in the appended block of step `n`, so map it back into the previous string:
   - `j = p - L_prev` (offset inside appended block)
   - `p = (n - 1) + (n - 1 - j)` (reverse mapping)
3. Repeat until `p < len(seed)`. Then answer is `seed[p]`.

Do that for each password index (`start0 + i`) and join the letters.

### Useful formulas

- `L_n = len(seed) + n(n+1)/2`
- `start0 = (password_start + 100000000000000) - 1`  (convert 1-based to 0-based)

### Minimal Python skeleton

```python
import math

def char_at(seed: str, p: int) -> str:
    k = len(seed)
    while p >= k:
        x = p - k
        n = (math.isqrt(1 + 8 * x) - 1) // 2
        while k + n * (n + 1) // 2 <= p:
            n += 1
        L_prev = k + (n - 1) * n // 2
        j = p - L_prev
        p = (n - 1) + (n - 1 - j)
    return seed[p]
```

Sample checkpoints:

- Part 1 sample (`abcde`, start `60`, len `8`) -> `dceacbed`
- Part 2 sample (`abcde`, start `100000000000060`, len `8`) -> `edebcaac`
