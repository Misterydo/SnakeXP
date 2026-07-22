"""Score helpers."""


class Score(object):
    def __init__(self):
        self.value = 0

    def reset(self):
        self.value = 0

    def set_from_length(self, length, initial_length):
        self.value = max(0, length - initial_length)
