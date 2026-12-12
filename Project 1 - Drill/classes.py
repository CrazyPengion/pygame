import pygame as py
import constants as c

class Player:
    def __init__(self, x, y):
        self.posx = x
        self.posy = y

        self.drillSpeed = 1
        self.drillSize = 1
                
        self.cargoCapacity = 5
        self.heatResistance = 30
        


    #def draw(self, surface):
    #    py.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))

class Block:
    def __init__(self, x, y, type):
        self.posx = x
        self.posy = y
        self.type = type

    def draw(self, surface):
        if self.type == c.GRASS:
            py.draw.rect(surface, (32, 230, 85), (self.posx, self.posy, 20, 20))
        elif self.type == c.DIRT:
            py.draw.rect(surface, (153, 61, 11), (self.posx, self.posy, 20, 20))
        elif self.type == c.ROCK:
            py.draw.rect(surface, (181, 181, 181), (self.posx, self.posy, 20, 20))
        elif self.type == c.HARD_ROCK:
            py.draw.rect(surface, (145, 145, 145), (self.posx, self.posy, 20, 20))
        elif self.type == c.HARDER_ROCK:
            py.draw.rect(surface, (112, 112, 112), (self.posx, self.posy, 20, 20))
        elif self.type == c.HARDEST_ROCK:
            py.draw.rect(surface, (84, 84, 84), (self.posx, self.posy, 20, 20))

        elif self.type == c.COAL:
            py.draw.rect(surface, (31, 31, 31), (self.posx, self.posy, 20, 20))
        elif self.type == c.COPPER:
            py.draw.rect(surface, (196, 98, 0), (self.posx, self.posy, 20, 20))
        elif self.type == c.IRON:
            py.draw.rect(surface, (222, 219, 215), (self.posx, self.posy, 20, 20))
        elif self.type == c.GOLD:
            py.draw.rect(surface, (241, 245, 22), (self.posx, self.posy, 20, 20))
        elif self.type == c.DIAMOND:
            py.draw.rect(surface, (14, 126, 237), (self.posx, self.posy, 20, 20))