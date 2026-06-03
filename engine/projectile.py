from engine.entity import Entity

class Projectile(Entity):

    def __init__(self, x, y, dx, dy, owner):

        super().__init__(x, y, radius=0.1)

        self.dx = dx
        self.dy = dy

        self.speed = 8.0
        self.owner = owner
        self.damage = 1
