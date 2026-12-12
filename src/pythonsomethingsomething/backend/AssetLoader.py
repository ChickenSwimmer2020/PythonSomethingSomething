from enum import Enum
import os
from pygame.surface import Surface
import pygame

class AssetType(Enum):
    IMAGE = ".png"



class AssetLoader:
    def loadImageAsset(path:str) -> Surface:
        imgPath = os.path.join("assets", path)
        return pygame.image.load(imgPath).convert_alpha()

    def getAsset(path:str, aType:AssetType):
        match aType:
            case AssetType.IMAGE:
                returnObject:Surface = AssetLoader.loadImageAsset(path)
                return returnObject
            case _:
                print('Unknown asset type, aborting')
                return None
        pass
    pass


