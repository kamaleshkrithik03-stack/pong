import pygame
import sys
from config import (
    width,
    height,
    white,
    wood_colour,
    red_the_rubber_of_paddle,
    blue_paddle,
    green_table
)

pygame.init()
pygame.display.set_mode((width, height))
pygame.display.set_caption("pong in table tennis style")
clock = pygame.time.Clock()
