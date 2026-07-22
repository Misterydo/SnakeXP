"""Keyboard input helpers."""

import pygame

from src.engine.snake import UP, DOWN, LEFT, RIGHT


class InputHandler(object):
    def direction_from_key(self, key):
        if key in (pygame.K_UP, pygame.K_w):
            return UP
        if key in (pygame.K_DOWN, pygame.K_s):
            return DOWN
        if key in (pygame.K_LEFT, pygame.K_a):
            return LEFT
        if key in (pygame.K_RIGHT, pygame.K_d):
            return RIGHT
        return None
