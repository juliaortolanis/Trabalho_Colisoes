# Julia Ortolani de Souza - 2877562

import pygame
import random
import math

# VARIAVEIS GLOBAIS 
tam_x = 800
tam_y = 600
num = 8   
tam_bola = 36       
tempo_int = 0.3 

# Cores
COR_FUNDO = (255, 255, 255)     # Fundo branco 
COR_BOLA = (245, 190, 215)      # Bolas rosas

# Sendo N posicoes x, y e N velocidades vx, vy
x = []
y = []
vx = []
vy = []

# Preenche as listas com valores aleatorios
for i in range(num):
    # random de posicao sem bolas nascendo fora da tela
    x.append(random.randint(tam_bola + 20, tam_x - tam_bola - 20))
    y.append(random.randint(tam_bola + 20, tam_y - tam_bola - 20))
    
    # Velocidades aleatorias (positivas ou negativas)
    vx.append(random.uniform(-5, 5))
    vy.append(random.uniform(-5, 5))


# INICIALIZACAO DA JANELA
# Essa parte com a ajuda de I.A...
pygame.init()
tela = pygame.display.set_mode((tam_x, tam_y))
pygame.display.set_caption("Trabalho de Física - Colisões")
relogio = pygame.time.Clock()

rodando = True

while rodando:
    # Codigo padrao pra fechar a janela no X sem travar o PC
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False


    # Atualizar poscoes ( x(novo) = x(atual) + vx * dt )
    for i in range(num):
        x[i] = x[i] + vx[i] * tempo_int
        y[i] = y[i] + vy[i] * tempo_int

    
    # Colisões com as paredes
    for i in range(num):
        # Parede direita e esquerda
        if x[i] + tam_bola > tam_x:
            x[i] = tam_x - tam_bola  # Ajusta pra nao passar da borda
            vx[i] = -vx[i]           # Inverte a velocidade
        elif x[i] - tam_bola < 0:
            x[i] = tam_bola
            vx[i] = -vx[i]

        # Parede de cima e de baixo
        if y[i] + tam_bola > tam_y:
            y[i] = tam_y - tam_bola
            vy[i] = -vy[i]
        elif y[i] - tam_bola < 0:
            y[i] = tam_bola
            vy[i] = -vy[i]

    # Colisoes das bolas entre si
    # Compara a bola i com a bola j sem repetir
    for i in range(num):
        for j in range(i + 1, num):
            
            # Distancia entre os centros usando Pitagoras
            dx = x[j] - x[i]
            dy = y[j] - y[i]
            distancia = math.sqrt(dx**2 + dy**2)
            
            # Se a distancia for menor que dois raios, bateu
            if distancia < (tam_bola * 2):
                
                # 1: separar as bolas p nao ficarem grudadas 
                sobreposicao = (tam_bola * 2) - distancia
                # Vetor normal (direcao do impacto)
                nx = dx / distancia
                ny = dy / distancia
                
                # Empurra um pouquinho pra tras
                x[i] = x[i] - nx * (sobreposicao / 2)
                y[i] = y[i] - ny * (sobreposicao / 2)
                x[j] = x[j] + nx * (sobreposicao / 2)
                y[j] = y[j] + ny * (sobreposicao / 2)
                
                # 2: troca de velocidades
                # Velocidade relativa entre elas
                rel_vx = vx[i] - vx[j]
                rel_vy = vy[i] - vy[j]
                
                # Produto escalar (projeta a velocidade no eixo da batida)
                prod_escalar = (rel_vx * nx) + (rel_vy * ny)
                
                # So calcula se elas estiverem indo uma contra a outra
                if prod_escalar > 0:
                    # Trocam as componentes de velocidade nesse eixo
                    vx[i] = vx[i] - prod_escalar * nx
                    vy[i] = vy[i] - prod_escalar * ny
                    vx[j] = vx[j] + prod_escalar * nx
                    vy[j] = vy[j] + prod_escalar * ny
                    
                    print(f"Bolas {i} e {j} colidiram!")

    # DESENHAR NA TELA
    tela.fill(COR_FUNDO) # Pinta o fundo 
    
    # Desenha cada bola 
    for i in range(num):
        pygame.draw.circle(tela, COR_BOLA, (int(x[i]), int(y[i])), tam_bola)

    pygame.display.flip()
    relogio.tick(60) # Roda a 60 frames por segundo

pygame.quit()