import pygame
from bullet import Bullet


class Arsenal:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        self.bullets = pygame.sprite.Group()

    def fire_bullet(self, x, y):
        """Create a bullet if limit not reached."""
        if len(self.bullets) < self.settings.bullet_amount:
            bullet = Bullet(self.game, x, y)
            self.bullets.add(bullet)
            return True
        return False

    def update_arsenal(self):
        self.bullets.update()
        # Remove off–screen bullets
        for bullet in list(self.bullets):
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def draw(self):
        for bullet in self.bullets:
            bullet.draw_bullet()
