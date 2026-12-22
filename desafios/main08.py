from rich import print
from poligono import *

def main():

    p1 = Quadrado(12)
    p2 = Circulo(5)

    print("[bold blue]QUADRADO[/bold blue]")
    print(f"Perímetro = {p1.perimetro():.1f}")
    print(f"Área = {p1.area():.1f}")

    print("\n[bold green]CÍRCULO[/bold green]")
    print(f"Perímetro = {p2.perimetro():.1f}")
    print(f"Área = {p2.area():.1f}")


if __name__ == "__main__":
    main()
