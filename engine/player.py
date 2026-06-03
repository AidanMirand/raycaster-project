import pygame
import math

from settings import TILE_SIZE
from engine.map import WORLD_MAP

class Player:
    def __init__(self):
        self.x = 150
        self.y = 150
        self.angle = 0

        self.move_speed = 3
        self.turn_speed= 0.05

        self.radius = 10

    def wall_collision(self, x, y):
        map_x = int(x // TILE_SIZE)
        map_y = int(y // TILE_SIZE)

        return WORLD_MAP[map_y][map_x] == 1

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.angle -= self.turn_speed

        if keys[pygame.K_RIGHT]:
            self.angle += self.turn_speed

        dx = 0
        dy = 0

        if keys[pygame.K_w]:
            dx += math.cos(self.angle) * self.move_speed
            dy += math.sin(self.angle) * self.move_speed

        if keys[pygame.K_s]:
            dx -= math.cos(self.angle) * self.move_speed
            dy -= math.sin(self.angle) * self.move_speed

        new_x = self.x + dx
        new_y = self.y + dy

        if not self.wall_collision(new_x, self.y):
            self.x = new_x

        if not self.wall_collision(self.x, new_y):
            self.y = new_y