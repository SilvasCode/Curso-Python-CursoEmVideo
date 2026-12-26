from abc import ABC, abstractmethod
from rich import print

# Classe Mãe
class Transporte(ABC):

    def __init__(self, distancia):
        self.distancia = distancia # Met Concreto
        self.frete = 0 # Met Concreto


    @abstractmethod # Met abstrato
    def calcular_frete(self):
        pass


# Classe filha
class Moto(Transporte):

    fator = 0.50

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        self.frete = self.distancia * Moto.fator
        return f"R${self.frete:.2f}"


# Classe Filha
class Caminhao(Transporte): # só entrega acima de (50km)

    fator = 1.20

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        if self.distancia < 50:
            self.frete = 0
            return "[red]Erro! Raio mínimo de entrega é 50km[/]"
        else:
            self.frete = self.distancia * Caminhao.fator
            return f"R${self.frete:.2f}"


# Classe Filha
class Drone(Transporte): # Limite de entrega em (10km)

    fator = 9.50

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        if self.distancia > 10:
            self.frete = 0
            return "[red]Erro! Raio máximo de entrega é de 10km[/]"
        else:
            self.frete = self.distancia * Drone.fator
            return f"R${self.frete:.2f}"


