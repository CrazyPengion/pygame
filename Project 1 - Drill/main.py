import pygame as py

# connect other files
import classes

# set up pygame
py.display.set_caption("Driller")
displayWidth = 800
displayHeight = 600
frameLimit = 60
bg = py.display.set_mode((displayWidth, displayHeight))
clock = py.time.Clock()
py.init()

# Main loop
running = True
while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False

    dt = clock.tick(frameLimit) / 1000 # time since last frame in seconds