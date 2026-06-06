from engine.entity import Entity

class Enemy(Entity):

    def __init__(self, x, y):

        super().__init__(x, y, radius=0.25)

        self.hp = 2
        self.damage = 1
        self.move_speed = 1.5
        self.attack_cooldown = 0.0
        self.vision_range = 8.0

