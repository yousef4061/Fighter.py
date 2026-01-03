import random
import arcade
from Spaceship import Spaceship
from Enemy import Enemy

class Game(arcade.Window):
    def __init__(self):
        super().__init__(width=600, height=800, title="Interstellar Game 2023")
        arcade.set_background_color(arcade.color.BITTER_LEMON)
        self.background = arcade.load_texture("big_981435a5605d229da69beff53b68cb2180a6522e.jpg")
        self.me = Spaceship(self.width, "yosef")
        self.enemy_list = []
        
        # سیستم جون (3 قلب)
        self.lives = 3
        self.heart_texture = arcade.load_texture(":resources:images/items/gemRed.png")
        
        # سیستم امتیاز
        self.score = 0
        
        # تایمر برای spawn دشمن (هر 4 ثانیه)
        self.enemy_spawn_timer = 0
        self.enemy_spawn_interval = 4.0  # 4 ثانیه
        
        # افزایش سرعت دشمن
        self.enemy_base_speed = 2
        self.speed_increase_timer = 0
        self.speed_increase_interval = 10.0  # هر 10 ثانیه سرعت افزایش پیدا کنه
        
        # Game Over
        self.game_over = False
        
        # صداها
        self.shoot_sound = arcade.load_sound(":resources:sounds/hurt1.wav")
        self.explosion_sound = arcade.load_sound(":resources:sounds/explosion1.wav")

    # حذفیات
    def on_draw(self):
        arcade.start_render()
        arcade.draw_lrwh_rectangle_textured(0, 0, self.width, self.height, self.background)
        
        if not self.game_over:
            self.me.draw()
            
            for enemy in self.enemy_list:
                enemy.draw()
            
            for bullet in self.me.bullet_list:
                bullet.draw()
            
            # رسم قلب‌ها (جون)
            for i in range(self.lives):
                arcade.draw_texture_rectangle(30 + i * 40, 30, 30, 30, self.heart_texture)
            
            # نمایش امتیاز
            arcade.draw_text(f"Score: {self.score}", self.width - 120, 30, 
                           arcade.color.WHITE, 20, bold=True)
        else:
            # صفحه سیاه با GAME OVER
            arcade.draw_rectangle_filled(self.width / 2, self.height / 2, 
                                        self.width, self.height, arcade.color.BLACK)
            arcade.draw_text("GAME OVER", self.width / 2, self.height / 2, 
                           arcade.color.RED, 60, anchor_x="center", bold=True)
            arcade.draw_text(f"Final Score: {self.score}", self.width / 2, self.height / 2 - 80, 
                           arcade.color.WHITE, 30, anchor_x="center")

    def on_key_press(self, symbol: int, modifiers: int):
        if self.game_over:
            return
            
        if symbol == arcade.key.A or symbol == arcade.key.LEFT:  # سمت چپ
            self.me.change_x = -1
        elif symbol == arcade.key.D or symbol == arcade.key.RIGHT:  # سمت راست
            self.me.change_x = 1
        elif symbol == arcade.key.DOWN:
            self.me.change_x = 0
        elif symbol == arcade.key.SPACE:
            self.me.fire()
            arcade.play_sound(self.shoot_sound)

    def on_key_release(self, symbol: int, modifiers: int):
        self.me.change_x = 0

    # تابعی که تند تند به صورت اتوماتیک اجرا میشه
    # دنیاق
    def on_update(self, delta_time: float):
        if self.game_over:
            return
        
        # بررسی برخورد spaceship با دشمن (از دست دادن جون)
        for enemy in self.enemy_list:
            if arcade.check_for_collision(self.me, enemy):
                self.lives -= 1
                self.enemy_list.remove(enemy)
                arcade.play_sound(self.explosion_sound)
                
                if self.lives <= 0:
                    self.game_over = True
                    return

        # بررسی برخورد گلوله با دشمن (امتیاز)
        for enemy in self.enemy_list:
            for bullet in self.me.bullet_list:
                if arcade.check_for_collision(enemy, bullet):
                    self.enemy_list.remove(enemy)
                    self.me.bullet_list.remove(bullet)
                    self.score += 1
                    arcade.play_sound(self.explosion_sound)

        # حرکت spaceship
        self.me.move()

        # حرکت دشمن‌ها
        for enemy in self.enemy_list:
            enemy.move()

        # حرکت گلوله‌ها
        for bullet in self.me.bullet_list:
            bullet.move()

        # پاک کردن دشمن‌هایی که از صفحه خارج شدن
        for enemy in self.enemy_list:
            if enemy.center_y < 0:
                self.enemy_list.remove(enemy)

        # تایمر spawn دشمن (هر 4 ثانیه)
        self.enemy_spawn_timer += delta_time
        if self.enemy_spawn_timer >= self.enemy_spawn_interval:
            self.enemy_spawn_timer = 0
            new_enemy = Enemy(self.width, self.height)
            new_enemy.speed = self.enemy_base_speed
            self.enemy_list.append(new_enemy)
        
        # افزایش سرعت دشمن‌ها با گذشت زمان
        self.speed_increase_timer += delta_time
        if self.speed_increase_timer >= self.speed_increase_interval:
            self.speed_increase_timer = 0
            self.enemy_base_speed += 0.5
            # افزایش سرعت دشمن‌های موجود
            for enemy in self.enemy_list:
                enemy.speed += 0.5


window = Game()
arcade.run()