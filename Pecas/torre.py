from Pecas.pecas import Peca

class Torre(Peca):
    def __init__(self, cor, casa):
        super().__init__(cor, casa)  # Isso porque "cor" e "casa" são parâmetros  da classe Peca

    #Proximo: Função para mover
    #def mover(self, nova_casa):