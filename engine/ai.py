import math

from engine.combat import Combat

class AI:

    @staticmethod
    def update_enemy(enemy, player, world, dt):

        if not enemy.alive:
            return

        dx = player.x - enemy.x
        dy = player.y-enemy.y

        distance = math.sqrt(dx * dx + dy * dy)

        #attack
        enemy.attack_cooldown -= dt

        #contact damage (has highest priority)
        if distance < (enemy.radius + player.radius):

            if enemy.attack_cooldown <= 0:

                Combat.damage(player, enemy.damage)

                enemy.attack_cooldown = 1.0

            return

        #Vision Check
        if not AI.has_line_of_sight(enemy, player, world):
            return

        #move enemy towards player
        if distance > 0.001:

            dx /= distance
            dy /= distance

            new_x = enemy.x + dx * enemy.move_speed * dt
            new_y = enemy.y + dy * enemy.move_speed * dt

            if not world.is_wall(new_x, enemy.y):
                enemy.x = new_x

            if not world.is_wall(enemy.x, new_y):
                enemy.y = new_y

    @staticmethod
    def has_line_of_sight(enemy, player, world):

        dx = player.x - enemy.x
        dy = player.y - enemy.y

        distance = math.sqrt(dx * dx + dy * dy)

        if distance > enemy.vision_range:
            return False

        step_size = 0.05

        steps = int(distance / step_size)

        for i in range(steps):

            t = i / max(steps, 1)

            x = enemy.x + dx * t
            y = enemy.y + dy * t

            if world.is_wall(x, y):
                return False

        return True