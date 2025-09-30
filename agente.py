import cv2


class Agente:
    def __init__(self, ambiente):
        self.ambiente = ambiente
        self.memoria = {}  # memória do mapa: {(x,y): valor}
        self.visitado = set()  # células visitadas
        self.pilha = []  # para DFS

    def explorar(self):
        self.pilha.append(self.ambiente.agente_pos)

        video_frames = []

        while self.pilha:
            pos_atual = self.pilha.pop()
            self.ambiente.agente_pos = pos_atual
            self.visitado.add(pos_atual)

            sensor = self.ambiente.getSensor()
            self.atualizar_memoria(sensor)

            # Adiciona vizinhos livres na pilha (DFS)
            x, y = pos_atual
            for direcao, (dx, dy) in {'N':(-1,0), 'S':(1,0), 'L':(0,1), 'O':(0,-1)}.items():
                nx, ny = x+dx, y+dy
                if self.memoria.get((nx, ny), 'X') != 'X' and (nx, ny) not in self.visitado:
                    self.ambiente.setDirection(direcao)
                    self.ambiente.move()
                    self.pilha.append((nx, ny))

            # Salva frame para vídeo
            img = self.ambiente.desenhar_labirinto()
            video_frames.append(img)

        # Garante que agente vá para saída
        if self.ambiente.comidas == 0:
            self.ir_para_saida(video_frames)

        print("Total de pontos:", self.ambiente.pontos)
        self.criar_video(video_frames)

    def atualizar_memoria(self, sensor):
        x, y = self.ambiente.agente_pos
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                nx, ny = x + dx, y + dy
                self.memoria[(nx, ny)] = sensor[dx+1][dy+1]

    def ir_para_saida(self, video_frames):
        # Simples: move aleatoriamente até encontrar 'S'
        while self.ambiente.mapa[self.ambiente.agente_pos[0]][self.ambiente.agente_pos[1]] != 'S':
            for direcao, (dx, dy) in {'N':(-1,0), 'S':(1,0), 'L':(0,1), 'O':(0,-1)}.items():
                nx, ny = self.ambiente.agente_pos[0]+dx, self.ambiente.agente_pos[1]+dy
                if self.memoria.get((nx, ny), 'X') != 'X':
                    self.ambiente.setDirection(direcao)
                    self.ambiente.move()
                    break
            img = self.ambiente.desenhar_labirinto()
            video_frames.append(img)

    def criar_video(self, frames, arquivo_saida='saida.avi', fps=5):
        if not frames:
            return
        altura, largura, _ = frames[0].shape
        out = cv2.VideoWriter(arquivo_saida, cv2.VideoWriter_fourcc(*'XVID'), fps, (largura, altura))
        for f in frames:
            out.write(f)
        out.release()
