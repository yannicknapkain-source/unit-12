from pathlib import Path


class Settings:
    def __init__(self):
        self.name = "Alien Invasion"
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60

        # Asset paths
        base = Path.cwd() / "Assets"
        self.bg_file = base / "images" / "Starbasesnow.png"
        self.ship_file = base / "images" / "ship2(no bg).png"
        self.bullet_file = base / "images" / "laserBlast.png"
        self.laser_sound = base / "sound" / "laser.mp3"

        # Ship settings
        self.ship_speed = 5
        self.ship_w = 60
        self.ship_h = 60

        # Bullet settings
        self.bullet_speed = 7
        self.bullet_w = 5
        self.bullet_h = 20
        self.bullet_amount = 5
