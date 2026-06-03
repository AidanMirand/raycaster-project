import math
from engine.entity import Entity

class Player(Entity):

    def __init__(self):

        super().__init__(3.5, 3.5, radius=0.25)

        self.angle = 0.0

        self.hp = 3

        self.move_speed = 3.0
        self.turn_speed = 3.0