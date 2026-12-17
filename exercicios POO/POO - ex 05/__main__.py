from rich import print, inspect
from classesex005 import Aluno, Professor, Funcionario

# Criar objetos
a1 = Aluno("José", 17, "Informática", "T01")
a1.fazer_aniversario()
a1.fazer_matricula()

p1 = Professor("Carlos", 35, "Python", "Sénior")
p1.dar_aula()

f1 = Funcionario("Pedro", 28, "Administrativo", "RH")
f1.bater_ponto()

# Inspecionar objetos
inspect(a1)
inspect(p1, methods=True)
inspect(f1)

