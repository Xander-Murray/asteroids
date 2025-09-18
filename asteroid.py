import pygame
from constants import *
from circleshape import CircleShape
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        angle = random.uniform(20.0, 50.0)
        newAst1 = self.velocity.rotate(angle)
        newAst2 = self.velocity.rotate(-angle)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            ast1 = Asteroid(
                self.position.x, self.position.y, (self.radius - ASTEROID_MIN_RADIUS)
            )
            ast2 = Asteroid(
                self.position.x, self.position.y, (self.radius - ASTEROID_MIN_RADIUS)
            )
            ast1.velocity = newAst1 * 1.2
            ast2.velocity = newAst2 * 1.2
