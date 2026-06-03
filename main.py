import pygame
import math

from settings import *
from engine.player import Player
from engine.map import WORLD_MAP
from engine.raycaster import cast_ray

NUM_RAYS = 120
FOV = math.pi / 3
HALF_FOV = FOV / 2
MAX_DEPTH = 500

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Raycaster")

clock = pygame.time.Clock()

player = Player()

running = True

while running:
    dt = clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player.update()

    screen.fill(BLACK)

    pygame.draw.line(
        screen,
        WHITE,
        (HALF_WIDTH, 0),
        (HALF_WIDTH, HEIGHT),
        2
    )

    def cast_rays(screen, player):
        start_angle = player.angle - HALF_FOV

        for ray in range(NUM_RAYS):

            ray_angle = start_angle + ray * (FOV / NUM_RAYS)

            sin_a = math.sin(ray_angle)
            cos_a = math.cos(ray_angle)

            for depth in range(MAX_DEPTH):

                x = player.x + cos_a * depth
                y = player.y + sin_a * depth

                map_x = int(x // TILE_SIZE)
                map_y = int(y // TILE_SIZE)

                if WORLD_MAP[map_x][map_y] == 1:
                    pygame.draw.line(
                        screen,
                        (255, 255, 0),
                        (player.x, player.y),
                        (x, y),
                        1

                    )
                    break

    # Draw map
    for row, tiles in enumerate(WORLD_MAP):
        for col, tile in enumerate(tiles):

            color = WHITE if tile == 1 else GRAY

            pygame.draw.rect(
                screen,
                color,
                (
                    col * TILE_SIZE,
                    row * TILE_SIZE,
                    TILE_SIZE,
                    TILE_SIZE
                ),
                1
            )
            cast_rays(screen, player)

    cast_ray(screen, player)

    # Draw player
    pygame.draw.circle(
        screen,
        RED,
        (int(player.x), int(player.y)),
        8
    )

    # Draw facing direction
    end_x = player.x + math.cos(player.angle) * 30
    end_y = player.y + math.sin(player.angle) * 30

    pygame.draw.line(
        screen,
        RED,
        (player.x, player.y),
        (end_x, end_y),
        3
    )

    pygame.display.flip()

pygame.quit()