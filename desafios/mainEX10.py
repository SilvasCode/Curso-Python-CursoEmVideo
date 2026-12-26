from frete10 import *
from rich import print

def main():
    dist = 60
    entrega = Moto(dist)
    print(f"Frete de [yellow]{type(entrega).__name__}[/] em [{dist}km] = [blue]{entrega.calcular_frete()}[/]")


if __name__ == "__main__":
    main()
