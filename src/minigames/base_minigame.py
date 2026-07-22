"""Base class for future lightweight minigames."""


class BaseMinigame(object):
    name = "Base Minigame"

    def handle_event(self, event):
        pass

    def update(self, elapsed_ms):
        pass

    def draw(self, screen):
        pass
