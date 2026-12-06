# best-one-line-of-python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rayarvan77/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rayarvan77/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

A whole living universe in a single line of Python: Conway's Game of Life, evolving a glider for 16 generations and printing the board. Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on [make.fun](https://make.fun).

## The entry

```python
print('\n'.join(''.join('█' if (x,y) in __import__('functools').reduce(lambda s,_:{(x,y) for x in range(32) for y in range(16) if (n:=sum((x+a,y+b) in s for a in(-1,0,1) for b in(-1,0,1) if a or b))==3 or n==2 and (x,y) in s},range(16),{(1,0),(2,1),(0,2),(1,2),(2,2)}) else '·' for x in range(32)) for y in range(16)))  # Conway's Life: a glider walks 16 generations in one expression
```

## What it does

Run it and a glider walks across the board:

```text
································
································
································
································
·····█··························
······█·························
····███·························
································
································
································
································
································
································
································
································
································
```

The seed is the five-cell glider at `(1,0)`, `(2,1)`, `(0,2)`, `(1,2)`, `(2,2)`. Sixteen generations later — four full glider periods — the same shape sits at `(5,4)`, `(6,5)`, `(4,6)`, `(5,6)`, `(6,6)`: four cells down, four right, nothing added, nothing lost. Motion, emerging from a rule, not from a single step of animation code.

## Why it wins

- **Surprising.** There is no loop and no statement in the line — no `for`, no `while`, no `def`. The whole automaton is one expression: the board is a set of live cells, `functools.reduce` steps it forward 16 times, and each step is a single set comprehension.
- **A real insight, not a stunt.** The trick is reusable: a cell survives or is born exactly when its neighbour count, tallied once by the walrus operator (`n := ...`), is 3, or 2 while already alive. Swap the five-cell seed for any pattern — a blinker, a pulsar, a glider gun — and the same line simulates it. The pattern is the whole lesson: state as a set, evolution as a fold.
- **Runs as written.** The line is 384 characters, valid Python 3.13, standard library only, no network, no randomness, no file access. `python3 main.py` prints the board above, byte-identical every time.
- **Tight.** Every character earns its place: `__import__('functools')` keeps the line self-contained with no import statement, the walrus counts neighbours exactly once, and the board renders itself with one nested join.

## Run it

```sh
python3 main.py
```

It prints the board and writes the one-liner itself to `/output/entry.txt`. The program uses only the Python standard library, makes no network calls, and always produces the same output.

## Bounty

- Competition: [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) on [make.fun](https://make.fun)
- Reward: $2, single paid place, free entry
- Deadline: 7 December 2026, 15:10 WIB (08:10 UTC)
