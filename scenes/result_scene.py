import pygame
from scenes.base_scene import BaseScene
from ui.button import Button
from ui.text import draw_text
from settings import WHITE

class ResultScene(BaseScene):
    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.SysFont("Meiryo", 50)
        self.back_button = Button("ホームへ戻る", (640, 600), (300, 70))

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.MOUSEBUTTONDOWN:
                if self.back_button.is_clicked(e.pos):
                    self.manager.change_scene("HOME")

    def draw(self, screen):
        screen.fill(WHITE)
        draw_text(screen, "戦闘結果！", (640, 200), self.font, align="center")
        self.back_button.draw(screen)
