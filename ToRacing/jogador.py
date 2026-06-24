import pygame

class Jogador:
    # Método construtor da classe, executado automaticamente após criramos o objeto jogador
    # Configura o carro do jogador
    def __init__(self, altura):
        # Cria o retângulo que representa o jogador
                # Formato: (posição_x, posição_y, largura, altura)
        self.rect = pygame.Rect((150,0,100,80))
        self.rect.bottom = altura - 25 #Posiciona o jogador na parte inferior da tela
        self.sprite_jogador = pygame.image.load('meujogo/imagens/carro_jogador.png')
        self.sprite_jogador = pygame.transform.scale(self.sprite_jogador,(100,80))
        # Armazena a velocidade atual do carro
        self.velocidade_jogador = 0

    # MOVIMENTAÇÃO
    def mover(self): # O proprio objeto que chamou o metodo
        # Obtém o estado atual das teclas do teclado, diferente do event type
        teclas = pygame.key.get_pressed()
        # Mov esquerda
        if teclas[pygame.K_a]:
            self.rect.x -= 3
        # Mov direita
        if teclas[pygame.K_d]:
            self.rect.x += 3
        # Aceleração
        if teclas[pygame.K_w]:
            self.velocidade_jogador += 0.05
        # Freio
        if teclas[pygame.K_s]:
            self.velocidade_jogador -= 0.13
        # Desaceleração automatica, se não estiver acelerando
        if not teclas[pygame.K_w] and self.velocidade_jogador > 0:
            self.velocidade_jogador -= 0.03
        # Limita a velociadade entre 0 e 12
        # Evita velociadade negativa ou excessiva
        self.velocidade_jogador = max(0,min(12, self.velocidade_jogador))

    # LIMITES DE TELA
    def limitar(self, largura):
        # Limites X, evita a saida pela esquerda, posição corrigida para o limite da tela
        if self.rect.left <= 0:
            self.rect.left = 0
        # Evita a saída pela direita
        if self.rect.right > largura:
            self.rect.right = largura

    # Desenha o jogador na tela
    def desenhar(self, tela):
        tela.blit(self.sprite_jogador, self.rect)

    # Hitbox de colisão
    def hitbox(self):
        return self.rect.inflate(-63,-12) #Inflate reduz a aréa de colisão, para torna-la mais real