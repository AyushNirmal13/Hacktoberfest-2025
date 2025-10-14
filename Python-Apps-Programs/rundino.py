import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🦖 Dino Run")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GROUND_COLOR = (83, 83, 83)
SKY_COLOR = (240, 240, 240)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Font
font = pygame.font.Font(pygame.font.get_default_font(), 24)

# Dino settings
dino_width, dino_height = 60, 60
dino_x = 50
dino_y = HEIGHT - dino_height - 40
dino_y_vel = 0
gravity = 0.8
jump_strength = -15
is_jumping = False

# Obstacles
obstacle_width = 30
obstacle_height = 60
obstacle_speed = 7
obstacle_list = []

# Score
score = 0
high_score = 0

# Function to create new obstacle
def create_obstacle():
    x = WIDTH + random.randint(200, 400)
    y = HEIGHT - obstacle_height - 40
    return pygame.Rect(x, y, obstacle_width, obstacle_height)

# Reset game
def reset_game():
    global obstacle_list, score, dino_y, dino_y_vel, is_jumping
    obstacle_list.clear()
    score = 0
    dino_y = HEIGHT - dino_height - 40
    dino_y_vel = 0
    is_jumping = False
    obstacle_list.append(create_obstacle())

# Start with one obstacle
obstacle_list.append(create_obstacle())

# Main game loop
running = True
game_over = False
while running:
    screen.fill(SKY_COLOR)
    pygame.draw.rect(screen, GROUND_COLOR, (0, HEIGHT - 40, WIDTH, 40))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if not game_over:
                if event.key == pygame.K_SPACE and not is_jumping:
                    dino_y_vel = jump_strength
                    is_jumping = True
            else:
                if event.key == pygame.K_SPACE:
                    game_over = False
                    reset_game()

    if not game_over:
        # Dino jump physics
        dino_y += dino_y_vel
        dino_y_vel += gravity
        if dino_y >= HEIGHT - dino_height - 40:
            dino_y = HEIGHT - dino_height - 40
            is_jumping = False

        dino_rect = pygame.Rect(dino_x, dino_y, dino_width, dino_height)
        pygame.draw.rect(screen, (0, 150, 0), dino_rect)

        # Obstacle movement
        for obs in obstacle_list:
            obs.x -= obstacle_speed
            pygame.draw.rect(screen, (150, 0, 0), obs)

        # Remove and add obstacles
        if obstacle_list and obstacle_list[0].x < -obstacle_width:
            obstacle_list.pop(0)
            obstacle_list.append(create_obstacle())
            score += 1

        # Collision detection
        for obs in obstacle_list:
            if dino_rect.colliderect(obs):
                game_over = True
                if score > high_score:
                    high_score = score

        # Display score
        score_text = font.render(f"Score: {score}", True, BLACK)
        high_text = font.render(f"High Score: {high_score}", True, BLACK)
        screen.blit(score_text, (20, 20))
        screen.blit(high_text, (20, 50))
    else:
        game_over_text = font.render("Game Over! Press SPACE to Restart", True, BLACK)
        score_text = font.render(f"Your Score: {score}", True, BLACK)
        screen.blit(game_over_text, (WIDTH//2 - 180, HEIGHT//2 - 40))
        screen.blit(score_text, (WIDTH//2 - 70, HEIGHT//2))

    pygame.display.update()
    clock.tick(FPS)
