import pygame
from constants import *
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    dt = 0.0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)


    while True:
        log_state()
        clock = pygame.time.Clock()
        screen.fill("black")
        player.draw(screen)

        player.update(dt)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        


        pygame.display.flip()
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
