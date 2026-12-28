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
    screen_top = marquee_rectangle.bottom + 18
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
    cabinet_rectangle, marquee_rectangle, court_rectangle, deck_rectangle = _build_the_cabinet_ofmachine(sw, sh)
    title_font = pygame.font.SysFont("Arial", max(26, sh // 28), bold=True) #consolas looks weirdd to me so is orbitron ill stick to arial
    score_font = pygame.font.SysFont("arial", max(20, sh // 36), bold=True)
    small_font = pygame.font.SysFont("arial", 16)
    button_font = pygame.font.SysFont("arial", 18, bold=True)
    paddle_width = max(12, config.paddle_width)
    paddle_height = max(72, int(court_rectangle.height * 0.22))
    ball_diameter = max(14, config.ball_diameter)
    border_inset = 18

    player_paddle = pygame.Rect(court_rectangle.left + border_inset, court_rectangle.centery - paddle_height // 2, paddle_width, paddle_height)
    bot_paddle = pygame.Rect(court_rectangle.right - border_inset - paddle_width, court_rectangle.centery - paddle_height // 2, paddle_width, paddle_height)
    ball = pygame.Rect(court_rectangle.centerx - ball_diameter // 2, court_rectangle.centery - ball_diameter // 2, ball_diameter, ball_diameter)
    score_left = 0
    score_right = 0
    win_score = getattr(config, "win_score", 5)
    ball_vx = 6.5
    ball_vy = 3.5 #as i said FL:OAT UR VELOCITEIS FOR THIS REAASON
    bot_speed = 5.2 #it takes me so long to plan what variables i need tho that problem is not on level2 as i have done it in main.py
    bot_frame = 0
    state = "playing"
    pause_button = pygame.Rect(court_rectangle.centerx - 85, deck_rectangle.top + 10, 170, 40) #i was thinking of a retry button byt that would be cheatiing
    menu_button = pygame.Rect(sw // 2 - 155, sh // 2 + 65, 310, 58)
    resumeza_pause_button = pygame.Rect(sw // 2 - 155, sh // 2 - 5, 310, 58)#i give weird names to my variables so NO JUDGING
    def _reset_ball(direction):
        nonlocal ball_vx, ball_vy
        ball.center = court_rectangle.center
        speed = 10.0 #heheheh lete em sudffer
        ball_vx = speed * direction
        ball_vy = random.choice([-4.2, -3.2, 3.2, 4.2])
    def draw_buttons(rectangle, label, color):
        hovered = rectangle.collidepoint(pygame.mouse.get_pos())
        fill = getattr(config, "button_hover_over", (95, 165, 255)) if hovered else color
        pygame.draw.rect(screen, fill, rectangle, border_radius=10)
        pygame.draw.rect(screen, config.white, rectangle, 3, border_radius=10)
        text = button_font.render(label, True, config.white)
        screen.blit(text, (rectangle.centerx - text.get_width() // 2, rectangle.centery - text.get_height() // 2))
    _reset_ball(random.choice([-1, 1]))

    result = "menu"
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                result  = "quit"
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F1:
                    show_debug = not show_debug
                elif event.key == pygame.K_p:
                    if state == "playing":
                        state = "paused"
                    elif state == "paused":
                        state = "playing"
                elif event.key == pygame.K_ESCAPE:
                    if state == "paused":
                        state = "playing"
                    else:
                        result = "relocks_the_menu" if state == "lost" else "menu"
                        running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "playing" and pause_button.collidepoint(event.pos):
                    state = "paused"
                elif state == "paused":
                    if resumeza_pause_button.collidepoint(event.pos):
                        state = "playing"
                    elif menu_button.collidepoint(event.pos):
                        result = "menu"
                        running = False
                elif state in ("won", "lost"):
                    if menu_button.collidepoint(event.pos):
                        result = "relocks_the_menu" if state == "lost" else "menu"
                        running = False
        if state == "playing":
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w] or keys[pygame.K_UP]:
                player_paddle.y -= 8 
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                player_paddle.y += 8
            play_bounds = court_rectangle.inflate(-12, -12)
            player_paddle.clamp_ip(play_bounds)

            bot_frame += 1
            if ball_vx > 0 and bot_frame % 7 !=  0:
                target_y = ball.centery + int(ball_vy * 2.0)
                if bot_paddle.centery < target_y - 10:
                    bot_paddle.y += int(bot_speed)
                elif bot_paddle.centery > target_y + 10:
                    bot_paddle.y -= int(bot_speed)
            else:
                if bot_paddle.centery < court_rectangle.centery - 12:
                    bot_paddle.y += 2
                elif bot_paddle.centery > court_rectangle.centery + 12:
                    bot_paddle.y -= 2
            bot_paddle.clamp_ip(play_bounds)
            ball.x += int(ball_vx)
            ball.y += int(ball_vy)
            if ball.top <= court_rectangle.y + 6:
                ball.top = court_rectangle.top + 6
                ball_vy = abs(ball_vy)
            elif ball.bottom >= court_rectangle.bottom - 6:
                ball.bottom = court_rectangle.bottom - 6
                ball_vy = -abs(ball_vy)
            if ball.colliderect(player_paddle) and ball_vx < 0:
                ball.left = player_paddle.right
                offset = (ball.centery - player_paddle.centery) / max(1, paddle_height / 2)
                speed = min(11.5, abs(ball_vx) * 1.05)
                ball_vx = speed
                ball_vy = max(-6.5, min(6.5, offset * 5.8))
            if ball.colliderect(bot_paddle) and ball_vx > 0:
                ball.right = bot_paddle.left
                offset = (ball.centery - bot_paddle.centery) / max(1, paddle_height / 2)#thought i should havew learned by niow to pput a /2 after paddle_height but nope
                speed = min(11.5, abs(ball_vx) * 1.05)
                ball_vx = -speed
                ball_vy = max(-6.5,  min(6.5, offset * 5.8))
            if ball.left <= court_rectangle.left + 4:
                score_right += 1
                _reset_ball(1) #ahhhh i had to use ai ob tis one i forgot that i had and _ 
            elif ball.right >= court_rectangle.right - 4:
                score_left += 1
                _reset_ball(-1)
            if score_left >= win_score:
                state = "won"
            elif score_right >= win_score:
                state = "lost"
        screen.fill((14, 16, 26))
        pygame.draw.rect(screen, (34, 38, 56), cabinet_rectangle, border_radius=20)
        pygame.draw.rect(screen, (0, 230, 255), cabinet_rectangle, 4, border_radius=20)
        pygame.draw.rect(screen, (25, 16, 45), marquee_rectangle, border_radius=10)
        pygame.draw.rect(screen, (255, 80, 160), marquee_rectangle, 3, border_radius=10)
        marquee_text = title_font.render("Level2: arcade style", True, (255, 240, 120))
        screen.blit(marquee_text, (marquee_rectangle.centerx - marquee_text.get_width() // 2, marquee_rectangle.centery - marquee_text.get_height() // 2))

        #ok onto za arcade playfield
        pygame.draw.rect(screen, (10, 12, 18), court_rectangle.inflate(16, 16), border_radius=14)
        pygame.draw.rect(screen, config.black_bg, court_rectangle, border_radius=8)
        pygame.draw.rect(screen, config.white_of_crt, court_rectangle, 3, border_radius=8)

        for y in range(court_rectangle.top + 12, court_rectangle.bottom - 12, 22):
            pygame.draw.rect(screen, config.dim_screen, (court_rectangle.centerx - 3, y, 6, 12))
        pygame.draw.rect(screen, config.white_of_crt, player_paddle)
        pygame.draw.rect(screen, config.white_of_crt, bot_paddle)
        pygame.draw.rect(screen, config.white_of_crt, ball)
        if show_debug:
            pygame.draw.rect(screen, (0, 255, 160), player_paddle, 1)
            pygame.draw.rect(screen, (0, 255, 160), bot_paddle, 1)
            pygame.draw.rect(screen, (0, 255, 160), ball, 1)
        _draw_scanlinesd(screen, court_rectangle)
        player_surface = score_font.render(f"{score_left}", True, config.white_of_crt)
        bot_surface = score_font.render(f"{score_right}", True, config.white_of_crt)
        screen.blit(player_surface, (court_rectangle.centerx - 90 - player_surface.get_width() // 2, court_rectangle.top + 18))
        screen.blit(bot_surface, (court_rectangle.centerx + 90 - bot_surface.get_width() // 2, court_rectangle.top + 18))
        pygame.draw.rect(screen, (24, 27, 40), deck_rectangle, border_radius=20)
        pygame.draw.rect(screen, (95, 100, 145), deck_rectangle, 2, border_radius=20)
        joy_center = (deck_rectangle.left + 52, deck_rectangle.centery)
        pygame.draw.circle(screen, (60, 66, 80), joy_center, 22)
        pygame.draw.circle(screen, (220, 45, 65), (joy_center[0], joy_center[1] - 5), 12)

        draw_buttons(pause_button, "pause za game", config.button_menu)
        hint = small_font.render("w/s or up/down | f1: hitboxes | p: pause | esc: menu", True, (195, 210, 240))#dunno why i call it hint
        screen.blit(hint, (deck_rectangle.centerx - hint.get_width() // 2, deck_rectangle.bottom - hint.get_height() - 12))
        if state == "paused":
            overlay  = pygame.Surface((sw, sh), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 175))
            screen.blit(overlay, (0, 0))
            player_banner = title_font.render("paused", True, config.white_of_crt)
            screen.blit(player_banner, (sw // 2 - player_banner.get_width() // 2, sh // 2 - 90))
            draw_buttons(resumeza_pause_button, "Resume", config.button_unlocked_colour)
            draw_buttons(menu_button, "back too menu", config.button_menu)
        elif state in ("won", "lost"):
            overlay = pygame.Surface((sw, sh), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 175))
            screen.blit(overlay, (0, 0))
            end_title = "you won level 2!" if state == "won" else "you lost!"
            end_color = (120, 255, 160) if state == "won" else (255, 100, 120)
            banner = title_font.render(end_title, True, end_color)
            final_score = score_font.render(f"Final score: {score_left} - {score_right}", True, config.white_of_crt)
            screen.blit(banner, (sw // 2 - banner.get_width() // 2, sh // 2 - 90))
            screen.blit(final_score, (sw // 2 - final_score.get_width() // 2, sh // 2 - 20))
            draw_buttons(menu_button, "back too menu", config.button_menu)

        pygame.display.flip()
        clock.tick(60)

    if result != "quit":
        pygame.display.set_mode(previous_size, previous_flags)
    return result