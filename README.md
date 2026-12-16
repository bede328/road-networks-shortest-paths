# Road Networks: Fastest Python Shortest Paths

Entry for the [make.fun](https://make.fun) competition
[32 Road Networks: Fastest Python Shortest Paths](https://make.fun/competitions/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

![make.fun competition](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)
![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/bede328/road-networks-shortest-paths/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/bede328/road-networks-shortest-paths/reward.svg)

`main.py` (Python 3, standard library only) reads the single
`/input/<id>.in` file holding T weighted directed road networks and
writes `/output/<id>.out`: one line per map with the count of nodes
reachable from the nearest dispatch hub and the sum of their shortest
distances.

Approach, tuned for least CPU:

- Parse all integers at once with the C JSON scanner (`_json`): the
  input's spaces and newlines become commas, turning it into a JSON
  array. This avoids importing the pure-Python `json`/`heapq` modules,
  whose compile time is charged on every run.
- Multi-source Dijkstra over a binary heap from `_heapq`, with heap
  entries and edges packed into single integers
  (`(distance << 13) | node`, `(weight << 13) | target`; N <= 5000
  fits in 13 bits).
- Shortcuts for maps with no roads or where every node is a hub.
