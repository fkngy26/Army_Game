import pygame, random
from scenes.base_scene import BaseScene
from ui.text import draw_text
from settings import WHITE, RED, BLUE

class BattleScene(BaseScene):
    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.SysFont("Meiryo", 50)
        self.animation_progress = 0
        self.result = [0, 0, 0]  # 1=勝ち, -1=負け
        self.timer = 0
        self.duration = 180  # 3秒間アニメーション
        self.player_troops = [random.randint(1, 9) for _ in range(3)]
        self.enemy_troops = [random.randint(1, 9) for _ in range(3)]

    def update(self):
        self.animation_progress += 1
        if self.animation_progress > self.duration:
            self.manager.change_scene("RESULT")

    def draw(self, screen):
        screen.fill(WHITE)
        for i in range(3):
            x = 400 + i * 200
            y1 = 300 - self.animation_progress / 10
            y2 = 420 + self.animation_progress / 10
            pygame.draw.polygon(screen, RED, [(x, y1), (x-20, y1+40), (x+20, y1+40)])
            pygame.draw.polygon(screen, BLUE, [(x, y2), (x-20, y2-40), (x+20, y2-40)])

        draw_text(screen, "戦闘中...", (640, 100), self.font, align="center")
