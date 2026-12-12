import pygame
from backend.UI import UserInterface
from backend.PState import PState
from frontend.MainMenu import MainMenu


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    delta = 0.0

    PState.switchState(MainMenu())

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        PState._applyPending()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif PState.current:
                PState.current._handleEvent(event)

        screen.fill("black")
        if PState.current:
            PState.current._tick(delta)
            PState.current._render(screen)

        pygame.display.flip()
        delta = clock.tick(60) / 1000

    pygame.quit()


if __name__ == "__main__":
    main()