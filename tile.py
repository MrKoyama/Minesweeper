import pygame

class Tile:

    def __init__(self, position, image):

        self.position
        self.image = image
        self.rect = self.image.get_rect(topleft = self.position)

        self.bomb = False
        self.near_bomb = 0