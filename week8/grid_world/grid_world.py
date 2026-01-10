from position import Position

class GridWorld:
    def __init__(self, rows, cols, walls=None, start=None, goal=None):
        self.rows = rows
        self.cols = cols
        self.walls = set(walls) if walls else set()
        self.start = start
        self.goal = goal

    def in_bounds(self, pos):
        return 0 <= pos.row < self.rows and 0 <= pos.col < self.cols

    def passable(self, pos):
        return pos not in self.walls

    def is_goal(self, pos):
        return pos == self.goal

    def place_wall(self, pos):
        self.walls.add(pos)

    def remove_wall(self, pos):
        self.walls.discard(pos)

    def render(self, path=None, agent=None):
        path_set = set(path) if path else set()

        for r in range(self.rows):
            line = ""
            for c in range(self.cols):
                p = Position(r, c)
                if p in self.walls:
                    line += "#"
                elif agent and p == agent.at:
                    line += "A"
                elif p == self.start:
                    line += "S"
                elif p == self.goal:
                    line += "G"
                elif p in path_set:
                    line += "*"
                else:
                    line += "."
            print(line)
        print()
