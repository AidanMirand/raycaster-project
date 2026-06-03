from engine.entity import Entity

class Enemy(Entity):

    def __init__(self, x, y):

        super().__init__(x, y, radius=0.25)

        self.hp = 2
        self.damage = 1
