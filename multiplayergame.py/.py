import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
GROUND_LEVEL = HEIGHT - 40  # Ground Y position
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tag Game")

# Colors
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
WHITE = (255, 255, 255)
GREY = (150, 150, 150)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()

# Player settings
player_size = 40
player_speed = 5
gravity = 2

# Game variables
players = []
bg_color = WHITE
game_time = 60
start_ticks = None
stage = "menu"
num_players = 2
crown_holder_index = 0  # Player who currently has the crown

# Helper: draw text
def draw_text(text, size, color, x, y):
    font = pygame.font.SysFont(None, size)
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

# Helper: draw button
def draw_button(text, rect, color, hover_color, mouse_pos):
    if rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, hover_color, rect, border_radius=8)
    else:
        pygame.draw.rect(screen, color, rect, border_radius=8)
    draw_text(text, 30, BLACK, rect.x + 15, rect.y + 15)

# Buttons
btn_2 = pygame.Rect(200, 200, 120, 60)
btn_3 = pygame.Rect(350, 200, 120, 60)
btn_4 = pygame.Rect(500, 200, 120, 60)

btn_white = pygame.Rect(250, 300, 150, 60)
btn_grey  = pygame.Rect(450, 300, 150, 60)

btn_60  = pygame.Rect(200, 400, 120, 60)
btn_120 = pygame.Rect(350, 400, 120, 60)
btn_180 = pygame.Rect(500, 400, 120, 60)

# Player controls mapping
controls = [
    {"up": pygame.K_w, "down": pygame.K_s, "left": pygame.K_a, "right": pygame.K_d},      
    {"up": pygame.K_UP, "down": pygame.K_DOWN, "left": pygame.K_LEFT, "right": pygame.K_RIGHT},  
    {"up": pygame.K_i, "down": pygame.K_k, "left": pygame.K_j, "right": pygame.K_l},      
    {"up": pygame.K_t, "down": pygame.K_g, "left": pygame.K_f, "right": pygame.K_h},      
]

colors = [RED, BLUE, YELLOW, PURPLE]

# --------- MAIN LOOP ---------
while True:
    screen.fill(WHITE if stage != "game" else bg_color)
    mouse_pos = pygame.mouse.get_pos()

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # --- MENU STAGE ---
        if stage == "menu":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_2.collidepoint(event.pos):
                    num_players = 2
                    stage = "color_select"
                elif btn_3.collidepoint(event.pos):
                    num_players = 3
                    stage = "color_select"
                elif btn_4.collidepoint(event.pos):
                    num_players = 4
                    stage = "color_select"

        # --- COLOR SELECT STAGE ---
        elif stage == "color_select":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_white.collidepoint(event.pos):
                    bg_color = WHITE
                    stage = "time_select"
                elif btn_grey.collidepoint(event.pos):
                    bg_color = GREY
                    stage = "time_select"

        # --- TIME SELECT STAGE ---
        elif stage == "time_select":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_60.collidepoint(event.pos):
                    game_time = 60
                elif btn_120.collidepoint(event.pos):
                    game_time = 120
                elif btn_180.collidepoint(event.pos):
                    game_time = 180

                if btn_60.collidepoint(event.pos) or btn_120.collidepoint(event.pos) or btn_180.collidepoint(event.pos):
                    start_ticks = pygame.time.get_ticks()
                    # Place players on ground at start
                    players = [pygame.Rect(100+150*i, GROUND_LEVEL, player_size, player_size) for i in range(num_players)]
                    crown_holder_index = 0  # Start with player 0 having the crown
                    stage = "game"

    # --------- MENU ---------
    if stage == "menu":
        draw_text("Choose Number of Players", 50, BLACK, 180, 100)
        draw_button("2 Players", btn_2, GREY, YELLOW, mouse_pos)
        draw_button("3 Players", btn_3, GREY, YELLOW, mouse_pos)
        draw_button("4 Players", btn_4, GREY, YELLOW, mouse_pos)

    # --------- COLOR SELECT ---------
    elif stage == "color_select":
        draw_text("Choose Background Color", 50, BLACK, 200, 200)
        draw_button("White", btn_white, WHITE, GREY, mouse_pos)
        draw_button("Grey", btn_grey, GREY, YELLOW, mouse_pos)

    # --------- TIME SELECT ---------
    elif stage == "time_select":
        draw_text("Choose Countdown Time", 50, BLACK, 220, 300)
        draw_button("60s", btn_60, GREY, YELLOW, mouse_pos)
        draw_button("120s", btn_120, GREY, YELLOW, mouse_pos)
        draw_button("180s", btn_180, GREY, YELLOW, mouse_pos)

    # --------- GAME ---------
    elif stage == "game":
        # Countdown
        seconds = game_time - (pygame.time.get_ticks() - start_ticks) // 1000
        if seconds <= 0:
            stage = "menu"  # Restart after time
        else:
            draw_text(f"Time Left: {seconds}s", 40, BLACK, 10, 10)

            keys = pygame.key.get_pressed()
            for i, player in enumerate(players):
                control = controls[i]
                moved = False

                if keys[control["up"]]:
                    player.y -= player_speed
                    moved = True
                if keys[control["down"]]:
                    player.y += player_speed
                    moved = True
                if keys[control["left"]]:
                    player.x -= player_speed
                    moved = True
                if keys[control["right"]]:
                    player.x += player_speed
                    moved = True

                # Free fall if not moved
                if not moved:
                    player.y += gravity

                # Stop players at ground level
                if player.y > GROUND_LEVEL:
                    player.y = GROUND_LEVEL

            # --- Crown transfer mechanic ---
            crown_holder = players[crown_holder_index]
            for i, player in enumerate(players):
                if i != crown_holder_index and crown_holder.colliderect(player):
                    crown_holder_index = i  # Crown moves to touching player

            # Draw players
            for i, player in enumerate(players):
                pygame.draw.rect(screen, colors[i], player)
                if i == crown_holder_index:
                    # Draw crown above the head
                    pygame.draw.circle(screen, YELLOW, (player.x + player_size//2, player.y - 10), 10)

    pygame.display.flip()
    clock.tick(60)
