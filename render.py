import pygame
import math

import game

def draw_world(screen, world):
    width, height = screen.get_size()
    project_points = []

    for x, y, z in world.vertices:
        x += world.x
        y += world.y
        z += world.z
        x, z = x * math.cos(world.angle) - z * math.sin(world.angle),z * math.cos(world.angle) + x * math.sin(world.angle)
        x, y = (x / z) * 400 + width / 2, (y / z) * 400 + height / 2
        if z <= 0.1: return
        screen_x = x
        screen_y = y
        project_points.append((screen_x, screen_y))
    for start, end in world.edges:
        pygame.draw.aaline(screen, (255, 255, 255), project_points[start], project_points[end])
