import json


def save_events(events, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for event in events:
            file.write(json.dumps(event) + "\n")


def load_events(filename):
    events = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            event = json.loads(line)

            event["from"] = tuple(event["from"])
            event["to"] = tuple(event["to"])

            events.append(event)

    return events


class Replay:
    def __init__(self, events):
        self.events = events
        self.events_by_tick = {}

        for event in events:
            t = event["tick"]

            if t not in self.events_by_tick:
                self.events_by_tick[t] = []

            self.events_by_tick[t].append(event)

        self.max_tick = max(self.events_by_tick, default=0)

        self.reset()

    def step(self):
        if self.tick >= self.max_tick:
            return False

        self.tick += 1

        for event in self.events_by_tick.get(self.tick, []):
            self.positions[event["robot"]] = event["to"]

        return True

    def reset(self):
        self.tick = 0
        self.positions = {}

        for event in self.events_by_tick.get(1, []):
            self.positions[event["robot"]] = event["from"]
            