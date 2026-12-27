# warehouse-fleet-sim

A decentralized warehouse robot fleet simulator in Python, built from first principles to study multi-robot routing, coordination, and fault resilience.

> **Status:** Early development (Day 1). Single-robot BFS pathfinding and two-leg delivery animation are implemented; multi-robot coordination and decentralized scheduling are on the roadmap below.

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
git clone https://github.com/<your-username>/warehouse-fleet-sim.git
cd warehouse-fleet-sim
python warehouse.py
```

## What's Built Right Now

Everything currently lives in a single self-contained file (`warehouse.py`) using only the Python standard library (`collections.deque`):

- **2D Warehouse Grid:** Models open aisles (`.`), static shelves (`#`), robot position (`R`), package pickup (`P`), and drop-off zone (`D`).
- **Shortest-Path Search (BFS):** Computes the minimum-step path around shelf obstacles with explicit handling for unreachable targets.
- **Two-Leg Delivery Loop:** Plans and animates a complete `R -> P -> D` delivery sequence step-by-step in the terminal.

## Roadmap

- [x] **Day 1 — Core Grid & BFS:** Single-file 2D warehouse, BFS shortest-path search, unreachable-goal handling, and terminal animation (`R -> P -> D`).
- [ ] **OOP Architecture:** Refactor into modular `Warehouse` and `Robot` classes with clean state separation.
- [ ] **A\* Pathfinding:** Add heuristic-guided routing alongside BFS.
- [ ] **Multi-Robot Simulation:** Support concurrent robots with vertex/edge collision avoidance and deadlock handling.
- [ ] **Automated Test Suite:** Add `pytest` coverage for pathfinding edge cases, unreachable targets, and multi-agent collisions.
- [ ] **Decentralized Fleet Scheduling & Metrics:** Compare decentralized dispatch and routing policies with tracked throughput, path efficiency, and fault-recovery metrics.

## Project Structure

```text
warehouse-fleet-sim/
└── warehouse.py   # Grid model, BFS pathfinder, and terminal delivery animation
```