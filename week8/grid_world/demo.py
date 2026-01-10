from position import Position
from grid_world import GridWorld
from agent import Agent
from path import Pathfinder

if __name__ == "__main__":
    start = Position(0, 0)
    goal = Position(4, 6)
    walls = [
        Position(1, 2), Position(2, 2), Position(3, 2),
        Position(3, 3), Position(3, 4)
    ]

    world = GridWorld(5, 7, walls=walls, start=start, goal=goal)
    world.render()

    finder = Pathfinder(world)
    path = finder.find_path(start, goal)
    print("Path:", path)

    world.render(path=path)

    agent = Agent(world)
    for pos in path[1:]:
        agent.at = pos
        world.render(agent=agent)
