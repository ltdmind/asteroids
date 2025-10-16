import random
from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "lightblue", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += (self.velocity * dt)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        angle = random.uniform(20, 50)
        vector_a = self.velocity.rotate(angle)
        vector_b = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_a = Asteroid(self.position[0], self.position[1], new_radius)
        new_b = Asteroid(self.position[0], self.position[1], new_radius)
        new_a.velocity = vector_a * 1.2
        new_b.velocity = vector_b * 1.2
