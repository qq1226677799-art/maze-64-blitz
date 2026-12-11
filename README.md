# 64-Maze Blitz

Fastest Python 3.13 maze solver for make.fun bounty `u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142` ($2, top 3 fastest solvers share the prize).

Input: T, then per maze R C, then R lines (`.` open, `#` wall, `S` start, `E` exit). Output: one line per maze, the minimum number of 4-directional steps from S to E, or -1 if unreachable.

Method: BFS on a flat grid with a deque. Standard library only, no network.

Run: `python3 main.py < sample.txt`
