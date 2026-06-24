import pygame
import random

#Importa as classes
from jogador import Jogador
from inimigo import CarroInimigo, GerenciadorInimigos
from estrada import Estrada
from hud import HUD
from menu import Menu_Inicial, Menu_Final

pygame.init()

# Cria novo jogador, zera o score, zera a distância e tira o estado de game_over
def reiniciar_jogo():
    jogador = Jogador(altura)
    score = 0
    distancia = 0
    game_over = False

    return (
        jogador,
        score,
        distancia,
        game_over
    )

largura = 400
altura = 600
tela = pygame.display.set_mode((largura,altura))
pygame.display.set_caption("To Racing")
clock = pygame.time.Clock()

#Efeito Sonoro
pygame.mixer.music.load('meujogo/trilha-sonora/music.mp3')
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)
som_colisao = pygame.mixer.Sound('meujogo/trilha-sonora/colisao.mp3')

#Cores
vermelho = (255,0,0)
azul = (0,0,255)
verde = (0,255,0)
branco = (255,255,255)
preto = (0,0,0)

# Instanciação dos objetos
jogador = Jogador(altura)
jogador.desenhar(tela)
estrada = Estrada(largura,altura)
CarroInimigo.carregar_sprites()
inimigos = GerenciadorInimigos()
hud = HUD()
menu_inicial = Menu_Inicial(largura)
menu_final = Menu_Final(largura)

score = 0
distancia = 0
velocidade_estrada = 0

# Recebe os valores retornados pela função reinicio para serem usados no while
(   jogador,
    score,
    distancia,
    game_over
) = reiniciar_jogo()

game_over = False
rodando = True
menu = True

while rodando:
    
    clock.tick(60)
    eventos = pygame.event.get() # Captura os eventos do teclado

    # MENU DO JOGO
    if menu:
        # Estrada movendo no menu
        estrada.mover(12)
        estrada.desenhar(tela)

        # MOSTRANDO O MENU
        resultado = menu_inicial.atualizar(eventos)# Atualiza os botões do menu

        # Fecha o jogo
        if resultado == "QUIT_GAME":
            rodando = False

        # Inicia o jogo
        elif resultado == 0:
            menu = False
            
        # Sai do jogo
        elif resultado == 1:
            rodando = False

        menu_inicial.desenhar(tela)

        pygame.display.update()
        continue

    #"Limpa" a tela
    tela.fill(preto)
    
    #Limites de tela
    jogador.limitar(largura)

    # JOGO RODANDO
    if not game_over:

        # Move a estrada conforme a velocidade atual
        estrada.mover(velocidade_estrada)

        #Movimentação
        jogador.mover()
        velocidade_estrada = jogador.velocidade_jogador

        # CARROS
        # Só cria inimigos quando o carro está em movimento
        if jogador.velocidade_jogador > 0:
            inimigos.spawn(score)

        # Mover Carros inimigos
        inimigos.mover(jogador.velocidade_jogador) 

        # Remove os inimigos que saíram da tela
        inimigos.remover_fora_tela(altura) 
    
        # COLISÃO
        # Verifica se houve colisão com algum inimigo
        if inimigos.verificar_colisao(jogador):
            pygame.mixer.music.stop()
            som_colisao.play()
            game_over = True
            
                
        # CALCULO DO TEXTO
        # Atualiza a distância percorrida.
        distancia += (jogador.velocidade_jogador/10)
        #Atualizao score com base na velociadade
        score += jogador.velocidade_jogador * 0.005
        

    # Fecha a janela pelo botão X
    for event in eventos:
        if event.type == pygame.QUIT:
            rodando = False

        
    # Desenhando congelado
    estrada.desenhar(tela)
    inimigos.desenhar(tela)
    jogador.desenhar(tela)

    #Informações na tela
    if not game_over:
        hud.desenhar(tela,largura,jogador.velocidade_jogador,distancia,score,branco)
    
    
    # Tela após perder
    if game_over:
        
        #Recebe os movimentos com as setas
        resultado = menu_final.atualizar(eventos)
        # Reinicia a partida
        if resultado == 0:
            (jogador,score,distancia,game_over) = reiniciar_jogo()
            inimigos = GerenciadorInimigos()
            velocidade_estrada = 0
            pygame.mixer.music.play(-1)

        # Sai do jogo
        elif resultado == 1:
            rodando = False
        # Desenha a tela de game over
        menu_final.desenhar(tela,score)
    
    pygame.display.update()

pygame.quit()

                
