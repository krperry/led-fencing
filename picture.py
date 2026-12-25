"""Draws the piste. What all duels share is in arena.py."""
import pygame

from arena import Arena, two_figures
from panel import WHITE, YELLOW


class Piste(Arena):
    CASE, TRIM = (58, 62, 92), (205, 215, 235)
    wide, high = 58, 120


def draw_icon(big: pygame.Surface) -> None:
    two_figures(big, (58, 62, 92))
    pygame.draw.line(big, WHITE, (250, 250), (760, 440), 26)     # blades
    pygame.draw.line(big, YELLOW, (774, 250), (264, 440), 26)
