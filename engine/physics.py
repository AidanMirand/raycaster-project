import math
from engine.combat import Combat
from engine.player import Player
from engine.enemy import Enemy

class Physics:

    @staticmethod
    def move_player(player, world, forward, strafe, dt):

        dx = (
            math.cos(player.angle) * forward
            + math.cos(player.angle + math.pi / 2) * strafe
        )

        dy = (
            math.sin(player.angle) * forward
            + math.sin(player.angle + math.pi / 2) * strafe
        )

        speed = player.move_speed * dt

        new_x = player.x + dx * speed
        new_y = player.y + dy * speed

        #collision x
        if not Physics.collides(world, new_x, player.y, player.radius):
            player.x = new_x

        #collision y
        if not Physics.collides(world, player.x, new_y, player.radius):
            player.y = new_y

    @staticmethod
    def collides(world, x, y, radius):
        points = [
            (x - radius, y - radius),
            (x + radius, y - radius),
            (x - radius, y + radius),
            (x + radius, y + radius),
        ]

        for px, py in points:
            if world.is_wall(px, py):
                return True

        return False

    @staticmethod
    def update_projectiles(world, dt):

        for p in world.projectiles:

            if not p.alive:
                continue

            p.x += p.dx * p.speed * dt
            p.y += p.dy * p.speed * dt

            # wall hit
            if world.is_wall(p.x, p.y):
                p.alive = False
                continue

            if isinstance(p.owner, Player):
                for e in world.entities:

                    if not e.alive:
                        continue

                    if p.owner == e:
                        continue

                    dist = ((e.x - p.x)**2 + (e.y - p.y)**2) ** 0.5

                    if dist < (e.radius + p.radius):
                        Combat.damage(e, p.damage)
                        p.alive = False
                        break

            elif isinstance(p.owner, Enemy):

                dist = (
                (world.game.player.x - p.x)**2 +
                (world.game.player.y - p.y)**2
                ) ** 0.5

                if dist < (
                    world.game.player.radius + p.radius
                ):

                    Combat.damage(
                        world.game.player,
                        p.damage
                    )

                    p.alive = False