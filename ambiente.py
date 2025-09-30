import cv2
import numpy as np

class Ambiente:
    def __init__(self, arquivo_labirinto):
        self.mapa = []
        self.agente_pos = None
        self.direcao = 'N'
        self.comidas = 0
        self.pontos = 0
        self.carregar_labirinto(arquivo_labirinto)

    def carregar_labirinto(self, arquivo):
        with open(arquivo, 'r') as f:
            for i, linha in enumerate(f):
                linha = linha.strip()
                self.mapa.append(list(linha))
                if 'E' in linha:
                    self.agente_pos = (i, linha.index('E'))
                self.comidas += linha.count('o')

    def getSensor(self):
        x, y = self.agente_pos
        sensor = [['X' for _ in range(3)] for _ in range(3)]
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                nx, ny = x + dx, y + dy
                if 0 <= nx < len(self.mapa) and 0 <= ny < len(self.mapa[0]):
                    sensor[dx+1][dy+1] = self.mapa[nx][ny]
        sensor[1][1] = self.direcao
        return sensor

    def setDirection(self, dir):
        self.direcao = dir

    def move(self):
        dx, dy = 0, 0
        if self.direcao == 'N': dx = -1
        if self.direcao == 'S': dx = 1
        if self.direcao == 'L': dy = 1
        if self.direcao == 'O': dy = -1
        nx, ny = self.agente_pos[0] + dx, self.agente_pos[1] + dy
        if self.mapa[nx][ny] != 'X':
            self.agente_pos = (nx, ny)
            self.pontos -= 1
            if self.mapa[nx][ny] == 'o':
                self.pontos += 10
                self.mapa[nx][ny] = '_'
                self.comidas -= 1

    def terminou(self):
        x, y = self.agente_pos
        return self.mapa[x][y] == 'S' and self.comidas == 0

    # Função para desenhar o labirinto para o vídeo
    def desenhar_labirinto(self, tamanho_celula=50):
        linhas = len(self.mapa)
        colunas = len(self.mapa[0])
        img = np.ones((linhas * tamanho_celula, colunas * tamanho_celula, 3), dtype=np.uint8) * 255

        cores = {'X': (0, 0, 0), '_': (255, 255, 255), 'o': (0, 255, 0), 'E': (0, 0, 255), 'S': (0, 0, 128)}
        for i in range(linhas):
            for j in range(colunas):
                cor = cores.get(self.mapa[i][j], (200, 200, 200))
                cv2.rectangle(img, (j*tamanho_celula, i*tamanho_celula),
                              ((j+1)*tamanho_celula, (i+1)*tamanho_celula), cor, -1)
        # Desenha agente
        x, y = self.agente_pos
        cv2.circle(img, (y*tamanho_celula + tamanho_celula//2, x*tamanho_celula + tamanho_celula//2),
                   tamanho_celula//3, (0,0,255), -1)
        return img