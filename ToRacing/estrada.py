import pygame

# Responsável por carregar, movimentar e desenhar a estrada
# O efeito de movimento é criado deslocando a imagem para baixo
class Estrada:
    def __init__(self, largura, altura):
        #Guarda a altura da tela
        self.altura = altura

        self.sprite = pygame.image.load('meujogo/imagens/estrada-att.jpg')

        self.sprite = pygame.transform.scale(self.sprite,(largura, altura))
        self.offset = 0 # Controla o deslocamento vertical da estrada

    # MOVIMENTO DA ESTRADA
    def mover(self, velocidade):
        # Aumenta o deslocamento da estrada, quanto maior a velocidade do jogador, mais rápido a estrada se move
        self.offset += velocidade
        # Quando a imagem sai completamente da tela, o deslocamento volta para 0. Serve para redesenhar a tela
        if self.offset >= self.altura:
            self.offset = 0

    def desenhar(self, tela):
        # Desenha a primeira estrada
        tela.blit(self.sprite, (0, self.offset))
        # Desenha uma cópia da estrada logo acima, para um efeito contínuo de movimentação
        tela.blit(self.sprite, (0, self.offset - self.altura))