from abc import ABC, abstractmethod
from rich import print, inspect

class Pessoa(ABC):
    def __init__(self, nome=" ", idade=0):
        self.nome = nome
        self.idade = idade 

    def fazer_aniversario(self):
        self.idade += 1

    @abstractmethod
    def estudar(self):
        pass


class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        print(f"[{self.nome} acabou de fazer matrícula]")

    def estudar(self):
        print(f"{self.nome} está estudando {self.curso} na turma {self.turma}")


class Professor(Pessoa):
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"[Prof. {self.nome} começou a dar aula]")

    def estudar(self):
        print(f"{self.nome} é especialista em {self.especialidade} {self.nivel}")


class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"[{self.nome} acabou de bater ponto.]")

    def estudar(self):
        print(f"{self.nome} se especializa para a área de {self.setor}")
        print("=-=" * 17)


# Criar objetos
a1 = Aluno("José", 17, "Informática", "T01")
a1.fazer_aniversario()
a1.fazer_matricula()

p1 = Professor("Carlos", 35, "Python", "Sénior")
p1.dar_aula()

f1 = Funcionario("Pedro", 28, "Administrativo", "RH")
f1.bater_ponto()

a1.estudar()
p1.estudar()
f1.estudar()

# Inspecionar objetos
inspect(a1)
inspect(p1, methods=True)
inspect(f1)
