import pygame
import random

score = 0
pygame.init()

# اندازه صفحه بازی
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cross The Road")

clock = pygame.time.Clock()

# رنگ ها
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
GRAY = (100, 100, 100)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
YELLOW = (255, 255, 0)

# ساخت بازیکن
player = pygame.Rect(380, 540, 40, 40)

# ساخت ماشین ها
cars = []

for i in range(4):
    car = pygame.Rect(i * 220, 100, 80, 40)
    cars.append([car, 3])

for i in range(4):
    car = pygame.Rect(i * 220, 250, 80, 40)
    cars.append([car, -3])

for i in range(4):
    car = pygame.Rect(i * 220, 400, 80, 40)
    cars.append([car, 4])


# حلقه اصلی بازی
running = True
win = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # حرکت بازیکن
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                player.y -= 40

            if event.key == pygame.K_DOWN:
                player.y += 40

            if event.key == pygame.K_LEFT:
                player.x -= 40

            if event.key == pygame.K_RIGHT:
                player.x += 40

    # محدود کردن حرکت بازیکن
    if player.x < 0:
        player.x = 0

    if player.x > WIDTH - 40:
        player.x = WIDTH - 40

    if player.y < 0:
        score += 10
        player.x = 380
        player.y = 540

    if player.y > HEIGHT - 40:
        player.y = HEIGHT - 40

    # حرکت ماشین ها
    for car in cars:

        car[0].x += car[1]

        if car[1] > 0 and car[0].x > WIDTH:
            car[0].x = -80

        if car[1] < 0 and car[0].x < -80:
            car[0].x = WIDTH

        # بررسی برخورد بازیکن با ماشین
        if player.colliderect(car[0]):
            player.x = 380
            player.y = 540

    # رسم محیط بازی
    screen.fill(GREEN)

    # رسم خیابان
    pygame.draw.rect(screen, GRAY, (0, 50, WIDTH, 450))

    # رسم خطوط خیابان
    for i in range(0, WIDTH, 80):
        pygame.draw.rect(screen, WHITE, (i, 195, 40, 5))
        pygame.draw.rect(screen, WHITE, (i, 345, 40, 5))

    # رسم ماشین ها
    for car in cars:
        pygame.draw.rect(screen, RED, car[0])

    # رسم بازیکن
    pygame.draw.rect(screen, BLUE, player)

    # نمایش امتیاز

    font = pygame.font.SysFont(None,35)
    text = font.render('score: ' + str(score) , True , WHITE)
    screen.blit(text , (10,10))

    pygame.display.update()

    clock.tick(60)

pygame.quit()