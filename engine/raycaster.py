import math
import pygame

from settings import *
from engine.map import WORLD_MAP

FOV = math.pi / 3
HALF_FOV = FOV / 2

NUM_RAYS = 300
MAX_DEPTH = 20

SCALE = HALF_WIDTH / NUM_RAYS

#DDA raycasting
def cast_ray(screen, player):

    start_angle = player.angle - HALF_FOV

    for ray in range(NUM_RAYS):

        ray_angle = start_angle + ray * (FOV / NUM_RAYS)

        sin_a = math.sin(ray_angle)
        cos_a = math.cos(ray_angle)

        map_x = int(player.x // TILE_SIZE)
        map_y = int(player.y // TILE_SIZE)

        delta_dist_x = abs(1 / cos_a) if cos_a != 0 else 1e30
        delta_dist_y = abs(1 / sin_a) if sin_a != 0 else 1e30

        step_x = 1 if cos_a > 0 else -1
        step_y = 1 if sin_a > 0 else -1

        side_dist_x = (
            (map_x + 1) * TILE_SIZE - player.x if step_x > 0
            else player.x - map_x * TILE_SIZE
        ) / (abs(cos_a) * TILE_SIZE + 1e-6)

        side_dist_y = (
            (map_y + 1) * TILE_SIZE - player.y if step_y > 0
            else player.y - map_y * TILE_SIZE
        ) / (abs(sin_a) * TILE_SIZE + 1e-6)

        hit = False
        side = 0
        distance = 0

        #main DDA Loop
        for _ in range(MAX_DEPTH):

            if side_dist_x < side_dist_y:
                side_dist_x += delta_dist_x
                map_x += step_x
                side = 0
            else:
                side_dist_y += delta_dist_y
                map_y += step_y
                side = 1

            if (
                0 <= map_x < len(WORLD_MAP[0]) and
                0 <= map_y < len(WORLD_MAP) and
                WORLD_MAP[map_y][map_x] == 1
            ):
                hit = True
                break

        if not hit:
            continue

        #Distance
        if side == 0:
            distance = (map_x - player.x / TILE_SIZE + (1 - step_x) / 2) / (cos_a + 1e-6)
        else:
            distance = (map_y - player.y / TILE_SIZE + (1 - step_y) / 2) / (sin_a + 1e-6)

        distance = abs(distance * TILE_SIZE)

        #Fish-Eye fix
        corrected = distance * math.cos(player.angle - ray_angle)
        corrected = max(corrected, 0.0001)

        #wall height
        wall_height = 50000 / corrected
        wall_height = min(wall_height, HEIGHT)

        wall_x = HALF_WIDTH + ray * SCALE

        color = 200 if side == 0 else 160

        pygame.draw.rect(
            screen,
            (color, color, color),
            (
                wall_x,
                HEIGHT / 2 - wall_height / 2,
                SCALE + 1,
                wall_height
            )
        )

        #DEBUG 2D RAY (remove later)
        pygame.draw.line(
            screen,
            (255, 255, 0),
            (player.x, player.y),
            (
                player.x + cos_a * 20,
                player.y + sin_a * 20
            ),
            1
        )