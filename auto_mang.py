import pygame
import random
import sys

# Mängu seadistused
WIDTH, HEIGHT = 480, 640
FPS = 60

# Värvid
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Auto klass
class Car(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 80))
        self.image.fill(GREEN)
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 10
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

# Takistuse klass
class Obstacle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = random.randint(3, 7)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()

# Mängu käivitamine
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Auto mäng")
clock = pygame.time.Clock()

car = Car()
all_sprites = pygame.sprite.Group()
obstacles = pygame.sprite.Group()
all_sprites.add(car)

score = 0
font = pygame.font.SysFont(None, 36)

# Mängu tsükkel
running = True
obstacle_timer = 0
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Takistuste lisamine
    obstacle_timer += 1
    if obstacle_timer > 40:
        obstacle = Obstacle()
        all_sprites.add(obstacle)
        obstacles.add(obstacle)
        obstacle_timer = 0

    # Uuenda
    all_sprites.update()

    # Kontrolli kokkupõrget
    if pygame.sprite.spritecollide(car, obstacles, False):
        running = False

    # Punktide arvestus
    for obs in obstacles:
        if obs.rect.top > HEIGHT:
            score += 1

    # Joonista
    screen.fill(WHITE)
    all_sprites.draw(screen)
    score_text = font.render(f"Punktid: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))
    pygame.display.flip()

pygame.quit()
sys.exit()
