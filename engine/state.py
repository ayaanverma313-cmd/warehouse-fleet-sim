from collections import deque
class Robot:
    def __init__(self, name, pos):
        self.name = name
        self.pos = pos
        self.carrying = False
        self.path = deque()
        self.events=[]
    def set_path(self, path):
        if path is not None:
            self.path = deque(path[1:])
    def next_position(self):
        if len(self.path) == 0:
            return self.pos
        return self.path[0]
    def move(self):
        if len(self.path) > 0:
            self.pos = self.path.popleft()
    def pick_up(self):
        self.carrying = True
        print(f"Robot {self.name} picked up a package")
