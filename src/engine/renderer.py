"""Pygame rendering for SnakeXP."""

import pygame

COLOR_BG = (12, 16, 12)
COLOR_GRID = (24, 36, 24)
COLOR_WALL = (80, 80, 80)
COLOR_SNAKE_HEAD = (150, 255, 150)
COLOR_SNAKE_BODY = (70, 200, 70)
COLOR_FOOD = (220, 60, 60)
COLOR_TEXT = (210, 240, 210)
COLOR_SELECTED = (255, 255, 160)


class Renderer(object):
    def __init__(self, screen, screen_size, grid_size, cell_size):
        self.screen = screen
        self.screen_width = screen_size[0]
        self.screen_height = screen_size[1]
        self.grid_width = grid_size[0]
        self.grid_height = grid_size[1]
        self.cell_size = cell_size
        self.play_width = self.grid_width * self.cell_size
        self.play_height = self.grid_height * self.cell_size
        self.offset_x = int((self.screen_width - self.play_width) / 2)
        self.offset_y = int((self.screen_height - self.play_height) / 2) + 20
        self.font = pygame.font.Font(None, 24)
        self.big_font = pygame.font.Font(None, 42)

    def cell_rect(self, pos):
        return pygame.Rect(self.offset_x + pos[0] * self.cell_size,
                           self.offset_y + pos[1] * self.cell_size,
                           self.cell_size, self.cell_size)

    def draw_text_center(self, text, y, selected=False, big=False):
        font = self.big_font if big else self.font
        color = COLOR_SELECTED if selected else COLOR_TEXT
        image = font.render(text, True, color)
        rect = image.get_rect(center=(int(self.screen_width / 2), y))
        self.screen.blit(image, rect)

    def draw_menu(self, menu, save_data):
        self.screen.fill(COLOR_BG)
        self.draw_text_center("SnakeXP", 70, big=True)
        self.draw_text_center("High Score: " + str(save_data.get("high_score", 0)), 110)
        y = 165
        for index, item in enumerate(menu.items):
            self.draw_text_center(item, y, selected=(index == menu.selected_index))
            y += 32
        self.draw_text_center("Arrow keys + Enter. Esc quits.", 430)

    def draw_game(self, game_map, snake, food, skin):
        self.screen.fill(COLOR_BG)
        pygame.draw.rect(self.screen, (4, 8, 4),
                         pygame.Rect(self.offset_x, self.offset_y, self.play_width, self.play_height))
        for y in range(game_map.height):
            for x in range(game_map.width):
                rect = self.cell_rect((x, y))
                pygame.draw.rect(self.screen, COLOR_GRID, rect, 1)
        for wall in game_map.walls:
            pygame.draw.rect(self.screen, COLOR_WALL, self.cell_rect(wall))
        if food is not None:
            self.draw_sprite_or_rect(skin.get("food"), food, COLOR_FOOD)
        for index, part in enumerate(snake.positions):
            key = "head" if index == 0 else "body"
            color = COLOR_SNAKE_HEAD if index == 0 else COLOR_SNAKE_BODY
            self.draw_sprite_or_rect(skin.get(key), part, color)
        self.draw_scanlines()

    def draw_sprite_or_rect(self, sprite, pos, color):
        rect = self.cell_rect(pos)
        if sprite:
            self.screen.blit(sprite, rect)
        else:
            pygame.draw.rect(self.screen, color, rect.inflate(-2, -2))

    def draw_scanlines(self):
        for y in range(self.offset_y, self.offset_y + self.play_height, 4):
            pygame.draw.line(self.screen, (0, 0, 0), (self.offset_x, y),
                             (self.offset_x + self.play_width, y))

    def draw_game_over(self, score, high_score):
        self.screen.fill(COLOR_BG)
        self.draw_text_center("Game Over", 150, big=True)
        self.draw_text_center("Score: " + str(score), 210)
        self.draw_text_center("High Score: " + str(high_score), 245)
        self.draw_text_center("Space: retry   Enter: menu", 305)
