import math
import pygame

from renderer.camera import Camera


class Raycaster:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.half_height = height // 2

    def draw_sprite(self, screen, player, x, y, color, radius_scale=1.0):

        dx = x - player.x
        dy = y - player.y

        distance = (dx * dx + dy * dy) ** 0.5

        angle = math.atan2(dy, dx)

        rel_angle = angle - player.angle

        while rel_angle > math.pi:
            rel_angle -= 2 * math.pi
        while rel_angle < -math.pi:
            rel_angle += 2 * math.pi

        if abs(rel_angle) > Camera.FOV / 2:
            return

        screen_x = (rel_angle + Camera.FOV / 2) / Camera.FOV * self.width

        size = (self.height / (distance + 0.0001)) * radius_scale

        ray_index = int((screen_x / self.width) * Camera.NUM_RAYS)

        if 0 <= ray_index < len(self.depth_buffer):
            if distance > self.depth_buffer[ray_index]:
                return  # behind wall

        pygame.draw.rect(
            screen,
            color,
            (
                screen_x - size / 4,
                self.half_height - size / 2,
                size / 2,
                size
            )
        )

    def render(self, screen, world, player):

        self.draw_background(screen)

        self.cast_rays(screen, world, player)

        self.render_sprites(screen, world, player)

    def draw_background(self, screen):

        ceiling_color = (70, 70, 70)
        floor_color = (30, 30, 30)

        pygame.draw.rect(
            screen,
            ceiling_color,
            (0, 0, self.width, self.half_height)
        )

        pygame.draw.rect(
            screen,
            floor_color,
            (0, self.half_height, self.width, self.half_height)
        )

    def cast_rays(self, screen, world, player):

        ray_angle = player.angle - Camera.FOV / 2

        ray_width = self.width / Camera.NUM_RAYS

        self.depth_buffer = []

        for ray in range(Camera.NUM_RAYS):

            distance = self.cast_single_ray(
                world,
                player.x,
                player.y,
                ray_angle
            )

            corrected_distance = distance * math.cos(ray_angle - player.angle)
            corrected_distance = max(corrected_distance, 0.0001)

            self.depth_buffer.append(corrected_distance)

            wall_height = int(
                self.height / corrected_distance
            )

            wall_top = self.half_height - wall_height // 2

            pygame.draw.rect(
                screen,
                (200, 200, 200),
                (
                    ray * ray_width,
                    wall_top,
                    ray_width + 1,
                    wall_height
                )
            )

            ray_angle += Camera.FOV / Camera.NUM_RAYS

    def cast_single_ray(self, world, start_x, start_y, angle):

        sin_a = math.sin(angle)
        cos_a = math.cos(angle)

        depth = 0

        while depth < Camera.MAX_DEPTH:

            depth += 0.02

            x = start_x + cos_a * depth
            y = start_y + sin_a * depth

            if world.is_wall(x, y):
                return depth

        return Camera.MAX_DEPTH

    def render_sprites(self, screen, world, player):

        for e in world.entities:

            if not e.alive:
                continue

            dx = e.x - player.x
            dy = e.y - player.y

            angle = math.atan2(dy, dx)

            #difference in angle
            rel_angle = angle - player.angle

            #normalization
            while rel_angle > math.pi:
                rel_angle -= 2 * math.pi
            while rel_angle < -math.pi:
                rel_angle += 2 * math.pi

            #ignore behind player
            if abs(rel_angle) > Camera.FOV / 2:
                continue

            distance = math.sqrt(dx*dx + dy*dy)

            #sprite projection
            size = self.height / (distance + 0.0001)

            screen_x = (rel_angle + Camera.FOV/2) / Camera.FOV * self.width

            ray_index = int((screen_x / self.width) * Camera.NUM_RAYS)

            #Depth check
            if 0 <= ray_index < len(self.depth_buffer):
                if distance > self.depth_buffer[ray_index]:
                    continue

            self.draw_sprite(
                screen,
                player,
                e.x,
                e.y,
                color=(255, 0, 0),
                radius_scale=1.0
            )

        for p in world.projectiles:

            if not p.alive:
                continue

            self.draw_sprite(
                screen,
                player,
                p.x,
                p.y,
                color=(255, 255, 0),
                radius_scale=0.5
            )

