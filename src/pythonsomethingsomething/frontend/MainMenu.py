from backend.PState import PState
from backend.rendering.PSprite import PSprite
from backend.UI import UserInterface

class MainMenu(PState):
    def __init__(self):
        super().__init__()


    def onCreate(self):
        super().onCreate()
        self.persistentUpdate = True
        self.openSubState(UserInterface())


        self.add(PSprite.new(0, 0, PSprite._makeGraphic(50, 50, 0xFFFFFFFF)))

    pass