# -*- coding: utf-8 -*-
"""
Created on Tue Nov 10 2026

@author: relay
"""
import pygame
import crystal
global screen
setting = int(input("Enter a Setting | 1. Static 2. Rotation 3. Planetary Model | "))
if setting == 2:
    xyzsetting = input("X Y or Z | ")
pygame.init()
pygame.font.init()
default_font = pygame.font.SysFont("Arial", 45, False)
pygame.display.set_caption("crystalDevs")
screen = pygame.display.set_mode((1280, 720))
crystal.createAxis(640, 0)
window_width = 1280
window_height = 720
clock = pygame.time.Clock()
running = True
px=-50
py=150
pz=500
degree=0
mouse_down = False
mouse_button = 0
D3coordinates = [(100,0,100),(100,100,100),(0,100,100),(0,0,100),(100,0,0),(100,100,0),(0,100,0),(0,0,0)]
D3mesh = [(100,0,100,(255,0,255)),(100,100,100,(0,255,255)),(0,100,100,(255,255,0)),(0,0,100,(255,255,0)),(100,0,0,(0,0,255)),(100,100,0,(0,255,0)),(0,100,0,(255,0,0)),(0,0,0,(255,255,255))]
Earthmesh = [(100,0,100,(0,255,0)),(100,100,100,(0,255,0)),(0,100,100,(0,255,0)),(0,0,100,(0,255,0)),(100,0,0,(0,255,0)),(100,100,0,(0,255,0)),(0,100,0,(0,255,0)),(0,0,0,(0,255,0))]
Moonmesh = [(100,0,100,(255,255,255)),(100,100,100,(255,255,255)),(0,100,100,(255,255,255)),(0,0,100,(255,255,255)),(100,0,0,(255,255,255)),(100,100,0,(255,255,255)),(0,100,0,(255,255,255)),(0,0,0,(255,255,255))]
calcFocalLength = crystal.createFocalLength(90)
D3center = crystal.create3Dcenter(D3mesh)
while running:
    mouse_scroll = "N/A"
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_down = True
                mouse_button = 1
            elif event.button ==2:
                mouse_down = True
                mouse_button = 2
            elif event.button == 3:
                mouse_down = True
                mouse_button = 3
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button in (1, 2, 3):
                mouse_down = False
                mouse_button = 0
        if event.type == pygame.MOUSEWHEEL:
            if event.y > 0:
                mouse_scroll = "U"
                if mouse_button == 0:
                    px += 10
                elif mouse_button == 1:
                    py -= 10
                elif mouse_button == 3:
                    pz += 10
            elif event.y < 0:
                mouse_scroll = "D"
                if mouse_button == 0:
                    px -= 10
                elif mouse_button == 1:
                    py += 10
                elif mouse_button == 3:
                    pz -= 10
    degree += 1
    if degree >= 360:
        degree = 0
    screen.fill((0,0,0))
    if setting == 1:
        crystal.render3DdotPlotMesh(D3mesh, (px, py, pz), calcFocalLength)
        screen.blit(default_font.render("Crystal Cyube :3", True, (255,255,255)), crystal.create3Dcoordinate((px,py-50,pz),calcFocalLength))
    elif setting == 2:
        D3meshcenter = crystal.create3DrenderReadyCenter(D3mesh, (px, py, pz))
        #crystal.render3DdotPlotMesh(crystal.create3DrenderReadyRotatedMesh(D3mesh, (px, py, pz), D3meshcenter, degree, xyzsetting), (0, 0, 0), calcFocalLength)
        #screen.blit(default_font.render("Crystal Cyube :3", True, (255,255,255)), crystal.create3Dcoordinate((crystal.create3DrotatedCoordinate((px,py-50,pz),D3meshcenter,degree,xyzsetting)),calcFocalLength))
        Mooncenter = crystal.create3DrenderReadyCenter(Moonmesh, (px, py, pz))
        crystal.render3DviewportDPM((D3mesh,Moonmesh), ((px+100,py,pz+100),(px,py,pz+10)), calcFocalLength)
    elif setting == 3:
        Earthcenter = crystal.create3DrenderReadyCenter(Earthmesh, (px, py, pz))
        Mooncenter = crystal.create3DrenderReadyCenter(Moonmesh, (px, py, pz))
        crystal.render3DdotPlotMesh(Earthmesh, (px, py, pz), calcFocalLength)
        #crystal.render3DdotPlotMesh((crystal.create3DrenderReadyRotatedMesh((crystal.create3DrenderReadyRotatedMesh(Moonmesh, (px+200, py, pz), Earthcenter, degree, "y")), (0, 0, 0), Mooncenter, 45, "z")), (0, 0, 0), calcFocalLength)
        crystal.render3DdotPlotMesh((crystal.create3DrenderReadyRotatedMesh(Moonmesh, (px+200, py, pz), Earthcenter, degree, "y")), (0, 0, 0), calcFocalLength)
        screen.blit(default_font.render("Moon", True, (255,255,255)), crystal.create3Dcoordinate((crystal.create3DrotatedCoordinate((px+250,py-50,pz+50),Earthcenter,degree,"y")),calcFocalLength))
        screen.blit(default_font.render("Earth", True, (0,255,0)), crystal.create3Dcoordinate((px+50,py-50,pz+50),calcFocalLength))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()