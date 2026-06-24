import pygame
import random

class CarroInimigo:
    sprites = []

    @classmethod # cria um método ligado a própria classe, e não a um obejto específico. Ele foi utilizado para carregar os sprites apenas uma vez e armazena-los em uma variável compartilhada por todos os carros inimigos
    def carregar_sprites(cls):
        # Carrega as imagens dos carros inimigos
        sprite1 = pygame.image.load('meujogo/imagens/carro_inimigo1.png')
        sprite2 = pygame.image.load('meujogo/imagens/carro_inimigo2.png')
        sprite3 = pygame.image.load('meujogo/imagens/carro_inimigo3.png')
        sprite4 = pygame.image.load('meujogo/imagens/carro_inimigo4.png')

        # Redimensiona os sprites e os armazena na lista da classe
        cls.sprites = [
            pygame.transform.scale(sprite1,(100,80)),
            pygame.transform.scale(sprite2,(100,80)),
            pygame.transform.scale(sprite3,(100,80)),
            pygame.transform.scale(sprite4,(100,80))
        ]



    def __init__(self, x):
        # Cria o retângulo de colisão e posiciona o carro
        self.rect = pygame.Rect((x, -60, 100, 80))
        self.sprite = random.choice(CarroInimigo.sprites) # Escolhe um sprite aleatório
        # Define uma velociadade aleatória
        self.velocidade = random.randint(3,9)

    def mover(self, velocidade_jogador):
        # O movimento do carro depende da diferença entre a velocidade do jogador e a velocidade do inimigo, define a velociadade que vai descer
        self.rect.y += (velocidade_jogador - self.velocidade)

    def desenhar(self, tela):
        # Desenha o sprite na posição atual
        tela.blit(self.sprite,self.rect)

    def saiu_tela(self, altura):
        # Verifica se o carro saiu totalmente da tela
        return (self.rect.top > altura or self.rect.bottom < 0)

    def hitbox(self):
        # Ajusta o tamanho da hitbox para a colisão ser adequada
        return self.rect.inflate(-63,-13)
    

# Reponsável por controlar os carros inimigos
class GerenciadorInimigos:
    def __init__(self):
        self.carros = [] # armazena os carros ativos
        self.cont_spawn = 0 # controlar o spawn
        self.faixas = [35,125,215,285] # posições horizontais de spawn dos carros

    def spawn(self, score):
        # Incrementa o contador a cada frame
        self.cont_spawn += 1
        # Quanto maior o score, menor o intervalo entre spawns
        spawn_delay = max(15, int(60 - score / 100))
        # Aguarda o tempo necessário antes de criar novos carros
        if self.cont_spawn < spawn_delay:
            return
        self.cont_spawn = 0

        # No inicio do jogo gera apenas um carro, depois pode gerar um ou dois ao mesmo tempo
        if score < 50:
            quantidade = 1
        else:
            quantidade = random.randint(1,2)

        # Escolhe aleatoriamente as faixas onde os carros nascerão
        faixas_escolhidas = random.sample(self.faixas, quantidade)

        # Distancia mínima entre carros da mesma faixa
        distancia_minima = 290

        # verificação de faixa
        for xr in faixas_escolhidas:
            bloqueada = False
            # Verifica se já existe um carro muito próximo na mesma faixa
            for carro in self.carros:
                if carro.rect.x == xr and abs(carro.rect.y - 60) < distancia_minima:
                    bloqueada = True
                    break
            # Cria o carro apenas se houver espaço suficiente
            if not bloqueada:
                self.carros.append(CarroInimigo(xr))

    # Move todos os carros do jogo
    def mover(self, velocidade_jogador):
        for carro in self.carros:
            carro.mover(velocidade_jogador)

    # Remove todos os carros que já saíram da tela
    def remover_fora_tela(self, altura):
        for carro in self.carros[:]: # "olha" para uma cópia da lista e apaga na original
            if carro.saiu_tela(altura):
                self.carros.remove(carro)

    # Desenha todos os carros inimigos 
    def desenhar(self, tela):
        for carro in self.carros:
            carro.desenhar(tela)

    def verificar_colisao(self, jogador):
        #Obtém da hitbox do jogador
        hitbox_jogador = jogador.hitbox()

        # Verifica a colisão entre o jogador e cada inimgo
        for carro in self.carros:
            if hitbox_jogador.colliderect(carro.hitbox()):
                return True

        return False
