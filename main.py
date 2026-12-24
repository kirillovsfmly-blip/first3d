import pygame

from game import World
from render import draw_world

running = True
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

world = World()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    world.update()
    screen.fill((20, 20, 30))
    draw_world(screen, world)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
