import pygame

def draw_text(surface, text, pos, font, color=(0,0,0), align="left"):
    text_surface = font.render(text, True, color)
    rect = text_surface.get_rect()
    if align == "center":
        rect.center = pos
    elif align == "right":
        rect.topright = pos
    else:
        rect.topleft = pos
    surface.blit(text_surface, rect)
