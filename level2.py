import random
import sys
import pygame
import config
import os
width = config.width
height = config.height
# i might get a secon popout here so no initiating pygame 
def _build_the_cabinet_ofmachine(screen_w, screen_h):
    cabinet_w = min(int(screen_w * 0.72), int(screen_h * 1.12))
    cabinet_w = min(cabinet_w, 520)
    cabinet_h = int(screen_h * 0.85)
    cabinet_x = (screen_w - cabinet_w) // 2
    cabinet_y = (screen_h - cabinet_h) // 2
    cabinet_rectangle = pygame.Rect(cabinet_x, cabinet_y, cabinet_w, cabinet_h)
    marquee_rectangle = pygame.Rect(cabinet_x + 28, cabinet_y + 18, cabinet_w - 56, 58)
    screen_pad_x = 46
    screen_top = marquee_rectangle + 18
    screen_h_play = int(cabinet_h * 0.56)
    screen_rectangle = pygame.Rect(cabinet_x + screen_pad_x, screen_top, cabinet_w - screen_pad_x * 2, screen_h_play)
    deck_rectangle = pygame.Rect(cabinet_x + 20, screen_rectangle.bottom + 16, cabinet_w - 40, max(64, cabinet_y + cabinet_h - (screen_rectangle.bottom + 32)))
    return cabinet_rectangle, marquee_rectangle, screen_rectangle, deck_rectangle
def _draw_scanlinesd(target_surface, rect):#not me thinking for so long on whatr to name this function
    line_surf = pygame.Surface((rect.width, 2), pygame.SRCALPHA)
    line_surf.fill((0, 0, 0, 55))
    for y in range(rect.top, rect.bottom, 4):
        target_surface.blit(line_surf, (rect.left, y))

def run_level_2(screen, clock, hud_font, normal_font, show_debug=False):
    previous_flags = screen.get_flags()
    previous_size = screen.get_size()
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    sw, sh = screen.get_size()
    cabinet_rectangle, marquee_rectangle, court_rectangle, deck_rectangle = _build_the_cabinet_ofmachine
    
