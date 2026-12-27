from salario import *
from rich import inspect


def main():
    f1 = Mensalista("José da Silva", 8500)
    f1.calcular_salario()
    f1.analisar_salario()
    # inspect(f1)

    f2 = Horista("Maria de Souza", 25, 250)
    f2.calcular_salario()
    f2.analisar_salario()
    # inspect(f2)


if __name__ == "__main__":
    main()
