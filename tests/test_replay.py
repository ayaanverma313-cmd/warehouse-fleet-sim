from engine.replay import save_events, load_events, Replay
from engine.state import Robot
from engine.simulator import Simulator


def test_save_load_events(tmp_path):
    filename = tmp_path / "simulation.jsonl"
    events = [
        {
            "tick": 1,
            "robot": "1",
            "action": "MOVE",
            "from": (0, 0),
            "to": (0, 1)
        }
    ]
    save_events(events,filename)
    assert load_events(filename)==events


def test_replay():
    events = [
        {
            "tick": 1,
            "robot": "1",
            "action": "MOVE",
            "from": (0, 0),
            "to": (0, 1)
        },
        {
            "tick": 2,
            "robot": "1",
            "action": "WAIT",
            "from": (0, 1),
            "to": (0, 1)
        }
    ]

    replay = Replay(events)
    assert replay.tick==0
    assert replay.positions["1"]==(0,0)
    replay.step()
    assert replay.tick==1
    assert replay.positions["1"]==(0,1)
    replay.step()
    assert replay.tick==2
    assert replay.positions["1"]==(0,1)
    assert replay.step() is False
    replay.reset()
    assert replay.tick==0
    assert replay.positions["1"]==(0,0)


def test_simulation_replay(tmp_path):
    grid = [
        [".", ".", "."],
        [".", ".", "."]
    ]

    r1 = Robot("1", (0, 0))
    r2 = Robot("2", (1, 2))

    r1.set_path([(0,0), (0,1), (0,2)])
    r2.set_path([(1,2), (1,2), (1,1), (1,0)])

    robots = [r1, r2]

    expected_history = [
    {"1": (0,0), "2": (1,2)},
    {"1": (0,1), "2": (1,2)},
    {"1": (0,2), "2": (1,1)},
    {"1": (0,2), "2": (1,0)}
    ]
    
    sim = Simulator(grid, robots)
    for tick in range(4):
        positions = {}
        
        for robot in sim.robots:
            positions[robot.name] = robot.pos

        assert positions == expected_history[tick]

        if tick < 3:
            sim.step()
    filename = tmp_path / "simulation.jsonl"
    save_events(sim.events,filename)
    events=load_events(filename)
    replay=Replay(events)
    for tick in range(4):
        assert replay.tick == tick
        assert replay.positions == expected_history[tick]

        if tick < 3:
            assert replay.step() is True
    assert replay.step() is False
    assert replay.tick == 3
