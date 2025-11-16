import pygame
from pathlib import Path
from pygame.sprite import Sprite

##############################################
# SETTINGS
##############################################
class Settings:
    def __init__(self):
        self.name = "Alien Invasion"
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60

        # Asset paths
        self.bg_file = Path.cwd() / "Assets" / "images" / "Starbasesnow.png"
        self.ship_file = Path.cwd() / "Assets" / "images" / "ship2(no bg).png"
        self.bullet_file = Path.cwd() / "Assets" / "images" / "laserBlast.png"
        self.laser_sound = Path.cwd() / "Assets" / "sound" / "laser.mp3"

        # Ship settings
        self.ship_h = 40
        self.ship_w = 60
        self.ship_speed = 5

        # Bullet settings
        self.bullet_speed = 7
        self.bullet_w = 25
        self.bullet_h = 80
        self.bullet_amount = 5
        

##############################################
# BULLET
##############################################
class Bullet(Sprite):
    def __init__(self, game, y, x):
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings

        # Load & scale bullet
        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(self.image, (self.settings.bullet_w, self.settings.bullet_h))

        # Rotate so it's horizontal (parallel to X-axis)
        self.image = pygame.transform.rotate(self.image, -90)

        self.rect = self.image.get_rect()
        self.rect.centery = y
        self.rect.left = x   # Bullet starts at ship nose

        self.x = float(self.rect.x)

    def update(self):
        self.x += self.settings.bullet_speed
        self.rect.x = self.x

    def draw_bullet(self):
        self.screen.blit(self.image, self.rect)


##############################################
# ARSENAL
##############################################
class Arsenal:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        self.bullets = pygame.sprite.Group()

    def fire_bullet(self, y, x):
        if len(self.bullets) < self.settings.bullet_amount:
            bullet = Bullet(self.game, y, x)
            self.bullets.add(bullet)

    def update_arsenal(self):
        self.bullets.update()

        # Remove bullets that leave the screen
        for bullet in list(self.bullets):
            if bullet.rect.left > self.game.settings.screen_w:
                self.bullets.remove(bullet)

    def draw(self):
        for bullet in self.bullets:
            bullet.draw_bullet()


##############################################
# SHIP
##############################################
class Ship:
    def __init__(self, game, arsenal):
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()
        self.arsenal = arsenal

        # Load & scale ship
        self.image = pygame.image.load(self.settings.ship_file)
        self.image = pygame.transform.scale(self.image, (self.settings.ship_w, self.settings.ship_h))

        # Rotate so it faces RIGHT (horizontal)
        # Original faces up → rotate -90 degrees
        self.image = pygame.transform.rotate(self.image, -90)

        self.rect = self.image.get_rect()
        self.rect.midleft = self.boundaries.midleft

        self.y = float(self.rect.y)

        # Movement flags
        self.moving_up = False
        self.moving_down = False

    def update(self):
        temp_speed = self.settings.ship_speed

        if self.moving_up and self.rect.top > 0:
            self.y -= temp_speed
        if self.moving_down and self.rect.bottom < self.boundaries.bottom:
            self.y += temp_speed

        self.rect.y = self.y
        self.arsenal.update_arsenal()

    def draw(self):
        self.arsenal.draw()
        self.screen.blit(self.image, self.rect)

    def fire(self):
        nose_x = self.rect.right
        nose_y = self.rect.centery
        self.arsenal.fire_bullet(nose_y, nose_x)


##############################################
# MAIN GAME 
##############################################

class AlienInvasion:
    def __init__(self):
        pygame.init()

        # 🔊 Initialize sound system
        pygame.mixer.init()

        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
        )
        pygame.display.set_caption(self.settings.name)

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(
            self.bg,
            (self.settings.screen_w, self.settings.screen_h)
        )

        # 🔊 Load laser sound
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)

        self.clock = pygame.time.Clock()

        self.arsenal = Arsenal(self)
        self.ship = Ship(self, self.arsenal)

    def run_game(self):
        while True:
            self._check_events()
            self.ship.update()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.ship.moving_up = True
                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = True

                elif event.key == pygame.K_SPACE:
                    self.ship.fire()
                    self.laser_sound.play()   # 🔊 PLAY SOUND HERE

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    self.ship.moving_up = False
                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = False

    def _update_screen(self):
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        pygame.display.flip()

if __name__ == "__main__":
    AlienInvasion().run_game()