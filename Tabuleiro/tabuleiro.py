from casa import Casa

class Tabuleiro():
    def criarTabuleiro(self):

        linhas  = list(range(1, 9))
        colunas = list("ABCDEFGH")
        cor     = ["Preto", "Branco"]

        indiceCor       = 0

        # tabuleiro = [[casa for _ in range(8)] for _ in range(8)]
        tabuleiro = []
        for indiceLinhas in range(8):
            linha = []

            for indiceColunas in range(8):
                casa = Casa(cor[indiceCor], linhas[indiceLinhas], colunas[indiceColunas])
                linha.append(casa)

                indiceCor     = (indiceCor + 1) % len(cor)

            tabuleiro.append(linha)

            indiceCor     = (indiceCor + 1) % len(cor)    
        # print(tabuleiro)
        for linha in tabuleiro:
            print(f"\t{linha}")

t = Tabuleiro()
t.criarTabuleiro()
print("Tabuleiro criado com sucesso!")
