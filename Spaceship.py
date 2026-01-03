import arcade
from Bullet import Bullet



class Spaceship(arcade.Sprite):
    def __init__(self, w, name):
        super().__init__("big_981435a5605d229da69beff53b68cb2180a6522e.jpg")
        self.center_x = w // 2
        self.center_y = 80
        self.change_x = 0
        self.change_y = 0
        self.width = 48
        self.height = 48
        self.name = name
        self.speed = 4
        self.Game_width = w
        self.bullet_list = []


    def move(self):
        if self.change_x == -1:
            if self.center_x > 0:
                self.center_x -= self.speed
        
        elif self.change_x == 1:
            if self.center_x < self.game_width:
                self.center_x += self.speed


    def fire(self):
        new_bullet = Bullet(self)
        self.bullet_list.append(new_bullet)




