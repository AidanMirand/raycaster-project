from engine.entity import Entity
import random

class Enemy(Entity):

    def __init__(self, x, y):

        super().__init__(x, y, radius=0.25)

        self.hp = 2
        self.damage = 1
        self.move_speed = 1.5

        self.contact_cooldown = 0
        self.contact_interval = 1.0

        self.ranged_cooldown = 0.0
        self.ranged_interval = 1.5

        self.vision_range = 8.0

        self.state = "chase"
        self.strafe_dir = random.choice([-1, 1])
        self.strafe_timer = 0.0

        self.attack_range = 3.5

