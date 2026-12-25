import pygame
import math

class World:
    def __init__(self):
        self.angle = 0.0
        self.vertices = [
            (-1, 1, 1), (1, 1, 1), (1, -1, 1), (-1, -1, 1),
            (-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)
        ]
        self.edges = [
            (0, 1), (1, 2), (2, 3), (3, 0),
            (4, 5), (5, 6), (6, 7), (7, 4),
            (0, 4), (1, 5), (2, 6), (3, 7)
        ]
        self.faces = [
           (0, 1, 2 ,3),
           (4, 5, 6 ,7),
           (0, 1, 5, 4),
           (3, 2, 6, 7),
           (0, 3, 7, 4),
           (1, 2, 6, 5)
        ]
        self.colors = [(0, 200, 0), (0, 140, 0), (100, 255, 0), (200, 240, 0), (0, 255, 250), (0, 255, 240)]
        self.x = 0.0
        self.y = 0.0
        self.z = 4.0
        self.speed = 0.05

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.z -= math.cos(self.angle) * self.speed
            self.x -= math.sin(self.angle) * self.speed
        if keys[pygame.K_s]:
            self.z += math.cos(self.angle) * self.speed
            self.x += math.sin(self.angle) * self.speed
        if keys[pygame.K_a]:
            self.z -= math.sin(self.angle) * self.speed
            self.x += math.cos(self.angle) * self.speed
        if keys[pygame.K_d]:
            self.z += math.sin(self.angle) * self.speed
            self.x -= math.cos(self.angle) * self.speed
        if keys[pygame.K_SPACE]:
            self.y += self.speed
        if keys[pygame.K_LSHIFT]:
            self.y -= self.speed
        if keys[pygame.K_q]:
            self.angle += 0.05
        if keys[pygame.K_e]:
            self.angle -= 0.05
