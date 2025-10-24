import pygame, random
from scenes.base_scene import BaseScene
from ui.button import Button
from ui.text import draw_text
from settings import WHITE, GRAY, SCREEN_HEIGHT, SCREEN_WIDTH, RED, BLUE
from utils import draw_triangle

class StrategyScene(BaseScene):
    TROOP_DISTANCE=250
    TROOP_LEFT=250
    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.SysFont("Meiryo", 20)
        self.player_troops = [3, 3, 3]
        self.total_troops = 9
        self.enemy_generals = [300, 400, 500]
        random.shuffle(self.enemy_generals)

        self.plus_buttons = [Button("+", (self.TROOP_LEFT + i*self.TROOP_DISTANCE, 460), (40, 40)) for i in range(3)]
        self.minus_buttons = [Button("-", (self.TROOP_LEFT + i*self.TROOP_DISTANCE, 540), (40, 40)) for i in range(3)]
        self.start_button = Button("戦闘開始", (SCREEN_WIDTH//2, SCREEN_HEIGHT//2), (300, 60),RED)
        self.back_button = Button("ホームへ", (100, 30), (180, 50))

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.MOUSEBUTTONDOWN:
                for i in range(3):
                    if self.plus_buttons[i].is_clicked(e.pos) and sum(self.player_troops) < self.total_troops:
                        self.player_troops[i] += 1
                    if self.minus_buttons[i].is_clicked(e.pos) and self.player_troops[i] > 0:
                        self.player_troops[i] -= 1

                if self.start_button.is_clicked(e.pos):
                    self.manager.change_scene("BATTLE")

                if self.back_button.is_clicked(e.pos):
                    self.manager.change_scene("HOME")

    def draw(self, screen):
        screen.fill(GRAY)
        draw_text(screen, "作戦会議", (SCREEN_WIDTH//2, SCREEN_HEIGHT//2), self.font, align="center")
        
        # 敵部隊
        for i in range(3):
            x = self.TROOP_LEFT + i * self.TROOP_DISTANCE
            y = 200
            draw_triangle(screen, (x, y), size=60, color=RED, direction="down")

        # 自軍部隊
        for i in range(3):
            x = self.TROOP_LEFT + i * self.TROOP_DISTANCE
            y = 400
            draw_triangle(screen, (x, y), size=60, color=BLUE, direction="up")

        # ボタンなども描画
        for button in self.plus_buttons + self.minus_buttons:
            button.draw(screen)
        
        for i in range(3):
            draw_text(screen, f"敵の大将 {i+1}: 懸賞金 {self.enemy_generals[i]}",
                      (self.TROOP_LEFT + i*self.TROOP_DISTANCE, 100), self.font, align="center")
            draw_text(screen, f"兵力: {self.player_troops[i]}",
                      (self.TROOP_LEFT + i*self.TROOP_DISTANCE, 500), self.font, align="center")
            self.plus_buttons[i].draw(screen)
            self.minus_buttons[i].draw(screen)

        draw_text(screen, f"合計兵力: {sum(self.player_troops)} / {self.total_troops}", (220, 290), self.font, GRAY, align="center")
        self.start_button.draw(screen)
        self.back_button.draw(screen)
        pygame.display.flip()
