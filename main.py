import pygame 
import sys
import os
import config
import random #heheh finally i can use my fav 
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((config.width, config.height))
menu_bg = None
background_path = os.path.join("assets", "menu_bg.png")
if os.path.exists(background_path):
    menu_bg = pygame.transform.scale(pygame.image.load(background_path).convert(), (config.width, config.height))
pygame.display.set_caption("pong in table tennis style")
clock = pygame.time.Clock()
font_path = os.path.join("fonts", "Arial")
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
level_1_mode = "bot"

level_1_button = pygame.Rect(config.width // 2 - 170, 220, 340, 72)
level_2_button = pygame.Rect(config.width // 2 - 170, 320, 340, 72)
return_to_menu_button = pygame.Rect(config.width // 2 - 130, 360, 280, 64)
bot_frames_counter = 0
retry_level_1_button = pygame.Rect(config.width // 2 - 130, 285, 280, 60)
bot_mode_button = pygame.Rect(config.width // 2 - 170, 230, 340, 72)
offline_mode_button = pygame.Rect(config.width // 2 - 170, 325, 340, 72)
player_s_paddle = pygame.Rect(config.paddle_border, config.height // 2 - config.paddle_height // 2, config.paddle_width, config.paddle_height)
bot_s_paddle = pygame.Rect(config.width - config.paddle_border - config.paddle_width, config.height // 2 - config.paddle_height // 2, config.paddle_width, config.paddle_height)
ball = pygame.Rect(config.width // 2 - config.ball_diameter // 2, config.height // 2 - config.ball_diameter // 2, config.ball_diameter, config.ball_diameter)

score_left = 0
score_right = 0
ball_velocity_x = 5.0
ball_velocity_y = 3.0 #remember we have to float the velocity kids

win_score = config.win_score
def reset_ball(direction):
    global ball_velocity_x, ball_velocity_y
    ball.center = (config.width // 2, config.height // 2)
    ball_velocity_x = 5.0 * direction
    ball_velocity_y = random.choice([-3.5, -2.5, 2.5, 3.5])


def reset_level_1():
    global score_left, score_right, bot_frames_counter
    score_right = 0
    score_left = 0
    bot_frames_counter = 0
    player_s_paddle.centery = config.height // 2 
    bot_s_paddle.centery = config.height // 2
    reset_ball(1)
def reset_ball(direction):
    global ball_velocity_x, ball_velocity_y
    ball.center = (config.width // 2, config.height // 2)
    ball_velocity_x = 5.0 * direction
    ball_velocity_y = 3.0
def draw_button(rect, label, color, enabled=True):
    hovered = enabled and rect.collidepoint(pygame.mouse.get_pos())
    fill = config.button_hover_over if hovered else color
    pygame.draw.rect(screen, fill, rect, border_radius=10)#godot taught me to use border radius heh
    pygame.draw.rect(screen, config.white, rect, 3, border_radius=10)
    text = button_font.render(label, True, config.white)
    screen.blit(text, (rect.centerx - text.get_width() // 2, rect.centery - text.get_height() // 2))
def draw_the_table():
    screen.fill(config.green_table)
    pygame.draw.rect(screen, config.wood_colour, (0, 0, config.width, config.height), 12)
    pygame.draw.rect(screen, config.white, (12, 12, config.width - 24, config.height - 24), 3)
    pygame.draw.line(screen, config.white, (12, config.height // 2), (config.width - 12, config.height // 2), 2)
    for y in range(16, config.height - 16, 24):
        pygame.draw.rect(screen, config.white, (config.width // 2 - 3, y, 6, 14))
def draw_menu():
    if menu_bg is not None:
        screen.blit(menu_bg, (0, 0))
    else:
        draw_the_table()
    title = hud_font.render("Level 1 - Table Tennis Pong", True, config.white)
    screen.blit(title, (config.width // 2 - title.get_width() // 2, 130))

    draw_button(level_1_button, "Level 1 (unlocked)", config.button_unlocked_colour, True)
    if level_2_unlocked:
        draw_button(level_2_button, "Level 2 (unlocked)", config.button_unlocked_colour, True)
    else:
        draw_button(level_2_button, "Level 2 (locked)", config.button_locked, False)
def draw_level_1_modes():
    if menu_bg is not None:
        screen.blit(menu_bg, (0, 0))
    else:
        draw_the_table()
    overlay = pygame.Surface((config.width, config.height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 145))
    screen.blit(overlay, (0, 0))
    heading = hud_font.render("Level 1 - choose ur mode", True, config.white)
    screen.blit(heading, (config.width // 2 - heading.get_width() // 2, 145))
    draw_button(bot_mode_button, "play with bot", config.button_unlocked_colour, True)
    draw_button(offline_mode_button, "play with afriend on diff keys", config.button_unlocked_colour, True)


def update_level_1():
    global score_left, score_right, ball_velocity_x, ball_velocity_y, level_2_unlocked, scene
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_s_paddle.y -= 7
    if keys[pygame.K_s]:
        player_s_paddle.y += 7
    if level_1_mode == "bot":
        if keys[pygame.K_UP]:
            player_s_paddle.y -= 7
        if keys[pygame.K_DOWN]:
            player_s_paddle.y += 7
    player_s_paddle.clamp_ip(pygame.Rect(12, 16, config.width - 24, config.height - 32))
    if level_1_mode == "offline":
        if keys[pygame.K_UP]:
            bot_s_paddle.y -= 7
        if keys[pygame.K_DOWN]:
            bot_s_paddle.y += 7
    elif ball_velocity_x > 0:
        bot_frames_counter += 1
        if bot_frames_counter % 3 != 0:
            if bot_s_paddle.centery < ball.centery - 30:
                bot_s_paddle.y += 2
            elif bot_s_paddle.centery > ball.centery + 30:
                bot_s_paddle.y -= 2

    bot_s_paddle.clamp_ip(pygame.Rect(12, 16, config.width - 24, config.height - 32))
    ball.x += int(ball_velocity_x)
    ball.y += int(ball_velocity_y)
    if ball.top <= 16 or ball.bottom >= config.height - 16:
        ball_velocity_y *= -1
    if ball.colliderect(player_s_paddle) and ball_velocity_x < 0:
        ball_velocity_x = -ball_velocity_x * 1.0
    if ball.colliderect(bot_s_paddle) and ball_velocity_x > 0:
        ball_velocity_x = -ball_velocity_x * 1.0
    if ball.left <= 12:
        score_right += 1
        reset_ball(1)
    elif ball.right >= config.width - 12:
        score_left += 1
        reset_ball(-1)
    elif score_right >= win_score:
        scene = "level_1_lost"
    elif score_left >= win_score:
        if level_1_mode == "bot":
            level_2_unlocked = True
        scene = "level_1_won"
def draw_level_1():
    draw_the_table()
    pygame.draw.rect(screen, config.red_the_rubber_of_paddle, player_s_paddle, border_radius=5)
    pygame.draw.rect(screen, config.blue_paddle, bot_s_paddle, border_radius=5)
    pygame.draw.ellipse(screen, config.gold_accent, ball)
    if show_debug:
        pygame.draw.rect(screen, config.white, player_s_paddle, 1)
        pygame.draw.rect(screen, config.white, bot_s_paddle, 1)
        pygame.draw.rect(screen, config.white, ball, 1)
    right_label = f"bot: {score_right}" if level_1_mode == "bot" else f"P2s score: {score_right}"
    player_text = hud_font.render(f"your score: {score_left}", True, config.white)
    bot_text = hud_font.render(right_label, True, config.white)
    hint_text = normal_font.render("esc for menu and f1 for hitboxes", True, config.white)
    screen.blit(player_text, (config.width // 4 - player_text.get_width() // 2, 32))
    screen.blit(bot_text, ((config.width * 3) // 4 - bot_text.get_width() // 2, 32))
    screen.blit(hint_text, (config.paddle_border, config.height - hint_text.get_height() - 16))
def draw_level_1_lost():
    draw_level_1()
    overlay = pygame.Surface((config.width, config.height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 200))
    screen.blit(overlay, (0, 0))
    loser_title = "heheh you lost za bot impossibleto beat" if level_1_mode == "bot" else "hehehe ur frenemy wonn"
    banner = hud_font.render(loser_title, True, config.white)
    sub = normal_font.render(f"finalscore-Left: {score_left}, right: {score_right}", True, config.white)
    screen.blit(banner, (config.width // 2 - banner.get_width() // 2, 185))
    screen.blit(sub, (config.width // 2 - sub.get_width()))
    draw_button(retry_level_1_button, "try again gng", config.button_unlocked_colour, True)
    draw_button(return_to_menu_button, "back to za menu", config.button_menu, True)
def draw_level_1_won():
    draw_level_1()
    overlay = pygame.Surface((config.width, config.height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 165))
    screen.blit(overlay, (0, 0))
    banner = hud_font.render("Level 1 Completed, now I make sure that doesnt happen in level2!", True, config.white)
    sub = hud_font.render("level 2 is unlocked go back to menu and go to level 2", True, config.white)
    screen.blit(banner, (config.width // 2 - banner.get_width() // 2, 195))
    screen.blit(sub, (config.width // 2 - sub.get_width() // 2, 260))
    draw_button(return_to_menu_button, "back to menu button", config.button_menu, True)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F1:
                show_debug = not show_debug
            elif event.key == pygame.K_ESCAPE:
                if scene == "menu":
                    running = False
                elif scene == "level_1_modes":
                    scene = "menu"
                else:
                    scene = "menu"
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if scene == "menu":
                if level_1_button.collidepoint(event.pos):
                    active_level_now = 1
                    reset_level_1()
                    scene = "level_1_modes"
                elif level_2_unlocked and level_2_button.collidepoint(event.pos):
                    from level2 import run_level_2

                    active_level_now = 2
                    results = run_level_2(screen, clock, hud_font, normal_font, show_debug)
                    if results == "quit":
                        running = False
                    scene = "menu"
            elif scene == "level_1_lost":
                if retry_level_1_button.collidepoint(event.pos):
                    reset_level_1()
                    scene = "level_1"
                elif return_to_menu_button.collidepoint(event.pos):
                    scene = "menu"
            elif scene == "level_1_modes":
                    if bot_mode_button.collidepoint(event.pos):
                        level_1_mode = "bot"
                        reset_level_1()
                        scene = "level_1"# not me getting too distracted watching harry potter series
                    elif offline_mode_button.collidepoint(event.pos):
                        level_1_mode = "offline"
                        reset_level_1()
                        scene = "level_1"
            elif scene == "level_1_won":
                    if return_to_menu_button.collidepoint(event.pos):
                        scene = "menu"
    if scene == "menu":
        draw_menu()
    elif scene == "level_1_modes":
        draw_level_1_modes()
    elif scene == "level_1":
        update_level_1()
        draw_level_1()
    elif scene == "level_1_won":
        draw_level_1_won()
    elif scene == "level_1_lost":
        draw_level_1_lost()
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()