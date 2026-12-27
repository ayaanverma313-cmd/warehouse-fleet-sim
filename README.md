# warehouse-fleet-sim

A deterministic, fault-tolerant autonomous robot fleet engine in Python for studying multi-agent pathfinding, decentralized coordination, and recovery under real-world failures.

## Overview

Multi-robot warehouse planners perform well under ideal assumptions and break down the moment hardware fails or networks partition. `warehouse-fleet-sim` models a discrete-time autonomous fleet where robots must route, coordinate, and recover from crashes, unexpected aisle blockages, and dropped communications—without violating physical safety invariants or duplicating deliveries.

The engine pairs a deterministic simulation core with pluggable multi-agent pathfinding (MAPF) planners, a decentralized fault-tolerant coordination protocol, and a fair centralized recovery baseline for reproducible apples-to-apples benchmarking.

## Architecture

```text
+-------------------------------------------------------------------+
|                 Deterministic Simulation Engine                   |
|  Discrete-Time Tick Loop · Event Log · Replay · Invariant Checks  |
+---------------------------+---------------------------------------+
                            |
        +-------------------+-------------------+
        v                                       v
+-------------------------------+   +-------------------------------+
|    Multi-Agent Pathfinding    |   |  Decentralized Coordination   |
|  · Space-Time A* (RHCR)       |   |  · Local-Radius Comms         |
|  · PIBT Baseline              |   |  · Heartbeat Failure Detect   |
|  · Modular Task Allocator     |   |  · Leases & Fencing Tokens    |
|                               |   |  · Task Re-Auctioning         |
+---------------+---------------+   +---------------+---------------+
                |                                   |
                +-----------------+-----------------+
                                  v
+-------------------------------------------------------------------+
|           Fault Injection · Benchmarks · 2D Visualizer            |
|  Crashes · Aisle Blockages · Packet Loss · Centralized Baseline   |
|                  pytest Suite · pygame Renderer                   |
+-------------------------------------------------------------------+
```

### 1. Deterministic Simulation Core
- **Discrete-Time Tick Loop:** Seeded, step-by-step execution so every scenario is 100% reproducible across planners and fault profiles.
- **Event Logging & Deterministic Replay:** Structured event logs capture robot transitions, messages, faults, and task handoffs for post-mortem debugging and exact replay.
- **Runtime Invariant Verifier:** Enforces hard safety guarantees on every tick—zero vertex collisions, zero edge-swap collisions, and strict task conservation (no silently dropped or duplicated orders).

### 2. Multi-Agent Pathfinding (MAPF)
- **Windowed Space-Time A\* (RHCR-style):** Receding-horizon space-time reservation planning for conflict-free multi-robot routing in dense aisles.
- **PIBT Baseline:** Priority Inheritance with Backtracking for fast, low-overhead reactive conflict resolution under high agent density.
- **Modular Task Allocator:** Decoupled assignment layer so routing algorithms and dispatch strategies can be swapped and benchmarked independently.

### 3. Decentralized Fault-Tolerant Coordination
- **Local-Radius Communication:** Robots exchange state only with peers within a configurable communication radius, modeling realistic warehouse wireless constraints.
- **Heartbeat Failure Detection:** Lightweight peer heartbeats detect unresponsive robots without relying on a single global coordinator.
- **Crash vs. Network Partition Safety:** Distinguishes permanent robot crashes from temporary disconnects using **task leases and monotonic fencing tokens**, preventing split-brain duplicate deliveries when a partitioned robot reconnects.
- **Decentralized Task Re-Auctioning:** Abandoned or timed-out tasks are re-auctioned locally among healthy neighbors.
- **Centralized Recovery Baseline:** Implements an equivalent centralized fault-recovery controller so decentralized resilience can be evaluated fairly against a global oracle.

### 4. Fault Injection, Benchmarks & Visualization
- **Fault Injection Suite:** Programmable mid-run scenarios for robot crashes, dynamic aisle blockages, packet loss, and communication radius caps.
- **Reproducible Benchmark Suite:** Compares planners and coordination strategies across identical seeds on throughput, fault-recovery latency, deadlock rate, and task conservation.
- **2D `pygame` Visualizer:** Real-time grid view rendering shelves, dynamic obstacles, active paths, robot fault/comms states, and live fleet metrics.

## Fault Model & Safety Guarantees

| Failure Mode | System Mechanism | Safety Guarantee |
| :--- | :--- | :--- |
| **Vertex / Edge-Swap Collision** | Space-Time reservation table / PIBT + tick-level verifier | Zero physical collisions per tick |
| **Robot Crash** | Heartbeat timeout + local task re-auctioning | Zero orphaned tasks; bounded recovery |
| **Temporary Network Disconnect** | Task leases + monotonic fencing tokens | Zero duplicate deliveries on reconnect |
| **Dynamic Aisle Blockage** | Local replanning within receding horizon | Deadlock detection & rerouting around hazards |
| **Packet Loss / Comms Radius Cap** | Local-radius message passing + fault injector | Graceful degradation vs. centralized baseline |

## Quick Start

Requires **Python 3.10+**.

```bash
git clone https://github.com/ayaanverma313-cmd/warehouse-fleet-sim.git
cd warehouse-fleet-sim
```

Run the simulation:

```bash
python warehouse.py
```

Run the test suite:

```bash
pytest
```

## Tech Stack

- **Core Engine & Algorithms:** Python 3
- **Testing & Invariant Verification:** `pytest`
- **2D Visualization:** `pygame`

## Status

> **Work in Progress:** This engine is under active development.
>
> **Currently live:** Discrete 2D warehouse grid, BFS shortest-path solver, OOP multi-robot tick engine, basic collision avoidance, and deadlock detection.
>
> **In active development:** Deterministic event log & replay, Space-Time A\* (RHCR) and PIBT planners, decentralized local-comms protocol (heartbeats, task leases/fencing tokens, re-auctioning), centralized recovery baseline, fault-injection benchmark suite, and the 2D `pygame` visualizer.