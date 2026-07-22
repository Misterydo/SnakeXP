"""Map loading and food placement."""

import os
import random

from src.engine.collision import outside_grid


class GameMap(object):
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.walls = set()
        self.name = "Classic"

    def load_from_file(self, filename):
        self.walls = set()
        if not os.path.exists(filename):
            return
        self.name = os.path.splitext(os.path.basename(filename))[0].title()
        f = open(filename, "r")
        try:
            y = 0
            for line in f:
                line = line.rstrip("\n")
                for x, char in enumerate(line[:self.width]):
                    if char == "#":
                        self.walls.add((x, y))
                y += 1
                if y >= self.height:
                    break
        finally:
            f.close()

    def is_wall(self, point):
        return outside_grid(point, self.width, self.height) or point in self.walls

    def spawn_food(self, snake_positions):
        blocked = set(snake_positions) | self.walls
        choices = []
        for y in range(self.height):
            for x in range(self.width):
                if (x, y) not in blocked:
                    choices.append((x, y))
        if not choices:
            return None
        return random.choice(choices)
