from pickle import LIST

from pygame.math import Vector2

from circleshape import CircleShape
import pygame
import random

from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position , self.radius, LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")

        new_angle = random.uniform(20, 50)

        first_velocity = self.velocity.rotate(new_angle)
        second_velocity = self.velocity.rotate(-new_angle)

        self.radius -= ASTEROID_MIN_RADIUS

        one_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
        one_asteroid.velocity = first_velocity * 1.2

        two_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
        two_asteroid.velocity = second_velocity * 1.2
