import math

from engine.combat import Combat
from engine.projectile import Projectile

class AI:

    @staticmethod
    def update_enemy(enemy, player, world, dt):

        if not enemy.alive:
            return

        enemy.contact_cooldown -= dt
        enemy.ranged_cooldown -= dt
       # print(f" contact_cooldown: {enemy.contact_cooldown}")
       # print(f"dt: {dt}")

        dx = player.x - enemy.x
        dy = player.y-enemy.y

        distance = math.sqrt(dx * dx + dy * dy)

        #contact damage (has highest priority)
        if distance < (enemy.radius + player.radius):

            if enemy.contact_cooldown <= 0:
                enemy.contact_cooldown = enemy.contact_interval

                Combat.damage(player, enemy.damage)

            return

        #Vision Check
        if not AI.has_line_of_sight(enemy, player, world):
            return

        #chase
        if distance > enemy.attack_range:
            AI.move_toward(enemy, player, world, dt)

        else:
            AI.strafe(enemy, player, world, dt)
            AI.try_attack(enemy,player,world)

    @staticmethod
    def move_toward(enemy, player, world, dt):
        dx = player.x - enemy.x
        dy = player.y - enemy.y

        dist = math.sqrt(dx * dx + dy * dy)
        if dist == 0:
            return

        dx /= dist
        dy /= dist

        speed = enemy.move_speed * dt

        new_x = enemy.x + dx * speed
        new_y = enemy.y + dy * speed

        if not world.is_wall(new_x, enemy.y):
            enemy.x = new_x
        if not world.is_wall(enemy.x, new_y):
            enemy.y = new_y

    @staticmethod
    def strafe(enemy, player, world, dt):

        enemy.strafe_timer -= dt

        # change direction occasionally
        if enemy.strafe_timer <= 0:
            enemy.strafe_dir *= -1
            enemy.strafe_timer = 1.5

        # perpendicular direction
        dx = player.x - enemy.x
        dy = player.y - enemy.y

        dist = math.sqrt(dx * dx + dy * dy)
        if dist == 0:
            return

        dx /= dist
        dy /= dist

        # perpendicular vector (strafe)
        sx = -dy * enemy.strafe_dir
        sy = dx * enemy.strafe_dir

        speed = enemy.move_speed * 0.7 * dt

        new_x = enemy.x + sx * speed
        new_y = enemy.y + sy * speed

        blocked_x = world.is_wall(new_x, enemy.y)
        blocked_y = world.is_wall(enemy.x, new_y)

        # 🔥 if fully blocked → reverse direction immediately
        if blocked_x and blocked_y:
            enemy.strafe_dir *= -1
            return

        if not blocked_x:
            enemy.x = new_x

        if not blocked_y:
            enemy.y = new_y

    #shoot player
    @staticmethod
    def try_attack(enemy, player, world):

        if enemy.ranged_cooldown > 0:
            return

        dx = player.x - enemy.x
        dy = player.y - enemy.y

        dist = math.sqrt(dx * dx + dy * dy)
        if dist == 0:
            return

        dx /= dist
        dy /= dist

        projectile = Projectile(
            enemy.x,
            enemy.y,
            dx,
            dy,
            owner=enemy
        )

        world.projectiles.append(projectile)

        enemy.ranged_cooldown = 1.5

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