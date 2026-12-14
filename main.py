from this import d

import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
import sys
from shot import Shot


def main():
    print(f"Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)
    asteroidfield = AsteroidField()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


        dt = clock.tick(60) / 1000


        updatable.update(dt)


        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)

            for object in asteroids:
                if object.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
                for shot in shots:
                    if shot.collides_with(object):
                        log_event("asteroid_shot")
                        shot.kill()
                        object.split()


        pygame.display.flip()




if __name__ == "__main__":
    main()
