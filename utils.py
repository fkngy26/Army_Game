import pygame
from settings import *

def draw_triangle(surface, center, size=50, color=BLUE, direction="up"):
    """三角形を描画する。direction: up / down / left / right"""
    x, y = center
    half = size // 2

    if direction == "up":
        points = [(x, y - half), (x - half, y + half), (x + half, y + half)]
    elif direction == "down":
        points = [(x, y + half), (x - half, y - half), (x + half, y - half)]
    elif direction == "left":
        points = [(x - half, y), (x + half, y - half), (x + half, y + half)]
    elif direction == "right":
        points = [(x + half, y), (x - half, y - half), (x - half, y + half)]

    pygame.draw.polygon(surface, color, points)

def draw_rectangle(surface,center,size,color=BLUE):
    x,y=center
    points=[(x-size[0]//2,y-size[0]//2),(x-size[0]//2,y+size[0]//2),
            (x+size[0]//2,y-size[0]//2),(x+size[0]//2,y+size[0]//2)
        ]
    pygame.draw.polygon(surface,color,points)

def draw_troop(surface, center, size=50, color=BLUE, direction="up"):
    big_rectangle_center_x=center[0]-size//4
    big_rectangle_center_y=center[1]-size//4
    big_rectangle_center=[big_rectangle_center_x,big_rectangle_center_y]