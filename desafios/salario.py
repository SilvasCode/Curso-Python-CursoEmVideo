from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

# Classe Mãe
class Funcionario(ABC):

    salario_minimo = 1_612
    desconto_inss = 7.5

    def __init__(self, nome = None):
        self.nome = nome
        self.salario_bruto = 0
        self.salario = 0

    @abstractmethod # Abs
    def calcular_salario(self):
        pass

    def analisar_salario(self): # Concreto
        base = self.salario / Funcionario.salario_minimo

        mensagem = f"O salário de [blue]{self.nome}[/] ({self.__class__.__name__}) é de [green]R${self.salario:.2f}[/] e corresponde a [yellow]{base:.1f} salários mínimos[/]"
        painel = Panel(mensagem, title="[purple]Análise de salário[/]", width=50)
        print(painel)
# Sub Classe
class Horista(Funcionario):

    def __init__(self, nome, valor_hora = 7.37, qtd_horas = 220):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = qtd_horas
        self.salario_bruto = self.valor_hora * self.horas_trabalhadas

    def calcular_salario(self):
        self.salario = self.salario_bruto - (self.salario_bruto * Funcionario.desconto_inss / 100)


# Sub Classe
class Mensalista(Funcionario):

    def __init__(self, nome, salario_bruto = Funcionario.salario_minimo):
        super().__init__(nome)
        self.salario_bruto = salario_bruto

    def calcular_salario(self):
        self.salario = self.salario_bruto - (self.salario_bruto * Funcionario.desconto_inss / 100)


