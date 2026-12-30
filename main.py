
import pygame
import random
import math
import sys

pygame.init()

# Screen settings
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SHADOW ESCAPE")

clock = pygame.time.Clock()

# Colors
BLACK = (15, 15, 25)
WHITE = (255, 255, 255)
GREEN = (50, 220, 100)
RED = (230, 50, 50)
YELLOW = (255, 220, 0)
BLUE = (50, 150, 255)
PURPLE = (150, 50, 220)

font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 55, bold=True)

# Game variables
player = pygame.Rect(100, 100, 35, 35)
player_speed = 5
health = 100
score = 0
level = 1
game_state = "MENU"

# Enemy creation
enemies = []

def create_enemies(count):
    global enemies
    enemies = []

    for i in range(count):
        enemy = pygame.Rect(
            random.randint(250, WIDTH - 50),
            random.randint(50, HEIGHT - 50),
            30, 30
        )
        enemies.append(enemy)

# Coins
coins = []

def create_coins(count):
    global coins
    coins = []

    for i in range(count):
        coins.append(
            pygame.Rect(
                random.randint(50, WIDTH - 40),
                random.randint(50, HEIGHT - 40),
                18, 18
            )
        )

create_enemies(3)
create_coins(8)

# Obstacles
walls = [
    pygame.Rect(200, 100, 30, 300),
    pygame.Rect(400, 0, 30, 250),
    pygame.Rect(600, 250, 30, 300),
    pygame.Rect(250, 450, 250, 25)
]

def draw_text(text, font, color, x, y):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))

def move_player(keys):
    old_x = player.x
    old_y = player.y

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player.x -= player_speed

    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.x += player_speed

    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player.y -= player_speed

    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player.y += player_speed

    player.clamp_ip(screen.get_rect())

    # Wall collision
    for wall in walls:
        if player.colliderect(wall):
            player.x = old_x
            player.y = old_y
            break

def move_enemies():
    global health

    for enemy in enemies:
        dx = player.centerx - enemy.centerx
        dy = player.centery - enemy.centery

        distance = math.hypot(dx, dy)

        if distance > 0:
            speed = 1.2 + level * 0.3
            enemy.x += int(dx / distance * speed)
            enemy.y += int(dy / distance * speed)

        if player.colliderect(enemy):
            health -= 0.5

def draw_game():
    screen.fill(BLACK)

    # Grid background
    for x in range(0, WIDTH, 50):
        pygame.draw.line(screen, (30, 30, 45),
                         (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, 50):
        pygame.draw.line(screen, (30, 30, 45),
                         (0, y), (WIDTH, y))

    # Draw walls
    for wall in walls:
        pygame.draw.rect(screen, PURPLE, wall)

    # Draw coins
    for coin in coins:
        pygame.draw.ellipse(screen, YELLOW, coin)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy, border_radius=8)

    # Draw player
    pygame.draw.rect(screen, GREEN, player, border_radius=8)

    # HUD
    draw_text(f"Health: {int(health)}", font, WHITE, 20, 15)
    draw_text(f"Score: {score}", font, YELLOW, 220, 15)
    draw_text(f"Level: {level}", font, BLUE, 400, 15)

    pygame.display.flip()

def menu():
    screen.fill(BLACK)

    draw_text("SHADOW ESCAPE", big_font,
              GREEN, 220, 170)

    draw_text("Press ENTER to Start",
              font, WHITE, 340, 280)

    draw_text("Use WASD or Arrow Keys to Move",
              font, YELLOW, 250, 340)

    pygame.display.flip()

def game_over():
    screen.fill(BLACK)

    draw_text("GAME OVER", big_font, RED, 290, 200)

    draw_text(f"Final Score: {score}",
              font, WHITE, 360, 290)

    draw_text("Press R to Restart",
              font, YELLOW, 330, 350)

    pygame.display.flip()

# Main game loop
running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_state == "MENU":
                if event.key == pygame.K_RETURN:
                    game_state = "PLAYING"

            elif game_state == "PLAYING":
                if event.key == pygame.K_p:
                    game_state = "PAUSED"

            elif game_state == "PAUSED":
                if event.key == pygame.K_p:
                    game_state = "PLAYING"

            elif game_state == "GAMEOVER":
                if event.key == pygame.K_r:
                    player.x, player.y = 100, 100
                    health = 100
                    score = 0
                    level = 1
                    create_enemies(3)
                    create_coins(8)
                    game_state = "PLAYING"

    if game_state == "MENU":
        menu()

    elif game_state == "PLAYING":

        keys = pygame.key.get_pressed()
        move_player(keys)
        move_enemies()

        # Collect coins
        for coin in coins[:]:
            if player.colliderect(coin):
                coins.remove(coin)
                score += 10

        # Next level
        if len(coins) == 0:
            level += 1
            create_coins(5 + level * 2)
            create_enemies(2 + level)

            player.x, player.y = 100, 100

        if health <= 0:
            game_state = "GAMEOVER"

        draw_game()

    elif game_state == "PAUSED":
        screen.fill(BLACK)
        draw_text("GAME PAUSED", big_font,
                  YELLOW, 250, 230)
        draw_text("Press P to Resume",
                  font, WHITE, 340, 320)
        pygame.display.flip()

    elif game_state == "GAMEOVER":
        game_over()

pygame.quit()
sys.exit()
