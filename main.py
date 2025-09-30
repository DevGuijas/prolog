from ambiente import Ambiente
from agente import Agente

amb = Ambiente("labirinto.txt")
ag = Agente(amb)
ag.explorar()
