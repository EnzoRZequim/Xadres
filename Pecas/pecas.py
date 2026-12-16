from Tabuleiro.casa import Casa

class Peca():
    def __init__(self, cor, casa: Casa):
        self.cor = cor
        self.casa = casa