import pygame
import random
from circleshape import *
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (int(self.position.x), int(self.position.y)), self.radius, 2)
        

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return []
        else:
            newangle = random.uniform(20, 50)
            newvel1 = self.velocity.rotate(-newangle)
            newvel2 = self.velocity.rotate(newangle)
            newradius = self.radius - ASTEROID_MIN_RADIUS
            newast1 = Asteroid(int(self.position.x), int(self.position.y), newradius)
            newast2 = Asteroid(int(self.position.x), int(self.position.y), newradius)
            newast1.velocity = newvel1 * 1.2
            newast2.velocity = newvel2 * 1.2
            return [newast1, newast2]