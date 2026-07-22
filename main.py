"""SnakeXP entry point.

Designed for Python 3.4 and Pygame 1.9.6 on Windows XP.
"""
from __future__ import print_function

import os
import sys

import pygame

from src.engine.input_handler import InputHandler
from src.engine.map import GameMap
from src.engine.renderer import Renderer
from src.engine.save_manager import SaveManager
from src.engine.snake import Snake
from src.game.achievements import AchievementManager
from src.game.score import Score
from src.skins.skin_loader import SkinLoader
from src.ui.menu import Menu
from src.ui.hud import HUD

STATE_MENU = "MENU"
STATE_PLAYING = "PLAYING"
STATE_GAME_OVER = "GAME_OVER"
STATE_MINIGAME = "MINIGAME"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREEN_SIZE = (640, 480)
GRID_SIZE = (30, 20)
CELL_SIZE = 16
TICKS_PER_SECOND = 10


class SnakeXPGame(object):
    """Small state-driven game shell for SnakeXP."""

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("SnakeXP")
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = STATE_MENU

        self.save_manager = SaveManager(os.path.join(BASE_DIR, "data"))
        self.save_data = self.save_manager.load_save()
        self.achievement_manager = AchievementManager(
            os.path.join(BASE_DIR, "data", "achievements.json")
        )
        self.skin_loader = SkinLoader(os.path.join(BASE_DIR, "assets", "skins"))
        self.skins = self.skin_loader.load_skins()
        self.active_skin = self.skin_loader.get_skin("classic")

        self.game_map = GameMap(GRID_SIZE[0], GRID_SIZE[1])
        self.game_map.load_from_file(os.path.join(BASE_DIR, "assets", "maps", "classic.txt"))
        self.renderer = Renderer(self.screen, SCREEN_SIZE, GRID_SIZE, CELL_SIZE)
        self.input_handler = InputHandler()
        self.menu = Menu(["Start Game", "Skins", "Maps", "Minigames", "Achievements", "Options", "Quit"])
        self.hud = HUD()
        self.snake = None
        self.food = None
        self.score = Score()
        self.move_timer = 0
        self.tick_ms = int(1000 / TICKS_PER_SECOND)
        self.game_start_ticks = 0

    def new_game(self):
        """Reset all play-session state."""
        self.snake = Snake((GRID_SIZE[0] // 2, GRID_SIZE[1] // 2), initial_length=3)
        self.score.reset()
        self.food = self.game_map.spawn_food(self.snake.positions)
        self.move_timer = 0
        self.game_start_ticks = pygame.time.get_ticks()
        self.state = STATE_PLAYING

    def end_game(self):
        elapsed_seconds = int((pygame.time.get_ticks() - self.game_start_ticks) / 1000)
        self.save_data["games_played"] = self.save_data.get("games_played", 0) + 1
        self.save_data["coins"] = self.save_data.get("coins", 0) + self.score.value
        self.save_data["xp"] = self.save_data.get("xp", 0) + self.score.value
        if self.score.value > self.save_data.get("high_score", 0):
            self.save_data["high_score"] = self.score.value
        self.save_manager.save(self.save_data)
        self.achievement_manager.update_after_game(self.score.value, elapsed_seconds)
        self.state = STATE_GAME_OVER

    def handle_menu_action(self, action):
        if action == "Start Game":
            self.new_game()
        elif action == "Quit":
            self.running = False

    def update_playing(self, elapsed_ms):
        self.move_timer += elapsed_ms
        while self.move_timer >= self.tick_ms:
            self.move_timer -= self.tick_ms
            self.snake.step()
            head = self.snake.head()
            if self.game_map.is_wall(head) or self.snake.hits_self():
                self.end_game()
                return
            if head == self.food:
                self.snake.grow()
                self.score.set_from_length(len(self.snake.positions), self.snake.initial_length)
                self.achievement_manager.add_food(1)
                self.food = self.game_map.spawn_food(self.snake.positions)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state == STATE_PLAYING:
                        self.state = STATE_MENU
                    else:
                        self.running = False
                if self.state == STATE_MENU:
                    action = self.menu.handle_key(event.key)
                    if action:
                        self.handle_menu_action(action)
                elif self.state == STATE_PLAYING:
                    direction = self.input_handler.direction_from_key(event.key)
                    if direction:
                        self.snake.set_direction(direction)
                elif self.state == STATE_GAME_OVER:
                    if event.key == pygame.K_RETURN:
                        self.state = STATE_MENU
                    elif event.key == pygame.K_SPACE:
                        self.new_game()

    def draw(self):
        if self.state == STATE_MENU:
            self.renderer.draw_menu(self.menu, self.save_data)
        elif self.state == STATE_PLAYING:
            self.renderer.draw_game(self.game_map, self.snake, self.food, self.active_skin)
            self.hud.draw(self.screen, self.score.value, self.save_data.get("high_score", 0))
        elif self.state == STATE_GAME_OVER:
            self.renderer.draw_game_over(self.score.value, self.save_data.get("high_score", 0))
        elif self.state == STATE_MINIGAME:
            self.renderer.draw_text_center("Minigames coming soon", 240)
        pygame.display.flip()

    def run(self):
        while self.running:
            elapsed_ms = self.clock.tick(60)
            self.handle_events()
            if self.state == STATE_PLAYING:
                self.update_playing(elapsed_ms)
            self.draw()
        pygame.quit()


def main():
    game = SnakeXPGame()
    game.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
