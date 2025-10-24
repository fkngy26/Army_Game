import pygame
from ui.text import draw_text

class Button:
    def __init__(self, text, center, size, color=(0, 100, 255)):
        self.text = text
        self.color = color
        self.rect = pygame.Rect(0, 0, *size)
        self.rect.center = center
        self.font = pygame.font.SysFont("Meiryo", 36)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=10)
        draw_text(screen, self.text, self.rect.center, self.font, (255, 255, 255), "center")

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
