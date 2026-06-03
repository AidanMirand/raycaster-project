import math


class Camera:
    FOV = math.radians(60)

    NUM_RAYS = 320

    MAX_DEPTH = 20

    WALL_HEIGHT = 1.0