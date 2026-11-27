import Casa

class Tabuleiro(Casa):
    def criarTabuleiro(self, casa):
        self.casa = casa

        tabuleiro = [[casa for _ in range(8)] for _ in range(8)]
        print(tabuleiro)
