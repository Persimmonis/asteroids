from logger import log_event
import pygame
import random
from circleshape import CircleShape
from constants import *
class Asteroid(CircleShape):
    def __init__(self, x:float, y:float,radius:float) -> None:
        super().__init__(x, y, radius)
        
   
    
    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH) 

    def update(self, dt):
        self.position = self.position + (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first_asteroid_vel = self.velocity.rotate(angle)
            second_asteroid_vel = self.velocity.rotate(angle * -1)
            self.radius = self.radius - ASTEROID_MIN_RADIUS
            new_first_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
            new_second_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
            new_first_asteroid.velocity = first_asteroid_vel * 1.2
            new_second_asteroid.velocity = second_asteroid_vel * 1.2
