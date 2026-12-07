from turtledemo.nim import COLOR

import pygame

# COLOR

COLOR_RED = (139, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_RED1= (220, 20, 60)

# E

EVENT_OBSTACLE = pygame.USEREVENT + 1

ENTITY_HEALTH = {
    'Level1Bg1': 999,
    'NOEL': 999,
    'RENA': 999,
    'Boneco de Neve': 1,
    'TRENO': 1,
    'Biscoito de Natal': 1,
    'Bolas-de-Natal': 1,
    'Meia de Natal': 1,
    'Meia de Natal - 5 Vidas': 1,
    'Presente de Natal': 1,

}

ENTITY_SPEED = {
    'Level1Bg1': 1,
    'NOEL': 4,
    'RENA': 4,
    'Boneco de Neve': 2,
    'TRENO': 3,
    'Presente de Natal': 2,
    'Biscoito de Natal': 2,
    'Bolas-de-Natal': 3,
    'Meia de Natal - 5 Vidas': 3,
}

ENTITY_SCORE = {
    'Presente de Natal': 10,
    'Biscoito de Natal': 10,
    'Bolas-de-Natal': 20,
    'Meia de Natal': 30,
    'Meia de Natal - 5 Vidas': 50,
}
PLAYER_KEY_UP = {'NOEL': pygame.K_UP, 'RENA': pygame.K_w}
PLAYER_KEY_DOWN = {'NOEL': pygame.K_DOWN, 'RENA': pygame.K_s}
PLAYER_KEY_LEFT = {'NOEL': pygame.K_LEFT, 'RENA': pygame.K_a}
PLAYER_KEY_RIGHT = {'NOEL': pygame.K_RIGHT, 'RENA': pygame.K_d}

EVENT_OBSTACLE = pygame.USEREVENT + 1
# M

MENU_OPTION = ('NEW GAME 1P',
               'NEW GAME 2P - COOPERATIVE',
               'NEW GAME 2P - COMPETITIVE',
               'SCORE',
               'EXIT')

# P

PLAYER_KEY_UP = {'NOEL': pygame.K_UP,
                'RENA': pygame.K_w}
PLAYER_KEY_DOWN = {'NOEL': pygame.K_DOWN,
                   'RENA': pygame.K_s}
PLAYER_KEY_LEFT = {'NOEL': pygame.K_LEFT,
                   'RENA': pygame.K_a}
PLAYER_KEY_RIGHT = {'NOEL': pygame.K_RIGHT,
                    'RENA': pygame.K_d}
PLAYER_KEY_SHOOT = {'NOEL': pygame.K_RCTRL,
                    'RENA': pygame.K_LCTRL}


# S

SPAWN_TIME = 4000

# W

WIN_WIDTH = 800
WIN_HEIGHT = 500


