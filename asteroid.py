import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_vector_first = self.velocity.rotate(random.uniform(20, 50))
            new_vector_second = self.velocity.rotate(random.uniform(20, 50))
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            new_asteroid_first = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_first.velocity = new_vector_first * 1.2

            new_asteroid_second = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_second.velocity = new_vector_second * 1.2
            