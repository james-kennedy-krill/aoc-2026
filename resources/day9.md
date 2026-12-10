# Day 9 Summary: Peaceful Parlor

Today's puzzle is **Peaceful Parlor**.

- Parts available when fetched: 2

Official puzzle page: <https://adventofcode.com/2026/day/9>

Local full-story snapshot (untracked): `../.private/day9.story.txt`

## Part 2 short write-up

Part Two changes the goal from "deduce what you can" to "fully repair every damaged trace so the whole board is one closed circuit".  
I modeled each non-obstruction tile as a node in a graph and enforced exactly two trace connections per tile, while preserving all fixed trace shapes from the input.  
Then I solved the global single-loop constraint and converted each repaired `.` into one of `| - F 7 L J`, and finally reused the same weighted print-time formula from Part One.
