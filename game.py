# import pygame
# import random
# import sys
# import math

# # 1. Pygame aur Audio Mixer ko shuru karna
# pygame.init()
# pygame.mixer.init()

# # 2. Game Screen ki settings
# SCREEN_WIDTH = 800
# SCREEN_HEIGHT = 600
# screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
# pygame.display.set_caption("Catch the Blocks! - Hearts & Bombs Edition")

# # 3. Rangon (Colors) ke RGB codes
# WHITE = (255, 255, 255)
# BLUE = (50, 150, 255)
# BLACK = (10, 10, 12)
# YELLOW = (255, 215, 0)
# NEON_PINK = (255, 20, 147)
# NEON_PURPLE = (138, 43, 226)
# RED = (255, 40, 40)
# GOLD = (255, 223, 0)
# DARK_RED = (150, 0, 0)

# # Buttons ke rang
# BTN_START_COLOR = (0, 200, 100)
# BTN_START_HOVER = (0, 255, 120)
# BTN_QUIT_COLOR = (220, 50, 50)
# BTN_QUIT_HOVER = (255, 80, 80)

# # Normal Colorful Blocks
# BLOCK_COLORS = [(50, 255, 50), (255, 128, 0), (0, 255, 255), (255, 50, 255)]

# # 4. Sounds Loading
# try:
#     catch_sound = pygame.mixer.Sound("catch.mp3")
# except:
#     catch_sound = None

# try:
#     pygame.mixer.music.load("bg_music.mp3")
#     pygame.mixer.music.set_volume(0.3)
# except:
#     pass

# # Start Screen Image Logic
# start_image = None
# try:
#     raw_img = pygame.image.load("start_banner.png").convert_alpha()
#     start_image = pygame.transform.scale(raw_img, (300, 160))
# except:
#     pass

# # Retro Grid Function
# def create_background():
#     bg_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
#     bg_surface.fill(BLACK)
#     for i in range(0, SCREEN_WIDTH, 40):
#         pygame.draw.line(bg_surface, (30, 20, 50), (i, 0), (i, SCREEN_HEIGHT), 1)
#     for i in range(0, SCREEN_HEIGHT, 40):
#         pygame.draw.line(bg_surface, (30, 20, 50), (0, i), (SCREEN_WIDTH, i), 1)
#     return bg_surface

# # 5. Global Variables & Setup
# high_score = 0
# score = 0
# lives = 3
# combo_streak = 0
# time_left = 60
# clock = pygame.time.Clock()
# animation_timer = 0
# particles = []

# base_background = create_background()

# font = pygame.font.SysFont("Segoe UI", 26, bold=True)
# button_font = pygame.font.SysFont("Segoe UI", 30, bold=True)
# title_font = pygame.font.SysFont("Impact", 60)
# game_over_font = pygame.font.SysFont("Segoe UI", 70, bold=True)

# TIMER_EVENT = pygame.USEREVENT + 1
# pygame.time.set_timer(TIMER_EVENT, 1000)

# # Buttons Positions
# start_button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 110, 460, 220, 60)
# restart_btn_rect = pygame.Rect(SCREEN_WIDTH // 2 - 240, 420, 220, 60)
# quit_btn_rect = pygame.Rect(SCREEN_WIDTH // 2 + 20, 420, 220, 60)

# def reset_game():
#     global player_x, player_y, block_x, block_y, block_speed, block_color, block_type
#     global score, time_left, lives, combo_streak, particles
#     player_x = (SCREEN_WIDTH - 100) // 2
#     player_y = SCREEN_HEIGHT - 40
#     block_type = "NORMAL"
#     block_x = random.randint(0, SCREEN_WIDTH - 30)
#     block_y = -30
#     block_speed = 5
#     block_color = random.choice(BLOCK_COLORS)
#     score = 0
#     time_left = 60
#     lives = 3
#     combo_streak = 0
#     particles = []
#     try:
#         pygame.mixer.music.play(-1)
#     except:
#         pass

# def spawn_new_block():
#     global block_x, block_y, block_color, block_type
#     block_x = random.randint(0, SCREEN_WIDTH - 30)
#     block_y = -30
#     rand_val = random.random()
#     if rand_val < 0.70:
#         block_type = "NORMAL"
#         block_color = random.choice(BLOCK_COLORS)
#     elif rand_val < 0.85:
#         block_type = "GOLDEN"
#         block_color = GOLD
#     else:
#         block_type = "BOMB"
#         block_color = DARK_RED

# def draw_particles():
#     global particles
#     for particle in particles[:]:
#         particle['x'] += particle['vx']
#         particle['y'] += particle['vy']
#         particle['vy'] += 0.1
#         particle['life'] -= 1
#         if particle['life'] <= 0:
#             particles.remove(particle)
#             continue
#         color = (*particle['color'], min(255, particle['life'] * 4))
#         pygame.draw.circle(screen, color, (int(particle['x']), int(particle['y'])), 3)

# def create_catch_particles(x, y, color):
#     for _ in range(10):
#         particles.append({
#             'x': x, 'y': y,
#             'vx': random.uniform(-2, 2), 'vy': random.uniform(-5, -1),
#             'life': random.randint(20, 40), 'color': color
#         })

# # 🌟 NEW: Custom Real Vector Heart Drawing Function 🌟
# def draw_real_heart(surface, x, y, size=18):
#     # Left circle
#     pygame.draw.circle(surface, RED, (x - size//2, y), size//2)
#     # Right circle
#     pygame.draw.circle(surface, RED, (x + size//2, y), size//2)
#     # Bottom Triangle to form a perfect heart shape
#     points = [(x - size, y + size//6), (x + size + 1, y + size//6), (x, y + size * 1.3)]
#     pygame.draw.polygon(surface, RED, points)

# player_width = 100
# player_height = 20
# player_speed = 11
# block_size = 30

# game_state = "START_MENU"
# reset_game()

# # Main Game Loop
# running = True
# while running:
#     clock.tick(60)
#     animation_timer += 1
    
#     mouse_pos = pygame.mouse.get_pos()
#     mouse_clicked = False 

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
            
#         if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
#             mouse_clicked = True
            
#         if event.type == TIMER_EVENT and game_state == "PLAYING":
#             time_left -= 1
#             if time_left <= 0:
#                 game_state = "GAME_OVER"
#                 if score > high_score: high_score = score
#                 try: pygame.mixer.music.stop()
#                 except: pass

#     # ==========================================
#     # 🌟 STATE 1: START MENU
#     # ==========================================
#     if game_state == "START_MENU":
#         screen.blit(base_background, (0, 0))
        
#         title_shadow = title_font.render("CATCH THE BLOCKS!", True, NEON_PURPLE)
#         title_text = title_font.render("CATCH THE BLOCKS!", True, NEON_PINK)
#         screen.blit(title_shadow, (SCREEN_WIDTH // 2 - title_text.get_width() // 2 + 4, 44))
#         screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, 40))
        
#         if start_image:
#             screen.blit(start_image, (SCREEN_WIDTH // 2 - 150, 130))
#         else:
#             placeholder_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 130, 300, 140)
#             pygame.draw.rect(screen, (40, 30, 70), placeholder_rect, border_radius=15)
#             pygame.draw.rect(screen, NEON_PINK, placeholder_rect, width=2, border_radius=15)
#             img_subtext = font.render("[ COOL LOGO IMAGE ]", True, WHITE)
#             screen.blit(img_subtext, (SCREEN_WIDTH // 2 - img_subtext.get_width() // 2, 185))

#         rules_text1 = font.render("Catch Colorful Blocks (+1) & Golden Blocks (+5)", True, WHITE)
#         rules_text2 = font.render("Only BOMBS cost 1 Life! Missed blocks are FREE.", True, YELLOW)
#         screen.blit(rules_text1, (SCREEN_WIDTH // 2 - rules_text1.get_width() // 2, 330))
#         screen.blit(rules_text2, (SCREEN_WIDTH // 2 - rules_text2.get_width() // 2, 380))

#         if start_button_rect.collidepoint(mouse_pos):
#             current_btn_color = BTN_START_HOVER
#             if mouse_clicked:
#                 reset_game()
#                 game_state = "PLAYING"
#         else:
#             current_btn_color = BTN_START_COLOR

#         pygame.draw.rect(screen, current_btn_color, start_button_rect, border_radius=12)
#         btn_text = button_font.render("START GAME", True, BLACK)
#         screen.blit(btn_text, (start_button_rect.x + (start_button_rect.width // 2 - btn_text.get_width() // 2), 
#                                start_button_rect.y + (start_button_rect.height // 2 - btn_text.get_height() // 2)))

#     # ==========================================
#     # 🎮 STATE 2: PLAYING
#     # ==========================================
#     elif game_state == "PLAYING":
#         keys = pygame.key.get_pressed()
#         if keys[pygame.K_LEFT] and player_x > 0: player_x -= player_speed
#         if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - player_width: player_x += player_speed

#         block_y += block_speed
        
#         # 🛠️ FIXED: Blocks miss hone par life loss hata di gayi hai!
#         if block_y > SCREEN_HEIGHT:
#             combo_streak = 0  # Miss hone par combo tootega, par life nahi jayegi!
#             spawn_new_block()

#         player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
#         block_rect = pygame.Rect(block_x, block_y, block_size, block_size)

#         if player_rect.colliderect(block_rect):
#             # 🛠️ FIXED: Sirf Bomb catch karne par hi life kam hogi
#             if block_type == "BOMB":
#                 lives -= 1
#                 combo_streak = 0
                
#                 # Screen flash warning
#                 screen.fill(RED)
#                 pygame.display.flip()
#                 pygame.time.delay(150)
                
#                 if lives <= 0:
#                     game_state = "GAME_OVER"
#                     if score > high_score: high_score = score
#                     try: pygame.mixer.music.stop()
#                     except: pass
#             elif block_type == "GOLDEN":
#                 if catch_sound: catch_sound.play()
#                 create_catch_particles(block_x + block_size // 2, block_y + block_size // 2, block_color)
#                 score += 5
#                 combo_streak += 1
#                 block_speed += 0.3
#             else:
#                 if catch_sound: catch_sound.play()
#                 create_catch_particles(block_x + block_size // 2, block_y + block_size // 2, block_color)
#                 score += 1
#                 combo_streak += 1
#                 block_speed += 0.4
#             spawn_new_block()

#         screen.blit(base_background, (0, 0))
#         draw_particles()
#         pygame.draw.rect(screen, BLUE, player_rect, border_radius=5)
        
#         if block_type == "BOMB":
#             pygame.draw.circle(screen, block_color, (block_x + block_size//2, block_y + block_size//2), block_size//2)
#             pygame.draw.circle(screen, BLACK, (block_x + block_size//2, block_y + block_size//2), block_size//4)
#         else:
#             pygame.draw.rect(screen, block_color, block_rect, border_radius=4)

#         # UI Text Labels
#         score_text = font.render(f"Score: {score}", True, WHITE)
#         high_score_text = font.render(f"Hi-Score: {high_score}", True, YELLOW)
#         timer_text = font.render(f"Time: {time_left}s", True, WHITE if time_left > 10 else RED)
#         lives_label = font.render("Lives: ", True, WHITE)
        
#         screen.blit(score_text, (20, 20))
#         screen.blit(high_score_text, (180, 20))
#         screen.blit(timer_text, (SCREEN_WIDTH - 150, 20))
#         screen.blit(lives_label, (SCREEN_WIDTH - 340, 20))
        
#         # 🛠️ FIXED: Text me emoji print karne ke bajaye real red hearts draw ho rahe hain loops se
#         for h in range(lives):
#             draw_real_heart(screen, (SCREEN_WIDTH - 250) + (h * 35), 35, size=16)
        
#         if combo_streak >= 5:
#             combo_text = font.render(f"COMBO x{combo_streak}!", True, NEON_PINK)
#             screen.blit(combo_text, (SCREEN_WIDTH // 2 - combo_text.get_width() // 2, 70))

#     # ==========================================
#     # 💀 STATE 3: GAME OVER
#     # ==========================================
#     elif game_state == "GAME_OVER":
#         screen.blit(base_background, (0, 0))
#         over_text = game_over_font.render("GAME OVER", True, BTN_QUIT_COLOR)
#         final_score_text = font.render(f"Your Final Score: {score}", True, WHITE)
#         best_score_text = font.render(f"Best Score: {high_score}", True, YELLOW)
        
#         screen.blit(over_text, (SCREEN_WIDTH // 2 - over_text.get_width() // 2, 130))
#         screen.blit(final_score_text, (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2, 230))
#         screen.blit(best_score_text, (SCREEN_WIDTH // 2 - best_score_text.get_width() // 2, 290))
        
#         if restart_btn_rect.collidepoint(mouse_pos):
#             restart_color = BTN_START_HOVER
#             if mouse_clicked:
#                 reset_game()
#                 game_state = "PLAYING"
#         else:
#             restart_color = BTN_START_COLOR

#         if quit_btn_rect.collidepoint(mouse_pos):
#             quit_color = BTN_QUIT_HOVER
#             if mouse_clicked:
#                 running = False
#         else:
#             quit_color = BTN_QUIT_COLOR

#         pygame.draw.rect(screen, restart_color, restart_btn_rect, border_radius=12)
#         pygame.draw.rect(screen, quit_color, quit_btn_rect, border_radius=12)
        
#         r_text = button_font.render("RESTART", True, BLACK)
#         q_text = button_font.render("QUIT GAME", True, WHITE)
        
#         screen.blit(r_text, (restart_btn_rect.x + (restart_btn_rect.width // 2 - r_text.get_width() // 2), restart_btn_rect.y + (restart_btn_rect.height // 2 - r_text.get_height() // 2)))
#         screen.blit(q_text, (quit_btn_rect.x + (quit_btn_rect.width // 2 - q_text.get_width() // 2), quit_btn_rect.y + (quit_btn_rect.height // 2 - q_text.get_height() // 2)))

#     pygame.display.flip()

# pygame.quit()
# sys.exit()


import pygame
import random
import sys

# 1. Pygame ko shuru karna
pygame.init()

# 2. Mobile Responsive Screen settings (Standard 800x600 layout)
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# 3. Rangon (Colors) ke RGB codes
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
BLACK = (10, 10, 12)
YELLOW = (255, 215, 0)
NEON_PINK = (255, 20, 147)
NEON_PURPLE = (138, 43, 226)
RED = (255, 40, 40)
GOLD = (255, 223, 0)
DARK_RED = (150, 0, 0)
GRAY = (100, 100, 100)
LIGHT_GRAY = (170, 170, 170)

# Buttons ke rang
BTN_START_COLOR = (0, 200, 100)
BTN_START_HOVER = (0, 255, 120)
BTN_QUIT_COLOR = (220, 50, 50)
BTN_QUIT_HOVER = (255, 80, 80)

# Normal Colorful Blocks
BLOCK_COLORS = [(50, 255, 50), (255, 128, 0), (0, 255, 255), (255, 50, 255)]

# Retro Grid Background Function
def draw_background(surface):
    # FIXED: Trinket standard surface fill replacement
    pygame.draw.rect(surface, BLACK, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
    for i in range(0, 800, 40):
        pygame.draw.line(surface, (30, 20, 50), (i, 0), (i, 600), 1)
    for i in range(0, 600, 40):
        pygame.draw.line(surface, (30, 20, 50), (0, i), (800, i), 1)

# 4. Global Variables & Setup
high_score = 0
score = 0
lives = 3
combo_streak = 0
time_left = 60
particles = []

# Fonts Setup
font = pygame.font.SysFont("Segoe UI", 26, bold=True)
button_font = pygame.font.SysFont("Segoe UI", 30, bold=True)
title_font = pygame.font.SysFont("Impact", 60)
game_over_font = pygame.font.SysFont("Segoe UI", 70, bold=True)

TIMER_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(TIMER_EVENT, 1000)

# Menu Buttons Positions
start_button_rect = pygame.Rect(290, 460, 220, 60)
restart_btn_rect = pygame.Rect(160, 420, 220, 60)
quit_btn_rect = pygame.Rect(420, 420, 220, 60)

# MOBILE TOUCH BUTTONS (Bade aur responsive for fingers)
left_touch_rect = pygame.Rect(30, 450, 120, 120)
right_touch_rect = pygame.Rect(650, 450, 120, 120)

def reset_game():
    global player_x, player_y, block_x, block_y, block_speed, block_color, block_type
    global score, time_left, lives, combo_streak, particles
    player_x = 350
    player_y = 480
    block_type = "NORMAL"
    block_x = random.randint(0, 770)
    block_y = -30
    block_speed = 5
    block_color = random.choice(BLOCK_COLORS)
    score = 0
    time_left = 60
    lives = 3
    combo_streak = 0
    particles = []

def spawn_new_block():
    global block_x, block_y, block_color, block_type
    block_x = random.randint(0, 770)
    block_y = -30
    rand_val = random.random()
    if rand_val < 0.70:
        block_type = "NORMAL"
        block_color = random.choice(BLOCK_COLORS)
    elif rand_val < 0.85:
        block_type = "GOLDEN"
        block_color = GOLD
    else:
        block_type = "BOMB"
        block_color = DARK_RED

def draw_particles():
    global particles
    for particle in particles[:]:
        particle['x'] += particle['vx']
        particle['y'] += particle['vy']
        particle['vy'] += 0.1
        particle['life'] -= 1
        if particle['life'] <= 0:
            particles.remove(particle)
            continue
        color = (particle['color'][0], particle['color'][1], particle['color'][2])
        pygame.draw.circle(screen, color, (int(particle['x']), int(particle['y'])), 3)

def create_catch_particles(x, y, color):
    for _ in range(10):
        particles.append({
            'x': x, 'y': y,
            'vx': random.uniform(-2, 2), 'vy': random.uniform(-5, -1),
            'life': random.randint(20, 40), 'color': color
        })

def draw_real_heart(surface, x, y, size=16):
    pygame.draw.circle(surface, RED, (x - size//2, y), size//2)
    pygame.draw.circle(surface, RED, (x + size//2, y), size//2)
    points = [(x - size, y + size//6), (x + size + 1, y + size//6), (x, y + size * 1.3)]
    pygame.draw.polygon(surface, RED, points)

player_width = 120  # Slightly wider for easier mobile play
player_height = 25
player_speed = 14   # Faster movement speed for smooth touch response
block_size = 30

game_state = "START_MENU"
reset_game()

# Main Game Loop
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()[0]
    mouse_clicked = False 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_clicked = True
            
        if event.type == TIMER_EVENT and game_state == "PLAYING":
            time_left -= 1
            if time_left <= 0:
                game_state = "GAME_OVER"
                if score > high_score: high_score = score

    # ==========================================
    # STATE 1: START MENU
    # ==========================================
    if game_state == "START_MENU":
        draw_background(screen)
        
        title_shadow = title_font.render("CATCH THE BLOCKS!", True, NEON_PURPLE)
        title_text = title_font.render("CATCH THE BLOCKS!", True, NEON_PINK)
        screen.blit(title_shadow, (400 - title_text.get_width() // 2 + 4, 104))
        screen.blit(title_text, (400 - title_text.get_width() // 2, 100))

        placeholder_rect = pygame.Rect(250, 180, 300, 80)
        pygame.draw.rect(screen, (40, 30, 70), placeholder_rect)
        pygame.draw.rect(screen, NEON_PINK, placeholder_rect, 2)
        img_subtext = font.render("READY TO PLAY?", True, WHITE)
        screen.blit(img_subtext, (400 - img_subtext.get_width() // 2, 205))

        rules_text1 = font.render("Catch Colorful Blocks (+1) & Golden Blocks (+5)", True, WHITE)
        rules_text2 = font.render("Only BOMBS cost 1 Life! Missed blocks are FREE.", True, YELLOW)
        screen.blit(rules_text1, (400 - rules_text1.get_width() // 2, 290))
        screen.blit(rules_text2, (400 - rules_text2.get_width() // 2, 340))

        if start_button_rect.collidepoint(mouse_pos):
            current_btn_color = BTN_START_HOVER
            if mouse_clicked:
                reset_game()
                game_state = "PLAYING"
        else:
            current_btn_color = BTN_START_COLOR

        pygame.draw.rect(screen, current_btn_color, start_button_rect)
        btn_text = button_font.render("START GAME", True, BLACK)
        screen.blit(btn_text, (start_button_rect.x + (start_button_rect.width // 2 - btn_text.get_width() // 2), 
                               start_button_rect.y + (start_button_rect.height // 2 - btn_text.get_height() // 2)))

    # ==========================================
    # STATE 2: PLAYING (MOBILE COMPATIBLE)
    # ==========================================
    elif game_state == "PLAYING":
        # 1. Keyboard Controls (Backup)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0: player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - player_width: player_x += player_speed

        # 2. Mobile Touch Controls (Continuous hold mechanism)
        if mouse_pressed:
            if left_touch_rect.collidepoint(mouse_pos) and player_x > 0:
                player_x -= player_speed
            if right_touch_rect.collidepoint(mouse_pos) and player_x < SCREEN_WIDTH - player_width:
                player_x += player_speed

        block_y += block_speed
        
        if block_y > SCREEN_HEIGHT:
            combo_streak = 0
            spawn_new_block()

        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        block_rect = pygame.Rect(block_x, block_y, block_size, block_size)

        if player_rect.colliderect(block_rect):
            if block_type == "BOMB":
                lives -= 1
                combo_streak = 0
                pygame.draw.rect(screen, RED, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
                pygame.display.flip()
                pygame.time.delay(150)
                if lives <= 0:
                    game_state = "GAME_OVER"
                    if score > high_score: high_score = score
            elif block_type == "GOLDEN":
                create_catch_particles(block_x + block_size // 2, block_y + block_size // 2, block_color)
                score += 5
                combo_streak += 1
                block_speed += 0.3
            else:
                create_catch_particles(block_x + block_size // 2, block_y + block_size // 2, block_color)
                score += 1
                combo_streak += 1
                block_speed += 0.4
            spawn_new_block()

        draw_background(screen)
        draw_particles()
        pygame.draw.rect(screen, BLUE, player_rect)
        
        if block_type == "BOMB":
            pygame.draw.circle(screen, block_color, (block_x + block_size//2, block_y + block_size//2), block_size//2)
            pygame.draw.circle(screen, BLACK, (block_x + block_size//2, block_y + block_size//2), block_size//4)
        else:
            pygame.draw.rect(screen, block_color, block_rect)

        # UI Rendering for Buttons
        left_color = LIGHT_GRAY if (mouse_pressed and left_touch_rect.collidepoint(mouse_pos)) else GRAY
        right_color = LIGHT_GRAY if (mouse_pressed and right_touch_rect.collidepoint(mouse_pos)) else GRAY
        
        pygame.draw.rect(screen, left_color, left_touch_rect)
        pygame.draw.rect(screen, right_color, right_touch_rect)
        
        font_arrow = pygame.font.SysFont("Arial", 50, bold=True)
        left_arrow_text = font_arrow.render("<", True, WHITE)
        right_arrow_text = font_arrow.render(">", True, WHITE)
        screen.blit(left_arrow_text, (left_touch_rect.x + 40, left_touch_rect.y + 30))
        screen.blit(right_arrow_text, (right_touch_rect.x + 45, right_touch_rect.y + 30))

        # Backward compatibility for old string rendering
        score_text = font.render("Score: " + str(score), True, WHITE)
        high_score_text = font.render("Hi-Score: " + str(high_score), True, YELLOW)
        timer_text = font.render("Time: " + str(time_left) + "s", True, WHITE if time_left > 10 else RED)
        lives_label = font.render("Lives: ", True, WHITE)
        
        screen.blit(score_text, (20, 20))
        screen.blit(high_score_text, (180, 20))
        screen.blit(timer_text, (SCREEN_WIDTH - 150, 20))
        screen.blit(lives_label, (SCREEN_WIDTH - 340, 20))
        
        for h in range(lives):
            draw_real_heart(screen, (SCREEN_WIDTH - 250) + (h * 35), 35, size=16)
        
        if combo_streak >= 5:
            combo_text = font.render("COMBO x" + str(combo_streak) + "!", True, NEON_PINK)
            screen.blit(combo_text, (400 - combo_text.get_width() // 2, 70))

    # ==========================================
    # STATE 3: GAME OVER
    # ==========================================
    elif game_state == "GAME_OVER":
        draw_background(screen)
        over_text = game_over_font.render("GAME OVER", True, BTN_QUIT_COLOR)
        final_score_text = font.render("Your Final Score: " + str(score), True, WHITE)
        best_score_text = font.render("Best Score: " + str(high_score), True, YELLOW)
        
        screen.blit(over_text, (400 - over_text.get_width() // 2, 130))
        screen.blit(final_score_text, (400 - final_score_text.get_width() // 2, 230))
        screen.blit(best_score_text, (400 - best_score_text.get_width() // 2, 290))
        
        if restart_btn_rect.collidepoint(mouse_pos):
            restart_color = BTN_START_HOVER
            if mouse_clicked:
                reset_game()
                game_state = "PLAYING"
        else:
            restart_color = BTN_START_COLOR

        if quit_btn_rect.collidepoint(mouse_pos):
            quit_color = BTN_QUIT_HOVER
            if mouse_clicked:
                running = False
        else:
            quit_color = BTN_QUIT_COLOR

        pygame.draw.rect(screen, restart_color, restart_btn_rect)
        pygame.draw.rect(screen, quit_color, quit_btn_rect)
        
        r_text = button_font.render("RESTART", True, BLACK)
        q_text = button_font.render("QUIT GAME", True, WHITE)
        
        screen.blit(r_text, (restart_btn_rect.x + (restart_btn_rect.width // 2 - r_text.get_width() // 2), restart_btn_rect.y + (restart_btn_rect.height // 2 - r_text.get_height() // 2)))
        screen.blit(q_text, (quit_btn_rect.x + (quit_btn_rect.width // 2 - q_text.get_width() // 2), quit_btn_rect.y + (quit_btn_rect.height // 2 - q_text.get_height() // 2)))

    pygame.display.flip()

pygame.quit()
sys.exit()