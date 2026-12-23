import pygame
import sys
from config import (
    width,
    height,
    white,
    wood_colour,
    red_the_rubber_of_paddle,
    blue_paddle,
    green_table,
    ball_diameter,
    paddle_height,
    paddle_width,
    paddle_border
)

pygame.init()
pygame.font.init()
pygame.display.set_mode((width, height))
pygame.display.set_caption("pong in table tennis style")
clock = pygame.time.Clock()
hud_font = pygame.font.SysFont("fonts/Orbitron.ttf", 22)
normal_font = pygame.font.SysyFont("consolas", 18)
