from engine.world import World
from engine.player import Player
from engine.physics import Physics
from engine.combat import Combat
from engine.projectile import Projectile
import math


class Game:
    def __init__(self):

        self.world = World()
        self.player = Player()

        self.shoot_cooldown = 0.0

    def update(self, commands, dt):

        Physics.move_player(
            self.player,
            self.world,
            commands.forward,
            commands.strafe,
            dt
        )

        self.player.angle += commands.turn * self.player.turn_speed

        # cooldown
        self.shoot_cooldown -= dt

        if commands.shoot and self.shoot_cooldown <= 0:
            self.spawn_projectile()
            self.shoot_cooldown = 0.3

        Physics.update_projectiles(self.world, dt)

        #testing enemy collision
        for e in self.world.entities:

            if not e.alive:
                continue

            dist = ((e.x - self.player.x)**2 + (e.y - self.player.y)**2) ** 0.5

            if dist < (e.radius + self.player.radius):

                Combat.damage(self.player, 1)

                #knock enemy out temporarily
                Combat.damage(e, 1)

    def spawn_projectile(self):

        dx = math.cos(self.player.angle)
        dy = math.sin(self.player.angle)

        p = Projectile(
            self.player.x,
            self.player.y,
            dx,
            dy,
            owner=self.player
        )

        self.world.projectiles.append(p)