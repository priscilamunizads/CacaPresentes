import pygame

from code.Const import ENTITY_SCORE
from code.Entity import Entity
from code.Obstacle import Obstacle
from code.Player import Player
from code.Recompensa import Recompensa


class EntityMediator:

    @staticmethod
    def __verify_collision_window(ent: Entity):
        if isinstance(ent, (Obstacle, Recompensa)):
            if ent.rect.right < 0:
                ent.health = 0

    @staticmethod
    def __verify_collision_entity(ent1: Entity, ent2: Entity):
        # 1. Colisão Player x Obstáculo (Perde Vida ao encostar)
        if isinstance(ent1, Player) and isinstance(ent2, Obstacle):
            if ent1.rect.inflate(-20, -20).colliderect(ent2.rect.inflate(-20, -20)):
                ent1.health -= 20
                ent1.hit_timer = 20
                ent2.health = 0
        elif isinstance(ent1, Obstacle) and isinstance(ent2, Player):
            if ent1.rect.inflate(-20, -20).colliderect(ent2.rect.inflate(-20, -20)):
                ent2.health -= 20
                ent2.hit_timer = 20
                ent1.health = 0

        # 2. Colisão Player x Recompensa (Ganha Pontos ao encostar)
        elif isinstance(ent1, Player) and isinstance(ent2, Recompensa):
            if ent1.rect.colliderect(ent2.rect):
                ent1.score += ENTITY_SCORE[ent2.name]
                if ent2.name == 'Meia de Natal - 5 Vidas':
                    ent1.health = min(100, ent1.health + 20)
                ent2.health = 0
        elif isinstance(ent1, Recompensa) and isinstance(ent2, Player):
            if ent1.rect.colliderect(ent2.rect):
                ent2.score += ENTITY_SCORE[ent1.name]
                if ent1.name == 'Meia de Natal - 5 Vidas':
                    ent2.health = min(100, ent2.health + 20)
                ent1.health = 0

    @staticmethod
    def verify_collision(entity_list: list[Entity]):
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_collision_window(entity1)
            for j in range(i + 1, len(entity_list)):
                entity2 = entity_list[j]
                EntityMediator.__verify_collision_entity(entity1, entity2)

    @staticmethod
    def verify_health(entity_list: list[Entity]):
        for ent in entity_list[:]:
            if ent.health <= 0:
                entity_list.remove(ent)