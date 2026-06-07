from engine import entity
from engine.world import World
from engine.player import Player
from engine.physics import Physics
from engine.combat import Combat
from engine.projectile import Projectile
from engine.ai import AI
import math


class Game:
    def __init__(self):

        self.world = World()
        self.player = Player()
        self.game_over = False
        self.shoot_cooldown = 0.0
        self.state = "menu"
        self.level = 1
        self.world.game = self

    def update(self, commands, dt):

        if self.state != "playing":
            return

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

        for enemy in self.world.entities:
            AI.update_enemy(
                enemy,
                self.player,
                self.world,
                dt
            )

        Physics.update_projectiles(self.world, dt)

        self.world.entities = [
            e for e in self.world.entities
            if e.alive
        ]

        self.world.projectiles = [
            p for p in self.world.projectiles
            if p.alive
        ]

        alive_enemies = [
            e for e in self.world.entities
            if e.alive
        ]

        if len(alive_enemies) == 0:
            self.next_level()

        #testing enemy collision
     #   for e in self.world.entities:
#
 #           if not e.alive:
 #               continue
#
 #           dist = ((e.x - self.player.x)**2 + (e.y - self.player.y)**2) ** 0.5
#
 #           if dist < (e.radius + self.player.radius):
#
 #               Combat.damage(self.player, 1)

        if self.player.hp <= 0:
            self.state = "game_over"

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

    def next_level(self):

        self.level += 1

        print(f"Starting level {self.level}")