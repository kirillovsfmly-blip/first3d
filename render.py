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
        project_points.append((screen_x, screen_y, z))
    faces_draw = []
    for face, color in zip(world.faces, world.colors):
        p0 = project_points[face[0]]
        p1 = project_points[face[1]]
        p2 = project_points[face[2]]
        p3 = project_points[face[3]]
        avg_z = (p0[2] + p1[2] + p2[2] + p3[2]) / 4
        points = [(p0[0], p0[1]), (p1[0], p1[1]), (p2[0], p2[1]), (p3[0], p3[1])]
        faces_draw.append((avg_z, color, points))
    faces_draw.sort(reverse=True)
    for avg_z, color, points in faces_draw:
        pygame.draw.polygon(screen, color, points)
        pygame.draw.polygon(screen, (0, 0,0), points, 2)
