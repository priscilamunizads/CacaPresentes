import pygame
from code.Const import ENTITY_SPEED
from code.Entity import Entity


class Recompensa(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.surf = pygame.transform.scale(self.surf, (45, 45))
        self.rect = self.surf.get_rect(topleft=position)

    def move(self):
        self.rect.centerx -= ENTITY_SPEED[self.name]