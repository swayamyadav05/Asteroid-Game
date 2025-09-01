import pygame
from constants import *


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Play Asteroids!")

    color = (0, 0, 0)
    clock = pygame.time.Clock()
    dt = 0

    running = True

    while running:
        screen.fill(color)

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Update the display
        pygame.display.flip()

        # Limit FPS and calculate delta time
        dt = clock.tick(60) / 1000  # convert ms -> seconds
        print(dt)

    pygame.quit()


if __name__ == "__main__":
    main()
