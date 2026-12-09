# 64-Maze Blitz — fastest Python solver

[![competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/praturhap/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/praturhap/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142). `main.py` is Python 3.13, stdlib only.

## Solver
- Reads the single `/input/*.in` and writes `/output/<same stem>.out` in one write
  (falls back to stdin/stdout when `/input` is absent).
- Each maze becomes one flat `bytearray` with a wall ring (rows share one `#`
  separator, so neighbour checks need no bounds tests).
- Bidirectional BFS, one whole layer at a time, always expanding the smaller
  frontier. Cells are marked 2 (from S) or 3 (from E); meeting a cell of the other
  mark gives exactly `depthA + depthB + 1` steps. An empty frontier means `-1`.
- No tuples, dicts, sets or deques in the hot loop.

## Verification
- `ex1-brief`, `ex2-edges`, `p1-practice`: byte-identical to the reference outputs.
- 366 random mazes (open, percolation-density, rooms, serpentine, perfect/braided,
  boxed-in pockets, 2x2, 2x120, 120x120) match a separate tuple-based plain BFS.
- Two runs give identical output (sha256).
