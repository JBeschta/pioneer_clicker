# Pioneer vs. UWLax Football Score Simulator

import os
import random
import pygame

# Make file paths work even when main.py is launched from another folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()
screen = pygame.display.set_mode((600, 700))
pygame.display.set_caption("Pioneer vs. UWLax Football")
title_font = pygame.font.Font(None, 52)
font = pygame.font.Font(None, 42)
small_font = pygame.font.Font(None, 30)
clock = pygame.time.Clock()

# 60% chance of 7, 35% chance of 3, and 5% chance of 2.
def random_score():
    return random.choices([7, 3, 2], weights=[60, 35, 5], k=1)[0]

pioneer_img = pygame.image.load("University-Of-Wisconsin-Platteville-Pioneers-png-logo.png")
uwlax_img = pygame.image.load("UWLax.png")
pioneer_img = pygame.transform.smoothscale(pioneer_img, (220, 220))
uwlax_img = pygame.transform.smoothscale(uwlax_img, (220, 220))

pioneer_rect = pioneer_img.get_rect(center=(150, 250))
uwlax_rect = uwlax_img.get_rect(center=(450, 250))

pioneer_score = 0
uwlax_score = 0
pioneer_last_points = ""
uwlax_last_points = ""

GAME_LENGTH = 60
time_left = GAME_LENGTH
start_ticks = 0
uwlax_score_interval = 2500
last_uwlax_score_tick = 0
game_over = False
difficulty_selected = False

# Faster numbers make UWLax score more often.
difficulties = {
    "Easy": 700,
    "Medium": 400,
    "Hard": 180,
}
difficulty_name = ""

easy_rect = pygame.Rect(150, 230, 300, 55)
medium_rect = pygame.Rect(150, 305, 300, 55)
hard_rect = pygame.Rect(150, 380, 300, 55)
restart_rect = pygame.Rect(210, 665, 180, 30)

def select_difficulty(name):
    global difficulty_selected, difficulty_name, uwlax_score_interval
    global start_ticks, last_uwlax_score_tick
    difficulty_selected = True
    difficulty_name = name
    uwlax_score_interval = difficulties[name]
    start_ticks = pygame.time.get_ticks()
    last_uwlax_score_tick = start_ticks

def restart_game():
    global pioneer_score, uwlax_score, pioneer_last_points, uwlax_last_points
    global game_over, difficulty_selected, difficulty_name, time_left
    pioneer_score = 0
    uwlax_score = 0
    pioneer_last_points = ""
    uwlax_last_points = ""
    game_over = False
    difficulty_selected = False
    difficulty_name = ""
    time_left = GAME_LENGTH

running = True
while running:
    if difficulty_selected:
        elapsed_seconds = (pygame.time.get_ticks() - start_ticks) // 1000
        time_left = max(0, GAME_LENGTH - elapsed_seconds)
        if time_left == 0:
            game_over = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if not difficulty_selected:
                if easy_rect.collidepoint(event.pos):
                    select_difficulty("Easy")
                elif medium_rect.collidepoint(event.pos):
                    select_difficulty("Medium")
                elif hard_rect.collidepoint(event.pos):
                    select_difficulty("Hard")

            elif game_over:
                if restart_rect.collidepoint(event.pos):
                    restart_game()

            elif pioneer_rect.collidepoint(event.pos):
                points = random_score()
                pioneer_score += points
                pioneer_last_points = f"+{points} points"

        if event.type == pygame.KEYDOWN:
            if not difficulty_selected:
                if event.key == pygame.K_1:
                    select_difficulty("Easy")
                elif event.key == pygame.K_2:
                    select_difficulty("Medium")
                elif event.key == pygame.K_3:
                    select_difficulty("Hard")
            elif game_over and event.key == pygame.K_r:
                restart_game()

    # UWLax scores automatically during the game.
    if difficulty_selected and not game_over:
        now = pygame.time.get_ticks()
        if now - last_uwlax_score_tick >= uwlax_score_interval:
            points = random_score()
            uwlax_score += points
            uwlax_last_points = f"+{points} points"
            last_uwlax_score_tick = now

    if not difficulty_selected:
        screen.fill((240, 240, 240))
        title = title_font.render("Select Difficulty", True, (0, 0, 0))
        screen.blit(title, title.get_rect(center=(300, 150)))

        for rect, label, color in (
            (easy_rect, "1 - Easy", (0, 120, 60)),
            (medium_rect, "2 - Medium", (210, 150, 0)),
            (hard_rect, "3 - Hard", (170, 20, 20)),
        ):
            pygame.draw.rect(screen, color, rect, border_radius=12)
            text = font.render(label, True, (255, 255, 255))
            screen.blit(text, text.get_rect(center=rect.center))

        hint = small_font.render("UWLax scores faster on higher difficulty", True, (0, 0, 0))
        screen.blit(hint, hint.get_rect(center=(300, 470)))

    else:
        screen.fill((255, 255, 255))

        # The Pioneer side is blue; the UWLax side is white.
        pygame.draw.rect(screen, (0, 70, 140), (0, 0, 300, 700))
        pygame.draw.rect(screen, (255, 255, 255), (300, 0, 300, 700))

        screen.blit(pioneer_img, pioneer_rect)
        screen.blit(uwlax_img, uwlax_rect)

        pioneer_title = font.render("PIONEERS", True, (255, 255, 255))
        uwlax_title = font.render("UWLAX", True, (145, 0, 35))
        screen.blit(pioneer_title, pioneer_title.get_rect(center=(150, 410)))
        screen.blit(uwlax_title, uwlax_title.get_rect(center=(450, 410)))

        pioneer_score_text = font.render(str(pioneer_score), True, (255, 255, 255))
        uwlax_score_text = font.render(str(uwlax_score), True, (145, 0, 35))
        screen.blit(pioneer_score_text, pioneer_score_text.get_rect(center=(150, 465)))
        screen.blit(uwlax_score_text, uwlax_score_text.get_rect(center=(450, 465)))

        if pioneer_last_points:
            text = small_font.render(pioneer_last_points, True, (255, 255, 255))
            screen.blit(text, text.get_rect(center=(150, 510)))

        if uwlax_last_points:
            text = small_font.render(uwlax_last_points, True, (145, 0, 35))
            screen.blit(text, text.get_rect(center=(450, 510)))

        instruction = small_font.render("Click the Pioneer logo to score!", True, (255, 255, 255))
        instruction_shadow = pygame.Surface(instruction.get_size(), pygame.SRCALPHA)
        instruction_shadow.fill((0, 70, 140, 180))
        if not game_over:
            pygame.draw.rect(screen, (0, 70, 140), (55, 555, 490, 35), border_radius=8)
            screen.blit(instruction, instruction.get_rect(center=(300, 572)))

        time_text = font.render(f"Time: {time_left}", True, (0, 0, 0))
        pygame.draw.rect(screen, (230, 230, 230), (180, 600, 240, 55), border_radius=12)
        screen.blit(time_text, time_text.get_rect(center=(300, 628)))

        difficulty_text = small_font.render(f"Difficulty: {difficulty_name}", True, (0, 0, 0))
        screen.blit(difficulty_text, (10, 665))

        if game_over:
            if pioneer_score > uwlax_score:
                result = "Pioneers win!"
            elif uwlax_score > pioneer_score:
                result = "UWLax wins!"
            else:
                result = "It's a tie!"

            pygame.draw.rect(screen, (255, 255, 255), (130, 20, 340, 55), border_radius=12)
            pygame.draw.rect(screen, (0, 0, 0), (130, 20, 340, 55), 3, border_radius=12)
            result_text = font.render(result, True, (0, 0, 0))
            screen.blit(result_text, result_text.get_rect(center=(300, 47)))

            pygame.draw.rect(screen, (0, 70, 140), restart_rect, border_radius=12)
            restart_text = small_font.render("Restart", True, (255, 255, 255))
            screen.blit(restart_text, restart_text.get_rect(center=restart_rect.center))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

# ----- end of Step 5 -----