import pygame

class HUD:

    def __init__(self):

        self.font = pygame.font.SysFont(None, 36)

    def render(self, screen, game):

        hp_text = self.font.render(
            f"HP: {game.player.hp}",
            True,
            (255, 255, 255)
        )

        enemy_count = sum(
            1
            for e in game.world.entities
            if e.alive
        )

        enemy_text = self.font.render(
            f"Enemies: {enemy_count}",
            True,
            (255, 255, 255)
        )

        screen.blit(hp_text, (20, 20))
        screen.blit(enemy_text, (20, 60))

        if game.game_over:

            game_over_text = self.font.render(
                "GAME OVER",
                True,
                (255, 0, 0)
            )

            rect = game_over_text.get_rect(
                center = (
                    screen.get_width() // 2,
                    screen.get_height() // 2
                )
            )

            screen.blit(game_over_text, rect)