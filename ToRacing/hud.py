import pygame


class HUD:
    # Carrega as fontes
    def __init__(self):
        self.fontHUD = pygame.font.Font('meujogo/fonts/Poetsen.ttf',15)
        self.fontScore = pygame.font.Font('meujogo/fonts/Poetsen.ttf',25)

    def desenhar(self, tela, largura, velocidade, distancia, score, cor):
        # Configura os textos
        velocimetro = int(velocidade * 10)
        texto_velocidade = self.fontHUD.render(f"{velocimetro} Km/h", True, cor)

        texto_distancia = self.fontHUD.render(f"Distance: {distancia/1000:.2f} Km", True, cor)

        texto_score = self.fontScore.render(f"Score: {score:.0f}", True, cor)

        # Desenha na tela
        tela.blit(texto_velocidade, (largura - 80, 570))
        tela.blit(texto_distancia, (10, 570))
        tela.blit(texto_score, (10, 20))