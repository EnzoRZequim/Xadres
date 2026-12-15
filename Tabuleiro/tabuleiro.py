from Tabuleiro.casa import Casa

class Tabuleiro():
    def __init__(self):
        self.tabuleiro = self._criarCasas()

    # O Certo não é Cria tabuleiro?
    def _criarCasas(self): 

        linhas  = list(range(1, 9))
        colunas = list("ABCDEFGH")
        cor     = ["Preto", "Branco"]

        indiceCor = 0
        tabuleiro = []

        for indiceLinhas in range(8):
            linha = []

            for indiceColunas in range(8):
                casa = Casa(cor[indiceCor], linhas[indiceLinhas], colunas[indiceColunas])
                linha.append(casa)

                indiceCor     = (indiceCor + 1) % len(cor)

            tabuleiro.append(linha)

            indiceCor     = (indiceCor + 1) % len(cor)  
        return tabuleiro


    def exibirTabuleiro(self):
        for linha in self.tabuleiro:
            print(f"{linha}")




