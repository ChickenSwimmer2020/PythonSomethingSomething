import pygame
from pygame.color import Color
from pygame.surface import Surface
from backend.AssetLoader import AssetLoader
from backend.AssetLoader import AssetType




class PSprite(pygame.sprite.Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)
        self.position = (0, 0)
    

    @staticmethod
    def _loadGraphic(path:str)->Surface:
        return AssetLoader.getAsset(path, AssetType.IMAGE)

    @staticmethod
    def _makeGraphic(width:float, height:float, color:Color):
        madeSurface = Surface(size=(width, height))
        madeSurface.fill(color=color)
        return madeSurface



    @property
    def position(self):
        return self._balance#

    @position.setter
    def position(self, value:tuple):
        if(self.image == None):
            print("Cant update position, `image` is null.")
            return
        self.rect = self.image.get_rect(topleft=(value[0], value[1]))
        self._balance = value



    @staticmethod
    def new(x:float, y:float, graphic:str | Surface)->PSprite:
        newSprite = PSprite()
        if(type(graphic) is str):
            newSprite.image = PSprite._loadGraphic(graphic)
        else:
            newSprite.image = graphic
        
        newSprite.rect = newSprite.image.get_rect(topleft=(x, y))
        newSprite.position = (x, y)
        return newSprite

    def update(self, elapsed:float):
        pass #donothing