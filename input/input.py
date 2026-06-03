import pygame

class InputState:
    def __init__(self):

        self.forward = 0
        self.strafe = 0
        self.turn = 0
        self.shoot = False

def get_input():

    keys = pygame.key.get_pressed()

    input_state = InputState()

    #forward/back
    if keys[pygame.K_w]:
        input_state.forward += 1
    if keys[pygame.K_s]:
        input_state.forward -= 1

     # strafe
    if keys[pygame.K_d]:
        input_state.strafe += 1
    if keys[pygame.K_a]:
        input_state.strafe -= 1

    return input_state