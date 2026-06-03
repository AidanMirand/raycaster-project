import pygame

class MouseLook:

    def __init__(self):

        self.sensitivity = 0.002

    def get_delta(self):

        dx, dy = pygame.mouse.get_rel()
        return dx * self.sensitivity

