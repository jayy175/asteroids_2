import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        
        # Generate random angle and rotate velocity
        new_angle = random.uniform(20, 50)
        split_a = self.velocity.rotate(new_angle) * 1.2
        split_b = self.velocity.rotate(-new_angle) * 1.2

        # Calculate new radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two smaller asteroids
        new_asteroid_a = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_b = Asteroid(self.position.x, self.position.y, new_radius)
      
        new_asteroid_a.velocity = split_a
        new_asteroid_b.velocity = split_b