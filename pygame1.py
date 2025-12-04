import pygame
import sys

pygame.init()

# Window
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
# 
# Player 
p1_x = 100 
p1_y = 100 
p1_size = 50 
p1_speed = 5 
# Enemy 
p2_x = 300 
p2_y = 200
p2_size = 50

# # Load images
# player1_img = pygame.image.load("rabbit.png")
# player1_img = pygame.transform.scale(player1_img, (50, 50))

# player2_img = pygame.image.load("cool.png")
# player2_img = pygame.transform.scale(player2_img, (50, 50))

# Player 1
p1_x = 100
p1_y = 100
p1_size = 50
p1_speed = 5

# Player 2
p2_x = 500
p2_y = 300
p2_size = 50
p2_speed = 5

collision = False

running = True
while running:
    clock.tick(60)

    # Quit
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # === Player 1 Movement (Arrow keys) ===
    if keys[pygame.K_LEFT]:
        p1_x -= p1_speed
    if keys[pygame.K_RIGHT]:
        p1_x += p1_speed
    if keys[pygame.K_UP]:
        p1_y -= p1_speed
    if keys[pygame.K_DOWN]:
        p1_y += p1_speed

    # === Player 2 Movement (WASD) ===
    if keys[pygame.K_a]:
        p2_x -= p2_speed
    if keys[pygame.K_d]:
        p2_x += p2_speed
    if keys[pygame.K_w]:
        p2_y -= p2_speed
    if keys[pygame.K_s]:
        p2_y += p2_speed

    # Rectangles
    p1_rect = pygame.Rect(p1_x, p1_y, p1_size, p1_size)
    p2_rect = pygame.Rect(p2_x, p2_y, p2_size, p2_size)

    # Collision check (only IF)
    if p1_rect.colliderect(p2_rect):
        collision = True
    if not p1_rect.colliderect(p2_rect):
        collision = False

    # Background color
    if collision:
        screen.fill((255, 100, 0))   # Orange when collide
    if not collision:
        screen.fill((0, 0, 0))       # Black normally

    # # Draw players
    # screen.blit(player1_img, (p1_x, p1_y))
    # screen.blit(player2_img, (p2_x, p2_y))

  # Draw players
    pygame.draw.rect(screen, (0, 150, 255), p1_rect) # player 
    pygame.draw.rect(screen, (255, 0, 0), p2_rect) # enemy
    pygame.display.flip()

pygame.quit()
sys.exit()
