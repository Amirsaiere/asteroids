import pygame
import sys
from logger import log_state, log_event
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot



def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group() 
    drawable =  pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    p1 = Player(x = SCREEN_WIDTH/2,y = SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,updatable,drawable)
    af = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill('black')
        updatable.update(dt)
        for ast in asteroids:
            if ast.collides_with(p1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for ast in asteroids:
            for sht in shots:
                if ast.collides_with(sht):
                    log_event("asteroid_shot")
                    sht.kill()
                    ast.split()

        for d in drawable:
            d.draw(screen)
        pygame.display.flip()
        delta = clock.tick(60)
        dt = delta/1000


if __name__ == "__main__":
    main()
