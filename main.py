import pygame
import pygame as pg

pg.init()

window_size = (1280, 720)
cam_size = (360, 180)
speed = 1
simSchritte = 100 # bestimmt geschwindigkeit der simulation
zoom = window_size[0] // cam_size[0]

screen = pg.display.set_mode(window_size)
camera = pg.Surface(cam_size)
clock = pg.time.Clock()
running = True
dt = 0

ant_pos = pg.Vector2(camera.get_width() / 2, camera.get_height() / 2)

ant_rot = (0, -1)

def ant_logic(pos, rot):

    pixel = camera.get_at((int(pos.x), int(pos.y)))

    if pixel == (255, 255, 255, 255):
        camera.set_at((int(pos.x), int(pos.y)), (0, 0, 0, 255))
        rot = (-rot[1], rot[0])

    else:
        camera.set_at((int(pos.x), int(pos.y)), (255, 255, 255, 255))
        rot = (rot[1], -rot[0])

    return rot

camera.fill("white")

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    scaled = pg.transform.scale(camera, window_size)
    screen.blit(scaled, (0, 0))
    for i in range(simSchritte):
        ant_rot = ant_logic(ant_pos, ant_rot)
        ant_pos += ant_rot
        if ant_pos.x < 0:
            ant_pos.x = cam_size[0] -1
        if ant_pos.x >= cam_size[0]:
            ant_pos.x = 0
        if ant_pos.y < 0:
            ant_pos.y = cam_size[1] -1
        if ant_pos.y >= cam_size[1]:
            ant_pos.y = 0

    pygame.display.flip()
    print(ant_pos)
    dt = clock.tick(60) / 1000

pygame.quit()