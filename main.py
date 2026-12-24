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
button_font = pygame.font.SysFont("consolas", 16, bold=True)
scene = "menu"
level_2_unlocked = False
active_level_now = 1
show_debug = False

level_1_button = pygame.Rect(config.width // 2 - 170, 220, 340, 72)
level_2_button = pygame.Rect(config.width // 2 - 170, 320, 340, 72)
return_to_menu_button = pygame.Rect(config.width // 2 - 130, 360, 280, 64)

player_s_paddle = pygame.Rect(config.paddle_border, config.height // 2 - config.paddle_height // 2, config.paddle_width, config.paddle_height)
ai_s_paddle = pygame.Rect(config.width - config.paddle_border - config.paddle_width, config.height // 2 - config.paddle_height // 2, config.paddle_width, config.paddle_height)
ball = pygame.Rect(config.width // 2 - config.ball_diameter // 2, config.height // 2 - config.ball_diameter // 2, config.ball_diameter, config.ball_diameter)

score_left = 0
score_right = 0
ball_velocity_x = 5.0
ball_velocity_y = 3.0 #remember we have to float the velocity kids
ai_speed = 5.0
win_score = config.win_score

def reset_level_1():
    global score_left, score_right, ball_velocity_x, ball_velocity_y
    score_right = 0
    score_left = 0
    player_s_paddle.y = config.height // 2 
    ai_s_paddle.y = config.height // 2
    ball.center = (config.width // 2, config.height // 2)
    ball_velocity_x = 5.0
    ball_velocity_y = 3.0