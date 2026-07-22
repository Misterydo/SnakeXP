"""Simple keyboard menu."""

import pygame


class Menu(object):
    def __init__(self, items):
        self.items = items
        self.selected_index = 0

    def handle_key(self, key):
        if key == pygame.K_UP:
            self.selected_index = (self.selected_index - 1) % len(self.items)
        elif key == pygame.K_DOWN:
            self.selected_index = (self.selected_index + 1) % len(self.items)
        elif key == pygame.K_RETURN:
            return self.items[self.selected_index]
        return None
