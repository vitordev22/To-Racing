import pygame

class Menu_Inicial:
    # Método construtor da classe
    # Configura tamanho da tela, fontes, cores
    def __init__(self,largura):
        self.largura = largura #Usada para centralizar os textos
        self.fonte = pygame.font.Font('meujogo/fonts/speed.ttf', 36)
        self.fonteSeta = pygame.font.Font('meujogo/fonts/rush.otf', 30)
        self.opcao = 0
        self.branco = (255, 255, 255)
        self.vermelho = (255, 0, 0)

    # Mover com as setas
    # Verifica eventos do teclado e altera a opção selecionada
    def atualizar(self, eventos):
        for event in eventos:
            # Caso o usuário feche a janela
            if event.type == pygame.QUIT:
                return "QUIT_GAME"
            # Detecta as teclas pressionadas
            if event.type == pygame.KEYDOWN:
                # Move para cima ↑
                if event.key == pygame.K_UP:
                    self.opcao = max(0, self.opcao - 1) # max para evitar valores negativos, somente (0 e 1)
                # Move para baixo ↓
                if event.key == pygame.K_DOWN:
                    self.opcao = min(1, self.opcao + 1)
                # Confirma a opção selecionada
                if event.key == pygame.K_RETURN:
                    return self.opcao
        return None
    
    # Desenhar na tela
    def desenhar(self, tela):
        # Cria um painel semitrasnparente
        painel = pygame.Surface((300, 250), pygame.SRCALPHA)
        pygame.draw.rect(painel,(0, 0, 0, 180),(0, 0, 300, 250),border_radius=20)
        tela.blit(painel, (50, 170)) # desenha o painel na tela

        # CRIAÇÃO DOS TEXTOS
        titulo = self.fonte.render("TO RACING",True,self.vermelho)
        play = self.fonte.render("PLAY",True,self.vermelho if self.opcao == 0 else self.branco)
        quit = self.fonte.render("QUIT",True,self.vermelho if self.opcao == 1 else self.branco)

        # Centralizando
        tela.blit(titulo,(self.largura//2 - titulo.get_width()//2, 200))
        tela.blit(play,(self.largura//2 - play.get_width()//2,260))
        tela.blit(quit,(self.largura//2 - quit.get_width()//2,310))

        seta = self.fonteSeta.render(">",True,self.vermelho) # Cria a seta indicadora

        # Desenha a seta ao lado da opção selecionada
        if self.opcao == 0:
            tela.blit(seta, (120, 260))
        if self.opcao == 1:
            tela.blit(seta, (125, 310))


class Menu_Final:
    # Configura fontes, cores
    def __init__(self,largura):
        self.largura = largura
        self.fonte = pygame.font.Font('meujogo/fonts/speed.ttf', 36)
        self.fonteMedia = pygame.font.Font('meujogo/fonts/speed.ttf', 26)
        self.fonteSeta = pygame.font.Font('meujogo/fonts/rush.otf', 30)
        self.opcao = 0
        self.branco = (255, 255, 255)
        self.vermelho = (255, 0, 0)

    # Mover com as setas
    def atualizar(self, eventos):
        for event in eventos:
            if event.type == pygame.KEYDOWN: # Verifica as teclas
                # Move a seleção para cima
                if event.key == pygame.K_UP:
                    self.opcao = max(0, self.opcao - 1)
                # Move a seleção para baixo
                elif event.key == pygame.K_DOWN:
                    self.opcao = min(1, self.opcao + 1)
                # Confirma a escolha
                elif event.key == pygame.K_RETURN:
                    return self.opcao
        return None
    
    # Desenhar na tela
    def desenhar(self, tela, score):
        # Cria um painel semitrasnparente
        painel = pygame.Surface((300, 250), pygame.SRCALPHA)
        pygame.draw.rect(painel,(0, 0, 0, 180),(0, 0, 300, 250),border_radius=20)
        tela.blit(painel, (50, 170))

        # TEXTOS
        derrota_texto = self.fonte.render("GAME OVER",True,self.vermelho)
        score_texto = self.fonteMedia.render(f"SCORE: {int(score)}",True,self.branco)

        retry_texto = self.fonteMedia.render("RETRY",True,self.vermelho if self.opcao == 0 else self.branco)

        quit_texto = self.fonteMedia.render("QUIT",True,self.vermelho if self.opcao == 1 else self.branco)

        # Centralizando os textos
        tela.blit(derrota_texto,(self.largura//2 - derrota_texto.get_width()//2,210))

        tela.blit(score_texto,(self.largura//2 - score_texto.get_width()//2,270))

        tela.blit(retry_texto,(self.largura//2 - retry_texto.get_width()//2,340))

        tela.blit(quit_texto,(self.largura//2 - quit_texto.get_width()//2,380))

        seta = self.fonteSeta.render(">",True,self.vermelho)

        # Desenha a seta de acordo com a opção selecionada
        if self.opcao == 0:
            tela.blit(seta, (118, 340))

        if self.opcao == 1:
            tela.blit(seta, (135, 380))


        