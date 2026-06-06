import pygame

class Menu:

    def __init__(self):

        self.font = pygame.font.SysFont(None, 48)

    def render(self, screen, game):

        screen.fill((0,0,0))

        if game.state == "menu":

           text = self.font.render(
               "PRESS ENTER TO START",
               True,
               (255, 255, 255)
           )

        elif game.state == "game_over":

            text = self.font.render(
                "GAME OVER - PRESS ENTER",
                True,
                (255, 50, 50)
            )

        rect = text.get_rect(
            center=(screen.get_width() // 2, screen.get_height() // 2)
        )
        screen.blit(text, rect)