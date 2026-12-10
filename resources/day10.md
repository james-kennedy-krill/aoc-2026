# Day 10 Summary: Icy Expanse

Today's puzzle is **Icy Expanse**.

- Parts available when fetched: 1

Official puzzle page: <https://adventofcode.com/2026/day/10>

Local full-story snapshot (untracked): `../.private/day10.story.txt`

## Mini lesson: Breadth-First Search (BFS)

**What BFS is:**  
Breadth-First Search explores states level by level: first all states reachable in 1 move, then 2 moves, then 3, and so on.
It is called **breadth-first** because it explores the search tree across each full “width” (all nodes at the current depth) before going deeper to the next level.

**Why it fits this puzzle:**  
Each robot instruction has the same cost (1 step), so the first time BFS reaches a goal state (all robots on shelters), that path is guaranteed to use the **fewest instructions**.

**How we use it here:**

1. Treat a full robot layout as one state.
2. Generate neighboring states by moving one robot one tile.
3. Use a queue (`deque`) to process states in discovery order.
4. Track `seen` states so we do not repeat work.
5. Stop immediately when a goal state is dequeued.

That gives the minimum instructions for each region, then we multiply those minimum values together for the Part One result.
