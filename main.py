
import pygame

pygame.init()

screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Centipede")

clock = pygame.time.Clock()

bug_x = 300
bug_y = 300

x_change = 0
y_change = 0

running = True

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

    bug_x = bug_x + x_change
    bug_y = bug_y + y_change

    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, (0, 255, 0), (bug_x, bug_y, 20, 20))

    pygame.display.update()

pygame.quit()
