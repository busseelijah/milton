import pygame
from pygame.locals import *

pygame.init()

screen = pygame.display.set_mode((1280,720))

clock = pygame.time.Clock()
Milton = pygame.image.load('Fish.png').convert()

while True:
    # Process player inputs.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    # Do logical updates here.
    # ...

    screen.fill("purple")  # Fill the display with a solid color
    screen.blit(Milton, (320, 240))  # Center of a 640x480 screen

    # Render the graphics here.
    # ...

    pygame.display.flip()  # Refresh on-screen display
    clock.tick(60)         # wait until next frame (at 60 FPS)
