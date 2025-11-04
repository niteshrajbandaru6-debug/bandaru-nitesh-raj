import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Window setup
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zombie Shooter")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Clock
clock = pygame.time.Clock()

# Player setup
player = pygame.Rect(50, HEIGHT//2 - 25, 50, 50)
player_speed = 5

# Bullets and zombies
bullets = []
zombies = []

# Game variables
score = 0
bullet_speed = 7
zombie_speed = 2

# Main loop
running = True
while running:
    clock.tick(60)
    win.fill(BLACK)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet = pygame.Rect(player.right, player.centery - 5, 10, 10)
                bullets.append(bullet)

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player.top > 0:
        player.y -= player_speed
    if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
        player.y += player_speed

    # Bullet movement
    for bullet in bullets[:]:
        bullet.x += bullet_speed
        if bullet.x > WIDTH:
            bullets.remove(bullet)

    # Spawn zombies
    if random.randint(1, 40) == 1:
        zombie = pygame.Rect(WIDTH, random.randint(0, HEIGHT-50), 50, 50)
        zombies.append(zombie)

    # Move zombies
    for zombie in zombies[:]:
        zombie.x -= zombie_speed
        if zombie.x < 0:
            zombies.remove(zombie)

    # Check collisions
    for bullet in bullets[:]:
        for zombie in zombies[:]:
            if bullet.colliderect(zombie):
                bullets.remove(bullet)
                zombies.remove(zombie)
                score += 1
                break

    # Draw everything
    pygame.draw.rect(win, (0, 255, 0), player)
    for bullet in bullets:
        pygame.draw.rect(win, (255, 255, 0), bullet)
    for zombie in zombies:
        pygame.draw.rect(win, RED, zombie)

    # Display score
    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Score: {score}", True, WHITE)
    win.blit(text, (10, 10))

    pygame.display.update()S
