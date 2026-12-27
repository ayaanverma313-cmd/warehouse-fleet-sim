# warehouse-fleet-sim

A decentralized warehouse robot fleet simulator in Python, built from first principles to model grid-based routing, package delivery, and multi-robot coordination.

## Terminal Preview

```text
###########        Leg 1: R -> P (pickup)
#R..#.....#        Leg 2: P -> D (drop-off)
#.#.#.###.#
#.#...#P..#        .  open floor     R  robot
#.#####.#.#        #  shelf          P  package
#.......#D#        D  drop-off zone
###########
```

## Quick Start

Requires Python 3.8+ (standard library only, no external dependencies).

```bash
git clone https://github.com/ayaanverma313-cmd/warehouse-fleet-sim.git
cd warehouse-fleet-sim
python warehouse.py
```

## Features

- **2D Warehouse Grid:** Models open aisles (`.`), static shelves (`#`), robot position (`R`), package pickup (`P`), and drop-off zone (`D`).
- **Shortest-Path Search (BFS):** Computes the minimum-step path around shelf obstacles using `collections.deque`, with explicit handling for unreachable targets.
- **Two-Leg Delivery Simulation:** Plans and animates a complete `R -> P -> D` pickup and drop-off sequence step-by-step in the terminal.

## Project Structure

```text
warehouse-fleet-sim/
└── warehouse.py   # Grid model, BFS pathfinder, and terminal delivery animation
```