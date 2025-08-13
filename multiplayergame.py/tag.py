import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tag Game")

# Colors
RED = (255, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)

# Clock
clock = pygame.time.Clock()

# Player settings
player_size = 40
player_speed = 5

# Player rectangles
tagger = pygame.Rect(100, 100, player_size, player_size)
runner = pygame.Rect(600, 400, player_size, player_size)

# Main loop
while True:
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Tagger controls (WASD)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        tagger.y -= player_speed
    if keys[pygame.K_s]:
        tagger.y += player_speed
    if keys[pygame.K_a]:
        tagger.x -= player_speed
    if keys[pygame.K_d]:
        tagger.x += player_speed

    # Runner controls (Arrow keys)
    if keys[pygame.K_UP]:
        runner.y -= player_speed
    if keys[pygame.K_DOWN]:
        runner.y += player_speed
    if keys[pygame.K_LEFT]:
        runner.x -= player_speed
    if keys[pygame.K_RIGHT]:
        runner.x += player_speed

    # Draw players
    pygame.draw.rect(screen, RED, tagger)
    pygame.draw.rect(screen, BLUE, runner)

    pygame.display.flip()
    clock.tick(60)
