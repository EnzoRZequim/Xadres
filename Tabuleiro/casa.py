class Casa:
    def __init__(self, cor, linha, coluna):
        self.cor = cor
        self.linha = linha
        self.coluna = coluna

    def __repr__(self):
        return f"[{self.linha}{self.coluna} - {self.cor}]"