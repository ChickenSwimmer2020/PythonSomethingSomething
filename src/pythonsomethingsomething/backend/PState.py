from __future__ import annotations
import pygame
from pygame.sprite import Group
from backend.rendering.PSprite import PSprite


class PState:
    current: PState | None = None
    _pending: PState | None = None

    def __init__(self):
        self.members = Group()
        self.subState: PSubState | None = None
        self.persistentUpdate = False
        self.persistentDraw = True
        self._pendingSub: PSubState | None = None
        self._closeSubRequested = False

    @staticmethod
    def switchState(state: PState):
        PState._pending = state

    @staticmethod
    def _applyPending():
        if PState._pending is None:
            return
        if PState.current is not None:
            PState.current._destroy()
        PState.current = PState._pending
        PState._pending = None
        PState.current.onCreate()

    #substates
    def openSubState(self, sub: PSubState):
        self._pendingSub = sub

    def closeSubState(self):
        self._closeSubRequested = True

    def _applySubChanges(self):
        if self._closeSubRequested:
            self._closeSubRequested = False
            if self.subState is not None:
                self.subState._destroy()
                self.subState.parent = None
                self.subState = None
                self.onSubStateClose()

        if self._pendingSub is not None:
            sub, self._pendingSub = self._pendingSub, None
            if self.subState is not None:
                self.subState._destroy()
            self.subState = sub
            sub.parent = self
            sub.onCreate()
            self.onSubStateOpen(sub)

    def add(self, sprite: PSprite) -> PSprite:
        self.members.add(sprite)
        return sprite

    def remove(self, sprite: PSprite):
        self.members.remove(sprite)

    #internal, called by the main loop
    def _tick(self, elapsed: float):
        self._applySubChanges()
        if self.subState is None or self.persistentUpdate:
            self.update(elapsed)
        if self.subState is not None:
            self.subState._tick(elapsed)

    def _render(self, screen: pygame.Surface):
        if self.subState is None or self.persistentDraw:
            self.draw(screen)
        if self.subState is not None:
            self.subState._render(screen)

    def _handleEvent(self, event: pygame.event.Event):
        if self.subState is not None:
            self.subState._handleEvent(event)
        else:
            self.handleEvent(event)

    def _destroy(self):
        if self.subState is not None:
            self.subState._destroy()
            self.subState = None
        self.onDestroy()
        self.members.empty()

    #overridables
    def onCreate(self): pass
    def onDestroy(self): pass
    def onSubStateOpen(self, sub: PSubState): pass
    def onSubStateClose(self): pass
    def handleEvent(self, event: pygame.event.Event): pass

    def update(self, elapsed: float):
        self.members.update(elapsed)

    def draw(self, screen: pygame.Surface):
        self.members.draw(screen)


class PSubState(PState):
    def __init__(self, bgColor: tuple[int, int, int, int] = (0, 0, 0, 0)):
        super().__init__()
        self.parent: PState | None = None
        self.bgColor = bgColor

    def close(self):
        if self.parent is not None:
            self.parent.closeSubState()

    def draw(self, screen: pygame.Surface):
        if self.bgColor[3] > 0:
            overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            overlay.fill(self.bgColor)
            screen.blit(overlay, (0, 0))
        super().draw(screen)