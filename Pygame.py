import pygame

pygame.init()

largura, altura = 800, 600

tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Pedra, Papel e Tesoura")

relogio = pygame.time.Clock() 


fundo = (30, 30, 30)
azul = (0, 100, 255)
vermelho = (255, 0, 0)
verde = (0, 255, 0)
amarelo = (255, 255, 0)
branco = (255, 255, 255)

cores = [azul, amarelo, verde, branco]
indice_cor = 0

x = 100
y = 100
lado = 50
velocidade = 5

executar = True
while executar:
    if y > altura - lado:

        tela.fill(fundo)

        pygame.draw.rect(tela, cores[indice_cor], (x, y, lado, lado))

        pygame.draw.circle(tela, vermelho, (400, 300), 30)

        pygame.draw.rect(tela, verde, (590, 450, 120, 50))

        pygame.display.flip()
        