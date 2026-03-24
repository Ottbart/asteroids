import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state




def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    pygame.init()   
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0
    
    while True:
        log_state()
        screen.fill("black")
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.display.flip()
        dt = game_clock.tick(60) / 1000
        #print(f"time: {dt}")

if __name__ == "__main__":
    main()

    
