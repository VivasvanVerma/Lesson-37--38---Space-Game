import math
import random
import pygame

SW = 800
SH = 500
Player_Startx = 370
Player_Starty = 380
Enemy_Start_ymin = 50
Enemy_Start_ymax = 150
Enemy_speedx = 0.3
Enemy_speedy = 10
Bullet_speedy = 3
Collision_distance = 27

pygame.init()

screen = pygame.display.set_mode((SW, SH))
background = pygame.image.load('spacebg.jpg')
background = pygame.transform.scale(background, (SW, SH))

pygame.display.set_caption("Space Invaders")

playerImg = pygame.image.load('spaceship.png')
playerImg = pygame.transform.scale(playerImg, (64, 64))
playerX = Player_Startx
playerY = Player_Starty
playerX_change = 0

enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('scary-alien.png'))
    enemyImg[i] = pygame.transform.scale(enemyImg[i], (64, 64))
    enemyX.append(random.randint(0, SW - 64))
    enemyY.append(random.randint(Enemy_Start_ymin, Enemy_Start_ymax))
    enemyX_change.append(Enemy_speedx)
    enemyY_change.append(Enemy_speedy)  

bulletImg = pygame.image.load('bullet.png')
bulletImg = pygame.transform.scale(bulletImg, (32, 32))
bulletX = 0
bulletY = Player_Starty
bulletX_change = 0
bulletY_change = Bullet_speedy
bullet_state = "ready"

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10
over_font = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x, y):
    score = font.render(f"Score: {score_value}", True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

def player(x, y):
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((enemyX - bulletX)**2 + (enemyY - bulletY)**2)
    return distance < Collision_distance

running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -0.3
            if event.key == pygame.K_RIGHT:
                playerX_change = 0.3
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)
        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
            playerX_change = 0

    playerX += playerX_change
    playerX = max(0, min(playerX, SW - 64))

    for i in range(num_of_enemies):
        if enemyY[i]>340:
            for j in range(num_of_enemies):
                enemyY[j] = 2000
            game_over_text()
            break
        enemyX[i] += enemyX_change[i]
        if enemyX[i]<=0 or enemyX[i]>=SW-64:
            enemyX_change[i]*=-1
            enemyY[i]+= enemyY_change[i]

        if isCollision(enemyX[i], enemyY[i], bulletX, bulletY):
            bulletY = Player_Starty
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = random.randint(0, SW-64)
            enemyY[i] = random.randint(Enemy_Start_ymin, Enemy_Start_ymax)

        enemy(enemyX[i], enemyY[i], i)

    if bulletY <= 0:
        bulletY = Player_Starty
        bullet_state = "ready"
    elif bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    player(playerX, playerY)
    show_score(textX, textY)
    pygame.display.update()
