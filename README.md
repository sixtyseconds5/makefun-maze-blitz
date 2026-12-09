# makefun-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Sixtyseconds5/makefun-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Sixtyseconds5/makefun-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path solver for batches of up to 64 mazes in one Python 3.13
file (standard library only), built for make.fun's "64-Maze Blitz: Fastest
Python Solver Wins" bounty. It reads the batch from the only file in
`/input` and writes one answer per maze to `/output`: the minimum number of
4-directional steps from `S` to `E`, or `-1` when the exit is unreachable.

Each maze is packed into a single Python big int, one bit per cell (rows are
joined with a wall separator bit so shifts never wrap an edge), and BFS
expands the whole frontier at once with four shifts and a mask. The target
bit is only tested on layers matching the Manhattan distance's parity. If a
frontier is still tiny after 128 layers the maze is a corridor maze, where
shifting a whole-grid bitset for thousands of layers loses to a plain
per-cell queue BFS, so the solver converts its state and finishes that way.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=bny55a6b&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
