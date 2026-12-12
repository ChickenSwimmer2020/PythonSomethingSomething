from pygame.surface import Surface
from backend.PState import PSubState
from backend.rendering.PSprite import PSprite

class UserInterface(PSubState):
    def __init__(self, bgColor = (0, 0, 0, 0)):
        super().__init__(bgColor)


    def onCreate(self):
        super().onCreate()

        self.add(PSprite.new(20, 20, PSprite._makeGraphic(80, 80, 0xFFFF0000)))

    def updateLoop(rSurface:Surface, delta:float):
        

        #pygame.draw.rect(surface=rSurface, color="red", rect=(5, 20, 80, 80))
        pass