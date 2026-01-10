from collections import deque

class Pathfinder:
    def __init__(self, world):
        self.world = world

    def find_path(self, start, goal):
        queue = deque([start])
        came_from = {start: None}

        while queue:
            current = queue.popleft()

            if current == goal:
                break

            for nxt in current.neighbors_4():
                if (self.world.in_bounds(nxt)
                    and self.world.passable(nxt)
                    and nxt not in came_from):

                    queue.append(nxt)
                    came_from[nxt] = current

        if goal not in came_from:
            return None

        # Reconstruct path
        path = []
        cur = goal
        while cur:
            path.append(cur)
            cur = came_from[cur]
        path.reverse()
        return path
