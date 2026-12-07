from turtledemo.nim import COLOR

import pygame.image
from pygame import color, Surface, Rect
from pygame.font import Font
from code.Const import WIN_WIDTH, COLOR_RED, MENU_OPTION, COLOR_WHITE, WIN_HEIGHT


class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/Level1Bg1.png').convert_alpha()
        self.surf = pygame.transform.scale(self.surf, (800, 600))
        self.rect = self.surf.get_rect(left=0, top=0)

        pygame.font.init()
        self.font = pygame.font.SysFont("arial", 22)

    def run(self, ):
        menu_option = 0
        pygame.mixer.music.load('./asset/Jigle Bell.mp3')
        pygame.mixer.music.play(-1)
        fonte = pygame.font.SysFont("arial", 24)
        texto_comandos = fonte.render("Setas: Mover | Espaço: Ação", True, (255, 255, 255))
        self.window.blit(texto_comandos, (50, 50))


        while True:
            # DESENHA IMAGENS
            self.window.blit(source=self.surf, dest=self.rect)
            self.menu_text(50, "Caça Presentes", COLOR_RED, ((WIN_WIDTH / 2), 60))
            self.menu_text(50, "de Natal", COLOR_RED, ((WIN_WIDTH / 2), 110))

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(20, MENU_OPTION[i], COLOR_RED, ((WIN_WIDTH / 2), 200 + 25 * i))

                else:
                    self.menu_text(20, MENU_OPTION[i], COLOR_WHITE, ((WIN_WIDTH / 2), 200 + 25 * i))
                self.menu_text(25, "Controles: Noel (Setas) | Rena (W, A, S, D)", (139, 0, 0),(WIN_WIDTH / 2, WIN_HEIGHT - 50))
                self.menu_text(25, "Enter: Selecionar | Esc: Sair", (139, 0, 0), (WIN_WIDTH / 2, WIN_HEIGHT - 20))

            pygame.display.flip()

            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()  # Fechar Janela
                    quit()  # Encerrar Pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN: # TECLA PARA BAIXO
                       if menu_option < len(MENU_OPTION) - 1:
                           menu_option +=1
                       else:
                           menu_option = 0

                    if event.key == pygame.K_UP: # TECLA PARA CIMA
                       if menu_option < len(MENU_OPTION) - 1:
                           menu_option -=1
                       else:
                           menu_option = len(MENU_OPTION) - 1
                    if event.key == pygame.K_RETURN: # ENTRE
                        return MENU_OPTION[menu_option]





    def menu_text(self, text_size: int,text: str, text_color:tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)

    def level_text(self, param, param1, param2, param3):
        pass
