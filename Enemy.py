import random
import arcade


class Enemy(arcade.Sprite):
    def __init__(self, w, h):
        super().__init__("big_981435a5605d229da69beff53b68cb2180a6522e.jpg")
        self.center_x = random.randint(0, w)
        self.center_y = h + 24
        self.angle = 180
        self.width = 48
        self.height = 48
        self.speed = 2

    def move(self):
        self.center_y -= self.speed