import random

from code.Background import Background
from code.Const import WIN_WIDTH, WIN_HEIGHT
from code.Background import Background
from code.Const import WIN_WIDTH, WIN_HEIGHT
from code.Obstacle import Obstacle
from code.Player import Player
from code.Recompensa import Recompensa


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position=(0,0)):
        match entity_name:
            case 'Level1Bg1':
                list_bg = []
                for i in range(1):
                    list_bg.append(Background(f'Level1Bg1', position=(0,0)))
                    list_bg.append(Background(f'Level1Bg1', position=(WIN_WIDTH, 0)))
                    list_bg.append(Background(f'Level1Bg1', position=(0, 0)))
                return list_bg
            case 'NOEL':
                return Player('NOEL', (15, WIN_HEIGHT - 100))
            case 'RENA':
                return Player('RENA', (-30, WIN_HEIGHT - 100))
            case 'Boneco de Neve':
                return Obstacle('Boneco de Neve', (WIN_WIDTH + 10, random.randint(int(WIN_HEIGHT * 0.72), WIN_HEIGHT - 75)))
            case 'TRENO':
                return Obstacle('TRENO', (WIN_WIDTH + 10, random.randint(int(WIN_HEIGHT * 0.72), WIN_HEIGHT - 75)))
            case 'Biscoito de Natal':
                return Recompensa('Biscoito de Natal',(WIN_WIDTH + 10, random.randint(int(WIN_HEIGHT * 0.70), WIN_HEIGHT - 60)))
            case 'Bolas-de-Natal':
                return Recompensa('Bolas-de-Natal',(WIN_WIDTH + 10, random.randint(int(WIN_HEIGHT * 0.70), WIN_HEIGHT - 60)))
            case 'Meia de Natal':
                return Recompensa('Meia de Natal',(WIN_WIDTH + 10, random.randint(int(WIN_HEIGHT * 0.72), WIN_HEIGHT - 60)))
            case 'Meia de Natal - 5 Vidas':
                return Recompensa('Meia de Natal - 5 Vidas',(WIN_WIDTH + 10, random.randint(int(WIN_HEIGHT * 0.72), WIN_HEIGHT - 60)))
            case 'Presente de Natal':
                return Recompensa('Presente de Natal',(WIN_WIDTH + 10, random.randint(int(WIN_HEIGHT * 0.72), WIN_HEIGHT - 60)))
