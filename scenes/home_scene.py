import pygame
from scenes.base_scene import BaseScene
from ui.button import Button
from ui.text import draw_text
from settings import WHITE, SCREEN_WIDTH,SCREEN_HEIGHT, GRAY

class HomeScene(BaseScene):
    def __init__(self, manager):
        super().__init__(manager)
        self.title_font = pygame.font.SysFont("Meiryo", 80)
        self.start_button = Button("作戦会議へ", (SCREEN_WIDTH//2, SCREEN_HEIGHT//2+100), (300, 80))
        self.exit_button = Button("終了", (SCREEN_WIDTH//2, SCREEN_HEIGHT//2+220), (200, 60))

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.MOUSEBUTTONDOWN:
                if self.start_button.is_clicked(e.pos):
                    self.manager.change_scene("STRATEGY")
                if self.exit_button.is_clicked(e.pos):
                    pygame.quit(); exit()

    def draw(self, screen):
        screen.fill(GRAY)
        draw_text(screen, "ARMY GAME", (SCREEN_WIDTH//2, SCREEN_HEIGHT//2), self.title_font, align="center")
        self.start_button.draw(screen)
        self.exit_button.draw(screen)
