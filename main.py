import pygame

from engine.game import Game
from input.input import get_input
from input.mouse import MouseLook
from renderer.raycaster import Raycaster
from ui.hud import HUD
from ui.menu import Menu

WIDTH = 1200
HEIGHT = 720

pygame.init()

pygame.mouse.set_visible(False)
pygame.event.set_grab(True)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

game = Game()
renderer = Raycaster(WIDTH, HEIGHT)
menu = Menu()
hud = HUD()
mouse = MouseLook()

running = True

while running:

    dt = clock.tick(60) / 1000

    commands = get_input()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if game.state in ["menu", "game_over"]:
                    game.__init__()  # reset game cleanly
                    game.state = "playing"

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1: #this is left click
                commands.shoot = True

    #mouse controlas
    commands.turn = mouse.get_delta()

    screen.fill((0, 0, 0))
    
    #updates game
    if game.state == "playing":

        game.update(commands, dt)

        renderer.render(screen, game.world, game.player)

        hud.render(screen, game)
    else:

        menu.render(screen, game)


    pygame.display.flip()

pygame.quit()