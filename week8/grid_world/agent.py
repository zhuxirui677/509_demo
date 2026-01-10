from position import Position

class Agent:
    def __init__(self, world, pos=None):
        self.world = world
        self.at = pos if pos else world.start

    def can_move_to(self, pos):
        return self.world.in_bounds(pos) and self.world.passable(pos)

    def step(self, direction):
        moves = {
            "up": Position(self.at.row - 1, self.at.col),
            "down": Position(self.at.row + 1, self.at.col),
            "left": Position(self.at.row, self.at.col - 1),
            "right": Position(self.at.row, self.at.col + 1)
        }

        if direction not in moves:
            return False

        new_pos = moves[direction]
        if self.can_move_to(new_pos):
            self.at = new_pos
            return True

        return False

    def reset(self, pos):
        self.at = pos
