from engine.enemy import Enemy

class World:
    def __init__(self):
        self.map = [
            [1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,1],
            [1,0,0,1,1,0,0,1],
            [1,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1],
        ]

        #simple testing
        self.entities = []
        self.projectiles = []
        self.entities.append(Enemy(5.5, 5.5))

    def is_wall(self, x, y):

        tile_x = int(x)
        tile_y = int(y)

        if (
            tile_x < 0
            or tile_y < 0
            or tile_y >= len(self.map)
            or tile_x >= len(self.map[0])
        ):
            return True

        return self.map[tile_y][tile_x] == 1