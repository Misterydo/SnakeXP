"""Snake model and movement logic."""

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class Snake(object):
    """Grid-based snake with the head stored at index 0."""

    def __init__(self, start_pos, initial_length=3):
        self.initial_length = initial_length
        self.positions = []
        for i in range(initial_length):
            self.positions.append((start_pos[0] - i, start_pos[1]))
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.pending_growth = 0

    def head(self):
        return self.positions[0]

    def set_direction(self, direction):
        opposite = (-self.direction[0], -self.direction[1])
        if direction != opposite:
            self.next_direction = direction

    def step(self):
        self.direction = self.next_direction
        head = self.head()
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])
        self.positions.insert(0, new_head)
        if self.pending_growth > 0:
            self.pending_growth -= 1
        else:
            self.positions.pop()

    def grow(self, amount=1):
        self.pending_growth += amount

    def hits_self(self):
        return self.head() in self.positions[1:]
