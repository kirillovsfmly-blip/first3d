import pygame
import math

def draw_world(screen, world):
    width, height = screen.get_size()
    project_points = []

    for x, y, z in world.vertices:
        x, z = x * math.cos(world.angle) + z * math.sin(world.angle), z * math.cos(world.angle) - x * math.sin(world.angle)
        z += 4
        x, y = (x / z) * 400 + width / 2, (y / z) * 400 + height / 2
        screen_x = x
        screen_y = y
        project_points.append((screen_x, screen_y))
    for start, end in world.edges:
        pygame.draw.aaline(screen, (255, 255, 255), project_points[start], project_points[end])
