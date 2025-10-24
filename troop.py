import pygame
from settings import *
from utils import draw_troop_shape, draw_text

class Troop:
    def __init__(self, name, power=3, bounty=0, position=(0, 0), color=BLUE, direction="up"):
        self.name = name
        self.power = power
        self.bounty = bounty
        self.position = position
        self.color = color
        self.direction = direction

    def draw(self, surface, font):
        # 本体描画
        draw_troop_shape(surface, self.position, size=60, color=self.color, direction=self.direction)

        # 情報表示
        x, y = self.position
        if self.direction == "up":
            draw_text(surface, f"{self.name}", (x, y + 60), font, BLACK, "center")
            draw_text(surface, f"兵力:{self.power}", (x, y + 90), font, BLACK, "center")
        else:
            draw_text(surface, f"{self.name}", (x, y - 80), font, BLACK, "center")
            draw_text(surface, f"懸賞金:{self.bounty}", (x, y - 50), font, BLACK, "center")
