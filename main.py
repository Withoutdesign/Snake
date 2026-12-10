import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Worm Game")

clock = pygame.time.Clock()

worm = [(300, 300)]
bug_x = 300
bug_y = 300

food_x = 100
food_y = 100

x_change = 0
y_change = 0

score = 0
lost = False
running = True

bronze = pygame.image.load("images/star3.png")
silver = pygame.image.load("images/star2.png")
gold = pygame.image.load("images/star1.png")

while running:

    clock.tick(10)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                x_change = 0
                y_change = -20

            if event.key == pygame.K_DOWN:
                x_change = 0
                y_change = 20

            if event.key == pygame.K_LEFT:
                x_change = -20
                y_change = 0

            if event.key == pygame.K_RIGHT:
                x_change = 20
                y_change = 0

    if lost == False:

        x = worm[0][0] + x_change
        y = worm[0][1] + y_change

        worm.insert(0, (x, y))

        if x == food_x and y == food_y:

            score = score + 1

            food_x = random.randrange(0, 600, 20)
            food_y = random.randrange(0, 600, 20)

        else:
            worm.pop()

        if x < 0 or x >= 600 or y < 0 or y >= 600:
            lost = True

        if (x, y) in worm[1:]:
            lost = True

    background = pygame.image.load("images/dirt.png")
    screen.blit(background, (0, 0))

    for part in worm:
        pygame.draw.rect(screen, (249, 84, 128), (part[0], part[1], 20, 20))

    pygame.draw.rect(screen, (255, 0, 0),
        (food_x, food_y, 20, 20))

    font = pygame.font.SysFont(None, 30)
    text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(text, (10, 10))

    lost_font = pygame.font.SysFont(None, 60)

    if lost == True:
        text = lost_font.render("Game Over!", True, (255, 255, 255))

        x = (600 - text.get_width()) // 2
        y = (600 - text.get_height()) // 2

        screen.blit(text, (x, y))

    if score >= 10:
        screen.blit(bronze, (526, 10))

    if score >= 20:
        screen.blit(silver, (526, 80))

    if score >= 30:
        screen.blit(gold, (526, 150))

    pygame.display.update()

pygame.quit()