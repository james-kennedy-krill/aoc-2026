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

### A gentler walkthrough of the two hard ideas

If the formulas feel abstract, that is normal. Here is the same idea in plain steps.

#### 1) What `find_step_for_position` is really asking

For a target index `p` (0-based), we ask:

> "On which step did this index first appear?"

If seed length is `k`, total length after step `n` is:

- `L_n = k + 1 + 2 + ... + n = k + n(n+1)/2`

So we need the first `n` where `L_n > p`.

That means:

- `k + n(n+1)/2 > p`

`find_step_for_position` uses a square-root estimate from this quadratic to jump close to the right `n`, then nudges by 1 until the inequality is true. That is all it does.

#### 2) What "reverse-map" means

Suppose `p` is first created at step `n`.

- Before step `n`, length was `L_prev`
- Step `n` appends `n` characters
- So new positions are `L_prev, L_prev+1, ..., L_prev+n-1`

Let:

- `j = p - L_prev` (where we are inside that appended block)

Because the appended block is reversed, block position `j` came from source position:

- `(n - 1) + (n - 1 - j)`

That gives a new smaller index in the previous string. Repeat until index is inside the original seed. Then just read that seed character.

#### Tiny concrete example

Seed: `abcde` (`k=5`)

- Step 1 appends reverse(`a`) -> `a`
- Step 2 appends reverse(`bc`) -> `cb`
- Step 3 appends reverse(`cde`) -> `edc`

If we ask for some later index `p`, we:

1. Find which step created it
2. Map `p` back to an earlier index (because of reverse)
3. Keep mapping backward until we land in `0..4`
4. Return `seed[index]`

This works because each step's new letters are not random; they are exactly copied from earlier letters with a known reverse order.

### One exact index trace (sample Part 2)

Let us trace the **first** Part 2 sample character.

- Seed = `abcde` (`k = 5`)
- Part 2 sample start (1-based) = `100000000000060`
- So target 0-based index is `p = 100000000000059`

Now reverse-map repeatedly:

1. `p = 100000000000059`
   - step `n = 14142136` (first step with `L_n > p`)
   - `L_prev = 99999998250185`
   - `j = p - L_prev = 1749874`
   - new `p = (n-1) + (n-1-j) = 26534396`
2. `p = 26534396`
   - `n = 7285`, `L_prev = 26531975`, `j = 2421`
   - new `p = 12147`
3. `p = 12147`
   - `n = 156`, `L_prev = 12095`, `j = 52`
   - new `p = 258`
4. `p = 258`
   - `n = 23`, `L_prev = 258`, `j = 0`
   - new `p = 44`
5. `p = 44`
   - `n = 9`, `L_prev = 41`, `j = 3`
   - new `p = 13`
6. `p = 13`
   - `n = 4`, `L_prev = 11`, `j = 2`
   - new `p = 4`

Now `p = 4 < k`, so we stop and read `seed[4] = "e"`.

So the first character of the sample Part 2 password is `e` (matching `edebcaac`).

Sample checkpoints:

- Part 1 sample (`abcde`, start `60`, len `8`) -> `dceacbed`
- Part 2 sample (`abcde`, start `100000000000060`, len `8`) -> `edebcaac`
