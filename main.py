import pygame

pygame.init()
print('Setup Start')
window = pygame.display.set_mode(size=(800, 600))
print('Setup End')

print('Loop Start')
while True:
    pass
    # Check for all events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() # Fechar Janela
            quit() # Encerrar Pygame

