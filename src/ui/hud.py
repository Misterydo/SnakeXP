"""Heads-up display."""

import pygame


class HUD(object):
    def __init__(self):
        self.font = pygame.font.Font(None, 24)

    def draw(self, screen, score, high_score):
        text = "Score: " + str(score) + "   High: " + str(high_score)
        image = self.font.render(text, True, (210, 240, 210))
        screen.blit(image, (20, 12))
