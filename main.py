import pygame
import sys
import os
import config
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((config.width, config.height))
pygame.display.set_caption("pong in table tennis style")
clock = pygame.time.Clock()
font_path = os.path.join("fonts", "Orbitron.ttf")
if os.path.exists(font_path):
    hud_font = pygame.font.Font(font_path, 22)
else:
    hud_font = pygame.font.SysFont("Arial", 22)
normal_font = pygame.font.SysFont("consolas", 18)

score_of_player_1 = hud_font.render("0", True, config.white)
score_of_player_2 = hud_font.render("0", True, config.white)
instruction_box = normal_font.render("esc to quit |f1: to see hitboxes", True, config.white)
